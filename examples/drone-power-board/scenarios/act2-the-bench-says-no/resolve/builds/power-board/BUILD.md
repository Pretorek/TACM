---
type: Build
title: Power board rev B
description: 4-in-1 ESC with 5 V / 9 V regulators for a 5-inch quad; files live here.
status: stable
location: here
generated: { by: claude-code/opus-5.5, at: 2026-10-12T19:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-12T19:10:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/requirements/size-weight.md, hash: 427e5435 }
  - { path: knowledge/decisions/2026-11-02-battery-6s.md, hash: 7f2168ba }
  - { path: knowledge/components/mosfets.md, hash: bd29d919 }
  - { path: knowledge/components/claim-two-pairs-per-phase.md, hash: c0c3b2cf }
  - { path: knowledge/components/bec-regulators.md, hash: d5269236 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power board rev A

**What:** a 36 × 36 mm 4-in-1 ESC with 5 V and 9 V regulators for a 5-inch freestyle quad.

| Part | Follows |
|---|---|
| [bom.md](bom.md) — bill of materials | components/mosfets, components/bec-regulators |
| [design-notes.md](design-notes.md) — layout and thermal notes | components/claim-one-pair-per-phase, requirements/size-weight |
| schematic and layout (KiCad, not in this example) | all of the above |

**State:** rev A failed TEST-01 on 8 Nov (one pair per phase too hot). Rev B: two FETs per position, untented vias; layout in progress. TEST-02 after rev B arrives.
**Check it:** `python3 capabilities/tools/tacm.py check builds/power-board`
