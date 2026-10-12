---
type: Diagnosis
title: Customer service — health
description: Resolution time and first contact resolution stable; the department cannot be steered because complaint reasons are not measured.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-02T11:00:00Z }
accepted:  { by: human:maya,        at: 2026-10-02T11:09:00Z }
based_on:
  - { path: knowledge/customer-service/measurements/, hash: 29c8fc79 }
  - { path: knowledge/customer-service/observations/2026-09-03-workshop.md, hash: 84301516 }
  - { path: knowledge/customer-service/process/sipoc.md, hash: 3d82cb4d }
  - { path: knowledge/shared/metrics/otif.md, hash: bff2007a }
  - { path: knowledge/shared/metrics/resolution-time.md, hash: bb748f5d }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Customer service — health (through September)

**Where it stands**
- Resolution time: 🟢 stable at ~30 h, above the 24 h target.
- First contact resolution: 🟢 stable at ~62 %, below the 65 % target.
- Complaint reason coverage: ⚪ **not measured**.

**The real finding is a measurement problem.** Two stable KPIs below target say the
process is consistently not good enough, but nothing in the data says *why*:

1. **Reasons are not recorded.** Without them, wrong-part complaints cannot be linked to
   warehouse picking, and late-delivery complaints cannot be linked to OTIF or carriers.
2. **OTIF is measured at shipping.** Customers complain about late deliveries while OTIF
   is ~94 % and stable: the gap between shipping and receipt (carriers) is invisible.
3. **Resolution time includes waiting for the customer.** Part of the 30 h is not ours.

**Proposed:** measure complaint reason coverage (draft metric) using the new ticket system
from 6 Oct → OPP-09.
