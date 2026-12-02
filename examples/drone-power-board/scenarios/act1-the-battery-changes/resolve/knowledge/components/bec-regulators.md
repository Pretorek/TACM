---
type: Component
title: 5 V and 9 V buck regulators
description: Two synchronous bucks, 2 A each, input rated 42 V for 6S.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-02T19:40:00Z }
accepted:  { by: human:owner,        at: 2026-11-02T19:52:00Z }
based_on:
  - { path: knowledge/requirements/power-budget.md, hash: d8de24de }
  - { path: knowledge/requirements/size-weight.md, hash: 427e5435 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# 5 V and 9 V buck regulators

- Two synchronous buck converters, 2 A each, 3 × 3 mm, input rated **42 V** (6S max 25.2 V plus spikes).
- Switching at 1.2 MHz keeps the inductors small (≤ 3 mm high for the top side).
- 9 V rail separately filtered: video noise is the usual complaint.
