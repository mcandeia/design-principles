---
name: design-for-security
description: Apply when designing or reviewing a system's data model, network boundaries, environments, CI/CD and dependency intake, production access, secrets handling, input validation, data sent to or through AI models and agents, or vulnerability and incident response.
---

# Design for Security

Design security in from the start so a breach is contained, detected and repaired while unaffected services keep running.

## Foundations

- **Design controls as one system and review complete attack paths;** the weakest overlooked route defeats stronger controls elsewhere.
- **Prefer established standards and reviewed, maintained implementations over custom crypto or auth;** choose them for your threat model, and make security hold when the mechanism is known.
- **Layer independent controls** (defense in depth) that do not share credentials, assumptions or failure modes.
- **Contain the blast radius with enforced, tested segmentation;** remove unneeded entry points and give every remaining exposed path a purpose and owner.
- **Threat model at design time:** how it works, what can go wrong, what we do about it, did we do enough. Revisit when architecture, data flows, permissions or threats change.
- **Test that controls hold together under realistic attack** (penetration tests, red teams), then fix and retest the affected paths.

## Data

- **Classify data before designing the schema; combined data takes the highest classification present.**
- **Don't collect what you don't need, store verifiers instead of secrets** (salted password hashes), **and avoid copies;** keep needed copies explicit, minimized and protected.
- **Automate retention and deletion** (TTLs, expiring backups, scheduled purges).
- **Get access control right before encryption, and separate storage access from decryption rights** (keys in a KMS/HSM with their own policies).
- **Let systems, not people, touch data;** human access is short-lived, scoped, approved and logged.

## Supply chain and environments

- **Make the pipeline the only path to production** for artifacts, config and feature flags: pinned digests, pipeline-only write identities, no bypass.
- **Gate CI on SBOM, vulnerability scan and policy-as-code; sign artifacts and verify signatures at deploy.**
- **Keep correlating deployed SBOMs with newly disclosed vulnerabilities for as long as a component runs;** approval at intake is not permanent.
- **Pull dependencies only through an approved internal repository, and track where every artifact runs.**
- **Deny inbound and outbound traffic by default;** allow only explicit, monitored paths, and initiate control connections outbound from inside the environment.
- **Keep environments apart:** dev never influences prod, identities and secrets are scoped per environment, and non-production uses synthetic or anonymized data.
- **Route routine operations through safe, approved interfaces with just-in-time, auto-expiring access;** send ad hoc tasks they can't cover through a hardened, audited console, and emergencies through a tested, alerted breakglass.

## Code, AI and response

- **Treat input crossing a trust boundary between services or trust zones as untrusted, internal callers included;** validate there and use parameterized queries, context-aware encoding and argument-separated APIs.
- **Fail closed:** errors, timeouts or missing config on auth/policy paths deny.
- **Keep secrets out of code, images and config, in a dedicated secrets manager;** rotate automatically and scan commits and artifacts.
- **Control sensitive data through prompts, context, tool calls, outputs and retained records:** classify before sharing with a model, retrieve only what the caller may access, and govern agent memory and conversation history.
- **Enforce agent authority in tool code, not prompts:** task-scoped credentials and destinations, per-action policy checks, human approval for high-impact ops, a stop switch. Treat retrieved content as data (prompt injection).
- **Give every vulnerability an owner, priority and deadline, prioritized by context, not CVSS alone;** when a permanent fix can't ship immediately, mitigate first, then remediate, verify, and check for prior exploitation.
- **Stream audit logs to append-only storage the workload cannot alter; contain before recovering, restore from verified clean sources,** and feed incident findings back into the threat model.

Source: https://design-principles.info/principles/security/
