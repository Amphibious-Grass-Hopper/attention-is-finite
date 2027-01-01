# Stress test for the Affection Is Finite mod. TEST ONLY: never ship this file.
# Run it with tools/stress/run_stress.sh. It plays many full runs with different
# policies and measures memory, object counts, save-ability and runaway loops.
init 5 python:
    import random, gc, os, time
    OUT = os.environ.get("STRESS_OUT", "/tmp/harness_stress/")
    RUNS = int(os.environ.get("STRESS_RUNS", "40"))
    LABEL_CAP = 60000
    def L(fn, text):
        with open(OUT + fn, "a") as f:
            f.write(text + "\n")
    words = [0]
    def quiet(what, *a, **k):
        words[0] += len(what.split())
        renpy.checkpoint()
    narrator = s = n = y = m = mc = quiet
    for _tg in afr_cast_tags:
        setattr(renpy.store, _tg, quiet)
    def say(who, what, *a, **k):
        words[0] += len(what.split())
        renpy.checkpoint()
    policy = {"focus": None, "aware": False, "pair": None}
    stat = {"ints": 0, "focus_hits": 0, "focus_miss": 0, "run": 0, "labels": 0, "saves_ok": 0, "saves_bad": 0, "save_max": 0, "ending": "", "cold": 0, "runaway": False}
    def sub(t):
        try:
            return renpy.substitute(t)
        except Exception:
            return t
    def auto_menu(items, *a, **k):
        renpy.checkpoint()
        S = renpy.store
        if policy["aware"] and getattr(S, "route", "") in ("sayori", "natsuki", "yuri", "monika"):
            S.aware = max(S.aware, 14)
        f = policy["focus"]
        pair = policy["pair"]
        if pair:
            # a player who deliberately ignores two girls: only ever visits the pair, always stays with whoever is here
            for i in items:
                if i[1] is not None and sub(i[0]).startswith("Stay with"):
                    return i[1].value
            for g in pair:
                for i in items:
                    if i[1] is not None and sub(i[0]) in ("Go over to %s." % g.capitalize(), "Answer %s." % g.capitalize()):
                        return i[1].value
        if f:
            for i in items:
                if i[1] is not None and sub(i[0]).startswith("Stay with"):
                    return i[1].value
        if f:
            name = f.capitalize()
            for i in items:
                cap = sub(i[0])
                if i[1] is not None and cap in ("Go over to %s." % name, "Answer %s." % name):
                    stat["focus_hits"] += 1
                    return i[1].value
            if any(sub(i[0]).startswith(("Go over to", "Answer ")) for i in items):
                stat["focus_miss"] += 1
        ok = [i for i in items if i[1] is not None]
        return random.choice(ok)[1].value
    menu = auto_menu
    renpy.pause = lambda *a, **k: None
    def rss_kb():
        try:
            for line in open("/proc/self/status"):
                if line.startswith("VmRSS"):
                    return int(line.split()[1])
        except Exception:
            pass
        return -1
    SAVE_AT = ("act1_end", "act2_open")
    def want_save(name):
        if name in SAVE_AT or name.startswith("act3_") or name.startswith("ending_") or name == "collapse_ending":
            return True
        parts = name.split("_ch")
        return len(parts) == 2 and parts[1].isdigit() and parts[0] in ("sayori", "natsuki", "yuri", "monika")
    def try_save(name):
        try:
            renpy.save("stress")
            stat["saves_ok"] += 1
            size = 0
            for fn in os.listdir(config.savedir):
                if fn.startswith("stress"):
                    size = max(size, os.path.getsize(os.path.join(config.savedir, fn)))
            stat["save_max"] = max(stat["save_max"], size)
        except Exception as e:
            stat["saves_bad"] += 1
            import traceback
            if not stat.get("scanned"):
                stat["scanned"] = True
                import pickle
                for k, v in list(vars(renpy.store).items()):
                    if k.startswith("__") or isinstance(v, type):
                        continue
                    try:
                        pickle.dumps(v, 2)
                    except Exception as ex2:
                        if "lambda" in repr(ex2):
                            L("unpicklable.txt", "%s: %s" % (k, repr(ex2)[:160]))
            L("save_errors.txt", "%s: %s | %s" % (name, repr(e)[:120], traceback.format_exc().replace(chr(10), " / ")[-700:]))
    last_neg = {}
    def trace_neglect(name):
        if os.environ.get("STRESS_TRACE") != str(stat.get("run")):
            return
        cur = dict(renpy.store.neglect)
        if cur != last_neg:
            L("trace.txt", "run=%s before %-28s neglect=%s ignored=%s fights=%s" % (stat.get("run"), name, cur, getattr(renpy.store, "ignored", "?"), getattr(renpy.store, "x_fights", "?")))
            last_neg.clear(); last_neg.update(cur)
    def log_label(name, abnormal):
        stat["labels"] += 1
        if name == "neglect_interrupt":
            stat["ints"] += 1
        trace_neglect(name)
        if stat["labels"] > LABEL_CAP and not stat["runaway"]:
            stat["runaway"] = True
            L("runaway.txt", "run label cap hit at %s (route=%s focus=%s)" % (name, getattr(renpy.store, "route", "?"), policy["focus"]))
            raise Exception("runaway loop suspected near label " + name)
        if want_save(name):
            try_save(name)
        if name in ("ending_no_club", "ending_mixed", "collapse_ending") or name.startswith("act3_"):
            S0 = renpy.store
            L("dispatch.txt", "run=%s policy=%s at=%s fights=%s cold=%s neglect=%s" % (stat.get("run"), policy["pair"] or policy["focus"] or "random", name, S0.x_fights, len([g for g in S0.girls if S0.neglect.get(g, 0) >= 4]), dict(S0.neglect)))
        if name in ("act1_end", "act2_open") or name.startswith("act3_"):
            L("neglect.txt", "run=%s focus=%s at %s neglect=%s hits=%d miss=%d" % (stat.get("run"), policy["focus"], name, dict(renpy.store.neglect), stat["focus_hits"], stat["focus_miss"]))
        if name.startswith("act3_"):
            S = renpy.store
            stat["cold"] = len([g for g in S.girls if S.neglect.get(g, 0) >= 4])
        if name.startswith("ending_") or name == "collapse_ending":
            stat["ending"] = name
    config.label_callback = log_label
    def _stress_noquit():
        pass
    afr_quit_game = _stress_noquit
    # an ending can finish a run without raising, so the title helps too
    _real_end_titles = []

