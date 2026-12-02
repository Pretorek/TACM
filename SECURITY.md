# Security policy

TACM runs locally: markdown files, a standard-library Python script and Claude Code hooks.
It makes no network calls of its own. Two parts deserve care:

- **Hooks** (`.claude/hooks/*.py`) run on your machine at every tool call in a space. They read
  the tool payload from stdin and only write to `.tacm/` inside the space.
- **Spaces you did not create** (a cloned example, a colleague's space) come with their own
  `CLAUDE.md`, commands, skills and hooks. Read them before opening the space in Claude Code,
  as you would read a script before running it.

## Reporting a vulnerability

Please do not open a public issue. Use GitHub's private vulnerability reporting
(**Security → Report a vulnerability** on this repository). You will get an answer within
seven days. Include the version (`tacm.py version`), the steps and the impact.
