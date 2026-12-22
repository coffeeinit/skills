---
name: scale-with-common-sense
description: "Zerodha-style boring-stack decisions: smallest system, add infra only on measured evidence, optimise usefulness not screen time. Use before adding services, queues, search, cache, replicas, federation, Kafka, or copying a big-company architecture."
metadata:
  version: "1.1.0"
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

## Future-ready, Zerodha style
- **Stable interfaces over future-proofing.** Clean API boundaries create serendipity (Kite Connect); predicting future architecture does not. Clever software, dumb code.
- **Slow down to speed up.** Freeze new stuff periodically to fix old; fix what might soon break, not what is not broken. Tech debt is reality, budget it, do not fear-refactor everything.
- **Self-host FOSS, frugal.** Own boring stack before vendor web; cost is architecture. Estimation is hard, say ranges.
- **Deadline batch: spawn, saturate, teardown.** Time-bound bulk job (1.5M PDFs/25min): small scripts/programs, few large barebones instances, saturate cores, queue stages (generate->sign->store->email), monitor job count, terraform teardown to zero. Ephemeral scale, not permanent cluster. Pipeline stages swap independently.

## Done check
- [ ] Bottleneck measured, not guessed
- [ ] Smaller option tried or ruled out with evidence
- [ ] Added system has operator, failure mode, rollback
- [ ] Rejected options recorded with revisit trigger
