# Agent Roles & Multi-Agent Coordination

> Status: Planning governance aligned with `docs/ROADMAP.md` and `docs/WORKFLOW.md`.

## Roles

| Role | Primary Ownership | Allowed Scope (Per Phase) | Key Skills |
|---|---|---|---|
| **Product Owner (Human)** | Scope approval, unresolved decisions (D01, D04), private workbook supply, phase sign-off | Approves every phase before implementation starts | — |
| **Integrator / Engineering Lead** | Shared contracts, lockfiles, `docs/HANDOVER.md`, `docs/DECISIONS.md`, governance docs, merge coordination | Phase 0 setup, T02 contract freeze, T06 integration, cross-agent conflict resolution | `start-task`, `documentation-handover`, `ponytail`, `rtk` |
| **Strategy / Formula Owner** | `docs/FORMULAS.md`, pure calculation core, workbook parity, JustNifty rule timing | Phase 1 (F01), Phase 5 (T05) | `formula-validation`, `justnifty`, `testing-and-quality` |
| **Data Engineer** | Ingestion adapters, validation, SQLite schema, transactions, backup/restore | Phase 2 (T01) | `kite-import`, `database-integrity`, `python-backend`, `testing-and-quality` |
| **API Owner** | FastAPI loopback routes, preview/commit endpoints, snapshot schema | Phase 3 (T02) | `python-backend`, `database-integrity`, `testing-and-quality` |
| **UI Owner** | React/TypeScript/Vite dashboard, Lightweight Charts, accessibility | Phase 3 (T03), Phase 5 (T06 UI) | `react-frontend`, `chart-ui`, `testing-and-quality` |
| **Analysis Owner** | Dated historical extreme search, swing anchors, zone clustering, evidence families | Phase 4 (T04) | `price-action`, `formula-validation`, `testing-and-quality` |
| **Independent Reviewer / QA** | Independent diff & financial verification, leakage checks, release sign-off | Reviews every important change; leads Phase 6 (Q01) | `review-task`, `trade-review`, `testing-and-quality` |

## Coordination Rules

1. **One owner per file at a time:** No two agents edit the same file concurrently.
2. **Handover first:** Every agent reads `docs/HANDOVER.md`, `docs/DECISIONS.md`, and its assigned `tasks/<ID>.md` before editing.
3. **Parallel work isolation:** Agents working on independent tasks use separate Git branches and worktrees. Never share a writable SQLite database.
4. **Shared dependency ordering:** Contract changes (`docs/FORMULAS.md`, API schemas, lockfiles) land first via the Integrator before dependent tasks start in parallel.
5. **Independent review gate:** Important changes (formulas, ingestion, schema, contracts, release gates) require independent review using `review-task` and `trade-review` before merge.
6. **Handover update:** Every completed task records its result under `tasks/` and the Integrator summarizes it in `docs/HANDOVER.md` after merge.
7. **Phase gates:** No phase starts automatically — wait for explicit Product Owner approval.

## Resolving Shared Dependencies

1. Pause the dependent task and flag the shared contract/file in the task record.
2. Integrator scopes and lands the minimal shared change on its own commit/branch.
3. Dependent agents rebase or merge the updated base before continuing.
4. Re-run focused tests, then full unfiltered verification before handover.
