# Walkthrough — eight weeks of continuous improvement with TACM

*Set in autumn 2026 (September to early November).*

How the Operational Excellence team of a (fictional) manufacturer runs its work in a TACM
space: setup, a normal Monday, and three moments where the space earns its keep.
Every number and every `tacm.py check` output below comes from the files in this folder;
replay them with `scenarios/play.py`. The space runs TACM 1.1 (`tacm_version: "1.1"`);
for a smaller, step-by-step introduction start with the
[drone power board example](../drone-power-board/WALKTHROUGH.md).

Contents
1. The team and the problem
2. Day 0 — setup in four questions
3. Week 2 — the space grows a pilot trail
4. Monday 2 November — `/start`
5. Act 1 — the month closes (stream)
6. Act 2 — the pilot says no (verification)
7. Act 3 — the definition changes (chain + replication)
8. `/close`
9. What the department gained

---

## 1. The team and the problem

**Halden Precision Group** makes hydraulic components: 2,400 people, three plants.
**Operational Excellence** (continuous improvement) is four people: Maya (CI lead, Lean Six
Sigma Black Belt), Tomasz (CI engineer), Aisha (data analyst), and a shared intern.

Their job: study departments, measure them, find where improvement adds the most value,
prove it with pilots, and turn what works into standard work — under ISO 9001 clauses 9
(measure, analyse) and 10 (improve).

Before TACM their knowledge lived in a SharePoint of spreadsheets, slide decks and
Maya's head. Three problems kept coming back:
- **Noise or signal?** Every monthly dip triggered a meeting.
- **Why did we decide that?** Root causes, pilots and standards were not linked; audits meant archaeology.
- **What do we not measure?** Gaps were discovered in management reviews, not before.

## 2. Day 0 — setup in four questions

Maya copies the TACM template, opens Claude Code in it and types `/tacm setup`.

> **Agent:** Three quick questions to shape this space.
> 1. What will you do here? (e.g. analyse several departments · watch a market · run research · build a product)
> 2. One matter for a few weeks, or a space that lives for years?
> 3. Your role and company?
>
> **Maya:** 1. Continuous improvement: we study departments, measure them, find where to
> improve and prove it worked. 2. Years. 3. CI lead, Halden Precision Group, hydraulic components.
>
> **Agent:** May I look up Halden on the web to tailor the space?
>
> **Maya:** No, keep it internal.
>
> **Agent:** One more, because it changes the design most: which departments first, and
> where does their data come from?
>
> **Maya:** Assembly Line 2, warehouse, customer service. Monthly exports from MES, WMS and
> CRM land in SharePoint.

The agent proposes one preview:

```
Profile: [chain, replication, stream, verification] — closest: Portfolio + Handbook
Nodes:
  shared/metrics       KPI definitions                    ← sources, decisions     matured
  shared/methods       XmR, ISO 9001 mapping              ← sources                matured
  <dept>/process       SIPOC                              ← sources                early
  <dept>/measurements  monthly KPI results + signals      ← sources, metrics       early
  <dept>/observations  gemba, interviews, workshops       ← sources                early
  <dept>/diagnosis     health, root causes, gaps          ← measurements, …        matured
  opportunities        ranked backlog                     ← diagnosis, decisions   early
  decisions            management review, steering       ← sources                early
Departments: assembly, warehouse, customer-service (same four nodes each)
Capabilities: tacm.py · ms365 connector (read exports) · later: a KPI calculator
First plan: Now: metric definitions from QMS Annex B · import Apr–Aug history
Obsidian: yes
[Accept] [Change]
```

Maya accepts. The agent builds the space and writes [GUIDE.md](space/GUIDE.md), a guide to
*this* space: where things live, what the arrows of the map mean, a day in the space.

**Why these choices.** `replication` because every department gets the same four nodes;
`stream` because measurements arrive monthly and diagnoses are syntheses over them;
`chain` because metric → measurement → diagnosis → opportunity; `verification` because a
root cause is a claim until a pilot proves it. Scaffolding nodes (`process`, `measurements`,
`observations`, `opportunities`, `decisions`) take drafts early; judgement nodes
(`metrics`, `diagnosis`) wait until the topic was grilled.

## 3. Week 2 — the space grows a pilot trail

On 15 September Maya wants an audit trail from a standard back to the evidence (ISO 10.3).

> **Maya:** `/tacm change` — I need pilots and standard work in here.
>
> **Agent:** The `verification` block is already in your profile but has no nodes yet.
> Proposal: `experiments` (reads from opportunities, diagnosis, metrics; matured) and
> `standards` (reads from experiments; matured). Experiments `verify` root-cause claims;
> standards `implement` experiments. Map, guide and registry updated. [Accept] [Change]

