---
name: kite-import
description: Implement and test Kite candle ingestion
---

Read docs/DATA.md. Compare early and later in both orders using a temporary database. Assert canonical keys, OHLC, source, revisions and status after reopening. Test malformed rows without partial commits.
