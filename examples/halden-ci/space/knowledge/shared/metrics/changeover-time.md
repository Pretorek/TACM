---
type: Metric
title: Changeover time
description: Minutes from last good part to first good part on Line 2.
status: stable
unit: "min"
better: lower
departments: [assembly]
owner: Jonas (Line 2 supervisor)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:02:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:22:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# Changeover time

**Formula:** Timestamp of first good part of the new family − timestamp of last good part of the old family.

**Data source:** MES events. Exported monthly to `sources/data/assembly/`.

**Target:** ≤ 30 min

**Why we measure it:** Short changeovers allow smaller batches and less stock.

**Known limits:** Only family changes count, not program changes within a family.
