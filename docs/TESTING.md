# Testing & Quality Strategy

> Status: Phase 0 baseline uses `python scripts/check.py`. Full test suites (`pytest`, `ruff`, `vitest`, `playwright`) and CI are added when Phase 1/2 implementation is approved.

## Core Testing Principles

1. **Test-driven development (TDD) for financial math:** Write failing deterministic tests before implementing any formula.
2. **Unfiltered evidence:** Never report pass/fail correctness from RTK-compressed output or truncated logs. Record exact commands and full observed outputs.
3. **Minimized & synthetic fixtures only:** Never commit private market exports, real portfolios, workbooks, or credentials into tests or CI logs.
4. **No future-data leakage:** Every calculation and zone/scenario module must pass prefix-only / future-mutation tests ensuring bars after time `t` cannot alter confirmed outputs at `<= t`.
5. **No silent data corruption:** Test malformed rows, rollback, duplicate rows, conflicting closed bars, and restart persistence.

## Test Layers (Planned by Phase)

| Layer | Phase | Tooling (Proposed D01) | What It Covers |
|---|---|---|---|
| Planning kit check | Phase 0 (Active) | `python scripts/check.py` | Required docs, skill frontmatter, Ponytail SHA256/license, fixture invariants |
| Formula unit & parity tests | Phase 1 (F01) | `pytest` | Constant, rising, falling, reversal, insufficient history, 1-bar offset, future-bar mutation, workbook parity (when private files supplied) |
| Ingestion & SQLite tests | Phase 2 (T01) | `pytest` | Both import orders (`early`→`later` and `later`→`early`), idempotency, CRLF/BOM/tabs, OHLC violations, timestamp offsets, atomic rollback, audit history, restart persistence |
| API contract & integration | Phase 3 (T02) | `pytest` | Preview/commit lifecycle, stale preview rejection, upload caps, loopback checks, snapshot payload schema |
| UI state & E2E smoke | Phase 3+ (T03–T06) | `vitest`, `playwright` | Paste-to-chart smoke test, forming candle label, error preserves prior snapshot, narrow viewport, keyboard access, stale warning |
| Release & backup checks | Phase 6 (Q01) | All suites + manual checklist | Clean setup repeatability, backup & restore, full formula parity audit, accessibility check |

## Current Active Checks (Phase 0)

- `python scripts/check.py` — validates planning documents, skill metadata, Ponytail integrity, and `fixtures/early.csv` / `fixtures/later.csv` overlap evidence.
- `rtk --version` and `rtk gain` — verifies local RTK CLI (Rust Token Killer) installation.
- `git status` / full `git diff` — confirms no unintended modifications or application scaffolding.

## Regression Gate (Not Market Replay)

Market replay is deferred indefinitely. Automated tests that truncate future bars or mutate bars after cutoff `t` remain mandatory as leakage regression checks — they are unit/integration safeguards, not a replay feature.

## CI Policy

Add CI at the first approved implementation commit to run active checks on each PR using synthetic/minimized fixtures only.
