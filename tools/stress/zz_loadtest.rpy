# Load roundtrip test. Inert unless STRESS_LOADTEST=1 is set. TEST ONLY: never ship this file.
# Per run: save at one checkpoint, play on for a few more, then load that save and check the
# game state is exactly what it was, and that the run still reaches an ending afterwards.
init 7 python:
    import os, random as _rnd
    if os.environ.get("STRESS_LOADTEST"):
        import sys as _sys, types as _types
        _ltmod = _sys.modules.setdefault("stress_lt_state", _types.ModuleType("stress_lt_state"))
        _ltmod.lt = {"run": None, "state": "idle", "ckpt": 0, "target": 1, "snap": None, "name": None, "since": 0, "need": 3}
        LT_SKIP = set(["policy", "stat", "words", "run", "t0", "p", "base_rss", "last_neg", "swc", "a1"])
        def lt_norm(v):
            if isinstance(v, dict):
                return ("d", sorted((repr(k), lt_norm(x)) for k, x in v.items()))
            if isinstance(v, (set, frozenset)):
                return ("s", sorted(repr(x) for x in v))
            if isinstance(v, (list, tuple)):
                return ("l", [lt_norm(x) for x in v])
            return repr(v)
        def lt_snapshot():
            snap = {}
            for k, v in list(vars(renpy.store).items()):
                if k.startswith("_") or k in LT_SKIP or callable(v) or isinstance(v, type):
                    continue
                if isinstance(v, (bool, int, float, str, type(None), list, dict, set, tuple)):
                    try:
                        snap[k] = repr(lt_norm(v))
                    except Exception:
                        pass
            return snap
        _lt_orig = config.label_callback
        def lt_cb(name, abnormal):
            st = _ltmod.lt
            cur_run = stat.get("run")
            if st["run"] != cur_run and st["state"] != "verify":
                st.update({"run": cur_run, "state": "idle", "ckpt": 0, "target": 1 + (cur_run * 7) % 5, "snap": None, "name": None, "since": 0})
            if st["state"] == "verify":
                st["state"] = "verified"
                now = lt_snapshot()
                lost = sorted(k for k in st["snap"] if k not in now)
                changed = [k for k in st["snap"] if k in now and now[k] != st["snap"][k]]
                st["lost"] = lost
                L("loadtest.txt", "run=%s loaded save from %s: %d variables missing after load %s; %d of %d changed value (changes since the last rollback checkpoint are replayed, so a few are normal)" % (cur_run, st["name"], len(lost), lost[:8], len(changed), len(st["snap"])))
            elif want_save(name):
                if st["state"] == "idle":
                    st["ckpt"] += 1
                    if st["ckpt"] == st["target"]:
                        st["snap"] = lt_snapshot()
                        st["name"] = name
                        try:
                            renpy.checkpoint()
                            renpy.save("lt")
                            st["state"] = "saved"
                        except Exception as e:
                            L("loadtest.txt", "run=%s SAVE FAILED at %s: %r" % (cur_run, name, e))
                            st["state"] = "failed"
                elif st["state"] == "saved":
                    st["since"] += 1
                    if st["since"] >= st["need"]:
                        st["state"] = "verify"
                        renpy.load("lt")
            return _lt_orig(name, abnormal)
        config.label_callback = lt_cb
