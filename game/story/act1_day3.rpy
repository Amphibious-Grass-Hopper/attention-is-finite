# Act 1, Day 3 - the first jealousy (revised, with hub)

label act1_day3:
    call d3_morning

    scene bg club_day
    with dissolve_scene_full
    play music t6

    "I don't remember walking here. I remember the door under my hand, and the feeling of having arrived in the middle of something."
    "The room is quiet. Sayori is asleep on her folded arms with a sweet wrapper stuck to her cheek, and Natsuki is on a stool at the closet, stretching toward the top shelf."
    "Yuri is at the little sink, rinsing cups one at a time, and Monika stands at the whiteboard with the marker uncapped. She's written one letter of the date, and she doesn't write another."
    "There's a few minutes before the meeting. I could help one of them, if I can work out which of them would want it."

    call club_hub(3, 2, "Who can I help before the meeting?")

    call d3_word_game
    call d3_sayori_poem
    call d3_monika_redirect

    scene bg club_day
    with wipeleft_scene
    "When the meeting breaks up I linger by the window, watching the others drift out in ones and twos."
    "A light touch lands on my sleeve. Yuri has crossed the room without a sound, and she's looking at me as though she's still deciding whether to speak."
    show yuri 1a zorder 2 at t11
    "She tucks her hair behind her ear, then lets it fall again, and she keeps her voice low."
    y "Can you stand here for a second? Just... here."
    y 2a "Do you feel it? It's warmer on one side."
    "I don't, at first. Then I do: a thin line of cold in the air, no wider than a page."
    y 2v "It was a thin place on Tuesday. Today I think it's a cut."
    mc "Cut by what?"
    "She looks at me for a long moment, and I can't tell whether she's afraid I'll laugh or afraid I won't."
    y 1u "I don't know. But it feels like it was made from the outside."
    y 1s "Please don't tell the others. They'd just stand in it."

    scene bg club_day
    with wipeleft_scene
    "Before the meeting ends Monika hands out paper again. The little ritual is already starting to feel like part of the furniture."
    "'Another exercise first,' she says, 'and then your homework.'"
    call afr_class_exercise(3)
    "She gives each of us a sheet. 'A poem for tomorrow, as usual. Write it tonight.'"

    call d3_walk
    call d3_home

    stop music fadeout 3.0
    scene black with dissolve_cg
    return

label d3_natsuki:
    scene bg club_day
    with wipeleft_scene
    "I cross the room slowly, so I don't startle her. Natsuki's stool wobbles each time she shifts her weight, and the box she wants stays maddeningly out of reach."
    "She hasn't noticed me. I'm not sure if I should say something or just stand near the stool in case."
    show natsuki 1c zorder 2 at t11
    "The stool tips. I catch it, and she shrieks, a short, mortified sound, and clutches the shelf."
    n "I had it! I was— I'm fine. Let go. You can let go."
    mc "I think it's the stool that needs holding, not you."
    "Her ears are scarlet. She climbs down with as much dignity as she can manage, which is not much."
    n 5s "It's the blue box. Not that I need you to get it."
    "I reach it down. There's a label in her handwriting on the lid: DO NOT REARRANGE."
    n 1g "Somebody moved volume two behind volume four."
    mc "Somebody?"
    n 2c "Somebody who keeps coming in here when I'm not looking."
    "She hugs the box to her chest, and glances up at me quickly, almost shyly."
    n 5s "...You can hold the other one, if you want. If you've got nothing better to do."
    return

label d3_yuri:
    scene bg club_day
    with wipeleft_scene
    "The tap runs steadily. Yuri is rinsing cups with slow, almost reverent care, and she doesn't look up as I come to stand beside her."
    "I should say something. The silence is not unfriendly, but it's heavy, and I can't tell whether she wants it."
    show yuri 1a zorder 2 at t11
    y "Oh, you don't have to. I like the warm water."
    "I pick up a cloth anyway. Her eyes flick to my hands, then away, and the corners of her mouth lift a little."
    "She hands me the cups one at a time, and waits for each to come back before passing the next."
    y 3a "Five cups. Mine, yours, and three."
    mc "Three others?"
    y 1a "Four. Did I say three?"
    "She looks down at her wet hands, frowning, and counts silently on the rim of the sink."
    y 1s "It's easy to lose count when only two are standing here."
    "Her voice is soft and a bit embarrassed, as if that was too honest."
    return

label d3_sayori:
    scene bg club_day
    with wipeleft_scene
    "Sayori hasn't moved. I stand over her for a moment, listening to her slow breathing, wondering if waking her is a kindness or a theft."
    "I settle on touching her shoulder, very lightly."
    show sayori 1g zorder 2 at t11
    s "Five more minutes..."
    "I shake her again, and she jolts upright, nearly toppling her tea. I get a hand under the cup just in time, and the wrapper on her cheek flutters."
    s 1b "Oh. You're here. Good. I dreamed you went home a different way."
    mc "I only know one way."
    s 1x "That's what I told you in the dream. You didn't listen."
    "She rubs her eyes, leaving a smear of pencil across one cheek. I find myself wanting to fix it and I don't, because I'm not sure she'd want that."
    s 4a "Stay while I wake up properly?"
    return

