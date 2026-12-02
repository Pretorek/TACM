# Example: continuous improvement at Halden Precision Group

A fully configured TACM space of an **Operational Excellence (continuous improvement)
department** in a large manufacturer: it studies departments, measures them, finds where
improvement adds the most value, proves it with pilots and turns what works into standard
work — with the ISO 9001 evidence trail built in.

Fictional company, synthetic data, real method. The larger, organisational example; for a
first read, start with the [drone power board](../drone-power-board/).

## What it shows

| TACM feature | Where you see it |
|---|---|
| All four building blocks in one space | `index.md`: `profile: [chain, replication, stream, verification]` |
| Replication | `knowledge/assembly/`, `warehouse/`, `customer-service/` — the same four nodes each |
| Stream | monthly measurements → diagnosis flagged with "N newer files" (Act 1) |
| Verification | a pilot refutes a root cause → the opportunity built on it lights up (Act 2) |
| Chain across departments | one metric definition changes → 9 files in 2 departments flagged (Act 3) |
| Early vs matured nodes | drafts in `process`, `opportunities`; judgement in `diagnosis`, `metrics` |
| "What is not measured" | ⚪ *not measured* in every monthly review until someone measures it |
| A space-specific tool | `capabilities/tools/kpi_calc.py`: XmR limits and signals from metric definitions |
| A flow with a human gate | `capabilities/flows/monthly-kpi-review/` and its runs in `work/flows/` |
| A space-specific skill | `.claude/skills/writing-a3-reports/` |
| Grilling in rounds | `work/warehouse-picking-errors/` v1 overview → v2 first principles → v3 deep dive |
| Session continuity | `sessions/` (10 notes) and the generated `_brief.md` |
| Archive with `supersedes` | `archive/knowledge/shared/metrics/oee-v1.md` |
| Optional Obsidian | `.obsidian/app.json` |
| The ripple of a change | `tacm.py ripple` after any act; ⚡ Ripple on the live map `space/space.html` |
| Upgraded in place | `python3 install.py upgrade examples/halden-ci/space` took it from 1.0 to 1.1 without touching its content |

## Read it

1. [WALKTHROUGH.md](WALKTHROUGH.md) — the story: setup, a Monday, three acts.
2. [space/GUIDE.md](space/GUIDE.md) — the guide the configurator wrote for this space.
3. [space/knowledge/index.md](space/knowledge/index.md) — the map.

## Replay it

```bash
python3 examples/halden-ci/scenarios/play.py 1            # the month closes       → 4 files to review
python3 examples/halden-ci/scenarios/play.py 2            # the pilot says no      → 1 file to review
python3 examples/halden-ci/scenarios/play.py 3            # the definition changes → 9 files to review
python3 examples/halden-ci/scenarios/play.py 3 --resolved # after review           → 0
```

Each act is an overlay (`apply/` = the event, `resolve/` = the space after Maya's review)
on a fresh copy of `space/`. The player prints `tacm.py check` and the ripple tree. Python 3.9+,
standard library only, any OS. Look at the result on the live map:
`python3 <printed space path>/capabilities/tools/tacm.py view --open`.

## Work in it

```bash
cp -R examples/halden-ci/space ~/halden && cd ~/halden && claude
```

Then `/start`. Ask it to run the October review, judge the pilot, or add purchasing as a
fourth department with `/tacm change`.
