---
name: design-to-be-built
description: Apply when designing or reviewing a CI pipeline, build configuration, merge policy, artifact publishing and retention, build security, or build performance, including CI used by AI agents or absorbing AI-generated changes.
---

# Design to Be Built

Every change earns trust through one automated, reproducible path that ends in a single traceable, immutable artifact.

## The Path to Production

- **Send every production change through the same trusted path; never build manually or around it.** Experiments may use lighter workflows but must return to the path for production.
- **Trigger validation automatically on every change and automate routine decisions.** Reserve human approval for real judgment.
- **Build reproducibly from a clean, exact state.** Check out a specific commit SHA on ephemeral runners; allow caches only when explicitly managed.
- **Build once, promote the same artifact everywhere.** Supply environment configuration at deploy time; never rebuild per environment.
- **Order checks cheap and high-signal first, and stop on the first blocking failure.** Lint/static analysis, build, fast unit tests, package, then integration tests against the packaged artifact.
- **Keep the link from source to artifact.** Publish to a registry with commit SHA, build record, digest, and validation results.

## Keeping Master Clean

- **Never let master be where a change is tested first.** Enforce builds, checks, and review via branch protection; give developers an isolated, self-service experimentation path.
- **Use trunk-based development: small changes, short-lived branches, feature flags for unfinished work.**
- **Validate against master before merge with a merge queue; dry-run actions with real platform effects.**
- **When master breaks, fix or revert immediately before other work.** Treat it as broken whenever new evidence (async test, vulnerability) invalidates trust.
- **Limit the blast radius of failures with separate pipelines, independent artifacts, and dependency-aware builds.**

## Validation and Security

- **Combine independent signals and scale required evidence to risk.** Run unit, integration, contract tests, and static security analysis; deepen checks for auth, data models, infrastructure, critical interfaces.
- **Use the smallest credible, disposable test environment.**
- **Block secrets with automated scanning; rotate any that reached version control. Pin, scan, and source dependencies from trusted repositories.**
- **Keep gates few and explicit; block on missing evidence, leave advisory findings as warnings.** Tune security rules to avoid ignored noise.
- **Apply least privilege to repo access and to each build job; run fork builds without secrets.**
- **Give artifacts immutable identities that are never reassigned; sign them and verify digest and signature before deploy.** Retain them by operational need (rollback, audit, compliance), not a uniform period.

## Platform, Performance, Developer Experience

- **Provide a paved path: templates, defaults, managed steps, build configuration as code in version control;** keep policy checkpoints outside team build files.
- **Optimize the critical feedback path; parallelize independent stages; run slow checks asynchronously against the exact artifact while still able to block it.**
- **Derive cache keys from all inputs; clearing the cache must only slow the build.**
- **Test only the build-matrix configurations that are real compatibility requirements.**
- **Make failures actionable, checks runnable locally, and notify only those who can act.**
- **Measure queue time, time to feedback (percentiles), and separate change failures from infrastructure failures.**
- **Treat AI-generated changes like any other: run specialized agent review early as advisory PR feedback off the critical path,** and encode deterministic standards as blocking checks.
- **Serve AI agents as build-platform users:** programmable interfaces, structured feedback and scoped permissions, never a way around the trusted path.

Source: https://design-principles.info/principles/ci/
