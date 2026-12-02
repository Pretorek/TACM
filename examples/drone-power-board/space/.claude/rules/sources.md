---
paths:
  - "sources/**"
---

# Sources

Material as received: never rewritten, never "improved". One file per item.

- Layout: `sources/<kind>/<YYYY-MM-DD>-<slug>.md`, kinds as the space needs
  (`web`, `video`, `papers`, `notes`, `data`, `interviews`…). Binary files (PDF, images,
  CSV) are kept as they are; a markdown file next to them may hold the extracted text.
- A captured page, video or note starts with frontmatter:

```yaml
---
type: Source
kind: video                          # web | video | paper | note | data | …
title: How MOSFETs fail in ESCs
origin: https://www.youtube.com/watch?v=…   # or "conversation with <role>", "own observation"
captured: 2026-10-11
by: claude-code/<model>              # who captured it
---
```

- Then the content: the transcript or the text, as received. If it was summarised because
  the original is too long, say so in the first line and keep the link.
- Personal or sensitive material: keep it here only if the user agreed; never send it out.
- A newer version is a new file with `supersedes: [old path]`.
- List each folder (or notable file) in `sources/index.md`.
