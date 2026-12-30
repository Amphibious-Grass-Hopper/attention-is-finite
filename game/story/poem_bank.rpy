# Poem bank: every word belongs to a girl, and every playthrough draws different sentences and different words.
# A round is one sentence stem. Each stem has a few words per girl plus a few "wrong" words that don't
# belong to anyone. The game picks stems and words at random, so no two poems come out the same.

define afr_stems = [
    ("The morning smelled like ___.", {
        "sayori": ["burnt toast", "strawberry jam", "warm pillows", "rain on the window"],
        "natsuki": ["vanilla frosting", "fresh cupcakes", "sugar and smoke", "a bakery at six"],
        "yuri": ["old paper and rain", "tea going cold", "dust in sunlight", "candle smoke"],
        "monika": ["fresh paint", "new pencils", "a clean whiteboard", "ironed sleeves"],
        "glitch": ["yesterday", "static", "the same morning"]}),
    ("I kept ___ in my pocket.", {
        "sayori": ["some sunshine", "a sweet wrapper", "a hair bow", "a scrap of ribbon"],
        "natsuki": ["a tiny cat", "a spare cupcake", "a folded manga page", "a sharp pencil"],
        "yuri": ["a candle stub", "a bookmark", "a pressed flower", "a folded note"],
        "monika": ["a spare key", "a timetable", "a green pen", "a folded plan"],
        "glitch": ["some static", "someone else's name", "a second heartbeat"]}),
    ("Somebody left ___ on my desk.", {
        "sayori": ["a biscuit", "a lollipop", "a drawing", "a juice box"],
        "natsuki": ["a manga volume", "a cupcake", "a sticky note that says DON'T", "a sweet in foil"],
        "yuri": ["a bookmark", "a cup of tea", "a dog-eared paperback", "a pressed leaf"],
        "monika": ["a schedule", "a green sticky note", "a neat list", "a sharpened pencil"],
        "glitch": ["a chair that wasn't there", "a name I didn't know", "an empty frame"]}),
    ("Every room I walk into feels ___.", {
        "sayori": ["too bright", "a bit too loud", "like someone's waiting", "warm and sleepy"],
        "natsuki": ["crowded", "too small", "like a shelf too full", "like somebody moved my things"],
        "yuri": ["listened to", "like a held breath", "thin in places", "very quiet"],
        "monika": ["rehearsed", "arranged", "perfectly lit", "a step ahead of me"],
        "glitch": ["like the first time", "like the last time", "slightly to the left"]}),
    ("If you leaned in close, you'd hear ___.", {
        "sayori": ["someone laughing", "a kettle singing", "humming", "a smile being practised"],
        "natsuki": ["a timer ticking", "an oven fan", "pages flipped too fast", "someone counting under their breath"],
        "yuri": ["pages turning", "a candle hiss", "a very slow heartbeat", "someone not saying it"],
        "monika": ["someone counting", "a clock a beat late", "a pen scratching", "applause"],
        "glitch": ["nothing at all", "static", "a door that isn't there"]}),
    ("Tell them it was just ___.", {
        "sayori": ["a good day", "a sleepy one", "the weather", "my silly mood"],
        "natsuki": ["a coincidence", "a fluke", "a draught", "an accident"],
        "yuri": ["a thin place", "a trick of the light", "a book I was reading", "nerves"],
        "monika": ["a misunderstanding", "a rehearsal", "paperwork", "a scheduling error"],
        "glitch": ["a loop", "the first time again", "a mistake in the script"]}),
    ("I'd give anything for one more ___.", {
        "sayori": ["lazy morning", "sleepy hour", "sunny afternoon", "slice of cake"],
        "natsuki": ["batch of cupcakes", "quiet evening", "hour with my manga", "normal day"],
        "yuri": ["chapter", "hour by the window", "cup of tea", "page"],
        "monika": ["day of nothing going wrong", "hour with all of us", "ordinary afternoon", "chance"],
        "glitch": ["loop", "reset", "version of me"]}),
    ("The last page was ___.", {
        "sayori": ["doodled on", "full of stars", "smudged with jam", "a bit crumpled"],
        "natsuki": ["torn out", "scribbled over", "taped back in", "upside down"],
        "yuri": ["left blank", "underlined twice", "warm from my hands", "folded at the corner"],
        "monika": ["perfectly neat", "tidied away", "already filled in", "signed"],
        "glitch": ["someone else's handwriting", "missing", "rewritten"]}),
    ("I'd tell you I was fine, but ___.", {
        "sayori": ["I'm out of smiles", "the sky is heavy", "I can't find my keys", "it's raining inside"],
        "natsuki": ["you'd see through it", "I'd be lying", "it's not your business", "I'm no good at it"],
        "yuri": ["the words won't come", "it wouldn't sound true", "I'd trail off", "the page would know"],
        "monika": ["it's on the schedule", "you'd notice", "it's tidier to say", "I'd rehearse it"],
        "glitch": ["you've heard that before", "I keep saying it", "you wrote it for me"]}),
    ("There's a seat beside me that ___.", {
        "sayori": ["stays warm", "is yours", "smells like cinnamon", "nobody sits in"],
        "natsuki": ["you can have", "isn't reserved", "is mine", "has crumbs on it"],
        "yuri": ["I keep clear", "stays in shadow", "has a book on it", "nobody else wants"],
        "monika": ["is always free", "I'm saving", "I've straightened", "has your name on it"],
        "glitch": ["was never there", "moves", "wasn't here yesterday"]}),
]

