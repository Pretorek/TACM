---
type: Test
title: TEST-02 Two FETs per position at 24 A continuous
description: Planned for rev B: same design as TEST-01, two FETs per position, untented vias.
status: draft
result: pending
generated: { by: claude-code/opus-5.5, at: 2026-11-09T20:20:00Z }
accepted:  { by: human:owner,        at: 2026-11-09T20:22:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/tests/TEST-01-thermal-continuous.md, hash: 76fc22c5 }
implements: []
verifies:
  - { path: knowledge/components/claim-two-pairs-per-phase.md, hash: f1d19424 }
supersedes: []
relates_to: []
---

# TEST-02 Two FETs per position at 24 A continuous

- **Claim tested:** two FETs per position keep T(j) ≤ 110 °C at 24 A, fan off.
- **Design:** as TEST-01, on rev B.
- **Confirm if:** fan off ≤ 100 °C after 60 s. **Refute if:** above.
- **Result:** pending (rev B to be ordered).
