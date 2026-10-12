---
type: Metric
title: OEE
description: Overall equipment effectiveness of Line 2.
status: stable
unit: "%"
better: higher
departments: [assembly]
owner: Jonas (Line 2 supervisor)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:00:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:20:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes:
  - archive/knowledge/shared/metrics/oee-v1.md
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# OEE

**Formula:** Availability × Performance × Quality, per shift, averaged per day.

**Data source:** MES, shift report. Exported monthly to `sources/data/assembly/`.

**Target:** ≥ 75 % by end of 2026

**Why we measure it:** Shows how much of the planned time produces good parts. Losses split into the three factors tell where to look.

**Known limits:** Planned stops (maintenance windows) are excluded by MES; check the plan when OEE jumps.