define afr_titles = ["Untitled", "For Tomorrow", "Draft Three", "Written Late", "Homework", "Before Bed"]

screen afr_wordpick(rno, total, stem, opts, filled, title="Poem draft"):
    modal True
    add Solid("#000000a0")
    frame:
        xalign 0.5
        yalign 0.45
        xsize 900
        padding (44, 32)
        background Solid("#fdf6ee")
        vbox:
            spacing 14
            text "[title]  [rno] / [total]" size 20 color "#8a5a72" outlines []
            for ln in filled:
                text ln size 22 color "#6a6a6a" outlines []
            text stem size 30 color "#222222" outlines []
            null height 8
            for i, o in enumerate(opts):
                textbutton o[0]:
                    action Return(i)
                    xfill True
                    text_size 26
                    text_idle_color "#222222"
                    text_hover_color "#c0306a"
                    text_outlines []

init python:
    def afr_make_options(stem_entry):
        """Four girl words (one random word each) plus one wrong word, shuffled."""
        words = stem_entry[1]
        opts = [(renpy.random.choice(words[g]), g) for g in ["sayori", "natsuki", "yuri", "monika"]]
        opts.append((renpy.random.choice(words["glitch"]), None))
        renpy.random.shuffle(opts)
        return opts

    def afr_top_girl(tally):
        """Highest tally wins. Ties are broken at random, never by who is listed first."""
        order = list(tally.keys())
        renpy.random.shuffle(order)
        return sorted(order, key=lambda g: -tally[g])

# ---------------------------------------------------------------
# The classroom exercise: finish one line out loud. Not a poem.
# ---------------------------------------------------------------
label afr_class_exercise(day):
    $ ce_entry = renpy.random.choice(afr_stems)
    $ ce_opts = afr_make_options(ce_entry)
    call intro_english
    $ afr_cameo("english_teacher", "uniform", "neutral", "right")
    english_teacher "Right, everyone. One line each, out loud. Not the best line, the first one that turns up. I'll stay quiet, and you can all be brave."
    "She says it kindly. I'm fairly sure she says it to the same clock every term."
    call screen afr_wordpick(1, 1, ce_entry[0], ce_opts, [], "Finish the line")
    $ ce_pick = ce_opts[_return]
    $ ce_quote = ce_entry[0].replace("___", ce_pick[0])
    $ ce_prompt = ce_entry[0]
    $ ce_girl = ce_pick[1]
    $ afr_cameo("english_teacher", "uniform", "happy", "right")
    english_teacher "Thank you. Hold on to that one."
    $ afr_cameo_hide("english_teacher")
    "I say it out loud before I can second-guess it. '[ce_quote]'"
    if ce_girl is None:
        $ noticed += 1
        call flicker
        "Nobody laughs. Nobody frowns. A second later Monika says 'Lovely', and the way the others nod makes me wonder whether they heard the same line."
    else:
        $ attend(ce_girl, 1)
        call expression "ce_react_" + ce_girl
    return

label ce_react_sayori:
    show sayori 4a zorder 2 at t11
    $ ce_gl = afr_gloss_for("sayori", ce_prompt)
    $ ce_v = renpy.random.randint(1, 3)
    if ce_v == 1:
        s 4a "Hehe. '[ce_quote]' I'd have said that. Almost."
    elif ce_v == 2:
        s 1k "'[ce_quote]' Oh, that's nice. That's a line you can keep in your pocket."
    else:
        s 4r "'[ce_quote]' I like it! Say it again, a bit slower."
    if ce_gl:
        s 1a "[ce_gl]"
    hide sayori
    return

