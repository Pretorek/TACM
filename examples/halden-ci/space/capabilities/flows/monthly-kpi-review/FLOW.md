# monthly-kpi-review

Turns the month's KPI exports into one measurement file per department, with XmR
signals, and proposes what to save and what to look at — for the CI team.

01_collect → 02_compute → 03_signals → 04_handoff

hitl: gates: [03]           # Maya reviews the signals before proposals are written
trigger: plan               # "monthly KPI review" in work/plan.md on the 2nd working day

permissions:                # approved 2026-09-22
  - connector: ms365 (read SharePoint "OpEx/KPI exports")
  - tool: kpi_calc.py
  - write: sources/data/ (new monthly CSVs only)
  - write: work/flows/monthly-kpi-review/runs/ only

reads_knowledge: [metrics, methods, measurements, diagnosis]
