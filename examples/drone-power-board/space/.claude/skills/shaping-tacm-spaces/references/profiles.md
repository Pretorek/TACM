# Profiles: starter maps

Contents
1. How to use this catalogue
2. Product
3. Portfolio
4. Observation
5. Handbook
6. Research
7. Tech / IT analysis
8. Full-stack tester
9. Code + LLM flow
10. Study
11. Journal and watch
12. Composing a new profile

---

## 1. How to use this catalogue

Every space has the same folders; a profile only shapes the nodes inside `knowledge/`.
Each profile is a starting point, not a mould. Rename nodes to the user's vocabulary,
drop what they will not use, add what their work needs. Keep a space to roughly 4–9
nodes at the start; it can grow through `/tacm change`.

Row format: `node` — purpose · reads from · save.

Replication: the map's `Node` column always holds bare names (`domain`, `processes`); the
replication lives only in the folder layout — `knowledge/shared/<node>/` for nodes shared by
all objects, `knowledge/<object>/<node>/` for the same nodes per application, client or site.
Below, *(shared)* and *(per app)* say where a node lives.

## 2. Product — `[chain, verification]`

Building one application or service.

- `domain` — glossary, rules, stakeholders · sources · early
- `processes` — how work flows today and tomorrow · domain · matured
- `requirements` — epics, stories, NFRs · processes, domain · matured
- `design` — architecture, data model, integrations · requirements · matured
- `tests` — test cases and acceptance · requirements · matured
- `decisions` — decision records · domain · early

## 3. Portfolio — `[chain, replication]`

A systems analyst with many applications for one client.

- `domain` *(shared)* — client glossary, regulations · sources · early
- `standards` *(shared)* — coding, diagram, documentation conventions · sources · early
- `processes` *(per app)* · domain · matured
- `requirements` *(per app)* · processes · matured
- `design` *(per app)* · requirements, standards · matured
- `roadmap` — what is planned across apps · domain · early

## 4. Observation — `[stream]`

Competitive intelligence, market watch, regulatory watch.

- `markets` — segments and who plays in them · sources · early
- `competitors` — profiles: who they are, what they sell, for how much · markets · matured
- `signals` — dated observations, one file each · sources · early
- `trends` — synthesis over signals (links to the `signals/` folder) · signals · matured
- `decisions` — our decisions following from this knowledge · trends, competitors · early

`markets` and `decisions` take drafts early because they help shape everything else;
`competitors` is target knowledge, fed by analyses over time.

## 5. Handbook — `[stream, verification]`

A living convention: best practices for local LLM coding, an analysis method for stocks.

- `observations` — field notes · sources · early
- `principles` — rules of the convention · observations · matured
- `patterns` — concrete recipes · principles · matured
- `experiments` — tried, with result (`verifies` a principle or pattern) · principles, patterns · early

## 6. Research — `[chain, verification]`

Scientific or conceptual research.

- `literature` — notes on papers, one per source · sources · early
- `concepts` — definitions and models · literature · matured
- `hypotheses` · concepts, literature · early
- `methods` — how we test · hypotheses · matured
- `findings` — results (`verifies` hypotheses; `refuted` propagates) · methods, hypotheses · matured

## 7. Tech / IT analysis — `[chain, replication]`

Analysing systems, technologies, integrations across several products.

- `landscape` *(shared)* — systems and how they connect · sources · early
- `data-model` *(per system)* — tables, entities, relations · sources · matured
- `interfaces` *(per system)* — APIs, files, queues · data-model · matured
- `behaviour` *(per system)* — business rules found in code or data · data-model · matured
- `assessments` — conclusions, risks, options · landscape · matured

## 8. Full-stack tester — `[chain, replication, verification]`

Requirement → test case → defect, across applications.

- `test-strategy` *(shared)* — levels, tools, environments · sources · early
- `requirements` *(per app)* — what must hold · sources · matured
- `test-cases` *(per app)* — `verifies` requirements · requirements · matured
- `defects` *(per app)* — `verifies` test cases, with status · test-cases · early
- `automation` *(per app)* — what is automated and where · test-cases · matured

## 9. Code + LLM flow — `[chain, stream, verification]`

Spec → code → runs and evaluations of an LLM pipeline.

- `specs` — what the system must do · sources · matured
- `prompts` — prompt and context conventions · specs · matured
- `evals` — evaluation sets and criteria (`verifies` specs) · specs · matured
- `runs` — dated run notes · evals · early
- `learnings` — synthesis over runs (links to `runs/`) · runs · matured

## 10. Study — `[chain, verification]`

Learning a subject: a student, a self-learner, someone moving into a new field. Often ends
in a build (a revision site, notes for others, a course).

- `concepts` — definitions, models, rules, one per file · sources · early
- `methods` — how problems of this kind are solved · concepts · matured
- `exercises` — tasks with worked answers (`based_on` concepts and methods) · concepts, methods · early
- `mistakes` — what went wrong and why (`verifies` an understanding; `refuted` when it was wrong) · exercises · early
- `summaries` — the subject in my own words, per topic · concepts, methods · matured

## 11. Journal and watch — `[stream]`

Observing something over time: a child's development, one's health or training, a YouTube
channel or a field. Usually no build; the user asks the space for advice and patterns.

- `observations` — dated entries, one file each · sources · early
- `patterns` — synthesis over observations (links to the `observations/` folder) · observations · matured
- `advice` — what to try, with where it came from (`based_on` patterns or sources) · patterns · matured
- `decisions` — what we decided to do and why · patterns, advice · early

Privacy first: personal material stays in the space; no connector writes it anywhere.

## 12. Composing a new profile

When no profile fits, ask how knowledge lives, in plain words:
- Does one thing derive from another down a line? → `chain`
- Is the same structure repeated per application, client, market? → `replication`
- Do facts keep arriving, with summaries made from them? → `stream`
- Are claims tested and can they be proven wrong? → `verification`

Combine the blocks, design nodes, and append the new profile to this file with a
one-line example, so the catalogue grows with practice.
