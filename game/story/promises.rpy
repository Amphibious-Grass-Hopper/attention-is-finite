# Promises and keepsakes. Started in Act 2, paid off in Act 3.
#   Promise: a girl asks for something small. You can promise, say you will try, or say you can't. Two chapters later it
#   is checked against what you really did (did your attention to her rise enough?) and she answers for it.
#   Keepsake: when you answer a girl's poem with the line that stayed with you, she gives you a small thing from it.
# Act 3 reads both through the helper functions at the bottom of the python block.

default promises = []
default promises_count = 0
default keepsakes = {"sayori": [], "natsuki": [], "yuri": [], "monika": []}
default gp_today = False

init python:
    afr_promise_pool = {
        "sayori": [
            ("walk", "Walk home with me on Thursday. The long way, past the swings.", "the Thursday walk"),
            ("bakery", "Come to the bakery on Saturday morning. I'll buy the first bun.", "the Saturday bun"),
            ("lunch", "Sit by me at the festival lunch. Just ten minutes.", "the festival lunch"),
        ],
        "natsuki": [
            ("recipe", "Try the whole new recipe on Friday. Not just a nibble. All of it.", "the new recipe"),
            ("stay", "Don't leave early on Thursday. Just once. Stay till the end.", "staying till the end"),
            ("volume", "Read the volume I lent you and tell me which part you actually liked.", "the volume she lent me"),
        ],
        "yuri": [
            ("tea", "Stay for the whole of tea on Wednesday. I'll make enough for two.", "the whole of tea"),
            ("honest", "Read the poem I gave you properly, and tell me one honest thing about it.", "one honest thing"),
            ("station", "Walk with me to the station on Friday. My mother arrives at five.", "the station walk"),
        ],
        "monika": [
            ("meeting", "Come to the planning meeting on Thursday. I want your name on the rota.", "the Thursday meeting"),
            ("ten", "Give me ten minutes after club on Friday. Nothing on the agenda.", "ten minutes after club"),
            ("saturday", "Don't make plans for Saturday until you've spoken to me.", "keeping Saturday free"),
        ],
    }

    def afr_give_keep(g, what):
        if what not in keepsakes[g]:
            keepsakes[g].append(what)

    def afr_promise_due():
        """The oldest open promise that was made at least two chapters ago."""
        for p in promises:
            if p["state"] == "open" and act2_ch - p["ch"] >= 2:
                return p
        return None

    def afr_promise_open_count():
        return len([p for p in promises if p["state"] == "open"])

    def afr_promise_state(g):
        """What kind of promise-keeper you were to this girl: kept, broken, mixed or none."""
        k = len([p for p in promises if p["girl"] == g and p["state"] == "kept"])
        b = len([p for p in promises if p["girl"] == g and p["state"] == "broken"])
        if k and b:
            return "mixed"
        if k:
            return "kept"
        if b:
            return "broken"
        return "none"

    def afr_promise_totals():
        return (len([p for p in promises if p["state"] == "kept"]),
                len([p for p in promises if p["state"] == "broken"]))

    def afr_close_promises():
        """Settle every promise still open when Act 3 begins, by the same rule as promise_resolve."""
        for p in promises:
            if p["state"] == "open":
                p["state"] = "kept" if attention[p["girl"]] - p["att0"] >= p["need"] else "broken"

    def afr_festival_promise():
        """The girl you promised something on Day 8, or empty."""
        return d8_promise

