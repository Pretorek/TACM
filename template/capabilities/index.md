# Capabilities

Registry of everything the orchestrator can use here. One line each: what it does and
when to use it. The orchestrator always asks before using any of them.

## Skills
* [shaping-tacm-spaces](../.claude/skills/shaping-tacm-spaces/SKILL.md) - Sets up and reshapes this space: nodes, map, profile, flows, guide. When: `/tacm setup`, `/tacm change`, `/tacm flow`.

## Agents
* [brief-writer](../.claude/agents/brief-writer.md) - Rebuilds `sessions/_brief.md` from the last 7 session notes. When: end of `/close`.

## Tools
* [tacm.py](tools/tacm.py) - Impact check, hash stamping, map diagram, drafts list. When: after saving to `knowledge/`, on `/start`.

## Connectors

## Flows
* [flows](flows/index.md) - Multi-stage procedures defined for this space.
