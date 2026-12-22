# Act 1, Day 4 - the slip

label act1_day4:
    call mini_lesson("day4")
    scene bg club_day
    with dissolve_scene_full
    play music t3

    "Friday. I checked three times on the way here, and each time the date seemed to be right. That should have been reassuring."
    call d4_lunch
    call d4_festival_talk

    scene bg club_day
    with wipeleft_scene
    "The club has gone quiet in a purposeful way. Monika stands at the head of the room with a sheet of paper held against her chest, waiting for us to settle."
    show monika 1b zorder 2 at t11
    "She smiles, and I try to decide whether it's the same smile as yesterday."
    m "Festival's coming up, so let's plan. One job each, and everyone gets a partner for a little while."
    m 2b "Sayori, posters. Natsuki, baking. Yuri, decorations."
    m 1a "And [player] floats."
    hide monika

    show natsuki 4c zorder 2 at t31
    show sayori 4a zorder 2 at t32
    show yuri 1a zorder 2 at t33
    show natsuki 4b zorder 2 at f31
    n "Floats? No. Baking needs two people."
    show natsuki 1c zorder 2 at t31
    show sayori 1b zorder 2 at f32
    s "Posters need two people too. One to draw and one to say it's good."
    show sayori 1a zorder 2 at t32
    show yuri 2a zorder 2 at f33
    y "I don't want to push, but... that ladder looks really wobbly."
    show yuri 1a zorder 2 at t33
    "All three are looking at me. Sayori's fingers are tangled in her sleeve, Natsuki is pretending to examine her nails, and Yuri's eyes are fixed on the middle distance. Nobody blinks. I count four seconds, then six."
    show sayori 1a zorder 2 at f32
    s "Choose!"

    menu:
        "Bake with Natsuki.":
            mc "I'll bake with Natsuki."
            $ attend("natsuki", 3)
            call d4_natsuki
        "Make posters with Sayori.":
            mc "I'll do the posters with Sayori."
            $ attend("sayori", 3)
            call d4_sayori
        "Hang decorations with Yuri.":
            mc "I'll help Yuri with the decorations."
            $ attend("yuri", 3)
            call d4_yuri
        "Say you'll plan with Monika.":
            mc "I'll plan with Monika."
            $ attend("monika", 3)
            call d4_monika

    $ d4_chosen = _return
    call d4_others(d4_chosen)
    call jealousy_spike(d4_chosen, None, "day4")
    call d4_goodbyes
    call d4_slip
    call d4_station
    call d4_end
    return

label d4_natsuki:
    scene bg club_day
    show natsuki 1a zorder 2 at t11
    with wipeleft_scene
    "Natsuki's mouth tightens, as if she's trying to stop it from doing anything else, and her eyes slide away to the ceiling."
    n "Good. I mean, whatever. It's fine."
    "She marches me down to the cooking room, which she has apparently booked already."
    scene cg_natsuki_baking
    show natsuki 1c zorder 2 at t11
    with dissolve_cg
    "She lays out a recipe card. Under QUANTITY she has written 2 and pressed hard enough to tear it."
    n 1l "We're testing the small batch. Just enough for two."
    mc "The festival has more than two people."
    n 2c "Does it?"
    n 4w "It's a test batch! Stop being weird and measure the flour."
    "We work shoulder to shoulder. It's the easiest quiet I've had all week."
    n 1c "You're not bad when you're only doing one thing."
    scene bg club_day
    with dissolve_cg
    return "natsuki"

label d4_sayori:
    scene bg club_day
    show sayori 4r zorder 2 at t11
    with wipeleft_scene
    "Her whole face softens, slowly, like she can't quite believe it."
    s "Yes. Sit, sit. You do the letters."
    scene cg_drawing
    with dissolve_cg
    "She draws five stick people holding books. Then she colours one of them in until it's only a shape."
    mc "What did that one do?"
    s 1a "I went over the lines. I didn't want to waste it."
    s 1x "I like today. If I could only keep one, it might be this one."
    mc "You don't have to choose. There'll be others."
    s 1k "Promise there'll be others?"
    mc "Promise."
    s 4a "Okay. I'll remember you said it."
    scene bg club_day
    with dissolve_cg
    return "sayori"

