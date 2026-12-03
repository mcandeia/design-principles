---
name: design-to-be-operated
description: Apply when defining SLIs/SLOs or error budgets, deciding what pages on-call, writing runbooks, designing production access or Day 2 operations (migrations, rotations, failovers, backups), debugging production, responding to an incident, running a postmortem, or giving AI agents operational roles.
---

# Design to Be Operated

Design the system to be run, changed, debugged and recovered sustainably, with reliability defined by what users experience.

## Define reliability

- **Make the team that builds a system responsible for how it behaves in production,** so operational quality becomes part of design.
- **Define reliability from the user journey inward;** infrastructure signals explain, they don't define.
- **Express SLIs as good events over total events and measure latency as a distribution (percentiles), not only an average.**
- **Set the SLO as the lowest target users find acceptable, from evidence,** over a window that matches operation; keep it above any SLA.
- **Account for serial dependencies, which multiply availability,** or reduce them with redundancy, caching or degradation.
- **Agree an error-budget policy in advance:** healthy budget allows risk; exhausted budget means reduce risk and restore reliability. Tighten posture in critical business windows.
- **Explain health with READS:** Request rate, Errors (as ratios), Availability (request-based, caller's view), Duration (distribution), Saturation.

## Operate

- **Write runbooks with symptoms, checks, safe mitigation and escalation, and test them with someone other than the author.**
- **Page only when immediate human action prevents meaningful impact;** everything else is a ticket, dashboard or review.
- **Treat repeated pages as design debt to fix at the cause;** keep paging rare, share the rotation fairly, and give recovery time after disruptive shifts.
- **Make production safe to inspect:** read-only defaults, audit trails, correlation IDs, scoped diagnostics, reversible actions.
- **Cap toil explicitly and eliminate it at the source,** then verify it disappeared rather than moved.

## Day 2 operations

- **Expose migrations, rotations, failovers and repairs as defined operations behind controlled, scoped interfaces;** direct access is the exception.
- **Match required authority to blast radius:** pre-authorize low-risk ops, require approval for destructive or irreversible ones.
- **Build safety into workflows:** validated inputs, idempotency, durable state, defined retry and recovery, a record of requested, authorized, executed and outcome.
- **Exercise operations before they are needed, and restore backups regularly,** verifying integrity and recovery time against RTO.

## Respond and learn

- **Declare incidents on suspicion; stand down cheaply.**
- **Stabilize first** (rollback, disable, fail over, shed load), **diagnose second.**
- **Debug from evidence that links an outcome to a change** (traces, logs, metrics, deploy and config history, the caller's experience), narrowed by correlation IDs and time-bounded queries.
- **Appoint an incident commander and update stakeholders on a fixed cadence,** stating known, unknown and next update time.
- **Run blameless postmortems that go past the trigger to systemic causes,** with specific, owned, tracked action items.
- **Use AI to gather incident context, pair runbooks with live state, and draft postmortems;** humans validate the conclusions.
- **Let AI agents act only through bounded, pre-authorized, observable, recoverable operations,** with authority enforced outside the model; humans own decisions beyond it.

Source: https://design-principles.info/principles/operability/
