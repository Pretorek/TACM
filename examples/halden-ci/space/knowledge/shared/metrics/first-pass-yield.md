---
type: Metric
title: First pass yield
description: Share of units passing final test the first time.
status: stable
unit: "%"
better: higher
departments: [assembly]
owner: Jonas (Line 2 supervisor)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:01:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:21:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# First pass yield

**Formula:** Units passing final test first time / units tested.

**Data source:** MES, test bench log. Exported monthly to `sources/data/assembly/`.

**Target:** ≥ 97 %

**Why we measure it:** Rework hides capacity loss; yield makes it visible.

**Known limits:** Retests after a bench calibration count as first tests.
