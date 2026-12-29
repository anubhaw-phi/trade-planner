# Project Skills Registry

Read the matching `.agents/skills/<name>/SKILL.md` before starting each task. If automatic skill discovery fails, read the file directly.

- **Ponytail source:** Project-local copy from `https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md` (MIT license included; SHA256 verified by `scripts/check.py`). Default level: **FULL**. Do not install a duplicate global plugin.
- **RTK source:** Local binary `rtk` (Rust Token Killer, `https://github.com/rtk-ai/rtk`). Verify with `rtk --version` and `rtk gain`. No global hooks installed. Never compress financial inputs, OHLC verification data, formula comparisons, critical errors, or final test failures.

## Registry (15 Project-Local Skills)

| Skill Name | Purpose | Activation Conditions | Required Inputs | Expected Outputs | Verification Requirements |
|---|---|---|---|---|---|
| `ponytail` | Smallest complete change, YAGNI, concise replies (FULL mode default) | Any coding, refactoring, review, or dependency choice | Task scope & touched code | Minimal working diff with edge-case handling | One small test/assert for non-trivial logic |
| `rtk` | Optional output reduction for verbose Git/CLI commands | Quick orientation on `git status`, `git log`, etc. | Local `rtk` CLI | Compressed orientation output (never for critical data) | Unfiltered `git diff` and test failures before sign-off |
| `kite-import` | Implement and test Kite candle ingestion | Phase 2 (T01) or any candle parser/adapter change | `docs/DATA.md`, `fixtures/` | Preview/commit ingestion logic & tests | Both import orders, reopening DB, rollback on malformed rows |
| `justnifty` | Validate SAR, JNSAR indicators, and rule timing | Phase 1 (F01) / Phase 5 (T05) indicator parity work | `docs/STRATEGY.md`, `docs/FORMULAS.md`, private workbooks | Cell-traced parity checks & withheld signals on mismatch | Constant/rising/reversing series & future-bar perturbation |
| `price-action` | Swing anchors, historical junctions, conditional scenarios | Phase 4 (T04) / Phase 5 (T05/T06) analysis work | `docs/STRATEGY.md`, historical bars | Source bar IDs, dates, distances, confirmation times | January examples, broken-level case, cutoff leakage check |
| `chart-ui` | Snapshot chart and evidence panel behavior | Phase 3+ (T03–T06) chart & panel UI work | `docs/UI-SPEC.md`, API snapshot contract | Display-only chart, forming label, keyboard evidence | Paste, duplicate, conflict, WAIT, narrow screen, stale states |
| `trade-review` | Review for data loss, leakage, and misleading analysis | Any review gate or Phase 6 (Q01) QA | Diff, acceptance criteria, `docs/HANDOVER.md` | Prioritized defect list with reproduction steps | Independent test run, re-import older data, precision & leakage |
| `start-task` | Scope a task and check workspace before edits | Beginning any task (planning or implementation) | `AGENTS.md`, `docs/HANDOVER.md`, `tasks/<ID>.md` | Scope, decisions, skills, collisions, tests | `git status` and `python scripts/check.py` |
| `review-task` | Independently verify a task and prepare handover | Finishing a task / before merge | Base diff, acceptance criteria, `trade-review` | Findings, blockers, task handover | Unfiltered test runs and doc consistency check |
| `formula-validation` | Register & verify deterministic formulas and profiles | Phase 1 (F01) or any formula change | `docs/FORMULAS.md`, `docs/STRATEGY.md`, workbooks/examples | Formula register update & deterministic tests | Unfiltered tests, tolerance & parity status reported |
| `python-backend` | Modular-monolith Python/FastAPI backend & pure engine | Phase 2+ Python backend, API, or engine edits | `docs/ARCHITECTURE.md`, `docs/DATA.md`, task spec | Minimal Python modules & thin API routes | Unfiltered `pytest`, `ruff`, `check.py`; no duplicate math |
| `react-frontend` | React/TypeScript/Vite/Lightweight Charts dashboard | Phase 3+ `web/` edits | `docs/UI-SPEC.md`, frozen API examples | Accessible display-only components & state tests | Build, typecheck, Vitest/Playwright, UI screenshots |
| `database-integrity` | SQLite schema, atomic commits, audits, backup/restore | Phase 2+ schema, migration, or transaction work | `docs/DATA.md`, `docs/ARCHITECTURE.md`, `fixtures/` | Transactional writes, audit history, backup/restore | Fresh connection reopen, idempotency, reverse order, rollback |
| `testing-and-quality` | TDD for math, leakage checks, CI, unfiltered sign-off | Writing tests, CI setup, or Phase 6 (Q01) | `docs/TESTING.md`, task criteria, `fixtures/` | Deterministic test suite & exact command output | Full unfiltered suite runs; zero private data committed |
| `documentation-handover` | Keep docs, changelog, decisions, and handovers aligned | Start/end of phases/tasks or decision changes | `docs/HANDOVER.md`, `docs/DECISIONS.md`, `docs/CHANGELOG.md` | Synchronized docs & reviewable handover | `python scripts/check.py` and full `git diff` |
