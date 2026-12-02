---
type: Observation
title: Bench 1: first power-up and idle temperatures
description: Reference board at idle: 0.21 A, regulators 41 °C, FETs 27 °C; routine works.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-18T16:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-18T16:05:00Z }
based_on:
  - { path: sources/notes/2026-10-18-bench-idle.md, hash: b15cc3d0 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Bench 1: first power-up

- Routine: current-limited supply (1 A) and smoke stopper → idle 0.21 A at 16.0 V. Works.
- After 5 min: regulators 41 °C, FETs 27 °C (ambient 25 °C). Regulators are the warm spot at idle.
- Rails 5.04 V and 8.96 V under 0.5 A.
