---
type: BOM
title: Power board rev B: bill of materials
description: 24 × NX60R16 (two per position), 2 bucks (42 V in), TVS, 4 gate drivers.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T09:30:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T09:34:00Z }
based_on:
  - { path: knowledge/components/mosfets.md, hash: 0af1e594 }
  - { path: knowledge/components/bec-regulators.md, hash: d5269236 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Bill of materials (rev B, 6S)

| Qty | Part | Note |
|---|---|---|
| 24 | NX60R16 MOSFET, 60 V, 1.6 mΩ, 5 × 6 mm | two per position, 3 phases × 2 sides × 4 motors |
| 4 | 3-phase gate driver | one per motor; checked for 2× gate charge |
| 4 | ESC MCU, 48 MHz | one per motor |
| 2 | synchronous buck, 42 V in, 2 A | 5 V and 9 V rails |
| 1 | 470 µF 35 V low-ESR bus capacitor | on the XT60 pads |
| 1 | TVS diode, 33 V standoff | clamps braking spikes |
| 1 | 0.25 mΩ current-sense shunt | to the flight controller |