The August changeover pilot is documented retroactively: gemba walk → root-cause claim →
OPP-01 → EXP-01 (confirmed) → STD-04. An auditor can now walk that chain backwards
through the frontmatter.

Later that week Maya runs `/tacm flow` and gets `monthly-kpi-review`: collect exports →
compute with `kpi_calc.py` → signals (**gate: Maya reviews**) → handoff with save proposals.

## 4. Monday 2 November — `/start`

```
📍 Operational Excellence — EXP-03 result due; October exports land today; OTIF on steering agenda
   ├ EXPLORE  23 sources · 2 analyses active · 3 tasks in Now
   ├ KNOW     47 files in 10 nodes · 📝 5 drafts (3 SIPOCs, metric "complaint reason coverage", OPP-09)
   └ BUILD    1 artifact (A3 OPP-01) · no builds

Next:
1. Monthly KPI review for October (/flow run monthly-kpi-review)
2. Judge EXP-03 (look-alike parts) with October data, Jul–Sep baseline
3. Read the October steering minutes when they arrive

🧰 tacm.py · kpi_calc.py · ms365 · monthly-kpi-review · writing-a3-reports
🗺️ Live map: space.html

💬 Just talk: ask, paste a link, ask for research. I save what is worth keeping, always after your yes.
```

`/start` read seven small files (maps, brief, notes, plan, registry), ran `tacm.py status`,
`check` (0 to review) and `drafts`, and refreshed the live map `space.html`. It did not open a single measurement or diagnosis.

## 5. Act 1 — the month closes (stream)

> **Maya:** 1.
>
> **Agent:** The flow uses ms365 (read) and kpi_calc — both approved when the flow was created. Run it?

The flow copies the October exports, computes each department, and stops at the gate with
its signals:

```
🔴 Customer service · resolution time · run of 10 above centre   — starts 6 Oct (new ticket system)
🔴 Customer service · first contact resolution · run of 11 below — same start
⚪ Customer service · complaint reason coverage · not measured   — defined 16 Oct, field not mandatory yet
🔴 Warehouse · picking accuracy · run of 22 below (Apr–Jun)      — vs pilot baseline Jul–Sep: 🟢 stable
🔵 Assembly · changeover 22 below, OEE 9 above                   — STD-04 holding, third month
```

Note what it does *not* say: no cause for the customer-service shift, only a question for
Leon ("does the new system count time differently?"). Causes are claims; claims belong in
the diagnosis. Maya passes the gate; the handoff proposes three measurement files; she says yes.

`tacm.py check` runs after the save:

```
TACM check: 4 file link(s) to review

## Needs review: upstream changed (4)
- knowledge/assembly/diagnosis/health.md --based_on--> knowledge/assembly/measurements/  (stream: 1 newer file(s))
- knowledge/customer-service/diagnosis/health.md --based_on--> knowledge/customer-service/measurements/  (stream: 1 newer file(s))
- knowledge/warehouse/diagnosis/health.md --based_on--> knowledge/warehouse/measurements/  (stream: 1 newer file(s))
- knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md --based_on--> knowledge/warehouse/measurements/  (stream: 2 newer file(s))
```

Every diagnosis written before October's data is now marked as such — no one has to
remember which conclusions are older than the numbers. The agent reviews each one with
Maya (customer service gets the new 🔴 and the open question), then checks one level
down: OPP-09 still holds. Check: **0 to review**.

Replay: `python3 scenarios/play.py 1` · after review: `python3 scenarios/play.py 1 --resolved`

## 6. Act 2 — the pilot says no (verification)

EXP-03 moved 140 look-alike part pairs apart in zone C for the whole of October. The
experiment said in advance what would refute it: "no signal against the Jul–Sep baseline".

```
### warehouse · 2026-10 (baseline 2026-07..2026-09)
| Picking accuracy | 99.02 % | 99.00 | 98.54 | 99.47 | 0 of 22 | 6 below | 🟢 stable |
```

> **Agent:** EXP-03 shows no effect: the claim "look-alike parts cause the wrong picks" is
> refuted. Two things support the alternative from round v2 of the analysis: the shift
> started in July with the new label printer, and Tomasz's tally (12–30 Oct) shows 11 % of
> zone C labels fail the first scan vs 0.8 % in zone A — pickers then confirm bins by hand.
>
> 💾 Save point — EXP-03 result
>   knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md ← status: refuted (kept)
>   knowledge/experiments/EXP-03-look-alike-parts.md            ← result: refuted
>   knowledge/warehouse/observations/2026-10-30-label-scan-tally.md ← new
>   knowledge/warehouse/diagnosis/root-cause-label-print.md     ← new claim (draft)
> Save? [Yes] [Change] [Not now]

