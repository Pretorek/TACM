---
name: capturing-sources
description: This skill brings outside material into a TACM space - web research, web pages, YouTube and other videos, podcasts, papers, PDFs and the user's own notes - saving it to sources/ as received with origin and date, then proposing what is worth keeping as knowledge. Use it when the user shares a link or a file, asks to research or look something up, or says "save this", "remember this video", "what does this say".
---

# Capturing sources

The user just talks; you make sure what they bring in is kept, traceable and useful.
Rules for the files: `.claude/rules/sources.md`.

## Steps

Copy into your reply when capturing more than one item:

```
- [ ] 1. Get the material
- [ ] 2. Save it to sources/ (as received, with frontmatter)
- [ ] 3. Tell what it says (short, with the point that matters for this space)
- [ ] 4. Propose: knowledge / plan / nothing
```

### 1. Get the material

| What | How |
|---|---|
| A question to research | web search (several queries in one go), then fetch the 2–5 best pages; prefer primary sources |
| A web page | web fetch; for many pages or pages that block fetching, a crawler tool if the registry has one |
| A video (YouTube and others) | `yt-dlp` if available: `yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs "en.*,pl.*" --sub-format vtt -o "<tmp>/%(id)s" <url>`, then strip timestamps; also keep title, channel, date (`yt-dlp --print "%(title)s|%(channel)s|%(upload_date)s" <url>`) |
| A video without `yt-dlp` | say that `yt-dlp` gives transcripts (`brew install yt-dlp` / `pip install yt-dlp`); meanwhile capture the page description, or ask the user for the key points |
| A PDF or document | read it; long documents: keep the file in `sources/papers/` and extract the parts that matter, saying which pages |
| The user's own words | a note in `sources/notes/`, quoted as they said it |

Never invent content you could not read. If fetching failed, say so and keep only the link.

### 2. Save it

`sources/<kind>/<YYYY-MM-DD>-<slug>.md` with the frontmatter from `rules/sources.md`
(`type: Source`, `kind`, `title`, `origin`, `captured`, `by`). Body: the text or transcript as
received; for very long material, the relevant parts with a note saying what was left out.
Several results of one research question: one file per source plus, if useful, a
`work/<topic>/` round that compares them.

Saving a source is light: include it in the next save point list, or, when the user asked
explicitly ("save this video"), save it and say where.

### 3. Tell what it says

Three to six lines: the claim, the evidence, what is new compared with `knowledge/` (use
`tacm.py context "<topic>"` to see what we already know), and any contradiction with a
stable knowledge file.

### 4. Propose

- Settled and useful → a knowledge file `based_on` the source (save point).
- Contradicts knowledge → propose a review of that file; if the source is a newer version of
  an older one, the new file `supersedes` it.
- Needs more thought → a round in `work/<topic>/`.
- Worth a follow-up → a line in `work/plan.md`.
- Not useful → say so; keep the source only if the user wants it.

## Check

- [ ] Every captured file has `origin` and `captured`.
- [ ] Nothing in the body was added by you (summaries are marked as summaries).
- [ ] Personal or sensitive material stays in the space; nothing was sent out.
