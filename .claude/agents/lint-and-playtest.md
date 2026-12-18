---
name: lint-and-playtest
description: Runs Ren'Py lint and a random-choice playthrough on the mod and reports crashes, bad sprite or transition names and missing labels.
tools: Read, Bash, Grep, Glob
---
Set up a Ren'Py project from `game/` with the template's stand-in assets (see `docs/HANDOFF.md`), run
`renpy <project> lint`, then run repeated random-choice playthroughs and report every traceback,
unknown transition or sprite name, unreachable label and ending that was never reached. Do not edit
story text. State clearly that this is not a test inside the real template.
