---
name: formula-validation
description: Register, verify, and test deterministic financial formulas against independent calculations and workbooks
---

Activate during Phase 1 (F01) and whenever adding, modifying, or auditing any indicator, pivot, Fibonacci, session level, or strategy formula.

## Required inputs
- `docs/FORMULAS.md`, `docs/STRATEGY.md`, and `docs/ROADMAP.md`
- Source workbook reference (file, sheet, cell, smoothing alpha, seed) when available privately, or independent hand-worked examples

## Rules
- Single source of truth: pure Python calculation functions only; never duplicate formulas in the frontend.
- Keep full precision internally (integer hundredths for stored OHLC where specified); display two decimals.
- Record seed, smoothing coefficient, warm-up/required history, availability timestamp, and rounding policy per formula.
- Use closed candles for confirmed values; label any forming-bar preview separately.
- Never blend conflicting workbook profiles (`Stock Market Nifty.xlsx` vs `SAR.xlsx`). Suppress values when required history is incomplete.

## Expected outputs
- Updated entry in `docs/FORMULAS.md` with explicit parity status (`verified`, `unverified`, or `experimental`)
- Deterministic unit tests covering constant, rising, falling, reversal, insufficient-history, one-bar offset, and future-bar mutation cases

## Verification
- Run focused then full unfiltered pytest/check commands. Report exact tolerances, mismatches, and any unverified workbook parity.
