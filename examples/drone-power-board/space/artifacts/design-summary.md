---
type: Artifact
title: Power board rev A: design summary
description: One page for the build log and the forum: requirements, parts, the riskiest assumption.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T10:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T10:05:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: dfdedac0 }
  - { path: knowledge/components/mosfets.md, hash: 560b0766 }
  - { path: knowledge/components/claim-one-pair-per-phase.md, hash: 350e1c0f }
  - { path: knowledge/components/bec-regulators.md, hash: 877033ca }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power board rev A — design summary

| | |
|---|---|
| **What** | 4-in-1 ESC + 5 V / 9 V power board, 36 × 36 mm, < 12 g, 30.5 mm mount |
| **Battery** | 4S (16.8 V max) |
| **Per motor** | 35 A continuous, 45 A burst (2 s) |
| **FETs** | NX40R11, 40 V, 1.1 mΩ, one pair per phase |
| **Regulators** | 5 V 2 A, 9 V 2 A, synchronous bucks |
| **Riskiest assumption** | one FET pair per phase stays under 110 °C at 35 A without a heatsink (TEST-01) |

Sources: knowledge/requirements/power-budget.md · knowledge/components/mosfets.md ·
knowledge/components/claim-one-pair-per-phase.md · knowledge/components/bec-regulators.md
