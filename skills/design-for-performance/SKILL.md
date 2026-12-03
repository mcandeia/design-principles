---
name: design-for-performance
description: Apply when setting latency or throughput targets, profiling or optimizing a slow path, adding a cache, batching, pooling or async work, designing APIs or data access for speed, tuning LLM latency or capacity, load testing, or reviewing a change that touches a hot or critical path.
---

# Design for Performance

Define the workload and a percentile objective, measure where time goes, remove unnecessary work, then optimize the actual bottleneck.

## Targets

- **State SLOs as a user-visible outcome plus a percentile (p95/p99/p999) plus a load condition.** Averages hide the tail: design for the tail when it matters to users, and never set a latency target without a throughput or concurrency target.
- **Keep headroom; never run permanently near saturation.**
- **Meet the required performance with no more resources than necessary, and stop spending on latency once further gains no longer justify the cost.**
- **Engineer security and performance together instead of trading one away; keep performance inside the envelope reliability sets.**

## Method

- **Optimize only proven hot paths, and isolate the resulting complexity behind a clean interface.**
- **Fix performance before scaling.** Scaling should multiply good performance, not mask bad performance.
- **Put latency budgets, load tests and regression checks in design and CI.** Load test until saturation to find the operating envelope.

## Techniques

- **Eliminate unnecessary work first:** redundant queries, recomputation, serialization, unused results, I/O. Prefer lazy evaluation and pagination.
- **Amortize fixed costs with batching, pooling and connection reuse, within the latency budget.**
- **Reuse work with caching and memoization, and make freshness, invalidation and stampede handling explicit.**
- **Use the cheapest representation that works:** fewer fields, compact serialization, compression, lower precision.
- **Pick the algorithm and data structure for the access pattern.**
- **Overlap independent work (pipelining, async I/O, concurrency) and stream results to cut time to first result.**
- **Make synchronous only what the user must wait for, and move the rest to queues or background work.**
- **Use bounded queues with backpressure, and size pools from capacity, service time and downstream limits, validated under load.**
- **Hedge only idempotent reads, and only the tail.**

## Data, network, architecture

- **Index real access patterns, kill N+1 queries, read execution plans, and pool database connections.**
- **Keep the hot working set in memory, and prefer sequential, localized I/O.**
- **Batch round trips, trim payloads, and shape APIs to minimize total client, network and backend work.**
- **Co-locate chatty services, avoid unnecessary service boundaries on tight-latency paths, and serve users from nearby locations (CDN, edge) with routing that fails over.**
- **Keep external dependencies off the critical path through caching or background calls, and use strict timeouts and fallbacks where they must stay synchronous.**
- **Reduce fan-out and bound concurrency.** Tail latency compounds across fan-out.

## LLM

- **Measure time to first token, generation speed and end-to-end latency separately, and stream tokens.**
- **Send only useful context, constrain output length, and route requests to the smallest model that meets quality.**
- **Plan capacity in input and output tokens and concurrency, not requests/s.** Reserve capacity where the latency SLO demands it.

Source: https://design-principles.info/principles/performance/
