# Handoff

## Where things stand (Dec 2026)
- Shared Act 1 (Day 0 to Day 4) is written in the new style, with free-time hubs, a poem
  draft minigame (Days 1 and 3) and four perspective scenes (Monika, Sayori, Natsuki, Yuri).
- Sayori route is complete as a first draft: chapters 1 to 12 (`sayori_ch1..12.rpy`). The Act 2 driver in
  `switching.rpy` loops chapters 1 to 9. `act3_sayori` (in `route_sayori.rpy`) calls ch10 (Festival Eve) and
  ch11 (Festival), which end in one of the ending labels (Fragile Good, Possessive Bad, or the Meta ending with
  three sub-endings). Each ending calls `sayori_after(kind)` from ch12 for its epilogue.
- Natsuki, Yuri and Monika also have first-draft chapters 1 to 12. The notes for each are below.
  The short `act2_*` labels in `route_*.rpy` are only the fallback if a chapter label is missing.
- Act 1 is about 8,000 words on one path. Target per route is 5 to 6 hours (about 75,000 to
  90,000 words), later 10 to 12 hours.

## Yuri route (first draft complete)
- Plan in `docs/yuri_outline.md`. Chapters 1 to 12 written (`yuri_ch1..12.rpy`), with Yuri's poem game in
  `minigame_poem.rpy`. The driver loops chapters 1 to 9. `act3_yuri` (in `route_yuri.rpy`) calls ch10 (Festival Eve)
  and ch11 (Festival), which end in an ending label. Each ending calls `yuri_after(kind)` from ch12.
- Yuri ch8 is an overwhelmed-day scene handled with care (listening good, fixing bad); the 'cut' stays symbolic
  and never refers to self-harm. The user will darken and finalise the special endings after all routes are built.

## Natsuki route (first draft complete)
- Plan in `docs/natsuki_outline.md`. Chapters 1 to 12 written (`natsuki_ch1..12.rpy`), with Natsuki's poem game in
  `minigame_poem.rpy`. The driver loops chapters 1 to 9. `act3_natsuki` (in `route_natsuki.rpy`) calls ch10 and
  ch11, which end in an ending label. Each ending calls `natsuki_after(kind)` from ch12.
- Natsuki's home life is handled gently and by implication (ch7, ch8). Listening helps; fixing and pity do not.
  Ch8 suggests a trusted adult. Keep it that way. The user will finalise the dark and special endings after all routes.

## Monika route (first draft complete)
- Plan in `docs/monika_outline.md`. Chapters 1 to 12 written (`monika_ch1..12.rpy`), with Monika's poem game
  (tidy vs true words) in `minigame_poem.rpy`. The driver loops chapters 1 to 9. `act3_monika` (in
  `route_monika.rpy`) calls ch10 and ch11, which end in an ending label (partner, bad, true). Each ending calls
  `monika_after(kind)` from ch12 (kinds: partner, bad, partnership, honest, adjourned).
- Monika is never flat: slips show feeling. Perspective scenes: `persp_monika_ch3`, `persp_monika_ch8`,
  `persp_yuri_monika9`. Switch offers at the end of ch4 (Sayori) and ch6 (Natsuki).
- The user will finalise the dark and special endings after all routes are built and playtested.

## Monika's pull (random)
- In the Sayori, Natsuki and Yuri routes, Monika steers the MC toward her once. `act2_driver` picks a random chapter
  (3 to 8) and a random style (schedule, note, errand) each playthrough, then `monika_pull_check` plays it after
  that chapter if the usual gates are met (`can_switch_to("monika")`), else it retries after the next chapter.
  It ends in `switch_offer("monika")`. Each playthrough is different. Tune the gates after playtesting.

## Playtest feedback status (first user playtest, Dec 20)
Done: Day 2 argument now checks who was actually read; name prompt at the start; "Ask why" re-asks and then asks who
to sit with; poems moved to bedtime (Days 1 and 3) with a classroom exercise in their place; random poem bank with
girl-tagged words; reactions quote only lines the player picked; ties are broken at random; Act 1 perspective scenes
depend on what happened; perspective cards shown at two thirds size (`persp_zoom`).
Still to do: (1) perspectives inside Sayori, Natsuki, Yuri and Monika routes are still scripted; (2) the girls' own
poems (Day 2, route poems) are still fixed text; (3) distinct backgrounds for each girl's home and other places;
(4) the "obsessive and argumentative with horror" reaction when you pick one girl (jealousy spike);
(5) other menus with an "Ask..." option that never re-asks (only the Day 3 one is fixed).

