# Getting started

Contents
1. Requirements
2. Install a space
3. Your first session
4. Every day after that
5. Upgrade
6. Windows notes
7. Troubleshooting

---

## 1. Requirements

- [Claude Code](https://claude.com/claude-code): terminal, desktop app (macOS, Windows) or IDE extension.
- Python 3.9 or newer, standard library only. Check: `python3 --version`.
- Optional: git (history of your space), Obsidian (another way to browse it), `yt-dlp`
  (video transcripts). Setup tells you what else would help your kind of work.

## 2. Install a space

A space is a folder. Make one per topic: a subject you study, a project, a watch, a journal.

**One line** (macOS, Linux, WSL, Git Bash):

```bash
curl -fsSL https://raw.githubusercontent.com/Pretorek/TACM/main/install.sh | bash -s -- ~/spaces/my-space
```

**From a clone** (any OS):

```bash
git clone https://github.com/Pretorek/TACM.git
python3 TACM/install.py new ~/spaces/my-space --git
```

The installer copies `template/` into the new folder and, with `--git`, runs `git init`. It
refuses a folder that is not empty.

## 3. Your first session

```bash
cd ~/spaces/my-space
claude
```

Claude Code greets you with one line: *this space is not configured yet · type /tacm setup*.
Trust the folder when asked (the status line and hooks need it).

```
/tacm setup
```

1. **Three questions** (plus at most one): what you will do here, for how long, who you are.
2. **Tools.** The agent lists what it can already use (web search, PDF reading, diagrams…) and
   proposes at most five things that would help, each with how to add it. You decide.
3. **One preview**: the knowledge nodes in your words, the map, sources, a build (or none),
   diagrams after every round (or on request), the first plan. `[Accept] [Change]`.
4. The space is built, with `GUIDE.md` in your language and a live map in `space.html`.

## 4. Every day after that

```
/start   →   just talk   →   💾 save points   →   /close
```

- `/start` shows the three spheres, what changed since last time, what is next (with how much
  context each task needs) and your tools.
- **Just talk.** Ask questions, paste links and videos, ask for research, think aloud. The agent
  keeps material in `sources/`, thinks in rounds in `work/`, and proposes what to keep.
- **Save points.** One list, one question: `[Yes] [Change] [Not now]`. Nothing becomes knowledge
  without your yes.
- `/close` saves what is left, writes the session note, asks what is next and prints a receipt.

Open `space.html` at any time to see the whole space. The status line at the bottom of the
terminal keeps the spheres in view.

## 5. Upgrade

```bash
cd TACM && git pull
python3 install.py upgrade ~/spaces/my-space --dry-run   # see what would change
python3 install.py upgrade ~/spaces/my-space
```

Upgrade replaces only framework files (commands, rules, hooks, TACM's skills, `tacm.py`) and
merges settings. Your `sources/`, `work/`, `knowledge/`, `artifacts/`, `builds/`, `sessions/`,
`NOTES.md`, `GUIDE.md`, your own skills, tools and flows are never touched. The block of
`CLAUDE.md` that describes your space is kept.

## 6. Windows notes

- Claude Code on Windows runs hooks and the status line through a shell; they call `python3`.
  If `python3 --version` does not work in that shell, install Python from python.org with
  "Add to PATH", or replace `python3` with `python` (or `py`) in `.claude/settings.json`.
- Use the "from a clone" install. Everything else is the same.

## 7. Troubleshooting

| Symptom | Fix |
|---|---|
| No status line | Trust the folder; check `python3` works in your shell; your own status line in user settings is overridden by the space's (remove `statusLine` from `.claude/settings.json` to keep yours). |
| `/start` says "not configured" | Run `/tacm setup`. |
| Something looks inconsistent | `python3 capabilities/tools/tacm.py doctor` |
| You moved files by hand | `tacm.py check` lists broken links; ask the agent to fix them. |
| The live map is old | `python3 capabilities/tools/tacm.py view --open` |
