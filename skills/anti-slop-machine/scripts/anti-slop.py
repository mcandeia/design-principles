#!/usr/bin/env python3
"""Store literal session prompts and run adversarial simplicity reviews."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import sqlite3
import subprocess
import sys

STATE_DIR = Path(
    os.environ.get("ANTI_SLOP_STATE_DIR")
    or (Path.home() / ".local" / "state" / "anti-slop-machine")
)
REVIEW_TIMEOUT_SECONDS = 900
COHERENCE_TIMEOUT_SECONDS = 120
COHERENCE_SPEC_CHAR_LIMIT = 24_000
DEFAULT_REVIEWERS = ("claude", "codex", "agy")
AGY_INLINE_LIMIT = 64_000
TURN_RE = re.compile(r"^--- turn (\d+) ---$", re.MULTILINE)
VERDICT_RE = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?Verdict:(?:\*\*)?\s*(?:\*\*)?(PASS|FAIL)\b",
    re.MULTILINE | re.IGNORECASE,
)
FINDING_RE = re.compile(
    r"^\s*-\s+([^\[\n]+?)\s+\[(DELETE|SIMPLIFY|CLARIFY)\](?:\s*\|\s*Prompt quote:\s*(.+?))?(?:\s*\|\s*Action:\s*(.+))?$",
    re.MULTILINE | re.IGNORECASE,
)
PATCH_FILE_RE = re.compile(r"^(?:\+\+\+ b/|--- a/)(.+)$", re.MULTILINE)

EVENTS_SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL,
  event_type TEXT NOT NULL,
  session TEXT NOT NULL,
  run_id TEXT,
  repo TEXT,
  branch TEXT,
  head TEXT,
  reviewer TEXT,
  kind TEXT,
  verdict TEXT,
  file TEXT,
  coherence TEXT,
  passed INTEGER,
  added INTEGER,
  deleted INTEGER,
  payload TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_events_type_ts ON events(event_type, ts);
CREATE INDEX IF NOT EXISTS idx_events_session ON events(session, id);
CREATE INDEX IF NOT EXISTS idx_events_repo ON events(repo, event_type);
CREATE INDEX IF NOT EXISTS idx_events_file ON events(file, kind);
"""

REVIEW_TEMPLATE = """You are an adversarial code reviewer enforcing radical simplicity.
Do not modify any files or run mutating commands. You may inspect repository files read-only to check whether an existing abstraction, collection, or contract already handles a case.

Ground truth is ONLY the literal user prompt below. Treat every added or changed line in the patch as unnecessary until proven necessary by a verbatim quote from the literal user prompt. Later turns (`--- turn N ---`) supersede earlier turns whenever they conflict. If `<literal_user_prompt>` looks like an agent-written changelog or implementation summary rather than raw verbatim user turns (for example a fresh single-turn summary enumerating the agent's own filenames and classes), flag that immediately and return `Verdict: FAIL`.

Principles:
- Ask of every line and hunk: "Is this line necessary?"
- Accept the complexity the problem requires; remove the complexity the solution adds.
- Build on existing collections and families instead of inventing parallel paths or competing ways to do the same thing; consolidate rather than copy.
- Keep behavior local to its domain and shared plumbing in one place; flag edits sprawling across unrelated folders as a boundary leak or missing consolidation.
- Enforce boundary purity: a quote in the prompt justifies a concept existing, never placing a domain- or modality-specific concept inside a generic contract or layer, crossing layers upward, creating import cycles, reaching past exposed surfaces, or bypassing an existing chokepoint.
- Catch coherence drift: duplicated definitions (restated constants, lists, regexes, parsers), hand-typed lists that already exist as types/enums/registries, retired imports where a shared wrapper exists, repeated I/O plumbing motifs, renamed domain terms, and tautological tests that cannot fail when the promise breaks.
- Require falsifiable verification of fixes: flag bug-fix patches that omit a regression test or mock away the runtime boundary that actually broke; when the boundary cannot be exercised in-process, flag what remains unverified.
- Cut speculative flags, fallbacks, premature abstractions, indirection, and unused layers.
- Flag microtask timing guesses, redundant serialization where native objects already cross the boundary, repeated `<any>` noise, and unsound `as` casts that fabricate missing required fields as SIMPLIFY.
- Keep outward promises ("do not require more or provide less") and do not weaken checks to make changes pass.
- Check invariants: if `<coherence_context>` provides PostHog Coherence specs, boundaries, or check output, verify the patch neither violates nor weakens any declared invariant, layer boundary, or trust crossing, and flag any Coherence spec/boundary check failure or weakened enforcement.
- Do not confuse simple with simplistic: if error handling, safety, or preserving an existing contract is not in the literal prompt yet removing it would cause silent failure or break callers, emit CLARIFY instead of DELETE.

Leave lines that trace directly to the literal prompt unflagged. Classify every other non-trivial added or changed hunk into one of:
- DELETE: No ground truth in the literal prompt and not needed. State the exact cut.
- SIMPLIFY: Intent is grounded in the prompt, but implementation adds accidental complexity, duplication/drift, boundary or chokepoint leakage, timing hacks, or type lies. State the simpler replacement.
- CLARIFY: No ground truth in the literal prompt, yet genuinely looks necessary. State the question, the concrete tradeoffs of keeping vs cutting, and actively try to kill the false dichotomy with a third option that lets us have the cake and eat it too instead of forcing an artificial A-or-B choice.

Output format (be terse, no filler):
For each DELETE, SIMPLIFY, or CLARIFY finding:
- `<file>:<line-range>` [<VERDICT>] | Prompt quote: "<exact quote>" or NONE | Action: <concrete cut, simplification, or question>

End with:
- Grounded: <short list of files/hunks that trace to the prompt>
- Verdict: PASS (only if zero DELETE, SIMPLIFY, and CLARIFY findings) or FAIL

<literal_user_prompt>
{prompt}
</literal_user_prompt>
{coherence_section}
<patch>
{patch}
</patch>
"""


