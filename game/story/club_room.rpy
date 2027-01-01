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

    # Twelve lines about the mood of the room, chosen by who has been left and how many girls are cold.
    # {left} and {cold} are filled in with real names. The first week is "calm"; after that the room stops looking like it.
    afr_room_mood_lines = {
        "calm": [
            "The room smells of tea and pencil shavings. Somebody has left the window cracked, and last week's bunting is still up. It's an ordinary afternoon, and I think I'd forgotten those could feel like something.",
            "Everyone's sitting where they usually sit, and nobody keeps glancing at the door. It's such a small thing that I only notice it because I think it might not last.",
        ],
        "one_cold": [
            "{cold} is here, and perfectly polite. It's the politeness I notice. She says hello at the same volume she always does, but she's stopped waiting for me to answer.",
            "All the chairs are pulled up to the table except {cold}'s, which sits an inch back. I can't tell whether that's an accident.",
        ],
        "many_cold": [
            "Nobody's fighting. Nobody's talking, either. Two people are being very careful not to look at me, and I think I'd rather they were shouting.",
            "The room goes quiet in layers when I come in: the pens first, then the chairs, then the girls. It takes a second for anyone to start again.",
        ],
        "one_left": [
            "{left} is still in the club. She sits in her usual place and says hello as if she's reading it off a card. It's so much worse than being ignored, and I'm not sure what I expected her to do.",
            "It feels like the second week of a term, when the timetable has settled and everyone has quietly decided where they'll sit. {left} has decided. It isn't beside me.",
            "{left} laughs at something, and it's the right laugh at the right moment, and it doesn't turn toward me once. I think she's practised it.",
        ],
        "many_left": [
            "Two places at the table have gone cold, and nobody's put a bag on either. The room has stopped trying to look like the first week. I think it's stopped trying to look like anything.",
            "There's more space in the room than there ought to be. It isn't that anyone's missing. It's that everyone leaves a gap around me, a polite sort of gap.",
        ],
        "left_cold": [
            "{left} hasn't looked at me once, and {cold} hasn't looked at anyone else. I can feel both of them without turning round, the way you can feel the heat from two different windows.",
        ],
    }

    def afr_room_mood():
        """One line about how the room feels, from who has been left and who is cold. Returns (weight, text) or None."""
        left = list(left_girls)
        cold = [g for g in girls if g not in left and neglect[g] >= 3]
        cold.sort(key=lambda g: -neglect[g])
        if left and cold:
            key = "left_cold"
        elif len(left) >= 2:
            key = "many_left"
        elif left:
            key = "one_left"
        elif len(cold) >= 2:
            key = "many_cold"
        elif cold:
            key = "one_cold"
        else:
            key = "calm"
        text = renpy.random.choice(afr_room_mood_lines[key])
        text = text.replace("{left}", afr_gname[left[-1]] if left else "").replace("{cold}", afr_gname[cold[0]] if cold else "")
        return (1 if key == "calm" else 3, text)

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
        pool.append(afr_room_mood())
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
