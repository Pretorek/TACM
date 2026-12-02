---
type: Component
title: Power MOSFET: NX60R16 (60 V, 1.6 mΩ)
description: 60 V for 6S braking spikes, 1.6 mΩ, same 5 × 6 mm package.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-02T19:40:00Z }
accepted:  { by: human:owner,        at: 2026-11-02T19:52:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/decisions/2026-11-02-battery-6s.md, hash: 7f2168ba }
  - { path: sources/papers/2026-11-02-nx60r16-datasheet-rev-b.md, hash: b1c40365 }
  - { path: knowledge/concepts/switching-and-conduction-losses.md, hash: ef19d281 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power MOSFET: NX60R16

- **Fits because:** V(DS) 60 V gives margin over the 34 V braking spikes on 6S; R(DS)on
  1.6 mΩ (2.6 mΩ hot) keeps conduction loss at 24 A to 24² × 2.6 mΩ ≈ **1.5 W per conducting FET**.
- Same 5 × 6 mm package: the rev A layout stays.
- Gate charge 52 nC: fine for the gate drivers at 48 kHz.
- **Open question:** is one FET per position enough without a heatsink? → claim-one-pair-per-phase.
