---
type: Claim
title: One FET pair per phase carries 24 A continuous without a heatsink
description: Claim under test by TEST-01: copper and prop airflow keep T(j) under 110 °C at 24 A (6S).
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-02T19:40:00Z }
accepted:  { by: human:owner,        at: 2026-11-02T19:52:00Z }
based_on:
  - { path: knowledge/components/mosfets.md, hash: bd29d919 }
  - { path: knowledge/concepts/thermal-resistance.md, hash: 4bbba114 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Claim: one FET pair per phase is enough

**Claim:** with 2 oz copper and prop airflow, one NX60R16 per position keeps T(j) ≤ 110 °C
at 24 A continuous (6S).

**Reasoning:** 1.5 W conduction + ~0.6 W switching (higher voltage) = 2.1 W per FET. With prop
wash at ~2 m/s, R(θJA) ≈ 29 °C/W (bench 2) → +61 °C → 86 °C at 25 °C ambient.

**Weak point:** at hover there is little airflow; still air gives ~53 °C/W → 136 °C.
**Tested by:** TEST-01. Until then the build treats this as the riskiest assumption.
