# Job 4: tester

Check that the mod still loads and runs. Report problems. Do not rewrite story text.

## 1. Quick syntax check (no Ren'Py needed)
`python tools/quickcheck.py` must print `0 problem(s) found`.

## 2. Ren'Py lint
In the Ren'Py launcher project (the DDLC Mod Template, Python 3 edition, with DDLC's three `.rpa` files in its `game` folder),
copy this repo's `game` folder contents over the template's `game` folder, then from a terminal run:
`<path to renpy.exe> <path to the template project> lint`
Fix anything about unknown labels, sprites, transitions or syntax. One expected note: none, when the `.rpa` files are present.

## 3. Play checklist (a human, about 10 minutes)
- Start a new game and play to Act 2. Choose different girls at the free-time choices.
- Pick Sayori's chair at the start of Act 2 and play her chapters.
- Look for: a girl appearing with no lead-in, choices that cover faces, a poem that does not show, a choice that does not
  change anything, text that is cut off, music that stops.
- Write each problem as: where it happened, what you chose, what you expected, what happened.

## Report format
List problems under Crash, Wrong behaviour, Voice, and Polish. Say what you did not test.
