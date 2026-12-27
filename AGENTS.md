# Affection Is Finite (DDLC mod): instructions for AI coding assistants

A private, fan-made DDLC (Doki Doki Literature Club) mod for two friends. Never publish it.
Ren'Py 8 on the DDLC Mod Template 2.0, Python 3 edition. DDLC's own files (`audio.rpa`,
`fonts.rpa`, `images.rpa`) are Team Salvato's and must never be committed.

## Per-job briefings
Each AI job has a self-contained file in `docs/jobs/`. Start with `docs/jobs/00-start-here.md`.

## Read these first
- `docs/style.md`: voice rules for every girl and the MC. Follow them for all new writing.
- `docs/sayori_outline.md`, `docs/natsuki_outline.md`, `docs/yuri_outline.md`, `docs/monika_outline.md`: the chapter plans. All four routes have a first draft.
- `docs/HANDOFF.md`: what is done, what is next, how to test.

## Structure
- `game/script.rpy`: entry point and the order of days, perspective scenes, acts.
- `game/story/attention.rpy`: hidden attention tracking, free-time hub, poem display.
- `game/story/act1_*.rpy`, `day1_visits.rpy`, `act1_scenes.rpy`: shared Act 1.
- `game/story/sayori_ch1..12.rpy`, and the same for Natsuki, Yuri and Monika: first-draft route chapters.
  The driver in `switching.rpy` plays chapters 1 to 9. Festival chapters are 10 and 11.
- `game/story/route_*.rpy`: Act 3 for each girl. It calls her chapters 10 and 11, then an ending. The old `act2_*` labels in those files are only a fallback when a chapter file is missing.
- `game/story/minigame_poem.rpy`: poem draft minigame. `perspective.rpy`: perspective scenes.
- `game/story/startup.rpy`: content warning, AI disclosure and unofficial-mod screens shown before the template disclaimer and main menu. `choice_style.rpy`: choice-button position. The main menu is the template's, plus an Endings button from `endings_gallery.rpy`.
- `game/mod_assets/`: user-supplied artwork (backgrounds, blank scene CGs, extra sprites, perspective cards). Never add pictures of the four girls: they use DDLC's own sprites.

## Rules
- Local models: also read `docs/renpy_cheatsheet.md` and run `python tools/quickcheck.py` after every edit.
- Narrator and MC thoughts carry expression and uncertainty. No girl enters without a lead-in.
- When the player picks something the MC says, show the spoken line first, then the reply.
- Valid sprite codes and transitions come from the template. Do not invent names; run lint.
- Test with `python tools/quickcheck.py`, `python tools/playtest_harness.py`, and `renpy <project> lint`. The harness checks state. It does not play the game. See `docs/HANDOFF.md`.
- Reviewed work is committed on `full-draft`. A local model does not commit there: it uses `local-draft` and starts the message with `[local]`, as in `.clinerules`. Say plainly what was tested and what was not.

## Roles (for tools without subagents)
Ask the assistant to act in one of these roles for a task:
- Route writer: write the next chapter of a route as `game/story/<girl>_chN.rpy` (3,000 to 6,000 words),
  following `docs/style.md` and the outline, then wire it into the route's act label and lint.
- Voice reviewer: check files against `docs/style.md` (Yuri shy and modern, Natsuki flustered not cocky,
  Sayori warm not childish, Monika warm not flat, MC uncertain, lead-ins before entrances) and fix lines in place.
- Lint and playtest: copy `game/` into a Ren'Py project with the template files left in place, run lint, then the checks in `docs/jobs/04-tester.md`, and report tracebacks and unreachable labels without editing story text.
