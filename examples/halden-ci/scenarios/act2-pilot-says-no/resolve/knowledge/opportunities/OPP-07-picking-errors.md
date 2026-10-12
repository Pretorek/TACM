---
type: Opportunity
title: OPP-07 Bring warehouse picking accuracy back above 99.2 %
description: Priority 1 for Q4; look-alike claim refuted (EXP-03); next pilot EXP-04 tests the label-print claim.
status: stable
impact: high
effort: low
stage: pilot (second)
generated: { by: claude-code/opus-5.5, at: 2026-09-29T15:20:00Z }
accepted:  { by: human:maya,        at: 2026-09-29T15:25:00Z }
based_on:
  - { path: knowledge/warehouse/diagnosis/root-cause-label-print.md, hash: 0e675a3f }
  - { path: knowledge/decisions/2026-09-25-management-review-q3.md, hash: dc917fcf }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# OPP-07 Bring warehouse picking accuracy back above 99.2 %

- **Why:** 🔴 shift since July; ~13 extra wrong picks per month, each a return,
  a re-shipment and a complaint.
- **Tried:** separate look-alike parts in zone C (EXP-03) — refuted, no effect.
- **Countermeasure under test:** reprint zone C labels (EXP-04); if confirmed, fix or replace the printer.
- **Value if it works:** back to ~99.2 %, ~150 fewer wrong picks per year.
- **Ranking:** impact high, effort low → first in the Q4 backlog.
