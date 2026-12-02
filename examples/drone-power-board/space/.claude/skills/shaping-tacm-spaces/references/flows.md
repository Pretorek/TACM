# Designing flows

Contents
1. When a flow is worth it
2. Layout
3. FLOW.md template
4. Stage CONTEXT.md template
5. HITL levels
6. Triggers
7. Design checklist

---

## 1. When a flow is worth it

A flow is a repeatable multi-stage procedure: input → stages → handoff. Make one when the
user does the same sequence again and again (weekly law check, meeting summary, release
notes, data-model extraction). One-off work stays ordinary work with save points.

Keep it small. Two natural steps = two stages. A stage boundary exists where a human
would want to look before going on. Inside a stage, a checkpoint is where the agent
shows options and the human chooses a direction.

## 2. Layout

```
capabilities/flows/<name>/
  FLOW.md
  stages/
    01_<verb>/CONTEXT.md
    02_<verb>/CONTEXT.md
    NN_handoff/CONTEXT.md
work/flows/<name>/runs/<YYYY-MM-DD>/
  01_<verb>/output/   02_<verb>/output/   handoff.md
```

A flow has no factory of its own: standing rules come from `knowledge/` via the map.

## 3. FLOW.md template

```markdown
# <name>

<One sentence: what this flow produces and for whom.>

01_fetch → 02_compare → 03_summarize → 04_handoff

hitl: every                 # auto | final | gates: [02] | every
trigger: manual             # manual | plan | schedule: "<cron or words>" | event: "<what>"

permissions:                # approved once when the flow is accepted
  - connector: <name> (read)
  - tool: <name>
  - write: work/flows/<name>/runs/ only

reads_knowledge: [<node>, <node>]
```

## 4. Stage CONTEXT.md template

Declarative, under 80 lines, readable by a beginner:

```markdown
# 02_compare

## Input
- `../01_fetch/output/*.md`
- `knowledge/regulations/` (only files listed in its index as in force)

## What I do
Given the fetched texts and the regulations in force, list every change: article,
old wording, new wording, effective date.

## Output
- `output/changes.md` — table: article | change | effective date | source

## Gate
Human checks the table before summaries are written.

## Check
- Every change has a source link.
- No change without an effective date.
```

The handoff stage always writes `handoff.md` as save-point proposals and never writes
to `knowledge/`. When the user answers the save point, the agent appends one last line:
`Reviewed: <Yes | Change | Not now> · <who> · <YYYY-MM-DD HH:MM>` — `/flow status` reads it.

## 5. HITL levels

| `hitl:` | What happens | For |
|---|---|---|
| `auto` | no gates; result waits in `runs/`, plan gets "⏳ review run" | monitoring, repetitive work |
| `final` | one gate at handoff | proven, stable flows |
| `gates: [02]` | gates after the listed stages | one risky step |
| `every` | gate after every stage | new flows, learning, experiments |

A flow matures: `every` → `gates` → `final` → `auto`. In `auto` mode the hook
`.claude/hooks/guard_knowledge.py` blocks writes to `knowledge/` (lock file
`work/flows/.auto-run`). A runner outside Claude Code must enforce the same rule in code.

## 6. Triggers

| Trigger | Example | Status |
|---|---|---|
| manual | `/flow run <name>` | core |
| plan | a task in `work/plan.md` names the flow | core |
| schedule | every Monday (cron, routine, VPS runner) | optional |
| event | new transcript in `sources/` → summarize | optional |

Schedules and events run outside an interactive session; that is why stage files stay
declarative and tool-neutral.

## 7. Design checklist

- [ ] Each stage has one job and a precise Input list.
- [ ] Every stage has a Check; every creative stage has a Gate or checkpoint (or a reason why not).
- [ ] Last stage is `handoff`; nothing writes to `knowledge/` directly.
- [ ] Permissions list every connector, tool and write path.
- [ ] `reads_knowledge` names the nodes; stages do not copy rules from them.
- [ ] Registered in `capabilities/flows/index.md` with trigger and HITL.
