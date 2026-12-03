---
name: design-by-structural-principles
description: Apply when deciding where code belongs, splitting or merging modules, deciding which component owns a requirement, designing a plugin or extension mechanism, or deciding where contracts live and where implementations get constructed.
---

# Design by Structural Principles

Structure the system so a change stays local: separate concerns, give each one owner, extend without modifying, and point dependencies at the core.

## Separation of Concerns

- **Separate concerns at every scale, from functions and classes to modules and services.**
- **Give every boundary an explicit contract** of what it provides, so neither side relies on hidden assumptions or shared internals.

## Single Responsibility (SRP)

- **Use SoC to decide what to separate and SRP to decide who owns each responsibility.**
- **Define each responsibility by what the component does, which decisions belong to it, and where its boundary ends,** so every requirement has an obvious home.
- **Give each component one reason to change, tied to one group of stakeholders.** A responsibility is a coherent reason to evolve, not an operation; several related operations can share one.
- **Split a component when unrelated stakeholders' requests change it.**

## Open-Closed (OCP)

- **Let the core work against a contract without knowing which implementation is behind it.**
- **Prefer composition over inheritance for extension;** components can be replaced or combined without reshaping class hierarchies.
- **At system scale, grow through plugins on predefined extension points;** each plugin implements its own behavior, not the core.
- **Let each extension describe its own capabilities and requirements** instead of making the framework handle every special case.
- **Keep the framework generic:** discovery, schema validation, policy enforcement and a thin registry for wiring; no extension-specific logic in the center.

## Dependency Inversion (DIP)

- **Treat as a detail anything replaceable without changing the business rules** (a database, a framework, an external service).
- **Let the core define the contracts it needs; details implement them,** so source dependencies point toward the core.
- **Inject implementations from outside, assembled in a composition root** (by hand or with a DI framework); never construct them inside business logic.

Source: https://design-principles.info/principles/structure/
