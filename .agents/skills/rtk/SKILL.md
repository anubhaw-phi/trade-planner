---
name: rtk
description: Reduce verbose Git and CLI output when RTK (Rust Token Killer) is available
---

Use when running verbose commands such as `git status`, `git log`, or directory listings for quick orientation.

- Check `rtk --version` and confirm RTK is installed locally (`rtk gain` verifies Rust Token Killer).
- Use `rtk git status` for orientation; fall back to plain `git status` if RTK is unavailable.
- Never install global hooks or alter unrelated agent configs without explicit owner approval.
- Never compress or filter:
  - Financial calculation inputs
  - OHLC data being verified
  - Formula comparisons or workbook parity diffs
  - Critical errors
  - Final test failure evidence
- Inspect full `git diff` and unfiltered test output before sign-off.
