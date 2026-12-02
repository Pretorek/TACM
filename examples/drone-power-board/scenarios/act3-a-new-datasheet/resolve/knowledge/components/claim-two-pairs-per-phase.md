---
type: Claim
title: Two FETs per position keep 24 A under the limit
description: New claim after TEST-01: parallel FETs halve the total conduction loss; to be tested by TEST-02.
status: draft
generated: { by: claude-code/opus-5.5, at: 2026-11-23T11:00:00Z }
accepted:  { by: human:owner,        at: 2026-11-23T11:10:00Z }
based_on:
  - { path: knowledge/components/mosfets.md, hash: 0af1e594 }
  - { path: knowledge/concepts/thermal-resistance.md, hash: 4bbba114 }
implements: []
verifies: []
supersedes: []
relates_to: [knowledge/tests/TEST-01-thermal-continuous.md]
---

# Claim: two FETs per position

**Claim:** with two NX60R16 in parallel per position and untented thermal vias, T(j) stays
≤ 110 °C at 24 A continuous, fan off.

**Reasoning:** each FET carries 12 A → 12² × 2.9 mΩ ≈ 0.42 W conduction + ~0.3 W switching
≈ 0.7 W per FET (datasheet rev C). Even at the measured 53 °C/W still air: +38 °C → ~63 °C.

**Cost:** 24 FETs instead of 12; the board grows to 38 × 38 mm (still on the 30.5 mm mount).
**Tested by:** TEST-02 (rev B).
