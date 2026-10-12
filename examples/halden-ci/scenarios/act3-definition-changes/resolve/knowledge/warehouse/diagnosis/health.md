---
type: Diagnosis
title: Warehouse — health
description: Picking accuracy shifted down in July and has not recovered; OTIF stable but measured at shipping only.
status: stable
generated: { by: claude-code/opus-5.5, at: 2026-10-02T10:40:00Z }
accepted:  { by: human:maya,        at: 2026-10-02T10:48:00Z }
based_on:
  - { path: knowledge/warehouse/measurements/, hash: bd63ef3d }
  - { path: knowledge/warehouse/observations/2026-08-12-shift-leads.md, hash: 1db3f0ae }
  - { path: knowledge/warehouse/process/sipoc.md, hash: 4c003834 }
  - { path: knowledge/shared/metrics/otif.md, hash: 29f2aa64 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Warehouse — health (through October)

**Where it stands**
- Picking accuracy: 🔴 shift (worse) since **July**, ~99.22 → ~99.00 %; unchanged in October. On ~6,000 order
  lines a month that is ~13 more wrong picks per month, each one a return and a re-shipment.
- OTIF: 🟢 stable at ~94 % under v1 (at shipping). From November measured at receipt (v2); new
  baseline after three months of v2 data. Aisha's Jul–Oct recalculation will show the carrier gap.

**Candidate causes** (from the shift-lead interview)

| Claim | Fits the July start? | Status |
|---|---|---|
| Look-alike parts in zone C | weak — layout unchanged since 2024 | under test: EXP-03 (root-cause-look-alike-parts) |
| Pale barcodes from the new label printer | strong — printer arrived in July | not yet a claim |
| New temps on night shift | partial — arrived in June | not yet a claim |

The management review chose to test look-alike parts first (cheapest pilot). The timing
argument favours the printer; keep it ready as the next claim.

**Measurement gaps**
- Errors are not recorded by bin, product family or shift, so causes cannot be separated in the data.
- Errors are found late (complaints, returns): a month's value moves for ~2 weeks.
