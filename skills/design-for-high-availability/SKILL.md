---
name: design-for-high-availability
description: Apply when setting an availability target, adding redundancy, replicas, failover, multi-zone or multi-region deployment, planning a deployment or schema migration on a live system, adding a fallback model or provider, or reviewing a design for single points of failure.
---

# Design for High Availability

Expected failures and planned changes must not make a user capability unavailable beyond its defined requirement.

## Requirement

- **Set an explicit availability requirement (the nines) per user capability and let it drive the design.** It decides which failures to tolerate, how much spare capacity to hold, and how fast failover must be; 99.9% allows about 44 min/month, 99.99% about 4.4 min.
- **Choose the level where avoided downtime is worth more than the architecture it demands.** Add a protection mechanism only if it removes more failure than it introduces.
- **Define which capabilities survive which failures.** For example, reads continue while writes stop, or core stays up while optional features drop.
- **Reason end to end, from the user capability through every required dependency.** Required dependencies compound, so cut unnecessary synchronous links.
- **Treat a critical external dependency as your availability ceiling, or build an independent path around it.**
- **Prefer managed services to hide replication and failover, after checking their guarantees and failure domains.**

## Redundancy

- **Walk every critical path and ask "what if this disappears now?" at each component, dependency and control plane.** Leave no single point of failure, including DNS, identity, network paths and control planes.
- **Place surviving capacity outside the failure domain you promise to tolerate.** Host, zone, region: the larger the failure, the farther the redundancy must extend.
- **Make redundant copies independent across compute, data, network, power and control dependencies.** Verify independence in practice, not just in topology.
- **Size surviving capacity to carry the required workload.** Pre-provision it when dynamic replacement can't arrive fast enough (scarce hardware, quotas).
- **Active-passive: fail over only when the active can't serve reliably and the standby is ready.** Use a health signal that detects real loss of service without overreacting, automate the switch, and redirect through VIP, service discovery or DNS.
- **Active-active: treat instances as a capacity pool sized so a failure removes capacity, not the service.** Shed lower-priority work if the surviving pool can't carry everything.
- **Pick the redundancy model per failure domain.** For example, active-active across zones and active-passive across regions.

## Data

- **Keep copies of state in independent failure domains.** Choose sync or async replication by how stale the surviving copy may be versus the write latency you can tolerate.
- **Never let a replica decide on its own that it is the writer.** Use a quorum (2 of 3) to prevent split-brain in single-writer systems; define detection and reconciliation of concurrent writes in multi-writer systems.
- **Define per capability what stays available during a partition and how stale reads may be before an error is better.**
- **For regional survival, a usable data copy must already exist outside the region, along with a complete independent serving path.**
- **Back up separately from replication.** Replicas cover infrastructure loss; backups cover corruption and deletion that replicate everywhere.

## Change, AI, proof

- **Roll out through controlled intermediate states.** Verify capabilities at each step, keep enough healthy capacity during the transition, and stop before the requirement is breached.
- **Keep mixed versions compatible, and migrate data expand-then-contract.**
- **Define the recovery path before the change.** Roll back when reversal is safe; roll forward explicitly when data or side effects make rollback unsafe.
- **Define AI availability at the user capability, not the model endpoint.** Two paths sharing a provider control plane, quota pool, region, retrieval layer or tool are not independent.
- **Count a fallback only if it has enough independent capacity and preserves the capability's defined minimum behavior.** Otherwise degrade honestly.
- **Test every promised failure (host, zone, region, dependency, control plane, change) under real load, judged at the capability boundary.** The test ends only once the system is stable again within the data-loss bound.

Source: https://design-principles.info/principles/availability/
