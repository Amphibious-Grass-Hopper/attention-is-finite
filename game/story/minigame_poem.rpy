# Poem minigames. The standard poem game, its word bank and the class exercise live in poem_bank.rpy.
# This file holds each girl's own route poem game.
# yw, nw, sw and mw only get filled if that girl's chapter 4 minigame runs.
# A late route switch skips it, so every later read has to survive an empty list.
default yw = []
default nw = []
default sw = []
default mw = []
default sp_heavy = 0
default sp_light = 0
default yp_open = 0
default yp_hidden = 0
default np_cute = 0
default np_honest = 0
default mp_tidy = 0
default mp_true = 0

init python:
    def afr_word(words, index, fallback):
        if isinstance(words, (list, tuple)) and len(words) > index and words[index]:
            return words[index]
        return fallback

# ---------------------------------------------------------------
# Sayori's word list: sweet, sky, small, bright, heavy.
# Words tagged "light" lift the poem; "heavy" ones weigh it down. Her reply poem is
# built out of whatever you chose, as if she had already read it.
# ---------------------------------------------------------------
define sayori_rounds = [
    ("The sky this morning was ___.", [
        ("bright", "light"), ("sweet and pink", "light"),
        ("a wet, low grey", "heavy"), ("too big to look at", "heavy"), ("paused", None)]),
    ("I kept something ___ in my pocket.", [
        ("sweet", "light"), ("small", "heavy"),
        ("bright", "light"), ("heavy", "heavy"), ("that wasn't mine", None)]),
    ("The afternoon felt ___.", [
        ("like a biscuit tin", "light"), ("like a held breath", "heavy"),
        ("warm", "light"), ("a little far away", "heavy"), ("rewound", None)]),
    ("When you smile, it is ___.", [
        ("sunshine", "light"), ("a door left open", "light"),
        ("work", "heavy"), ("something small I'm keeping", "heavy"), ("late", None)]),
    ("I would like to be ___.", [
        ("brave", "light"), ("sweet to be around", "light"),
        ("lighter", "heavy"), ("less trouble", "heavy"), ("saved", None)]),
    ("Please remember ___.", [
        ("the good part", "light"), ("the strawberries", "light"),
        ("the rain", "heavy"), ("the keys", "heavy"), ("just before", None)]),
]

label sayori_poem_game(day):
    $ pg_lines = []
    $ sw = []
    $ sp_light = 0
    $ sp_heavy = 0
    $ pg_glitch = 0
    $ pg_i = 0
    scene bg notebook
    with dissolve_scene_full
    "I stare at the page. Sayori's pen is already moving beside me, quick and sure, and I'm not sure what I'm supposed to be afraid of."
    while pg_i < len(sayori_rounds):
        $ pg_stem = sayori_rounds[pg_i][0]
        $ pg_opts = list(sayori_rounds[pg_i][1])
        $ renpy.random.shuffle(pg_opts)
        call screen afr_wordpick(pg_i + 1, len(sayori_rounds), pg_stem, pg_opts, pg_lines)
        $ pg_pick = pg_opts[_return]
        $ pg_lines.append(pg_stem.replace("___", pg_pick[0]))
        $ sw.append(pg_pick[0])
        python:
            if pg_pick[1] == "light":
                sp_light += 1
            elif pg_pick[1] == "heavy":
                sp_heavy += 1
            else:
                pg_glitch += 1
        $ pg_i += 1
    $ noticed += pg_glitch
    $ attend("sayori", 1)
    $ Poem("", text="\n".join(pg_lines), title="For Sayori, Day %d" % day, color="#000000").show()
    scene bg club_day
    with dissolve_scene_full
    return

