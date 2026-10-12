---
type: Method
title: Reading process-behaviour charts (XmR)
description: How we decide whether a KPI really changed, before anyone reacts to it.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-09-08T09:10:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T09:15:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Reading process-behaviour charts (XmR)

**Rule of the house:** a monthly average that moved is not news. A signal is.

**Limits** come from a baseline period of daily values (default: the first three months
of data): centre = mean, limits = mean ± 2.66 × average moving range. Computed by
`capabilities/tools/kpi_calc.py`.

**Signals**
1. A day outside the limits.
2. Eight or more days in a row on one side of the centre (a shift).

**What to do with a signal**
- 🔴 shift (worse): open or update a diagnosis for that department; look for what changed
  around the start of the run (people, material, systems, method).
- 🔵 shift (better): check whether it is the effect of a standard or pilot; if yes, record
  it as evidence in the experiment; if not, find out why before it fades.
- 🟢 stable: do not react to month-to-month noise.

**Re-baselining** is allowed only after a confirmed change in the process (new standard)
or in the definition of the measure, and is always recorded as a decision.
