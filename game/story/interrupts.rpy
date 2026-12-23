# Neglect interruptions: the more a girl has been neglected, the more she cuts in when the MC is
# talking to someone else, and the two of them turn on each other. Called from club_hub.
#
# Music: this file only NAMES DDLC's own tracks (audio.t7 = the argument theme, audio.t7g = its
# distorted version, defined by the template). No audio is stored in this repo. The tracks come
# from the player's own copy of DDLC (audio.rpa).
#
# Insults stay on character flaws and how each girl comes across. They never use a girl's family,
# her illness or her self-harm as a weapon.

default int_total = 0
default int_today = False

define jl_deep = {
    ("natsuki", "sayori"): [
        "You've never had one opinion of your own. You just agree with people until one of them keeps you.",
        "Every smile is a favour you're doing him, and you want paying for it. I can see the invoice.",
        "You wait to be picked like a stray waiting at a door. Have some pride."],
    ("natsuki", "yuri"): [
        "You don't even talk. You just breathe at people until they feel guilty.",
        "He's not going to read your creepy little poems and fall in love. He's being polite. Wake up.",
        "You hide behind that book because there's nothing else in there. Nobody's home."],
    ("natsuki", "monika"): [
        "You don't care about any of us. We're names on your club list.",
        "Everybody does what you say because they're scared of what you'll look like if they don't. Don't call that leading.",
        "You're so busy being perfect that nobody could ever like you. They just admire you from a safe distance."],
    ("sayori", "natsuki"): [
        "You're mean to everyone first so nobody gets the chance to be mean to you. It's so obvious, Natsuki.",
        "He's only nice to you because you'd bite him if he wasn't.",
        "You think being angry makes you strong. It just makes you loud."],
    ("sayori", "yuri"): [
        "You make everyone tiptoe around you, then you say you're the lonely one.",
        "All that quiet. All that depth. It's just you wanting to be looked at too.",
        "He sits with you because nobody else wants to hear you explain a book for an hour."],
    ("sayori", "monika"): [
        "You're not our friend. You're our manager.",
        "You smile at all of us and you never actually look at any of us.",
        "Everything you do is for you. The club, the poems, him. All of it."],
    ("yuri", "natsuki"): [
        "You're a child who learned to shout, and that's your entire personality.",
        "Everything you make is small and sweet and safe, because you're scared of anything that isn't.",
        "He puts up with you the way people put up with a dog that barks. Don't mistake it for love."],
    ("yuri", "sayori"): [
        "You cling to him and call it friendship.",
        "You're so scared of being alone that you'd smile at anyone. That isn't kindness. It's fear.",
        "He's looked after you for years. Has it ever crossed your mind that he might want to stop?"],
    ("yuri", "monika"): [
        "You rearrange people like chairs, then act hurt when they don't fit.",
        "You don't want him. You just can't stand losing.",
        "There's nothing under the smile. I've looked. It's just more smile."],
    ("monika", "natsuki"): [
        "You're a child with a temper, and he's too polite to say so.",
        "Try being likeable for one afternoon. You might enjoy it.",
        "Everything you want to be is cute, and everything you are is bitter."],
    ("monika", "sayori"): [
        "You've never carried anything in your life. People carry you.",
        "Don't mistake being pitied for being loved.",
        "You make every room softer and every problem about you."],
    ("monika", "yuri"): [
        "You hide so you never have to risk anything, then resent everyone who takes the chance you didn't.",
        "He doesn't need a mystery. He needs someone who will actually say it out loud.",
        "You want to be understood without ever speaking. That isn't depth. It's cowardice."]}

define int_openers = {
    "sayori": "Oh, are you two talking? Sorry! Can I join? I'm a good listener. A better one than her.",
    "natsuki": "Hey. Hey! You've been over there for ages. Is she really that interesting?",
    "yuri": "S-sorry. It's just, you've been talking for a really long time. I was keeping track. Please don't be angry.",
    "monika": "Sorry to cut in. I need him for a moment. Actually, for longer than a moment."}