# Her reply, composed from the words you picked.
label sayori_reply_poem:
    python:
        bits = [afr_word(getattr(store, "sw", []), i, "the line I didn't finish") for i in range(6)]
        sr_text = ("You said " + bits[0] + ".\nI wrote it down so it would stay.\n\n"
            + "You kept something " + bits[1] + " for later.\nI kept you, mostly.\n\n"
            + "The afternoon felt " + bits[2] + ".\nI wasn't there for the first half of it.\nI was already writing this.\n\n"
            + "When you smile, it is " + bits[3] + ".\nI'm not asking it to stay.\nI'm asking it to come back.\n\n"
            + "You would like to be " + bits[4] + ".\nSo would I. We can be it together.\n\n"
            + "Please remember " + bits[5] + ".\nI wrote that one last, so it would be true.")
    $ Poem("sayori", text=sr_text, title="Reply").show()
    return

# ---------------------------------------------------------------
# Yuri's version: her word list leans toward "open" (letting someone see) or "hidden" (keeping it back).
define yuri_rounds = [
    ("Tonight the library felt ___.", [
        ("like a held breath", "hidden"), ("warm", "open"),
        ("very thin in one corner", None), ("full of small doors", "open"), ("closed", "hidden")]),
    ("I keep a ___ in the margin.", [
        ("question", "open"), ("secret", "hidden"),
        ("name", "open"), ("lie, but a kind one", "hidden"), ("second handwriting", None)]),
    ("When you read my poem, I want you to ___.", [
        ("stay", "open"), ("look away, then look back", "hidden"),
        ("tell me which line", "open"), ("not tell anyone", "hidden"), ("keep counting", None)]),
    ("The quiet between us is ___.", [
        ("not empty", "open"), ("a room I'm learning", "open"),
        ("easier than speaking", "hidden"), ("a curtain", "hidden"), ("watched", None)]),
    ("If a seam opened, I would ___.", [
        ("look through it", "open"), ("hold your hand", "open"),
        ("close it quietly", "hidden"), ("pretend I hadn't seen", "hidden"), ("wave", None)]),
    ("Please keep ___.", [
        ("reading", "open"), ("this page", "open"),
        ("it between us", "hidden"), ("the lamp low", "hidden"), ("the thin place", None)]),
]

label yuri_poem_game(day):
    $ pg_lines = []
    $ yw = []
    $ yp_open = 0
    $ yp_hidden = 0
    $ pg_glitch = 0
    $ pg_i = 0
    scene bg notebook
    with dissolve_scene_full
    "I look at the blank page. Beside me, Yuri's pencil hovers over her own, then lowers, then lifts again, as though the page were a pond she can't decide whether to step into."
    while pg_i < len(yuri_rounds):
        $ pg_stem = yuri_rounds[pg_i][0]
        $ pg_opts = list(yuri_rounds[pg_i][1])
        $ renpy.random.shuffle(pg_opts)
        call screen afr_wordpick(pg_i + 1, len(yuri_rounds), pg_stem, pg_opts, pg_lines)
        $ pg_pick = pg_opts[_return]
        $ pg_lines.append(pg_stem.replace("___", pg_pick[0]))
        $ yw.append(pg_pick[0])
        python:
            if pg_pick[1] == "open":
                yp_open += 1
            elif pg_pick[1] == "hidden":
                yp_hidden += 1
            else:
                pg_glitch += 1
        $ pg_i += 1
    $ noticed += pg_glitch
    $ attend("yuri", 1)
    $ Poem("", text="\n".join(pg_lines), title="For Yuri, Day %d" % day, color="#000000").show()
    scene bg club_day
    with dissolve_scene_full
    return

label yuri_reply_poem:
    python:
        bits = [afr_word(getattr(store, "yw", []), i, "the line I didn't finish") for i in range(6)]
        yr_text = ("The library felt " + bits[0] + ".\nI noticed, and I did not say.\n\n"
            + "I keep a " + bits[1] + " in the margin.\nYou found it before I'd finished hiding it.\n\n"
            + "When you read my poem, I want you to " + bits[2] + ".\nI wrote that line three times.\nThis is the third.\n\n"
            + "The quiet between us is " + bits[3] + ".\nI've started to listen to it.\n\n"
            + "If a seam opened, I would " + bits[4] + ".\nThat is the truest thing on this page.\n\n"
            + "Please keep " + bits[5] + ".\nI'm not asking for more than that.\nI'm asking for exactly that.")
    $ Poem("yuri", text=yr_text, title="Reply").show()
    return

