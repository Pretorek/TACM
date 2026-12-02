---
type: DesignNotes
title: Power board rev A: layout and thermal notes
description: FETs on 2 oz copper with via arrays; no heatsink; relies on prop airflow.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-26T09:40:00Z }
accepted:  { by: human:owner,        at: 2026-10-26T09:47:00Z }
based_on:
  - { path: knowledge/components/claim-one-pair-per-phase.md, hash: f4d714c3 }
  - { path: knowledge/concepts/thermal-resistance.md, hash: 4bbba114 }
  - { path: knowledge/requirements/size-weight.md, hash: 427e5435 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Layout and thermal notes (rev A)

- FETs in four L-shaped groups in the corners, under the arms: prop wash falls on them.
- Each FET pad: 4 × 4 array of 0.3 mm vias into inner ground and bottom copper (2 oz outer).
- No heatsink and no thermal pad to the frame (no room; see decision frame-30x30).
- Thermal budget per FET: 2.1 W at 24 A (6S); relies on prop airflow (claim-one-pair-per-phase).
- TVS diode next to the bus capacitor: braking spikes reach 34 V on 6S.
