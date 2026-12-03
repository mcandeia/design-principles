---
name: design-for-testability
description: Apply when designing a component's dependencies and boundaries, writing or pruning tests, choosing test levels, environments or release gates, fixing flaky or slow suites, testing async/distributed/legacy code, or using AI to generate or select tests.
---

# Design for Testability

Shape the system so a change can be proven safe quickly: controllable inputs, observable outcomes, repeatable execution.

## Architecture

- **Treat testability as a design constraint from day one,** not a QA phase; needing to modify a component to test it signals tight coupling.
- **Take expected behavior from an independent source** (requirements, contracts, SLOs), never from the code.
- **Define SLOs as measurable, automatically verified targets;** derive alert thresholds from them.
- **Make lifecycle steps explicit and verifiable, and test for drift** in external assumptions (deprecations, certificate expiry).
- **Give boundaries explicit contracts:** inputs, outputs, failure modes.
- **Keep core logic deterministic; push network, storage, global state and time behind adapters; inject them** (Dependency Injection) so tests use deterministic doubles.
- **Back mocks with contract, integration and end-to-end tests,** since a mock is only an assumption.
- **Add guarded test hooks** (fault injection, deterministic modes, debug endpoints) for behavior unreachable from outside.

## Reliable tests

- **Control everything that varies between runs:** time, config, randomness, state, dependencies.
- **On failure, capture inputs, seed, versions, environment, correlation IDs and event sequence** so it can be replayed.
- **Make tests idempotent and isolated:** each creates its own data with unique ids or namespaces and runs alone, twice, in any order or in parallel.
- **For async systems, wait on an explicit outcome, never a fixed sleep;** test duplicates, reordering and repeated failure.
- **Run the same tests locally, in staging and in production-like environments** via configuration, not hard-coded endpoints.

## Strategy

- **Map each important risk to the cheapest test that reliably catches it,** plus an environment, a moment and a release decision.
- **Use unit tests for rules, component/contract tests for boundaries, end-to-end only for critical journeys;** don't repeat an assertion across levels.
- **Keep a test case only if it covers a behavior, boundary or risk no other case covers;** pick one representative per equivalence class plus boundaries.
- **Aim for confidence and short time-to-confidence, not coverage;** fast reliable checks on every push.
- **Gate releases only on trusted, critical tests;** run load, exploratory and informational checks in other lanes.
- **Test after deployment** (routing, permissions, quotas, third parties) **and between deployments** on schedules and dependency changes.
- **Test old and new versions side by side during rollouts;** use blue-green or progressive delivery gated by SLOs.
- **Test recovery to healthy, not just failure injection; restore backups against RPO/RTO; test IaC plans before apply.**
- **Use property-based tests for invariants and mutation testing where escaped bugs matter most.**

## Maintenance and AI

- **Treat flakiness as a defect:** track flake rate, quarantine immediately, assign an owner.
- **Grow testable islands in legacy code by extracting new behavior into bounded units the old code calls.**
- **Refactor tests like production code; route critical failures loudly to owners.**
- **Done means critical behavior has automated checks before merge;** treat a hard-to-test change in review as a design signal.
- **Humans define correct behavior; AI may generate tests from that intent, but keep a generated test only if it covers a new risk with a clear expected result.**
- **Run critical tests and the full suite regularly when AI selects tests; sandbox test agents** with test accounts, limited permissions, time and spend limits.

Source: https://design-principles.info/principles/testability/
