---
name: design-by-structural-principles
description: Apply when deciding where code belongs, splitting or merging modules, adding a new variant or format to existing code, wiring a database/framework/vendor into business logic, or reviewing a diff that adds a conditional on kind or a technical dependency to the core.
---

# Design by Structural Principles

Structure the system so a change stays local: separate concerns, give each one owner, extend without modifying, and point dependencies at the core.

## Separation of Concerns

- **Put business rules, presentation, storage and integration in distinct components**, at every scale from function to service.
- **Keep what changes together together.** Each separated unit must be cohesive around one purpose; separation must not become fragmentation.
- **Give every boundary an explicit contract** of what it provides, so neither side relies on hidden assumptions or shared internals.

## Single Responsibility (SRP)

- **Give each component one reason to change, tied to one group of stakeholders.** Several related operations can share one responsibility.
- **Split a component when unrelated stakeholders' requests change it.**

## Open-Closed (OCP)

- **Add new behavior as a new implementation of an interface, not as another `if kind == ...` in the core.**
- **Prefer composition over inheritance for extension.**
- **Grow systems through plugin extension points; let each extension describe its own capabilities and requirements.**
- **Keep the framework generic:** discovery, schema validation, policy enforcement and a thin registry; no extension-specific logic in the center.
- **Add extension points only when variation is real or visible,** not for hypothetical requirements.

## Dependency Inversion (DIP)

- **Keep the core (business rules) independent of details** (databases, frameworks, external services): a detail is anything replaceable without changing the rules.
- **Let the core define the contracts it needs; details implement them,** so source dependencies point toward the core.
- **Phrase contracts in business needs** ("send a notification"), not technology ("send an email via X").
- **Abstract only dependencies that may change,** not every dependency.
- **Inject implementations from outside via a composition root** (Dependency Injection); never construct them inside business logic.
- **Keep SQL, framework annotations and vendor SDK calls out of domain code.**
- **Test the core against stubs or mocks of its contracts, without infrastructure.**

Source: https://design-principles.info/principles/structure/
