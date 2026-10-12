---
type: Experiment
title: EXP-03 Separate look-alike parts in zone C
description: Refuted — moving 140 look-alike pairs apart in October gave no signal against the Jul–Sep baseline.
status: stable
result: refuted
generated: { by: claude-code/opus-5.5, at: 2026-09-29T15:40:00Z }
accepted:  { by: human:maya,        at: 2026-09-29T15:46:00Z }
based_on:
  - { path: knowledge/opportunities/OPP-07-picking-errors.md, hash: 518c5e06 }
implements: []
verifies:
  - { path: knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md, hash: 4fa466ea }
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
- **Result:** refuted. October against Jul–Sep: picking accuracy 99.02 % vs 99.00 %, 0 of 22 days
  outside, longest run 6 → 🟢 stable (warehouse measurements 2026-10, flow run 2026-11-02).
