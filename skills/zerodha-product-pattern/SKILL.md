---
name: zerodha-product-pattern
description: "Zerodha-style product shape from zerodha.tech/projects: self-hosted, single-unit, plain one-line alternative to a big SaaS, operator UI, Go by default and Rust only for CPU/correctness. Use when choosing a product idea, positioning, packaging, install/demo/backup shape, or Go vs Rust for a self-hosted app. Not for infra scaling decisions; that is scale-with-common-sense."
metadata:
  version: "1.0.0"
---

# Zerodha Product Pattern

Source: zerodha.tech/projects — libredesk, listmonk, whatomate, bureaucat, logchef, oore, flowctl, blobasaur, hedwig. Case studies, not a blueprint. The pattern is product judgment, not their code, names, or branding.

## The shape

Every product on that page passes one test: it can be said in one plain line.

> Open-source, self-hosted X. A lightweight alternative to BigSaaS. Single binary / one command to run.

If the idea needs a paragraph, a platform story, or three audiences, it is not this shape yet. Cut until one user, one job, one line.

- **Alternative, not clone.** Name the expensive/complex incumbent, then be deliberately smaller: the 20% of features that carry the job, done properly. Feature parity is how small products die.
- **Self-hosted is the feature.** Data, keys, and artifacts stay on hardware the user operates. Say exactly what leaves the machine (ideally nothing) and what the trust boundary is. Never present a tool as a sandbox or guarantee it does not provide.
- **One unit to run.** Single binary, or one compose file, or one command. Install, upgrade, backup, restore, and uninstall are product features, not docs afterthoughts. If running it needs a platform team, the shape is wrong.
- **Boring inside.** One app, one database (SQLite until measured otherwise, Postgres when shared writes demand it), typed config file, no service zoo. Infra additions go through `scale-with-common-sense`.
- **Frugal is architecture.** Runs on a cheap VPS, a laptop, or an air-gapped box. Cost to operate is a design input, not a pricing page detail.

## Language judgment

Default Go for the engine: network, concurrency, workers, queues, CRUD-adjacent services, fast to build and maintain. That is why most of their apps are Go.

Rust only when the job itself is CPU or correctness: money arithmetic, image/PDF/binary formats, hashing, protocol servers, low-memory daemons. oore, blobasaur, hedwig are Rust for that reason, not fashion.

With a web framework (Laravel, Django, Rails) as product layer — UI, auth, billing, admin — the Go/Rust part is one engine with a narrow contract, not a second product. If the engine has no hard job, do not add it; a forced second language is a toy signal.

## Operator UI

The UI is a workspace for operating the thing, not a marketing dashboard.

- Compact, neutral surfaces; one accent colour for primary actions; dense tables over big cards.
- Plain state language: Balanced / Unbalanced, Paid / Overdue, Queued / Failed / Done. State a user can act on, never internal jargon.
- One visible path end to end: the main job as a visible sequence with state at each step, no living in SSH or logs to know what happened.
- Seeded demo data and a demo login, so first run shows real numbers, not empty screens.
- Keyboard speed where the incumbent has it (Tally-style function keys, shortcuts shown in UI).

## Gap check before building

1. List the reference ecosystem's existing products first. Building what already exists there (support desk, newsletter, WhatsApp CRM, log analytics) needs a sharp reason.
2. Prefer the gap: a real job with an expensive incumbent and no good self-hosted option.
3. Who pays or who saves, in one sentence. "Developers might like it" is not an answer.
4. Plain English name that says the job. No clever, regional, or borrowed branding.
5. License and openness decided up front; copying a reference's code or assets is never part of the pattern.

## Done check

- [ ] One-line positioning: self-hosted X, lightweight alternative to Y
- [ ] One user, one job, feature list cut to what carries it
- [ ] One command to run; install/upgrade/backup/restore written and tested
- [ ] Engine language justified by job type, not fashion; no forced second language
- [ ] Operator UI: plain state words, one visible path, seeded demo
- [ ] Gap checked against existing products; payer/saver named
