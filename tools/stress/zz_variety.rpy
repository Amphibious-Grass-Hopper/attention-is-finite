# Variety logging. TEST ONLY. Lives in tools/stress, never in game/.
# Records every renpy.random.choice pick (which pool, which entry) and every label visited, per run,
# so variety_report.py can show which lines, scenes and interrupts barely ever appear.
init 8 python:
    import os

    def _v_run():
        try:
            return renpy.store.stat.get("run")
        except Exception:
            return "?"

    _v_orig_choice = renpy.random.choice

    def _v_choice(seq):
        pick = _v_orig_choice(seq)
        try:
            items = list(seq)
            if len(items) > 1:
                try:
                    fl = renpy.get_filename_line()
                    key = "%s:%s" % (os.path.basename(fl[0]), fl[1])
                except Exception:
                    key = "?"
                idx = items.index(pick) if pick in items else -1
                renpy.store.L("variety.txt", "%s|%s|%d|%d|%s" % (_v_run(), key, len(items), idx, str(pick).replace("\n", " ")[:70]))
        except Exception:
            pass
        return pick

    renpy.random.choice = _v_choice

    _v_prev_cb = config.label_callback

    def _v_label(name, abnormal):
        try:
            renpy.store.L("variety_labels.txt", "%s|%s" % (_v_run(), name))
        except Exception:
            pass
        if _v_prev_cb:
            _v_prev_cb(name, abnormal)

    config.label_callback = _v_label
