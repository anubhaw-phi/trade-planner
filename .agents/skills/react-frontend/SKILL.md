---
name: react-frontend
description: Build and maintain the React, TypeScript, Vite, and Lightweight Charts local dashboard
---

Activate during Phase 3+ when implementing or modifying `web/` UI components, state handling, or API client code.

## Required inputs
- `docs/UI-SPEC.md`, `docs/ARCHITECTURE.md`, frozen API contract examples, and the assigned task file

## Rules
- Zero financial calculation logic in React/TypeScript — render values, statuses, and distances returned by the backend API.
- Use explicit text labels alongside color, keyboard navigation, readable contrast, and responsive stacking on narrow screens.
- Clearly distinguish manual snapshots from streaming feeds, and forming candles from confirmed candles.
- Preserve the last valid snapshot with its timestamp on import or network errors.
- Check Lightweight Charts license and attribution requirements before shipping.
- Keep dependencies minimal; do not add UI frameworks or state libraries without justification.

## Expected outputs
- Small, accessible React/TypeScript components matching `docs/UI-SPEC.md`
- Vitest tests for UI state and Playwright smoke coverage for critical paste-to-chart flows (once configured)

## Verification
- Run build, typecheck, Vitest, and Playwright checks (when configured) unfiltered. Attach screenshots for UI changes in handover.
