# Handoff

## Current (23 December 2026)
Read this before the dated notes below. If an older note disagrees with this section, this section is the one to follow.

- The project is private and not for release. Playable work is on `full-draft`. `main` is still a one-line placeholder, on purpose, until the user publishes.
- Act 1 is Days 0 to 8. Each of the four routes has a first draft of chapters 1 to 12.
- `act2_driver` plays chapters 1 to 9 for the current route. A switch keeps that chapter number: the new girl does not start again at chapter 1, and the chapter does not skip ahead.
- The morning of a chapter runs once. That is the lesson, the street scene, the school beat (chapters 3, 5 and 7) and the notebook offer (chapters 2, 5 and 8). A switch does not run them again.
- Leaving someone abruptly costs one attention point, once, on top of the neglect in the leaving scene. Later chapters do not take that point again. A gentle leaving does not take it.
- Monika's pull is unchanged. If a switch happens on the chapter where she would have steered you, she can still do it on the repeated pass, with the new girl.
- `yw`, `nw`, `sw` and `mw` start empty, and the poem counters start at zero. Skipping a girl's chapter 4 does not crash her reply poem or her festival chapter. If she kept two of your words, the festival can mention both. It does not quote a word you never chose.
- The notebook does not show the numbers. It mentions a girl, a leaving, a poem line, a walk-out, an argument, a neighbour, or Daichi only when that thing happened.
- Daichi, Mio and Hiro each stop the MC once, on chapters 3, 5 and 7. On chapter 9 one of them notices whether someone was left, whether someone is still alone, or whether nothing seems to have moved. Mio and the chapter 9 follow-up pick the most neglected girl who is not the current route, so a tie with the route does not hide the other girl.
- A corridor visit can be any of the other three girls, weighted by neglect. Each girl gets it once, and the scene is hers, not a shared one with the name swapped. It is called from each route's own chapter 6, not from the old fallback labels.
- The first time you join a route after chapter 1, there is one short memory of the weeks you skipped. It does not play those chapters and it does not change the chapter number. It does not happen again for that girl.
- A tie no longer always picks Sayori. Lessons, the street, and who interrupts all choose at random among the girls who are equally worst off. The festival drawing only names a favourite when her attention is actually higher.
- Act 1 day 0 now continues into the classroom after the gate, and day 3 starts with a walk that only mentions the girl the player actually ended the previous afternoon with. The four chapter 4s have a short stay-or-go after the poem, before anyone comes to pull you away.
- An interruption can happen once on each club afternoon: Act 1 days 1, 2, 3, 7 and 8. Day 5 is messages, so nobody walks in. `int_cap` is 5, which is the real maximum.
- Checked in this workspace on 24 December: `python tools/quickcheck.py` (0 problems) and `python tools/playtest_harness.py` (passed, including the tie-breaks, the interruption cap and the chapter 6 corridor calls). Ren'Py lint is recorded under Testing. A route has not been played in a window.

The dated sections under this one are the history. Do not treat a "still to do" line in them as current if this section already says the work exists.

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
  and never refers to self-harm. The dark endings are heartbreak, not horror: she keeps him by putting the others away, and she knows the obsession is what did it.

## Natsuki route (first draft complete)
- Plan in `docs/natsuki_outline.md`. Chapters 1 to 12 written (`natsuki_ch1..12.rpy`), with Natsuki's poem game in
  `minigame_poem.rpy`. The driver loops chapters 1 to 9. `act3_natsuki` (in `route_natsuki.rpy`) calls ch10 and
  ch11, which end in an ending label. Each ending calls `natsuki_after(kind)` from ch12.
- Natsuki's home life is handled gently and by implication (ch7, ch8). Listening helps; fixing and pity do not.
  Ch8 suggests a trusted adult. Keep it that way. Her bad ending is the labelled shelf: she held on until there was no one left to give the spare cupcakes to.

## Monika route (first draft complete)
- Plan in `docs/monika_outline.md`. Chapters 1 to 12 written (`monika_ch1..12.rpy`), with Monika's poem game
  (tidy vs true words) in `minigame_poem.rpy`. The driver loops chapters 1 to 9. `act3_monika` (in
  `route_monika.rpy`) calls ch10 and ch11, which end in an ending label (partner, bad, true). Each ending calls
  `monika_after(kind)` from ch12 (kinds: partner, bad, partnership, honest, adjourned).
- Monika is never flat: slips show feeling. Perspective scenes: `persp_monika_ch3`, `persp_monika_ch8`,
  `persp_yuri_monika9`. Switch offers at the end of ch4 (Sayori) and ch6 (Natsuki).
