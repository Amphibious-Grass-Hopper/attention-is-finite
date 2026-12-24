# Act 1, Day 7 - Monday: the board answers back

default d7_flash = ""
default d7_n_choice = ""
default d7_rule = ""
default d7_y_note = ""

init python:
    def afr_d7_tallies():
        # Tally strokes drawn from the real attention values, one stroke per two points, never shown as a number.
        parts = []
        for g in girls:
            strokes = "|" * min(8, attention[g] // 2)
            if not strokes:
                strokes = "-"
            parts.append("%s %s" % (afr_gname[g], strokes))
        return "   ".join(parts)

label act1_day7:
    stop music fadeout 1.0
    scene bg school_entrance_day
    with dissolve_scene_full
    play music t2
    "Monday. The sign over the entrance says so, and so does the clock, and so does the shoe locker with the dented door. I have never been so relieved to see a Monday."
    "The relief lasts as far as the steps. After that I'm back to listening for the second hand."
    if d6_call == "ring":
        $ d7_cname = afr_gname[d6_caller]
        "[d7_cname] is waiting by the gate, with her bag held in front of her like a shield, and when she sees me she looks as if she's decided something and un-decided it."
        if d6_caller == "natsuki":
            show natsuki 5s zorder 2 at t11
            n 5s "Did you get my— no. Forget it. It wasn't important."
            "She goes in before I can say that I didn't listen to it. I didn't want to hear that she wasn't saying it."
            hide natsuki
        elif d6_caller == "yuri":
            show yuri 2a zorder 2 at t11
            y 2a "I rang yesterday. It's fine. I didn't leave anything. I mean, I left eight seconds of nothing. Sorry."
            "She smiles, a small apologetic one, and goes up the steps. I stand there knowing exactly how long eight seconds is."
            hide yuri
        else:
            show monika 1a zorder 2 at t11
            m 1a "Good morning. I left you a message. It's fine if you didn't listen. It was only a few seconds of me not knowing what to say."
            "She says it like a joke. I can see she has rehearsed the joke."
            hide monika
    call mini_lesson("day7")

    scene bg club_day
    with wipeleft_scene
    play music t3
    "Monika has the whiteboard to herself when I get to the clubroom, the marker already uncapped. The other three are in their places, like a stage set someone has rehearsed."
    show monika 1a zorder 2 at t41
    show sayori 1a zorder 2 at t42
    show natsuki 1c zorder 2 at t43
    show yuri 1a zorder 2 at t44
    show monika 1b zorder 2 at f41
    m "Festival week starts on Wednesday, so today is practice. Everyone gets a job and a partner, and the partners rotate."
    m 2a "Equal turns. That's the rule."
    show monika 1a zorder 2 at t41
    "She writes it on the board, and the board answers."
    call flicker
    "For a second, the whiteboard isn't a whiteboard. It's a column of names with something beside each one, in a font too sharp for the room."
    call afr_meter_flash(1.3)
    "Then it's white again, and she's holding a marker, and the only thing written on the board is the word EQUAL."
    python:
        d7_order = list(girls)
        renpy.random.shuffle(d7_order)
        d7_order.sort(key=lambda g: -attention[g])
        d7_i = 0
    while d7_i < 2:
        $ d7_g = d7_order[d7_i]
        call expression ("d7_react_" + d7_g)
        $ d7_i += 1
    "The other two say nothing. I get the strong feeling that's not because they didn't see it."
    menu:
        "Say you saw it too.":
            $ d7_flash = "saw"
            $ noticed += 1
            $ aware += 1
            mc "I saw it too. The board. It was a list."
            show natsuki 4b zorder 2 at f43
            n "You did? ...Okay. Okay. Not that I— okay."
            show natsuki 1c zorder 2 at t43
            show monika 1d zorder 2 at f41
            m "A trick of the light, I'm sure. These old boards."
            show monika 1a zorder 2 at t41
            "She says it kindly. She says it too fast. I notice Yuri letting out a breath she must have been holding since the board went white."
        "Say it looked like static.":
            $ d7_flash = "static"
            $ attend("monika", 1)
            mc "Probably static. Old board."
            show monika 1k zorder 2 at f41
            m "Exactly. Static."
            show monika 1a zorder 2 at t41
            "Relief goes across her face so fast I might have made it up. Natsuki's eyes narrow at me, and Sayori laughs, very lightly, and nobody else does."
        "Say nothing.":
            $ d7_flash = "silent"
            "I say nothing. The silence in the room is a different shape from the usual one. It has corners."
    hide monika
    hide sayori
    hide natsuki
    hide yuri

    call club_hub(7, 2, "Festival practice. Who do I help first?")
    $ d7_first = visited[0]
    call jealousy_spike(d7_first, None, "day7")
    call act1_poem_slot

    scene bg club_day
    with wipeleft_scene
    "Practice breaks up in dribs and drabs. The chairs get pushed in all wrong, and nobody fixes them, and that's the first time I've seen a chair left wrong in that room."
    "Natsuki is out of the door before the clock finishes the hour. Yuri follows, a few steps behind nobody. Sayori hangs on until her bag has exhausted every reason to be repacked."
    "Monika is the last one. She straightens the chairs, one by one, and doesn't look at me, and I'm fairly sure that's her way of saying she's looking."
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    return

# The two who speak first after the board flickers, strongest connection first.
label d7_react_sayori:
    show sayori 1l zorder 2 at f42
    s "Huh. Static, maybe? That's the second time that's happened. I think."
    s 1x "That's a funny thing to say. The second time. I'm not sure why I said that."
    show sayori 1a zorder 2 at t42
    return

label d7_react_natsuki:
    show natsuki 4b zorder 2 at f43
    n "Did the board just— no. No. I didn't see anything."
    show natsuki 5g zorder 2 at f43
    n "...Don't look at me like that. I'm looking at the board."
    show natsuki 1c zorder 2 at t43
    return

label d7_react_yuri:
    show yuri 2v zorder 2 at f44
    y "I saw it too. I think I did. Sorry."
    "She pulls her sleeve down over her wrist, and holds it there, like someone checking they're still in one piece."
    show yuri 1a zorder 2 at t44
    return

label d7_react_monika:
    show monika 1d zorder 2 at f41
    m "Static electricity. These old boards do that."
    "She says it a little too quickly, and her smile arrives a beat after the words."
    show monika 1a zorder 2 at t41
    return

# ---------------------------------------------------------------
label d7_sayori:
    scene bg club_day
    with wipeleft_scene
    "Sayori has spread a long sheet of coloured paper across two desks and is lettering FESTIVAL in bubble capitals. She has used four colours of pen, in an order that suggests she planned it, and then forgot."
    show sayori 1a zorder 2 at t11
    "She notices me, and does her slow restart, and slides a pen across the desk."
    s "You do the A. I always make the A look like it's falling over."
    "I do the A. It also looks like it's falling over. She laughs, and for once the laugh comes on time."
    if d6_window == "ask":
        s 1h "Thank you for asking yesterday, by the way. It's still in my pocket. I take it out sometimes, to look at it."
    elif d6_window == "wave":
        s 1b "You waved. I know I was slow. I was thinking about whether to wave with the other hand."
    s 1x "Do you ever feel like you've done a day before? Not like a memory. More like the day's a jumper that's been washed too many times."
    menu:
        "Say yes, honestly.":
            mc "Lately, yes. Quite a lot."
            $ noticed += 1
            $ attend("sayori", 2)
            s 1g "I thought it was just me being tired. I'm glad it isn't. That's an awful thing to be glad of."
            s 1h "Can we not tell anyone? I don't want it to be a thing yet."
        "Say it's probably tiredness.":
            mc "Maybe you're tired. I am."
            $ attend("sayori", 1)
            s 1a "Yeah. That's probably it. Tiredness is a good answer. It covers a lot."
            "She goes back to the C, and it comes out slightly too round."
    "We finish the S together. The paper is a little wet where she's pressed too hard with the felt tip, and we leave it to dry between us like something we both made."
    hide sayori
    return

label d7_natsuki:
    scene bg cooking_room
    with wipeleft_scene
    "Natsuki has taken over the cooking room's far counter, with the sort of tools only she thinks of as a normal amount. On a tray in front of her there are three cupcakes, each with a tiny sticky note in a tiny hand: A, B, C."
    show natsuki 1c zorder 2 at t11
    "She is pretending to read a recipe. She stops pretending as soon as I'm close enough to see her face."
    n 1c "Taste them. Say which is best. Don't say they're all good. That's useless."
    if d5_n_help == "pay":
        n 5g "And I still owe you for the butter. I've got it written down. It's not part of this."
    elif d5_n_help == "carry":
        n 5g "And thanks for the bag, I said it on the phone but I'm saying it again so it counts."
    elif d5_n_help == "leave":
        n 5s "And you saw me put the butter back on Saturday. I'm not mentioning it. I'm just telling you I know that you know."
    "I try A. The bottom is dark and bitter, with a burnt edge it hasn't quite forgiven itself for. B is so sweet it makes my teeth ache. C is exactly right. I don't know how else to put it."
    "She watches my face the entire time, and when I get to C her shoulders lower by about a centimetre."
    menu:
        "Pick C, and say why.":
            $ d7_n_choice = "honest"
            $ attend("natsuki", 2)
            mc "C. It's the only one that tastes like you meant it."
            n 4b "Obviously! I know that. I just wanted to hear you know it."
            n 5g "...That's actually a really nice thing to say. Don't say it again, I'll get weird."
        "Say they're all great.":
            $ d7_n_choice = "all"
            $ attend("natsuki", 1)
            mc "They're all great."
            n 4w "That's useless! I told you not to say that. Do it again, properly, or don't do it."
            "She sounds angry. She also puts a hand over her mouth, quickly, and I think it's because she's smiling."
        "Pick A, the burnt one.":
            $ d7_n_choice = "burnt"
            $ attend("natsuki", 1)
            mc "A. I like the edges."
            n 1l "That's the burnt one. You know that's the burnt one."
            n 5s "Don't be nice to me. It's worse. If you're going to be nice, at least be right about it."
    hide natsuki
    return

label d7_yuri:
    scene bg club_day
    with wipeleft_scene
    "Yuri is sorting poems for the festival display into neat piles, her tea untouched at her elbow. She's gone still over one page, and I don't think she's reading."
    show yuri 1a zorder 2 at t11
    "She doesn't look up when I come over. She turns the page so I can see it, and her hand is a little unsteady."
    y 2v "I found this in the pile. It's my handwriting. Almost. I don't remember writing the poem."
    "It's a poem about a house with one window too many. In the margin, in small, careful letters, there is a single line: Please be kind."
    if d5_y_felt_cold:
        "The page feels cold under my fingers, in a strip no wider than my palm. Yuri sees my face. She doesn't say anything. She doesn't need to."
    menu:
        "Tell her it looks like her writing.":
            $ d7_y_note = "hers"
            $ attend("yuri", 1)
            mc "It looks like yours."
            y 3f "That's what I'm afraid of. Because if it's mine, then I did it and forgot. And I don't know which of those is worse."
        "Ask what the line says.":
            $ d7_y_note = "asked"
            $ attend("yuri", 2)
            mc "What does the line say?"
            y 1u "Please be kind. I think I wrote it, once. In the margin of a book. It seems too small to be a message and too sincere to be a joke."
            y 2a "I only noticed because of the way the 'k' leans. It leans like me."
        "Say maybe someone wrote it for her.":
            $ d7_y_note = "someone"
            $ noticed += 1
            $ aware += 1
            $ attend("yuri", 1)
            mc "Maybe somebody wrote it for you. Somebody who couldn't say it out loud."
            y 1u "Somebody. Yes. That's what I thought, and then I thought I was being foolish."
            y 3a "Whoever they are, I hope they're all right. Isn't that a funny thing to wish for a handwriting?"
    "She slides the page back into the pile, but not at the bottom. She sets it on top, where she can see it."
    hide yuri
    return

label d7_monika:
    scene bg club_day
    with wipeleft_scene
    "Monika has pinned a long sheet to the corkboard, and she's going over it with a ruler, as if it might wander."
    show monika 1a zorder 2 at t11
    "It's a table: the four names down the side, the days of festival week across the top, and a row of small, neat marks beside each name. She angles herself to block it, in a way that looks casual until I look at her feet."
    $ d7_tallies = afr_d7_tallies()
    "Over her shoulder I read the marks. [d7_tallies]."
    m 1b "It's a rota. So the time gets shared fairly. Nobody gets more than two afternoons in a row. That's the rule."
    if d6_promised:
        m 1k "And you came. Today. You promised, and you came. I put a mark by it."
        "I don't see where. I suspect I'm not meant to."
    python:
        d7_top = max(attention.values())
        d7_leaders = [g for g in girls if attention[g] == d7_top]
    if "monika" in d7_leaders and len(d7_leaders) == 1:
        m 2a "Don't read anything into mine. I only keep it low so that it looks even."
        "It's a slip, and she hears it a second after I do. She caps the pen with a little click."
    menu:
        "Say the rule sounds fair.":
            $ d7_rule = "fair"
            $ control += 1
            $ attend("monika", 1)
            mc "It sounds fair."
            m 1k "Thank you. That's exactly what I was hoping you'd say."
            "She's relieved, and she's careful about how much of it she lets me see."
        "Say people aren't a rota.":
            $ d7_rule = "people"
            $ noticed += 1
            $ attend("monika", 1)
            mc "People aren't a rota, Monika."
            m 1d "No. They aren't. I know that."
            m 1c "I'd just rather have a rota than a list of who was hurt."
        "Ask who the tally is for.":
            $ d7_rule = "who"
            $ noticed += 1
            $ aware += 1
            mc "Who's the tally for?"
            m 1d "The club."
            m 1c "...For whoever's keeping score. I mean, it's for me. Obviously, it's for me."
            "She laughs, and it doesn't sound like her laugh, and she knows it."
    hide monika
    return

# ---------------------------------------------------------------
# Natsuki - after Day 7
# ---------------------------------------------------------------
label persp_natsuki_day7:
    call persp_in("natsuki")
    scene bg natsuki_kitchen
    with dissolve_scene_full
    play music t8
    "I hold the tray against my chest and walk past the lounge on the side of the floor that doesn't creak. Dad's shoes are by the door, and the TV is on, and the house is the sort of quiet that's listening."
    "I put the tin behind the flour. I put the tray in the oven, on low, with the door open a crack, so it won't make the clicking noise."
    "I'm good at this. Nobody sees me be good at this. That's the whole point."
    if "natsuki" in visited:
        if d7_n_choice == "honest":
            "He picked C. He said it was the only one that tasted like I meant it. Nobody's ever said that to me. I wrote it on the inside of my wrist, very small, in the place where the sleeve covers it."
        elif d7_n_choice == "all":
            "He said they were all great. That's the worst thing you can say to a person who's trying. But I saw his face. He was trying to be kind. I get that, even when it's useless."
        else:
            "He picked the burnt one. He said he liked the edges. I told him not to be nice. I'm so angry about it, and I don't know why I'm smiling in the dark."
    else:
        $ fname = afr_gname[visited[0]]
        "He went to [fname] first. That's fine. It's what the rota's for. I'd have been over there too if I wasn't too proud to bring cupcakes to someone who'd chosen someone else."
    "I saw the board. I always see it first. I'm not saying that to be weird, it's just how my eyes work. It wasn't a list of names. It was a list of me."
    $ a_n = attention["natsuki"]
    $ top_n = max(attention.values())
    "There was a number next to my name. [a_n]. The biggest number on the board was [top_n]. I don't know what it measures. It's not even a good number. I'd have liked it to be bigger."
    if d7_flash == "saw":
        "And he said he saw it too. He said it out loud, in front of everyone. I thought: oh. It isn't only me."
    "Upstairs, a door shuts, and I flinch, and I get angry that I flinched. I pull the tray out too soon, and the tops are pale and soft in the middle."
    "I eat one anyway, standing up in the dark, and it tastes like something I might get right next time."
    call persp_back
    return
