"""Variety report. Run after run_stress.sh with the variety logger: python3 tools/stress/variety_report.py [out_dir]
Picks are grouped by the script line they were made on (a pool that is rebuilt each time, for example
with used lines removed, still counts as one place). For each place it shows how many different lines
were ever shown, how many one playthrough shows, and how often a playthrough reaches it."""
import sys, os, collections
out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/harness_stress/out"
sites = collections.defaultdict(lambda: {"n": 0, "texts": collections.Counter(), "runs": collections.Counter()})
for line in open(os.path.join(out, "variety.txt"), encoding="utf-8", errors="replace"):
    p = line.rstrip("\n").split("|", 4)
    if len(p) < 5: continue
    run, key, n, idx, txt = p
    d = sites[key]; d["n"] = max(d["n"], int(n)); d["texts"][txt] += 1; d["runs"][run] += 1
labels = collections.defaultdict(set); runs = set()
lp = os.path.join(out, "variety_labels.txt")
if os.path.exists(lp):
    for line in open(lp, encoding="utf-8", errors="replace"):
        p = line.rstrip("\n").split("|", 1)
        if len(p) == 2: runs.add(p[0]); labels[p[1]].add(p[0])
R = len(runs) or 100
rows = []
for key, d in sites.items():
    n = d["n"]
    if n < 4: continue
    uses = sum(d["texts"].values()); distinct = len(d["texts"])
    reach = len(d["runs"]) / R
    per_run = uses / max(1, len(d["runs"]))                 # picks per playthrough that reaches this place
    shown = min(per_run, n)                                 # rough: lines one such playthrough shows
    rows.append(dict(key=key, n=n, distinct=distinct, reach=reach, per_run=per_run, shown=shown / n,
                     text=d["texts"].most_common(1)[0][0][:52]))
print("playthroughs measured: %d | places with a pool of 4+ lines: %d" % (R, len(rows)))
rep = sorted((r for r in rows if r["per_run"] > 0.75 * r["n"] and r["reach"] >= 0.3), key=lambda r: -r["reach"] * r["per_run"] / r["n"])
print("\n== SAMEY: a playthrough that gets here uses most of the pool, and most playthroughs get here ==")
for r in rep[:15]:
    print("%-26s reached in %3d%% of runs | %4.1f picks of %2d lines | e.g. %r" % (r["key"], r["reach"] * 100, r["per_run"], r["n"], r["text"]))
print("(%d places)" % len(rep))
big = sorted((r for r in rows if r["n"] >= 6 and r["shown"] < 0.5 and r["reach"] >= 0.3), key=lambda r: r["shown"])
print("\n== A PLAYTHROUGH ONLY SEES A SMALL SLICE (pool of 6+, under half shown per run, reached often) ==")
for r in big[:20]:
    print("%-26s reached in %3d%% of runs | sees ~%3d%% of %2d lines | %2d ever seen | e.g. %r" % (r["key"], r["reach"] * 100, r["shown"] * 100, r["n"], r["distinct"], r["text"]))
print("(%d places)" % len(big))
never = sorted((r for r in rows if r["distinct"] < r["n"] and r["reach"] * R * r["per_run"] > 3 * r["n"]), key=lambda r: r["distinct"] / r["n"])
print("\n== LINES THAT NEVER APPEARED although the place was reached plenty (possible dead lines) ==")
for r in never[:15]:
    print("%-26s only %2d of %2d lines ever shown | e.g. %r" % (r["key"], r["distinct"], r["n"], r["text"]))
print("(%d places)" % len(never))
if labels:
    print("\n== SCENE LABELS seen in few runs (of %d) ==" % R)
    pre = ("int_", "neglect_interrupt", "nb_", "nbr_", "persp_", "lore_", "afr_poem", "d1_", "s10_", "s11_", "n10_", "n11_", "y10_", "y11_", "m10_", "m11_", "afr_left")
    for c, k in sorted(((len(v), k) for k, v in labels.items() if k.startswith(pre) and len(v) <= max(2, R // 10)))[:40]:
        print("%3d runs  %s" % (c, k))
