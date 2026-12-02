---
type: Source
kind: video
title: ESC teardown: why the MOSFETs cook
origin: https://www.youtube.com/watch?v=EXAMPLE0001
captured: 2026-10-06
by: claude-code/opus-5.5
channel: a hobby electronics channel (fictional)
length: 18:42
---

Transcript excerpt, auto-subtitles, timestamps removed (03:10–09:55):

So here are the six FETs per side, three phases, a high side and a low side each. The thing
people miss: the heat is not where the current is biggest for a moment, it is where the
average loss is biggest for a long time. Conduction loss is current squared times the
on-resistance. Switching loss is every time the FET goes from off to on, it spends a few
tens of nanoseconds being a resistor, and you do that forty-eight thousand times a second.

On this board the FETs sit on two-ounce copper with vias straight down into a ground pour.
That copper is the heatsink. Take the copper away and the same FET runs forty degrees hotter.
And look, no thermal pad to the frame: at hover there is almost no airflow over the stack.
In my thermal camera the FET case hit one hundred and twenty degrees after a minute at
thirty amps on the bench, fan off. With a small fan it stayed at eighty-five.

Rule I use: whatever the datasheet junction-to-ambient number is, it was measured on a
board that is not yours. Measure your own.
