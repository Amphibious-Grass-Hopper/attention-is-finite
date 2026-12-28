import sys, os
d = sys.argv[1]
def rd(f):
    p = os.path.join(d, f)
    return open(p).read() if os.path.exists(p) else ""
print("exit:", rd("exit.txt").strip())
print("done:", rd("done.txt").strip() or "NOT COMPLETED")
tb = os.path.join(os.environ.get("STRESS_PROJECT", "/tmp/harness_stress"), "traceback.txt")
if os.path.exists(tb):
    print("TRACEBACK FOUND:"); print(open(tb).read()[:1500])
print("static:", rd("static.txt").strip())
print(rd("persistent.txt").strip() or "persistent: no output")
print("runaway loops:", rd("runaway.txt").strip() or "none")
se = rd("save_errors.txt").strip().splitlines()
print("save errors: %d" % len(se))
for l in sorted(set(x[:90] for x in se))[:8]: print("  ", l)
print("first save failure (trimmed):", (se[0][:420] if se else "none"))
print("unpicklable store values:", rd("unpicklable.txt").strip() or "none found")
rows = [l.split() for l in rd("metrics.txt").strip().splitlines()[1:]]
if rows:
    rss = [float(r[8]) for r in rows]; objs = [int(r[9]) for r in rows]
    secs = [float(r[7]) for r in rows]; kb = [int(r[13]) for r in rows]; logs = [int(r[10]) for r in rows]
    n = len(rows); h = n // 3 or 1
    first, last = rss[:h], rss[-h:]
    print("runs: %d, longest run %.1fs, total labels max %d" % (n, max(secs), max(int(r[6]) for r in rows)))
    print("memory MB: first %.0f, last %.0f, peak %.0f; avg first third %.0f, avg last third %.0f" % (rss[0], rss[-1], max(rss), sum(first)/len(first), sum(last)/len(last)))
    print("gc objects: first %d, last %d" % (objs[0], objs[-1]))
    print("rollback log length: max %d" % max(logs))
    print("save size KB: max %d" % max(kb))
    grow = sum(last)/len(last) - sum(first)/len(first)
    print("VERDICT memory: %s (growth of %.0f MB between first and last third)" % ("LEAK SUSPECTED" if grow > 40 else "flat", grow))
    ends = {}
    for r in rows: ends[(r[1], r[3], r[4])] = ends.get((r[1], r[3], r[4]), 0) + 1
    print("endings reached by policy:")
    for k in sorted(ends): print("  %-8s %-8s %-28s x%d" % (k[0], k[1], k[2], ends[k]))
    print("cold girls at Act 3 start (per run): %s" % [int(r[14]) for r in rows])
