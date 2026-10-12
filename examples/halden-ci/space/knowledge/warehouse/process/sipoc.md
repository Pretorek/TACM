---
type: Process
title: Warehouse — SIPOC
description: Suppliers, inputs, process steps, outputs and customers of picking and shipping.
status: draft
generated: { by: claude-code/opus-5.5, at: 2026-09-08T13:20:00Z }
accepted:  { by: human:maya,        at: 2026-09-08T13:24:00Z }
based_on:
  - { path: sources/interviews/2026-08-12-warehouse-shift-leads.md, hash: a38feef7 }
implements: []
verifies: []
supersedes: []
relates_to: []
---

# Warehouse — SIPOC

| Suppliers | Inputs | Process | Outputs | Customers |
|---|---|---|---|---|
| ERP | sales orders, ship dates | 1. Wave planning | picked and packed orders | external customers |
| Assembly | finished units | 2. Picking (scan bin → scan part) | component kits | Assembly Line 2 |
| Purchasing | purchased parts | 3. Packing | shipping documents | carriers |
| Label printer (new since Jul) | bin labels | 4. Shipping | | |

Owner: Petra (warehouse manager). Three shifts; 2 temporary workers on nights since June.
Zone C holds 1,800 small parts (seals, fittings), many look-alike sizes in adjacent bins.
