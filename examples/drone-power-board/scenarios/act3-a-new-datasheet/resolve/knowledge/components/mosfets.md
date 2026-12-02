---
type: Component
title: Power MOSFET: NX60R16 (60 V, 1.8 mΩ max, datasheet rev C)
description: 60 V for 6S braking spikes, 1.6 mΩ, same 5 × 6 mm package.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-23T11:00:00Z }
accepted:  { by: human:owner,        at: 2026-11-23T11:10:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/decisions/2026-11-02-battery-6s.md, hash: 7f2168ba }
  - { path: sources/papers/2026-11-20-nx60r16-datasheet-rev-c.md, hash: bfc9d03a }
  - { path: knowledge/concepts/switching-and-conduction-losses.md, hash: ef19d281 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power MOSFET: NX60R16

- **Fits because:** V(DS) 60 V gives margin over the 34 V braking spikes on 6S; R(DS)on
  1.8 mΩ max since datasheet rev C (2.9 mΩ hot) → conduction loss at 24 A ≈ **1.7 W per
  conducting FET** with one per position, **0.42 W** each with two per position (rev B).
- Same 5 × 6 mm package.
- Gate charge 52 nC per FET; two in parallel double it: gate drivers checked.
- Datasheet rev C (20 Nov) replaces rev B: R(DS)on max 1.6 → 1.8 mΩ.
