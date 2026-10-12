---
description: Close a TACM session - session note, plan for tomorrow, brief
---

Close the session in this order:

1. **Leftovers.** Anything decided or produced in this session that was not saved yet?
   If yes, run one save point (`.claude/rules/save-points.md`) and ask once.
2. **Drafts.** Run `python3 capabilities/tools/tacm.py drafts`. If a draft is older than
   about two weeks, ask whether to mature it, keep it, or archive it.
3. **Session note.** Write `sessions/YYYY-MM-DD.md` (add `-2`, `-3` if it exists) with four
   sections: Done / Changed (file paths) / Decisions / Next. Facts only, no prose.
4. **Tomorrow.** Ask "what's for tomorrow?" and update `work/plan.md` (Now / Next / Later).
5. **Durable note.** Ask whether anything from today should be remembered for good
   (a preference, a constraint, a lesson). Append to `NOTES.md` > Active only on "yes",
   one dated line.
6. **Brief.** Start the `brief-writer` agent in the background to rebuild `sessions/_brief.md`.
   Do not wait for it.

End with one line: what is first on the plan for next time.
