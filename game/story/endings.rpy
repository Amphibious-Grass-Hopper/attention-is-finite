# Endings: the selector and the rules for which ending a run gets. The plan is docs/endings_plan.md.
# Section 3 there is the check order this file follows.
# The list of all 42 endings, the record in persistent.afr_endings and the main-menu screen are in
# endings_gallery.rpy. A title given to afr_end(...) has to match a title in that list.

default x_fights = 0

init python:
    afr_meta_titles = {
        "sayori": ["Meta: The Next One", "Meta: While You're Looking", "Meta: A Quiet Morning"],
        "natsuki": ["Meta: One Shelf", "Meta: Labelled", "Meta: Both Keys"],
        "yuri": ["Meta: Held Open", "Meta: Five Cups", "Meta: Turned Toward The Room"],
        "monika": ["Meta: Partnership", "Meta: Honest Minutes", "Meta: Adjourned"],
    }

    # The main dark ending of each girl. A hidden dark ending needs this one seen first.
    afr_dark1_title = {
        "sayori": "Possessive Bad",
        "natsuki": "Exactly Enough Room",
        "yuri": "Together In The Dark",
        "monika": "Tick The Box",
    }

    # Label of each ending, by girl and key. A label that does not exist yet is skipped by the selector.
    afr_end_labels = {}
    for _g, _stem in (("sayori", "sayori"), ("natsuki", "natsuki"), ("yuri", "yuri"), ("monika", "monika")):
        afr_end_labels[_g] = {
            "good2": "ending_%s_good2" % _stem,
            "dark2": "ending_%s_dark2" % _stem,
            "hid_a": "ending_%s_hid_a" % _stem,
            "hid_b": "ending_%s_hid_b" % _stem,
            "meta_steady": "ending_%s_meta_steady" % _stem,
            "meta_crossed": "ending_%s_meta_crossed" % _stem,
            "meta_quiet": "ending_%s_meta_quiet" % _stem,
        }
    afr_end_labels["sayori"].update({"good1": "ending_sayori_good", "dark1": "ending_sayori_bad"})
    afr_end_labels["natsuki"].update({"good1": "ending_natsuki_good", "dark1": "ending_natsuki_bad"})
    afr_end_labels["yuri"].update({"good1": "ending_yuri_together", "dark1": "ending_yuri_dark", "dark2": "ending_yuri_bad"})
    afr_end_labels["monika"].update({"good1": "ending_monika_partner", "dark1": "ending_monika_bad"})

    # ----- the record (the list itself is kept by endings_gallery.rpy) -----
    def afr_has_seen(title):
        return afr_ending_seen(title)

    def afr_all_seen():
        """Every ending except the last one, You Left."""
        return all(afr_ending_seen(e[0]) for e in afr_ending_catalog if e[0] != "You Left")

    def afr_true_ready():
        """A meta ending seen from each of the four girls."""
        return all(any(afr_has_seen(t) for t in afr_meta_titles[g]) for g in girls)

    # ----- the state tests (plan section 3) -----
    def afr_cold_others(g):
        return [x for x in girls if x != g and neglect[x] >= 4]

    def afr_hollow(g):
        """Two or more other girls are cold or have left."""
        return len([x for x in girls if x != g and (neglect[x] >= 4 or x in left_girls)]) >= 2

    def afr_kept_to(g):
        """At least one promise to her kept and none broken."""
        return afr_promise_state(g) == "kept"

    def afr_has_keepsake(g):
        return len(keepsakes[g]) > 0

    def afr_heard_any(g):
        return any(p["id"] in gp_seen for p in afr_gpoems[g])

    def afr_avail(g, key):
        return renpy.has_label(afr_end_labels[g][key])

    # Extra conditions that belong to one route (a scene she must have had, and so on).
    # key: (girl, ending key) -> function returning True or False. Filled in beside each route's endings.
    afr_extra_conds = {}

    def afr_extra(g, key):
        f = afr_extra_conds.get((g, key))
        return True if f is None else bool(f())

    def afr_cond_hid_a(g):
        if not (afr_kept_to(g) and afr_has_keepsake(g) and afr_heard_any(g) and not afr_cold_others(g)):
            return False
        if g == "sayori" and left_girls:
            return False
        return afr_extra(g, "hid_a")

    def afr_cond_hid_b(g):
        if not afr_has_seen(afr_dark1_title[g]):
            return False
        if g == "yuri":
            ok = noticed >= 25 and aware >= 10
        elif g == "monika":
            ok = control + 2 >= 8 and aware >= 12
        else:
            ok = control + 2 >= 8 and len(left_girls) >= 2
        return ok and afr_extra(g, "hid_b")

    def afr_cond_good2(g):
        ok = afr_kept_to(g) and control < 5 and not afr_cold_others(g)
        return ok and afr_extra(g, "good2")

    def afr_dark_a(g):
        """The share answer turns dark: control, or a route's closed stance with some control."""
        if control >= 6:
            return True
        if g == "natsuki" and n10_stance == "keep" and control >= 4:
            return True
        if g == "yuri" and y10_stance == "closed" and control >= 4:
            return True
        return False

    def afr_ending_key(g, answer):
        """Which ending this answer leads to. answer is "A" (share), "B" (only her) or "C" (as yourself)."""
        if answer == "C":
            if len(switches) >= 1:
                key = "meta_crossed"
            elif aware >= 12 or noticed >= 25:
                key = "meta_quiet"
            else:
                key = "meta_steady"
            return key if afr_avail(g, key) else "meta_old"
        if answer == "A":
            if afr_avail(g, "hid_a") and afr_cond_hid_a(g):
                return "hid_a"
            if afr_dark_a(g):
                return "dark1"
            if g != "yuri" and afr_avail(g, "dark2") and afr_hollow(g) and afr_extra(g, "dark2"):
                return "dark2"
            return "good1"
        # answer B
        if afr_avail(g, "hid_b") and afr_cond_hid_b(g):
            return "hid_b"
        if afr_avail(g, "good2") and afr_cond_good2(g):
            return "good2"
        if g == "yuri":
            return "dark2"
        if afr_avail(g, "dark2") and noticed >= 25 and afr_extra(g, "dark2"):
            return "dark2"
        return "dark1"

# ---------------------------------------------------------------
# One call from the end of chapter 11: the answer has been spoken, now play the ending it leads to.
# The +2 to control is added only when the result is a dark ending, so "only her" can be healthy.
# ---------------------------------------------------------------
label afr_final(g, answer):
    $ afr_k = afr_ending_key(g, answer)
    if afr_k == "meta_old":
        call expression ("ending_%s_true" % g)
        return
    if answer == "B" and afr_k in ("dark1", "dark2", "hid_b"):
        $ control += 2
    if answer == "A" and afr_k == "dark1" and renpy.has_label("%s_dark_bridge" % g):
        call expression ("%s_dark_bridge" % g)
    call expression afr_end_labels[g][afr_k]
    return

# The greyed "Close the game" line in the last question. It does nothing until every other ending has been seen.
label afr_close_try(g):
    if afr_all_seen() and renpy.has_label("afr_you_left"):
        call afr_you_left(g)
    else:
        "I reach for the corner of the screen. The small grey button is there, and it doesn't do anything."
        "Not yet. It isn't unkind about it. It sounds like someone waiting for a kettle."
    return
