# Changelog

All notable changes to TACM. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow [Semantic Versioning](https://semver.org/) for the space format and the tool.

## [1.1.0] — 2026-12-02

**Explore → Know → Build.** One folder for any topic: research it, know it's still true, build on it.

### Added
- **Three spheres.** Explore (`sources/`, `work/`), Know (`knowledge/`), Build (`artifacts/`, `builds/`),
  shown at `/start`, in the status line and on the live map.
- **Builds** (`builds/<name>/BUILD.md`): a project built on knowledge, in the space or in another
  repository. Builds are checked like knowledge: when what they stand on changes, they are flagged.
  `/tacm build` and the `building-from-knowledge` skill create and link them.
- **Ripple** (`tacm.py ripple`): the tree of what a change affects, down to builds.
- **Context packs** (`tacm.py context "<task>"`): the exact files a task needs, within a token budget.
- **Live map** (`tacm.py view` → `space.html`): one self-contained page, every file coloured by
  state, hover for what it stands on, ⚡ Ripple mode.
- **Status line** (`tacm.py statusline`): the three spheres at the bottom of the terminal, cached, zero tokens.
- **Session receipt** (`tacm.py receipt`, activity hook): what a session read and wrote, and how much
  of the space it had to read.
- `tacm.py status`, `doctor`, `version`; `check [scope]` and `check --json`.
- **Just talk**: the `capturing-sources` skill (web research, pages, videos via `yt-dlp`, papers,
  notes) and `.claude/rules/sources.md` (origin and date for every captured item).
- Setup proposes tools and skills (what is available, what would help, how to add it) from a
  new catalogue, asks about building, and sets `language` and `diagrams` (a mermaid diagram at the
  end of every round, if wanted).
- New starter profiles: **Study** and **Journal and watch**.
- SessionStart hook: a one-line greeting (`type /start`).
- `install.py new | upgrade` (cross-platform; upgrade never touches your content) and `install.sh`.
- Tests (`tests/`), CI on Linux, macOS and Windows, contribution guide, security policy.
- Example **Drone power board**: learning, research and a build, with three replayable acts.

### Changed
- `/start` shows the three spheres, what changed (ripple), proposals with their context size,
  tools, the live map and a reminder that the user can just talk.
- `/close` shows open ripples and builds affected, refreshes the live map and prints the receipt.
- `tacm.py check` also checks markdown files in `artifacts/` and `builds/`.
- Example players are Python (`scenarios/play.py`), so they run on Windows too.

### Compatible
- Spaces made with 1.0 keep working; `python3 install.py upgrade <space>` brings the framework
  files to 1.1. Hashes are unchanged: nothing is flagged by the upgrade itself.

## [1.0.0] — 2026-10-12

First public version: zones, knowledge map with typed relations and hashes, impact check,
profiles from four building blocks, sessions with `/start` and `/close`, save points, the
configurator, flows with HITL levels, and the Halden CI example.

[1.1.0]: https://github.com/Pretorek/TACM/releases/tag/v1.1.0
[1.0.0]: https://github.com/Pretorek/TACM/releases/tag/v1.0.0