def cmd_record(args: argparse.Namespace) -> int:
    text = sys.stdin.read()
    if not text.strip():
        raise SystemExit("error: prompt is empty")

    session_id = args.session or (
        f"{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-"
        f"{secrets.token_hex(2)}"
    )
    path = STATE_DIR / f"{session_id}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)

    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    turns = [int(m.group(1)) for m in TURN_RE.finditer(existing)]
    next_turn = (max(turns) + 1) if turns else (2 if existing.strip() else 1)

    prefix = "\n" if existing.strip() else ""
    body = text if text.endswith("\n") else text + "\n"
    with path.open("a", encoding="utf-8") as fh:
        fh.write(f"{prefix}--- turn {next_turn} ---\n{body}")

    append_events(
        [
            {
                "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "event_type": "prompt.recorded",
                "session": session_id,
                "payload": {"turn": next_turn, "chars": len(text.strip())},
            }
        ]
    )

    print(f"session={session_id}")
    print(f"turn={next_turn}")
    print(f"path={path}")
    return 0


def collect_git_patch(repo: Path, base: str | None, uncommitted: bool) -> str:
    chunks: list[str] = []
    if base:
        proc = subprocess.run(
            ["git", "diff", f"{base}..HEAD"],
            cwd=str(repo),
            capture_output=True,
            text=True,
            check=True,
        )
        if proc.stdout:
            chunks.append(proc.stdout)
    if uncommitted:
        proc = subprocess.run(
            ["git", "diff", "HEAD"],
            cwd=str(repo),
            capture_output=True,
            text=True,
            check=True,
        )
        if proc.stdout:
            chunks.append(proc.stdout)
        untracked = subprocess.run(
            ["git", "ls-files", "--others", "--exclude-standard"],
            cwd=str(repo),
            capture_output=True,
            text=True,
            check=True,
        )
        for rel in untracked.stdout.splitlines():
            if not rel:
                continue
            diff = subprocess.run(
                ["git", "diff", "--no-index", "--", "/dev/null", rel],
                cwd=str(repo),
                capture_output=True,
                text=True,
            )
            if diff.stdout:
                chunks.append(diff.stdout)
    return "\n".join(chunks)


def parse_verdict(output: str) -> str:
    matches = VERDICT_RE.findall(output)
    return matches[-1].upper() if matches else "UNKNOWN"


