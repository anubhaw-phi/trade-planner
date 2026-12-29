---
name: python-backend
description: Build and maintain the modular-monolith Python/FastAPI backend and pure calculation modules
---

Activate during Phase 2+ when implementing or modifying Python ingestion, calculation engine, SQLite storage, or FastAPI endpoints.

## Required inputs
- `docs/ARCHITECTURE.md`, `docs/DATA.md`, `docs/FORMULAS.md`, and the assigned task file under `tasks/`

## Rules
- Modular monolith structure with clear boundaries: `ingestion/`, pure calculation modules, storage layer, and thin FastAPI routes.
- Use `uv` for Python environment management and locking once Phase 1/2 implementation is approved.
- Keep financial calculations pure, deterministic, and independent of HTTP/database concerns.
- Validate all inputs at trust boundaries (symbol, interval, timestamps, OHLC invariants, upload size caps).
- Restrict host/origin to loopback for local single-user operation. No broker credentials, live streaming, or order execution.
- Reject stale commit previews against the current database revision. Return explicit status and reasons for exclusions instead of zeros.

## Expected outputs
- Minimal, well-scoped Python module changes aligned with Ponytail FULL mode
- Contract-accurate API responses and accompanying pytest tests

## Verification
- Run unfiltered `uv run pytest`, `uv run ruff check .` (once configured), and `python scripts/check.py`. Confirm no duplicate calculation logic was introduced.
