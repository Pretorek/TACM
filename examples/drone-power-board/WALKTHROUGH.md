# Walkthrough: learning power electronics by building a drone power board

*Set in autumn 2026, from the first video to rev B of the board.*

This is how TACM works, told as one project. Every `tacm.py` output below comes from the
files in this folder; replay any act with `scenarios/play.py`.

Contents
1. The person and the goal
2. Day 0: setup in three questions
3. Week 1: Explore, just by talking
4. Week 2: Know, and a build that follows it
5. Monday 2 November: `/start`
6. Act 1: the battery changes (chain, all the way to the build)
7. Act 2: the bench says no (verification)
8. Act 3: a new datasheet (stream and new versions)
9. `/close` and the receipt
10. What the method did, in one table

---

## 1. The person and the goal

A **hardware hobbyist**: solders well, owns a bench supply and a cheap thermal camera, has
never designed a power stage. The goal is two things at once:
- **learn** why ESCs burn, from first principles, not from forum folklore;
- **build** a 4-in-1 ESC with 5 V / 9 V regulators for a 5-inch freestyle quad.

Without a system, this kind of project lives in forty browser tabs, a notebook and a KiCad
folder. Three weeks later nobody remembers *why* the FET was chosen, and when the battery
changes, half the design silently stops being true.

## 2. Day 0: setup in three questions

```bash
python3 install.py new ~/spaces/drone
cd ~/spaces/drone && claude
```

> **You:** `/tacm setup`
>
> **Agent:** TACM keeps what you learn in this folder, connects it, and tells you when
> something stops being true. You just talk. Three questions:
> 1. What will you do here? (e.g. learn a subject and make a site · research and build a device · follow videos and keep what matters)
> 2. One-off or long-term?
> 3. Who are you here?
>
> **You:** 1. Learn power electronics and design my own 4-in-1 ESC for a 5-inch drone.
> 2. A few months. 3. Hardware hobbyist, new to power design.
>
> **Agent:** One more, because it changes the design most: will you build the board from
> this knowledge, and where will the design files live?
>
> **You:** Yes. Same folder is fine, it's just me.

Then the agent looks at what it can use (its own tools, the skills it sees, `command -v yt-dlp gh pandoc`):

```
Space: Drone power board · language: en · profile: Research + Product [chain, stream, verification]

Explore  sources/ video · papers · web · notes
Know     nodes:
           concepts       switching, losses, heat, ratings        ← sources                         early
           decisions      battery, frame, approach               ← sources, concepts               early
           requirements   currents, voltages, size, weight       ← concepts, decisions             matured
           components     chosen parts and design claims         ← sources, concepts, decisions,
                                                                     requirements                    matured
           observations   bench sessions, one file each          ← sources                         early
           tests          claims tested on the bench             ← requirements, components,
                                                                     observations                    matured
           learnings      what the bench keeps telling us        ← observations, tests             matured
Build    builds/power-board/ (here)

Tools    ✅ web search · ✅ PDF reading · ✅ mermaid diagrams
         ➕ yt-dlp (video transcripts): brew install yt-dlp
Diagrams after every round: yes (good for learning)
First plan  Now: what ESC ratings mean · battery and frame · Next: power budget
Obsidian: no
[Accept] [Change]
```

**Why these choices.** `chain` because concepts → requirements → parts → board; `stream`
because bench sessions accumulate and learnings are a synthesis of them; `verification`
because "one FET pair is enough" is a claim until the bench says so. Scaffolding nodes
(`concepts`, `decisions`, `observations`) take drafts early; judgement nodes wait.

You accept. The agent builds the space, writes [GUIDE.md](space/GUIDE.md) and the live map,
and runs `tacm.py doctor`: healthy.

## 3. Week 1: Explore, just by talking

There is no special syntax. You talk.

