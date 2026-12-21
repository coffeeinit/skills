---
name: observability
description: "Add or fix logs, metrics, and traces so a system can be debugged in production. Use for new services, blind incidents, or noisy/useless telemetry."
metadata:
  version: "1.0.0"
---

# Observability

1. Start from questions: is it up, is it slow, is it erroring, for whom, since when. Instrument to answer those, nothing more.
2. Logs: structured, one event per line, request/job id on every line, no secrets or personal data. Error logs say what failed and what to do.
3. Metrics: rate, errors, duration for each entry point; saturation for queues/pools. Few labels, never user ids as labels.
4. Traces: propagate context across services and jobs; sample, keep errors.
5. Prove it: trigger a failure locally, find it from telemetry alone. Add an alert only if a human must act.
