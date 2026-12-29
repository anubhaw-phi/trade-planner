# Changelog

All notable planning, governance, and implementation changes are recorded here.

## [Unreleased] — Phase 0 Engineering Environment & Project Setup (2026-12-29)

### Added
- Project-local workspace skills under `.agents/skills/`: `formula-validation`, `python-backend`, `react-frontend`, `database-integrity`, `testing-and-quality`, `documentation-handover`.
- Planning documentation: `docs/ARCHITECTURE.md`, `docs/FORMULAS.md`, `docs/REQUIREMENTS.md`, `docs/UI-SPEC.md`, `docs/TESTING.md`, `docs/AGENT-ROLES.md`, `docs/CHANGELOG.md`.

### Changed
- `docs/ROADMAP.md` (owner-revised working copy preserved): adopted Phase 0–6 delivery sequence with F01 formulas preceding T01 ingestion; deferred market replay indefinitely (retired T07); excluded Elliott Wave.
- `AGENTS.md`: merged Ponytail FULL mode default, RTK usage/never-compress rules, and Phase 0–6 engineering governance while preserving all existing rules.
- `README.md`, `docs/WORKFLOW.md`, `docs/DECISIONS.md`, `docs/HANDOVER.md`, `docs/SKILLS.md`, `docs/STRATEGY.md`, `docs/DATA.md`: aligned with revised roadmap, deferred replay, and expanded skills registry.
- `.agents/skills/rtk/SKILL.md`: expanded explicit never-compress list and local-only hook rule.
- `scripts/check.py`: updated documentation and skills verification checks for all 15 skills and new planning docs.

### Notes
- No application functionality, frontend/backend scaffold, or trading algorithms created.
- Initial commit on `main` (`bdfeefd`) established before Phase 0 setup edits.
- Pending Product Owner review and approval before Phase 1 (F01).
