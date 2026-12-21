---
name: system-design
description: Design or evaluate a system, service, API, or data model, and record architecture decisions as ADRs. Use for "design a system for", "should we use X or Y", service boundaries, scalability and reliability trade-offs, or reviewing a design proposal. For code-level types and module shape inside one codebase, use architect instead.
argument-hint: "<system, decision, or proposal>"
metadata:
  version: "1.0.0"
---

# /system-design

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Design systems, evaluate proposals, and record decisions. Pick the mode from the request; do not run all three.

## Mode 1: Design a system

1. **Requirements.** Functional (what it does), non-functional (scale, latency, availability, cost), constraints (team, timeline, existing stack). State assumptions explicitly; name what would change the design if an assumption is wrong.
2. **High-level design.** Components, data flow, API contracts, storage choices. One owner per piece of state.
3. **Deep dive.** Data model, API shape (REST / GraphQL / gRPC), caching, queues and events, error handling, retries and idempotency.
4. **Scale and reliability.** Load estimate with numbers, horizontal vs vertical scaling, failover, monitoring and alerting.
5. **Trade-offs.** Every decision has a cost. Make complexity, cost, familiarity, time to market, and maintainability explicit, and name what to revisit as the system grows.

Output a structured design doc with a diagram (ASCII or described), assumptions, and the trade-off table.

## Mode 2: Decide between options (ADR)

Use when the question is "X or Y" (Kafka vs SQS, Postgres vs DynamoDB) or a decision needs a permanent record. Search `~~knowledge base` for prior ADRs first if connected.

```markdown
# ADR-[number]: [Title]
**Status:** Proposed | Accepted | Deprecated | Superseded
**Date:** [date] | **Deciders:** [who signs off]

## Context
[The situation and the forces at play, including constraints and non-functional requirements.]

## Decision
[What we are doing, in one or two sentences.]

## Options Considered
### Option A: [name]
Complexity / Cost / Scalability / Team familiarity: [assessment]
**Pros:** [...] **Cons:** [...]

### Option B: [name]
[Same shape. Always include the do-nothing or simplest option.]

## Consequences
- [What becomes easier]
- [What becomes harder]
- [What we must revisit, and when]

## Action Items
1. [ ] [step]
```

## Mode 3: Evaluate a proposal

Review the design against its own stated requirements first, then against failure modes: single points of failure, unbounded queues, retry storms, data ownership gaps, migration and rollback path, and cost at 10x load. Separate "this breaks" from "I would do it differently".

## Rules

- State constraints before solutions. "Ship in 2 weeks" and "handle 10K rps" change every answer.
- Prefer the smallest system that solves the problem; add scale machinery only with a number that demands it.
- Name the options you rejected and why. A decision with no alternatives was not a decision.
