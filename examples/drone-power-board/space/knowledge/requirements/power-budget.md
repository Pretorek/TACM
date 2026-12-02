---
type: Requirement
title: Power budget
description: Per motor 35 A continuous, 45 A burst (2 s); bus 16.8 V max; FET T(j) ≤ 110 °C.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-08T21:00:00Z }
accepted:  { by: human:owner,        at: 2026-10-08T21:09:00Z }
based_on:
  - { path: knowledge/decisions/2026-10-03-battery-4s.md, hash: 8a77d367 }
  - { path: knowledge/concepts/esc-basics.md, hash: 63f36f21 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power budget

| Quantity | Value | Why |
|---|---|---|
| Bus voltage max | 16.8 V | 4S at full charge |
| FET V(DS) rating | ≥ 30 V | 1.8 × bus max for braking spikes |
| Current per motor, continuous | 35 A | punch-outs held up to 10 s |
| Current per motor, burst | 45 A for 2 s | shop data for 2306 / 2400 KV on 4S |
| FET junction temperature | ≤ 110 °C | design limit (concepts/thermal-resistance) |
| 5 V rail | 2 A | flight controller, receiver, LEDs |
| 9 V rail | 2 A | video transmitter and camera |
