---
type: Method
title: How this space covers ISO 9001 clauses 9 and 10
description: Which node holds the evidence an auditor asks for.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-09-08T09:30:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T09:34:00Z }
based_on:
  - { path: sources/policies/qms-manual-section-9.md, hash: 6510c41c }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# How this space covers ISO 9001 clauses 9 and 10

| Clause (QMS manual) | Evidence in this space |
|---|---|
| 9.1 Monitoring and measurement | `shared/metrics/` (what and how), `<department>/measurements/` (monthly results with signals) |
| 9.1.3 Analysis and evaluation | `<department>/diagnosis/`, `shared/methods/control-charts.md` |
| 9.3 Management review inputs | `artifacts/` review packs, built from diagnosis and opportunities |
| 10.2 Nonconformity, root cause, effectiveness | `<department>/diagnosis/` root-cause claims + `experiments/` that verify them |
| 10.3 Continual improvement | `opportunities/` → `experiments/` → `standards/` |

Audit tip: every standard links to the experiment it implements, every experiment to the
claim it verifies, every claim to the measurements and observations it stands on. The
trail is in the frontmatter.
