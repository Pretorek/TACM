---
name: writing-a3-reports
description: This skill renders a one-page A3 report for a Halden improvement opportunity from its diagnosis, experiment and measurements. Use it before steering meetings and management reviews, or when the user asks for an A3.
---

# Writing A3 reports

Render `artifacts/a3-<OPP-id>.md` from knowledge only. Never invent a number.

1. Read the opportunity, the root-cause claim it is based on, the experiment that verifies
   the claim, and the measurements the experiment cites.
2. Fill the seven boxes, each 2–5 lines, numbers rounded to one decimal:

```markdown
# A3 · <OPP-id> <title> · <date> · owner: <role>

| Background | Current state | Goal |
|---|---|---|
| why this matters | KPI + signal + since when | target from the metric |

| Root cause | Countermeasure | Pilot result | Follow-up |
|---|---|---|---|
| claim + evidence | what was changed | confirmed / refuted / pending, with the signal | standard, roll-out, or next claim |

Sources: <knowledge paths>
```

3. Quote people by role, never by name.
4. Check: every number appears in a measurement file; every box cites its source path.
   If a check fails, fix that box and check again.
