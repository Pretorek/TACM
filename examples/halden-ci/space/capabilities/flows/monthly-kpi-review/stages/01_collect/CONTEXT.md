# 01_collect

## Input
- SharePoint `OpEx/KPI exports/<YYYY-MM>/` (connector ms365, read)
- `knowledge/shared/metrics/index.md` (which metrics exist, per department)

## What I do
Given the month, copy each department export unchanged to
`sources/data/<department>/<YYYY-MM>.csv` and list what is present and what is missing.

## Output
- `output/inventory.md` — table: department | file | rows | metrics found | metrics expected but missing

## Gate
None (mechanical).

## Check
- Files copied byte for byte (no cleaning, no reformatting).
- Every department in the map has a row, even if its file is missing.
