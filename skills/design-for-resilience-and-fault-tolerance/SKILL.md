---
name: design-for-resilience-and-fault-tolerance
description: Apply when adding or reviewing timeouts, retries, circuit breakers, hedging, fallbacks, bulkheads, rate limits, backpressure, load shedding, health checks or restart policies, setting RTO/RPO, planning chaos or DR drills, or running an incident review.
---

# Design for Resilience & Fault Tolerance

Treat failure as a normal operating condition: keep it contained, recoverable, and as invisible to users as possible.

## Principles

- **Define an SLO (plus RTO and RPO) first, and size resilience investment to the business impact of failure.** Simplicity stays the default.
- **Start from the risk, then use the simplest mechanism that bounds it.** Don't stack patterns.
- **For each failure mode, pick one response: mask, degrade, contain/reject, or recover.** Consider all three families: something disappears, something saturates, something behaves incorrectly.
- **Fail early and fast; don't hang, retry blindly, or keep working on what can't succeed.**
- **Own recovery inside the service boundary.** Expose only the public failure contract (status codes, deadlines, backoff hints).
- **Isolate by service, resource, tenant/data, and workload** (bulkheads). Keep batch work off latency-sensitive paths.
- **Keep headroom: size for peak plus a buffer, not average.** Failover, retries and hedging all consume capacity.
- **Converge to healthy without a fragile startup order or manual steps.**
- **Restart only when the process itself is unhealthy, never for a down dependency.** Otherwise recover in place with bounded retries and probes.

## Requests

- **Set timeouts from p99 latency and the remaining end-to-end budget, and propagate the deadline, not a static timeout.** Under degradation, skip work instead of waiting longer.
- **Retry only transient failures, only idempotent operations (idempotency key), and only within the remaining deadline.** Use exponential backoff with jitter and honor Retry-After. Fail deterministic errors immediately.
- **Use a circuit breaker per endpoint, model or instance, never one shared across independent dependencies.**
- **Hedge only idempotent calls to independent replicas.**
- **Provide a fallback (cached, stale, default, static, or alternate service) where a degraded answer beats an error.**

## Capacity

- **Rate-limit at several scopes (user, tenant, endpoint, global), and limit units of work (bytes, query cost, tokens) when request cost varies.** Return 429 with Retry-After.
- **Apply backpressure through bounded queues, credits, or pull-based consumption.**
- **Shed low-priority and already-expired requests first, returning 503 with Retry-After.**

## Operations

- **Keep liveness shallow and local, readiness and monitoring deep, and add a startup check for slow initialization.**
- **Run chaos experiments with a steady-state hypothesis, limited blast radius and a predefined abort condition.** Inject slow, partial and asymmetric failures, not just kills.
- **Codify, version and regularly rehearse failover, restore and restart procedures, led by operators who have practiced them.**
- **Run incident reviews as a blameless process that ends only when actions are closed.** Build an evidence-based timeline, compare to targets, look for root causes across dimensions with priority on architectural fixes, and analyze patterns across incidents.

Source: https://design-principles.info/principles/resiliency/
