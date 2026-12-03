---
name: design-by-principles
description: Apply when making or reviewing a design or architecture decision, choosing an architectural style or quality priorities, scoping a change that crosses team or service boundaries, tempted by a shortcut or "clean it up later", deciding what to decide now versus defer, deviating from a principle, or using AI to propose a design.
---

# Design by Principles

Make deliberate design decisions before accumulated complexity makes them for you.

## Mindset

- **Treat every decision as design,** from naming a variable to choosing infrastructure; small choices ripple across the system and the organization, so design is everyone's responsibility.
- **Align every change with an agreed system vision,** not only local reasonableness.
- **Design for the whole system, not your ticket, team or service boundary;** go into others' territory when the system needs it.
- **Start from the real context:** business, customers, budget, people, existing stack, legacy and constraints.
- **Choose what serves the system over time, not the easiest option today.**

## Architecture

- **Derive the architecture from functional and non-functional requirements;** pick a style whose strengths match the critical requirements and whose costs you can afford.
- **Choose a profile of qualities** (scalability, resilience, security, performance, availability, testability, visibility) **for the context, and state what you sacrifice.**
- **Design the failure path alongside the happy path:** failed dependencies, traffic surges, bad data, human error.
- **Invest design where change is expected:** strong boundaries, abstractions and tests for volatile areas; keep stable areas simple.
- **Decide early what is expensive to retrofit or reverse** (communication, where state lives, failure handling, security); defer capacity and sophistication.
- **Take technical debt only when it is explicit, bounded, justified and scheduled for revisit.**

## Making and living with decisions

- **Make trade-offs explicit when communicating a design.**
- **Deviate from a principle only deliberately:** know what it protects, why your context differs, and document the exception.
- **Plan lightly before implementing:** direction, constraints, steps.
- **Stop designing when further passes are speculative or add more complexity than value.**
- **State requirements as MUST / SHOULD / MAY (RFC 2119)** so preferences and obligations are not confused.
- **Record the why in an ADR:** context, decision, rejected alternatives, accepted consequences.
- **Revisit decisions when the context changes, through small safe changes rather than a rewrite.**

## With AI

- **Give AI your context; you stay responsible for fitting its ideas to reality.**
- **Keep useful prompts with ADRs as design context, not as a substitute for them.**

Source: https://design-principles.info/principles/design/