```
TACM check: 1 file link(s) to review

## Needs review: upstream refuted (1)
- knowledge/opportunities/OPP-07-picking-errors.md --based_on--> knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md  (refuted)
```

The opportunity that rested on the refuted claim lights up. The agent proposes to re-base
OPP-07 on the label-print claim and drafts EXP-04 (reprint zone C labels, 9–27 Nov,
confirm if scan failures < 2 % *and* picking accuracy shifts up). The refuted claim stays
in knowledge: knowing what is *not* the cause is what stops the same pilot being run again
next year. Check: **0 to review**.

Replay: `python3 scenarios/play.py 2` · after review: `python3 scenarios/play.py 2 --resolved`

## 7. Act 3 — the definition changes (chain + replication)

The October steering minutes arrive: from November, OTIF is measured at **customer
receipt**, not at shipping. One sentence in a meeting; the agent saves the decision,
archives OTIF v1 and updates the metric definition. Then:

```
TACM check: 9 file link(s) to review

## Needs review: upstream changed (9)
- knowledge/customer-service/diagnosis/health.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/diagnosis/health.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-04.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-05.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-06.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-07.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-08.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-09.md --based_on--> knowledge/shared/metrics/otif.md
- knowledge/warehouse/measurements/2026-10.md --based_on--> knowledge/shared/metrics/otif.md
```

Nine files in two departments, found by a script in milliseconds. `tacm.py ripple` shows
how far the change could travel if the reviews change those files too:

```
✎ knowledge/shared/metrics/otif.md  (changed)
 ├─ 🔴 knowledge/customer-service/diagnosis/health.md  (based_on)
 │  └─ ⚪ knowledge/opportunities/OPP-09-complaint-reasons.md  (based_on · draft)
 ├─ 🔴 knowledge/warehouse/diagnosis/health.md  (based_on)
 ├─ 🔴 knowledge/warehouse/measurements/2026-04.md  (based_on)
 │  ├─ ⚪ knowledge/warehouse/diagnosis/root-cause-label-print.md  (based_on · draft)
 │  │  ├─ ⚪ knowledge/experiments/EXP-04-reprint-labels.md  (verifies · draft)
 │  │  └─ ⚪ knowledge/opportunities/OPP-07-picking-errors.md  (based_on)
 │  │     └─ ⚪ knowledge/experiments/EXP-03-look-alike-parts.md  (based_on)
 │  └─ ⚪ knowledge/warehouse/diagnosis/root-cause-look-alike-parts.md  (based_on · refuted)
 ├─ 🔴 knowledge/warehouse/measurements/2026-05.md  (based_on)
 …  (2026-06 to 2026-10 the same)

🔴 review now · ⚪ follows if the parent changes after its review
```

On the live map (`tacm.py view --open`, button ⚡ Ripple) the same nine files glow red across both departments. The agent does not
"fix" history: the seven measurement months were true under v1, so they get a one-line
label ("OTIF v1, not comparable with November onwards"); the warehouse diagnosis gets a
re-baselining plan; the customer-service diagnosis closes one of its three measurement
gaps. Check: **0 to review**.

Replay: `python3 scenarios/play.py 3` · after review: `python3 scenarios/play.py 3 --resolved`

## 8. `/close`

```
Session note: sessions/2026-11-02.md (Done / Changed / Decisions / Next)
What's for tomorrow? → Agree EXP-04 with Petra · ask Leon about the ticket system
Durable note? → "Metric definition changes: label history, never recalculate in place." [Yes]
Brief: rebuilding in the background.
First thing next time: agree EXP-04 with Petra.
```

## 9. What the department gained

| Before | With the TACM space |
|---|---|
| Every dip triggered a meeting | Only XmR signals reach Maya; the flow lists stable metrics as "quiet" |
| Root causes were opinions | Root causes are claims with an experiment that verifies or refutes them |
| A failed pilot disappeared | A refuted claim stays, and flags what stood on it |
| A definition change silently broke trends | One change flags all nine dependent files across departments |
| Gaps surfaced in management review | ⚪ "not measured" shows up every month until someone measures it |
| Audit = archaeology | Standard → experiment → claim → measurements → raw export, in frontmatter |
| Knowledge left with people | Diagnoses, decisions and methods live in the space, not in heads |

**Try it yourself:** `cp -R space ~/halden && cd ~/halden && claude`, then `/start`.
The data is synthetic; the company is fictional; the method is real.
