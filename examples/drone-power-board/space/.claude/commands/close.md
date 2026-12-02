---
description: Close a TACM session - save what is left, session note, plan, receipt
---

Close the session in this order:

1. **Leftovers.** Anything decided, produced or brought in during this session that was
   not saved yet? If yes, run one save point (`.claude/rules/save-points.md`) and ask once.
2. **Ripple.** Run `python3 capabilities/tools/tacm.py check`. If it flags files, show
   `tacm.py ripple` and ask: review now, or leave them for next time (set `status: review`).
   If a build is flagged, say which build and what changed under it.
3. **Drafts.** Run `python3 capabilities/tools/tacm.py drafts`. A draft older than about
   two weeks: ask whether to mature it, keep it, or archive it.
4. **Session note.** Write `sessions/YYYY-MM-DD.md` (add `-2`, `-3` if it exists) with four
   sections: Done / Changed (file paths) / Decisions / Next. Facts only, no prose.
5. **Tomorrow.** Ask "what's for tomorrow?" and update `work/plan.md` (Now / Next / Later).
6. **Durable note.** Ask whether anything from today should be remembered for good
   (a preference, a constraint, a lesson). Append to `NOTES.md` > Active only on "yes".
7. **Map and receipt.** Run `tacm.py view` (silent) and `tacm.py receipt`; show the receipt
   as it is printed.
8. **Brief.** Start the `brief-writer` agent in the background to rebuild `sessions/_brief.md`.
   Do not wait for it.

End with one line: what is first on the plan for next time.
