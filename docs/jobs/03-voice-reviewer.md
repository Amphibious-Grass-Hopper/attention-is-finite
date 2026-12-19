# Job 3: voice reviewer

Review the story files you are given (one at a time) and fix the voices in place.

## Check each line against
`docs/style.md`. The common faults to fix:
- A girl speaks before any lead-in. Add two or three lines of situation first.
- Yuri sounds posh or old-fashioned ("needn't", "may I", "shall", "rather", "forgive me"). Make her shy and modern.
- Natsuki sounds cocky or bossy. Make her flustered and defensive.
- Sayori sounds childish (many exclamation marks, baby talk). Make her warm, sleepy, dreamy.
- Monika sounds flat. Add one small slip of feeling.
- The MC is too certain. Add "I think", "maybe", "I can't tell if".
- A choice jumps straight to the reply. Add the MC's spoken line first.

## Rules
- Keep every story event, choice, variable and label exactly as it is.
- Change wording only. Do not move or delete scenes.
- After editing run `python tools/quickcheck.py` (must say 0 problems).
- Work on `local-draft`, commit with `[local]`, and list which lines you changed.
