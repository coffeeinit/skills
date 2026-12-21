---
name: database-migrations
description: "Plan and run database migrations safely: schema change, backfill, rollback, zero-downtime order. Use for Postgres, SQLite, Laravel, or any production schema change."
metadata:
  version: "1.0.0"
---

# Database Migrations

1. State the change and the rollback before writing SQL. If rollback loses data, say so plainly.
2. Expand, migrate, contract: add new column/table, dual-write or backfill in batches, switch reads, drop old last. Never rename/drop in the same step old code still runs.
3. Backfills: batched, idempotent, resumable, progress visible. Watch locks; long transactions block production.
4. Test on a copy with production-like size. Time it. Check indexes exist before the query that needs them.
5. Ship order: migration first or code first, whichever the expand step allows. Verify row counts and one real query after.
