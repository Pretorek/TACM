# Save points

A save point happens when something was decided, something was produced, material was
brought in, or the topic changes. Do not wait for `/close`.

## Sort each item with one test

| Question | Zone |
|---|---|
| Someone else's material (a page, a video, a paper, an export)? | `sources/` |
| Still changing, in progress? | `work/<topic>/` |
| Settled truth about the subject that will stay? | `knowledge/<node>/` |
| Something to hand over or show (a document, a page, a diagram)? | `artifacts/` |
| Part of something we build? | `builds/<name>/` |
| Something to do later? | `work/plan.md` |
| No longer valid? | `archive/` (mirror the path, fix links to it, note it in the session) |

For `knowledge/`, check the node's `Save` column in `knowledge/index.md`:
`early` → save now as `status: draft`; `matured` → propose only after the topic was grilled
(a grilled but unconfirmed claim may still be saved there as `status: draft`).

## Ask once, as a list

```
💾 Save point — <topic>
  sources/web/2026-10-11-<slug>.md   ← new: <what>
  knowledge/<node>/<file>.md         ← new: <what> (based on: <files>)
  work/<topic>/v2.md                 ← updated: <what>
  work/plan.md                       ← done: <task>
Save? [Yes] [Change] [Not now]
```

After "yes":
1. Write the files and update the affected `index.md` files.
2. Stamp the links of new or reviewed files: `tacm.py stamp <files>`.
3. Run `tacm.py check`. If it flags anything, show `tacm.py ripple` and offer to review.
4. Run `tacm.py view` (refreshes `space.html`, silent).
5. Propose the next task from the plan.

Writing outside the space (Jira, Notion, email, tickets) is always a separate question.
