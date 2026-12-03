---
name: design-for-resiliency
description: Apply when adding or reviewing timeouts, retries, circuit breakers, hedging, fallbacks, bulkheads, redundancy, replication, rate limits, backpressure, load shedding, health checks or restart behavior, setting RTO/RPO, planning chaos experiments or failover rehearsals, or running an incident review.
---

# Design for Resiliency

Treat failure as a normal operating condition: keep it contained, recoverable, and as invisible to users as possible.

## Principles

- **Define an SLO (plus RTO and RPO) first, and size resilience investment to the business impact of failure.** Simplicity stays the default.
- **Aim for resilience everywhere; reserve fault tolerance (zero visible disruption) for the few critical paths where any disruption is unacceptable.**
- **Start from the risk, then use the simplest mechanism that bounds it.** Don't stack patterns.
- **For each failure mode, pick one response: mask, degrade, contain/reject, or recover.** Consider all three families: something disappears, something saturates, something behaves incorrectly.
- **Fail early and fast; don't hang, retry blindly, or keep working on what can't succeed.**
- **Own recovery inside the service boundary.** Expose only the public failure contract (status codes, deadlines, backoff hints).
- **Isolate by service, resource, tenant/data, and workload** (bulkheads). Keep batch work off latency-sensitive paths.
- **Remove single points of failure with redundant instances and replicated state,** spreading them across geographic failure domains when availability, DR or regulatory targets require it.
- **Keep headroom: size for peak plus a buffer, not average.** Failover, retries and hedging all consume capacity.
- **Converge to healthy without a fragile startup order or manual steps.**
- **When a failure occurs, restart only if the process itself is unhealthy or can't guarantee its invariants, not to repair a down dependency.** Otherwise keep it alive and recover in place with bounded retries and probes.
- **Treat technical debt as resilience debt:** what is hard to change is also hard to diagnose and recover.

## Requests

- **Set timeouts from p99 latency and the remaining end-to-end budget, and propagate the deadline, not a static timeout.** Under degradation, skip work instead of waiting longer.
- **Retry only transient failures, only idempotent operations (idempotency key), and only within the remaining deadline.** Use exponential backoff with jitter and honor Retry-After. Fail deterministic errors immediately.
- **Use a circuit breaker per endpoint, model or instance, never one shared across independent dependencies.**
- **Hedge only idempotent calls to independent replicas.**
- **Provide a fallback (cached, stale, default, static, or alternate service) where a degraded answer beats an error.**

## Capacity

- **Rate-limit at several scopes (user, tenant, endpoint, global), and limit units of work (bytes, query cost, tokens) when request cost varies.** Return 429 with Retry-After.
- **Apply backpressure through bounded queues, credits, or pull-based consumption; shed low-priority and already-expired requests first** with 503 and Retry-After.

## Operations

- **Keep liveness shallow and local, readiness and monitoring deep, and add a startup check for slow initialization.**
- **Run chaos experiments with a steady-state hypothesis, limited blast radius and a predefined abort condition.** Inject slow, partial and asymmetric failures, not just kills.
- **Codify, version and regularly rehearse failover and restart procedures, led by operators who have practiced them.**
- **Run each incident review from a shared template** (timeline, evidence, root cause, actions, owners, dates) **as a process with a maximum duration that ends only when its actions are closed;** compare against targets, prioritize architectural fixes, and look for patterns across incidents.

Source: https://design-principles.info/principles/resiliency/
