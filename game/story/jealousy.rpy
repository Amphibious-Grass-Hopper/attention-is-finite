# Jealousy spike: after a BIG choice (the chair at the start of Act 2, the Day 4 choice, switching routes),
# the girls who were passed over turn obsessive and argumentative. How bad it gets depends on how neglected
# they really are (neglect counts and the real attention gap). It then settles back to normal.
#   tier 1: a tense moment    tier 2: an argument, fast music, glitched text
#   tier 3: full horror: insults, the meter, rapid thoughts, a plea to the player, then it snaps back.

default jl_done = []
default jl_gap = 0
default jl_a = "sayori"
default jl_b = "natsuki"
default jl_chosen = "sayori"

define jl_codes = {
    "sayori": ("1g", "1x"), "natsuki": ("1c", "4w"), "yuri": ("1u", "2v"), "monika": ("1c", "1d")}

define jl_mild = {
    "sayori": "You looked really happy over there. That's good. That's... really good.",
    "natsuki": "Hmph. Fine. Have fun with [jl_cn]. I didn't want you anyway.",
    "yuri": "I, um. I hope it was nice. With her. I'm fine. I'm just... thinking.",
    "monika": "Of course. It's your choice. I only wish you'd told me first."}

define jl_insults = {
    ("natsuki", "sayori"): ["Stop smiling at him like it's a job.", "You just smile and let people carry you. It's pathetic."],
    ("natsuki", "yuri"): ["Quit hiding behind that book. Nobody's fooled.", "You act like you're made of glass so people have to be careful."],
    ("natsuki", "monika"): ["Oh, spare me the president voice.", "You're not the boss of who he likes."],
    ("sayori", "natsuki"): ["You shout so loud nobody notices you're scared. I notice. I do.", "Sometimes I wish you'd just be quiet for once."],
    ("sayori", "yuri"): ["You always look so sad that people have to feel sorry for you.", "You say nothing, and everyone calls it deep."],
    ("sayori", "monika"): ["It's always you who decides. I'm so tired of you deciding.", "You smile and everyone does what you want. Why can't you just stop?"],
    ("yuri", "natsuki"): ["You're loud, and you're cruel, and you call it honesty.", "Do you ever listen to yourself?"],
    ("yuri", "sayori"): ["You smile so everyone will stop asking what's wrong.", "You take up all the air and call it kindness."],
    ("yuri", "monika"): ["You count us. As if we were things.", "You smile like a locked door."],
    ("monika", "natsuki"): ["Please. Try to be a little less childish.", "You're making this harder than it needs to be."],
    ("monika", "sayori"): ["You're not helping, Sayori. You never help, you just cry and then everyone has to be gentle.", "Could you not, for once?"],
    ("monika", "yuri"): ["Do try to say what you mean, instead of hinting.", "Honestly, it's exhausting. Say it or don't."]}

define jl_pleas = {
    "sayori": ["Look at me. Look at me. I'm right here.", "I counted. It's [jl_gap]. I wasn't going to say, but I counted.", "I can be better. I can be quieter. Just look at me."],
    "natsuki": ["Hey! Over here! Don't you dare look away.", "That's [jl_gap] more for her. [jl_gap]! Do you know how that feels?", "I'll do whatever. Whatever. Just stay."],
    "yuri": ["Please. Please look at me. Please.", "I wrote it down. The difference. It's [jl_gap]. I keep writing it down.", "I would hold still for you. I'd hold so still."],
    "monika": ["Look at me. Not at her. At me.", "I can fix the difference. It's only [jl_gap]. It's so small. I can fix it.", "You don't have to choose. I'll choose for you. I always do."]}

