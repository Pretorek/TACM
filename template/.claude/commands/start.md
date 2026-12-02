---
description: Open a TACM session - the three spheres, what changed, what we do today
---

Open the session. Read only these files, nothing else:

1. `index.md` (space map, profile, language)
2. `sessions/_brief.md` (context of recent work)
3. `NOTES.md` (durable notes, section Active)
4. `work/plan.md` and `work/index.md`
5. `knowledge/index.md` (the map; do not open node files)
6. `capabilities/index.md`

Then run, as part of `/start` (no need to ask):
- `python3 capabilities/tools/tacm.py status`
- `python3 capabilities/tools/tacm.py check`; if it flags anything, also `tacm.py ripple`
- `python3 capabilities/tools/tacm.py drafts`
- `python3 capabilities/tools/tacm.py context "<proposal 1>"` for the first proposal
- `python3 capabilities/tools/tacm.py view` (refreshes the live map; silent)

If `index.md` has an empty `profile`, the space is not configured: say so in two lines (what
TACM is, that setup takes three questions) and propose `/tacm setup`. Stop there.

Show, in the user's language, short and scannable (translate the sphere names, keep paths):

```
📍 <space name> — <one line from the brief: where we are>
   ├ EXPLORE  <sources> · <active analyses> · <tasks in Now>
   ├ KNOW     <files in nodes> · ⚠️ <to review> · 📝 <drafts>
   └ BUILD    <artifacts> · <builds, 🔗 affected>

⚡ What changed            (only if check flagged something: the ripple tree, at most 8 lines)

Next:
1. <task from Now>                       📦 <N files, ~Xk tokens>
2. <task from Now or Next, or "continue work/<topic>">
3. <a review, a draft to mature, or a build step>
   (no plan yet → propose the first three steps for this space)

🧰 <tools in the registry, one line>      💡 <one tool that would help the next task, if any>
🗺️ Live map: space.html

💬 Just talk: ask, paste a link or a video, ask for research. I save what is worth keeping, always after your yes.
```

Leave out lines with nothing to say. Ask what we do. Do not start working before the user answers.
