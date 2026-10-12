---
type: RootCause
title: Wrong picks come from bypassed scans, caused by pale labels from the new printer
description: Claim (draft) — pale barcodes since July make pickers skip the scan check; errors then land on look-alike parts.
status: draft
generated: { by: claude-code/opus-5.5, at: 2026-11-02T10:30:00Z }
accepted:  { by: human:maya,        at: 2026-11-02T10:34:00Z }
based_on:
  - { path: knowledge/warehouse/observations/2026-10-30-label-scan-tally.md, hash: 364f4618 }
  - { path: knowledge/warehouse/observations/2026-08-12-shift-leads.md, hash: 1db3f0ae }
  - { path: knowledge/warehouse/measurements/, hash: bd63ef3d }
implements: []
verifies: []
supersedes: []
relates_to:
  - knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md
---

# Wrong picks come from bypassed scans (draft claim)

**Claim:** since July, pale barcodes from the new label printer fail to scan (11 % vs 0.8 %);
pickers confirm bins by hand, so the scan no longer stops a wrong pick. The errors land on
look-alike parts because those are the ones a person confuses.

**Fits the timing:** printer arrived in July; the shift starts in July.
**Fits EXP-03:** separating look-alikes changed nothing because the stop (the scan) is still bypassed.

**Next:** test it — reprint zone C labels on the old printer (EXP-04).
