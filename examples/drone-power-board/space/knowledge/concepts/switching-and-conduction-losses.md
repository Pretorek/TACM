---
type: Concept
title: Where the heat in a MOSFET comes from
description: Conduction loss I²·R plus switching loss per transition; the first dominates in drone ESCs.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-09T19:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-09T19:06:00Z }
based_on:
  - { path: sources/video/2026-10-06-esc-teardown-mosfet-heat.md, hash: 20de8b46 }
  - { path: sources/papers/2026-10-09-app-note-thermal-design.md, hash: 065521ae }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Where the heat comes from

**Worked number first:** 30 A through a FET of 1.7 mΩ (hot) → 30 × 30 × 0.0017 = **1.53 W**.

- **Conduction loss** = I² × R(DS)on(hot). R(DS)on rises ~50 % from 25 °C to 125 °C, so use the hot value.
- **Switching loss** ≈ ½ × V × I × (t_rise + t_fall) × f_sw. At 16.8 V, 30 A, 40 ns, 48 kHz ≈ 0.5 W.
- In a drone ESC conduction loss dominates; doubling FETs in parallel halves the total
  conduction loss and quarters it per FET.
