---
type: Metric
title: First contact resolution
description: Share of complaints closed in the first contact.
status: stable
unit: "%"
better: higher
departments: [customer-service]
owner: Leon (customer service manager)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:06:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:26:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# First contact resolution

**Formula:** Complaints closed in the first contact / complaints closed.

**Data source:** CRM. Exported monthly to `sources/data/customer-service/`.

**Target:** ≥ 65 %

**Why we measure it:** Each extra contact costs time on both sides.

**Known limits:** Depends on agents ticking the 'first contact' box.
