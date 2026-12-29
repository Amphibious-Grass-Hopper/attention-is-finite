# The club room reacts to what you have done. `call club_room_look` adds up to a few details to the scene that is already
# showing (never a scene change), and dims or chills the room as girls are left or ignored. Everything comes from
# real state: left_girls, neglect, the poems that were shared (gp_seen), keepsakes you were given, and the glitch level.

default room_last = []

init python:
    afr_room_props = {
        "sayori": {
            "left": ["Sayori's chair is pushed in square to the desk, which she never does. The biscuit tin on the shelf has its lid on tight.",
                "The window seat has nothing on it. No cardigan, no crumbs. It looks like a seat in a photograph of a room, and I find I keep glancing at it, as if she might have just stepped out."],
            "neglect": ["Sayori's desk is covered in tiny drawn stars, rows of them, filling the corners of her notebook margin.",
                        "There is a sweet wrapper on Sayori's desk, flattened and folded into a square, then a second one beside it, then a third."],
        },
        "natsuki": {
            "left": ["The manga shelf has its spines turned neatly outward. Natsuki's pink pen pot is gone from the end of the table.",
                "Natsuki's corner is clean. Not tidy-clean. Wiped-down clean, like a place that has been cleared for someone to come back to, or not."],
            "neglect": ["Natsuki has stacked her manga into a low wall on her side of the table. I can't see over it from where I sit, and I can't tell if that's on purpose.",
                        "There's a cupcake liner on Natsuki's desk, folded in half, then half again, then half again, as small as it will go."],
        },
        "yuri": {
            "left": ["Yuri's cup is upside down on the drying rack, and nobody has touched it. Her candle has burned down to a stub and gone out.",
                "The chair by the bookshelves has a book left on it, face down, open, as if she meant to come back for the next page."],
            "neglect": ["The candle on Yuri's side of the room has burned very low. She's trimmed the wick twice, from the look of it.",
                        "Yuri has turned her chair a few degrees so that it faces the wall instead of the room."],
        },
        "monika": {
            "left": ["The whiteboard has the week's rota written out in Monika's perfect hand, with a gap where a name should go, and a small clean smear where one has been wiped off.",
                "The club president's chair has been pushed back a little too far. It makes the front of the room look larger."],
            "neglect": ["Monika's planner is open on her desk at today's date. In the margin, in very small neat letters, there's a column of tally marks.",
                        "Everything on Monika's side of the room is aligned to the edge of her desk. She has measured it, I think."],
        },
    }

    afr_room_glitch = [
        "The clock on the wall is a beat behind the clock on my phone. When I look again it has caught up, and I'm not sure which one moved.",
        "Through the window it's the same cloud as yesterday, the same shape, in the same place, and I have the feeling someone forgot to change it.",
        "For a second the whiteboard has a column of names on it in a font I don't recognise. Then it's just a whiteboard.",
        "The room is quiet in a way that has an edge, as though something has stopped to listen.",
    ]

    afr_room_festival = [
        "The paper lanterns turn very slightly, though there's no draught.",
        "One banner has come loose at a corner and nobody has re-taped it. It hangs there looking forgotten and a little brave.",
    ]

    def afr_gp_index():
        idx = {}
        for _g, _lst in afr_gpoems.items():
            for _p in _lst:
                idx[_p["id"]] = _p
        return idx

    def afr_room_notes(limit=3, festival=False):
        pool = []
        for g in girls:
            if g in left_girls:
                pool.append((3, renpy.random.choice(afr_room_props[g]["left"])))
            elif neglect[g] >= 3:
                pool.append((2, renpy.random.choice(afr_room_props[g]["neglect"])))
        idx = afr_gp_index()
        pinned = [idx[i] for i in gp_seen if i in idx]
        if pinned:
            p = renpy.random.choice(pinned)
            pool.append((2, "On the corkboard, a page is pinned with a red drawing pin: " + p["title"] + ". Somebody has underlined one line in pencil: " + p["q1"]))
        held = [(g, k) for g in girls for k in keepsakes[g]]
        if held:
            g, k = renpy.random.choice(held)
            pool.append((1, "I realise I'm still carrying " + k + " in my pocket. I don't think I ever decided to keep it close, but maybe I did."))
        if aware + ignored >= 6:
            pool.append((2, renpy.random.choice(afr_room_glitch)))
        if festival:
            pool.append((1, renpy.random.choice(afr_room_festival)))
        pool = [p for p in pool if p[1] not in room_last]
        renpy.random.shuffle(pool)
        pool.sort(key=lambda p: -p[0])
        picked = [p[1] for p in pool[:limit]]
        room_last.extend(picked)
        del room_last[:-6]
        return picked

    def afr_room_shade():
        """How dark and how cold the room feels, from what has happened. Returns an RGBA colour string."""
        dark = min(0.38, 0.07 * len(left_girls) + 0.015 * min(ignored, 8) + 0.02 * sum(1 for g in girls if neglect[g] >= 3))
        if dark < 0.04:
            return None
        return "#10142a%02x" % int(dark * 255)

label club_room_look(limit=2, festival=False):
    $ room_shade = afr_room_shade()
    if room_shade:
        show expression Solid(room_shade) as roomdim zorder 1
    $ room_lines = afr_room_notes(limit, festival)
    $ room_i = 0
    while room_i < len(room_lines):
        $ room_text = room_lines[room_i]
        "[room_text]"
        $ room_i += 1
    return
