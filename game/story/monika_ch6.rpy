# Monika route, Chapter 6: Equal Shares

default m6_skipped_group = False
default m6_asked_why = False

label monika_ch6:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "On Monday she's pinned a new sheet to the corkboard. It's a timetable, in four colours, with every lunch hour and every free period divided into neat boxes. My name is in a lot of them. So are the others', in smaller handwriting."
    "I'm reading it when she comes up beside me. I don't hear her. She does that, sometimes, as if the floor had decided to be quiet for her."
    show monika 1a zorder 2 at t11
    m 1a "Do you like it? I wanted it to be fair. Everyone gets their share of you. Nobody has to ask."
    "She says it brightly. She's holding her clipboard against her chest, with both arms, the way you'd hold something that might get taken."
    $ afr_cameo("principal", "uniform", "neutral", "right")
    "A man in a charcoal suit stops at the corkboard on his way past, and reads her timetable with his hands clasped behind his back, like a man inspecting troops."
    principal "This is the festival schedule? Immaculate, as usual. The board will be pleased, and so shall I."
    "Monika's smile doesn't move by a millimetre. I've never seen anyone hold a smile so well."
    principal "Just remember, Monika. A club is only as good as the day it's seen on. We can't have it look anything less than perfect."
    m 1a "Of course. It will be."
    $ afr_cameo_hide("principal")
    "He nods and goes. She watches him all the way to the end of the corridor. The clipboard shifts in her arms, as if it had got heavier."
    $ fair_asked = False
    $ fair_done = False
    while not fair_done:
        menu:
            "Say it feels a bit like being scheduled.":
                mc "It's kind of... a lot of boxes. I feel a bit like a bus."
                m 1b "A bus! Oh no. Okay. A bus on a very good route."
                "She laughs, and it's real, and it also arrives a beat later than the joke."
                m 1a "I know. I know it's a lot. But if I don't write it down, I'll lose count, and then someone ends up with nothing, and I can't have that."
                $ fair_done = True
            "Ask why she cares so much about it being fair." if not fair_asked:
                mc "Why does it matter so much to you that it's even?"
                $ m6_asked_why = True
                $ aware += 1
                m 1d "Because I've seen what happens when it isn't."
                m 1a "I mean... in stories. You know. In poems. It never ends well."
                "She smiles, and puts a pencil behind her ear, and doesn't look at me for a second longer than she needs to."
                $ fair_asked = True
                m 1a "So? Do you like it, or not?"
            "Tell her it's a good idea.":
                mc "It's a good idea. Thanks for thinking of it."
                $ control += 1
                m 1k "I knew you'd see it."
                "The pleasure on her face is so open that I feel a bit sick, in a way I can't explain. She isn't asking for anything wrong. It just feels like being held very, very carefully, by someone who's afraid to let go."
                $ fair_done = True
    hide monika

    scene bg corridor
    with wipeleft_scene
    "By Wednesday I've followed the sheet three days in a row. Lunch with Natsuki on the stairs, where she pretends she isn't pleased. A free period with Yuri, who reads aloud in a voice so quiet I lean in. The walk home with Sayori, who talks the whole way and doesn't once mention how tired she looks."
    "Every time I finish with one of them, I look up, and somebody has seen. Monika, at the end of a corridor, ticking a box. Monika, across the courtyard, not quite waving."
    "I wonder if she's watching me, or watching the sheet."
    call side_visit(True)
    stop music fadeout 1.0

    scene bg club_day
    with dissolve_scene_full
    play music t7
    "On Thursday there's a group reading planned. The sheet says so, in green: 'ALL TOGETHER, 3:30'. I'm early, and so is Natsuki."
    show natsuki 1c zorder 2 at t11
    n 1c "Don't. Look. At me."
    "She's sitting with her arms crossed, in the chair nearest the door, with her bag on her lap like a fence. She's been crying, or very nearly. Her nose is pink."
    n 1g "It's stupid. It's just a stupid sheet. But my box is the smallest one, and there's a little frowny face next to it."
    n 4b "Monika drew it. I'm sure she didn't mean it. She probably meant it as, like, a joke. Or encouragement. It's a very tiny frowny face."
    "She says it fast, and doesn't look at me. I'm not sure whether she wants me to laugh, or to say it's nothing, or to tell her that she isn't small."
    menu:
        "Tell her the box isn't what matters.":
            mc "It's just a box. I don't think the size means anything."
            n 1c "...Then why did she make them different sizes?"
            "It's a very good question. I don't have an answer, and I can see her see that."
        "Ask if she wants to skip the reading.":
            mc "We could skip it. Go and get a drink or something."
            $ m6_skipped_group = True
            $ attend("natsuki", 1)
            n 4w "You can't just SKIP it. It's on the sheet."
            n 1l "...Where do you want to go, though?"
        "Offer to swap her box with a bigger one.":
            mc "I could swap with someone. Give you a longer one."
            n 4b "Don't be dumb! You can't barter yourself! You're not a, a, whatever. A trading card."
            n 1l "...Though maybe. A bit. If it's easy."
    hide natsuki

    if m6_skipped_group:
        scene bg corridor
        with wipeleft_scene
        "We slip out together. We don't go far: a vending machine at the end of the science corridor, a can of something orange that she insists on paying for, and a bench under a window."
        show natsuki 1l zorder 2 at t11
        n 1l "Don't tell anyone. Seriously. If Monika finds out I'm the reason the reading's short, she'll do the face."
        mc "What face?"
        n 4c "The one that looks like she's smiling. You know the one."
        "I do. I'm a bit surprised that Natsuki does."
        n 1c "She's nice. I know she's nice. She just... counts. All the time. And I've noticed that when I'm counted, I'm a number, and when I'm not, I'm a person, and I'd rather be the second one."
        "She looks at her can for a while. Then she says, very quietly, 'Thanks for noticing.' She doesn't look at me when she says it, and she's blushing, and for once she doesn't try to hide it."
        hide natsuki
        scene bg club_day
        with wipeleft_scene
        "We get back eight minutes late. The reading has started. Monika is mid-sentence, standing at the board. She stops. She looks at me, then at Natsuki, then at the clock."
        show monika 1a zorder 2 at t11
        m 1a "Oh good! Wonderful. We were just about to start."
        "She isn't annoyed. That's what scares me. She has put the smile where the annoyance should be, with such care that you can't see the join."
        hide monika
    else:
        "The others arrive. The reading goes ahead, all together, as planned. It's a good one. Sayori laughs at the right places. Yuri reads very softly. Natsuki's poem makes the room go quiet in a way that I think is the nicest sort. Monika ticks her sheet."
        "Afterwards, Natsuki catches my eye over her shoulder, and it's a small look, a brief one. It says 'thanks', or 'don't make it weird'. I think it says both."

    scene bg residential_day
    with dissolve_scene_full
    play music t3
    "Walking home, I try to count the day. I get as far as: three girls, one sheet, a small frowny face. Then I lose the thread. I wonder if that's what she meant."
    "A text lights my phone, from Monika: 'Thank you for today. I know it isn't easy to be shared. I'm grateful you try.' It's polite. It's kind. It's got a little cluster of full stops at the end, as if she'd written something else first and rubbed it out."
    show natsuki 4b zorder 2 at t11 with dissolve
    n 4b "Hey! Hey, wait."
    "She's jogging after me with her bag bouncing on one shoulder, out of breath, with a plastic container clutched in both hands."
    n 1l "Here. It's cupcakes. They're not, like, a thank-you. I made too many. They're going stale. You can have them."
    n 1c "And, um. If you ever want to just... do something that isn't on the sheet. I'm around. At the bakery. Or the kitchen. Or wherever."
    "She says all of it to the pavement, then shoves the box at me and goes pink to her ears."
    hide natsuki
    call switch_offer("natsuki")
    if switch_pending or afr_ended:
        return

    "I carry the box home with two hands. It's still warm. It smells like vanilla and the faintest, sweetest trace of something burnt."
    "On the lid, in black marker, there's a very small drawing of a frowning face, with a line drawn through it."
    stop music fadeout 3.0
    return
