---
name: database-integrity
description: Protect SQLite schema, atomic imports, audit revisions, and backup/restore reliability
---

Activate during Phase 2+ when designing or modifying SQLite tables, migrations, import transactions, revision audits, or backup/restore logic.

## Required inputs
- `docs/DATA.md`, `docs/ARCHITECTURE.md`, and `fixtures/early.csv` / `fixtures/later.csv`

## Rules
- Canonical key is `(instrument, interval, utc_start)`. Store prices as integer hundredths; display IST.
- Wrap every accepted import batch in a transaction; roll back completely on failure with no partial writes.
- Never silently overwrite a confirmed candle with older or provisional input. Preserve audit history for every revision.
- Quarantine conflicting same-key rows without trusted ordering. Never invent candles or fill holiday gaps.
- Keep private database files (`*.db*`, `*.sqlite*`) and private imports out of Git.
- Back up before schema migrations and verify restore end-to-end. Never share a writable database between parallel agents.

## Expected outputs
- Schema/migration code, transactional commit logic, and backup/restore scripts or tests
- Tests verifying persistence across restart, idempotency, reverse import order, and rollback

## Verification
- Re-open a fresh connection after writes to verify persisted canonical rows, revision history, and constraint enforcement.
