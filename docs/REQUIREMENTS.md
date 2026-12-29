# Product Requirements (Planning)

> Status: Planning baseline aligned with revised `docs/ROADMAP.md` (29 December 2026). No implementation authorised yet.

## Product Goal

Paste or upload a Kite NIFTY 50 export and immediately inspect which price levels matter near the latest spot price, where every level originated, and what would confirm or invalidate conditional scenarios — all locally, deterministically, and without a broker account.

## In Scope (This Release)

1. **Manual snapshot ingestion (Phase 2 / T01):** Paste tabular text or upload CSV with explicit instrument and timeframe selection. Preview new, identical, revised, invalid, and conflicting rows before atomic commit. Separate daily history adapter and session aggregation.
2. **Deterministic calculations (Phase 1 / F01):** Session levels, 15m opening range, EMA(5/10), JNSAR (with workbook parity tracking), Fibonacci retracements, classic pivots, and Parabolic SAR.
3. **Interactive local dashboard (Phase 3 / T02, T03):** Candlestick chart with independent indicator toggles, nearest levels panel, timeframe table (`5m`, `1H`, `Daily`), forming-bar distinction, and formula/input inspection per bar.
4. **Historical junctions & price action (Phase 4 / T04):** Dated search over daily/weekly/monthly extremes, manual and auto swing anchors, zone clustering (configurable span), and independent evidence families.
5. **Conditional scenarios (Phase 5 / T05, T06):** Default `WAIT` with explicit reason; bullish/bearish conditional setups with confirmation, invalidation, opposing target, and distances; clear separation between JustNifty guide rules and proposed price-action hypotheses.
6. **Release checks & data safety (Phase 6 / Q01):** Formula parity, import ordering idempotency, persistence across restart, backup/restore, narrow-screen responsiveness, keyboard accessibility, and automated future-data leakage regression checks.

## Explicitly Out of Scope

- **Market replay** (deferred indefinitely — no replay controls, simulation service, or backtesting UI; previous T07 retired).
- **Elliott Wave** (excluded).
- **Automatic order execution / broker integration / broker credentials.**
- **Live streaming market data feeds.**
- **Runtime AI / LLM dependencies.**
- **Win rates, profitability claims, or confidence scores.**
- **Multi-user / remote cloud hosting** (single-user local loopback app for this release).

## Non-Functional Requirements

- **Determinism:** Identical inputs always yield identical outputs.
- **Data integrity:** Zero silent data corruption, partial commits, or overwritten confirmed candles.
- **Privacy & security:** Uploads treated strictly as data; private files, exports, workbooks, and DBs excluded from Git and never sent to third parties.
- **Accessibility:** Color paired with text labels, keyboard selection, readable contrast, tabular fallback.
- **Resilience:** Failed imports preserve the last valid snapshot with its timestamp.

## Unresolved Decisions (Require Owner Input)

- **D01:** Formal approval of local stack (Python/FastAPI + SQLite + React/TypeScript/Vite/Lightweight Charts).
- **D04 — Freshness threshold:** Max age before a snapshot is marked stale and suppresses setups.
- **D04 — Zone clustering span:** Confirm initial proposed `15` points total span from first sorted level.
- **D04 — Hourly boundaries & positional filters:** Validate against reference workbook and JustNifty guide.
