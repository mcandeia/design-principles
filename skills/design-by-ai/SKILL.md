---
name: design-by-ai
description: Apply when building or productionizing an LLM agent, exposing capabilities for agents (APIs, MCP), generating code or tests with AI, deciding what humans must review, writing specs for coding agents, or controlling the growth of AI-generated code.
---

# Design by AI

Keep the engineering foundations; build reliability around the model, and make intent, not generated code, the source of truth.

## Foundations

- **Apply the same architecture, data, security, testing and operations discipline whether a human or an agent writes the code.**
- **Fix broken foundations before adding AI;** use AI to repair them (missing tests, scripted runbooks, console ops as code, internal tools as APIs).

## Agents

- **Build reliability around the model, not inside it:** business context, tool contracts, permissions, validation gates, scoped memory, observability, accountability.
- **Pick the agent shape deliberately:** loops for flexibility, engineer-defined workflows for predictability.
- **Expose business capabilities through APIs and protocols such as MCP,** and treat UI as something the agent renders when needed.
- **Promote an agent to domain expert only on evidence** (accuracy threshold, edge cases, low error rate, human review, at volume), **with a named human owner.**
- **Improve agents through what surrounds the model** (memory, rules, prompts, examples, evals, routing), driven by production feedback.

## Lifecycle

- **Make requirements and acceptance criteria precise enough for an agent to act on;** the agent asks only about product direction or irreversible actions and otherwise proceeds.
- **Use AI to compare design alternatives systematically.**
- **Automate routine deployment decisions and escalate high-risk changes for human approval.**
- **Feed production signals back into the loop:** intent, design, generate, validate, deploy, observe, improve.

## Keep the code under control

- **Don't rely on human review of every generated line as the quality control.**
- **Don't let parallel agents and rising expectations push engineers into rushed reviews and code they have not understood;** speed still trades against quality.
- **Provide shared capabilities through an internal developer platform and enforce that services contain only business logic;** contribute missing capabilities to the platform.
- **Where platform use is mandatory, let specialized review agents block merges that duplicate a platform capability or put code at the wrong architectural level.**
- **Make specifications, contracts, schemas, DSLs and policies the source of truth;** regenerate code from refined specs instead of patching endlessly.
- **Have CI agents continuously identify dead code, unused features, redundant dependencies and duplication,** using production usage to tell rarely-used from unused.

Source: https://design-principles.info/principles/ai/