init python:
    def jl_level(g, chosen):
        return neglect.get(g, 0) + max(0, (attention[chosen] - attention[g]) // 3)

    def jl_who(g):
        return {"sayori": renpy.store.s, "natsuki": renpy.store.n, "yuri": renpy.store.y, "monika": renpy.store.m}[g]

    def jl_say(g, line, glitch=False):
        if glitch:
            style.say_dialogue = style.edited
        renpy.say(jl_who(g), line)
        if glitch:
            style.say_dialogue = style.normal

    def jl_show(g, strong, pos):
        code = jl_codes[g][1 if strong else 0]
        renpy.show("%s %s" % (g, code), at_list=[getattr(renpy.store, pos)], zorder=2)

    def jl_narrate(line, glitch=False):
        if glitch:
            style.say_dialogue = style.edited
        renpy.say(None, line)
        if glitch:
            style.say_dialogue = style.normal

label jealousy_spike(chosen, skip=None, key=""):
    if key in jl_done:
        return
    python:
        jl_done.append(key)
        jl_chosen = chosen
        jl_cn = chosen.capitalize()
        jl_cand = [g for g in ["sayori", "natsuki", "yuri", "monika"] if g != chosen and g != skip]
        renpy.random.shuffle(jl_cand)
        jl_cand.sort(key=lambda g: -jl_level(g, chosen))
        jl_a = jl_cand[0]
        jl_lv_a = jl_level(jl_a, chosen)
        jl_b = jl_cand[1] if len(jl_cand) > 1 else None
        jl_lv_b = jl_level(jl_b, chosen) if jl_b else 0
        jl_gap = max(1, attention[chosen] - attention[jl_a])
        jl_an = jl_a.capitalize()
        if jl_lv_a >= 6 and jl_b:
            jl_tier = 3
        elif jl_lv_a >= 4 and jl_b and jl_lv_b >= 2:
            jl_tier = 2
        elif jl_lv_a >= 2:
            jl_tier = 1
        else:
            jl_tier = 0
    if jl_tier == 0:
        return

    scene bg club_day
    with dissolve_scene_full
    if jl_tier == 1:
        $ jl_show(jl_a, False, "t11")
        $ jl_narrate("The room doesn't quite settle. %s is watching me, and when I look back, she doesn't look away." % jl_an)
        $ jl_say(jl_a, jl_mild[jl_a])
        $ jl_narrate("She smiles, a bit too late, and goes back to what she was doing. I can't tell if I imagined it.")
        $ neglect[jl_a] = max(0, neglect[jl_a] - 1)
        hide sayori
        hide natsuki
        hide yuri
        hide monika
        return

    # tiers 2 and 3: an argument, with the music speeding up
    play music t7
    $ jl_bn = jl_b.capitalize()
    $ jl_show(jl_a, True, "t21")
    $ jl_show(jl_b, True, "t22")
    $ jl_narrate("It starts quietly. Then it doesn't. %s and %s are suddenly very close to each other, and neither is looking at me." % (jl_an, jl_bn))
    $ jl_say(jl_a, renpy.random.choice(jl_insults[(jl_a, jl_b)]))
    $ jl_say(jl_b, renpy.random.choice(jl_insults[(jl_b, jl_a)]))
    $ jl_narrate("I'm not sure I should step in. I'm not sure either of them is really talking to the other.")
    $ jl_say(jl_a, renpy.random.choice(jl_insults[(jl_a, jl_b)]), True)
    if jl_tier == 3:
        play music t7g
        $ jl_narrate("The words stop being words. They stack up, faster than I can read them.", True)
        call flicker
        $ jl_say(jl_b, renpy.random.choice(jl_insults[(jl_b, jl_a)]), True)
        $ jl_narrate("it's not fair it's not fair it's not fair", True)
        $ jl_narrate("he looked at her longer he looked at her longer", True)
        $ jl_narrate("%d %d %d %d %d" % (jl_gap, jl_gap, jl_gap, jl_gap, jl_gap), True)
        call afr_meter_flash(1.2)
        play music t9g
        $ jl_narrate("pick me pick me pick me pick me pick me", True)
        $ jl_say(jl_a, renpy.random.choice(jl_pleas[jl_a]), True)
        $ jl_say(jl_a, renpy.random.choice(jl_pleas[jl_a]), True)
        $ jl_narrate("Both of them turn toward me at once. Neither of them blinks.")
        $ jl_say(jl_b, renpy.random.choice(jl_pleas[jl_b]), True)
        call flicker
    $ jl_narrate("Then, all at once, it stops, the way a held breath does when someone finally lets it go.")
    play music t3
    if jl_tier == 3:
        $ jl_say(jl_a, "...")
        $ jl_say(jl_b, "...Sorry. I don't know what that was.")
        $ jl_narrate("Neither of them seems to remember what they said. Or they do, and they've put it very carefully away.")
    else:
        $ jl_say(jl_a, "...Sorry. That was a lot. I didn't mean it.")
        $ jl_narrate("She says it in a flat, very polite voice, as if someone else had been using her mouth and had just given it back.")
    $ neglect[jl_a] = max(0, neglect[jl_a] - 2)
    if jl_b:
        $ neglect[jl_b] = max(0, neglect[jl_b] - 2)
    $ noticed += 1
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return
