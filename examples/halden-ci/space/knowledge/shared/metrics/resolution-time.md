---
type: Metric
title: Resolution time
description: Hours from complaint registered to complaint closed.
status: stable
unit: "h"
better: lower
departments: [customer-service]
owner: Leon (customer service manager)
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-09-08T10:05:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T10:25:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# Resolution time

**Formula:** Closing timestamp − registration timestamp, working hours not separated.

**Data source:** CRM. Exported monthly to `sources/data/customer-service/`.

**Target:** ≤ 24 h

**Why we measure it:** Customers judge us on how fast problems go away.

**Known limits:** Waiting for the customer's answer keeps the clock running.
