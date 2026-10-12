---
description: Open a TACM session - state, proposals, what we do today
---

Open the session. Read only these files, nothing else:

1. `index.md` (space map and profile)
2. `sessions/_brief.md` (context of recent work)
3. `NOTES.md` (durable notes, section Active)
4. `work/plan.md` and `work/index.md`
5. `knowledge/index.md` (the map; do not open node files)
6. `capabilities/index.md`

Then run `python3 capabilities/tools/tacm.py check` and `python3 capabilities/tools/tacm.py drafts`
(these two are part of `/start`, no need to ask).

If `index.md` has an empty `profile`, the space is not configured: say so and propose `/tacm setup`.

Show, in the user's language, short and scannable:

```
📍 <space name> — <one line: where we are, from the brief>
⚠️ <N> files to review            (only if check found any)
📝 <N> drafts waiting             (only if any)
⏳ <N> flow runs to review        (only if the plan has such entries)

Proposals:
1. <task from Now>
2. <task from Now or Next>
3. <continue analysis X in work/...>

Guide: GUIDE.md
```

Ask what we do. Do not start working before the user answers.
