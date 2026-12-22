---
name: allocation-race-common-sense
description: "Scarce-resource allocation races: many acceptors, one winner. Atomic claim, lock + master-state revalidation, tri-state cancel/reallocation, per-actor locks, offer expiry/pull, eligibility recheck, notification ownership/ACK, idempotent async. Use for driver/job/ticket/inventory assignment, booking, any multiple-accept problem."
metadata:
  version: "2.1.0"
---

# Allocation Race Common Sense

Grounded in Namma Yatri production code (Haskell provider platform, Rust notification + location services), generalised. Offer shown to many, only one may win. "First packet wins" is false: winner = lock order + authoritative state + limits + expiry + eligibility + assignment state.

## Three layers, do not confuse them
1. **Notification delivery:** many instances, one owns a client's stream (atomic owner claim with TTL in Redis). ACK must match a pending entry on that owner; late/foreign ACK deletes nothing.
2. **Transport:** many accepts arrive concurrently. Transport accepting both requests decides nothing.
3. **State:** serialize open -> accepted/assigned transition. Correctness lives here.

## Invariants AI breaks
1. **Atomic claim, never read-then-write.** Conditional update / unique constraint / atomic counter-or-SET-NX lock with short expiry. Check-then-write without atomicity is a race, always. Lock holder crash must expire, never stick forever; unlock on exception too.
2. **Lock is not enough: re-read master inside it.** Order is read -> lock -> re-read authoritative state (master DB/Redis, not replica/cache) -> validate -> write -> publish. Cancelled/expired/assigned = reject, even if client screen still shows offer. Stale client is normal; backend state decides. Reading stale state before the lock, then writing winner without conditional check, defeats the lock.
3. **Separate safeguards, separate jobs.** Lock serializes competing section. Limit (quotes/offers/claims, config-driven, not hardcoded) caps fan-in. Active-state check blocks dead requests. Eligibility recheck (online, not already busy, right category/cohort, location fresh, not blacklisted) blocks nearby-but-ineligible. Location is only first filter.
4. **Offers expire and losers get pulled once.** Quote has validTill. Winner/limit/auto-assign reached: pull other active offers, record outcome per recipient. Pull in exactly one place: two pull paths = double-notify losers. One-shot assignment builds winner directly in terminal state, no Active->Inactive flip other code can race.
5. **Cancel vs assign is its own race, with memory.** Explicit states: assignment-in-progress (atomic mark, TTL), assignment-completed, cancellation-completed, reallocation-started. Duplicate cancel/reassign must be rejected as duplicate, not re-executed. Reallocation consumes the cancel marker (flip state, keep marker) instead of clearing it, so repeat reassign still rejected but new accept not blocked. Clear markers when reused resource assigned/failed, else genuine later cancel blocked for whole TTL.
6. **Reuse, do not duplicate.** Reallocation onto existing booking/order: assign in place, verify same transaction + still-new status. Fast path (one-shot) must be disabled when reuse target exists, else it creates second booking. Every fast path needs eligibility gate listing exclusions (scheduled, online payment, special zone, upgrade) where slow path owns accounting.
7. **Lock granularity follows the invariant, not the entity.** Per-booking lock cannot serialize one actor accepting two bookings: that needs per-actor lock. Ask "what must not happen twice, for whom?" and key the lock to that. Spin/retry acquisition bounded, unlock in finally.
8. **Async after allocation is at-least-once.** Consumers retry, callbacks duplicate: idempotency key + state-aware handler, downstream events only after winner known. Duplicate event makes no duplicate reward/notification/ledger entry. Push is not business truth; durable stream + ACK + expiry is.
9. **Split by failure/scaling, not by diagram.** Domain state machine in main app; location ingestion, notification delivery, protocol gateway separate only because latency/failure differ. Protocol ACL at edge, domain action owns transition, transport owns nothing.

## Debug "two claim they accepted"
Trace in order: offer IDs + expiry, lock acquisition order, master state at re-read, limit count, eligibility, cancel/reallocation markers, pull notifications, async event IDs. Winner explanation must cite state, not packet timing.

## How Juspay/NammaYatri code makes the race hard to write
- **Capabilities in the type signature.** Domain actions declare exact flow constraints (cache, DB, Kafka, config fields) they may use. A function that cannot name master-DB access cannot silently read replica; routing is explicit in names like runInMasterDbAndRedis / withMasterRedis / runInReplica. Make authority visible at call site, never ambient.
- **Typed IDs, typed config.** Id SearchTry is not Id Booking is not Text; Dhall config, not stringly env. Mixing allocation keys becomes compile error, not production race.
- **Spec generates boilerplate.** NammaDSL YAML spec -> generated API/Beam/query code in src-read-only. Edit spec, regenerate, never hand-edit generated. Hand-write only domain transition where race lives.
- **Axes separated.** API/transport, protocol ACL (Beckn), Domain.Action state transition, Storage queries, SharedLogic, Kernel primitives (Hedis locks, master routing, errors, metrics). Shared-kernel owns lock/master primitives once; apps own allocation meaning.
- **Language split by job.** Haskell domain backend, PureScript/Presto mobile eDSL heritage from Juspay, Rust for notification/location hot paths, Nix/Dhall reproducible config/deploy. Juspay lineage: PureScript Presto/Presto.Backend -> EulerHS free-monad Haskell framework; Namma evolved its own Kernel/Flow style. Borrow layering and typed effects, not framework worship.
- **Comments encode race intent.** Lock modules document duplicate-cancel, consumed-marker, per-driver lock reasons in code. If invariant is subtle, comment why, or next editor deletes it.

## Done check
- [ ] Two accepts same millisecond: exactly one winner, loser clean stale/rejected, notified once
- [ ] Cancel racing accept, duplicate cancel, repeat reassign: one outcome, no assigned-but-cancelled, no second booking
- [ ] Lock holder crashes / lock expires mid-work: conditional state check still prevents second winner
- [ ] Same actor accepts two resources concurrently: per-actor invariant holds
- [ ] Duplicate callback/async event/ACK: side effect once, nothing unrelated deleted
