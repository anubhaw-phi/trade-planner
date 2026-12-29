# Decision log

Append decisions with date, status, rationale, tradeoff, and superseded ID.

## D01 | Proposed | Local single-user browser app
One repo. Python with `uv` and FastAPI, standard `csv` and `sqlite3` for import, pure calculation functions, `pytest` and Ruff. React, TypeScript, Vite, and TradingView Lightweight Charts for interaction. Check chart license and attribution before shipping. Vitest for UI state and Playwright for a paste-to-chart smoke test. Lock dependencies at implementation. Production serves the built UI from the same loopback process. Restrict host and origin, cap uploads, and keep private files in the user's data directory. Back up before migrations and verify restore. Revisit hosting, authentication, and database choice if remote users are needed.
- **Rationale:** A Python calculation core can run deterministically in unit tests, leakage checks, and API routes. SQLite keeps one-user operation simple. React gives precise control over candle selection and evidence panels.
- **Tradeoff:** Two toolchains (Python + Node). A TypeScript-only build reduces tooling; Streamlit is a smaller prototype if custom chart interaction is dropped.
- **Status note (2026-12-29):** Remains proposed pending formal Product Owner sign-off before Phase 1/2 scaffolding.

## D02 | Requested | Manual refresh & scope exclusions
Kite paste and file upload share one import path. Snapshot only. No live streaming, broker login, automatic trade execution, or Elliott Wave in this release. Market replay is deferred indefinitely (superseded replay references in earlier drafts).

## D03 | Proposed | One source of calculations
Browser submits text or file with symbol and interval to a preview endpoint, then commits a reviewed batch by ID against a database revision. Reject stale previews. Read a snapshot at a chosen as-of time with revision, coverage, candles, indicator states, levels, evidence, and scenarios. Run the exact same pure Python engine for tests, API, and UI — never duplicate formulas in the frontend. No LLM required in the runtime; reconsider only for optional explanations.

## D04 | Open | Validation thresholds & reference profiles
Choose acceptable freshness threshold, zone clustering span (initial proposed: 15 points), hourly bar boundaries, numerical tolerance for workbook parity, Parabolic SAR initialization/reversal specification, and positional filters using workbook comparisons and historical checks. Track changes by rule version. No automatic setup activation for unverified rules.

## D05 | Accepted (Phase 0) | Revised Phase 0–6 roadmap order
- **Date:** 2026-12-29
- **Decision:** Adopt the revised `docs/ROADMAP.md` sequence: Phase 0 (Setup) → Phase 1 (F01 Formulas) → Phase 2 (T01 Data) → Phase 3 (T02/T03 Screen & API) → Phase 4 (T04 Junctions) → Phase 5 (T05/T06 Scenarios) → Phase 6 (Q01 Sign-off). Retire previous T07 replay task. Move indicator arithmetic from T04/T05 to F01.
- **Rationale:** Verifying deterministic arithmetic before building ingestion and UI prevents rework and guarantees a single calculation path. Deferring market replay keeps the first release focused and testable.
- **Tradeoff:** Interactive UI arrives in Phase 3 rather than immediately after import.
- **Supersedes:** Earlier flat T01–T07 sequence in initial `docs/ROADMAP.md`.

## D06 | Accepted (Phase 0) | Engineering governance, Ponytail FULL & RTK policy
- **Date:** 2026-12-29
- **Decision:** Use Ponytail **FULL** mode as the default engineering philosophy (project-local `.agents/skills/ponytail/`). Use local RTK (`rtk` CLI) only for orientation on verbose commands — never install global hooks without approval and never compress financial inputs, OHLC verification data, formula comparisons, critical errors, or final test failure evidence. Enforce modular monolith, TDD for financial math, one owner per shared file, independent review before merge, and owner approval before each phase.
- **Rationale:** Minimizes bloat and accidental complexity while preserving full auditability of financial numbers and test failures.
- **Tradeoff:** Slightly slower upfront ceremony before Phase 1 coding begins.
