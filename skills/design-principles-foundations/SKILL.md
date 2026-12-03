---
name: design-principles-foundations
description: Apply when framing an architecture decision or trade-off, deciding whether to write new code or add a dependency, choosing an architectural style or quality priorities, designing the failure path, or accepting AI-generated code or designs.
---

# Software Design Foundations: Decisions and Trade-offs

Make conscious trade-off decisions in context, writing the least code that delivers real value.

## Value and code

- **Justify work by the value it creates or cost it cuts;** argue for quality in business terms.
- **Before writing code, ask whether the feature is needed; before adding a dependency, whether the standard library suffices; before abstracting, whether duplication is a real problem.**
- **Assemble the full context** (budget, team, legacy, regulation, market) before committing to a decision.

## Architecture

- **Defer decisions that need not be made yet; keep options open.**
- **Make changes as early as possible;** a change costs far more after release than in design.
- **Derive the architecture from functional and non-functional requirements.**
- **Choose a profile of qualities** (scalability, resilience, security, performance, availability, testability, visibility) **for the context, and state what you sacrifice.**
- **Make stakeholders' differing priorities visible and agree on what matters most.**
- **Design the failure path alongside the happy path:** failed dependencies, traffic surges, bad data, human error.
- **Pick an architectural style whose strengths match your critical requirements and whose costs you can afford.**

## AI

- **Express intent, constraints and edge cases precisely when delegating to a model.**
- **Apply the same principles to AI-generated systems:** coupling, complexity, security boundaries, blast radius and observability still apply.
- **Question AI proposals' assumptions and fit to your context.**
- **Trust verified evidence** (tests, validations, observable outcomes, independent checks), **not the agent; scale verification with its autonomy.**

## Organization

- **Shape team boundaries to match the architecture you want** (Conway's Law).
- **Give cross-functional teams full lifecycle ownership:** build it, run it, maintain it.
- **Build shared foundations once on a platform with paved paths.**
- **Automate build, review, integration, deployment, monitoring and rollback.**

Source: https://design-principles.info/introduction/
