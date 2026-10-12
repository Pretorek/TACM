---
type: RootCause
title: Wrong picks come from look-alike parts stored side by side
description: Claim under test by EXP-03 — separating look-alike seals in zone C should lift picking accuracy.
status: refuted
generated: { by: claude-code/opus-5.5, at: 2026-09-29T15:00:00Z }
accepted:  { by: human:maya,        at: 2026-09-29T15:06:00Z }
based_on:
  - { path: knowledge/warehouse/observations/2026-08-12-shift-leads.md, hash: 1db3f0ae }
  - { path: knowledge/warehouse/measurements/, hash: bd63ef3d }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Wrong picks come from look-alike parts stored side by side

**Claim:** the July drop in picking accuracy is driven by look-alike parts (40/42 mm seals
and similar pairs) stored in adjacent bins in zone C.

**Evidence for:** shift lead A names it first; zone C has 140 look-alike pairs.
**Evidence against:** zone C layout has not changed since 2024, while the drop starts in July.

**Tested by:** EXP-03 (October pilot) — **refuted**: separating 140 look-alike pairs gave no
signal against the Jul–Sep baseline (picking accuracy 🟢 stable at ~99.0 %).

Kept as knowledge: look-alike parts are where errors *show*, not why they happen.
