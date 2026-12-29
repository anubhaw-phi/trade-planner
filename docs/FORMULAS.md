# Formula Register (Phase 1 / F01 — Planning)

> Status: Register scaffolded during Phase 0. No formula code is implemented yet. Workbook parity is **unverified** until private reference workbooks are supplied and tested in Phase 1 (F01).

## Core Rules

1. **Single source of truth:** Every formula lives in one pure Python function used by tests, API, and UI.
2. **Precision:** Full floating-point/exact internal precision; stored candle OHLC as integer hundredths (`docs/DATA.md`); display rounded to 2 decimal places.
3. **Closed vs forming candles:** Confirmed values use closed candles only. Forming-bar previews must be labelled separately and can never confirm a trigger.
4. **No future-data leakage:** Mutating or appending bars after time `t` must never change confirmed outputs at `<= t`.
5. **No blending:** Conflicting workbook profiles are tracked separately and never mixed. Missing history suppresses operational values (`unavailable` + reason, never `0`).

## Registered Calculations

| ID | Formula | Proposed Definition | Timeframe / Scope | Required History & Seed | Availability | Status |
|---|---|---|---|---|---|---|
| F-SES-01 | Session levels | First open, running high/low (with first occurrence), latest close, prior completed session H/L & official close. Gap requires prior official close. | Intraday / Daily | Prior completed session for prior H/L/C and gap | Running levels live as preview; prior session confirmed | Unverified |
| F-SES-02 | Opening range (15m) | High/low of first three closed 5m bars (`09:15`, `09:20`, `09:25` IST). | 5m | 3 closed 5m bars | Pending until `09:30` IST | Unverified |
| F-EMA-01 | EMA(5) H/L/C & EMA(10) C | `EMA_t = EMA_{t-1} + alpha * (x_t - EMA_{t-1})`. Seed with first valid value for workbook comparison. | 5m, 1H, Daily | Seed + warm-up TBD in F01a | Confirmed bar close | Unverified |
| F-JNS-01 | JNSAR | Mean of preceding 5 completed rows of 3 EMA(5) series (15 values: H, L, C). Current row excluded. Next value advances by 1 completed bar. | Daily / 1H (5m experimental) | 5 completed rows of all 3 EMA(5) series | After prior 5th bar closes | Unverified |
| F-FIB-01 | Fibonacci retracement | Recovery = `low + r * (high - low)`. Pullback = `high - r * (high - low)`. Ratios: `0.236, 0.382, 0.5, 0.618, 0.786`. Reject inverted or zero ranges. | Any swing | Two dated anchors (manual first) | Confirmed anchors; developing extremes labelled provisional | Unverified |
| F-PIV-01 | Classic pivot | `P = (H + L + C) / 3`; `R1 = 2P - L`; `S1 = 2P - H`; `R2 = P + (H - L)`; `S2 = P - (H - L)`. | Daily first; W/M require complete prior periods | Prior completed period | Start of next period | Unverified |
| F-SAR-01 | Parabolic SAR | Separate from JNSAR. Wilder step `0.02`, cap `0.20`. Document seed, prior two-bar clamp, extreme point, reversal equality, and reset before enabling. | Per timeframe | Seed + reversal rules TBD in F01a | Confirmed bar close | Unverified |

## Known Workbook Differences (To Verify in F01b)

| Workbook | Sheet / Cell | Formula Pattern | EMA(5) Alpha | EMA(10) Alpha | Proposed Role |
|---|---|---|---|---|---|
| `SAR.xlsx` | `SAR=SAAR!J31` | `SUM(G26:I30)/15` | `0.333333` (G/H/I) | `0.18181` (F) | Separate comparison profile |
| `Stock Market Nifty.xlsx` | `Data.D!K31` | `AVERAGE(I26:I30,AI26:AJ30)` | Close `0.333333`; H/L `0.3333` | `0.1818181` (J) | Proposed daily reference |
| `Stock Market Nifty.xlsx` | `Data.H!K31` | `AVERAGE(I26:I30,AH26:AI30)` | Close `0.333333`; H/L `0.3333` | `0.1818181` (J) | Proposed hourly reference |

> Note: Where cells are missing, Excel `SUM/15` and `AVERAGE` can diverge. Suppress operational values until the 15-value window is complete. Keep source workbooks private outside Git.

## Acceptance Examples (From `docs/ROADMAP.md` F01c)

1. `22 Dec 2026` high `25,609.55` to `28 Dec` low `25,163.55` → `61.8%` recovery `25,439.18`.
2. `29 Dec 2026` range `25,293.20` to `25,428.95` → `38.2%` pullback `25,377.09` (note: high belongs to potentially forming bar).
3. At `09:50 IST`, the `09:45` bar closed at `25,417.15`; a forming `09:50` row may update preview only, never confirm a trigger.
4. Five complete rows of constant `H=110, L=90, C=100` → row 6 JNSAR is `100` even if row 6 changes.

## Unresolved Decisions

- Numerical comparison tolerance for workbook parity tests (unrounded float comparison).
- Exact Parabolic SAR seed, prior two-bar clamp, and reversal equality specification.
- Official hourly bar boundary alignment against `Stock Market Nifty.xlsx` `Data.H`.
- JustNifty guide rules for hourly/positional JNSAR filters and reversal timing (verify separately in Phase 5 / T05).
- Whether 5m JNSAR remains experimental permanently or graduates after validation.
