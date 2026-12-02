---
type: DesignNotes
title: Power board rev B: layout and thermal notes
description: Two FETs per position, untented vias, 38 × 38 mm; rev A failed TEST-01.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T09:40:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T09:47:00Z }
based_on:
  - { path: knowledge/components/claim-two-pairs-per-phase.md, hash: c0c3b2cf }
  - { path: knowledge/concepts/thermal-resistance.md, hash: 4bbba114 }
  - { path: knowledge/requirements/size-weight.md, hash: 427e5435 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Layout and thermal notes (rev B)

- Rev A failed TEST-01 (108 °C with airflow): one FET pair per phase is not enough on this board.
- Rev B: two FETs per position, 24 in total; outline 38 × 38 mm, still on the 30.5 mm mount.
- Thermal vias **untented** (fab option), 4 × 4 array of 0.3 mm vias per FET pad.
- TVS diode next to the bus capacitor: braking spikes reach 34 V on 6S.
- Thermal budget per FET: ~0.7 W at 24 A (claim-two-pairs-per-phase).
