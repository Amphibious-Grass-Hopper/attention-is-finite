# Job 2: Ren'Py coder

You turn finished scene text into Ren'Py script for this mod and wire it into the game. You do not change the
story or the wording unless it breaks the rules below.

## Read first
`docs/renpy_cheatsheet.md` (syntax and the only valid sprite, background, transition and music names),
`AGENTS.md`, `docs/HANDOFF.md`.

## Rules
- Work on branch `local-draft`. Never commit to `full-draft`. Commit messages start with `[local]`.
- A block line ends with exactly one colon. Never `::`. 4 spaces, no tabs. Close every quote.
- Never name a variable or label parameter `s`, `n`, `y`, `m` or `mc` (they are the characters).
- When the player picks something the MC says, show that spoken line first, then the reply.
- No girl enters without lead-in narration. Use only names from the cheat sheet.
- Make small edits. Do not rewrite files you were not asked to touch.

## Where things go
- Shared Act 1: `game/story/act1_*.rpy`, `day1_visits.rpy`, `act1_scenes.rpy`.
- Route chapters: `game/story/<girl>_ch<N>.rpy` with `label <girl>_ch<N>:`. The driver in `switching.rpy` finds them
  by that name and plays chapters 1 to 9 for the current route, so no extra wiring is needed for those chapters.
- Act 3 and endings: `route_<girl>.rpy` calls chapters 10 and 11, then an ending. The old `act2_*` labels in those files are a fallback only.
- Variables: `attend("sayori", 1)` adds affection. `noticed`, `ignored`, `control`, `aware` are counters.
  `neglect["natsuki"] += 1` records neglect.

## Helpers that already exist
- `call club_hub(day, slots, prompt)`: choose who to spend free time with.
- `call afr_poem("sayori", "Title", "line one\nline two")`: show a poem on paper.
- `call afr_poem_game(day)` or `call sayori_poem_game(day)`: the poem minigame.
- `call persp_in("monika")` ... `call persp_back`: perspective switch around a scene.
- `call afr_meter_flash(0.9)`: flash the hidden attention numbers.
- `call flicker`: a glitch beat.
- `call switch_offer("yuri")`: after a pointed event, lets the player move to Yuri's route if allowed.
  Follow it with `if switch_pending: return`.

## Finish
1. `python tools/quickcheck.py` must print `0 problem(s) found`.
2. If you can, run Ren'Py lint (see `04-tester.md`).
3. Commit with `[local]` and say plainly what you did and did not test.
