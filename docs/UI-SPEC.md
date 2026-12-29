# UI Specification (Phase 3–5 — Planning)

> Status: Planning only. No `web/` scaffold exists yet. Unfinished phase sections stay hidden until delivered.

## Guiding Principles

- **Display only:** Zero indicator or price math in React/TypeScript. All values, distances, statuses, and exclusion reasons come from the backend API.
- **Transparency:** Every number links back to its rule and input bars. Show `unavailable` with an explicit reason instead of `0`.
- **Snapshot honesty:** Badge clearly distinguishes manual snapshot from streaming feed. Forming candle has a distinct outline and text label.
- **Accessibility:** Pair color with text labels, support keyboard navigation/selection, maintain readable contrast, and provide an accessible table view.
- **Error safety:** Failed imports or API errors preserve the last valid snapshot and its IST timestamp.

## Layout Structure

### 1. Top Bar (Phase 3)
- Instrument (`NIFTY 50` spot) and active timeframe selector
- Last imported price
- IST snapshot timestamp and last confirmed bar timestamp
- Freshness indicator + manual-snapshot badge
- `Paste / Upload` action to open import drawer

### 2. Import Drawer (Phase 3)
- Paste clipboard text or choose file
- Explicit instrument and interval selector (remembered default, never guessed from headers)
- Preview summary: new, identical, revised, invalid, and conflicting row counts with row numbers
- Confirm update or cancel; reject stale previews cleanly
- Successful import retains chart zoom and selection where still valid

### 3. Main Area (Phase 3)
- **Left (~2/3 width):** Candlestick chart (TradingView Lightweight Charts)
  - Only selected overlays shown by default
  - Independent toggles for EMA, PSAR, JNSAR, pivots, and Fibonacci
  - Forming candle rendered with distinct outline and text label
  - Clicking/selecting a bar inspects its exact OHLC and formula inputs
- **Right (~1/3 width):** Nearest levels list (above, overlapping, below ranked separately)

### 4. Below-Chart Timeframe Table (Phase 3)
- Rows for `5m`, `1H`, and `Daily`
- Columns: current JNSAR, next JNSAR, PSAR, EMA channel, trend, verification status (`verified` / `unverified` / `experimental` / `unavailable` + reason)

### 5. Incremental Phase Additions (Hidden Until Delivered)
- **Phase 4 — Historical Junctions & Zones:** Selectable zone list with signed distance in points; expandable dated evidence details showing source, date, high/low, exact level, close, next-session outcome, and independent evidence families.
- **Phase 5 — Conditional Plan:** Scenario summary beside price (default `WAIT` + reason) and expandable plan panel with bullish/bearish confirmation, invalidation, opposing target, distances, triggering bar, and rule reference.

## States to Handle

- **Empty state:** Clear prompt to paste or upload first Kite export.
- **Loading / refreshing:** Non-destructive state keeping prior snapshot visible.
- **Conflict / invalid upload:** Display exact row errors and conflicts; never partially update.
- **Stale snapshot:** Prominent staleness warning; affected conditional setups suppressed to `WAIT`.
- **Narrow screen:** Vertical stack — chart → nearest levels → plan (Phase 5) → evidence (Phase 4).

## Unresolved Decisions

- Lightweight Charts license attribution placement and exact theme tokens (light/dark default).
- Exact keyboard shortcuts for bar selection, zone cycling, and drawer toggle.
