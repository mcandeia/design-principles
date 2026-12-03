---
name: design-for-developers
description: Apply when designing or reviewing an internal developer platform, its abstractions, self-service capabilities, developer interfaces (portal, CLI, API), pre-merge validation, governance enforcement, AI on the platform, or how to measure platform success.
---

# Design for Developers

Shift down: the platform absorbs shared operational burden and encodes governance into the default path, so teams own products without rebuilding foundations.

## Governance and Abstraction

- **Build a common platform foundation from the start, whatever the organization's size.**
- **Make secure the default, not the result of review.** Exceptions must be explicit and controlled.
- **Encode policy as code and automated gates that every service inherits.**
- **Model what developers need, not how it is built.** Keep the developer contract stable while the implementation changes underneath.
- **Derive abstractions from how the organization actually works.** There is no universal model.
- **Offer capabilities as composable, opinionated building blocks.** Narrow broad cloud services to the organization's common patterns.
- **Make standards, security, and compliance fields in the model.** Declared requirements (data class, SLO) propagate as architectural constraints.
- **Make service interactions explicit: who talks to whom, through which channel, under which contract.**
- **Model path-to-production processes as composable platform objects.**

## Architecture

- **Reconcile declared intent with a control plane that validates policy, provisions, and corrects drift.**
- **Ship production-grade building blocks with security, monitoring, backups, and resilience built in.** Never a bare primitive.
- **Provide paved paths for common needs and a contribution pattern so teams add reusable blocks.**
- **Prefer logical boundaries (namespaces, labels, policies, roles) over physical ones (accounts, VPCs, clusters).**
- **Stay opinionated, modular, and extensible so special needs extend the platform instead of bypassing it.**

## Developer Experience

- **Make infrastructure self-service through one command or config; no tickets.**
- **Expose one model through every interface with the same objects, permissions, and state.**
- **Provide pre-merge validation in real platform conditions:** local runs, a direct cloud inner loop where security allows it, otherwise feature-branch deploys through the standard pipeline.
- **Provide ephemeral environments with isolation, quotas, and automatic cleanup.**
- **Feed AI the platform's shared model, and have every AI review finding carry a concrete fix the developer can accept or reject.**
- **Turn organizational practices into explicit, standardized, enforceable platform capabilities** so AI can act as an operator, not just an assistant.

## Operating and Measuring

- **Run the platform as a product with a roadmap, versioning, and support, and as a Tier 1 service with on-call, SLOs, and error budgets.**
- **Earn voluntary adoption before any mandate.**
- **Measure time to first production-ready service, developer trust surveys, governance coverage, and the four DORA metrics together.**
- **Drop any metric that cannot change the roadmap.**

Source: https://design-principles.info/principles/platform/
