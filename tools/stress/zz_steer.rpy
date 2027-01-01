# Steered scenarios. TEST ONLY. Lives in tools/stress, never in game/.
# Each scenario sets the state that opens one ending, plays from that decision and records which labels ran.
# Run with tools/stress/run_steer.sh. A random bot almost never reaches these.
init 9 python:
    import sys, types, copy

    _steer = types.ModuleType("steer_mod")
    sys.modules["steer_mod"] = _steer
    _steer.base = None
    _steer.labels = []
    _steer.cur = None
    _steer.skip = set(["run", "stat", "policy", "words", "RUNS", "base_rss", "t0", "afr_testing"])
    _steer.simple = (int, float, str, bool, type(None), list, dict, tuple, set)

    def _P(**kw):
        return kw

    # kind: final (festival answer), peel (earned before the question), switch, close, label, pycheck
    # set: variables to set. kept/keep/poem: girls who get a kept promise, a keepsake, a heard poem.
    # seen: ending titles recorded as seen. all_seen: girls whose endings (except the true one) are all seen.
    _steer.scen = [
        # ---- Sayori
        _P(name="sayori good 2 (A, someone left, promise kept)", kind="final", g="sayori", ans="A", set=_P(left_girls=["natsuki"], left_state={"natsuki": "gentle"}, switches=[("natsuki", "sayori", 5)]), kept=["sayori"], keep=["sayori"], expect="ending_sayori_good2"),
        _P(name="sayori hidden gentle (peel)", kind="peel", g="sayori", set=_P(), kept=["sayori"], keep=["sayori"], poem=["sayori"], expect="ending_sayori_hid_a"),
        _P(name="sayori hidden dark (B, control 6, two left, saw dark 1)", kind="final", g="sayori", ans="B", set=_P(control=6, left_girls=["natsuki", "yuri"], switches=[("natsuki", "sayori", 4), ("yuri", "sayori", 6)]), seen=["Possessive Bad"], expect="ending_sayori_hid_b"),
        _P(name="sayori meta crossed (C, switched once)", kind="final", g="sayori", ans="C", set=_P(left_girls=["natsuki"], switches=[("natsuki", "sayori", 5)]), expect="ending_sayori_meta_crossed"),
        _P(name="sayori meta quiet (C, everything else seen)", kind="final", g="sayori", ans="C", set=_P(), all_seen=["sayori"], expect="ending_sayori_meta_quiet"),
        _P(name="sayori A with control 6 (dark bridge)", kind="final", g="sayori", ans="A", set=_P(control=6), expect="sayori_dark_bridge"),
        # ---- Natsuki
        _P(name="natsuki hidden gentle (peel)", kind="peel", g="natsuki", set=_P(n10_stance="share", n11_counsellor=True), kept=["natsuki"], keep=["natsuki"], poem=["natsuki"], expect="ending_natsuki_hid_a"),
        _P(name="natsuki hidden dark (B, control 6, two left, saw dark 1)", kind="final", g="natsuki", ans="B", set=_P(control=6, left_girls=["sayori", "yuri"], switches=[("sayori", "natsuki", 4), ("yuri", "natsuki", 6)]), seen=["Exactly Enough Room"], expect="ending_natsuki_hid_b"),
        _P(name="natsuki meta crossed (C, froze at the gate)", kind="final", g="natsuki", ans="C", set=_P(n11_gate="froze"), expect="ending_natsuki_meta_crossed"),
        _P(name="natsuki meta quiet (C, everything else seen)", kind="final", g="natsuki", ans="C", set=_P(), all_seen=["natsuki"], expect="ending_natsuki_meta_quiet"),
        _P(name="natsuki A with control 6 (dark bridge)", kind="final", g="natsuki", ans="A", set=_P(control=6), expect="natsuki_dark_bridge"),
        # ---- Yuri
        _P(name="yuri together (A)", kind="final", g="yuri", ans="A", set=_P(), expect="ending_yuri_together"),
        _P(name="yuri bad (B, control low)", kind="final", g="yuri", ans="B", set=_P(control=2), expect="ending_yuri_bad"),
        _P(name="yuri hidden gentle (peel)", kind="peel", g="yuri", set=_P(y11_stairs_choice="stood", y10_stance="open"), kept=["yuri"], keep=["yuri"], poem=["yuri"], expect="ending_yuri_hid_a"),
        _P(name="yuri hidden dark (B, saw dark 1, noticed 25, aware 10)", kind="final", g="yuri", ans="B", set=_P(noticed=25, aware=10), seen=["Together In The Dark"], expect="ending_yuri_hid_b"),
        _P(name="yuri meta crossed (C, closed stance)", kind="final", g="yuri", ans="C", set=_P(y10_stance="closed"), expect="ending_yuri_meta_crossed"),
        _P(name="yuri meta quiet (C, everything else seen)", kind="final", g="yuri", ans="C", set=_P(), all_seen=["yuri"], expect="ending_yuri_meta_quiet"),
        _P(name="yuri A with control 6 (dark bridge)", kind="final", g="yuri", ans="A", set=_P(control=6), expect="yuri_dark_bridge"),
        # ---- Monika
        _P(name="monika hidden gentle (peel)", kind="peel", g="monika", set=_P(m10_door="open"), kept=["monika"], keep=["monika"], poem=["monika"], expect="ending_monika_hid_a"),
        _P(name="monika meta quiet (C, everything else seen)", kind="final", g="monika", ans="C", set=_P(), all_seen=["monika"], expect="ending_monika_meta_quiet"),
        _P(name="monika A with control 6 (dark bridge)", kind="final", g="monika", ans="A", set=_P(control=6), expect="monika_dark_bridge"),
        # ---- shared and special
        _P(name="leave Yuri (switch to Sayori)", kind="switch", g="yuri", new="sayori", set=_P(), expect="leave_yuri"),
        _P(name="shared room ending plays", kind="label", g="sayori", lbl="ending_shared_room", set=_P(), expect="ending_shared_room"),
        _P(name="shared room is offered (two switches, nobody cold)", kind="pycheck", g="monika", set=_P(switches=[("sayori", "natsuki", 3), ("natsuki", "yuri", 6)], left_girls=["sayori", "natsuki"]), expect="room"),
        _P(name="close the game after everything (you left)", kind="close", g="sayori", set=_P(), all_seen_everyone=True, expect="afr_you_left"),
        _P(name="welcome back screen", kind="label", g="sayori", lbl="afr_welcome_back", set=_P(), expect="afr_welcome_back"),
        _P(name="collapse, say their names", kind="label", g="sayori", lbl="ending_collapse_named_line", set=_P(), expect="ending_collapse_named_line"),
        _P(name="collapse, keep not noticing", kind="label", g="sayori", lbl="ending_collapse_one_line", set=_P(), expect="ending_collapse_one_line"),
        _P(name="collapse named (gallery label)", kind="label", g="sayori", lbl="ending_collapse_named", set=_P(), expect="ending_collapse_named"),
        _P(name="collapse one (gallery label)", kind="label", g="sayori", lbl="ending_collapse_one", set=_P(), expect="ending_collapse_one"),
    ]

    def steer_prepare(i):
        S = renpy.store
        if _steer.base is None:
            _steer.base = {}
            for k, v in list(vars(S).items()):
                if k.startswith("_") or k in _steer.skip or not isinstance(v, _steer.simple):
                    continue
                _steer.base[k] = copy.deepcopy(v)
        for k in list(vars(S).keys()):
            v = getattr(S, k)
            if k not in _steer.base and not k.startswith("_") and k not in _steer.skip and isinstance(v, _steer.simple):
                try:
                    delattr(S, k)
                except Exception:
                    pass
        for k, v in _steer.base.items():
            setattr(S, k, copy.deepcopy(v))
        persistent.afr_endings = []
        sc = _steer.scen[i]
        g = sc["g"]
        S.route = g
        S.afr_route_box = g
        for k in S.girls:
            S.attention[k] = 12 if k == g else 5
        for k, v in sc["set"].items():
            setattr(S, k, copy.deepcopy(v))
        for k in sc.get("kept", []):
            S.promises.append({"girl": k, "key": "t", "what": "the test promise", "ch": 5, "att0": 3, "need": 1, "state": "kept"})
        for k in sc.get("keep", []):
            S.keepsakes[k] = ["a test keepsake"]
        for k in sc.get("poem", []):
            S.gp_seen.append(S.afr_gpoems[k][0]["id"])
        for t in sc.get("seen", []):
            afr_mark_ending(t)
        for k in sc.get("all_seen", []):
            locked = S.afr_true_title[k]
            for e in S.afr_ending_catalog:
                if e[1] == k.capitalize() and e[0] != locked:
                    afr_mark_ending(e[0])
        if sc.get("all_seen_everyone"):
            for e in S.afr_ending_catalog:
                if e[0] != "You Left":
                    afr_mark_ending(e[0])
        _steer.labels = []
        _steer.cur = i
        L("steer_current.txt", "%d" % i)
        return sc

    def steer_result(i, extra=""):
        sc = _steer.scen[i]
        got = sc["expect"] in _steer.labels or extra == sc["expect"]
        ends = [x for x in _steer.labels if x.startswith("ending_") or x.endswith("_dark_bridge") or x in ("leave_yuri", "afr_you_left", "afr_welcome_back")]
        L("steer.txt", "%s | %s | expected %s | ran %s" % ("OK  " if got else "MISS", sc["name"], sc["expect"], ",".join(ends[:6]) or "(no ending label)"))

    def steer_exc(short, full, traceback_fn):
        try:
            sc = _steer.scen[_steer.cur] if _steer.cur is not None else None
            L("steer.txt", "CRASH | %s | %s" % (sc["name"] if sc else "?", " / ".join(str(short).split("\n")[-3:])[:280]))
        except Exception:
            pass
        import os
        os._exit(3)

    config.exception_handler = steer_exc
    _steer_prev_cb = config.label_callback

    def _steer_label(name, abnormal):
        _steer.labels.append(name)
        if _steer_prev_cb:
            _steer_prev_cb(name, abnormal)

    config.label_callback = _steer_label

label steer_run:
    $ steer_sc = steer_prepare(run)
    if steer_sc["kind"] == "final":
        call afr_final(steer_sc["g"], steer_sc["ans"])
    elif steer_sc["kind"] == "peel":
        $ steer_k = afr_peel(steer_sc["g"])
        if steer_k:
            call afr_play(steer_sc["g"], steer_k, "")
        else:
            $ L("steer.txt", "NOTE | peel gave nothing for %s" % steer_sc["name"])
    elif steer_sc["kind"] == "switch":
        call switch_execute(steer_sc["new"])
    elif steer_sc["kind"] == "close":
        call afr_close_try(steer_sc["g"])
    elif steer_sc["kind"] == "pycheck":
        $ steer_got = afr_shared_ready("yuri")
        $ steer_result(run, steer_got or "none")
        return
    else:
        call expression steer_sc["lbl"]
    $ steer_result(run)
    return
