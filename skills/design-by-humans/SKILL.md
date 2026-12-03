---
name: design-by-humans
description: Apply when making or reviewing engineering decisions shaped by human factors: prioritization, quick fixes, reuse vs rebuild, reviews and post-mortems, team structure, cross-team work, ownership, incentives, and use of AI-generated code.
---

# Design By Humans

Design the environment to compensate for predictable human limits, rather than expecting people to overcome them.

## Individual Decisions

- **Treat every yes as a no to something else; choose what deserves attention.**
- **Ask which problem a new technology solves before adopting it.** Fix neglected foundations first.
- **Explore options that are not already visible before extending what exists.**
- **Do not mistake confidence or familiarity for understanding.** Never approve code, AI-generated or not, you cannot explain.
- **Reuse only when you can explain why the borrowed decision fits this context.**
- **Reserve time, an owner, and a plan for any quick fix's cleanup.**
- **Solve the right problem with just enough complexity; no future-proofing.**
- **Say the objection out loud.** Silence lets bad decisions survive.

## Teams

- **Invite disagreement and protect psychological safety so "I was wrong" is safe to say.**
- **Let junior engineers speak before seniors.**
- **Have the team that builds a service run it.**
- **Raise the bus factor: rotate work, avoid permanent code ownership, pair, document what matters.**
- **Make good practices structural via rituals: blameless post-mortems, design reviews, on-call rotations.**
- **Seek opposing arguments before important decisions to avoid groupthink.**
- **Take small incidents seriously; in post-mortems pursue architectural, organizational, and human root causes, not only alerts and runbooks.**

## Cross-Team and Organization

- **Treat other teams as partners with a voice in decisions, not service providers.**
- **Investigate cross-team incidents end to end, not per team.**
- **Design team boundaries for the architecture you want (Inverse Conway Maneuver).**
- **Make owned services contributable (home team / away team): contribution rules, trusted tests, docs, escalation.**
- **Assign one owner to each cross-team request from start to resolution.**
- **Standardize what need not differ; preserve freedom where differences create value.**
- **Provide paved roads and make existing solutions discoverable; default to internal open source.**
- **Align priorities and incentives where the work happens; recognize invisible preventive work over firefighting.**
- **Grant decision authority alongside ownership; replace control with transparency.**
- **Never turn metrics into targets.**

Source: https://design-principles.info/principles/humans/
