# TACM and other approaches

Many good tools give AI agents memory or a knowledge base. TACM's angle is different: it treats
knowledge like a build system treats code. Every file says what it stands on; a script knows,
at zero tokens, what a change makes stale, all the way down to what you built.

| | TACM | LLM-maintained wiki pattern | Memory layers for agents | Spec-driven kits |
|---|---|---|---|---|
| Storage | plain markdown in your folder | plain markdown | database or vector store | markdown specs |
| Who writes knowledge | the agent proposes, you accept each save | the LLM writes, you read | the agent, automatically | you and the agent |
| Dependencies between facts | typed (`based_on`, `implements`, `verifies`), with hashes | links between pages | entities and edges | spec → plan → tasks |
| Finding what is stale | script, deterministic, zero tokens | periodic LLM "lint" | model-driven updates | manual |
| Refuted and superseded states | first-class, they flag dependents | — | — | — |
| Reaches what you built | yes: artifacts and builds are checked | — | — | partly (tasks) |
| Context for a task | context pack from the graph, token budget | the LLM reads the index | retrieval | the spec |
| Session continuity | `/start`, `/close`, brief, receipt | log file | automatic | — |
| Visual state | live map coloured by truth state | Obsidian graph | — | — |
| Infrastructure | none (Python standard library) | none | services | none |

Some projects check whether a wiki page is older than its raw source by comparing file hashes;
that is a useful step. TACM goes further: typed relations between any files, states such as
`refuted`, streams, the ripple through the whole graph, and the same checks on builds.

TACM builds on two open ideas: [Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology)
(folder structure as orchestration) and [Open Knowledge Format](https://github.com/GoogleCloudPlatform/open-knowledge-format)
(knowledge as markdown with frontmatter, progressive disclosure, provenance).