label d4_yuri:
    scene bg club_day
    show yuri 1a zorder 2 at t11
    with wipeleft_scene
    "She presses her hands together, and I think I see her breath catch."
    y "Thanks. Hold it right here, and don't let go until I say, okay?"
    "I hold the foot of the ladder. She hangs paper lanterns along the window, over the cold line."
    scene cg_yuri_ladder
    show yuri 1a zorder 2 at t11
    with dissolve_cg
    y 3a "From up here the room looks arranged. As though someone set it out to be seen from one direction."
    mc "Which direction?"
    "She doesn't point at the door, or the window."
    y 2v "That one."
    "She is looking straight out of the room."
    y 1s "You can let go now. Unless... you don't want to."
    scene bg club_day
    with dissolve_cg
    return "yuri"

label d4_monika:
    scene bg club_day
    show monika 1d zorder 2 at t11
    with wipeleft_scene
    "She blinks, and the corners of her smile tilt a fraction slower than they should."
    m "With me? Planning is pretty boring."
    mc "I don't mind."
    m 1b "No. You didn't last time either."
    mc "Last time?"
    m 1k "Last time you helped with the chairs!"
    "We fill in the timetable. She writes each name into a slot, rubs it out, and measures the slots again."
    m 1a "Equal. There."
    m 2a "It was kind of you to pick me. Really. I just hope I can afford it."
    return "monika"

label d4_others(chosen):
    scene bg club_day
    with wipeleft_scene
    "Partway through, I look up."
    if chosen != "sayori":
        show sayori 1k zorder 2 at t11
        "Sayori is drawing alone. She smiles when she catches me. The smile comes a moment late."
        hide sayori
    if chosen != "natsuki":
        show natsuki 5s zorder 2 at t11
        "Natsuki has turned her desk so that her back is to me. In the window's reflection she is watching."
        hide natsuki
    if chosen != "yuri":
        show yuri 4a zorder 2 at t11
        "Yuri hasn't turned a page in some time. Her tea has a skin on it."
        hide yuri
    if chosen != "monika":
        show monika 1c zorder 2 at t11
        "Monika is watching the other three, then me, then the other three, like someone adding a column."
        hide monika
    return

label d4_slip:
    stop music fadeout 2.0
    scene bg club_day
    with wipeleft_scene
    show monika 1b zorder 2 at t11
    play music t9
    m "Great work, everyone! Same time Monday."
    "Sayori, Natsuki and Yuri pick up their bags. They reach the door together and file out without a word to each other."
    m 1a "[player]? One second."
    m "I wanted to say you did better this time."
    mc "This time?"
    call flicker
    m 1d "This week. I said this week."
    if noticed > ignored:
        mc "You didn't. And you've been steering me off things since Tuesday."
        "She doesn't deny it straight away. That's worse than if she had."
        m 1c "You notice a lot."
        m "Noticing is expensive. Every time you stare at a crack, it has to decide what's behind it."
        m 1a "Let me look after the cracks. You just enjoy the club."
    else:
        mc "Sure. This week."
        m 1k "See? Easy!"
        m 1a "You're very comfortable to have around. Stay like that for as long as you can."
    menu:
        "Ask what happened last time.":
            $ noticed += 1
            $ attend("monika", 1)
            mc "What happened last time, Monika?"
            "Her mouth opens. For a while nothing comes out of it."
            m 1c "Everyone wanted the same afternoon."
            m 1a "Have a lovely weekend."
        "Offer to help with whatever is wrong.":
            $ attend("monika", 2)
            mc "If something's wrong, I can help."
            "She stares at me."
            m 1c "Don't offer that unless you mean to do it more than once."
        "Let it go.":
            $ ignored += 1
            mc "See you Monday."
            "The relief on her face is so large that I almost take it back."
    return

label d4_end:
    scene bg residential_day
    with dissolve_scene_full
    stop music fadeout 2.0
    play music t2
    $ fav = favourite()
    "Halfway home my phone buzzes. A message, no preview."
    if fav == "sayori":
        "Sayori: you said there'd be others"
        "Sayori: i've saved you one. its today again if you want it"
    elif fav == "natsuki":
        "Natsuki: i made the batch again. 2"
        "Natsuki: dont tell me you're too full. you havent had anyone elses"
    elif fav == "yuri":
        "Yuri: I finished the book. The extra window is on the last page."
        "Yuri: Someone is looking through it. They have your patience."
    else:
        "Monika: I've made the timetable even."
        "Monika: I had to take a little from somewhere. Please don't go looking."
    "I read it at the corner. When I look up, someone is standing where Sayori usually waits."
    scene cg_sayori_corner
    show sayori 1a zorder 2 at t11
    with dissolve_cg
    $ renpy.pause(1.5)
    scene bg residential_day
    "Then nobody is."

    stop music fadeout 3.0
    call flicker
    scene black with dissolve_cg
    "Is it still your attention if you didn't choose where it went?"
    "End of Act 1."
    return
