# Capabilities worth proposing

Contents
1. How to propose
2. Catalogue by kind of work
3. How to add things
4. Registering

---

## 1. How to propose

- Start from what is already available: your own tool list (built-in tools, MCP servers),
  the skills you can see, CLIs found with `command -v <name>`.
- Propose at most five things, each with one line of why. Mark ✅ available or ➕ to add.
- Never install during setup. A ➕ item goes to the preview, then to `work/plan.md` > Next.
- Everything stays optional: TACM works with Claude Code alone (web search, file reading,
  PDF reading and mermaid diagrams are enough to start).

## 2. Catalogue by kind of work

| Need | Usually available | Worth adding |
|---|---|---|
| Web research | Claude Code web search and web fetch | a crawler MCP or service for many pages at once |
| Videos and podcasts | — | `yt-dlp` (subtitles and transcripts of YouTube and others); a speech-to-text tool such as Whisper for audio without subtitles |
| Papers and PDFs | Claude Code reads PDF files | `pandoc` (convert documents to markdown) |
| Library and API docs | — | a documentation MCP (e.g. Context7) |
| Diagrams | mermaid in markdown (renders on GitHub, in Obsidian and VS Code) | a draw.io or Excalidraw skill for editable diagrams |
| Code and repositories | git | `gh` (GitHub CLI), a GitHub MCP |
| Notes and tasks | — | Notion, Jira, Linear or Microsoft 365 connectors (MCP) |
| Data | Python standard library | a space-specific script in `capabilities/tools/` |
| Logged-in websites | — | a browser automation extension (e.g. Claude in Chrome) |
| Viewing the space | `space.html` (live map), any markdown editor | Obsidian (setup preset available) |

Hints per kind of work:
- **Learning a subject**: web search, `yt-dlp` for lectures, diagrams `always`, an `exercises` node.
- **Research**: web search, PDF reading, `pandoc`, a documentation MCP for technical fields.
- **Watching a field (videos, markets, regulation)**: `yt-dlp`, web fetch, a `stream` node, a flow later.
- **Building software**: `gh`, a documentation MCP, a build in another repository.
- **Building hardware**: web search for datasheets, diagrams `always`, a build here (BOM, notes).
- **Personal journal or observation**: nothing extra; privacy first (nothing leaves the space).

## 3. How to add things

- **CLI tools**: macOS `brew install <name>`; Windows `winget install <name>` or `pip install <name>`
  for Python tools (`pip install yt-dlp`). Check with `command -v <name>`.
- **MCP servers**: `claude mcp add <name> …` as the server's README says; project-wide servers
  go to `.mcp.json` in the space. Describe each in `capabilities/connectors/<name>.md`
  (what it reads, what it may write, what must never leave the space).
- **Skills**: a folder with `SKILL.md` in `.claude/skills/` (this space) or `~/.claude/skills/`
  (all spaces). Plugins: `/plugin` in Claude Code.
- **Space tools**: a standard-library script in `capabilities/tools/`, registered with one line.

## 4. Registering

Every capability the space uses gets one line in `capabilities/index.md`:
`* [name](path) - what it does. When: <when to use it>.` The orchestrator reads only the
registry at `/start` and always asks before using anything in it.
