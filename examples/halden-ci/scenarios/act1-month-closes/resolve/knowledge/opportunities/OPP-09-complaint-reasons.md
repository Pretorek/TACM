---
type: Opportunity
title: OPP-09 Measure why customers complain
description: Make the complaint reason mandatory in the new ticket system and track coverage.
status: draft
impact: high
effort: low
stage: proposal
generated: { by: claude-code/opus-5.5, at: 2026-10-16T14:30:00Z }
accepted:  { by: human:maya,        at: 2026-10-16T14:33:00Z }
based_on:
  - { path: knowledge/customer-service/diagnosis/health.md, hash: b44ae238 }
  - { path: knowledge/decisions/2026-09-25-management-review-q3.md, hash: dc917fcf }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/shared/metrics/complaint-reason-coverage.md
---

# OPP-09 Measure why customers complain

- **Why:** management review Q3: "We cannot manage what we do not measure." Two
  customer-service KPIs are stable below target, and nothing says why.
- **Countermeasure:** mandatory reason field (8 codes) in the new ticket system; metric
  "complaint reason coverage"; monthly cross-check of wrong-part complaints vs picking
  accuracy and late-delivery complaints vs OTIF.
- **Value:** turns customer service from a cost centre that absorbs problems into a
  sensor that points at their source.
- **Open:** reason-code list to agree with Leon (draft in `work/cs-measurement-gaps/v2.md`).