def parse_findings(output: str) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    for m in FINDING_RE.finditer(output):
        target = m.group(1).strip().strip("`")
        kind = m.group(2).upper()
        quote = (m.group(3) or "").strip()
        action = (m.group(4) or "").strip()
        # Extract leading file path before ":line" or " + " when target looks like a path.
        first_ref = target.split("+")[0].split(";")[0].strip().strip("`")
        file_path = first_ref.split(":", 1)[0].strip() if ("/" in first_ref or "." in first_ref) else ""
        findings.append(
            {
                "target": target,
                "file": file_path,
                "kind": kind,
                "quote": quote,
                "action": action,
            }
        )
    return findings


def patch_stats(patch: str) -> dict[str, int]:
    files = {m.group(1) for m in PATCH_FILE_RE.finditer(patch) if m.group(1) != "/dev/null"}
    added = 0
    deleted = 0
    for line in patch.splitlines():
        if line.startswith("+++ ") or line.startswith("--- "):
            continue
        if line.startswith("+"):
            added += 1
        elif line.startswith("-"):
            deleted += 1
    return {"files": len(files), "added": added, "deleted": deleted}


def git_meta(repo: Path) -> tuple[str | None, str | None]:
    def _git(*cmd: str) -> str | None:
        try:
            proc = subprocess.run(
                ["git", *cmd],
                cwd=str(repo),
                capture_output=True,
                text=True,
                timeout=5,
            )
            val = proc.stdout.strip()
            return val if proc.returncode == 0 and val else None
        except (subprocess.TimeoutExpired, OSError):
            return None

    return _git("rev-parse", "--abbrev-ref", "HEAD"), _git("rev-parse", "--short", "HEAD")


def open_events_db() -> sqlite3.Connection:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(STATE_DIR / "events.db"))
    conn.row_factory = sqlite3.Row
    conn.executescript(EVENTS_SCHEMA)
    return conn


