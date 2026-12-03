---
name: designing-development-lifecycle-processes
description: Apply when designing, automating, or reviewing an engineering workflow such as code review, deployment, access requests, provisioning, onboarding, incident response, restore, credential rotation, or decommissioning.
---

# Designing Development Lifecycle Processes

Turn recurring engineering work into explicit, self-service, executable processes that move work without people chasing it.

## Foundations

- **Make every process explicit: input, output, steps, responsibilities, transition conditions, exception handling.**
- **Replace runbooks for routine operations with executable workflows.** Keep runbooks for exceptional situations.
- **Define the process separately from the platform that executes it.**
- **Engineer important processes with the same rigor as software.**

## Design Principles

- **Keep the interface light (chat, CLI, form) and the backend reliable: track, enforce policy, assign ownership, record.**
- **Make the safe path the easiest and fastest one.**
- **Optimize the end-to-end flow, including waiting and handoffs, not individual steps.**
- **Model the process as a state machine; advance routine transitions automatically, route only judgment to people.**
- **Separate policy (constraints, authority, required evidence) from execution.**
- **Treat human intervention as an exception, but keep owners, escalation paths, and control of the rules.**
- **Scale safeguards to risk: automated checks for routine work, stronger validation or authorization for risky or irreversible actions.**
- **Design the exception path with timeouts, retries, escalation, and recovery so every workflow advances, completes, or fails explicitly.**

## Best Practices

- **Define processes as code: versioned, reviewed, tested, deployed.**
- **Test failure paths: failed steps, missing inputs, interruption, retries, escalation.**
- **Persist state and make steps idempotent; use compensation where idempotency is impossible.**
- **Make current state observable and history traceable: who or what did each step and why.**
- **Measure outcomes (lead time, waiting time, failure rate, recovery time, share needing humans), not step counts.**
- **Give every important process an owner who improves or retires it.**
- **Give critical processes a support path and a pre-built, audited emergency bypass.**
- **Make lifecycle work standard and self-service: least-privilege temporary access that expires, automated credential rotation, exercised disaster recovery, decommissioning.**

## AI

- **Use a DSL for process definition and a shared engine for state, retries, timeouts, and recovery.**
- **Let AI make bounded, context-aware decisions inside deterministic, traceable execution.**
- **Scale verification as fast as AI scales output.**

Source: https://design-principles.info/principles/process/
