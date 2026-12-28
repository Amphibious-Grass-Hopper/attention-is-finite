# Stress tests (Dec 28)

Runs on Linux with Ren'Py 8, python3 and xvfb. It builds a throwaway copy of the project with stand-in art and plays it many times. Nothing in the repo changes.

    tools/stress/run_stress.sh 40        # 40 full playthroughs, about 3 minutes
    python3 tools/stress/static_check.py # music names, text tags, no Ren'Py needed

What it measures: memory and object counts per run (a leak shows as steady growth), whether the game can be saved at about a dozen points in every run, runaway loops, labels the game builds by name, and what happens when the saved persistent data is damaged or the wrong type. Policies rotate per run: random, always visit one girl first, only ever visit two girls (and always stay with whoever is there). `STRESS_ONLY_PAIR=sayori,natsuki` forces one pair for every run. `STRESS_POLICY=random` makes every run pure random play. `STRESS_TRACE=<run number>` writes every change to neglect with the label it happened before.

It is a bot with no art, sound or clicking. It cannot see how anything looks, and it does not click the real menus.
