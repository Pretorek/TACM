---
type: Learning
title: What the bench keeps telling us about heat
description: Airflow halves the temperature rise; the regulators are the warm spot at idle; hover is the worst case.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-25T18:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-25T18:04:00Z }
based_on:
  - { path: knowledge/observations/, hash: f93efa66 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# What the bench keeps telling us about heat

From 2 bench sessions (18 and 25 Oct):
1. **Airflow roughly halves the temperature rise** (78 → 54 °C at 20 A). The datasheet's
   still-air number is close to our board without airflow.
2. **Hover is the worst case** for the FETs: high current is short, but there is little airflow.
3. **At idle the regulators are the warm spot**, not the FETs.

Next to learn: behaviour at 35 A, and whether copper alone carries it.