label ce_react_natsuki:
    show natsuki 1c zorder 2 at t11
    $ ce_gl = afr_gloss_for("natsuki", ce_prompt)
    $ ce_v = renpy.random.randint(1, 3)
    if ce_v == 1:
        n 5s "'[ce_quote]' ...Fine. That's not bad. Don't make a face about it."
    elif ce_v == 2:
        n 1c "'[ce_quote]' Tch. Okay. That's the one I'd have picked. Don't get cocky."
    else:
        n 4b "'[ce_quote]' It's okay! For something off the cuff. It's okay."
    if ce_gl:
        n 1c "[ce_gl]"
    hide natsuki
    return

label ce_react_yuri:
    show yuri 1a zorder 2 at t11
    $ ce_gl = afr_gloss_for("yuri", ce_prompt)
    $ ce_v = renpy.random.randint(1, 3)
    if ce_v == 1:
        y 1u "'[ce_quote]' Oh. I like that, I think. It stays in the room after you've said it."
    elif ce_v == 2:
        y 2a "'[ce_quote]' Um, that was really good, actually. Sorry. I didn't mean to stare."
    else:
        y 1a "'[ce_quote]' That's the sort of line I'd write down. If I weren't so shy about it."
    if ce_gl:
        y 1u "[ce_gl]"
    hide yuri
    return

label ce_react_monika:
    show monika 1a zorder 2 at t11
    $ ce_gl = afr_gloss_for("monika", ce_prompt)
    $ ce_v = renpy.random.randint(1, 3)
    if ce_v == 1:
        m 2b "'[ce_quote]' Mm. Clean. You've got a good ear."
    elif ce_v == 2:
        m 1a "'[ce_quote]' Lovely. Say it again slower, so we can all hear the ending."
    else:
        m 1k "'[ce_quote]' That's exactly the sort of line I was hoping you'd pick."
    if ce_gl:
        m 1a "[ce_gl]"
    hide monika
    return

# The player's own poem. An empty author falls through to the default text style,
# which is white-on-black dialogue: a black outline and a heavy weight. On the
# paper that outline turns the ink into a blur, so the page gets its own style.
init python:
    def afr_player_poem(title, lines):
        return Poem("", text="\n".join(lines), title=title,
            color="#2a2a2a", outlines=[], bold=False, size=28)
label afr_poem_game(day):
    $ pg_lines = []
    $ pg_picks = []
    $ pg_tally = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
    $ pg_glitch = 0
    $ pg_i = 0
    $ pg_stems = list(afr_stems)
    $ renpy.random.shuffle(pg_stems)
    $ pg_stems = pg_stems[:6]
    scene bg notebook
    with dissolve_scene_full
    "I stare at the blank page. Whatever I pick, it feels like it's being picked for me too."
    while pg_i < len(pg_stems):
        $ pg_entry = pg_stems[pg_i]
        $ pg_opts = afr_make_options(pg_entry)
        call screen afr_wordpick(pg_i + 1, len(pg_stems), pg_entry[0], pg_opts, pg_lines)
        $ pg_pick = pg_opts[_return]
        $ pg_line = pg_entry[0].replace("___", pg_pick[0])
        $ pg_lines.append(pg_line)
        $ pg_picks.append((pg_line, pg_pick[0], pg_pick[1], pg_entry[0]))
        python:
            if pg_pick[1]:
                pg_tally[pg_pick[1]] += 1
            else:
                pg_glitch += 1
        $ pg_i += 1

    $ pg_title = renpy.random.choice(afr_titles)
    $ pg_poem = afr_player_poem(pg_title, pg_lines)
    $ pg_poem.show()

    python:
        pg_order = afr_top_girl(pg_tally)
        pg_top = pg_order[0]
        pg_second = pg_order[1]
        if pg_tally[pg_top] > 0:
            attend(pg_top, 2)
        if pg_tally[pg_second] > 0:
            attend(pg_second, 1)
        noticed += pg_glitch
        pg_mine = [p for p in pg_picks if p[2] == pg_top]
        pg_quote2 = ""
        if pg_mine:
            pg_first = renpy.random.choice(pg_mine)
            pg_quote = pg_first[0]
            pg_prompt = pg_first[3]
            pg_rest = [p for p in pg_mine if p is not pg_first]
            if pg_rest:
                pg_quote2 = renpy.random.choice(pg_rest)[0]
        else:
            pg_quote = renpy.random.choice(pg_lines)
            pg_prompt = ""
    scene bg club_day
    with dissolve_scene_full
    if pg_tally[pg_top] > 0:
        call expression "pg_react_" + pg_top
    else:
        "I put the pen down, and nothing in the room seems to react. Every line I picked belonged to nobody."
    if pg_glitch >= 2:
        call flicker
        "Nobody mentions the lines I didn't mean to write. I'm not sure whether that's kindness or whether they just can't see them."
    return

