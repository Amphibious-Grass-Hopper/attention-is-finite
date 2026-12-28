# Yuri route, Chapter 4: Poems for Two

default y4_shared_poem = False

label yuri_ch4:
    scene bg club_day
    with dissolve_scene_full
    play music t6
    call club_room_look(2, False)
    "Monika has a way of making a rule sound like a favour. Today the favour is partners. 'Poems for two,' she says, writing it on the whiteboard in her neat green marker. 'You write one line each, then swap, then read them out loud.'"
    "There's a little murmur of protest from the Natsuki corner, and a very faint, hopeful silence from the window one. I realise I've been holding my pen very still."
    show yuri 1u zorder 2 at t11
    "When I look up, Yuri's already standing beside my desk. She's holding her notebook against her chest with both arms, the way you'd carry something that might spill."
    y 1u "I know you don't have to. I mean, you could pick anyone. I just thought I'd... in case you hadn't picked."
    mc "I hadn't picked. I was hoping you'd ask."
    "I watch the words land. Her ears go pink, and she tries to put her hair behind them and fails, and for a moment she looks so startled and glad that I almost want to look away."
    y 2a "Okay. Good. I mean, that's... good."
    hide yuri

    scene bg club_day
    with wipeleft_scene
    "We take the desks by the window, with the thin white light on the page. She sits very straight, and I try to sit as though I'm relaxed, and neither of us is convincing."
    y 1a "I usually write in the dark. In my head, I mean, before it's on paper. It might take a while."
    mc "I've got time."
    y 3a "Then I'll try not to waste it."
    "She doesn't, exactly. She writes one word, and rubs it out. She writes another, and looks at me, and looks away. It's the slowest and most careful kind of poem there is, and I find I don't mind a second of it."
    call yuri_poem_game(4)
    call yuri_reply_poem
    show yuri 1u zorder 2 at t11
    "Neither of us says anything for a few seconds. She's reading it again, I think, with her lips moving very slightly. When she looks up, there's a shine in her eyes that she's trying to blink back, and failing."
    y 1u "That's... You really put that in. You put in 'second handwriting.' Why that one?"
    menu:
        "I thought it was true.":
            mc "I thought it was true. Wasn't it?"
            $ aware += 1
            $ attend("yuri", 1)
            y 2a "It was. It is. I've just never heard anyone say it out loud. Everyone says I'm imagining things."
            "She takes a breath that shakes only slightly. She doesn't look surprised. She looks relieved, and that's worse."
        "I picked what sounded like you.":
            mc "I picked the ones that sounded like you."
            $ attend("yuri", 2)
            y 4a "That's... a lot nicer. Sorry. I mean, thank you. I don't think anyone's ever tried to sound like me."
        "It was a random word.":
            mc "It was random, honestly. I liked the way it looked."
            $ ignored += 1
            y 1u "Oh. Okay. That's fine. It's still... it worked."
            "She says it brightly. I can tell I've missed something."

    if yp_open > yp_hidden:
        "I look at the words again, as she's folding it up. Most of them are the open ones. The doors, the staying, the lamp. If the poem is a house, I've left most of the windows unlatched."
        "She notices. She doesn't say anything. But she tucks it into her notebook, not into her bag, which is where she keeps the things she's decided to keep."
    else:
        "I look at the words again, as she's folding it up. Most of them are the hidden ones. The curtains, the closed doors, the quiet. If the poem is a house, I've drawn the blinds."
        "She notices. I watch her notice. She looks at me as if she's trying to read what's behind the curtain, and then folds the page carefully along its crease and says, 'It's okay. I'm good at curtains.'"

    "She doesn't stand up. Her hands stay on the notebook, flat, as if the page might leave if she lets it."
    y 1a "We don't have to go back yet. Monika said ten minutes. I think we've used four. I was counting. Sorry."
    menu:
        "Stay for the other six.":
            mc "Then we've got six. I'm not in a hurry."
            $ attend("yuri", 2)
            y 2a "Oh. Then I'll... I'll try to use them. On purpose."
            "She tells me, very quietly, about a sentence she cut because it was too much. She doesn't read me the sentence. I think that's the point."
        "Ask what she cut.":
            mc "What was the sentence?"
            $ attend("yuri", 1)
            $ aware += 1
            y 1u "It was about being seen and not minding. I don't think I'm ready for it to be on paper. Paper keeps things."
            "She almost smiles. It gets as far as her mouth and stops."
        "Say four is enough.":
            mc "Four's plenty. We can stop."
            $ ignored += 1
            y 1u "Of course. I talk too long. I know I do."
            "She closes the notebook. The sound is small and very final."

    # Natsuki / Sayori pull
    scene bg corridor
    with wipeleft_scene
    "At the end of the session, I stop in the corridor to get my bag. I hear footsteps behind me, quick and light, and a voice that's pitched a fraction too brightly."
    show sayori 1k zorder 2 at t11
    s 1k "Hey! Hey, you two did a poem together. I saw. It looked so serious."
    "She's holding a juice carton in both hands, and she's smiling with her mouth. There's a very slight crease between her eyebrows."
    s 1a "You're always with Yuri lately. It's fine! It's really nice. I'm just saying I noticed."
    "She says it lightly. She says it so lightly that it takes me a second to hear that it wasn't a joke."
    s 1x "I'm not jealous. I just do the sums sometimes. It's a habit."
    hide sayori
    call switch_offer("sayori")
    if switch_pending or afr_ended:
        return

    scene bg residential_day
    with wipeleft_scene
    "On the way home, I read the poem again at a crossing, under the light. In the corner of the page, in her tiny curved hand, there's one more line I didn't see before."
    "It says: 'I wrote this one for a reader who isn't in the room.'"
    "The light changes. I don't cross. I stand there until a car honks, and then I go."
    stop music fadeout 3.0
    return
