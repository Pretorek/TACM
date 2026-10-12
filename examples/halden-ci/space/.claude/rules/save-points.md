# Save points

A save point happens when something was decided, something was produced, or the topic
changes. Do not wait for `/close`.

## Sort each item with one test

| Question | Zone |
|---|---|
| Someone else's material we work on? | `sources/` |
| Still changing, in progress? | `work/<topic>/` |
| Settled truth about the subject that will stay? | `knowledge/<node>/` |
| Something to hand over or show? | `artifacts/` |
| Something to do later? | `work/plan.md` |
| No longer valid? | `archive/` (mirror the path, fix links to it, note it in the session) |

For `knowledge/`, check the node's `Save` column in `knowledge/index.md`:
`early` → save now as `status: draft`; `matured` → propose only after the topic was grilled
(a grilled but unconfirmed claim may still be saved there as `status: draft`).

## Ask once, as a list

```
💾 Save point — <topic>
  knowledge/<node>/<file>.md     ← new: <what>
  work/<topic>/v2.md             ← updated: <what>
  work/plan.md                   ← done: <task>
Save? [Yes] [Change] [Not now]
```

After "yes": write files, update the affected `index.md` files, stamp links of new or
reviewed knowledge files (`tacm.py stamp <files>`), run `tacm.py check`, then propose
the next task from the plan.

Writing outside the space (Jira, Notion, email, tickets) is always a separate question.
