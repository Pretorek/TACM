# Contributing to TACM

Thank you for helping. TACM is small on purpose: plain files, one map, one standard-library
script, and a human who decides. Contributions that keep it that way are very welcome.

## Ways to help

- **Use it and tell us** where it was unclear or slow: open an issue with what you did and what you expected.
- **Share a profile.** A combination of blocks and nodes that fits a kind of work (law firm,
  lab notebook, language learning…). Add it to `profiles.md` with a one-line example.
- **Fix or improve** `tacm.py`, the commands, rules or skills.
- **Examples and translations** of the guide template.

## Ground rules

1. **Standard library only**, Python 3.9+. No dependencies, no network calls in `tacm.py`.
2. **Detection is a script, judgement is the model, decisions are the human's.** Do not move
   judgement into the script or decisions into the model.
3. **The user's content is sacred.** `install.py upgrade` must never touch `sources/`, `work/`,
   `knowledge/`, `artifacts/`, `builds/`, `sessions/`, `NOTES.md` or `GUIDE.md`.
4. **Hash stability.** Changing what `body_hash` or `target_hash` covers flags every space in
   the world. It needs a major version and a migration note.
5. **Skills follow the authoring guide**: `SKILL.md` under 500 lines, references one level
   deep, a table of contents on files over 100 lines, descriptions in the third person.

## Development

```bash
git clone https://github.com/Pretorek/TACM.git && cd TACM
python3 -m unittest discover -s tests -v          # all tests
python3 examples/drone-power-board/scenarios/play.py 1   # replay an act
```

The framework lives in `template/`. After changing it, bring the examples along:

```bash
python3 install.py upgrade examples/drone-power-board/space
python3 install.py upgrade examples/halden-ci/space
```

A test checks that every example uses the current `tacm.py` and is clean in its base state.

## Pull requests

- One topic per pull request; describe what and why in a paragraph.
- Tests for behaviour changes in `tacm.py` or `install.py`.
- Update `CHANGELOG.md` (section *Unreleased*) and, for method changes, `methodology.md`.

By contributing you agree that your contribution is licensed under the Apache License 2.0.