init python:
    def jl_pick(a, b, deep):
        table = jl_deep if deep else jl_insults
        return renpy.random.choice(table[(a, b)])

    def int_level(g, current):
        return neglect.get(g, 0) + max(0, (attention[current] - attention[g]) // 3)

    def int_candidate(current):
        if int_today or int_total >= 6:
            return None
        best, best_lv = None, 1
        for g in girls:
            if g == current:
                continue
            lv = int_level(g, current)
            if lv > best_lv:
                best, best_lv = g, lv
        if best is None:
            return None
        if renpy.random.random() < min(0.9, 0.18 * best_lv):
            return best
        return None

label neglect_interrupt(cur, who):
    python:
        int_today = True
        int_total += 1
        int_lv = int_level(who, cur)
        int_cn = cur.capitalize()
        int_wn = who.capitalize()
        jl_gap = max(1, attention[cur] - attention[who])
    scene bg club_day
    with dissolve_scene_full
    $ jl_show(cur, False, "t21")
    "I've barely sat down with [int_cn] when I notice the quiet behind me. Not the comfortable kind. The kind where someone has stopped pretending to read."
    "[int_wn] has been watching us across the room, and now she's standing up, slowly, like she's trying to make it look as if she hasn't decided to."
    $ jl_show(who, int_lv >= 4, "t22")
    $ jl_say(who, int_openers[who])
    $ jl_say(cur, "We were in the middle of something, actually.")
    $ jl_narrate("It's said politely. [int_cn] isn't looking at her. She's looking at the table, and her hands have gone very still.")
    if int_lv >= 4:
        play music t7
    $ jl_say(who, "In the middle of something. For the whole afternoon. Funny how it's always you.")
    $ jl_say(cur, jl_pick(cur, who, int_lv >= 5))
    $ jl_narrate("I should say something. I'm not sure what. I'm not sure either of them would hear me.")
    $ jl_say(who, jl_pick(who, cur, int_lv >= 5), int_lv >= 6)
    if int_lv >= 6:
        play music t7g
        call flicker
        $ jl_narrate("They stop answering each other. They're both just saying it now, one over the other, louder, faster, until the words run together.", True)
        $ jl_say(who, jl_pick(who, cur, True), True)
        $ jl_narrate("%d %d %d %d" % (jl_gap, jl_gap, jl_gap, jl_gap), True)
        call afr_meter_flash(1.0)
        $ jl_say(cur, jl_pick(cur, who, True), True)
    else:
        $ jl_say(cur, jl_pick(cur, who, int_lv >= 5))
    menu:
        "Step between them.":
            mc "Okay. Okay, stop. Both of you."
            $ jl_narrate("It comes out smaller than I wanted. But they both turn, and the sound goes out of the room all at once.")
            $ jl_say(who, "...Sorry. That wasn't me. Or it was. I don't know.")
            $ jl_say(cur, "...No. I'm sorry too.")
            $ attend(who, 1)
            $ neglect[who] = max(0, neglect[who] - 2)
        "Tell [int_wn] to give you a minute.":
            mc "[int_wn], can you give us a minute? I'll come find you, I promise."
            $ jl_say(who, "You promise. Right. Of course. You promise.")
            $ jl_narrate("She goes back to her seat, but she doesn't pick her book up. She sits facing us, and I can feel her counting.")
            $ attend(cur, 1)
            $ neglect[who] += 1
        "Tell [int_cn] she has a point.":
            mc "Actually, [int_wn] has a point. I've been ignoring her. I'm sorry."
            $ jl_say(who, "Say that again.")
            $ jl_say(cur, "...I see. So that's how it is.")
            $ jl_narrate("[int_cn]'s smile is perfectly in place, and absolutely nothing is behind it.")
            $ attend(who, 2)
            $ neglect[cur] += 1
        "Say nothing.":
            $ jl_narrate("I sit there. I'm waiting for one of them to stop first. Neither does, and the silence I leave is a choice too, and they both take note of it.")
            $ jl_say(who, "He's not even going to say anything. Look at him.")
            $ noticed += 1
            $ neglect[who] += 1
            $ neglect[cur] += 1
    $ jl_narrate("Then it's over, the way a held breath ends, and the room goes on pretending nothing happened.")
    play music t3
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return