# ---------------------------------------------------------------
# Natsuki's version: her words lean "cute" (safe, decorative) or "honest" (what she really means).
define natsuki_rounds = [
    ("Today the club room smelled like ___.", [
        ("vanilla", "cute"), ("warm bread", "cute"),
        ("a house with the heating on", "honest"), ("somewhere I'd like to stay", "honest"),
        ("burnt sugar and a thirteenth cake", None)]),
    ("My favourite thing is ___.", [
        ("cupcakes with faces", "cute"), ("the last page of a good volume", "cute"),
        ("a quiet kitchen", "honest"), ("someone staying", "honest"),
        ("a shelf with room left on it", None)]),
    ("When you read my poem, don't ___.", [
        ("laugh", "cute"), ("say it's cute", "cute"),
        ("look away", "honest"), ("tell me I'm fine", "honest"),
        ("count the lines", None)]),
    ("I'm not being ___.", [
        ("soft", "cute"), ("weird", "cute"),
        ("brave", "honest"), ("angry, I'm being scared", "honest"),
        ("watched", None)]),
    ("If I could keep one thing, it would be ___.", [
        ("this tin", "cute"), ("the good icing", "cute"),
        ("this afternoon", "honest"), ("the person beside me", "honest"),
        ("the space on the shelf", None)]),
    ("Please ___.", [
        ("take a cupcake", "cute"), ("don't make a thing of it", "cute"),
        ("stay a bit longer", "honest"), ("ask me again", "honest"),
        ("leave me a seat", None)]),
]

label natsuki_poem_game(day):
    $ pg_lines = []
    $ nw = []
    $ np_cute = 0
    $ np_honest = 0
    $ pg_glitch = 0
    $ pg_i = 0
    scene bg notebook
    with dissolve_scene_full
    "I stare at the page. Beside me, Natsuki's pencil's going quickly, and then stopping, and then going again. She's got her arm curled round her paper like a wall."
    while pg_i < len(natsuki_rounds):
        $ pg_stem = natsuki_rounds[pg_i][0]
        $ pg_opts = list(natsuki_rounds[pg_i][1])
        $ renpy.random.shuffle(pg_opts)
        call screen afr_wordpick(pg_i + 1, len(natsuki_rounds), pg_stem, pg_opts, pg_lines)
        $ pg_pick = pg_opts[_return]
        $ pg_lines.append(pg_stem.replace("___", pg_pick[0]))
        $ nw.append(pg_pick[0])
        python:
            if pg_pick[1] == "cute":
                np_cute += 1
            elif pg_pick[1] == "honest":
                np_honest += 1
            else:
                pg_glitch += 1
        $ pg_i += 1
    $ noticed += pg_glitch
    $ attend("natsuki", 1)
    $ Poem("", text="\n".join(pg_lines), title="For Natsuki, Day %d" % day, color="#000000").show()
    scene bg club_day
    with dissolve_scene_full
    return

label natsuki_reply_poem:
    python:
        bits = [afr_word(getattr(store, "nw", []), i, "the line I didn't finish") for i in range(6)]
        nr_text = ("The room smelled like " + bits[0] + ".\nI wasn't going to say so.\nI'm saying so.\n\n"
            + "My favourite thing is " + bits[1] + ".\nThat's not a joke, so don't laugh.\n\n"
            + "When you read my poem, don't " + bits[2] + ".\nI wrote that in a hurry.\nI rubbed it out. I wrote it again.\n\n"
            + "I'm not being " + bits[3] + ".\nI'm just tired of pretending I'm not.\n\n"
            + "If I could keep one thing, it would be " + bits[4] + ".\nObviously I wouldn't say that out loud.\n\n"
            + "Please " + bits[5] + ".\nThat's the whole poem.\nThat's all I wanted to ask.")
    $ Poem("natsuki", text=nr_text, title="Reply").show()
    return

