---
type: Artifact
title: Power board rev A: design summary
description: One page for the build log and the forum: requirements, parts, the riskiest assumption.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T10:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T10:05:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/components/mosfets.md, hash: bd29d919 }
  - { path: knowledge/components/claim-one-pair-per-phase.md, hash: f4d714c3 }
  - { path: knowledge/components/bec-regulators.md, hash: d5269236 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power board rev A — design summary

| | |
|---|---|
| **What** | 4-in-1 ESC + 5 V / 9 V power board, 36 × 36 mm, < 12 g, 30.5 mm mount |
| **Battery** | 6S (25.2 V max) |
| **Per motor** | 24 A continuous, 32 A burst (2 s) |
| **FETs** | NX60R16, 60 V, 1.6 mΩ, one pair per phase |
| **Regulators** | 5 V 2 A, 9 V 2 A, synchronous bucks, 42 V input |
| **Riskiest assumption** | one FET pair per phase stays under 110 °C at 24 A without a heatsink (TEST-01) |

Sources: knowledge/requirements/power-budget.md · knowledge/components/mosfets.md ·
knowledge/components/claim-one-pair-per-phase.md · knowledge/components/bec-regulators.md
