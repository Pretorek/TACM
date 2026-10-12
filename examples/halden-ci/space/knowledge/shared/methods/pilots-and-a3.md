---
type: Method
title: Pilots and A3 thinking
description: How an improvement idea becomes standard work — and how it is allowed to fail.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-09-15T11:00:00Z }
accepted:  { by: human:maya,        at: 2026-09-15T11:04:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/methods/control-charts.md
---

# Pilots and A3 thinking

**Path of an idea:** diagnosis (root-cause claim) → opportunity (ranked) → experiment
(pilot that tests the claim) → standard (only if the pilot confirms) → control (the KPI
keeps showing the effect).

**An experiment states before it starts**
- the claim it tests (link with `verifies`),
- scope and duration,
- the metric and the signal that would confirm it,
- the result that would refute it.

**Outcomes**
- Confirmed → write the standard (`implements` the experiment), set a control check.
- Refuted → set the root-cause claim to `status: refuted`; everything built on it gets
  flagged; go back to the diagnosis. A refuted claim is knowledge too.
- Inconclusive → extend once, or redesign.

**A3** is the one-page artifact for steering meetings: background, current state,
root cause, countermeasure, pilot result, follow-up. Rendered by the `writing-a3-reports` skill.
