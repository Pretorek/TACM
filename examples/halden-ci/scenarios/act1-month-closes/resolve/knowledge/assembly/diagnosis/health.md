---
type: Diagnosis
title: Assembly Line 2 — health
description: Changeover and OEE improved and holding since STD-04; first pass yield stable but below target.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-02T10:20:00Z }
accepted:  { by: human:maya,        at: 2026-10-02T10:31:00Z }
based_on:
  - { path: knowledge/assembly/measurements/, hash: 9b518356 }
  - { path: knowledge/assembly/observations/2026-07-09-gemba-line2.md, hash: e647e8fc }
  - { path: knowledge/assembly/process/sipoc.md, hash: d00f90a5 }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/standards/STD-04-changeover-line2.md
---

# Assembly Line 2 — health (through October)

**Where it stands**
- Changeover time: 🔵 shift (better) since August, ~48 → ~34 min, third month holding. Effect of STD-04.
- OEE: 🔵 shift (better) since August, ~71 → ~74 %. Mostly availability gained from shorter changeovers.
- First pass yield: 🟢 stable at ~96.4 %, below the 97 % target. Stable means the gap is
  built into the process; it will not close by itself.

**Next question:** what drives the 3.6 % that fail the first test? No failure-mode data in
the MES export yet (measurement gap: test failures are recorded but not categorised).

**Measurement gaps**
- Test bench failure codes not exported.
