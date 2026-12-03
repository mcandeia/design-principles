---
name: design-by-humans
description: Apply when making or reviewing engineering decisions shaped by human factors, such as prioritization, quick fixes, reuse vs rebuild, reviews and post-mortems, team structure, cross-team work, ownership, incentives, metrics, and how engineers use AI.
---

# Design by Humans

Design the environment to compensate for predictable human limits, rather than expecting people to overcome them.

## Individual Decisions

- **Treat every yes as a no to something else; choose what deserves attention.**
- **Ask which problem a new technology solves before adopting it.** Fix neglected foundations first.
- **Do not mistake a familiar or plausible answer for understanding;** question the reasoning behind code you approve, AI-generated or not.
- **Use AI to support your thinking, not replace it;** keep practicing the design and debugging skills you delegate.
- **Reuse only when you can explain why the borrowed decision fits this context.**
- **Reserve time, an owner, and a plan for any quick fix's cleanup.**
- **Say the objection out loud.** Silence lets bad decisions survive.

## Teams

- **Invite disagreement and protect psychological safety so "I was wrong" is safe to say.**
- **Let junior engineers speak before seniors.**
- **Seek opposing arguments before important decisions to avoid groupthink.**
- **Raise the bus factor: rotate work, avoid permanent code ownership, pair, document what matters.**
- **Take small incidents seriously; in post-mortems pursue organizational and human causes, not only alerts and runbooks.**

## Cross-Team and Organization

- **Give people a shared vision; each level translates it into concrete objectives while listening to feedback from those doing the work.**
- **Treat other teams as partners with a voice in decisions, not service providers.**
- **Investigate cross-team incidents end to end, not per team.**
- **Design team boundaries for the architecture you want (Inverse Conway Maneuver).**
- **Make owned services contributable (home team / away team): contribution rules, trusted tests, docs, escalation.**
- **Assign one owner to each cross-team request from start to resolution.**
- **Standardize what need not differ; preserve freedom where differences create value.**
- **Provide paved roads and make existing solutions discoverable; default to internal open source.**
- **Align priorities and incentives where the work happens; recognize invisible preventive work over firefighting.**
- **Do not turn every efficiency gain, AI included, into higher expectations;** reviewing and maintaining more output still costs attention.
- **Grant decision authority alongside ownership; replace unnecessary control with transparency,** keeping oversight within clear boundaries.
- **Don't let proxy metrics (tickets closed, coverage, deploy count) become targets;** judge them by the outcomes they stand for.

Source: https://design-principles.info/principles/humans/
