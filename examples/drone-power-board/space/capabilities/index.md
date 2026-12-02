# Capabilities

Registry of everything the orchestrator can use here. One line each: what it does and
when to use it. The orchestrator always asks before using any of them.

## Skills
* [shaping-tacm-spaces](../.claude/skills/shaping-tacm-spaces/SKILL.md) - Sets up and reshapes this space: nodes, map, profile, tools, flows, builds, guide. When: `/tacm setup`, `/tacm change`, `/tacm flow`, `/tacm build`.
* [capturing-sources](../.claude/skills/capturing-sources/SKILL.md) - Web research, pages, videos, papers and notes into `sources/` with origin and date, then what is worth keeping. When: the user shares a link or a video, or asks to research something.
* [building-from-knowledge](../.claude/skills/building-from-knowledge/SKILL.md) - Starts and keeps a build in step with knowledge: `builds/<name>/` here or another repository. When: `/tacm build`, work on a build.

## Agents
* [brief-writer](../.claude/agents/brief-writer.md) - Rebuilds `sessions/_brief.md` from the last 7 session notes. When: end of `/close`.

## Tools
* [tacm.py](tools/tacm.py) - Zero-token detection: status, check, ripple, context packs, live map, receipt, doctor. When: `/start`, save points, `/close`, before a task (context).
* yt-dlp (CLI, installed) - Subtitles and transcripts of videos. When: the user shares a video link.

## Connectors

## Flows
* [flows](flows/index.md) - Multi-stage procedures defined for this space.
