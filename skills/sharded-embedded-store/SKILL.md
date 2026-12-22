---
name: sharded-embedded-store
description: "Boring embedded store (SQLite) sharded instead of distributed database: durability class first, protocol-compatible drop-in, async-write visibility, tombstones, single-writer cleanup, vacuum. Use for blob/KV/cache storage design, SQLite scaling, replacing Redis/SSDB-like stores."
metadata:
  version: "1.0.0"
---

# Sharded Embedded Store

Zerodha Blobasaur lesson: simple CRUD+TTL blobs do not need distributed database. Shard SQLite, keep protocol clients already speak, state durability honestly.

## Common sense
1. **Durability class first.** Critical financial/order data vs preferences/layout/cache: different store, different fsync/replication cost. Relaxed durability only when loss consequence is annoyance, stated plainly. Never quietly downgrade critical data.
2. **Drop-in protocol beats new client.** Existing clients speak Redis GET/SET/HGET/DEL/EXPIRE: serve that protocol, services untouched, migration risk near zero. New API is cost, justify it.
3. **Filesystem is not a database.** One-file-per-blob means inventing atomic writes, batching, TTL index, fd limits, metadata. Embedded DB gives transactions, indexes, WAL free.
4. **Shard by key, many small files.** Hash key to shard, each shard own SQLite file + writer queue. Scale = more shards/nodes, resharding plan stated before launch. Compression on repetitive JSON payloads, measure ratio.
5. **Async write must be read-your-writes.** Write acked from memory queue: pending map checked before DB on every read path (GET/HGET/EXISTS/TTL), deletes as explicit tombstones. One bypassing read path = stale resurrection bug.
6. **Cleanup shares the writer.** TTL expiry/vacuum through same single-writer queue as writes, batched bounded. Separate cleanup connection = latency spikes (p99 5ms to 50ms) and lock contention.
7. **Delete does not shrink.** Freelist reuse, incremental auto-vacuum, WAL checkpoint truncate to return space. Disk growth monitored per shard, vacuum scheduled bounded.
8. **No query features you do not need.** KV/hash CRUD + TTL only; no scripting, secondary queries, complex structures. Feature creep turns blob store into bad database.

## Done check
- [ ] Durability class + loss consequence written, matches data
- [ ] DEL then immediate GET/EXISTS: gone, even before batch commit
- [ ] Expiry cleanup under load: p99 write latency stays bounded
- [ ] Delete millions, vacuum, disk actually returned; reshard path tested