> **You:** https://www.youtube.com/watch?v=EXAMPLE0001 — this guy explains why ESC FETs cook. Keep it.
>
> **Agent:** *(capturing-sources skill, yt-dlp)* Saved the transcript to
> `sources/video/2026-10-06-esc-teardown-mosfet-heat.md` (with origin and date).
> What it says, in short: heat comes from conduction loss I²·R and switching loss per
> transition; the PCB copper is the heatsink; his board reached 120 °C at 30 A without
> airflow, 85 °C with a fan. New compared with what we know: the airflow numbers. Nothing
> contradicts our knowledge. Want to think it through as a round?

Rounds live in `work/mosfet-heat/`, and because the space says `diagrams: always`, each ends
with a diagram. Round v2 ("first principles") ends like this:

```mermaid
flowchart LR
  I[current 35 A] --> P[loss per FET 2.6 W]
  R[R DS on hot 1.7 mΩ] --> P
  P --> dT[temperature rise]
  Rth[thermal resistance] --> dT
  Cu[copper and vias] --> Rth
  Air[airflow] --> Rth
  dT --> Tj{T j ≤ 110 °C?}
```

When something is understood, the agent proposes a save point. One list, one question:

```
💾 Save point — where MOSFET heat comes from
  sources/video/2026-10-06-esc-teardown-mosfet-heat.md       ← new: teardown transcript
  sources/papers/2026-10-09-app-note-thermal-design.md       ← new: app note summary
  knowledge/concepts/switching-and-conduction-losses.md      ← new: losses, with a worked number
  work/mosfet-heat/v2.md                                     ← new round: first principles
Save? [Yes] [Change] [Not now]
```

After "yes" the agent writes the files, **stamps** the links (each knowledge file records
a hash of what it stood on), runs `tacm.py check` (0 tokens) and refreshes `space.html`.

## 4. Week 2: Know, and a build that follows it

By 12 October the space knows the power budget (35 A continuous per motor on 4S), the FET
(`NX40R11`, 40 V, 1.1 mΩ) and one risky idea, saved as a **claim**:
[`claim-one-pair-per-phase.md`](space/knowledge/components/claim-one-pair-per-phase.md),
"one FET pair per phase carries 35 A without a heatsink". A test is designed to prove or
refute it ([TEST-01](space/knowledge/tests/TEST-01-thermal-continuous.md)).

Then the build starts:

> **You:** `/tacm build`
>
> **Agent:** *(building-from-knowledge skill)* What are we building and where?
> → "the board, here".
>
> ```
> 🔨 Build: power-board — 4-in-1 ESC + 5 V / 9 V power board for a 5-inch quad
>    location   here (builds/power-board/)
>    follows    requirements/power-budget · requirements/size-weight · decisions/battery-4s ·
>               components/mosfets · components/claim-one-pair-per-phase · components/bec-regulators
>               (6 files, 0 drafts; 1 claim not yet tested ← risk)
>    parts      BOM, layout and thermal notes, KiCad project
> [Accept] [Change]
> ```

[`BUILD.md`](space/builds/power-board/BUILD.md) now says exactly which knowledge the board
follows, stamped like any knowledge file. The BOM and the design notes carry their own
`based_on`. From here on, **the board cannot silently drift from what we know**.

## 5. Monday 2 November: `/start`

`/start` reads seven small files (maps, brief, notes, plan, registry), runs the script and
shows the session. It does not open a single concept or component:

```
📍 Drone power board — rev A ordered (arrives 6 Nov); TEST-01 on 8 Nov decides rev B
   ├ EXPLORE  7 sources · 1 analysis active · 2 tasks in Now
   ├ KNOW     14 files in 7 nodes
   └ BUILD    1 artifact · builds: power-board

Next:
1. Watch the saved 6S vs 4S video: does it change anything?     📦 6 files, ~1.5k tokens
2. Prepare TEST-01 on the prototype (8 Nov)                     📦 10 files, ~2.4k tokens
3. Bus capacitor: ripple at 35 A

🧰 web search · yt-dlp · tacm.py      💡 —
🗺️ Live map: space.html

💬 Just talk: ask, paste a link or a video, ask for research. I save what is worth keeping, always after your yes.
```

The 📦 numbers are **context packs**: before a task, `tacm.py context` scores the knowledge
against the task and adds what the matches stand on, within a token budget:

