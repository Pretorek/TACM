---
type: Source
kind: paper
title: NX60R16 N-channel MOSFET datasheet, rev C (summary)
origin: https://example.com/datasheets/nx60r16-rev-c.pdf
captured: 2026-11-20
by: claude-code/opus-5.5
part: NX60R16 (fictional)
supersedes: [sources/papers/2026-11-02-nx60r16-datasheet-rev-b.md]
---

Summary of the datasheet pages that matter for an ESC (pages 1–4, 7). **Changes from rev B:**
R(DS)on max raised from 1.6 to 1.8 mΩ; R(θJA) test board changed (now 1.5 in² copper).

| Parameter | Value | Condition |
|---|---|---|
| V(DS) max | 60 V | |
| R(DS)on max | **1.8 mΩ** | V(GS) = 10 V, T(j) = 25 °C |
| R(DS)on normalised | ×1.6 | T(j) = 125 °C (fig. 6) |
| Q(g) total | 52 nC | |
| R(θJA) | 35 °C/W | **1.5 in²** 2 oz copper, still air |
| T(j) max | 150 °C | |
