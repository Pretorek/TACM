# Capabilities

Registry of everything the orchestrator can use here. One line each: what it does and
when to use it. The orchestrator always asks before using any of them.

## Skills
* [shaping-tacm-spaces](../.claude/skills/shaping-tacm-spaces/SKILL.md) - Sets up and reshapes this space: nodes, map, profile, flows, guide. When: `/tacm change`, `/tacm flow`.
* [writing-a3-reports](../.claude/skills/writing-a3-reports/SKILL.md) - Renders a one-page A3 from an opportunity, its diagnosis and experiment. When: steering meetings, management review.

## Agents
* [brief-writer](../.claude/agents/brief-writer.md) - Rebuilds `sessions/_brief.md` from the last 7 session notes. When: end of `/close`.

## Tools
* [tacm.py](tools/tacm.py) - Impact check, hash stamping, map diagram, drafts list. When: after saving to `knowledge/`, on `/start`.
* [kpi_calc.py](tools/kpi_calc.py) - Monthly KPI summary with XmR limits and signals per department; flags defined-but-unmeasured metrics. When: monthly review, judging a pilot, any "did it really change?".

## Connectors
* [ms365](connectors/ms365.md) - Reads monthly exports from the SharePoint folder "OpEx/KPI exports"; drafts Teams posts. When: monthly review (read); sharing a result (write, always a separate question).

## Flows
* [monthly-kpi-review](flows/monthly-kpi-review/FLOW.md) - Turns the month's KPI exports into measurements, signals and save proposals. Trigger: plan (2nd working day). HITL: gates: [03].