```
📦 Context pack: "does a 6S battery change our MOSFET choice"
   6 file(s) · ~1.5k tokens · 36% of knowledge (~4.0k)
   - knowledge/decisions/2026-10-03-battery-4s.md  (match, ~208)
   - knowledge/concepts/esc-basics.md  (match, ~287)
   - knowledge/components/mosfets.md  (match, ~274)
   - knowledge/concepts/switching-and-conduction-losses.md  (match, ~253)
   - knowledge/decisions/2026-10-03-frame-30x30.md  (match, ~183)
   - knowledge/requirements/power-budget.md  (mosfets.md stands on it, ~251)
```

In a small space this is a third of it; in a space of five hundred files it is still six files.

## 6. Act 1: the battery changes (chain, all the way to the build)

> **You:** 1.
>
> **Agent:** *(transcript of the video)* For the same punch-out the 6S build draws ~24 A
> instead of ~35 A, so FET heat drops to ~0.45×. But braking spikes reach 34 V: too close
> for 40 V FETs. This touches the battery decision. Make a decision?
>
> **You:** Yes. 6S. New packs are cheaper than a burnt board.

The new decision is saved with `supersedes: [knowledge/decisions/2026-10-03-battery-4s.md]`.
The old decision stays as a record. Then, zero tokens:

```
TACM check: 3 file link(s) to review

## Needs review: upstream has a newer version (3)
- knowledge/components/mosfets.md --based_on--> knowledge/decisions/2026-10-03-battery-4s.md  (newer: knowledge/decisions/2026-11-02-battery-6s.md)
- knowledge/requirements/power-budget.md --based_on--> knowledge/decisions/2026-10-03-battery-4s.md  (newer: knowledge/decisions/2026-11-02-battery-6s.md)
- builds/power-board/BUILD.md --based_on--> knowledge/decisions/2026-10-03-battery-4s.md  (newer: knowledge/decisions/2026-11-02-battery-6s.md)
```

And the ripple, which shows how far the change can travel:

```
✎ knowledge/decisions/2026-10-03-battery-4s.md  (has a newer version)
 ├─ 🔴 knowledge/components/mosfets.md  (based_on)
 │  ├─ ⚪ knowledge/components/claim-one-pair-per-phase.md  (based_on)
 │  │  ├─ ⚪ knowledge/tests/TEST-01-thermal-continuous.md  (verifies)
 │  │  └─ ⚪ builds/power-board/design-notes.md  (based_on)
 │  ├─ ⚪ artifacts/design-summary.md  (based_on)
 │  └─ ⚪ builds/power-board/bom.md  (based_on)
 ├─ 🔴 knowledge/requirements/power-budget.md  (based_on)
 │  └─ ⚪ knowledge/components/bec-regulators.md  (based_on)
 └─ 🔴 builds/power-board/BUILD.md  (based_on)

🔴 review now · ⚪ follows if the parent changes after its review
```

![Act 1 on the live map, ripple mode](../../assets/ripple.png)

The agent reviews one 🔴 at a time and proposes concrete edits: the power budget moves to
25.2 V max and 24 A continuous; the FET becomes `NX60R16` (60 V, 1.6 mΩ); because those two
changed, their ⚪ children come up next (regulators now need 42 V input, the claim and
TEST-01 move to 24 A, the BOM gets a TVS diode). Everything is approved in one save point and
stamped. Check: **0 to review**.

Replay: `python3 scenarios/play.py 1` · after review: `python3 scenarios/play.py 1 --resolved`

## 7. Act 2: the bench says no (verification)

8 November, rev A on the thrust stand. TEST-01 said in advance what would refute the claim:
case above 100 °C with airflow. It reaches 108 °C with the fan, 131 °C without; under the
microscope, half the thermal vias are covered by solder mask.

```
💾 Save point — TEST-01 result
  knowledge/tests/TEST-01-thermal-continuous.md          ← result: refuted (108 °C / 131 °C)
  knowledge/components/claim-one-pair-per-phase.md       ← status: refuted (kept)
Save? [Yes] [Change] [Not now]
```