# Reactions only ever quote a line the player actually picked for that girl, and what she says about it
# comes from poem_gloss.rpy, so it is about the subject of that line.
label pg_react_sayori:
    show sayori 1a zorder 2 at t11
    $ pg_gl = afr_gloss_for("sayori", pg_prompt)
    $ pg_v = renpy.random.randint(1, 3)
    if pg_v == 1:
        "Sayori leans over my shoulder before I've put the pen down, chin nearly on my arm."
        s 4r "'[pg_quote]' Ooh. That's the one I stopped on."
    elif pg_v == 2:
        "Sayori takes the page with both hands, as if it might be warm."
        s 1k "'[pg_quote]' That's the line I'd have picked, if I'd been picking for you."
    else:
        "Sayori reads it standing up, swaying a bit, humming without noticing."
        s 4a "Hehe. '[pg_quote]' I'm going to say that one in my head all day."
    if pg_gl:
        s 1k "[pg_gl]"
    if pg_quote2:
        s 1a "And then '[pg_quote2]' underneath it. Those two sit well together."
    "She reads it once more, quietly. I can't tell whether I wrote something light, or whether she's showing me where she lives."
    hide sayori
    return

label pg_react_natsuki:
    show natsuki 1c zorder 2 at t11
    $ pg_gl = afr_gloss_for("natsuki", pg_prompt)
    $ pg_v = renpy.random.randint(1, 3)
    if pg_v == 1:
        "Natsuki snatches the page, reads it with her lips pressed together, and then holds it at arm's length as if it might bite."
        n 5s "'[pg_quote]' Whatever. It's... not terrible. Don't let it go to your head."
    elif pg_v == 2:
        "Natsuki reads it twice, frowning, then once more with the frown getting smaller."
        n 1c "'[pg_quote]' Hmph. Okay. That one I'll give you."
    else:
        "Natsuki doesn't take the page. She leans in and reads it where it lies, one finger tracing the lines."
        n 4w "Don't look at me. Look at the paper. ...'[pg_quote]' Yeah. That's good."
    if pg_gl:
        n 1c "[pg_gl]"
    if pg_quote2:
        n 4b "And '[pg_quote2]'. That's the other one I liked. Just so you know it's not a fluke."
    "She straightens up with her arms folded, looking anywhere but at me. I get the feeling she'd already decided before she read it."
    hide natsuki
    return

label pg_react_yuri:
    show yuri 1a zorder 2 at t11
    $ pg_gl = afr_gloss_for("yuri", pg_prompt)
    $ pg_v = renpy.random.randint(1, 3)
    if pg_v == 1:
        "Yuri asks if she can read it, so quietly that I almost miss it. When I nod, she holds the page with both hands, the way you'd hold something that might spill."
        y 2a "Oh. Um. '[pg_quote]' That line is... leaning, I think. In a good way."
    elif pg_v == 2:
        "Yuri reads it at the edge of the table, a hand half-raised to her mouth."
        y 1u "'[pg_quote]' I... would've underlined that. If it were mine."
    else:
        "Yuri reads it so slowly that I start to worry. Then she looks up, eyes shining."
        y 2a "Can I tell you which line? It's '[pg_quote]' I'm sorry. I get like this."
    if pg_gl:
        y 1u "[pg_gl]"
    if pg_quote2:
        y 1a "And '[pg_quote2]' next to it. They answer each other. I don't think you meant that, but they do."
    "She tucks her hair behind her ear. I don't think she meant to say that much aloud."
    hide yuri
    return

label pg_react_monika:
    show monika 1a zorder 2 at t11
    $ pg_gl = afr_gloss_for("monika", pg_prompt)
    $ pg_v = renpy.random.randint(1, 3)
    if pg_v == 1:
        "Monika takes the page with a smile that looks completely natural. I only notice that it's a half-second too ready."
        m 2b "Mm. Tidy. You've got a lovely sense of structure. '[pg_quote]' That's a nice detail."
    elif pg_v == 2:
        "Monika reads it standing very straight, as though she's marking it."
        m 1a "'[pg_quote]' You know that's the line everyone will remember?"
    else:
        "Monika reads it right to the end, then back to the start, with a small, private nod."
        m 2b "'[pg_quote]' I'd keep that line. I'd keep most of it, actually."
    if pg_gl:
        m 1a "[pg_gl]"
    if pg_quote2:
        m 1k "And '[pg_quote2]'. It's a good pair. They carry each other."
    "She folds the page once, carefully, and slips it into her folder rather than handing it back. It doesn't occur to me until later that she never asked what any of it meant."
    hide monika
    return
