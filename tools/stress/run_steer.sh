#!/bin/bash
# Usage: tools/stress/run_steer.sh   (needs renpy, python3 and xvfb-run)
# Plays the steered scenarios in zz_steer.rpy: each sets the state that opens one ending (or the Yuri switch),
# plays from that decision, and records whether the expected scene ran. A crash is recorded and the next
# scenario still runs. Results: $OUT/steer.txt. Nothing in the repo is changed.
set -u
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
P=${STRESS_PROJECT:-/tmp/harness_steer}
export STRESS_OUT="$P/out/"
export SDL_AUDIODRIVER=dummy
export STRESS_STEER=1
export STRESS_POLICY=random
N=$(grep -c '_P(name=' "$REPO/tools/stress/zz_steer.rpy")
export STRESS_RUNS=$N
rm -rf "$P/game" "$P/out"; mkdir -p "$P/game/mod_assets" "$P/out"
cp -r "$REPO/game/story" "$P/game/story"; cp "$REPO/game/script.rpy" "$P/game/script.rpy"
[ -d "$REPO/game/mod_assets" ] && cp -r "$REPO/game/mod_assets/." "$P/game/mod_assets/"
rm -f "$P/game/story/startup.rpy"
cp "$REPO/tools/stress/zz_stubs.rpy" "$REPO/tools/stress/zz_stress.rpy" "$REPO/tools/stress/zz_steer.rpy" "$P/game/"
python3 - "$P" <<'PY'
import sys
p=sys.argv[1]+"/game/story/endings_game_wide.rpy"
t=open(p).read()
a="    call screen afr_ledger_screen(afr_t, afr_n)"
assert t.count(a)==1
open(p,"w").write(t.replace(a,"    show screen afr_ledger_screen(afr_t, afr_n)\n    hide screen afr_ledger_screen"))
PY
find "$P/game" -name "*.rpyc" -delete
start=0
while [ "$start" -lt "$N" ]; do
  export STRESS_RUN_START=$start
  rm -f "$P/out/done.txt"
  timeout ${STRESS_TIMEOUT:-300} xvfb-run -a -s "-screen 0 1280x720x24" ${RENPY_PYTHON:-/usr/bin/python3.12} ${RENPY_BIN:-/usr/games/renpy} "$P" >"$P/out/run_$start.log" 2>&1
  code=$?
  if [ -f "$P/out/done.txt" ]; then break; fi
  cur=$(cat "$P/out/steer_current.txt" 2>/dev/null | tail -1)
  if [ -z "$cur" ] || [ "$cur" -lt "$start" ]; then echo "stopped: exit $code before any scenario ran" >> "$P/out/steer.txt"; break; fi
  if [ "$code" -ne 3 ]; then echo "NOTE | scenario $cur ended without a result (exit $code)" >> "$P/out/steer.txt"; fi
  start=$((cur+1))
done
echo "scenarios: $N"; cat "$P/out/steer.txt"
