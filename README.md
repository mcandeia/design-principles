# design-principles

Agent skills compiled from [design-principles.info](https://design-principles.info/): one small, self-contained rule set per principle page.

Each skill lives in `skills/<name>/SKILL.md`.

The set is complementary to [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills): rules pstack already covers were removed, and where the two conflicted, pstack's version was kept.

## Skills

- [`anti-slop-machine`](skills/anti-slop-machine/SKILL.md) — Audit every generated patch and line of code against the user's literal session prompt as ground truth to eliminate unnecessary complexity.
- [`design-by-ai`](skills/design-by-ai/SKILL.md) — Apply when building or productionizing an LLM agent, exposing capabilities to agents, generating code or tests with AI, or deciding what keeps AI-generated code under control.
- [`design-by-humans`](skills/design-by-humans/SKILL.md) — Apply when a decision is shaped by people more than technology, such as prioritization, quick fixes, reuse, reviews and post-mortems, team boundaries, ownership, incentives, metrics, or how engineers use AI.
- [`design-by-principles`](skills/design-by-principles/SKILL.md) — Apply when making or reviewing a design or architecture decision, weighing quality trade-offs, deciding what to decide now versus defer, taking on technical debt, or deviating from a principle.
- [`design-by-process`](skills/design-by-process/SKILL.md) — Apply when designing, automating or reviewing a recurring engineering workflow such as code review, deployment, access requests, provisioning, onboarding, incident response, credential rotation or decommissioning.
- [`design-by-structural-principles`](skills/design-by-structural-principles/SKILL.md) — Apply when deciding where code belongs or which component owns a requirement, splitting or merging modules, designing a plugin or extension mechanism, or deciding where contracts live and where implementations are constructed.
- [`design-for-developers`](skills/design-for-developers/SKILL.md) — Apply when designing or reviewing an internal developer platform, its abstractions and self-service interfaces, pre-merge validation, governance enforcement, AI on the platform, or how platform success is measured.
- [`design-for-high-availability`](skills/design-for-high-availability/SKILL.md) — Apply when setting an availability target, adding redundancy, replicas or failover, choosing multi-zone or multi-region, changing a live system, adding an AI fallback, or hunting single points of failure.
- [`design-for-performance`](skills/design-for-performance/SKILL.md) — Apply when setting latency or throughput targets, optimizing a slow path, adding caching, batching or async work, tuning LLM latency or capacity, load testing, or reviewing a change on a hot path.
- [`design-for-resiliency`](skills/design-for-resiliency/SKILL.md) — Apply when adding or reviewing timeouts, retries, circuit breakers, fallbacks, bulkheads, rate limits, backpressure, load shedding, health checks or restart behavior, planning chaos experiments, or running an incident review.
- [`design-for-scalability`](skills/design-for-scalability/SKILL.md) — Apply when a system or organization must absorb more users, data, traffic or teams, or when choosing a scaling strategy, autoscaling, queues, partition keys, replicas or sharding, cross-service consistency, or tenant isolation.
- [`design-for-security`](skills/design-for-security/SKILL.md) — Apply when designing or reviewing data classification, network boundaries, environments, the path to production and dependency intake, production access, secrets, untrusted input, data flowing through AI models and agents, or vulnerability and incident response.
- [`design-for-simplicity`](skills/design-for-simplicity/SKILL.md) — Apply when deciding whether a problem or requirement is worth solving, choosing technology or managed services, naming things, simplifying a live system, or when a simple change needs many parts, approvals or teams.
- [`design-for-testability`](skills/design-for-testability/SKILL.md) — Apply when designing a component's dependencies and boundaries, choosing test levels or release gates, fixing flaky or slow suites, testing async, distributed or legacy code, or using AI to generate or select tests.
- [`design-for-the-cloud`](skills/design-for-the-cloud/SKILL.md) — Apply when choosing cloud service, compute, database, tenancy or region models, writing Infrastructure as Code, designing multi-tenant isolation, or controlling how production changes and network exposure happen.
- [`design-for-trust`](skills/design-for-trust/SKILL.md) — Apply when designing or reviewing authentication, authorization, sessions, service-to-service identity, tokens, IAM policies, federation (OIDC, SAML, OAuth), secrets distribution and rotation, or any decision whether to trust a request.
- [`design-for-visibility`](skills/design-for-visibility/SKILL.md) — Apply when adding logs, metrics, traces or events, designing error responses, adding real-user or synthetic monitoring, defining SLOs, dashboards or alerts, choosing sampling and retention, or building telemetry platforms and AI-assisted investigation.
- [`design-to-be-built`](skills/design-to-be-built/SKILL.md) — Apply when designing or reviewing a CI pipeline, build configuration, merge policy, artifact publishing and retention, build security or build performance, including CI used by AI agents.
- [`design-to-be-operated`](skills/design-to-be-operated/SKILL.md) — Apply when defining SLIs, SLOs or error budgets, deciding what pages on-call, writing runbooks, designing production access or Day 2 operations, debugging production, responding to an incident, or giving AI agents operational roles.
- [`design-to-be-released`](skills/design-to-be-released/SKILL.md) — Apply when designing or reviewing deployment, release definitions, rollout strategy, promotion gates, rollback, configuration and secrets delivery, GitOps, or recovery after a bad deploy.

Install: copy or symlink `skills/*` into `~/.claude/skills/`.
