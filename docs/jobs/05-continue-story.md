# Job 5: continue the story (for a strong model)

Read `CLAUDE.md`, `docs/style.md`, `docs/HANDOFF.md`, the route outline in `docs/` and the last written chapter.
Then write the next chapters.

## Current state
See the Current section of `docs/HANDOFF.md`. In short: shared Act 1 is written, and all four routes have first-draft chapters 1 to 12, with route switching. Do not start by writing Sayori chapters 7 to 12. Those files already exist. Next work is whatever HANDOFF's Current section still lists as untested or unwritten.

## Method
1. Write one chapter per file, 3,000 to 6,000 words, following the outline and `docs/style.md`.
2. Include a lead-in before every entrance, the MC's uncertain thoughts, expressions in narration, the MC's spoken line
   before each reply, a free-time choice, and where the outline says so a poem minigame or perspective scene.
3. Place a pointed event with `call switch_offer("<girl>")` where another girl pulls at the MC.
4. Keep the attention theme: small loop glitches, the hidden meter surfacing in fragments, jealousy through minutes not villains.
5. Run `python tools/quickcheck.py` and Ren'Py lint. Update `docs/HANDOFF.md` and push to `full-draft`.

## Quality bar
Each scene should change what someone feels. Cut filler. Emotional heavy scenes (Sayori's low moods, Monika's slips)
are written carefully and never played for shock.
