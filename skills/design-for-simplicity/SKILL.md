---
name: design-for-simplicity
description: Apply when adding a feature, option, layer, abstraction, dependency or new technology; when reviewing a diff that grows a system's surface; when simplifying an existing system; or when a simple change needs coordination across many parts or teams.
---

# Design for Simplicity

Keep the complexity the problem requires and remove the complexity the solution adds.

## Decide what exists

- **Validate the problem before designing.** A simple solution to the right problem beats an elegant one to the wrong problem.
- **Challenge requirements whose complexity cost exceeds their value.** Treat them as design inputs, not fixed constraints.
- **Justify every feature, option, layer, dependency and special case, or remove it.**
- **Among designs that solve the problem, pick the one with the fewest assumptions, concepts, components and dependencies** (Occam's Razor).
- **Design the vital few capabilities well before the long tail.** Do not let the last 20% of value create 80% of the complexity.
- **Don't build for scale, use cases or extension points you don't have yet.** Document likely bottlenecks; implement when the need is real.
- **Reuse proven libraries, shared components and boring technology; spend novelty only on what is unique to your system.**
- **Transfer complexity you need not own** (e.g. managed services) instead of operating it yourself.

## Place what remains

- **Contain essential complexity behind clear interfaces, in one intentional home.** Never spread it across components.
- **Give each module one clear responsibility, high cohesion and minimal coupling.** Depend on what a component promises, not how it works.
- **Encapsulate: expose only what callers need.**
- **Separate what does not need to change, fail or scale together.**
- **Keep only layers whose value justifies their cost.**
- **Make only the parts with expected variation flexible; keep the rest straightforward.**
- **Prefer convention over configuration:** sensible defaults, explicit config only to deviate.

## Code

- **Name things for what they are for.** If you cannot name it clearly, you do not understand it yet.
- **Prefer boring, direct code over clever code:** shallow nesting, explicit behavior, no hidden side effects, small functions.
- **Abstract on the third occurrence, not the first or second.** A wrong abstraction costs more than duplication.

## Detect and reduce

- **Measure complexity by friction** (teams per change, components touched, test setup, time to a safe change), not code size.
- **Trace complexity to its source** (boundaries, ownership, dependencies, requirements) before simplifying symptoms.
- **Simplify incrementally while the system serves users** (Strangler Fig): bound the area, move behavior, delete the old path.
- **Make operations standardized, repeatable and observable; make failure modes and recovery paths visible when degraded.**
- **Resolve open alternatives instead of keeping options, implementations and compatibility layers alive; standardize what need not differ.**
- **When AI writes the implementation, keep contracts, invariants and observable behavior explicit and verifiable.**

Source: https://design-principles.info/principles/simplicity/