- Her bad ending is the register. She rules the other names through because being the one who manages him was easier than sharing him, and she misses them anyway.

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
Still open from this list: (1) not every route perspective follows the choice. Ones that do include Natsuki ch3, ch8 and ch9, Yuri ch8, and Monika ch3. Sayori ch3's perspective does not. The others were not rechecked one by one. (2) the girls' own
poems (Day 2, route poems) are still fixed text; (3) distinct backgrounds for each girl's home and other places;
(4) the "obsessive and argumentative with horror" reaction when you pick one girl (jealousy spike);
(5) other menus with an "Ask..." option that never re-asks (only the Day 3 one is fixed).
Later sections override (4): jealousy spikes were added on 22 December.

## Next steps
1. All four routes now have a first draft. The user playtests everything in the real game; fix what they report.
2. Then lengthen every route toward the 5 to 6 hour target (each is about 20,000 to 29,000 words now, against
   75,000 to 90,000). Add chapters, free-time scenes and minigames. Keep Sayori ch8, Natsuki ch7/8 and Yuri ch8
   tones (listening helps, fixing hurts; trusted adult suggested, never graphic).
3. Dark endings are in. They are upsetting because of how the route got there, not because they are frightening. Do not add horror back into them.
4. Done: shared Act 1 Days 5 to 8 (see "Act 1 Days 5 to 8" below).
5. Optional: rework the old `act2_*` fallback labels in the `route_*.rpy` files.

## Testing
Repeatable checks, in order. Say which of them you actually ran.

1. `python tools/quickcheck.py` from the repo root. It must print `0 problem(s) found`. This is quotes, indentation and colons only.
2. `python tools/playtest_harness.py`. It checks the switch loop, the one-step abrupt fade, the neglect tie-break, a missing poem word, and the notebook rules. It does not launch the game.
3. Ren'Py lint. Use Ren'Py 8 and the DDLC Mod Template 2.0 (Python 3). Copy this repo's `game` folder into the template's `game` folder without deleting the template's own `screens.rpy`, `options.rpy` or `definitions`. The three DDLC `.rpa` files stay in the template and are never committed. Then run `renpy.sh <template> lint`.
4. Play, on a machine with the template. For each of these, write down the route, the chapter, and whether it crashed:
   - New game through the Act 2 chair choice, once per girl.
   - Stay on one route through chapter 9, then the festival.
   - Switch at chapter 6 from Sayori to Natsuki, and from Sayori to Yuri. Chapter 11 must run. The morning of chapter 6 must not play twice.
   - Save on the chapter after a switch, load, and confirm the route and the chapter.
   - One abrupt leaving and one gentle leaving. The abrupt one drops a point once.

Last run in this workspace, 23 December 2026, Ren'Py 8.4.1.25072401:
- quickcheck: 0 problems.
- playtest harness: passed.
- Lint was run on a copy of DDLC Mod Template 2.0 with this repo's `game` folder copied over it. The template's `screens.rpy` and `options.rpy` were kept. The DDLC `.rpa` files were not available, so the template raised `DDLCRPAsMissing: audio.rpa` during init and then lint continued.
- Lint exit code 0. It parsed 6,910 dialogue blocks, 175 menus, 1,002 images and 45 screens. There were 2,838 "not loadable" notes. Those are DDLC images, music and sounds that live in the `.rpa` files, not missing mod files.
- Two notes that are not missing archives: `screens.rpy` language_selector is reported missing from the template's `definitions/splash.rpy` (that file is the template's, and the screen is not in this repo). `game/story/title.rpy` defines `config.name`, which the template's `options.rpy` also defines. The mod's name wins. It is a redefinition, not a crash.
- Not done, because the `.rpa` files are not here and there is no game window: launching the game, playing each route, the chapter-6 switches, or a save and load.

When the `.rpa` files are present, the only expected missing-file note is `sfx/s_kill_glitch1.ogg`, and only if that file is not inside the archive you used. Menu screens have not been looked at in a window from this workspace.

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
- Still to do: route perspectives that do not yet follow the choice (Sayori ch3 does not; Yuri ch8 and Monika ch3 do); semi-random girls' own poems with relevant reactions; audit every "Ask why" menu so it re-asks; audit hard-coded affection numbers.
- Not tested in the real game: jealousy scenes, perspective caption, name prompt, new backgrounds.

