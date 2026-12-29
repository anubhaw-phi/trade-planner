# Decision log
## D01 | Proposed | local single-user browser app
One repo. Python with uv and FastAPI, standard csv and sqlite3 for import, pure calculation functions, pytest and Ruff. React, TypeScript, Vite and TradingView Lightweight Charts for interaction. Check chart license and attribution before shipping. Vitest for UI state and Playwright for a paste-to-chart smoke test. Lock dependencies at implementation. Production serves the built UI from the same loopback process. Restrict host and origin, cap uploads and keep private files in the user's data directory. Back up before migrations and verify restore. Revisit hosting, authentication and database choice if remote users are needed.
Why this choice? A Python calculation core can run in replay and API tests. SQLite keeps one-user operation simple. React gives precise control over candle selection and evidence panels. Cost is two toolchains. A TypeScript-only build reduces tooling. Streamlit is a smaller prototype if custom chart interaction is dropped.
## D02 | Requested | manual refresh
Kite paste and file upload share one import path. Snapshot only. No streaming, broker login, trade execution or Elliott Wave in this phase.
## D03 | Proposed | one source of calculations
Browser submits text or file with symbol and interval to a preview endpoint, then commits a reviewed batch by ID against a database revision. Reject stale previews. Read a snapshot at a chosen as-of time with revision, coverage, candles, indicator states, levels, evidence and scenarios. Run the same engine for replay. No LLM required in the runtime. Reconsider only for optional explanations.
## D04 | Open | validation
Choose acceptable freshness, zone span, hourly boundaries and positional filters using replay and workbook comparisons. Track changes by rule version. No automatic setup activation for unverified rules.
Append decisions with date, status, rationale, tradeoff and superseded ID.
