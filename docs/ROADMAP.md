# Roadmap and gates
| Order | Owner and scope | Exit evidence |
|---|---|---|
| T01 | Data agent, import and storage | Both upload orders pass and revisions survive restart |
| T02 | Integrator, API and snapshot schema | Contract examples for preview, commit, conflict, stale and empty states |
| T03 | UI agent, web/ | Paste or upload, counts, last confirmed time, gaps and candlestick view |
| T04 | Analysis agent, engine/ | Dated historical levels, swing anchors, Fibonacci and SAR tests |
| T05 | Strategy agent, indicators/ | Workbook JNSAR parity and guide rule register across timeframes |
| T06 | Integrator, report and UI | Select a zone to see evidence, triggers, invalidations, WAIT and data quality |
| T07 | QA, replay/ | Prefix-only evaluation, correction tests, failure cases and measured outcomes |
T03, T04 and T05 can proceed in parallel once T02 contracts are frozen. T06 needs all three. Test each feature as it lands. Before using scenarios for decisions, replay unseen sessions, record costs and slippage assumptions, include all failed triggers and compare against a baseline. Report coverage and sample sizes.