## Next steps
1. All four routes now have a first draft. The user playtests everything in the real game; fix what they report.
2. Then lengthen every route toward the 5 to 6 hour target (each is about 20,000 to 29,000 words now, against
   75,000 to 90,000). Add chapters, free-time scenes and minigames. Keep Sayori ch8, Natsuki ch7/8 and Yuri ch8
   tones (listening helps, fixing hurts; trusted adult suggested, never graphic).
3. Then the dark and special endings, as the user directs.
4. Optional: shared Act 1 Days 5 to 8 (festival prep, rainy day, first real jealousy).
5. Optional: rework the old `act2_*` fallback labels in the `route_*.rpy` files.

## Testing
- Lint: copy `game/` into a Ren'Py project with the template's stand-in assets, run `renpy <project> lint`.
  That lint has not been run in this workspace. The Ren'Py SDK and the DDLC template are not here.
- `python tools/quickcheck.py` checks quotes, indentation and colons. It is not lint.
- `python tools/playtest_harness.py` checks the switch-loop rules (one morning per chapter number, one
  abrupt fade per departure, Monika's pull still allowed on the repeated pass), the neglect tie-break,
  poem-word fallbacks and the notebook wording. It does not play the game.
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


## Second playtest batch (status)
- Done: jealousy spikes after big choices (jealousy.rpy), perspective lead-in and caption, perspective cards at 0.67 size, route perspective scenes for Natsuki ch3/ch8/ch9 now depend on the choices made, 38 custom backgrounds installed (see docs/art_shotlist.md).
- Still to do: make the other route perspective scenes (Sayori, Yuri, Monika) depend on choices; semi-random girls' own poems with relevant reactions; audit every "Ask why" menu so it re-asks; audit hard-coded affection numbers.
- Not tested in the real game: jealousy scenes, perspective caption, name prompt, new backgrounds.

## Students and staff (Dec 21)
- Six students have sprites and scenes (`students.rpy`: Day 2 lunch, festival crowd). The friendly non-binary and reserved male students are skipped by the user's choice.
- Festival opening (reception sign-in, principal speech) runs in every route's chapter 11.
- Day 4 note numbers now show the real attention values. Other hard-coded affection numbers in chapters still need an audit.
- Backgrounds ready but unused: counsellor_room, staff_room, train_interior. canteen and reception are being made by the user.

## Dynamic layer (Dec 22)
- Festival crowd and the principal's speech now react to real state: switches (`left_girls`), `noticed` vs `ignored`, `neglect`, `attention` via `favourite()`, and `aware`. Helpers `afr_most_neglected()` and `afr_least_attended()` are in `students.rpy`.
- "Ask why" menus where a girl asks the player a question now loop: the question comes back with that option removed. Done: Natsuki/Yuri's edges-or-open poem question (Day 3), Monika ch1 "who spoke first", Monika ch6 "do you like it". The other "Ask why" options are reactions to a confession, not questions to the player, so they are left as they were.
- Hard-coded attention numbers: only the Day 4 note had them, now real. Still to do: the girls' own poems made semi-random with reactions that match the lines.
- Backgrounds: all supplied. Unused so far: counsellor_room, staff_room, train_interior, canteen (wide).



## Lore pass and startup screens (Dec 22)
- The author's backstories are in `docs/lore/`. Written into: Sayori ch3, ch5 (father), ch7, ch8; Natsuki ch2 (sleeve tell), ch7 (mother's promise, father disclosed when attention >= 6); Yuri ch5 (Daichi bullying, `yuri_bully_scene`), ch7 (`yuri_father_scene`: father, mother, bullying, self-harm said plainly, help offered); Monika ch7 (`monika_family_scene`), ch11 (`monika_parents_festival`). Scenes live in `lore_scenes.rpy`.
- Startup: `startup.rpy` shows the content warning, the AI disclosure and the unofficial-mod notice before the template's own disclaimer and the main menu, every launch. It hooks the template's `splashscreen` through `config.label_overrides`. The harness has its own splashscreen, so delete `startup.rpy` from the test copy before playtests (lint it first).
- The main menu is the template's. The AI pictures of the four girls (4 CGs and 2 menu pictures) are deleted. `cg_*` scenes now use the author's blank pictures with the DDLC sprite on top.
- Still to do: more of the lore in the other routes' later chapters, the mini lesson before club, neglect interruptions, neighbour scenes.

