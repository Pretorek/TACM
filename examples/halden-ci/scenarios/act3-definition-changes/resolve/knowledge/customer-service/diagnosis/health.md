---
type: Diagnosis
title: Customer service — health
description: Resolution time and first contact resolution stable; the department cannot be steered because complaint reasons are not measured.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-02T11:00:00Z }
accepted:  { by: human:maya,        at: 2026-10-02T11:09:00Z }
based_on:
  - { path: knowledge/customer-service/measurements/, hash: 323d8e59 }
  - { path: knowledge/customer-service/observations/2026-09-03-workshop.md, hash: 84301516 }
  - { path: knowledge/customer-service/process/sipoc.md, hash: 3d82cb4d }
  - { path: knowledge/shared/metrics/otif.md, hash: 29f2aa64 }
  - { path: knowledge/shared/metrics/resolution-time.md, hash: bb748f5d }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Customer service — health (through October)

**Where it stands**
- Resolution time: 🔴 shift (worse) from 6 Oct, ~30 → ~35 h. Starts with the new ticket system.
- First contact resolution: 🔴 shift (worse) from 6 Oct, ~62 → ~58 %. Same start.
- Open question: real deterioration, or does the new system measure differently? (asked Leon)
- Complaint reason coverage: ⚪ **not measured**.

**The real finding is a measurement problem.** Two stable KPIs below target say the
process is consistently not good enough, but nothing in the data says *why*:

1. **Reasons are not recorded.** Without them, wrong-part complaints cannot be linked to
   warehouse picking, and late-delivery complaints cannot be linked to OTIF or carriers.
2. **OTIF was measured at shipping** — closed by the steering decision of 30 Oct: from
   November OTIF is measured at receipt, so late-delivery complaints can be checked against it.
3. **Resolution time includes waiting for the customer.** Part of the 30 h is not ours.

**Proposed:** measure complaint reason coverage (draft metric) using the new ticket system
from 6 Oct → OPP-09.