label d3_monika:
    scene bg club_day
    with wipeleft_scene
    "Monika hasn't moved since I came in. She stands with the marker lifted, and as I approach I see her hand is a little too still."
    "I'm not sure if she's lost in thought or has stopped on purpose. I decide not to ask, and to talk about the marker instead."
    show monika 1d zorder 2 at t11
    "She turns her head at my footsteps, and for just a moment her face is entirely blank, as if she's rearranging it."
    m "It's not the marker."
    mc "Then what is it?"
    "She looks at the single letter on the board."
    m 1a "I wasn't sure which day to put."
    mc "It's Thursday."
    "She closes her eyes, very briefly."
    m 1b "Thursday. Good. Thank you for being certain."
    "I'm not sure I am. But I don't tell her that."
    return

label d3_sayori_poem:
    scene bg club_day
    with wipeleft_scene
    "During the lull after the meeting a chair scrapes beside me."
    "Sayori has pulled hers close, holding a page against her chest with both hands, and her smile is small and a little nervous."
    show sayori 1a zorder 2 at t11
    s "I fixed my poem. Look. I think it's better now."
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
            "Her face goes very still."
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
            "She picks at the folded edge, and looks at it rather than me."
            s 1h "That there's only so much of an afternoon."
            s 1k "And I'd like a big piece. Is that greedy?"
        "Suggest showing the others.":
            mc "Let's get Monika to read it."
            s 1g "Oh. Do we have to share that part too?"
    return

label d3_monika_redirect:
    scene bg club_day
    with wipeleft_scene
    "I've been sitting with the same person for longer than I realised. When I look up, Monika is on her way across the room, clipboard in hand, wearing the face of someone who has timed this."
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
    "Her tone is kind. I can't say why my shoulders tighten."
    $ dm_asked_why = False
    $ dm_fav = fav
    jump d3_monika_redirect_ask

label d3_monika_redirect_ask:
    menu:
        "Go along with it.":
            mc "Okay. I'll go and sit with them."
            $ attend("monika", 1)
            m 1k "Thank you. That makes it so much easier."
            call d3_redirect_choose(False)
        "Push back.":
            mc "I can sit where I like."
            m 1d "Of course you can."
            m 1c "I'm only telling you what it costs."
            call d3_redirect_choose(True)
        "Ask why it matters." if not dm_asked_why:
            $ dm_asked_why = True
            $ noticed += 1
            $ attend("monika", 2)
            mc "What happens if it isn't even?"
            "She looks past my shoulder, at the other three."
            m 1c "Someone gets thinner."
            m 1k "Skips lunch, I mean. Gets upset. You know."
            m 1a "So. Will you sit with them for a bit?"
            jump d3_monika_redirect_ask
        "Make a joke of it.":
            mc "Should I use a timer?"
            m 1k "Ha."
            "The laugh arrives a fraction before I finish the sentence."
            call d3_redirect_choose(True)
    return

# Who do you go and sit with? If you refuse every option, the afternoon carries on as it was.
label d3_redirect_choose(can_stay):
    m 1a "Then tell me. Who would you rather be with?"
    menu:
        "Sayori." if dm_fav != "sayori":
            mc "Sayori, I think."
            $ attend("sayori", 1)
            "Monika nods, and writes a very small tick somewhere I can't see."
            show sayori 1k zorder 2 at t21
            s 1k "Oh! Me? Okay. Yes. I've got biscuits, if you want."
            hide sayori
        "Natsuki." if dm_fav != "natsuki":
            mc "Natsuki, I think."
            $ attend("natsuki", 1)
            "Monika nods, and writes a very small tick somewhere I can't see."
            show natsuki 1c zorder 2 at t21
            n 1c "I didn't ask you to come over. ...Sit if you're sitting."
            hide natsuki
        "Yuri." if dm_fav != "yuri":
            mc "Yuri, I think."
            $ attend("yuri", 1)
            "Monika nods, and writes a very small tick somewhere I can't see."
            show yuri 1a zorder 2 at t21
            y 1u "Oh. Um. There's a chair. If you'd like it."
            hide yuri
        "Stay where I am." if can_stay:
            mc "Nobody. I'm fine where I am."
            m 1d "...All right."
            "She doesn't push it. The smile stays exactly where she put it."
    return

label d3_home:
    stop music fadeout 3.0
    scene bg bedroom
    with wipeleft_scene
    "I get home too late to eat properly. I take the sheet out of my bag and put it on the desk, and I don't pick up the pen for a while."
    "Across the gap, Sayori's window is dark. I'm not sure why I check."
    call afr_poem_game(3)
    scene bg bedroom
    with dissolve_scene_full
    "I leave the page face down on the desk and turn the lamp off. The room doesn't get any darker."
    scene black
    with dissolve_cg
    return
