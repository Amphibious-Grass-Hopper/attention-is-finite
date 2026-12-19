# Handoff

## Where things stand (Dec 2026)
- Shared Act 1 (Day 0 to Day 4) is written in the new style, with free-time hubs, a poem
  draft minigame (Days 1 and 3) and four perspective scenes (Monika, Sayori, Natsuki, Yuri).
- Sayori route is complete as a first draft: chapters 1 to 12 (`sayori_ch1..12.rpy`). The Act 2 driver in
  `switching.rpy` loops chapters 1 to 9. `act3_sayori` (in `route_sayori.rpy`) calls ch10 (Festival Eve) and
  ch11 (Festival), which end in one of the ending labels (Fragile Good, Possessive Bad, or the Meta ending with
  three sub-endings). Each ending calls `sayori_after(kind)` from ch12 for its epilogue.
- The other three routes (`route_natsuki/yuri/monika.rpy`) are short old drafts and need the same treatment.
- Act 1 is about 8,000 words on one path. Target per route is 5 to 6 hours (about 75,000 to
  90,000 words), later 10 to 12 hours.

## Yuri route (started)
- Plan in `docs/yuri_outline.md`. Chapters 1 to 9 written (`yuri_ch1..9.rpy`, with Yuri's poem game in
  `minigame_poem.rpy`). The driver loops chapters 1 to 9; Act 3 and the endings are still the
  old short `act3_yuri` and `ending_yuri_*`, then the old `act3_yuri` and endings, until chapters 10 to 12 (Festival Eve, Festival, After) exist. Note: Yuri ch8 is an overwhelmed-day scene
  handled with care (listening good, fixing bad); the 'cut' stays symbolic and never refers to self-harm.
- Chapter 1 uses local labels (`.book`, `.tea`, ...) for its pick-two menu. Lint accepted them.

## Next steps
1. Review and polish Sayori's route after the user's playtest (voices, Ch 8 tone, endings), then lengthen it
   toward the 5 to 6 hour target (about 22,000 words now of a 75,000 to 90,000 target).
   Ch 8 is a low-mood day handled with care (listening good, fixing bad); keep that tone.
2. Then Natsuki, Yuri and Monika, one route at a time.
3. Add shared Act 1 Days 5 to 8 (festival prep, rainy day, first real jealousy).
4. Rework the old route files into the same voice and chapter format.

## Testing
- Lint: copy `game/` into a Ren'Py project with the template's stand-in assets, run `renpy <project> lint`.
- The only expected lint note is `sfx/s_kill_glitch1.ogg is not loadable` (it lives in DDLC's `.rpa`).
- Nothing here has been checked against the real template by Claude. The user plays it on Windows.
- Menu pictures and minigame screens have not been viewed on screen by Claude.

## Distribution
The user builds a ZIP with Build Distributions, then the Mac friend extracts it over his own DDLC.

## Working with a local model (when Claude's limit is used up)
- Work on a separate branch: `git checkout -b local-draft` from `full-draft`. Never commit to `full-draft` directly.
- Start every commit message with `[local]` so it is easy to find and review later.
- Run `python tools/quickcheck.py` before every commit. It needs only Python and catches `::`, unbalanced quotes,
  tabs, odd indentation and missing colons, the usual local-model slips. Ren'Py's own lint is still needed for names.
- Local models tested by the user: Qwen3-Coder-30B made logic and fact errors and Ren'Py syntax slips. Keep its tasks tiny.
- Good jobs for a local model: lint errors, typos, sprite or label name fixes, mechanical edits,
  tidying choice lines, small scene rewrites with the style guide pasted in.
- Riskier jobs: drafting whole chapters. If you do, give it `docs/style.md`, the outline and the
  previous chapter, and keep chapters short.
- When Claude is back, ask it to review `git diff full-draft..local-draft` before merging.