```
TACM check: 3 file link(s) to review

## Needs review: upstream refuted (3)
- artifacts/design-summary.md --based_on--> knowledge/components/claim-one-pair-per-phase.md  (refuted)
- builds/power-board/BUILD.md --based_on--> knowledge/components/claim-one-pair-per-phase.md  (refuted)
- builds/power-board/design-notes.md --based_on--> knowledge/components/claim-one-pair-per-phase.md  (refuted)
```

The board and the one-page summary you were about to post on the forum light up, because
they stood on a claim that turned out false. The agent proposes a new claim (two FETs per
position, as a **draft**, because it is not tested yet), TEST-02, and rev B of the BOM and
design notes. The refuted claim **stays** in knowledge: knowing what does *not* work is what
stops rev C from repeating it. Check: **0 to review**.

Replay: `python3 scenarios/play.py 2` · after review: `python3 scenarios/play.py 2 --resolved`

## 8. Act 3: a new datasheet (stream and new versions)

Two things arrive in one week:
- the manufacturer publishes **datasheet rev C** of the 60 V FET: R(DS)on max goes from 1.6 to
  1.8 mΩ. It is captured as a new source with `supersedes:` the rev B summary;
- two more bench sessions (PWM 48 vs 24 kHz, opening the tented vias) are saved as observations.

```
TACM check: 2 file link(s) to review

## Needs review: upstream changed (1)
- knowledge/learnings/thermal.md --based_on--> knowledge/observations/  (stream: 2 newer file(s))

## Needs review: upstream has a newer version (1)
- knowledge/components/mosfets.md --based_on--> sources/papers/2026-11-02-nx60r16-datasheet-rev-b.md  (newer: sources/papers/2026-11-20-nx60r16-datasheet-rev-c.md)
```

Nobody has to remember that the learnings were written before the last two bench sessions,
or that the FET was chosen from an older datasheet. The agent rewrites the learnings from
four sessions ("on 6S, switching loss is a big share"; "tented vias cost ~9 °C"), updates the
FET numbers and recalculates the two-FET claim. Check: **0 to review**.

Replay: `python3 scenarios/play.py 3` · after review: `python3 scenarios/play.py 3 --resolved`

## 9. `/close` and the receipt

```
💾 Nothing left unsaved.
⚡ Check: 0 to review.
📝 Session note: sessions/2026-11-02.md (Done / Changed / Decisions / Next)
⏭ What's for tomorrow? → "order rev A parts for 6S; prepare TEST-01 at 24 A"
📌 Durable note? → "Every claim gets a bench test with a refute-if written before the test." [Yes]

🧾 Session receipt
   Read    14 file(s) · ~3.6k tokens · 43% of the space (~8.4k)
   Wrote   knowledge 7 │ work 1 │ sources 2 │ artifacts 1 │ builds 3 │ sessions 1
   Graph   ⚠️ 0 to review · 📝 0 draft(s) · 15 knowledge file(s)
   Detection by script: 0 tokens.

First thing next time: order rev A parts for 6S.
```

The receipt is counted by a hook from what the session actually read and wrote, not by
the model. The brief for next time is rebuilt in the background.

## 10. What the method did, in one table

| Without a system | In this space |
|---|---|
| Forty tabs, a notebook, a KiCad folder | Every video, datasheet and bench note in `sources/`, with origin and date |
| "Why did I pick this FET?" | `mosfets.md` says what it stands on: the budget, the decision, the datasheet |
| The battery changes; half the design silently goes stale | Act 1: 3 files flagged at once, the board included, and the ripple shows the rest |
| A failed test disappears into a notebook | Act 2: the claim stays as refuted and flags the board and the summary |
| "Was this written before or after the last bench session?" | Act 3: "stream: 2 newer files" |
| Every session starts with re-reading | `/start` reads seven small files; a task gets a context pack of a few files |
| The design drifts from the reasoning | `BUILD.md` follows knowledge; `check builds/power-board` says when it does not |

**Try it yourself:** `cp -R space ~/drone && cd ~/drone && claude`, then `/start`.
