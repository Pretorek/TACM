---
type: Metric
title: OTIF
description: On time in full, measured at customer receipt (v2, from November 2026).
status: stable
unit: "%"
better: higher
departments: [warehouse]
owner: Petra (warehouse manager)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:04:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:24:00Z }
based_on:
  - { path: knowledge/decisions/2026-10-30-otif-at-receipt.md, hash: c186899b }
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes:
  - archive/knowledge/shared/metrics/otif-v1.md
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# OTIF

**Formula:** Order lines delivered complete by the confirmed delivery date (carrier proof of delivery) / order lines due.

**Data source:** WMS shipping records + carrier proof-of-delivery feed. Exported monthly to `sources/data/warehouse/`.

**Target:** ≥ 95 %

**Why we measure it:** The customer's main view of our reliability.

**Known limits:** Depends on carriers sending proof of delivery within 48 h; late PODs are counted as late.

**History:** v1 (until October 2026) measured at shipping — see archive. Values are not comparable across versions.