## Students and staff (Dec 21)
- Six students have sprites and scenes (`students.rpy`: Day 2 lunch, festival crowd, and one school-day beat each for Daichi, Mio and Hiro in Act 2). The friendly non-binary and reserved male students are skipped by the user's choice.
- Festival opening (reception sign-in, principal speech) runs in every route's chapter 11.
- Day 4 note numbers now show the real attention values. Other hard-coded affection numbers in chapters still need an audit.
- Backgrounds that were unused on this date: counsellor_room, staff_room, train_interior. Canteen and reception were supplied the next day. See the 22 December note. Do not read this bullet as "they are still being made".

## Dynamic layer (Dec 22)
- Festival crowd and the principal's speech now react to real state: switches (`left_girls`), `noticed` vs `ignored`, `neglect`, `attention` via `favourite()`, and `aware`. Helpers `afr_most_neglected()` and `afr_least_attended()` are in `students.rpy`.
- "Ask why" menus where a girl asks the player a question now loop: the question comes back with that option removed. Done: Natsuki/Yuri's edges-or-open poem question (Day 3), Monika ch1 "who spoke first", Monika ch6 "do you like it". The other "Ask why" options are reactions to a confession, not questions to the player, so they are left as they were.
- Hard-coded attention numbers: only the Day 4 note had them, now real. Still to do: the girls' own poems made semi-random with reactions that match the lines.
- Backgrounds: all supplied. Unused so far: counsellor_room, staff_room, train_interior, canteen (wide).



## Lore pass and startup screens (Dec 22)
- The author's backstories are in `docs/lore/`. Written into: Sayori ch3, ch5 (father), ch7, ch8; Natsuki ch2 (sleeve tell), ch7 (mother's promise, father disclosed when attention >= 6); Yuri ch5 (Daichi bullying, `yuri_bully_scene`), ch7 (`yuri_father_scene`: father, mother, bullying, self-harm said plainly, help offered); Monika ch7 (`monika_family_scene`), ch11 (`monika_parents_festival`). Scenes live in `lore_scenes.rpy`.
- Startup: `startup.rpy` shows the content warning, the AI disclosure and the unofficial-mod notice before the template's own disclaimer and the main menu, every launch. It hooks the template's `splashscreen` through `config.label_overrides`. The harness has its own splashscreen, so delete `startup.rpy` from the test copy before playtests (lint it first).
- The main menu is the template's. The AI pictures of the four girls (4 CGs and 2 menu pictures) are deleted. `cg_*` scenes now use the author's blank pictures with the DDLC sprite on top.
- Still to do: more of the lore in later chapters that do not use it yet. Mini lessons, neglect interruptions and neighbour scenes are already written. See the sections below.

