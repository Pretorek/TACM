---
type: Concept
title: What a 4-in-1 ESC does and what its ratings mean
description: Four motor drivers on one board; ratings are burst numbers unless proven otherwise.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-02T18:10:00Z }
accepted:  { by: human:owner,        at: 2026-10-02T18:14:00Z }
based_on:
  - { path: sources/web/2026-10-02-forum-4in1-esc-ratings.md, hash: 2fd9c31b }
  - { path: sources/video/2026-10-06-esc-teardown-mosfet-heat.md, hash: 20de8b46 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# What a 4-in-1 ESC does

- Each motor has three phases; each phase has a **high-side and a low-side MOSFET** (a pair).
  Twelve pairs' worth of switching on one 36 mm board, plus the 5 V / 9 V regulators.
- The ESC switches the phases in six steps per electrical turn; at any moment **two FETs
  carry the motor current** (one high side, one low side).
- **Ratings:** "45 A" on a sticker is usually a burst rating with airflow. Continuous in a
  real stack at hover is closer to two thirds of it.
- **Worked number:** at 30 A, two FETs of 1.1 mΩ each (×1.55 hot) lose 30² × 1.7 mΩ ≈ 1.5 W each.