# --- static runtime checks and corrupt-persistent checks live in functions, so they leave nothing in the saved game state
init 6 python:
    def stress_static_fn():
        bad = []
        for g in ("sayori", "natsuki", "yuri", "monika"):
            for i in range(1, 12):
                if not renpy.has_label("%s_ch%d" % (g, i)):
                    bad.append("%s_ch%d" % (g, i))
            for nm in ("act3_" + g, g + "_after", g + "_dark_bridge", g + "_meta_open"):
                if not renpy.has_label(nm):
                    bad.append(nm)
        for g, d in afr_end_labels.items():
            for key, lbl in d.items():
                if not renpy.has_label(lbl):
                    bad.append("end_label %s/%s -> %s" % (g, key, lbl))
        for nm in ("ending_no_club", "ending_ledger_closed", "ending_mixed", "collapse_ending", "afr_you_left", "afr_welcome_back",
                   "ending_shared_same", "ending_shared_chair", "ending_shared_room"):
            if not renpy.has_label(nm):
                bad.append(nm)
        L("static.txt", "missing labels: %s" % (bad if bad else "none"))

    def stress_persistent_fn():
        junk = [None, "x", 5, 3.5, True, {}, [], ["Isolation", 7, None], {"a": 1}, ("t",), set(["x"])]
        fields = ["afr_endings", "afr_attn_totals", "afr_runs", "afr_left_pending", "afr_left_who", "afr_door_open", "afr_notices_seen", "afr_censored", "playername"]
        calls = [
            ("mark", lambda: afr_mark_ending("Isolation")),
            ("seen", lambda: afr_ending_seen("Isolation")),
            ("found", lambda: afr_endings_found()),
            ("has_seen", lambda: afr_has_seen("Isolation")),
            ("all_seen", lambda: afr_all_seen()),
            ("true_ready", lambda: afr_true_ready()),
            ("title_visible", lambda: afr_title_visible("Isolation")),
            ("log_run", lambda: (setattr(renpy.store, "afr_run_logged", False), afr_log_run())),
            ("no_club_ready", lambda: afr_no_club_ready()),
        ]
        fails = []
        saved = dict((f, getattr(persistent, f, None)) for f in fields)
        for f in fields:
            for j in junk:
                setattr(persistent, f, j)
                for label_name, fn in calls:
                    try:
                        fn()
                    except Exception as e:
                        fails.append("%s=%r %s -> %s" % (f, j, label_name, repr(e)[:80]))
            setattr(persistent, f, saved[f])
        L("persistent.txt", "corrupt-persistent failures: %d" % len(fails))
        seen_msgs = set()
        for x in fails:
            key = x.split(" -> ")[0].split("=")[0] + " -> " + x.split(" -> ")[1]
            if key not in seen_msgs:
                seen_msgs.add(key)
                L("persistent.txt", "  " + x)

