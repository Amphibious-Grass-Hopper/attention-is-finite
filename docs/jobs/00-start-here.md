# Start here: which job file to read

Tell your AI: "Read docs/jobs/<file> and do the job it describes. Task: <what you want>."

| File | Job | Use it for |
|---|---|---|
| 01-scene-writer.md | Draft prose for one scene | Your writing model (short context, plain text out) |
| 02-renpy-coder.md | Turn a draft into Ren'Py and wire it in | Cline / a coding model |
| 03-voice-reviewer.md | Fix character voices in existing files | Any model, one file at a time |
| 04-tester.md | Lint, syntax check, play checklist | Any model, or you |
| 05-continue-story.md | Plan and write the next chapters | A strong model (Claude) |
| 06-review-local-work.md | Review and merge what local models did | Claude when it comes back |

Project in one line: a private DDLC fan mod, "Attention Is a Finite Resource". Four girls (Sayori,
Natsuki, Yuri, Monika), a quiet MC, hidden attention points, glitches. Never publish it. Never commit
DDLC's own files (`*.rpa`).

Source of truth for what is done and what is next: `docs/HANDOFF.md`.
