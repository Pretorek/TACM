---
type: Concept
title: How heat leaves the part
description: Temperature rise = power × thermal resistance; the PCB and airflow set the resistance.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-12T17:30:00Z }
accepted:  { by: human:owner,        at: 2026-10-12T17:41:00Z }
based_on:
  - { path: sources/papers/2026-10-09-app-note-thermal-design.md, hash: 065521ae }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# How heat leaves the part

**Worked number first:** 2 W into a FET on a board with R(θJA) = 40 °C/W → +80 °C over
ambient; at 25 °C ambient the junction sits at 105 °C.

- ΔT = P × R(θ). The datasheet R(θJA) is measured on *their* board (1 in² of 2 oz copper, still air).
- Copper area, copper weight and vias set most of R(θJA); forced air at ~2 m/s halves it.
- Design limit for this project: **T(j) ≤ 110 °C** at the worst continuous load.
- Measure your own board: the datasheet number is a starting point, not a result.
