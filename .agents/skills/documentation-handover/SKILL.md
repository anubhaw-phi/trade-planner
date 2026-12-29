---
name: documentation-handover
description: Maintain consistent project documentation, changelog, decisions, and task handovers
---

Activate at the start and end of every phase or task, whenever decisions change, or when preparing a reviewable handover.

## Required inputs
- `docs/HANDOVER.md`, `docs/DECISIONS.md`, `docs/ROADMAP.md`, `docs/CHANGELOG.md`, and the active task record under `tasks/`

## Rules
- Read `docs/HANDOVER.md` before starting any task. Never rely on chat history as the sole specification.
- Update `docs/HANDOVER.md` after every completed task using the required return format (task, owner, branch, commits, changed paths, decisions, exact checks/output, unresolved risks, repro steps, next task).
- Append new architectural or scope decisions to `docs/DECISIONS.md` with date, status, rationale, tradeoff, and superseded ID.
- Record notable project/doc changes in `docs/CHANGELOG.md`.
- Mark unresolved decisions explicitly; never invent financial rules, parity passes, or implementation results.
- Only one agent (the integrator) updates shared handover and governance docs at a time.

## Expected outputs
- Synchronized docs with no contradictions across `README.md`, `AGENTS.md`, and `docs/*`
- Complete, reviewable task handover ready for owner or independent reviewer sign-off

## Verification
- Run `python scripts/check.py` and inspect the full `git diff` to confirm documentation consistency and no unintended changes.
