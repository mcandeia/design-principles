---
name: design-for-simplicity
description: Apply when deciding whether a problem or requirement is worth solving, choosing a technology or managed service, naming things, simplifying a live system, or when a simple change needs coordination across many parts, approvals or teams.
---

# Design for Simplicity

Keep the complexity the problem requires and remove the complexity the solution adds.

## Decide what exists

- **Validate the problem before designing.** A simple solution to the right problem beats an elegant one to the wrong problem.
- **Challenge requirements whose complexity cost exceeds their value.** Treat them as design inputs, not fixed constraints.
- **Don't simplify past usefulness:** hiding essential details or failing the real problem is as bad as covering every possibility.
- **Optimize for a simple structure, not for what is easy to build now.**
- **Among designs that solve the problem, pick the one with the fewest assumptions, concepts, components and dependencies** (Occam's Razor).
- **Reuse proven libraries, shared components and boring technology; spend novelty only on what is unique to your system.**
- **Transfer complexity you need not own** (e.g. managed services) instead of operating it yourself.

## Shape what remains

- **Separate what does not need to change, fail or scale together.**
- **Prefer convention over configuration:** sensible defaults, explicit config only to deviate.
- **Name things for what they are for.** If you cannot name it clearly, you do not understand it yet.

## Detect and reduce

- **Measure complexity by friction** (teams per change, components touched, test setup, time to a safe change), not code size.
- **Simplify a live system incrementally when users or callers you cannot migrate at once depend on it** (Strangler Fig): bound the area, move behavior, delete the old path. Otherwise migrate callers and delete the old path in the same change.
- **Make operations standardized, repeatable and observable; make failure modes and recovery paths visible when degraded.**
- **When AI writes the implementation, keep contracts, invariants and observable behavior explicit and verifiable.**

## Organization

- **Remove management layers that do not add enough value;** shorter decision paths mean less bureaucracy.
- **Push decisions to the people who understand the problem,** within clear boundaries; escalate only what exceeds a team's scope or carries significant risk.
- **Design teams so most work completes without cross-team coordination.**
- **Give every service, module and workflow a single, unmistakable owner.**
- **Measure outcomes for users and the business, not output volume,** so teams have a reason to remove features and processes.
- **Make shared needs visible across teams and build common solutions** instead of solving the same problem independently.

Source: https://design-principles.info/principles/simplicity/
