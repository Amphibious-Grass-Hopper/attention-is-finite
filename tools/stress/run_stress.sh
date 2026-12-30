#!/bin/bash
# Usage: tools/stress/run_stress.sh [runs]   (needs renpy, python3 and xvfb-run)
# Builds a throwaway test project from this repo and plays it many times with
# stand-in art. Nothing in the repo is changed. Results go to $OUT/summary.txt.
set -u
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
P=${STRESS_PROJECT:-/tmp/harness_stress}
export STRESS_OUT="$P/out/"
export STRESS_RUNS=${1:-40}
export SDL_AUDIODRIVER=dummy
rm -rf "$P/game" "$P/out"; mkdir -p "$P/game/mod_assets" "$P/out"
cp -r "$REPO/game/story" "$P/game/story"; cp "$REPO/game/script.rpy" "$P/game/script.rpy"
[ -d "$REPO/game/mod_assets" ] && cp -r "$REPO/game/mod_assets/." "$P/game/mod_assets/"
rm -f "$P/game/story/startup.rpy"
cp "$REPO/tools/stress/zz_stubs.rpy" "$REPO/tools/stress/zz_stress.rpy" "$REPO/tools/stress/zz_loadtest.rpy" "$REPO/tools/stress/zz_variety.rpy" "$P/game/"
# the ledger screen waits for a click in the real game; the bot cannot click
python3 - "$P" <<'PY'
import sys
p=sys.argv[1]+"/game/story/endings_game_wide.rpy"
t=open(p).read()
a="    call screen afr_ledger_screen(afr_t, afr_n)"
assert t.count(a)==1
open(p,"w").write(t.replace(a,"    show screen afr_ledger_screen(afr_t, afr_n)\n    hide screen afr_ledger_screen"))
PY
find "$P/game" -name "*.rpyc" -delete
timeout ${STRESS_TIMEOUT:-900} xvfb-run -a -s "-screen 0 1280x720x24" ${RENPY_PYTHON:-/usr/bin/python3.12} ${RENPY_BIN:-/usr/games/renpy} "$P" >"$P/out/run.log" 2>&1
echo "renpy exit: $?" > "$P/out/exit.txt"
python3 "$REPO/tools/stress/summarize.py" "$P/out" | tee "$P/out/summary.txt"
