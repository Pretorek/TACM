# 03_signals

## Input
- `../02_compute/output/*.md`
- `knowledge/shared/methods/control-charts.md`
- `knowledge/<department>/diagnosis/health.md` (only for departments with a signal)
- `knowledge/experiments/index.md` (running experiments)

## What I do
Given the tables, read signals only, never month-to-month noise. For each 🔴, 🔵 or ⚪:
what changed, since when, which diagnosis or experiment it touches, and one question
worth asking the department owner.

## Output
- `output/signals.md` — one section per signal: metric, department, reading, link, question
- `output/quiet.md` — one line per stable metric

## Gate
Maya reviews `signals.md` before handoff. She may drop, add or reword signals.

## Check
- Every signal names the rule that fired (outside limits or run of 8).
- No claim of cause; only questions. Causes are claims for the diagnosis.
