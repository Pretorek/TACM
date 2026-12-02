---
type: Artifact
title: Power board: design summary (rev B in progress)
description: One page for the build log and the forum: requirements, parts, the riskiest assumption.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T10:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T10:05:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/components/mosfets.md, hash: 0af1e594 }
  - { path: knowledge/components/claim-two-pairs-per-phase.md, hash: f1d19424 }
  - { path: knowledge/components/bec-regulators.md, hash: d5269236 }
  - { path: knowledge/tests/TEST-01-thermal-continuous.md, hash: 76fc22c5 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power board — design summary (rev B in progress)

| | |
|---|---|
| **What** | 4-in-1 ESC + 5 V / 9 V power board, 38 × 38 mm, < 14 g, 30.5 mm mount |
| **Battery** | 6S (25.2 V max) |
| **Per motor** | 24 A continuous, 32 A burst (2 s) |
| **FETs** | NX60R16, 60 V, 1.6 mΩ, **two per position** (rev A with one pair failed TEST-01) |
| **Regulators** | 5 V 2 A, 9 V 2 A, synchronous bucks, 42 V input |
| **Riskiest assumption** | two FETs per position stay under 110 °C at 24 A fan off (TEST-02) |

Sources: knowledge/requirements/power-budget.md · knowledge/components/mosfets.md ·
knowledge/components/claim-two-pairs-per-phase.md · knowledge/tests/TEST-01-thermal-continuous.md
