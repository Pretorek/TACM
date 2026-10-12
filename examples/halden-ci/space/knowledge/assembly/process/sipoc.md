---
type: Process
title: Assembly Line 2 — SIPOC
description: Suppliers, inputs, process steps, outputs and customers of Line 2.
status: draft
generated: { by: claude-code/opus-5.5, at: 2026-09-08T13:00:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T13:05:00Z }
based_on:
  - { path: sources/gemba/2026-07-09-assembly-line2.md, hash: 9518b61d }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Assembly Line 2 — SIPOC

| Suppliers | Inputs | Process | Outputs | Customers |
|---|---|---|---|---|
| Warehouse (kits) | component kits | 1. Kit check | hydraulic units H-200, H-310, H-420 | Warehouse (finished goods) |
| Tool crib | fixtures, torque programs | 2. Pre-assembly | test records | Quality (release) |
| Planning | daily plan, family sequence | 3. Final assembly | | |
| Quality | test specs | 4. Final test | | |
| | | 5. Pack | | |

Owner: Jonas (Line 2 supervisor). Two shifts, 9 operators per shift.
Hand-off risks: kits arrive incomplete (warehouse), family changes force changeovers (planning).