# ---------------------------------------------------------------
# Monika's version: her words lean "tidy" (neat, controlled, agenda-shaped) or "true" (what she means).
define monika_rounds = [
    ("Item one: the room feels ___.", [
        ("in order", "tidy"), ("well run", "tidy"),
        ("like it could still go wrong", "true"), ("smaller every week", "true"),
        ("rehearsed", None)]),
    ("Item two: I am ___.", [
        ("fine", "tidy"), ("on top of it", "tidy"),
        ("very tired", "true"), ("holding something up", "true"),
        ("the only one who remembers", None)]),
    ("Item three: please do not ___.", [
        ("interrupt", "tidy"), ("be late", "tidy"),
        ("look at the clock", "true"), ("tell me it's fine", "true"),
        ("count the marks on the board", None)]),
    ("Item four: what I would like is ___.", [
        ("a good turnout", "tidy"), ("everyone to arrive", "tidy"),
        ("one person to stay", "true"), ("to be allowed to stop", "true"),
        ("a different ending", None)]),
    ("Item five: if I could rewrite one thing, it would be ___.", [
        ("the timetable", "tidy"), ("the weather", "tidy"),
        ("the first day", "true"), ("how I'm seen", "true"),
        ("the last loop", None)]),
    ("Any other business: ___.", [
        ("none", "tidy"), ("snacks", "tidy"),
        ("thank you for sitting here", "true"), ("please stay for six", "true"),
        ("please don't close the window", None)]),
]

label monika_poem_game(day):
    $ pg_lines = []
    $ mw = []
    $ mp_tidy = 0
    $ mp_true = 0
    $ pg_glitch = 0
    $ pg_i = 0
    scene bg notebook
    with dissolve_scene_full
    "She's given me a numbered sheet, ruled in green, with the items already typed. 'It's an agenda poem,' she says. 'It's a thing I do. If I put it in a list, it can't get away from me.'"
    while pg_i < len(monika_rounds):
        $ pg_stem = monika_rounds[pg_i][0]
        $ pg_opts = list(monika_rounds[pg_i][1])
        $ renpy.random.shuffle(pg_opts)
        call screen afr_wordpick(pg_i + 1, len(monika_rounds), pg_stem, pg_opts, pg_lines)
        $ pg_pick = pg_opts[_return]
        $ pg_lines.append(pg_stem.replace("___", pg_pick[0]))
        $ mw.append(pg_pick[0])
        python:
            if pg_pick[1] == "tidy":
                mp_tidy += 1
            elif pg_pick[1] == "true":
                mp_true += 1
            else:
                pg_glitch += 1
        $ pg_i += 1
    $ noticed += pg_glitch
    $ attend("monika", 1)
    $ Poem("", text="\n".join(pg_lines), title="Minutes, Day %d" % day, color="#000000").show()
    scene bg club_day
    with dissolve_scene_full
    return

label monika_reply_poem:
    python:
        bits = [afr_word(getattr(store, "mw", []), i, "the line I didn't finish") for i in range(6)]
        mr_text = ("MINUTES\n\n"
            + "1. The room feels " + bits[0] + ".\n   Noted. Not for circulation.\n\n"
            + "2. I am " + bits[1] + ".\n   I have never put that in writing.\n\n"
            + "3. Please do not " + bits[2] + ".\n   (I'm aware I'm asking.)\n\n"
            + "4. What I would like is " + bits[3] + ".\n   Proposed: you.\n   Seconded: me.\n\n"
            + "5. If I could rewrite one thing, it would be " + bits[4] + ".\n   Motion carried, privately.\n\n"
            + "Any other business: " + bits[5] + ".\n\nMeeting adjourned.\nPlease don't leave the room.")
    $ Poem("monika", text=mr_text, title="Reply").show()
    return
