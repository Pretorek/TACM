---
type: Metric
title: Picking accuracy
description: Share of order lines picked correctly.
status: stable
unit: "%"
better: higher
departments: [warehouse]
owner: Petra (warehouse manager)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:03:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:23:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# Picking accuracy

**Formula:** Order lines picked correctly / order lines picked. Errors come from customer complaints and assembly returns.

**Data source:** WMS + complaint log. Exported monthly to `sources/data/warehouse/`.

**Target:** ≥ 99.3 %

**Why we measure it:** Every wrong pick costs a return, a re-shipment and trust.

**Known limits:** Errors are found late (complaints, returns), so a month's value can still change for ~2 weeks.