## Mini lessons (Dec 22)
- `lessons.rpy`: `mini_lesson(where)` plays a short class on `bg class_day` (DDLC's own background from the template, defined as `image bg class_day = "bg/class.png"`; no file is added by the mod). Four activities (read aloud, called on, pair work, seat change) plus at most one extra: a teacher nudge about the most neglected girl, a classmate noticing a switch (`left_girls`), or a short corridor beat for one girl.
- Called in Act 1 Day 2 (after lunch) and Day 4 (start), and before about half of Act 2 chapters from chapter 2. Days 1 and 3 already have their own class exercise. From 23 December the Act 2 call happens once per chapter number, not once per switch.
- Interruptions are in `interrupts.rpy`. Neighbour scenes are in `neighbours.rpy`. There is no separate "club room changes state" system yet.

## Neglect interruptions and insults (interrupts.rpy)
- In `club_hub`, after you pick a girl, the most neglected *other* girl may cut in (once per hub, and only on a club afternoon). Chance and intensity come from `neglect` plus the attention gap. A tie is random. `int_cap` in `interrupts.rpy` is 5: days 1, 2, 3, 7 and 8. Day 5 is texts and does not interrupt.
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

## Act 1 Days 5 to 8 (act1_day5..8.rpy)
- Timeline: Day 5 Saturday, Day 6 Sunday, Day 7 Monday, Day 8 Tuesday, Act 2 opens Wednesday. `act1_end` (end of Act 1) now sits after Day 8, not Day 4.
- Day 5 is away from school: `club_hub(day, slots, prompt, mode="text")` runs the free-time hub as phone messages. Captions come from `hub_cap_s/n/y/m`, interruptions are skipped, and unanswered girls get `left_out_text(g)` (read-receipt beats) instead of `left_out`.
- Day 6: the phone call goes to the most neglected of Natsuki, Yuri and Monika. Day 7: mini lesson, then a whiteboard glitch that shows tallies built from real attention. Day 8: one last afternoon, then each girl asks for a festival promise.
- Each day sets its own flags (`d5_*`, `d6_*`, `d7_*`, `d8_*`), all reset in `script.rpy` start. New perspective scenes: `persp_monika_day5`, `persp_sayori_day6`, `persp_natsuki_day7`, `persp_yuri_day8`.
- Only two Day 5 to 8 choices add to `ignored` (leaving Natsuki to pay alone, and letting the Sunday call ring). Other cold choices add to that girl's `neglect` instead.
- Collapse ending: `collapse_threshold` in `attention.rpy` (now 10, was 8 before Days 5 to 8 lengthened Act 1). `tools/playtest_harness.py` mirrors it, keep them in step.
- `afr_alt_clear` now puts the template sprite back, in the same pose and position it had before `afr_alt`.
- `side_visit(True)` is now also called in Natsuki, Yuri and Monika chapter 6 (only Sayori's did before). `persp_sayori_ch3` and `persp_yuri_monika9` now branch on what the player did.
- Not yet run in the real game. Random playthroughs (30 runs) cover every new scene.

## Poems that match their reactions (poem_gloss.rpy, girl_poems.rpy, girl_poems_data.rpy)
- Class exercise and poem game: what a girl says about a line now comes from `afr_gloss` in `poem_gloss.rpy`. It is keyed by the stem (morning, pocket, desk, rooms, and so on) and is true for any of that girl's four words, so it is always about the subject of the line and never about a word the player did not pick. The poem game can also quote a second line when she owns two. The picks carry their stem (`pg_picks` entries have four fields now).
- Girl poems: `afr_gpoems` in `girl_poems_data.rpy` holds 4 poems per girl (16). Each has the poem, two quoted lines (`q1`, `q2`), a lead-in, an MC thought, her comment, and three replies (the quoted line, "it's good", "what's it about"). `init 5` in `girl_poems.rpy` stops the game from starting if a quoted line is not in its poem or an expression code is invalid.
- `girl_poem_event(g)` runs in `act2_driver` before a chapter: from chapter 2, 35% chance, at most 4 per game. `afr_gp_girl()` picks the girl (not girls you have left; neglected girls and the route girl are likelier). `afr_gp_pick(g)` never repeats a poem until all four have been shared. State: `gp_events`, `gp_seen`, `gp_last` (reset in `script.rpy`).
- To add a poem: add a dict to her list. Check `q1` and `q2` are exact lines, and write every reply about that poem.
- Act 1 also has two girl-poem moments: `call act1_poem_slot` after the Day 4 festival talk and after the Day 7 jealousy spike. They pick the girl by neglect only (no route bonus in Act 1) and are counted in `gp_act1`, so Act 2 still gets up to four of its own.

## Act 3 rework: foundation systems plus Sayori's Act 3 (Dec 25)
- **Plan:** `docs/act3_plan.md`. Each route's Act 3 is meant to reach 15,000 to 25,000 words. Sayori is first; Natsuki, Yuri and Monika follow one at a time.
- **Club room reacts to the story** (`club_room.rpy`): `call club_room_look(limit, festival)` runs after the first club scene of 19 chapters. It adds up to `limit` details by priority: empty seats for girls you left, a neglected girl's corner, a shared poem pinned up, a glitch once `aware` and `ignored` are high, a keepsake, festival decoration. `room_last` stops repeats. `afr_room_shade()` darkens the scene as the story sours. All the text is in the tables at the top of the file.
- **Promises and keepsakes** (`promises.rpy`): from chapter 2, a girl may ask for a promise in the morning block of `act2_driver` (30%, max 4 per game, at most 2 open). A promise is kept if her attention rose by its `need` before it is settled (`promise_resolve`, two chapters later). `afr_close_promises()` settles everything still open when Act 3 starts. `afr_promise_state(g)` (kept/broken/mixed/none) and `afr_promise_totals()` feed the callbacks. Keepsakes: every girl poem has a `keep` string; if you stay with her after the poem you receive it (`keepsakes[g]`).
- **Sayori Act 3:**
  - `sayori_ch10`: `s10_door` (Aiko, her mum, at the gate), `s10_school` (Ms. Hayashi, and the most neglected girl), `s10_clubroom` (stars, may trigger `neglect_interrupt`), `s10_poem` ("Strawberry Season"), `s10_rehearsal` (stage, depends on who left), `s10_eve` (the original Festival Eve, kept intact so `ch10_stance` still works), `s10_night` (window to window).
  - `sayori_ch11`: `s11_morning` (crowd, opening, `s11_aiko`), `s11_stalls` (two stalls out of four, each with variants by promise state, neglect and left girls), `s11_stage` (the readings, unchanged), `s11_crisis`, `s11_dusk`, `s11_last` (the final question and endings, unchanged).
  - `sayori_ch12`: `s12_prelude(kind)` runs before every epilogue (Mrs. Ishida, Aiko, promise totals, keepsake).
- New variables: `s10_mum_talk`, `s10_window`, `s10_argued`, `s11_stalls_seen`, `s11_crisis`, `s11_hold`, `s11_aiko_seen`.
- Tested: quickcheck 0 problems; lint clean apart from the missing sound file; 30 random playthroughs; chapters 10 to 12 run directly with forced menu choices in six state variants and every epilogue kind. Not run in the real game.

## Natsuki Act 3 (Dec 25)
- `natsuki_ch10`: `n10_dawn` (6am cooking room, Kenji at the bus stop, her phone ringing out), `n10_school` (Ms. Hayashi; telling her sets `n10_staff = "told"` and `nb_natsuki_adult`), `n10_clubroom` (cupcake trials, may trigger `neglect_interrupt`), `n10_poem` ("Twenty Minutes", reply in `n10_poem_reply`), `n10_rehearsal` (sets `n10_read_poem`), `n10_eve` (the original Festival Eve, unchanged so `n10_stance` still works), `n10_night` (messages at 2am; her mother's promise).
- `natsuki_ch11`: `n11_morning` (original morning), `s11_stalls` (shared with Sayori's route, two of four stalls), `n11_stage` (stall and readings, unchanged), `n11_gate` (her father at the gate; non-graphic; three choices set `n11_gate` to stood/fetched/froze; staff stepping in sets `n11_opened_door`), `n11_dusk`, `n11_last` (the question and endings, unchanged).
- `natsuki_ch12`: `n12_prelude(kind)` runs before every epilogue (Kenji, the counsellor, promise totals, keepsake).
- Her father is only ever shown calm and quiet; no violence is shown or described. Adult help is shown as slow and real, not a clean fix.
- New variables are reset in `script.rpy` start (this also fixes the Sayori Act 3 variables, which were missing).
- Tested: quickcheck 0 problems; lint clean apart from the sound file; chapters 10 to 12 run directly with forced choices in six variants (all three gate branches, every epilogue kind); 30 random playthroughs. Not run in the real game.

## Yuri Act 3 (Dec 25)
- `yuri_ch10`: `y10_station` (Wednesday evening, her mum's six-oh-four train; mum is Haruka; uses `y6_mum_trust`), `y10_school` (Daichi on the ladder; Ms. Hayashi asks if he is unkind to Yuri; telling her sets `y10_told_staff`), `y10_clubroom` (tea, may trigger `neglect_interrupt`), `y10_poem` ("Ticket Stubs", reply in `y10_poem_reply`), `y10_rehearsal` (Daichi films from the back unless `y10_told_staff`; sets `y10_daichi`), `y10_eve` (the original library scene with the key, unchanged so `y10_stance` still works), `y10_night` (messages: her father's book, nineteen days).
- `yuri_ch11`: `y11_morning` (original), `s11_stalls` (shared), `y11_stage` (the readings, unchanged apart from "Seam" now written "all week"), `y11_stairs` (Daichi tips out her shoebox of tickets; three choices set `y11_stairs_choice` to stood/ran/froze; her mum and the principal step in), `y11_dusk` (platform at dusk; the missing Tuesday ticket; she asks her mum to stay), `y11_last` (the library scene, moved to the evening, then the ending choice; unchanged logic).
- `yuri_ch12`: `y12_prelude(kind)` runs before every epilogue (Emi, the school after Daichi, promise totals, keepsake). Kinds: together, dark, bad, held, cups, turned.
- Self-harm appears only as words (nineteen days without); it is supported, not shown. Bullying is shown without graphic detail; adults act.
- New variables are reset in `script.rpy` start.
- Tested: quickcheck 0 problems; lint clean apart from the sound file; chapters 10 to 12 run directly with forced choices in six variants (all three stairs branches, every epilogue kind); 30 random playthroughs. Not run in the real game.

## Monika Act 3 (Dec 26)
- `monika_ch10`: `m10_house` (early morning at her empty house: gift cards from her parents, breakfast laid for one, the piano piece she has never finished; `m10_piano`), `m10_school` (Mr. Aoki the principal sees a model pupil; telling him she is tired sets `m10_staff = "told"`), `m10_clubroom` (the planning grid, chance of `neglect_interrupt`), `m10_poem` ("Marble", first draft; `m10_poem_reply`), `m10_rehearsal` (flawless, with a stuck clock), `m10_eve` (the original Festival Eve scene, unchanged, sets `m10_door` and `m10_stayed_late`), `m10_night` (her side, perspective card).
- `monika_ch11`: `m11_morning` (original opening), `m11_parents` (original parents scene), `s11_stalls` (shared), `m11_stage` (the readings; if `m10_poem_reply == "stage"` she also reads "Marble", `m11_marble`), `m11_crisis` (a ten-second rewind only she and the MC notice; `m11_crisis`), `m11_dusk` (her mother comes back alone; `m11_mum`), `m11_last` (the original corridor scene and ending choices, moved to dusk wording).
- `monika_ch12`: `m12_prelude(kind)` runs before every epilogue (Mr. Watanabe or the piano heard from the road, the principal, promise totals, keepsake).
- Her parents are cold and absent, never cruel. The mother's return is small and real, not a fix.
- The reset count is forty-one all the way through her route. Chapter 3's cards, chapter 9's open page, the night before the festival, and the rewind all say forty-one. Forty is the attempt that already ended.
- New variables are reset in `script.rpy` start.

## Monika Act 3, longer (Dec 26)
All of this lives in `game/story/monika_act3_extra.rpy` and is called from `monika_ch10`, `monika_ch11` and `monika_ch12`. It reads real state: who is present or left, who is neglected, which girl poems were heard (`gp_seen`, via `afr_heard(g)`), and earlier Monika choices.
- Chapter 10: `m10_voicemail` (her father's message, a parcel at the gate), `m10_lunch` (the bench under the tree, one beat per present girl, a gap for a girl who left), `m10_hayashi` (the English teacher on whoever has been staring), `m10_left_passing` (a girl you left, in the corridor), `m10_persp_other` (a perspective scene from the girl you've paid least attention to).
- Chapter 11: `m11_gate` (the gate at ten past seven), `m11_backstage`, `m11_toast` (a cold girl can make you choose who to raise your cup to first), `m11_persp_other` (what a girl saw when the hall stopped), `m11_lantern` (`m11_lantern`), `m11_rival` (the most neglected girl stops you before the last question; `m11_rival_pick`).
- Chapter 12: `m12_note` (a note on the harder endings), `m12_week` (the Wednesday after, on the kinder endings).
- Bug found and fixed in testing: `afr_meter_flash` is a label and must be called with `call`, not `$`.
- Length: Monika's Act 3 is now about 14,200 prose words counting every branch.

## Sayori, Natsuki and Yuri Act 3, longer (Dec 26)
Each route has its own extras file, plus one shared file used by all four routes: `act3_shared_extra.rpy`. Everything reads real state: who is present or has left (`left_girls`), who is neglected, which girl poems were heard (`gp_seen`), promises, keepsakes.
- `act3_shared_extra.rpy`: `afr_lunch_girl(g)` (one lunch beat per girl, harder variants when she is neglected), `afr_left_passing(host)` (a girl you left, passing in the corridor), `afr_persp_other(host, phase)` (a perspective card from the most neglected present girl; phase is "eve" or "festival"), `afr_rival(host)` (the most neglected girl stops you before the last question; sets `x_rival_g` and `x_rival_pick` to went / refused / asked), `afr_toast_girl(g)`, `afr_toast_cold` (cup-raising choice when a girl is cold; sets `x_cold`).
- `sayori_act3_extra.rpy`: `s10_lunch`, `s10_bakery`, `s11_gate_morning` (her mum at the door), `s11_backstage`, `s11_toast`, `s11_photo`, `s12_note(kind)` (only the "bad" ending), `s12_week(kind)` (all the others).
- `natsuki_act3_extra.rpy`: `n10_lunch`, `n10_manga`, `n11_gate_morning`, `n11_backstage`, `n11_toast`, `n11_roof`, `n12_note(kind)`, `n12_week(kind)`.
- `yuri_act3_extra.rpy`: `y10_lunch`, `y10_bookstall`, `y11_gate_morning`, `y11_backstage`, `y11_toast`, `y11_poemwall`, `y12_note(kind)` (bad and dark), `y12_week(kind)`.
- Chapter call chains: chapter 10 now runs door or dawn, school, `afr_left_passing`, lunch, a route scene, club room, `afr_persp_other(..., "eve")`, poem, rehearsal, eve, night. Chapter 11 runs gate morning, morning, the shared stall hour, backstage, stage, toast, `afr_persp_other(..., "festival")`, a route scene, `afr_rival`, dusk, last. Chapter 12 adds the note or week scene around the existing epilogues.
- New variables (all reset in `script.rpy` start): `n10_manga n11_gate_pact n11_letter x_cold x_rival_g x_rival_pick y10_stall y11_gate_pact y11_wall s10_bakery s11_gate_pact s11_photo`.
- Group scenes never name a girl who has left unconditionally: guard with `"<girl>" not in left_girls`. The Monika backstage scene now does this for Sayori.
- Bugs found and fixed while testing: `afr_meter_flash` is a label (use `call`, not `$`); Yuri's backstage read a poem-reply value that does not exist (real values are kept, read, beetles); Sayori's backstage read a value that does not exist (real: `s10_mum_talk == "promise"`); `sayori_bedroom` does not exist (use `sayori_room`); `sayori_mum` has no "casual" outfit (use "home").
- Test note: `rg` is a game variable (set in `students.rpy`). Test scripts must not reuse that name.
- Length by static count (every branch, so one playthrough sees less): route chapters plus route extras are about 9,800 (Sayori, without the shared stall hour that lives in her chapter 11), 11,700 (Natsuki), 12,500 (Yuri) and 14,300 (Monika). On top of that every route has the shared stall hour (about 5,000) and the shared extras (about 3,500, mostly alternatives, of which a playthrough sees a part).

## Endings gallery (Dec 27)
- Main menu, directly under Load: Endings. `game/story/endings_gallery.rpy` replaces the template's `screen navigation` (init offset 10) and adds that one button. The rest of the menu is the template's.
- 42 entries, grouped Sayori, Natsuki, Yuri, Monika, then Game-wide. Counter is "x of 42".
- The 8 hidden endings and You Left show as ??? with no hint until seen. Every other unseen ending shows its title and the plan's hint. A seen ending shows its real title and the word Seen.
- `afr_end(title)` records the title in `persistent.afr_endings`. Natsuki's bad ending now records "Exactly Enough Room" and Monika's records "Tick The Box". The labels `ending_natsuki_bad` and `ending_monika_bad` are unchanged.
- Final Day appears only after Ledger Closed has been seen, and starts `ending_ledger_closed`. That label is a one-line placeholder. The real scene replaces it.


## Endings built (Dec 27). Spec: docs/endings_plan.md
- Selector: `game/story/endings.rpy`. The last question of every route (chapter 11) is now a loop with answers A (share), B (only her), C (as yourself, needs `aware`) and a greyed "Close the game". It ends in `afr_final(girl, answer)`, which picks the ending with `afr_ending_key`. Order, per the plan: A checks hidden gentle, then Dark 1, then Dark 2, then Good 1. B checks hidden dark, then Good 2, then Dark 1 or 2. C checks Crossed, then Quiet, then Steady. Yuri's order is in the plan (The Margin before Together In The Dark, The Seam before Isolation). `control` +2 is added only when answer B lands on a dark ending.
- Per-girl files: `sayori_endings.rpy`, `natsuki_endings.rpy`, `yuri_endings.rpy`, `monika_endings.rpy`. Each has Good 2, Dark 2, a gentle hidden ending, a dark hidden ending (with an empty `<girl>_hid_b_slot` label for a harder version), three meta endings (no menu: the player answers as himself) and a `<girl>_dark_bridge`. Route-specific extra tests are in `afr_extra_conds` at the top of each file. The old menu-driven `ending_<girl>_true` labels were removed.
- Game-wide: `endings_game_wide.rpy`. No Club Left (replaces Act 3 when `x_fights` is 3 or more and two girls are cold; empty slot `no_club_hard_slot`), Ledger Closed (plays by itself from `afr_end` once the player has seen a meta ending for each girl; replay from Final Day; shows a real ledger screen of attention totals across playthroughs kept in `persistent.afr_attn_totals`), You Left (the greyed Close the game button works once every other ending is seen; it ends the program with `renpy.quit`; next launch `afr_welcome_back` plays one short scene, wired into `afr_splash` in startup.rpy).
- Changes outside the new files: `act2_shared.rpy` (`afr_end` logs the run and triggers the ledger), `script.rpy` (resets and the No Club Left branch), `interrupts.rpy` (`x_fights` counts arguments played out), the four `*_ch11.rpy`, the four `route_*.rpy`, and `endings_gallery.rpy` (the placeholder Ledger label was removed).
- Plan details that changed while building: The Margin, Four Plates and A Vote Of Thanks also need all four girls still at the club (`left_girls` empty), because those scenes seat all four. The Margin needs Daichi faced (`y11_stairs_choice == "stood"` or `y10_told_staff`). Return Ticket needs `y11_ticket`. Bar Sixty-One needs `m10_piano` in finished/unfinished/beside and `m11_mum` in stayed/said. Natsuki's Four Plates needs `n11_counsellor` (new: she lets you offer to go on Friday, or the door scene happened).
- IMPORTANT for testing: random play never reaches "cold" (neglect 4 or more). In 20 random runs the highest neglect at the start of Act 3 was 2. So Dark 2 (all routes), The Last Reset's `neglect` parts and No Club Left only happen to a player who deliberately ignores girls in the hub. They have been tested by forcing state, not by playing to them. A focused playthrough (always pick one girl) is the thing to try by hand.
- Tested: syntax check, lint, 185 forced-state checks in a small test project (every selector case for all four girls, every new ending label played, `afr_final` for each answer, the ledger trigger and once-only run count, No Club Left five times with different girls gone, You Left and the welcome-back scene for each girl with the quit replaced). The 30-run random playthrough ran with the ledger screen replaced by a non-blocking show. NOT tested: the real main-menu button and gallery look, the ledger screen look, the greyed Close the game line in the real game, the real quit, the welcome-back scene at a real launch, and anything with real DDLC sprites, music and backgrounds. Nothing has been run in the real game.


## Stress tests and hardening (Dec 28). Tools: tools/stress/
- `tools/stress/run_stress.sh 40` plays 40 full runs with rotating policies and reports memory, save-ability, runaway loops, missing labels and damaged persistent data (see tools/stress/README.md). `static_check.py` checks music names and text tags without Ren'Py.
- Result on the Dec 28 tree (00e073b plus these edits): 40 runs, no crash, memory flat (398 to 400 MB), gc object count flat (about 155,000), rollback log never above 129, saving worked at every checkpoint (largest save 88 KB), no runaway loop, no missing labels, music names and text tags clean.
- Fixed: a wrong-typed value in `persistent.afr_endings`, `afr_attn_totals` or `afr_runs` crashed `afr_mark_ending`, the Endings readers, `afr_log_run` (which runs at every ending) and the ledger. They now fall back to an empty value. `afr_found_list`, `afr_saved_totals`, `afr_saved_runs` are the new helpers.
- Dec 28, No Club Left: before this change it was effectively unreachable (0 of 49 deliberate-ignore runs had two cold girls), because the jealousy scenes refunded neglect automatically. The automatic refunds in `jealousy.rpy` are now deleted (user's decision); heals attached to a choice are untouched. Measured result of deleting them alone: random play reaches No Club Left in 18 of 100 runs and average total neglect at Act 3 rises from 2.9 to 13.3, nearly the same as a bot that only ever visits two girls (14.2), so the two kinds of play can no longer be told apart. Cause: the free-time menu adds 1 neglect for every girl skipped, every round, and nothing automatic takes it back.
- ADOPTED (user's decision, Dec 28, commit 034997e): in `club_hub` a girl only gains neglect once she has been skipped two rounds in a row (`skip_streak`, reset to 0 on a visit; `attention.rpy` and `script.rpy`). Cold stays at 4 and every heal attached to a choice still works. Measured with the refunds deleted: random play reaches No Club Left in 2 of 100 runs, a bot that only visits two girls in 22 of 60. The 40-run stress test and lint were clean on this version. Side effects on scenes that read neglect (interrupt frequency, journal "left out" lines, lessons) were not measured, so watch for fewer interruptions than before.
- Not covered: how anything looks or sounds, real clicking, loading a save (only saving was tested), rollback, and the name entry (it only allows letters and is limited to 12 characters, so there is nothing to fuzz).

## Load test (Dec 28)
- `STRESS_LOADTEST=1 tools/stress/run_stress.sh 40`: 40 runs, each saves at a chapter or Act checkpoint, plays on, loads the save back, and finishes. All 40 loaded and finished, no crash, no save failure, memory flat (397 to 398 MB), rollback log capped at 129.
- Only `rc_girl` and `rc_num` (the Act 2 driver's loop variables) were missing right after a load, in 24 of 40. They are set between the last line of dialogue and the chapter label, so the game sets them again as it resumes. Not a bug.
- Variables the game sets with `$` only in a scene and reads later are not protected by a `default`. If the mod is updated and a new early scene sets a variable that a later scene reads, a save made after that early scene but before the update would hit a NameError. If an update adds such a variable, add a `default` for it.
- Not tested: loading a save made by an older version of the files, and rollback.

