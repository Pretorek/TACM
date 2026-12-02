---
type: Observation
title: Bench 4: rev A with vias opened by hand
description: Opening the tented vias under two FETs with a needle: −9 °C on those FETs at 24 A, fan on.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-22T15:00:00Z }
accepted:  { by: human:owner,        at: 2026-11-22T15:04:00Z }
based_on:
  - { path: sources/notes/2026-11-22-bench-vias.md, hash: 4174105d }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Bench 4: vias opened by hand

- Solder mask scraped off the thermal vias under two FETs of motor 1, vias filled with solder.
- 24 A for 60 s, fan on, 48 kHz: those FETs **99 °C** vs **108 °C** on the untouched ones.
- Untented vias are worth ~9 °C: rev B must order them untented.