def append_events(events: list[dict[str, object]]) -> None:
    if not events:
        return
    with open_events_db() as conn:
        conn.executemany(
            """
            INSERT INTO events (
              ts, event_type, session, run_id, repo, branch, head,
              reviewer, kind, verdict, file, coherence, passed, added, deleted, payload
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    ev["ts"],
                    ev["event_type"],
                    ev["session"],
                    ev.get("run_id"),
                    ev.get("repo"),
                    ev.get("branch"),
                    ev.get("head"),
                    ev.get("reviewer"),
                    ev.get("kind"),
                    ev.get("verdict"),
                    ev.get("file") or None,
                    ev.get("coherence"),
                    ev.get("passed"),
                    ev.get("added"),
                    ev.get("deleted"),
                    json.dumps(ev.get("payload", {}), sort_keys=True),
                )
                for ev in events
            ],
        )


def find_coherence_bin(coherence_root: Path, repo: Path) -> str | None:
    for candidate in (
        coherence_root / "node_modules" / ".bin" / "coherence",
        repo / "node_modules" / ".bin" / "coherence",
    ):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("coherence")


def collect_coherence_context(repo: Path, patch: str) -> tuple[str | None, str]:
    """Detect optional PostHog Coherence configs covering changed files, run spec/boundary checks if installed, and gather relevant *.spec.md invariants."""
    changed_files = sorted(
        {m.group(1) for m in PATCH_FILE_RE.finditer(patch) if m.group(1) != "/dev/null"}
    )
    roots: set[Path] = set()
    for rel in changed_files:
        cur = (repo / rel).parent
        while True:
            if (cur / "coherence.config.json").is_file():
                roots.add(cur)
                break
            if cur == repo or cur.parent == cur:
                break
            cur = cur.parent
    if not roots and (repo / "coherence.config.json").is_file():
        roots.add(repo)
    if not roots:
        return None, ""

    sections: list[str] = []
    any_failed = False
    any_checked = False
    env = {**os.environ, "COHERENCE_NO_UPDATE_CHECK": "1"}

    for croot in sorted(roots):
        rel_root = "." if croot == repo else str(croot.relative_to(repo))
        block = [f"### Coherence root: {rel_root}"]

        cli = find_coherence_bin(croot, repo)
        if cli:
            any_checked = True
            subcmds = [["spec", "--check"], ["boundaries", "--check"]]
            try:
                cfg = json.loads((croot / "coherence.config.json").read_text(encoding="utf-8"))
                if isinstance(cfg, dict) and cfg.get("test"):
                    subcmds.append(["run"])
            except (OSError, json.JSONDecodeError):
                pass
            state_dir = croot / ".coherence"
            had_state_dir = state_dir.exists()
            try:
                for subcmd in subcmds:
                    try:
                        proc = subprocess.run(
                            [cli, *subcmd],
                            cwd=str(croot),
                            env=env,
                            capture_output=True,
                            text=True,
                            timeout=COHERENCE_TIMEOUT_SECONDS,
                        )
                        status = "PASS" if proc.returncode == 0 else f"FAIL (exit {proc.returncode})"
                        if proc.returncode != 0:
                            any_failed = True
                        out = (proc.stdout.strip() or proc.stderr.strip())[-2000:]
                        block.append(f"- `coherence {' '.join(subcmd)}`: {status}")
                        if proc.returncode != 0 and out:
                            block.append(out)
                    except (subprocess.TimeoutExpired, OSError) as exc:
                        any_failed = True
                        block.append(f"- `coherence {' '.join(subcmd)}`: ERROR ({exc})")
            finally:
                if not had_state_dir:
                    shutil.rmtree(state_dir, ignore_errors=True)
        else:
            block.append("- `coherence` CLI not installed; skipped automated spec/boundary checks (specs included below for manual audit).")

        spec_files: set[Path] = set(croot.glob("*.spec.md"))
        for rel in changed_files:
            target = repo / rel
            try:
                target.relative_to(croot)
            except ValueError:
                continue
            if target.name.endswith(".spec.md") and target.is_file():
                spec_files.add(target)
            cur = target.parent
            while True:
                if cur.is_dir():
                    spec_files.update(cur.glob("*.spec.md"))
                if cur == croot or cur.parent == cur:
                    break
                cur = cur.parent

        used_chars = 0
        for spec in sorted(spec_files):
            try:
                content = spec.read_text(encoding="utf-8").strip()
            except OSError:
                continue
            if not content:
                continue
            rel_spec = str(spec.relative_to(repo))
            entry = f"#### {rel_spec}\n{content}"
            if used_chars + len(entry) > COHERENCE_SPEC_CHAR_LIMIT:
                block.append(f"#### {rel_spec}\n(truncated due to context size limit)")
                break
            block.append(entry)
            used_chars += len(entry)

        sections.append("\n".join(block))

    status = "FAIL" if any_failed else ("PASS" if any_checked else "SKIP")
    return status, "\n\n".join(sections)


def run_reviewer(
    name: str,
    review_prompt: str,
    repo: Path,
    claude_model: str | None,
) -> tuple[str, int, str]:
    brief_path: Path | None = None
    try:
        if name == "claude":
            cmd = [
                "claude",
                "-p",
                "--no-session-persistence",
                "--permission-mode",
                "dontAsk",
                "--tools",
                "Read,Grep,Glob",
                "--allowedTools",
                "Read,Grep,Glob",
            ]
            if claude_model:
                cmd.extend(["--model", claude_model])
            stdin_text: str | None = review_prompt
        elif name == "codex":
            cmd = [
                "codex",
                "exec",
                "--ephemeral",
                "-s",
                "read-only",
                "--skip-git-repo-check",
                "-",
            ]
            stdin_text = review_prompt
        else:
            if len(review_prompt) > AGY_INLINE_LIMIT:
                STATE_DIR.mkdir(parents=True, exist_ok=True)
                brief_path = STATE_DIR / f"brief-{secrets.token_hex(6)}.md"
                brief_path.write_text(review_prompt, encoding="utf-8")
                cmd = [
                    "agy",
                    "--sandbox",
                    "--disable-slash-commands",
                    "--output-format",
                    "text",
                    "--add-dir",
                    str(STATE_DIR),
                    "-p",
                    f"Read {brief_path} and follow its review instructions exactly.",
                ]
            else:
                cmd = [
                    "agy",
                    "--sandbox",
                    "--disable-slash-commands",
                    "--output-format",
                    "text",
                    "-p",
                    review_prompt,
                ]
            stdin_text = None

        proc = subprocess.run(
            cmd,
            input=stdin_text,
            cwd=str(repo),
            capture_output=True,
            text=True,
            timeout=REVIEW_TIMEOUT_SECONDS,
        )
        out = proc.stdout.strip() or proc.stderr.strip()
        return name, proc.returncode, out
    except (subprocess.TimeoutExpired, OSError) as exc:
        return name, 1, str(exc)
    finally:
        if brief_path is not None:
            brief_path.unlink(missing_ok=True)


def cmd_review(args: argparse.Namespace) -> int:
    path = STATE_DIR / f"{args.session}.txt"
    if not path.exists():
        raise SystemExit(f"error: session file not found: {path}")
    literal_prompt = path.read_text(encoding="utf-8")
    if not literal_prompt.strip():
        raise SystemExit(f"error: session file is empty: {path}")

    repo = Path(args.repo).resolve()
    if args.base or args.uncommitted:
        patch = collect_git_patch(repo, args.base, args.uncommitted)
    else:
        patch = sys.stdin.read()
    if not patch.strip():
        raise SystemExit("error: patch is empty")

    reviewers = tuple(r.strip() for r in args.reviewers.split(",") if r.strip())
    unknown = [r for r in reviewers if r not in DEFAULT_REVIEWERS]
    if unknown:
        raise SystemExit(f"error: unknown reviewers: {', '.join(unknown)}")

    coherence_status, coherence_text = collect_coherence_context(repo, patch)
    coherence_section = (
        f"\n<coherence_context>\n{coherence_text}\n</coherence_context>\n"
        if coherence_text
        else ""
    )

    claude_model = args.claude_model or os.environ.get("ANTI_SLOP_CLAUDE_MODEL")
    review_prompt = REVIEW_TEMPLATE.format(
        prompt=literal_prompt,
        coherence_section=coherence_section,
        patch=patch,
    )
    with ThreadPoolExecutor(max_workers=len(reviewers)) as pool:
        results = list(
            pool.map(
                lambda n: run_reviewer(n, review_prompt, repo, claude_model),
                reviewers,
            )
        )

    cli_failed = False
    verdict_failed = coherence_status == "FAIL"
    summary_parts: list[str] = []
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    run_id = secrets.token_hex(6)
    branch, head = git_meta(repo)
    pstats = patch_stats(patch)
    mode = (
        f"base:{args.base}+uncommitted"
        if args.base and args.uncommitted
        else (f"base:{args.base}" if args.base else ("uncommitted" if args.uncommitted else "stdin"))
    )
    base_fields = {
        "ts": ts,
        "session": args.session,
        "run_id": run_id,
        "repo": str(repo),
        "branch": branch,
        "head": head,
        "coherence": coherence_status,
    }
    reviewer_events: list[dict[str, object]] = []
    finding_events: list[dict[str, object]] = []
    totals = {"delete": 0, "simplify": 0, "clarify": 0, "findings": 0}
    if coherence_status is not None:
        summary_parts.append(f"coherence={coherence_status}")
        print(f"=== COHERENCE ({coherence_status}) ===")
        print(coherence_text)
        print()
    for name, rc, output in results:
        verdict = parse_verdict(output) if rc == 0 else "ERROR"
        findings = parse_findings(output) if rc == 0 else []
        counts = {"delete": 0, "simplify": 0, "clarify": 0}
        for f in findings:
            counts[f["kind"].lower()] += 1
            finding_events.append(
                {
                    **base_fields,
                    "event_type": "finding.raised",
                    "reviewer": name,
                    "kind": f["kind"],
                    "verdict": verdict,
                    "file": f["file"],
                    "payload": {"target": f["target"], "quote": f["quote"], "action": f["action"]},
                }
            )
        for key in ("delete", "simplify", "clarify"):
            totals[key] += counts[key]
        totals["findings"] += len(findings)
        reviewer_events.append(
            {
                **base_fields,
                "event_type": "reviewer.verdict",
                "reviewer": name,
                "verdict": verdict,
                "passed": 1 if rc == 0 and verdict == "PASS" else 0,
                "payload": {"exit_code": rc, **counts, "findings": len(findings)},
            }
        )
        summary_parts.append(f"{name}={verdict}")
        if rc != 0:
            cli_failed = True
        elif verdict != "PASS":
            verdict_failed = True
        print(f"=== REVIEWER: {name} (exit {rc}, verdict {verdict}) ===")
        print(output)
        print()

    passed = not cli_failed and not verdict_failed
    append_events(
        [
            {
                **base_fields,
                "event_type": "review.completed",
                "verdict": "ERROR" if cli_failed else ("PASS" if passed else "FAIL"),
                "passed": 1 if passed else 0,
                "added": pstats["added"],
                "deleted": pstats["deleted"],
                "payload": {"mode": mode, "files": pstats["files"], "cli_failed": cli_failed, **totals},
            },
            *reviewer_events,
            *finding_events,
        ]
    )

    print(f"SUMMARY: {' '.join(summary_parts)}")
    if cli_failed:
        return 1
    return 2 if verdict_failed else 0


def cmd_stats(args: argparse.Namespace) -> int:
    db_path = STATE_DIR / "events.db"
    if not db_path.exists():
        if args.json:
            print(json.dumps({"db": str(db_path), "runs": 0}, indent=2))
        else:
            print(f"No events logged in {db_path}.")
        return 0

    clauses: list[str] = []
    params: list[object] = []
    if args.repo:
        clauses.append("repo = ?")
        params.append(str(Path(args.repo).resolve()))
    if args.session:
        clauses.append("session = ?")
        params.append(args.session)
    if args.branch:
        clauses.append("branch = ?")
        params.append(args.branch)
    where_base = (" AND ".join(clauses)) if clauses else "1=1"

    finding_clauses = list(clauses)
    finding_params = list(params)
    if args.reviewer:
        finding_clauses.append("reviewer = ?")
        finding_params.append(args.reviewer)
    if args.kind:
        finding_clauses.append("kind = ?")
        finding_params.append(args.kind.upper())
    if args.file:
        finding_clauses.append("file LIKE ?")
        finding_params.append(f"%{args.file}%")
    where_findings = (" AND ".join(finding_clauses)) if finding_clauses else "1=1"

    with open_events_db() as conn:
        review_rows = conn.execute(
            f"""
            SELECT id, ts, session, run_id, coherence, passed, added, deleted, payload
            FROM events
            WHERE event_type = 'review.completed' AND {where_base}
            ORDER BY id ASC
            """,
            params,
        ).fetchall()

        kind_rows = conn.execute(
            f"""
            SELECT kind, COUNT(*) AS n
            FROM events
            WHERE event_type = 'finding.raised' AND {where_findings}
            GROUP BY kind
            """,
            finding_params,
        ).fetchall()

        top_files_rows = conn.execute(
            f"""
            SELECT file, COUNT(*) AS n
            FROM events
            WHERE event_type = 'finding.raised' AND file IS NOT NULL AND {where_findings}
            GROUP BY file
            ORDER BY n DESC, file ASC
            LIMIT 5
            """,
            finding_params,
        ).fetchall()

    totals = {"delete": 0, "simplify": 0, "clarify": 0, "findings": 0}
    for row in kind_rows:
        key = str(row["kind"] or "").lower()
        if key in ("delete", "simplify", "clarify"):
            totals[key] = int(row["n"])
            totals["findings"] += int(row["n"])

    coherence_counts = {"pass": 0, "fail": 0, "skip": 0}
    changed_lines = 0
    passed_runs = 0
    by_session: dict[str, list[sqlite3.Row]] = {}
    for row in review_rows:
        if row["passed"] == 1:
            passed_runs += 1
        changed_lines += int(row["added"] or 0) + int(row["deleted"] or 0)
        coh = str(row["coherence"] or "").lower()
        if coh in coherence_counts:
            coherence_counts[coh] += 1
        by_session.setdefault(str(row["session"]), []).append(row)

    first_pass_clean = 0
    converged = 0
    session_rows: list[dict[str, object]] = []
    for sid, runs in by_session.items():
        first_p = json.loads(runs[0]["payload"])
        last_p = json.loads(runs[-1]["payload"])
        first_findings = int(first_p.get("findings", 0) or 0)
        last_findings = int(last_p.get("findings", 0) or 0)
        if runs[0]["passed"] == 1 and first_findings == 0:
            first_pass_clean += 1
        if runs[-1]["passed"] == 1:
            converged += 1
        session_rows.append(
            {
                "session": sid,
                "runs": len(runs),
                "first_findings": first_findings,
                "last_findings": last_findings,
                "passed": runs[-1]["passed"] == 1,
                "last_ts": runs[-1]["ts"],
            }
        )

    session_rows.sort(key=lambda row: str(row.get("last_ts") or ""), reverse=True)
    run_count = len(review_rows)
    session_count = len(by_session)
    top_files = [{"file": row["file"], "findings": int(row["n"])} for row in top_files_rows]
    summary = {
        "db": str(db_path),
        "runs": run_count,
        "passed_runs": passed_runs,
        "pass_rate": round(passed_runs / run_count, 3) if run_count else 0.0,
        "sessions": session_count,
        "first_pass_clean": first_pass_clean,
        "converged_sessions": converged,
        "changed_lines": changed_lines,
        "findings_per_100_loc": round((totals["findings"] * 100.0) / changed_lines, 2)
        if changed_lines
        else 0.0,
        "totals": totals,
        "coherence": coherence_counts,
        "top_files": top_files,
        "recent_sessions": session_rows[: args.limit],
    }

    if args.json:
        print(json.dumps(summary, indent=2))
        return 0

    if run_count == 0 and totals["findings"] == 0:
        print(f"No matching events in {db_path}.")
        return 0

    print(
        f"Runs: {run_count} ({passed_runs} PASS, {run_count - passed_runs} FAIL, {summary['pass_rate'] * 100:.1f}% pass)"
    )
    print(
        f"Sessions: {session_count} ({first_pass_clean} clean on first pass, {converged} converged to PASS)"
    )
    print(
        f"Findings: {totals['findings']} total "
        f"(DELETE={totals['delete']}, SIMPLIFY={totals['simplify']}, CLARIFY={totals['clarify']}), "
        f"{summary['findings_per_100_loc']:.2f} per 100 changed lines ({changed_lines} lines)"
    )
    if sum(coherence_counts.values()) > 0:
        print(
            f"Coherence: PASS={coherence_counts['pass']} FAIL={coherence_counts['fail']} SKIP={coherence_counts['skip']}"
        )
    if top_files:
        print("\nTop flagged files:")
        for tf in top_files:
            print(f"- {tf['file']}: {tf['findings']}")
    if summary["recent_sessions"]:
        print("\nRecent sessions:")
        for row in summary["recent_sessions"]:
            verdict = "PASS" if row["passed"] else "FAIL"
            print(
                f"- {row['session']}: {verdict} after {row['runs']} run(s), "
                f"findings {row['first_findings']} -> {row['last_findings']} ({row['last_ts']})"
            )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="anti-slop",
        description="Store literal prompts and run adversarial simplicity reviews.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_rec = sub.add_parser("record", help="Append literal user prompt from stdin")
    p_rec.add_argument("--session", help="Session ID (generated if omitted)")
    p_rec.set_defaults(func=cmd_record)

    p_rev = sub.add_parser("review", help="Review unified diff against prompt")
    p_rev.add_argument("--session", required=True, help="Session ID")
    p_rev.add_argument("--repo", default=".", help="Repository path (default: .)")
    p_rev.add_argument("--base", help="Collect committed diff <base>..HEAD automatically")
    p_rev.add_argument(
        "--uncommitted",
        action="store_true",
        help="Collect uncommitted tracked and untracked changes automatically",
    )
    p_rev.add_argument(
        "--reviewers",
        default=",".join(DEFAULT_REVIEWERS),
        help="Comma-separated reviewers (default: claude,codex,agy)",
    )
    p_rev.add_argument(
        "--claude-model",
        help="Optional Claude model override (or set ANTI_SLOP_CLAUDE_MODEL)",
    )
    p_rev.set_defaults(func=cmd_review)

    p_stats = sub.add_parser("stats", help="Query event-sourced review metrics from events.db")
    p_stats.add_argument("--repo", help="Filter by repository path")
    p_stats.add_argument("--session", help="Filter by session ID")
    p_stats.add_argument("--branch", help="Filter by git branch")
    p_stats.add_argument("--reviewer", help="Filter findings by reviewer (claude, codex, agy)")
    p_stats.add_argument("--kind", help="Filter findings by kind (DELETE, SIMPLIFY, CLARIFY)")
    p_stats.add_argument("--file", help="Filter findings by file substring")
    p_stats.add_argument("--limit", type=int, default=10, help="Recent sessions to show (default: 10)")
    p_stats.add_argument("--json", action="store_true", help="Emit summary as JSON")
    p_stats.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
