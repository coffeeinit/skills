---
name: scale-with-common-sense
description: "Zerodha-style boring-stack decisions: smallest system, add infra only on measured evidence, optimise usefulness not screen time. Use before adding services, queues, search, cache, replicas, federation, Kafka, or copying a big-company architecture."
metadata:
  version: "1.0.0"
---

# Scale With Common Sense

Source ideas: Zerodha.tech Scaling with common sense, User disengagement. Case studies, not blueprints. Never copy scale without matching workload.

## Gate before adding anything
1. Name the concrete feature/pain. No feature = no infra.
2. Measure first: profile, EXPLAIN, latency/error/queue numbers. Fix round trips and code before adding a system.
3. Default stack: one app + PostgreSQL. Add Redis worker only when async work exists. Add search/cache/replicas only when measured bottleneck is there.
4. Write the "not yet" decision down with the trigger that would change it (e.g. Kafka only for independent consumers/replay/partitioning; federation only for separate ownership/deployment; search cluster only for typo/faceting/relevance need).
5. Every new system must answer: who operates it, backup/restore, failure mode, sync cost, delete path.

## Product rule
- Optimise task completion (find, understand, checkout, track, get help), not time-on-site.
- No fake urgency, noisy pop-ups, manipulative nudges, irrelevant promos. Real dates only for offers.
- Measure completion + problem resolution, not browsing time.

## Done check
- [ ] Bottleneck measured, not guessed
- [ ] Smaller option tried or ruled out with evidence
- [ ] Added system has operator, failure mode, rollback
- [ ] Rejected options recorded with revisit trigger
