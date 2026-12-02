---
type: Claim
title: One FET pair per phase carries 24 A continuous without a heatsink
description: Refuted by TEST-01 (8 Nov): 108 °C with airflow at 24 A. Kept so the mistake is not repeated.
status: refuted
generated: { by: claude-code/opus-5.5, at: 2026-11-02T19:40:00Z }
accepted:  { by: human:owner,        at: 2026-11-02T19:52:00Z }
based_on:
  - { path: knowledge/components/mosfets.md, hash: 0af1e594 }
  - { path: knowledge/concepts/thermal-resistance.md, hash: 4bbba114 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Claim: one FET pair per phase is enough — REFUTED

**Claim:** with 2 oz copper and prop airflow, one NX60R16 per position keeps T(j) ≤ 110 °C
at 24 A continuous (6S).

**Refuted by TEST-01 (8 Nov):** with the fan at ~2 m/s the hottest FET case reached
**108 °C** after 60 s (limit 100 °C); fan off it reached **131 °C** after 40 s and the test
was stopped. The real R(θ) of rev A is ~40 °C/W with airflow, not 29: the via arrays under
the FETs are partly blocked by solder mask (see the test).

Kept as refuted: one pair per phase is not enough on this board.
