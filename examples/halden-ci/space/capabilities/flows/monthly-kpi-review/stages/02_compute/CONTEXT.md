# 02_compute

## Input
- `../01_collect/output/inventory.md`
- `sources/data/<department>/*.csv`
- `knowledge/shared/metrics/*.md` (title, unit, better, departments)

## What I do
Given the data and the metric definitions, run
`python3 capabilities/tools/kpi_calc.py summary <department> <YYYY-MM>` for each department.
For a department with a running experiment, also run it with the experiment's baseline.

## Output
- `output/<department>.md` — the kpi_calc table, unchanged

## Gate
None (deterministic).

## Check
- One file per department in the inventory.
- No number typed by hand; every table comes from kpi_calc.
