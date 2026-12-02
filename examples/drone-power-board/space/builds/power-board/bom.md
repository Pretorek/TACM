---
type: BOM
title: Power board rev A: bill of materials
description: 12 × NX40R11, 2 bucks, 4 gate drivers, MCU per motor, bus capacitor.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T09:30:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T09:34:00Z }
based_on:
  - { path: knowledge/components/mosfets.md, hash: 560b0766 }
  - { path: knowledge/components/bec-regulators.md, hash: 877033ca }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Bill of materials (rev A)

| Qty | Part | Note |
|---|---|---|
| 12 | NX40R11 MOSFET, 40 V, 1.1 mΩ, 5 × 6 mm | one pair per phase, 3 phases × 4 motors |
| 4 | 3-phase gate driver | one per motor |
| 4 | ESC MCU, 48 MHz | one per motor |
| 2 | synchronous buck, 30 V in, 2 A | 5 V and 9 V rails |
| 1 | 470 µF 35 V low-ESR bus capacitor | on the XT60 pads |
| 1 | 0.25 mΩ current-sense shunt | to the flight controller |
