---
type: Claim
title: One FET pair per phase carries 35 A continuous without a heatsink
description: Claim under test by TEST-01: copper and prop airflow keep T(j) under 110 °C at 35 A.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-12T18:20:00Z }
accepted:  { by: human:owner,        at: 2026-10-12T18:31:00Z }
based_on:
  - { path: knowledge/components/mosfets.md, hash: 560b0766 }
  - { path: knowledge/concepts/thermal-resistance.md, hash: 4bbba114 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Claim: one FET pair per phase is enough

**Claim:** with 2 oz copper and prop airflow, one NX40R11 per position keeps T(j) ≤ 110 °C
at 35 A continuous.

**Reasoning:** 2.1 W conduction + ~0.5 W switching = 2.6 W per FET. With prop wash at
~2 m/s, R(θJA) ≈ 25 °C/W → +65 °C → 90 °C at 25 °C ambient.

**Weak point:** at hover there is little airflow; still air gives 40 °C/W → 129 °C.
**Tested by:** TEST-01. Until then the build treats this as the riskiest assumption.
