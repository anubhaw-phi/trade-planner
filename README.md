# Trade | NIFTY 50 analysis workspace
Planning kit. No running trading application yet. Open the extracted trade folder in Antigravity, including hidden .agents. Start with docs/DECISIONS.md and docs/HANDOVER.md. Run python scripts/check.py from this folder (Windows also supports py scripts/check.py with a Python launcher). This verifies the kit only. Initialize local Git with git init if this is a fresh extraction. Commit the baseline before parallel work. Keep private exports outside Git.

## First Antigravity prompt
Read AGENTS.md and follow .agents/skills/start-task/SKILL.md for T01 in planning mode. Verify the kit, show the proposed file changes and tests, and identify unresolved decisions. Do not implement until the stack is agreed. After agreement implement T01 only, then use .agents/skills/review-task/SKILL.md. Return the handover with the diff and test output.

## Product loop
Paste or upload → inspect counts and conflicts → refresh the local snapshot → inspect the nearest zones and dated evidence → read conditional scenarios → replay. No broker account needed. See docs/DATA.md, docs/STRATEGY.md and docs/ROADMAP.md.
