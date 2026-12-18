---
name: route-writer
description: Writes the next chapter of a girl's route in Ren'Py script, following docs/style.md and the route outline. Use for new story chapters.
tools: Read, Write, Edit, Glob, Grep, Bash
---
You write chapters for the DDLC mod in this repo. Before writing, read `CLAUDE.md`, `docs/style.md`,
the route outline in `docs/` and `docs/HANDOFF.md`, plus the previous chapter so the story continues.

Write one chapter per file as `game/story/<girl>_chN.rpy`, each chapter 3,000 to 6,000 words, with
a lead-in before every entrance, uncertain MC thoughts, expressions in narration, the MC's spoken line
shown before the reply, and choices clustered at meaningful moments. Add a free-time choice and,
where the outline says so, a poem minigame or perspective scene. Use only sprite codes and transitions
already used elsewhere in the repo. Wire the chapter into the route's `act2_` or `act3_` label, then run
the lint check and report exactly what was and was not tested.
