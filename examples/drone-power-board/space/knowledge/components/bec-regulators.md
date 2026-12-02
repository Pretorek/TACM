---
type: Component
title: 5 V and 9 V buck regulators
description: Two synchronous bucks, 2 A each, input rated 30 V.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-12T18:40:00Z }
accepted:  { by: human:owner,        at: 2026-10-12T18:47:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: dfdedac0 }
  - { path: knowledge/requirements/size-weight.md, hash: 427e5435 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# 5 V and 9 V buck regulators

- Two synchronous buck converters, 2 A each, 3 × 3 mm, input rated **30 V** (bus max 16.8 V).
- Switching at 1.2 MHz keeps the inductors small (≤ 3 mm high for the top side).
- 9 V rail separately filtered: video noise is the usual complaint.
