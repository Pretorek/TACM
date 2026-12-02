---
type: Requirement
title: Power budget
description: Per motor 24 A continuous, 32 A burst (2 s); bus 25.2 V max (6S); FET T(j) ≤ 110 °C.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-11-02T19:40:00Z }
accepted:  { by: human:owner,        at: 2026-11-02T19:52:00Z }
based_on:
  - { path: knowledge/decisions/2026-11-02-battery-6s.md, hash: 7f2168ba }
  - { path: knowledge/concepts/esc-basics.md, hash: 63f36f21 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Power budget

| Quantity | Value | Why |
|---|---|---|
| Bus voltage max | 25.2 V | 6S at full charge |
| FET V(DS) rating | ≥ 45 V (60 V chosen) | braking spikes measured at 34 V on 6S |
| Current per motor, continuous | 24 A | ~0.65 × the 4S figure for the same thrust |
| Current per motor, burst | 32 A for 2 s | |
| FET junction temperature | ≤ 110 °C | design limit (concepts/thermal-resistance) |
| 5 V rail | 2 A | flight controller, receiver, LEDs |
| 9 V rail | 2 A | video transmitter and camera |
| Regulator input rating | ≥ 40 V | 6S plus spikes |
