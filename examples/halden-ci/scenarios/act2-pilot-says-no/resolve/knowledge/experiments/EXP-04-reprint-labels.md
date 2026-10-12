---
type: Experiment
title: EXP-04 Reprint zone C labels
description: Proposed — reprint zone C bin labels on the old printer for three weeks; nothing else changes.
status: draft
result: proposed
generated: { by: claude-code/opus-5.5, at: 2026-11-02T10:50:00Z }
accepted:  { by: human:maya,        at: 2026-11-02T10:55:00Z }
based_on:
  - { path: knowledge/opportunities/OPP-07-picking-errors.md, hash: 518c5e06 }
implements: []
verifies:
  - { path: knowledge/warehouse/diagnosis/root-cause-label-print.md, hash: 0e675a3f }
supersedes: []
relates_to: []
---

# EXP-04 Reprint zone C labels (proposed)

- **Claim tested:** bypassed scans caused by pale labels drive the July shift.
- **Design:** 9–27 Nov; reprint all zone C bin labels on the old printer; look-alike layout stays as in EXP-03.
- **Baseline:** Jul–Oct.
- **Confirm if:** label-scan failures in zone C fall below 2 % and picking accuracy shows a 🔵 shift.
- **Refute if:** scan failures fall but picking accuracy does not move.
