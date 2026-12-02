---
type: Source
kind: paper
title: Application note: thermal design of power MOSFETs on PCBs (summary)
origin: https://example.com/appnotes/an-thermal-pcb.pdf
captured: 2026-10-09
by: claude-code/opus-5.5
---

Summary of sections 2–4:
- Heat path: junction → case → PCB copper → vias → inner and bottom copper → air.
- R(θJA) is dominated by the PCB, not the part: 2 oz vs 1 oz copper changes it by ~30 %.
- Forced air at 2 m/s roughly halves R(θJA) of a small board.
- Design margin: keep T(j) below 110 °C at the worst continuous load for long life.
- Paralleling two FETs halves the conduction loss per FET (I/2)² × R per part, a quarter of
  the single-FET loss each, half the total.
