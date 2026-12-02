---
type: Source
kind: web
title: Forum thread: what do 4-in-1 ESC current ratings really mean?
origin: https://example.org/forum/fpv/4in1-esc-ratings
captured: 2026-10-02
by: claude-code/opus-5.5
---

> **op:** My 45 A 4-in-1 died at 30 A in a punch-out. Are the ratings fake?
>
> **reply 1:** "45 A" is usually a burst number at 25 °C with a fan blowing. Continuous in
> a real stack, with the FC on top and no airflow at hover, is maybe two thirds of that.
>
> **reply 2:** Look at the FETs, not the sticker. Six-step commutation means two FETs carry
> the current at any time. Each one dissipates I² × Rds(on), and Rds(on) goes up ~50 % hot.
>
> **reply 3:** Voltage matters as much: on 6S the spikes when the motor brakes can go past
> 30 V. 40 V FETs on 6S live dangerously; most good 6S boards use 60 V parts or a TVS diode
> and big low-ESR caps.
