# trade-planner | Roadmap for review

29 December 2026 · Phase 0 only authorised · Product implementation awaits owner approval

## First useful outcome

Paste a Kite export and see which levels matter near the last NIFTY 50 spot price, where they came from and what would confirm or invalidate a scenario. Every number links to a rule and input bars. Local snapshots refresh on import. Keep the current snapshot visible if the next import fails.

Market replay is deferred. Remove it from active tasks and acceptance gates. No replay controls, simulation service, backtesting UI, Elliott Wave, automatic orders or streaming in this release. Historical lookups and tests that detect future-data leakage remain in scope.

Proposed stack from D01: local Python/FastAPI and SQLite, React/TypeScript with Vite and Lightweight Charts. Start with pure Python calculations. Use one calculation path for tests, API and the dashboard. No runtime AI dependency. Owner approval of this roadmap authorises only the phase explicitly requested next.

## Delivery sequence

| Phase | Owner | Deliverable | What the owner can verify |
|---|---|---|---|
| 0 · Setup | Integrator | Check repo, skills, tool versions, update planning docs | Setup report and proposed diff, zero app changes |
| 1 · Formulas | Strategy + independent reviewer | F01 formula register, test fixtures, calculations and plain text sample report | Trace a number to a spreadsheet cell or dated pair of prices |
| 2 · Data | Data engineer | Existing T01 plus daily history adapter and session aggregation | Paste twice in either order, see correct candles after restart |
| 3 · Working screen | API and UI owners | T02 contract followed by T03 import, chart and formula panel | Paste a file, open the chart and select a bar to inspect inputs |
| 4 · Junctions | Analysis owner | T04 dated search, price action, Fibonacci anchors and zones | Select a zone and inspect January reactions alongside recent swings |
| 5 · Scenarios | Strategy and UI owners | T05 strategy timing and T06 conditional plan | Read why the system says WAIT and what would change it |
| 6 · Release checks | Independent QA | Q01 data integrity, formula parity, usability, backup and restore | Repeat a clean setup and correct a bad upload without losing data |

Earlier task IDs denote scope, not order. F01 precedes the existing T01. Move indicator arithmetic from T04/T05 to F01. Keep integration and strategy interpretation in T04/T05. Retire the previous T07 replay task. No phase starts automatically.

## Phase 0 — workspace only

Verify the checkout name or remote and preserve local edits. Inspect AGENTS.md, docs/ and .agents/skills/. Validate ponytail, rtk, kite-import, justnifty, price-action, chart-ui, trade-review, start-task and review-task. Check the RTK executable separately. Run python scripts/check.py. Record version, active location, verified or missing status, and test output. Align README, HANDOVER, DECISIONS and STRATEGY with this sequence and leave a reviewable diff. Preserve the existing ingest task. No scaffolding.

## Phase 1 — arithmetic before interface

F01a. Maintain a register per formula with source file, sheet, cell, inputs, timeframe, seed, smoothing coefficient, required history, availability time, output rounding and an independent expected result. Use closed candles for confirmed values. Allow a separately labelled forming-bar preview. Use full precision internally. Compare unrounded values to an agreed tolerance and display two decimals.

| Calculation | Proposed definition | Acceptance evidence |
|---|---|---|
| Session levels | First open, running high and low with first occurrence, latest close, prior completed session high/low and official close. Opening range uses first three closed 5m bars | Missing prior official close leaves gap unavailable. First 15-minute range stays pending until 09:30 IST |
| EMA | Previous EMA + alpha × (input − previous EMA). Seed from first valid value for workbook comparison | Test 5-close, 5-high, 5-low, 10-close with constant, rising and falling inputs. Preserve workbook coefficients |
| JNSAR | Mean of the preceding five completed rows of three EMA5 series (15 values). Current row excluded. Next value advances by one completed bar | Hand calculation, workbook comparison, insufficient history, future-bar mutation and one-bar offset tests |
| Fibonacci | Recovery = low + ratio × range. Pullback = high − ratio × range. Ratios 0.236, 0.382, 0.5, 0.618, 0.786 | Manual dated anchors first. Reject inverted or zero ranges. Label developing extremes |
| Classic pivot | P = (H + L + C) / 3 from prior completed period. R1 = 2P − L, S1 = 2P − H, R2/S2 = P ± (H − L) | Daily first. Weekly/monthly require complete prior periods |
| Parabolic SAR | Separate from JNSAR. Wilder step 0.02, cap 0.20. Document seed, clamp, extreme point, reversal equality and reset | Compare independent rising, falling, flat and reversal series before enabling |

F01b. Workbook differences found in row 31 of the supplied copies. Verify complete ranges and initialization before enabling a profile.

- SAR.xlsx, SAR=SAAR!J31 uses SUM(G26:I30)/15. G/H/I use 0.333333. F uses 0.18181 for EMA10.
- Stock Market Nifty.xlsx, Data.D!K31 uses AVERAGE(I26:I30,AI26:AJ30). Data.H!K31 uses AVERAGE(I26:I30,AH26:AI30). Close uses 0.333333 and high/low use 0.3333. J uses 0.1818181.
- Propose Stock Market Nifty.xlsx as the daily/hourly reference and SAR.xlsx as a separate comparison. Show the selected reference. Never blend them. Where cells are missing, Excel SUM/15 and AVERAGE can diverge. Suppress operational values until the window is complete. Label 5m JNSAR experimental.
- Keep source files private. If unavailable, document missing inputs, use independent worked examples and leave workbook parity unverified. Never infer a pass from earlier chat values.

