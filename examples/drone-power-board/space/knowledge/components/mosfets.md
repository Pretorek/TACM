---
type: Component
title: Power MOSFET: NX40R11 (40 V, 1.1 mΩ)
description: 40 V, 1.1 mΩ, 5 × 6 mm: enough voltage margin for 4S, low loss for 35 A.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-10T20:30:00Z }
accepted:  { by: human:owner,        at: 2026-10-10T20:44:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: dfdedac0 }
  - { path: knowledge/decisions/2026-10-03-battery-4s.md, hash: 8a77d367 }
  - { path: sources/papers/2026-10-08-nx40r11-datasheet-rev-b.md, hash: e6c52805 }
  - { path: knowledge/concepts/switching-and-conduction-losses.md, hash: ef19d281 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power MOSFET: NX40R11

- **Fits because:** V(DS) 40 V ≥ 30 V required; R(DS)on 1.1 mΩ (1.7 mΩ hot) keeps
  conduction loss at 35 A to 35² × 1.7 mΩ ≈ **2.1 W per conducting FET**.
- 5 × 6 mm package fits 12 FETs on the 36 mm board with room for copper pours.
- Gate charge 48 nC: fine for the gate drivers at 48 kHz.
- **Open question:** is one FET per position enough without a heatsink? → claim-one-pair-per-phase.
