---
name: testing-and-quality
description: Enforce TDD for financial math, leakage checks, unfiltered test evidence, and phase sign-off
---

Activate whenever writing tests, verifying a completed task, setting up CI, or executing Phase 6 (Q01) release checks.

## Required inputs
- Assigned task acceptance criteria, `docs/TESTING.md`, `docs/FORMULAS.md`, and minimized fixtures in `fixtures/`

## Rules
- Write failing deterministic tests before implementing financial calculations (TDD).
- Never use real portfolios, credentials, or private market exports in committed tests or logs; use synthetic or minimized fixtures.
- Always test future-candle leakage: mutating or appending later bars must not alter earlier confirmed outputs.
- Test error paths, missing history, stale previews, boundary timestamps (09:15/09:30/15:30 IST), and rollback behavior.
- Never claim correctness based on RTK-compressed output or partial test runs.

## Expected outputs
- Deterministic unit, integration, and (where applicable) UI/browser tests mapped to acceptance criteria
- Exact command list with unfiltered pass/fail output and explicitly noted skipped checks

## Verification
- Run `python scripts/check.py` plus all active test suites (`pytest`, `ruff`, `vitest`, `playwright` once configured) unfiltered. Confirm zero silent data loss or unverified claims.
