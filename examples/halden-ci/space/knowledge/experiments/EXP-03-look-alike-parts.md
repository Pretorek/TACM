---
type: Experiment
title: EXP-03 Separate look-alike parts in zone C
description: Running 5–30 Oct — 140 look-alike pairs moved at least two bins apart; result due early November.
status: stable
result: pending
generated: { by: claude-code/opus-5.5, at: 2026-09-29T15:40:00Z }
accepted:  { by: human:maya,        at: 2026-09-29T15:46:00Z }
based_on:
  - { path: knowledge/opportunities/OPP-07-picking-errors.md, hash: 299420e1 }
implements: []
verifies:
  - { path: knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md, hash: b642c798 }
supersedes: []
relates_to: []
---

# EXP-03 Separate look-alike parts in zone C

- **Claim tested:** wrong picks come from look-alike parts stored side by side.
- **Design:** 5–30 Oct; the 140 look-alike pairs in zone C moved at least two bins apart;
  nothing else changed (same printer, same staffing).
- **Baseline:** Jul–Sep (the shifted level), not Apr–Jun:
  `kpi_calc.py summary warehouse 2026-10 --baseline 2026-07:2026-09`.
- **Confirm if:** picking accuracy in October shows a 🔵 shift against the Jul–Sep baseline.
- **Refute if:** no signal in October.
- **Result:** pending (October data arrives on the second working day of November).