label splashscreen:
    $ _preferences.transitions = 0
    $ renpy.transition = lambda *a, **k: None
    $ renpy.exports.with_statement = lambda *a, **k: None
    $ renpy.with_statement = lambda *a, **k: None
    $ config.developer = True
    $ stress_static_fn()
    $ stress_persistent_fn()
    $ run = int(os.environ.get("STRESS_RUN_START", "0"))
    $ gc.collect()
    $ base_rss = rss_kb()
    $ L("metrics.txt", "run focus aware route ending words labels secs rss_mb gc_objs log_len saves_ok saves_bad save_kb cold ints")
    while run < RUNS:
        python:
            random.seed(run)
            p = run % 10
            policy["focus"] = [None, "sayori", "natsuki", "yuri", "monika"][p] if p < 5 else None
            policy["pair"] = [("sayori", "natsuki"), ("natsuki", "yuri"), ("yuri", "monika"), ("monika", "sayori"), ("sayori", "yuri")][p - 5] if p >= 5 else None
            policy["aware"] = (run // 10) % 2 == 1
            if os.environ.get("STRESS_POLICY") == "random":
                policy["focus"] = None
                policy["pair"] = None
            if os.environ.get("STRESS_ONLY_PAIR"):
                policy["focus"] = None
                policy["pair"] = tuple(os.environ["STRESS_ONLY_PAIR"].split(","))
            words[0] = 0
            stat["run"] = run
            for k in ("labels", "saves_ok", "saves_bad", "save_max", "cold", "focus_hits", "focus_miss", "ints"):
                stat[k] = 0
            stat["ending"] = ""
            stat["runaway"] = False
            t0 = time.time()
        if os.environ.get("STRESS_STEER") == "1":
            call steer_run
        else:
            call start
        python:
            gc.collect()
            L("metrics.txt", "%d %s %d %s %s %d %d %.1f %.1f %d %d %d %d %d %d %d" % (
                run, policy["focus"] or ("+".join(policy["pair"]) if policy["pair"] else "random"), int(policy["aware"]), getattr(renpy.store, "route", "?"), stat["ending"],
                words[0], stat["labels"], time.time() - t0, rss_kb() / 1024.0, len(gc.get_objects()),
                len(renpy.game.log.log), stat["saves_ok"], stat["saves_bad"], stat["save_max"] // 1024, stat["cold"], stat["ints"]))
            run += 1
    python:
        L("done.txt", "completed %d runs" % run)
        renpy.quit()
