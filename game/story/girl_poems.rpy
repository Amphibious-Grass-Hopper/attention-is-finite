# The girl-poem event: one girl shares one of her own poems. The poem is drawn from her pool (girl_poems_data.rpy),
# never repeated until she has shared them all, and everything said afterwards is about that exact poem.

init 5 python:
    for _g, _lst in afr_gpoems.items():
        for _p in _lst:
            if not _p.get("keep"):
                raise Exception("girl poem %s has no keepsake" % _p["id"])
            for _k in ("q1", "q2"):
                if _p[_k] not in _p["text"]:
                    raise Exception("girl poem %s: %s is not a line of the poem" % (_p["id"], _k))
            for _k in ("say", "line", "light", "ask"):
                for _l in _p[_k]:
                    if ": " not in _l or _l.split(": ", 1)[0] not in ("1a", "1b", "1c", "1g", "1h", "1k", "1l", "1s", "1u", "1x", "2a", "2b", "2c", "2d", "2v", "4a", "4b", "4c", "4p", "4r", "4w", "5g", "5s", "3a", "3f"):
                        raise Exception("girl poem %s: bad reply %r" % (_p["id"], _l))

    def afr_gp_girl(use_route=True):
        """Who shares a poem. Girls you have left do not. Neglected girls are likelier, and so is the route girl once a route is chosen (not in Act 1)."""
        pool = [g for g in girls if g not in left_girls]
        if not pool:
            return None
        weights = [1 + neglect[g] + (2 if (use_route and g == route) else 0) for g in pool]
        roll = renpy.random.random() * sum(weights)
        for g, w in zip(pool, weights):
            roll -= w
            if roll <= 0:
                return g
        return pool[-1]

    def afr_gp_pick(g):
        pool = afr_gpoems[g]
        fresh = [p for p in pool if p["id"] not in gp_seen]
        return renpy.random.choice(fresh if fresh else pool)

    def afr_gp_says(g, lines):
        """Say lines of "expression: text" as that girl, showing the expression first."""
        who = {"sayori": store.s, "natsuki": store.n, "yuri": store.y, "monika": store.m}[g]
        for l in lines:
            ex, tx = l.split(": ", 1)
            renpy.show("%s %s" % (g, ex), at_list=[store.t11], zorder=2)
            who(tx)

label girl_poem_event(g):
    $ gp = afr_gp_pick(g)
    $ gp_q1 = gp["q1"]
    $ gp_mc_text = gp["mc"].replace("<q1>", gp["q1"])
    scene bg club_day
    with dissolve_scene_full
    $ gp_lead = gp["lead"]
    "[gp_lead]"
    $ renpy.show("%s %s" % (g, gp["say"][0].split(": ", 1)[0]), at_list=[t11], zorder=2)
    call afr_poem(g, gp["title"], gp["text"])
    $ renpy.show("%s %s" % (g, gp["say"][0].split(": ", 1)[0]), at_list=[t11], zorder=2)
    "[gp_mc_text]"
    $ afr_gp_says(g, gp["say"])
    menu:
        "'[gp_q1]' stayed with me.":
            mc "'[gp_q1]' That one stayed with me."
            $ afr_gp_says(g, gp["line"])
            $ attend(g, 2)
            $ neglect[g] = max(0, neglect[g] - 1)
            $ gp_keep = gp["keep"]
            "Before I go she presses [gp_keep] into my hand without a word, and closes my fingers over it."
            $ afr_give_keep(g, gp["keep"])
        "Tell her it's good.":
            mc "It's really good. I'd read it again."
            $ afr_gp_says(g, gp["light"])
            $ attend(g, 1)
        "Ask what it's about.":
            mc "What's it about?"
            $ afr_gp_says(g, gp["ask"])
            $ attend(g, 1)
            $ noticed += 1
    $ gp_seen.append(gp["id"])
    $ gp_events += 1
    $ gp_last = (g, gp["id"], gp["q1"])
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return

# Act 1 slot: one girl shares a poem. These do not count toward the Act 2 limit of four.
default gp_act1 = 0

label act1_poem_slot:
    $ gp_who = afr_gp_girl(False)
    if gp_who:
        call girl_poem_event(gp_who)
        $ gp_act1 = gp_events
    return
