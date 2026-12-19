# Job 6: review what local models did (for Claude, when it is back)

1. `git fetch` and list the work: `git log --oneline full-draft..origin/local-draft` (commits start with `[local]`).
2. Read the full diff: `git diff full-draft..origin/local-draft`.
3. Check each change for: story events changed without being asked, broken logic, wrong sprite/label names,
   voice drift against `docs/style.md`, invented facts about the story, and anything sexual (remove it).
4. Run `python tools/quickcheck.py` and Ren'Py lint on the branch.
5. Fix problems on `local-draft`, then merge into `full-draft` only when lint is clean.
6. Tell the user plainly what you kept, fixed and rejected.
