---
type: Build
title: Power board rev A
description: 4-in-1 ESC with 5 V / 9 V regulators for a 5-inch quad; files live here.
status: stable
location: here
generated: { by: claude-code/opus-5.5, at: 2026-10-12T19:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-12T19:10:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: dfdedac0 }
  - { path: knowledge/requirements/size-weight.md, hash: 427e5435 }
  - { path: knowledge/decisions/2026-10-03-battery-4s.md, hash: 8a77d367 }
  - { path: knowledge/components/mosfets.md, hash: 560b0766 }
  - { path: knowledge/components/claim-one-pair-per-phase.md, hash: 350e1c0f }
  - { path: knowledge/components/bec-regulators.md, hash: 877033ca }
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

**State:** rev A layout done, 5 boards ordered 26 Oct, arriving 6 Nov. Bench test TEST-01 on 8 Nov.
**Check it:** `python3 capabilities/tools/tacm.py check builds/power-board`
