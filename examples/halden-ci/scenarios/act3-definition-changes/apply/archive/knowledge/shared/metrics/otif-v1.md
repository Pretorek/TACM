---
type: Metric
title: OTIF (v1)
description: On time in full: order lines delivered complete and on time.
status: stable
unit: "%"
better: higher
departments: [warehouse]
owner: Petra (warehouse manager)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:04:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:24:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# OTIF

**Formula:** Order lines shipped complete by the confirmed ship date / order lines due.

**Data source:** WMS shipping records. Exported monthly to `sources/data/warehouse/`.

**Target:** ≥ 95 %

**Why we measure it:** The customer's main view of our reliability.

**Known limits:** Measured at shipping, so carrier delays are invisible (see customer-service diagnosis).
