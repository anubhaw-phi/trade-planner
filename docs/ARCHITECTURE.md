# Architecture Specification (Planning — D01 Proposed)

> Status: Planning only. No application code, API server, database, or frontend scaffold exists yet. Implementation requires explicit product owner approval.

## Architectural Style

Modular monolith running locally for a single user. One repository containing:

- **Pure calculation core (Python):** Deterministic financial formulas (session levels, EMA, JNSAR, Fibonacci, classic pivots, Parabolic SAR, swings, zones, conditional scenarios). No HTTP, UI, or database dependencies.
- **Ingestion & storage layer (Python + SQLite):** Adapter-based candle parsing (`kite-5m`, daily `DD-MMM-YYYY`, ISO offset), validation, preview/commit workflow, transactional SQLite writes with integer-hundredths price storage and full revision audit history.
- **API layer (FastAPI):** Thin local loopback HTTP boundary wrapping ingestion and snapshot reads. Rejects stale previews against the current DB revision. Enforces upload size caps and host/origin restrictions.
- **Web UI (React + TypeScript + Vite + Lightweight Charts):** Interactive dashboard consuming API snapshots only. Zero financial formula duplication in TypeScript.

## Single Source of Truth

```text
Kite Paste / CSV Upload
        │
        ▼
  Ingestion & Validation (Python)
        │  preview (counts, conflicts, errors)
        │  commit  (atomic SQLite transaction, revision audit)
        ▼
  SQLite Local Store (canonical keys: instrument, interval, utc_start)
        │
        ▼
  Pure Python Calculation Engine (single calculation path)
        │  tests  ──┐
        │  API    ──┼── identical deterministic outputs
        │  UI     ──┘
        ▼
  FastAPI Snapshot Endpoint (loopback only)
        │
        ▼
  React + Lightweight Charts UI (display only, zero math)
```

## Planned Directory Layout (Do Not Create Before Approval)

- `ingestion/` — adapters, validation, preview/commit, SQLite store
- `engine/` or `indicators/` — pure deterministic calculations and rule evaluation
- `api/` — FastAPI routes, request/response schemas, loopback server config
- `web/` — React, TypeScript, Vite, TradingView Lightweight Charts
- `tests/` — pytest unit/integration/leakage tests; Vitest/Playwright UI tests
- `fixtures/` — minimized synthetic or redacted fixtures committed to Git
- `private/` — gitignored local user exports, workbooks, and SQLite databases

## Key Architectural Constraints

- **No runtime AI dependency:** Deterministic engine only.
- **No automatic trading, broker login, or streaming feed:** Manual paste/upload snapshots only.
- **No market replay engine, simulation service, or backtesting UI:** Deferred indefinitely.
- **No Elliott Wave:** Excluded from scope.
- **Local persistence:** Loopback process serves built UI alongside API once packaged. Back up SQLite before migrations and verify restore.

## Unresolved Decisions

- **D01 final sign-off:** Confirm Python/FastAPI + SQLite + React/Vite/Lightweight Charts before Phase 1/2 scaffolding.
- **Lightweight Charts license/attribution:** Verify terms before shipping UI.
- **Exact package layout:** Confirm `engine/` vs `indicators/` module split during Phase 1/2 planning.
- **Hosting/auth/database scaling:** Revisit only if multi-user or remote deployment is requested later.
