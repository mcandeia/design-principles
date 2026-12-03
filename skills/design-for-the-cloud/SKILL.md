---
name: design-for-the-cloud
description: Apply when choosing cloud service, compute, database, tenancy or deployment models, writing Infrastructure as Code, designing multi-tenant isolation, deciding single vs multi-region or multi-cloud, setting production access and network exposure, or reviewing infra pipelines and provisioning.
---

# Design for the Cloud: Modern Infrastructure

Treat infrastructure as disposable, declarative code, and pick each model deliberately per part of the system.

## Cloud-native defaults

- **Express everything (infra, config, policy) as versioned, reviewed code deployed by pipelines.**
- **Let each service own its infrastructure end to end.** Nothing is requested from another team.
- **Replace instances with tested, versioned images instead of patching them,** except stateful resources. Treat instances as disposable cattle.
- **Make manual production operations impossible.** No SSH, console bypasses or laptop scripts; developers change prod only through code and pipelines.
- **Instrument logs, traces and metrics that outlive instances.**

## Model selection

- **Match each part of the system to its own service, compute, database, tenancy and deployment model.** Don't force one model everywhere.
- **Default to the highest managed abstraction, and drop down only for a real constraint** (compliance, custom kernel, sustained cost, specialized hardware). Know what the shared-responsibility line leaves you to operate.
- **Start serverless and switch to provisioned when load becomes sustained and cheaper.** Functions suit event-driven work, not long-running or stateful work.
- **Pick the database engine per data shape, and weigh cold starts, per-request pricing, and cross-region write latency.**
- **Treat lock-in as a conscious trade.** Keep core logic portable and provider code in thin adapters.
- **Start in a single region across multiple AZs.** Go multi-region for disaster recovery as a full architecture decision; go multi-cloud only when strong requirements justify it.

## Multi-tenancy

- **Default to pooled logical isolation, and provision dedicated environments via IaC when a tenant requires it.**
- **Establish tenant identity at the entry point, propagate it immutably, and enforce isolation on every request, query and trust boundary.** Use row-level security, per-tenant keys, tenant-aware audit logs, and regular isolation tests.
- **Enforce per-tenant limits, quotas and rate limits, and for LLM work enforce them during execution, not only at admission.**
- **Automate hotspot detection and tenant rebalancing.**

## Infrastructure as Code

- **Declare the desired end state and relationships, not steps or ordering.** Let the engine build the dependency graph and reconcile drift.
- **Compose reusable modules and resolve dependencies via discovery (tags, outputs, shared state), never hardcoded IDs.**
- **Keep every apply idempotent.**
- **Use Git as the source of truth, with controllers that reconcile on merge (GitOps).**

## Operations

- **Automate deprovisioning with the same rigor and safeguards as provisioning.**
- **Let applications consume only production infrastructure, never infra dev or staging.**
- **Run IaC pipelines and state as production:** encrypted, locked, audited, least-privilege, monitored, on-call.
- **Make resources private by default, with no "temporarily open" exceptions,** and use IAM roles instead of long-lived keys.
- **Restart systems on a schedule to prove they recover.**

Source: https://design-principles.info/principles/cloud/
