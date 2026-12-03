---
name: design-by-principles
description: Apply when making or reviewing a design or architecture decision, scoping a change that crosses team or service boundaries, tempted by a shortcut or "clean it up later", deciding what to build now versus defer, deviating from a principle, or using AI to propose a design.
---

# Design by Principles

Make deliberate design decisions before accumulated complexity makes them for you.

## Mindset

- **Align every change with an agreed system vision,** not only local reasonableness.
- **Design for the whole system, not your ticket, team or service boundary;** go into others' territory when the system needs it.
- **Start from the real context:** business, customers, budget, people, existing stack, legacy and constraints.
- **Model the business:** name and shape code after domain concepts, with guarantees matching their business meaning (DDD).

## Keep complexity under control

- **Choose what serves the system over time, not the easiest option today.**
- **Treat simplicity as the first principle;** accept the problem's complexity and eliminate the complexity you add.
- **Build only what is needed now (YAGNI); earn each level of sophistication with an actual constraint.**
- **Before optimizing, ask whether the thing should exist;** delete, simplify and merge first, then optimize only what measurably matters.
- **Absorb complexity inside the system so consumers don't:** sensible defaults, automatic recovery, clear errors.

## Design with purpose

- **Invest design where change is expected:** strong boundaries, abstractions and tests for volatile areas; keep stable areas simple.
- **Decide early what is expensive to retrofit or reverse** (communication, where state lives, failure handling, security); defer capacity and sophistication.
- **Fix causes, not symptoms;** keep asking why before adding a workaround.
- **Build clean enough today and refactor continuously as part of normal work.** Take technical debt only when explicit, bounded, justified and scheduled for revisit.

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
- **Use AI to plan, widen the design space and critique the design before it generates code.**
- **Keep useful prompts with ADRs as design context, not as a substitute for them.**

Source: https://design-principles.info/principles/design/
