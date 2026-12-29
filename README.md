# trade-planner | NIFTY 50 analysis workspace

Phase 0 planning and engineering governance repository. **No running trading application, frontend/backend scaffold, or trading algorithm exists yet.** Implementation requires explicit product owner approval.

Open this repository in Antigravity (including hidden `.agents/`). Start with [docs/HANDOVER.md](docs/HANDOVER.md), [docs/DECISIONS.md](docs/DECISIONS.md), and [docs/ROADMAP.md](docs/ROADMAP.md).

Run `python scripts/check.py` from the repository root (on Windows, `py scripts/check.py` also works) to verify planning documents, skills metadata, Ponytail integrity, and fixture evidence. Keep private exports, workbooks, and SQLite databases outside Git.

## First Antigravity Prompt (After Phase 0 Approval)
Read `AGENTS.md`, `docs/HANDOVER.md`, and `docs/ROADMAP.md`. Follow `.agents/skills/start-task/SKILL.md` for the owner-approved phase (next proposed: **Phase 1 — F01 formulas**). In planning mode return the scope, file changes, acceptance tests, and unresolved decisions before implementing.

## Product Loop
Paste or upload Kite export → inspect counts, errors, and conflicts → refresh the local snapshot → inspect nearest levels and dated evidence → read conditional scenarios (default `WAIT`). No broker account, live streaming, automatic orders, Elliott Wave, or market replay in this release.

## Key Documentation
- [docs/ROADMAP.md](docs/ROADMAP.md) — Phase 0–6 delivery sequence (supersedes earlier order)
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — modular monolith & single-source-of-truth design
- [docs/FORMULAS.md](docs/FORMULAS.md) — formula register & workbook parity tracking
- [docs/DATA.md](docs/DATA.md) — candle contract & overlap-safe import invariants
- [docs/STRATEGY.md](docs/STRATEGY.md) — analysis rules & conditional scenario hypotheses
- [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) — in-scope and out-of-scope requirements
- [docs/UI-SPEC.md](docs/UI-SPEC.md) — dashboard layout & states
- [docs/TESTING.md](docs/TESTING.md) — TDD, leakage checks, and verification strategy
- [docs/AGENT-ROLES.md](docs/AGENT-ROLES.md) — roles & multi-agent coordination
- [docs/SKILLS.md](docs/SKILLS.md) — full registry of 15 workspace skills
- [docs/WORKFLOW.md](docs/WORKFLOW.md) — engineering workflow & approval gates
- [docs/DECISIONS.md](docs/DECISIONS.md) — decision log (D01–D06)
- [docs/HANDOVER.md](docs/HANDOVER.md) — current status & return format
- [docs/CHANGELOG.md](docs/CHANGELOG.md) — planning and release history