## Mini lessons (Dec 22)
- `lessons.rpy`: `mini_lesson(where)` plays a short class on `bg class_day` (DDLC's own background from the template, defined as `image bg class_day = "bg/class.png"`; no file is added by the mod). Four activities (read aloud, called on, pair work, seat change) plus at most one extra: a teacher nudge about the most neglected girl, a classmate noticing a switch (`left_girls`), or a short corridor beat for one girl.
- Called in Act 1 Day 2 (after lunch) and Day 4 (start), and before about half of Act 2 chapters from chapter 2. Days 1 and 3 already have their own class exercise.
- Still to do: neglected girls interrupting when you are with another girl, club-room state changes, neighbour scenes.

## Neglect interruptions and insults (interrupts.rpy)
- In `club_hub`, after you pick a girl, the most neglected *other* girl may cut in (once per hub, max 6 per game). Chance and intensity come from `neglect` plus the attention gap.
- Intensity: level 2-3 tense, 4+ argument (`audio.t7`), 5+ deep insults, 6+ distorted `audio.t7g`, glitched text, the meter flashing.
- Deep insults are in `jl_deep` (3 per ordered pair). `jl_pick(a, b, deep)` also feeds the tier-3 jealousy spike in `jealousy.rpy`.
- Insult rule: character flaws and how each girl comes across only. Never a girl's family, illness or self-harm.
- Music: only the template's track names (`t7`, `t7g`) are referenced. No audio is in the repo. They load from the player's own DDLC `audio.rpa`.

## Perspective cards
- New banner cards (user-made, transparent, 1280x720) live in `game/mod_assets/perspective/`. The old cards were purged from all history on Dec 23.
- They show at `persp_zoom = 0.67` in the centre (the banners already span about 90 percent of the canvas width). Change it in `perspective.rpy`.
- Content warning version is now 2 (added profanity, ruined friendships and arguments), so everyone sees the notices again once.


## Interruption update (Dec 23)
- 10 openers per girl (`int_openers`), never repeating within a playthrough until all have been used. Reactions, retorts and "who's better" pitches are also random pools.
- The argument is 3 to 6 lines, picked at random from mild, deep (6 per pair) and rough (profanity and name-calling, 3 per pair) pools by intensity. `[player]` is the MC's name.
- Wounds (`jl_wound`): rare backstory-based cruelty, at most 3 per playthrough, only at intensity 5+. Each is followed by the target visibly breaking and an MC thought that refuses the claim. Never a call to harm oneself.
- Ending: both girls pitch, then "Who's better?". Go with the interrupter: the girl you were with -3, the interrupter +2 (+1 more if she was badly neglected), and the visit switches to her. Stay: +2 for her, -1 for the other and extra neglect. Refuse: both -1, noticed +1, aware +1.

## Wounds, crossed lines and walk-outs (interrupts.rpy)
- `jl_rough`: 6 profane or name-calling lines per pair. `jl_wound`: 3 backstory lines per pair (tuples of line and optional MC thought). `int_wound_react`: 4 reactions per girl as (text, leaves-the-room).
- `jl_crossed`: the rarest. When a wound fires, 25 percent of the time it is a crossed line instead: an unforgivable remark (never a suicide taunt), then the speaker storms out for the day (`int_storm`).
- If anyone leaves (crossed line, or a target reaction that walks out), an aftermath choice follows: go after her (`int_chase`, then the visit is skipped), stay with the girl left behind (`int_comfort`), or, if the speaker stayed, tell her she went too far (`int_called_out`). The girl who left is added to `visited` and `int_walked`, so she can't be picked for the rest of that free-time slot.
- Refuse to choose remains a third option in the normal who's-better scene.
- Rule kept: no line tells anyone to harm or kill themselves.
