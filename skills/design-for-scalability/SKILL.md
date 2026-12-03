---
name: design-for-scalability
description: Apply when a system must handle more users, data, or traffic, or when choosing between vertical and horizontal scaling, adding autoscaling, queues or workers, choosing partition keys, read replicas or sharding, coordinating workflows, isolating tenants, or reviewing a design for state or coupling that blocks scale-out.
---

# Design for Scalability

Make growth repeatable: build from units that can be replicated, distributed or partitioned without redesigning the whole.

## Principles

- **Identify the dimension that is growing (requests, data, features) and the current bottleneck before scaling.** Relieve that constraint, then find the next one.
- **Optimize the unit of work (algorithm, query, payload) before adding capacity.**
- **Keep workers stateless and interchangeable, with state externalized to databases, object storage, caches or durable queues.** No sticky sessions, no shared mutable state.
- **Design for horizontal scaling early, but scale out only when needed.** Scale vertically until one machine hits its practical limit.
- **Automate every repetitive human step** (provisioning, deploys, recovery, approvals).
- **Split modularly so each part scales independently (Scale Cube: duplicate on X, split by function on Y, partition data on Z).**
- **Plan capacity for degraded operation, and distribute or isolate shared dependencies.** Adding nodes doesn't remove a shared database, control plane or network path as a SPOF.
- **Keep a clear evolution path (boundaries, replaceable components, migration paths) rather than every mechanism up front.**

## Work distribution

- **Spread synchronous work evenly via a load balancer, and push bursty, slow or deferrable work through a queue that workers pull from.**
- **Treat a growing queue as a capacity shortage.** Monitor depth and latency, and use retries with backoff plus dead-letter queues.
- **Under overload, apply backpressure, rate limiting and load shedding.** Refuse work rather than accept more than you can process.
- **Autoscale on the right signal; scale up fast, scale down gradually.** Autoscaling grows only stateless compute and must not hide the real bottleneck.
- **Use orchestration when the workflow needs explicit state, choreography when independence matters more.** Keep business logic out of the orchestrator.

## Data

- **Choose the data store and model from the access pattern on day one.**
- **Use read replicas to scale reads only, and send consistency-sensitive reads to the primary.**
- **Pick partition keys that spread both storage and load evenly.** Avoid hotspots.
- **For analytics, use columnar files on object storage, partition for pruning, and scale compute with query pressure.**
- **Choose consistency per business risk (strong for money and inventory, eventual for feeds), and provide read-your-own-writes where users edit.**
- **Give each service its own data.** Read across services via APIs or events, never shared SQL.
- **Prefer local transactions, sagas, idempotent operations, optimistic concurrency or single-writer partitions over distributed transactions and locks.** Make event consumers idempotent and deduplicate.

## Anti-patterns and tenants

- **Break synchronous call chains with batching, caching or async messaging, and fail fast with circuit breakers.**
- **Give every retry policy backoff with jitter, a hard retry budget and a circuit breaker.**
- **Enforce per-tenant rate limits, detect noisy neighbors, and move heavy tenants to dedicated infrastructure.**

Source: https://design-principles.info/principles/scalability/
