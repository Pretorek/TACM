---
type: Test
title: TEST-01 One FET pair per phase at 35 A continuous
description: Bench test planned for 8 Nov on the first prototype: 35 A for 60 s, fan at 2 m/s and fan off.
status: stable
result: pending
generated: { by: claude-code/opus-5.5, at: 2026-10-25T17:30:00Z }
accepted:  { by: human:owner,        at: 2026-10-25T17:36:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: dfdedac0 }
  - { path: knowledge/observations/2026-10-25-bench-20a.md, hash: 7d322cd9 }
implements: []
verifies:
  - { path: knowledge/components/claim-one-pair-per-phase.md, hash: 350e1c0f }
supersedes: []
relates_to: []
---

# TEST-01 One FET pair per phase at 35 A continuous

- **Claim tested:** one FET pair per phase keeps T(j) ≤ 110 °C at 35 A continuous.
- **Design:** prototype rev A, one motor on the thrust stand, 35 A for 60 s; thermal camera on
  the hottest FET; once with a fan at ~2 m/s (prop wash), once fan off (hover).
- **Confirm if:** case ≤ 100 °C with the fan *and* ≤ 110 °C fan off (case ≈ T(j) − 5 °C).
- **Refute if:** either run exceeds its limit.
- **Result:** pending (prototype boards arrive 6 Nov).
