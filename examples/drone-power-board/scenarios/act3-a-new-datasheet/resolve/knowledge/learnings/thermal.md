---
type: Learning
title: What the bench keeps telling us about heat
description: Airflow halves the rise; hover is worst; on 6S PWM frequency matters; tented vias cost ~9 °C.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-23T11:00:00Z }
accepted:  { by: human:owner,        at: 2026-11-23T11:10:00Z }
based_on:
  - { path: knowledge/observations/, hash: 08588a20 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# What the bench keeps telling us about heat

From 4 bench sessions (18 Oct – 22 Nov):
1. **Airflow roughly halves the temperature rise** (78 → 54 °C at 20 A). The datasheet's
   still-air number is close to our board without airflow.
2. **Hover is the worst case** for the FETs: high current is short, but there is little airflow.
3. **At idle the regulators are the warm spot**, not the FETs.
4. **On 6S, switching loss is a big share**: 48 → 24 kHz PWM saves ~12 °C at 24 A.
5. **Tented thermal vias cost ~9 °C**: order them untented.

Next to learn: rev B with two FETs per position (TEST-02), and PWM 24 kHz in flight.
