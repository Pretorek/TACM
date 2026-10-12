---
type: Metric
title: Complaint reason coverage
description: Share of closed complaints with a reason code from the agreed list. Proposed, not measured yet.
status: draft
unit: "%"
better: higher
departments: [customer-service]
owner: Leon (customer service manager), proposed
frequency: daily values, reviewed monthly
generated: { by: claude-code/opus-5.5, at: 2026-10-16T14:10:00Z }
accepted:  { by: human:maya,        at: 2026-10-16T14:12:00Z }
based_on:
  - { path: sources/management-review/2026-09-25-minutes.md, hash: 851d9a3e }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/customer-service/diagnosis/health.md
---

# Complaint reason coverage (draft)

**Formula:** closed complaints with a reason code / closed complaints.

**Data source:** new ticket system (go-live 6 Oct), field "reason" made mandatory, with
a list of 8 reason codes (draft list in `work/cs-measurement-gaps/v2.md`).

**Target:** ≥ 95 % within two months of introduction.

**Why we measure it:** management review Q3 asked how complaint reasons will be
measured. Without reasons, wrong-part and late-delivery complaints cannot be linked to
the warehouse and carrier data, so customer-service improvement has no direction.

**Status:** draft because the reason-code list is not agreed with Leon yet.
