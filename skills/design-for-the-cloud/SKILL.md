---
name: design-for-the-cloud
description: Apply when choosing cloud service, compute, database, tenancy or deployment models, writing Infrastructure as Code, designing multi-tenant isolation, deciding single vs multi-region, hybrid, edge or multi-cloud, setting production change paths and network exposure, or reviewing infra pipelines and provisioning.
---

# Design for the Cloud

Treat infrastructure as disposable, declarative code, and pick each model deliberately per part of the system.

## Cloud-native defaults

- **Express everything (infra, config, policy) as versioned, reviewed code deployed by pipelines.**
- **Let each service own its stack end to end** (database, queues, storage, IAM, monitoring) instead of requesting it from horizontal infrastructure teams.
- **Replace instances with tested, versioned images instead of patching them,** except stateful resources. Treat instances as disposable cattle.
- **Make manual production changes impossible on the normal path:** provisioning, rotation, deployment and rollback flow through versioned automation, with no SSH, pipeline-bypassing consoles or laptop scripts. Any emergency or ad hoc access stays a separate audited, temporary path.
- **Instrument logs, traces and metrics that outlive instances.**

## Model selection

- **Match each part of the system to its own service, compute, database, tenancy and deployment model.** Don't force one model everywhere.
- **Default to the highest managed abstraction, and drop down only for a real constraint** (compliance, custom kernel, sustained cost, specialized hardware). Know what the shared-responsibility line leaves you to operate.
- **Use containers as the portable deployable unit, VMs when you need OS, kernel or driver control, and Kubernetes only when fleet orchestration is worth its operational cost.**
- **Start serverless and switch to provisioned when load becomes sustained and cheaper.** Functions suit event-driven work, not long-running or stateful work.
- **Pick the database engine per data shape; prefer engines that separate storage from elastic compute,** and weigh cold starts, per-request pricing, and cross-region write latency.
- **Treat lock-in as a conscious trade.** Keep core logic portable and provider code in thin adapters.
- **Start in a single region across multiple AZs.** Go multi-region for disaster recovery as a full architecture decision; go multi-cloud only when strong requirements justify it.
- **For hybrid or edge workloads, decide explicitly what runs locally, what syncs to the cloud, and what must work offline.**

## Multi-tenancy

- **Default to pooled logical isolation, and provision dedicated environments via IaC when a tenant requires it;** choose shared schema, schema per tenant or database per tenant by isolation need versus density.
- **Establish tenant identity at the entry point, propagate it immutably, and enforce isolation on every request, query and trust boundary.** Use row-level security, per-tenant keys, tenant-aware audit logs, and regular isolation tests.
- **Enforce per-tenant limits, quotas and rate limits, and for LLM work enforce them during execution, not only at admission.**

## Infrastructure as Code

- **Declare the desired end state and relationships, not steps or ordering.** Let the engine build the dependency graph and reconcile drift, continuously (controllers) or on demand (apply).
- **Compose reusable modules and resolve their dependencies via discovery (tags, published outputs, shared state), never hardcoded IDs.**
- **Keep Git as the source of truth for desired state.**

## Operations

- **Automate deprovisioning with the same rigor and safeguards as provisioning.**
- **When building foundational infrastructure in-house (platforms, meshes, ML serving), let applications consume only its production, never its dev or staging;** promote infra changes to infra-prod first.
- **Run IaC pipelines and state as production:** encrypted, locked, audited, least-privilege, monitored, on-call.
- **Make resources private by default, with no "temporarily open" exceptions,** and use IAM roles instead of long-lived keys.
- **Restart systems on a planned schedule to clear hidden state and rehearse recovery.**

Source: https://design-principles.info/principles/cloud/
