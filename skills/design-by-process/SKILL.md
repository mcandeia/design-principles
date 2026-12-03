---
name: design-by-process
description: Apply when designing, automating or reviewing a recurring engineering workflow such as code review, deployment, access requests, provisioning, onboarding, incident response, credential rotation or decommissioning.
---

# Design by Process

A process is a system with an input, an output, steps, owners, transition conditions and exception handling. Make it explicit and executable, so work moves without someone remembering, chasing or approving each step.

**Why:** An organization cannot scale if every action needs a person to remember, hand off, approve or execute the next step; those dependencies become queues and bottlenecks.

- Define the process separately from the shared engine that executes it and owns state, retries, timeouts and recovery.
- Advance routine transitions automatically and route only judgment to people.
- Make the safe path the easiest and fastest one, and scale safeguards to risk.
- Every workflow advances, completes or fails explicitly; none silently remains blocked.
- Use compensating actions for steps that cannot be made idempotent.
- Use AI to remove steps that existed only because of manual constraints, not to automate them as they are; let it decide inside deterministic, traceable execution.

Source: https://design-principles.info/principles/process/
