# Job 4: tester

Check that the mod still loads and runs. Report problems. Do not rewrite story text.

## 1. Quick syntax check (no Ren'Py needed)
`python tools/quickcheck.py` must print `0 problem(s) found`.

## 1b. State harness (no Ren'Py needed)
`python tools/playtest_harness.py` must pass. It checks the switch loop, the one-step abrupt fade, lesson ties, a missing poem word and the notebook. It does not play the game.

## 2. Ren'Py lint
In the Ren'Py launcher project (the DDLC Mod Template, Python 3 edition, with DDLC's three `.rpa` files in its `game` folder),
copy this repo's `game` folder contents over the template's `game` folder. Do not delete the template's `screens.rpy`, `options.rpy` or `definitions`. Then from a terminal run:
`<path to renpy.sh> <path to the template project> lint`
Fix anything about unknown labels, sprites, transitions or syntax. With the `.rpa` files present, a missing `sfx/s_kill_glitch1.ogg` is the only expected file note, and only if that sound is not in the archive.

## 3. Play checklist (a human)
- Start a new game and play to Act 2. Choose different girls at the free-time choices.
- Pick each chair at the start of Act 2 once, and play that route's chapter 1.
- Switch at chapter 6 from Sayori to Natsuki, and from Sayori to Yuri. Chapter 11 must run, and the morning of chapter 6 must not play a second time.
- Save after a switch and load. The route and the chapter must be the same.
- Leave one girl abruptly and one gently. The abrupt leaving drops one attention point, once.
- Look for: a girl appearing with no lead-in, choices that cover faces, a poem that does not show, a choice that does not
  change anything, text that is cut off, music that stops.
- Write each problem as: where it happened, what you chose, what you expected, what happened.

## Report format
List problems under Crash, Wrong behaviour, Voice, and Polish. Say what you did not test.
