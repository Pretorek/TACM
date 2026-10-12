# 04_handoff

## Input
- `../03_signals/output/signals.md` (after the gate)
- `../02_compute/output/*.md`

## What I do
Given the reviewed signals, write save proposals in save-point form. Never write to `knowledge/`.

## Output
- `handoff.md` in the run folder:
  - new `knowledge/<department>/measurements/<YYYY-MM>.md` per department (table + based_on metric definitions and CSV)
  - diagnosis files that a signal touches → "review"
  - running experiments whose result window closed → "judge result"
  - plan items for the next steps

## Gate
The save point itself: [Yes] [Change] [Not now].

## Check
- Every proposed measurement file links its metric definitions and its CSV.
- `tacm.py stamp` and `tacm.py check` are listed as the last step after "yes".
