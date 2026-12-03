---
name: design-for-security
description: Apply when designing or reviewing a system's data model, network boundaries, environments, CI/CD and dependency intake, production access, secrets handling, input validation, AI agent tool permissions, or vulnerability and incident response.
---

# Design for Security

Design security in from the start so a breach is contained, detected and repaired while unaffected services keep running.

## Foundations

- **Design controls as one system and review complete attack paths;** the weakest overlooked route defeats stronger controls elsewhere.
- **Use proven standards and maintained libraries, never custom crypto or auth;** security must hold when the mechanism is known.
- **Layer independent controls** (defense in depth) that do not share credentials, assumptions or failure modes.
- **Contain the blast radius with enforced, tested segmentation;** remove unneeded entry points and give every remaining exposed path a purpose and owner.
- **Make credentials, compute, tokens and access short-lived.**
- **Threat model at design time:** how it works, what can go wrong, what we do about it, did we do enough. Revisit when architecture, data flows, permissions or threats change.

## Data

- **Classify data before designing the schema; combined data takes the highest classification present.**
- **Don't collect what you don't need, store verifiers instead of secrets** (salted password hashes), **and avoid copies;** keep needed copies explicit, minimized and protected.
- **Automate retention and deletion** (TTLs, expiring backups, scheduled purges).
- **Get access control right before encryption, and separate storage access from decryption rights** (keys in a KMS/HSM with their own policies).
- **Let systems, not people, touch data;** human access is short-lived, scoped, approved and logged.
- **Use synthetic or anonymized data outside production.**

## Supply chain and environments

- **Make the pipeline the only path to production** for artifacts, config and feature flags: pinned digests, pipeline-only write identities, no bypass.
- **Gate CI on SBOM, vulnerability scan and policy-as-code; sign artifacts and verify signatures at deploy.**
- **Pull dependencies only through an approved internal repository, and track where every artifact runs.**
- **Deny inbound and outbound traffic by default;** allow only explicit, monitored paths.
- **Never let dev influence prod directly; scope identities and secrets per environment.**
- **Grant production access just-in-time with auto-expiry;** route routine ops through safe proxies, ad hoc work through a hardened audited console, emergencies through a tested, alerted breakglass.

## Code, AI and response

- **Treat all input crossing a trust boundary as untrusted, internal included;** validate at the boundary and use parameterized queries, context-aware encoding and argument-separated APIs.
- **Fail closed:** errors, timeouts or missing config on auth/policy paths deny.
- **Keep secrets out of code, images and config;** fetch from a secrets manager, rotate automatically, scan commits and artifacts.
- **Enforce agent authority in tool code, not prompts:** task-scoped credentials and destinations, per-action policy checks, human approval for high-impact ops, a stop switch. Treat retrieved content as data (prompt injection).
- **Give every vulnerability an owner, priority and deadline; prioritize by context, not CVSS alone; mitigate first, then remediate and check for prior exploitation.**
- **Stream audit logs to append-only storage the workload cannot alter; contain before recovering;** restore from verified clean sources.

Source: https://design-principles.info/principles/security/
