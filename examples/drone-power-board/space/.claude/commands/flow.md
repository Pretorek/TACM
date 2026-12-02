---
description: Run a TACM flow or show the state of its last run
argument-hint: run <name> | status [<name>]
---

Arguments: $ARGUMENTS

**`run <name>`**
1. Read `capabilities/flows/<name>/FLOW.md`. Confirm with the user once, listing its
   declared permissions (approved at flow creation; anything outside them = stop and ask).
2. Create `work/flows/<name>/runs/<YYYY-MM-DD>/`. If `hitl: auto`, create the empty file
   `work/flows/.auto-run` (the hook then blocks writes to `knowledge/`).
3. Run the stages in order. For each stage read only its `stages/NN_x/CONTEXT.md` and the
   inputs it lists; write outputs to `runs/<date>/NN_x/output/`.
4. Stop at gates as `hitl` says (`every`, `gates: [..]`, `final`, `auto` = none).
5. Last stage is always `handoff`: write `runs/<date>/handoff.md` with save proposals in
   save-point form. Remove `work/flows/.auto-run`. In `auto` mode add to `work/plan.md` > Now:
   `⏳ review run <name> <date>`; otherwise present the save point. After the answer, append
   `Reviewed: <answer> · <who> · <YYYY-MM-DD HH:MM>` as the last line of `handoff.md`.

**`status [<name>]`**
Draw the last run of each flow (or of `<name>`): one line per stage, `done` when its
`output/` has files, `pending` otherwise, plus whether `handoff.md` is reviewed (its last line starts with `Reviewed:`).
