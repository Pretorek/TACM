---
type: Test
title: TEST-01 One FET pair per phase at 24 A continuous (6S)
description: Refuted on 8 Nov: 108 °C with airflow, 131 °C without; half the thermal vias were tented.
status: stable
result: refuted
generated: { by: claude-code/opus-5.5, at: 2026-10-25T17:30:00Z }
accepted:  { by: human:owner,        at: 2026-10-25T17:36:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/observations/2026-10-25-bench-20a.md, hash: 7d322cd9 }
implements: []
verifies:
  - { path: knowledge/components/claim-one-pair-per-phase.md, hash: 94ac208a }
supersedes: []
relates_to: []
---

# TEST-01 One FET pair per phase at 24 A continuous (6S)

- **Claim tested:** one FET pair per phase keeps T(j) ≤ 110 °C at 24 A continuous.
- **Design:** prototype rev A (6S parts), one motor on the thrust stand, 24 A for 60 s; thermal
  camera on the hottest FET; once with a fan at ~2 m/s (prop wash), once fan off (hover).
- **Confirm if:** case ≤ 100 °C with the fan *and* ≤ 110 °C fan off (case ≈ T(j) − 5 °C).
- **Refute if:** either run exceeds its limit.
- **Result: refuted (8 Nov).** Fan on: 108 °C at 60 s. Fan off: 131 °C at 40 s, stopped.
  Under the microscope: solder mask over half of the thermal vias (fab tenting option).