F01c. Acceptance examples from the supplied data

1. 22 Dec 2026 high 25,609.55 to 28 Dec low 25,163.55 gives 61.8% recovery 25,439.18.
2. 29 Dec 2026 range 25,293.20 to 25,428.95 gives 38.2% pullback 25,377.09. This high belongs to a potentially forming bar.
3. At 09:50 IST the 09:45 bar closed at 25,417.15. A forming 09:50 row may update the preview but cannot confirm any trigger.
4. With five complete rows of constant H=110, L=90, C=100, JNSAR for row six is 100 even if row six changes.

## Phase 2 — reliable data

Follow DATA.md. Preview new, identical, revised, invalid and conflicting rows. Store revisions atomically. Never silently replace a confirmed candle with older input. Identify instrument and timeframe explicitly. Preserve official daily candles separately from intraday aggregates. Anchor regular bars at 09:15 IST. Document the final partial hour, holidays, gaps and special sessions. Check hour boundaries against the reference before publishing hourly JNSAR.

Gate: supplied small fixtures yield three unique rows in both import orders, 10:50 high 25,366.00 and close 25,344.65. Full exports, if present, yield 853 keys from 790 and 690 rows with one revised overlap. Confirm rollback, persistence and recomputation after corrections.

## Phase 3 — screen and API

Freeze preview, commit and snapshot examples before dividing UI/API work. The API returns data revision, last confirmed bar, freshness, coverage, OHLC, indicator status, anchors and reasons for exclusions. Reject stale previews. Never recompute indicators in React.

### Dashboard layout

- Top bar — NIFTY 50 spot, timeframe, last imported price, IST snapshot time, last confirmed bar, freshness and Paste / Upload. A badge distinguishes manual snapshots from a streaming feed.
- Import drawer — paste text or choose file, check symbol and interval, view counts and conflicting rows, confirm update or cancel. Successful import retains zoom and selection where valid.
- Main area — roughly two thirds candlestick chart and one third nearest levels. Show only selected overlays by default. The forming candle has a distinct outline and text label. Toggle EMA, PSAR, JNSAR, pivots and Fibonacci independently.
- Below chart — 5m, hourly and daily table with current vs next JNSAR, PSAR, EMA channel, trend and verification status. Show unavailable and why instead of a zero.
- Phase 4 adds a selectable zone list with signed distance in points and dated details below. Phase 5 adds the scenario summary beside the price and an expandable plan panel. Hide unfinished sections until delivered.
- On narrow screens stack chart, levels, plan and evidence. Use labels as well as colour, keyboard selection, readable contrast and an accessible table. Empty state offers an import. Errors preserve the last valid snapshot with its timestamp.

## Phase 4 — major junctions

Scan available historical daily, weekly and monthly extremes. Record source, date, high or low, exact level, signed distance, close and next session outcome if available. Distinguish daily observations from intraday sequences. Include failures and missing coverage. Proposed clustering uses a configurable maximum total span of 15 points from the first sorted level. Show independent evidence families without counting duplicate bars as votes. Rank nearest above, overlapping and below separately.

Show manual swing anchors first. Auto-swings require two strictly lower highs or higher lows on each side. Publish the pivot only after the second right-side candle closes. Detect opening range, higher highs/lows, lower highs/lows, close through, retest and failure separately.

Gate: near 25,440 show 22 Jan 2026 high 25,435.75 and close 25,289.90, 29 Jan high 25,458.15 and close 25,418.90, plus December Fibonacci 25,439.18 as distinct evidence. Do not force all three into one zone. Two observations do not justify a probability.

## Phase 5 — conditional plan

Verify guide sections for hourly and positional JNSAR timing, filters and reversal handling separately. Track guide rules and proposed price-action rules independently. Start with WAIT. Show bullish and bearish scenarios with confirmation, invalidation, nearest opposing target and distances. Compute reward/risk only if an explicit entry and valid levels exist. Avoid orders, win rates and confidence scores.

Example proposed breakout: closed bar above resistance followed by a later test closing above it. A close back inside cancels the setup. Mirror downside. For a pullback require an excursion into support and a close above it. Show the triggering bar and rule. Missing, stale or conflicting inputs suppress affected setups. Decide freshness threshold and zone span with owner before activation.

## Phase 6 — sign-off

Run deterministic unit, integration and browser tests. Compare workbook values, test imports in both orders, restart and restore a backup, exercise stale snapshots, narrow displays and keyboard use. Confirm later bars cannot change earlier confirmed calculations. This is an automated regression check, not a replay feature. Report unverified strategies. No claims of profitability.

## Handover

Each phase has one integrator. Keep tests with their implementation. Record changed paths, command output, screenshots for UI changes, unresolved issues and next proposed scope in HANDOVER.md. A reviewer checks financial evidence independently. Ask for owner review before advancing.
