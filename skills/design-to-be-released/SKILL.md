---
name: design-to-be-released
description: Apply when designing or reviewing deployment, release definitions, rollout strategy, promotion gates, rollback, configuration and secrets delivery, GitOps, or incident recovery after a bad deploy.
---

# Design to Be Released

Move systems between named, declarative states in a controlled, observable, and reversible way.

## The Release

- **Treat a release as a versioned, resolved system state, not a sequence of steps.** It binds a reusable definition to specific artifact versions and parameters.
- **Release immutable artifacts referenced by digest, never source code or rebuilt binaries.** Never use floating tags.
- **Express intent declaratively to control planes; reference artifacts, don't push them.**
- **Never hardcode artifact versions or environment parameters in a release definition.** Supply them at resolution; keep scope the smallest that preserves consistency.
- **Keep Git for reviewable desired state, not runtime data, telemetry, or mechanical commits.**

## Configuration and Secrets

- **Keep static parameters, dynamic outputs, and secrets as separate concerns.** Static: one versioned source of truth with defaults plus per-target override deltas; strictly isolate production config.
- **Publish dynamic outputs to a dedicated store, not pipeline handoff or live tag queries.**
- **Keep secrets out of the release pipeline; workloads fetch them via workload identity, else ephemeral credentials.**
- **Unify access, not storage: one consumption interface over separate backends.**

## Safe and Reversible Change

- **Name an owner before the change who follows it to production and can stop or roll it back; automate the path and release small and often.**
- **Expose progressively: canary, then gradual expansion, watching metrics, logs, traces.**
- **Decouple deploy from exposure with feature flags; use logging-only mode to compare new logic before activation.**
- **Make every change reversible: split irreversible ones into coexisting steps (two-phase: prepare, then activate).**
- **Prove rollback with upgrade-downgrade testing in a production-like environment.**
- **Keep instances replaceable: state outside compute, graceful shutdown, checkpoints or durable queues; use blue-green or rolling deploys with backward-compatible interfaces.**
- **Factor release timing into policy; keep moratoriums short.**

## Promotion Gates

- **Promote only on evidence, target readiness, and policy, evaluated automatically and naming the blocking condition.** Gates are explicit, measurable, platform-enforced.
- **Serialize conflicting operations on a busy target.**
- **Give exceptions an owner, scope, automatic expiry, and audit trail.**
- **Keep evidence durably attached to the artifact and every change traceable to commit, review, approval, deploy.**

## Failure and Recovery

- **Judge service health (availability, latency, errors, saturation), not deployment status.**
- **Stabilize first: roll back to known-good when safe instead of debugging forward; else use a predefined recovery path.**
- **Keep playbooks for known failures; communicate status early; run blameless post-mortems that add safeguards.**
- **Roll out delivery-platform changes progressively, like any production service; distribute execution, centralize governance.**

Source: https://design-principles.info/principles/cd/
