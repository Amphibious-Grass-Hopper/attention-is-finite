# Monika route, Chapter 8: The Bad Meeting

default m8_listened = 0
default m8_pushed = 0

label monika_ch8:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "It starts as a small thing. A stack of poems has gone out of order, and Natsuki's is on the bottom, and Natsuki says so, in a tone that's only slightly sharper than usual."
    show monika 1a zorder 2 at t21
    show natsuki 1c zorder 2 at t22
    m 1a "It's just the order I found them in. I'll fix it."
    n 1c "You always fix it. Why's it always fixed? Why's it never just wrong?"
    "I'm about to say something, and I don't. Monika has stopped with the pile in her hands."
    m 1a "I'm sorry?"
    n 4b "Never mind! Forget it. I didn't mean anything."
    "The room has gone quiet in the particular way of a room that's decided not to notice something."
    show sayori 1h zorder 2 at t31
    s 1h "Uh. Should I get the biscuits out? There's a, a new kind."
    m 1a "That's very kind, Sayori. Not just now."
    "She says it so warmly. It lands so flatly. Sayori's smile slides, a little, and she sits down."
    show yuri 1a zorder 2 at t33
    y 1a "I, um. I think maybe we could all... just breathe."
    "Monika turns to look at her. Yuri shrinks. It's not an unkind look. It's not a look at all. It's the absence of the usual one."
    m 1d "Everyone. Please. I just need to... one minute."
    "She puts the poems down, very precisely, in a straight line. She sets the pen on top. She squares it."
    if nb_monika_resident:
        "I think of a man at the bus stop who has never heard her finish the piece. I don't say so. She would hate that I had been on that road at all."
    "And then she keeps going. She straightens the pen, and the line of poems, and the stapler, and a mug that isn't hers. She moves faster. Her hands start to shake and she tucks them behind her."
    m 2b "I had it all worked out. I had it organised, and I had it in the right order, and I don't understand why it won't, why, it should have been fine, I did the sheet, I made it equal, I made it FAIR."
    "Her voice cracks at the last word. She puts a hand over her mouth, as if she could take it back."
    hide natsuki
    hide sayori
    hide yuri
    "Nobody moves. I realise they're all looking at me."
    menu:
        "Go to her, and just stay close.":
            $ m8_listened += 1
            "I cross the room. I don't touch her. I stand where she can see me, near enough that she doesn't have to look up."
            mc "I'm here. You don't have to say anything."
            m 2b "I'm sorry. I'm sorry, I'm sorry, this isn't what I meant, I wanted it to be nice."
        "Say it's fine and suggest a break.":
            $ m8_pushed += 1
            mc "It's fine! Everything's fine. Why don't we take five minutes?"
            m 1d "...Fine. Yes. Of course. Five minutes. That's very sensible."
            "The word 'fine' goes through her face like a draught under a door. I've said the thing that's easy. I can tell it wasn't the thing she needed."
        "Ask what she needs.":
            $ m8_listened += 1
            mc "What do you need right now? Not what the club needs. You."
            m 1d "I... don't know. Nobody's ever put it that way."
            "She looks astonished, and then very tired, and then, briefly, nearly happy, the way you look when someone's found the right key."
        "Tell her she's overreacting.":
            $ m8_pushed += 2
            $ control += 1
            mc "Hey. You're overreacting a bit. It's only a pile of poems."
            "I regret it as I say it. Her face does something complicated and then goes completely smooth."
            m 1a "Of course. You're right. I'm being silly."
            "The smile comes back. It's flawless. It's the worst thing I've seen all week."

    if m8_listened >= 1 and m8_pushed == 0:
        "She breathes in, and out. She takes the pen off the poems, and turns it over in her fingers, and looks at it as if she's never seen one."
        m 1c "Thank you. I think... I think I needed someone to say I didn't have to be right."
        "She puts the pen down crooked. It's a tiny thing. I think it's the bravest thing I've seen her do."
        $ attend("monika", 2)
    elif m8_pushed >= 2:
        "She tidies the room. She is very calm. She tidies it so thoroughly that when she's done, I can't tell anyone has been there at all."
        "She says goodnight to each of us by name, with a small, kind, perfect smile, and I walk home with the nasty, certain feeling that I've watched something close."
        $ control += 1
    else:
        "She gets through the rest of the meeting. She's a little too bright, and a little too quick, and when she says 'Lovely, thank you everyone', there's a crack in the second word that she tries to smooth over."
        $ attend("monika", 1)

    hide monika
    scene bg corridor
    with wipeleft_scene
    show natsuki 4w zorder 2 at t11
    n 4w "Hey. HEY. Wait up."
    n 1c "I was horrible. I know I was horrible. I said the thing and I knew exactly what I was doing and I did it anyway."
    n 1l "I think I wanted to see if she'd... I don't know. Slip. Say something real. Which she did, and it was awful, and I feel like a total jerk."
    mc "You didn't do it to be cruel."
    n 4b "Doesn't matter. I still did it."
    "She kicks the wall, gently. She's holding herself very stiffly, with her arms wrapped round her own ribs."
    hide natsuki
    call persp_monika_ch8
    return

label persp_monika_ch8:
    call persp_in("monika")
    scene bg club_day
    with Dissolve(0.5)
    play music t9
    "I knew it would happen. I've known for weeks. I had a plan for it, a good one, with a smile and a joke and a quick change of subject."
    "It didn't work. I was ready for it, and it didn't work, and I stood in front of everyone I'm trying to protect and cried over a stapler."
    "The worst part isn't that they saw. The worst part is that I wanted them to."
    "I'm so tired of being the one who's fine. I'm so tired of organising other people's feelings into boxes with their names on, and ticking them off, and ending up with nothing left for my own."
    if m8_listened >= m8_pushed:
        "He came across the room. He didn't say much. It was the most generous thing anyone's done for me, and I haven't thanked him, because I don't think I could do it without it turning into the other thing."
    else:
        "He came across the room, and he tried to fix it. I could hear that he meant well. It wasn't what I needed, but nobody has come across a room for me in a very long time, and I haven't told him that either."
    "I'd like to believe that I'm going to do better. I've said that every time. I do mean it, every time. It's just that meaning it isn't enough."
    "I put the pen back on the stack, a little crooked. Tomorrow I'll straighten it. I think. I haven't decided."
    call persp_back
    return
