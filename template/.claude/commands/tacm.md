---
description: Shape this TACM space - setup, change, flow or build
argument-hint: setup | change | flow | build
---

Use the `shaping-tacm-spaces` skill in mode: $ARGUMENTS

- `setup` - first configuration (three questions, tools, one preview, GUIDE.md)
- `change` - reshape nodes, map, profile, tools or capabilities
- `flow` - design a repeatable multi-stage flow
- `build` - start a build on this knowledge (`building-from-knowledge` skill): here in
  `builds/<name>/` or in another repository

No argument: read `index.md`. Empty `profile` → `setup`; otherwise ask which mode.
