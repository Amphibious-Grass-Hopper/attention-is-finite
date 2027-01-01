# Stress tests (Dec 28)

Runs on Linux with Ren'Py 8, python3 and xvfb. It builds a throwaway copy of the project with stand-in art and plays it many times. Nothing in the repo changes.

    tools/stress/run_stress.sh 40        # 40 full playthroughs, about 3 minutes
    python3 tools/stress/static_check.py # music names, text tags, no Ren'Py needed

What it measures: memory and object counts per run (a leak shows as steady growth), whether the game can be saved at about a dozen points in every run, runaway loops, labels the game builds by name, and what happens when the saved persistent data is damaged or the wrong type. Policies rotate per run: random, always visit one girl first, only ever visit two girls (and always stay with whoever is there). `STRESS_ONLY_PAIR=sayori,natsuki` forces one pair for every run. `STRESS_POLICY=random` makes every run pure random play. `STRESS_TRACE=<run number>` writes every change to neglect with the label it happened before.

It is a bot with no art, sound or clicking. It cannot see how anything looks, and it does not click the real menus.

Load test: `STRESS_LOADTEST=1 tools/stress/run_stress.sh 40` saves at one chapter or Act checkpoint in every run, plays on for three more checkpoints, loads that save back, and checks that no variable is lost and that the run still finishes. The stubbed dialogue and menu calls make a rollback checkpoint like the real engine does, so saves capture a realistic state.

## Variety check (Dec 30)
`run_stress.sh` also copies `zz_variety.rpy`, which logs every `renpy.random.choice` pick (grouped by the script line it was made on) and every label visited. After a run:
`python3 tools/stress/variety_report.py` prints the pick sites that repeat inside one playthrough, the ones a playthrough only sees a small slice of, and rare scenes. Run 100: `bash tools/stress/run_stress.sh 100`.
The bot picks words and choices at random, so counts at the word-picking screens (`poem_bank.rpy`) and the endings that need a deliberate path are not meaningful. The bot only reaches a hidden or meta ending by accident.

## Steered runs (Dec 30)
`bash tools/stress/run_steer.sh` plays 30 scenarios from `zz_steer.rpy`. Each sets the state that opens one ending (or the Yuri switch), plays from that decision and checks that the expected scene ran. A crash is recorded and the next scenario still runs. Results are in `/tmp/harness_steer/out/steer.txt`. To add one, copy a `_P(name=...)` line. `STRESS_RUN_START=<n>` starts the stress loop at scenario n (the steer script uses it to carry on after a crash).