label promise_ask(g):
    $ pr = renpy.random.choice(afr_promise_pool[g])
    $ pr_text = pr[1]
    scene bg club_day
    with dissolve_scene_full
    if g == "sayori":
        show sayori 1a zorder 2 at t11
        "Sayori catches my sleeve on the way out, so lightly that it takes me a second to notice she's holding on."
        s 1k "Can I ask you something small? It's tiny. It's a pocket-sized favour."
    elif g == "natsuki":
        show natsuki 1c zorder 2 at t11
        "Natsuki steps in front of me at the door, arms folded, as though she's been rehearsing standing there."
        n 5s "Hey. I need you to do something for me. And it's not a big deal, so don't make it one."
    elif g == "yuri":
        show yuri 1a zorder 2 at t11
        "Yuri's waiting by the shelves when I come in, holding her bag strap with both hands, a bit too tight."
        y 2a "Um. Could I ask you for something? It's very small. You can say no. I'd understand."
    else:
        show monika 1a zorder 2 at t11
        "Monika has been waiting at the end of the corridor for long enough that I wonder whether it was an accident. I decide it wasn't."
        m 1a "Do you have a minute? I'd like to ask you for something. Nothing dramatic."
    if g == "sayori":
        s 1a "[pr_text]"
    elif g == "natsuki":
        n 1c "[pr_text]"
    elif g == "yuri":
        y 1a "[pr_text]"
    else:
        m 1a "[pr_text]"
    menu:
        "Promise.":
            mc "I promise."
            $ promises.append({"girl": g, "key": pr[0], "what": pr[2], "ch": act2_ch, "att0": attention[g], "need": 2, "state": "open"})
            $ attend(g, 1)
            if g == "sayori":
                s 4a "Really? Oh. Okay. I'll remember it. I'll remember it twice."
            elif g == "natsuki":
                n 5s "...Fine. Good. Just remember you said it."
            elif g == "yuri":
                y 1u "Thank you. I'll... I'll hold you to it, gently."
            else:
                m 1k "Wonderful. I'll write it down. It will be in the planner by tonight."
        "Say you'll try.":
            mc "I'll try. I really will."
            $ promises.append({"girl": g, "key": pr[0], "what": pr[2], "ch": act2_ch, "att0": attention[g], "need": 1, "state": "open"})
            if g == "sayori":
                s 1x "Trying counts. Hehe. It counts a bit."
            elif g == "natsuki":
                n 1l "'Try.' Right. Great. Everyone tries."
            elif g == "yuri":
                y 2a "That's... that's okay. Thank you for being honest about it."
            else:
                m 2b "Trying. Mm. I appreciate the honesty. I'll pencil it in, and I'll be curious."
        "Say you can't.":
            mc "I can't, sorry. I've got too much on."
            $ neglect[g] += 1
            $ promises.append({"girl": g, "key": pr[0], "what": pr[2], "ch": act2_ch, "att0": attention[g], "need": 0, "state": "declined"})
            if g == "sayori":
                s 1l "Oh. No, of course. That's fine. I shouldn't have asked."
            elif g == "natsuki":
                n 1l "Whatever. Forget it. I didn't want you to anyway."
            elif g == "yuri":
                y 1u "Of course. Sorry. I shouldn't have asked."
            else:
                m 2b "Of course. Another time."
    $ promises_count += 1
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return

label promise_resolve(p):
    $ pr_g = p["girl"]
    $ pr_what = p["what"]
    $ pr_What = pr_what[0].upper() + pr_what[1:]
    $ pr_kept = (attention[pr_g] - p["att0"]) >= p["need"]
    scene bg club_day
    with dissolve_scene_full
    if pr_kept:
        $ p["state"] = "kept"
        $ attend(pr_g, 1)
        $ neglect[pr_g] = max(0, neglect[pr_g] - 1)
        if pr_g == "sayori":
            show sayori 1a zorder 2 at t11
            "Sayori meets me at the door with her hands behind her back, bouncing a little on her heels."
            s 4r "You did it! [pr_What]! You did it!"
            s 1k "I know it's silly to keep count. But I did. I kept it in my pocket, the way you'd keep a stamp."
        elif pr_g == "natsuki":
            show natsuki 1c zorder 2 at t11
            "Natsuki doesn't look at me when I come in. She says it to the table, quickly, as if it might not count if she looks up."
            n 5s "You did [pr_what]. ...Good. That's all. Don't make a face."
            n 4b "I'm only saying it because it's true, so that's... that's not nothing."
        elif pr_g == "yuri":
            show yuri 1a zorder 2 at t11
            "Yuri is holding her hands very still, which I've learned is what she does when she's pleased and doesn't trust it."
            y 2a "You did [pr_what]. Um. Thank you. I wasn't sure that you would."
            y 1u "That's... a thing I'll remember. I think I'll remember it for a long time."
        else:
            show monika 1a zorder 2 at t11
            "Monika's smile is as warm as ever. It's the small note of surprise in it that I notice, and that she doesn't quite cover."
            m 1k "You kept [pr_what]. I wrote it in the planner. I wasn't sure what I'd write next to it."
            m 2b "Now I'll write the tick. It's a very nice tick."
    else:
        $ p["state"] = "broken"
        $ neglect[pr_g] += 1
        if pr_g == "sayori":
            show sayori 1a zorder 2 at t11
            "Sayori is smiling at me from the far side of the room. It's the careful kind of smile, the kind that's been put on, straightened and checked."
            s 1l "It's fine. It's about [pr_what]. I know things come up."
            s 1x "I made a list of reasons, so I wouldn't be sad. There were nine. They're good ones. I still read them."
        elif pr_g == "natsuki":
            show natsuki 1c zorder 2 at t11
            "Natsuki's already looking at me when I step through the door. She doesn't look angry. That's what worries me."
            n 1l "[pr_What]. You said you'd do it. I didn't even ask you for a lot."
            n 5s "Forget it. Forget I said anything. I'm not mad. I'm... I'm just not going to ask again."
        elif pr_g == "yuri":
            show yuri 1a zorder 2 at t11
            "Yuri sits with her book closed on her lap. She hasn't turned a page since I came in, which I can tell, because the bookmark hasn't moved."
            y 1u "It's about [pr_what]. I thought... no. It's all right. I shouldn't have thought."
            y 2a "I'm sorry. I do that. I hope too much in the small places."
        else:
            show monika 1a zorder 2 at t11
            "Monika waits until the room has emptied before she says it, as though she's concerned for the furniture."
            m 2b "[pr_What]. I made room for it. I moved other things."
            m 1a "I'm not upset. It's just that I notice. It's rather my job to notice. Isn't it?"
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return
