# Act 1, Day 3 - the first jealousy

label act1_day3:
    scene bg club_day
    with dissolve_scene_full
    play music t6

    "I don't remember this morning. I remember opening the clubroom door."
    "Sayori is asleep on her arms. Natsuki is on tiptoe at the closet. Yuri is rinsing cups."
    "Monika is writing the date. She gets as far as the first letter and puts the cap back on."

    "I have time to help one of them before the meeting."
    menu:
        "Reach the shelf for Natsuki.":
            $ attend("natsuki", 2)
            call d3_help_natsuki
        "Help Yuri with the cups.":
            $ attend("yuri", 2)
            call d3_help_yuri
        "Wake Sayori.":
            $ attend("sayori", 2)
            call d3_help_sayori
        "See what's wrong with Monika's marker.":
            $ attend("monika", 2)
            call d3_help_monika

    if _return != "natsuki":
        call d3_caught

    call d3_word_game
    call d3_sayori_poem
    call d3_monika_redirect

    scene bg club_day
    with wipeleft_scene
    show yuri 1a zorder 2 at t11
    "Yuri stops me by the window on my way to the door."
    y "Stand here a moment. Please."
    y 2a "Do you feel it? Warmer on one side."
    "I don't. Then I do: a line of cold down the air, no wider than a page."
    y 2v "It was a thin place on Tuesday. Today I think it's a cut."
    mc "Cut by what?"
    y 1u "I don't know. But it looks as though it was made from the outside."
    y 1s "Don't tell the others. They would only stand in it."

    call d3_walk

    stop music fadeout 3.0
    scene black with dissolve_cg
    return

label d3_help_natsuki:
    scene bg club_day
    show natsuki 1c zorder 2 at t11
    with wipeleft_scene
    n "I had it."
    mc "You were climbing the shelves."
    n 4w "And it was working!"
    "I pass the box down. There's a label on it in her handwriting: DO NOT REARRANGE."
    n 1a "Somebody moved volume two behind volume four."
    mc "Somebody?"
    n 2c "Somebody who keeps coming in here when I'm not looking."
    n 5s "You can hold the box. Just you."
    return "natsuki"

label d3_help_yuri:
    scene bg club_day
    show yuri 1a zorder 2 at t11
    with wipeleft_scene
    y "You needn't. I like the warm water."
    "I take the cloth anyway. She hands me the cups one at a time, and waits for each to come back."
    y 3a "Five cups. Mine, yours, and three."
    mc "Three others?"
    y 1a "Four. Did I say three?"
    y 1s "It's easy to lose count when only two are standing here."
    return "yuri"

label d3_help_sayori:
    scene bg club_day
    show sayori 1g zorder 2 at t11
    with wipeleft_scene
    s "Five more minutes..."
    "I shake her shoulder. She sits up with the print of her sleeve on her cheek."
    s 1b "You're here. Good. I dreamed you went home a different way."
    mc "I only know one way."
    s 1x "That's what I told you! In the dream. You didn't listen."
    s 4a "Stay while I wake up properly?"
    return "sayori"

label d3_help_monika:
    scene bg club_day
    show monika 1d zorder 2 at t11
    with wipeleft_scene
    m "It's not the marker."
    mc "Then what is it?"
    "She looks at the single letter on the board."
    m 1a "I wasn't sure which day to put."
    mc "It's Thursday."
    "She closes her eyes, very briefly."
    m 1b "Thursday. Good. Thank you for being certain."
    return "monika"

label d3_caught:
    scene bg club_day
    show natsuki 4c zorder 2 at t11
    with wipeleft_scene
    n "So I nearly broke my neck getting that box down. Thanks for asking."
    n 1c "You looked busy."
    menu:
        "Apologise and give her your attention.":
            $ attend("natsuki", 2)
            mc "Sorry. I should have seen."
            n 1g "...Yeah. You should've."
            n 1l "Sit there. No, there. Where I can see you without turning round."
        "Say the other one needed you.":
            mc "I was helping someone else."
            n 4w "Everybody needs help when you're standing there. Funny, that."
        "Tease her for being jealous.":
            $ attend("natsuki", 1)
            mc "Are you jealous?"
            n 4b "Of who? Name them. Go on."
            "I open my mouth and, for one stupid second, can't think of a single name."
            n 2c "That's what I thought."
        "Change the subject.":
            mc "Did you find volume two?"
            n 5s "It's where I put it now."
    return

label d3_sayori_poem:
    scene bg club_day
    show sayori 1a zorder 2 at t11
    with wipeleft_scene
    s "I fixed my poem. Look! It's better now."
    call afr_poem("sayori", "Window", "I left the window open.\n\nYou were on the other side of the room\nand then you were on the other side of the room.\n\nThat's fine.\nThat's fine.\n\nI have lots of mornings.\nYou can have one of hers.")
    show sayori 1a zorder 2 at t11
    mc "Who's 'her'?"
    s 1b "Who's who?"
    "I point. The last line reads: You can have one of mine."
    call afr_crack("You can have one of hers.")
    s 1g "[player]? You've gone a funny colour."
    menu:
        "Tell her the words changed.":
            $ noticed += 1
            mc "It said something else a second ago."
            s 1k "Words don't do that."
            "She folds the page into quarters, then eighths."
            s 1d "If they did, you'd tell me first. Right?"
        "Say you misread it.":
            $ ignored += 1
            mc "Just read it wrong."
            s 4a "Silly. You read me wrong all the time."
            s 1a "I don't mind."
        "Ask what's been on her mind.":
            $ attend("sayori", 2)
            mc "What were you thinking about when you wrote it?"
            s 1h "That there's only so much of an afternoon."
            s 1k "And I'd like a big piece. Is that greedy?"
        "Suggest showing the others.":
            mc "Let's get Monika to read it."
            s 1g "Oh. Do we have to share that part too?"
    return

label d3_monika_redirect:
    scene bg club_day
    with wipeleft_scene
    $ fav = favourite()
    if fav == "monika":
        show monika 1a zorder 2 at t11
        m "You've been keeping me company a lot."
        m 2a "I like it. But the others count these things, even when they don't know they're counting."
        m "Would you sit with them for a bit? For me?"
    else:
        show monika 1b zorder 2 at t11
        if fav == "sayori":
            m "Could I borrow you? You've had a lot of Sayori today."
        elif fav == "natsuki":
            m "Could I borrow you? Natsuki's had you for a while."
        else:
            m "Could I borrow you? You've been with Yuri quite a lot."
        m 2a "It's nothing bad. Things just go more smoothly when it's even."
    menu:
        "Go along with it.":
            $ attend("monika", 1)
            m 1k "Thank you. That makes it so much easier."
        "Push back.":
            mc "I can sit where I like."
            m 1d "Of course you can."
            m 1c "I'm only telling you what it costs."
        "Ask why it matters.":
            $ noticed += 1
            $ attend("monika", 2)
            mc "What happens if it isn't even?"
            "She looks past my shoulder, at the other three."
            m 1c "Someone gets thinner."
            m 1k "Skips lunch, I mean! Gets upset. You know."
        "Make a joke of it.":
            mc "Should I use a timer?"
            m 1k "Ha!"
            "The laugh arrives a fraction before I finish the sentence."
    return
