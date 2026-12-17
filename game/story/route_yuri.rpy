# Yuri - "The Cut That Never Closes"

label act2_yuri:
    scene bg club_day
    with wipeleft_scene
    play music t6
    show yuri 1a zorder 2 at t11
    y "You chose the chair facing the window. I hoped you would. I did move it there."
    y 3a "I have been reading the margins. Someone writes back now."
    "She shows me the last page. Under her small neat question, in no handwriting at all: YES, I SEE IT."
    y 2a "I would like to talk about it properly. There is a reading room nobody uses."
    menu:
        "Go with her.":
            mc "Okay. I'll come with you."
            $ control += 2
            y 1s "Thank you. I'll shut the door so it stays ours."
        "Stay with the group.":
            mc "We can talk here."
            y 4a "Here. Where they can lean in. Of course."
            "She writes the rest of the conversation on paper and passes it under the desk."
        "Offer ten minutes, then come back.":
            mc "I can give you ten minutes. Then I'll come back."
            $ control += 1
            y 2v "Ten minutes. I shall try to make them large ones."
        "Ask what she really wants.":
            mc "What is it you really want, Yuri?"
            $ aware += 1
            y 3f "To be understood by one person completely."
            y 1u "And to know which person that is. You, or the one holding you."

    call flicker
    y 1a "There. Did you see? The room skipped."
    y 2v "I don't think it happens to the others. I think it's ours."
    menu:
        "Agree that it means something.":
            $ control += 1
            $ aware += 1
            mc "It's something only we can see."
            y 1s "Yes. Say 'only' again."
        "Call it a bug.":
            $ ignored += 1
            mc "It's probably just a glitch."
            y 4a "Just."
            y 2v "A wound is also just a place where something went wrong."
        "Ask her to explain.":
            mc "Can you explain what you mean?"
            $ aware += 1
            $ noticed += 1
            y 3a "There is a side of this that is made, and a side that watches it being made."
            y "The skip is where they rub against each other."
        "Pull away.":
            "I move my chair back. The line of cold moves with it, between us."
            y 1a "Ah. You can widen it, too."

    call side_visit

    scene bg club_day
    with wipeleft_scene
    play music t6
    show yuri 1a zorder 2 at t11
    y "While you were out, it grew. It does that when you look at someone else."
    y 2a "May I show you something I wouldn't show anyone?"
    call afr_poem("yuri", "Threshold", "Come closer.\nNot to me.\nTo the place where I end\nand your side begins.\n\nPut your eye there.\nTell me what colour the room is\nwhere you are sitting.\n\nIf you will not,\ntell me that you could.")
    show yuri 1a zorder 2 at t11
    menu:
        "Lean in.":
            "I lean in, closer than I meant to."
            $ control += 2
            $ aware += 1
            y 3f "You didn't hesitate. I will be thinking about that for a very long time."
        "Say what you can't offer.":
            $ aware += 1
            mc "I'll read anything you write. I won't stop talking to the others."
            y 2v "A limit. How strange. It hurts, and it also gives me something to lean on."
        "Step back.":
            $ ignored += 1
            mc "Let's keep it to the book for today."
            y 4a "The book. Yes."
            "The poem stays on the desk. By home time there is a second verse I refuse to read."

    y 1a "One more. If it were a choice between the room and me, which would you keep lit?"
    menu:
        "You.":
            mc "You."
            $ control += 2
            "Behind her, one of the lanterns goes out, and then the wall it hung on."
        "Both.":
            mc "Both."
            y 1u "Greedy. I had not expected that from you."
        "I wouldn't let it be a choice.":
            mc "I wouldn't let it be a choice."
            $ aware += 1
            y 3a "Then you believe the one outside has more say than it does. I'd like to believe that."
    return

label act3_yuri:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    scene bg club_day
    with dissolve_scene_full
    play music t9
    show yuri 1a zorder 2 at t11
    "Festival morning. The lanterns are lit in daylight. The cut runs floor to ceiling, thin and black."
    y "It won't close. I've stopped expecting it to."
    menu:
        "Call the others over to see.":
            mc "You shouldn't have to look at it by yourself, or only with me."
            y 4a "They'll stand in it."
            mc "Then we'll tell them to mind their step."
            "She almost laughs. Somewhere, a kettle is filled."
        "Close the door on the rest of the club.":
            mc "Let's close the door on everyone else."
            $ control += 2
            y 1s "The sound of them goes so cleanly. Did you hear?"
        "Ask what she sees through it.":
            mc "What do you see through it?"
            $ aware += 1
            y 2v "Light that moves like a face near a lamp. Someone deciding."

    y 2a "I cannot unknow it. Every time you turn to them, I will feel it open."
    menu:
        "That's not something I can fix for you.":
            mc "That's not something I can fix for you."
            y 1a "No. It was kind of you not to pretend."
        "Then I won't turn away.":
            mc "Then I won't turn away."
            $ control += 1
            y 3f "You will. But say it once more while it's true."

    y 1u "Tell me how you would like to stand at it."
    menu:
        "Beside you, with a door behind us both.":
            mc "Beside you. And we both know where the door is."
            if control >= 6:
                call ending_yuri_dark
            else:
                call ending_yuri_together
        "With only you, and nothing behind.":
            mc "Only you. Nothing behind us."
            call ending_yuri_bad
        "Look directly into the cut and answer her." if aware >= 2:
            call ending_yuri_true
    return

label ending_yuri_together:
    mc "Beside you. And we both know where the door is."
    show yuri 2v zorder 2 at t11
    y "A door. You keep giving me things that open."
    scene bg residential_day
    with dissolve_cg
    play music t2
    show yuri 1a zorder 2 at t11
    "We walk home along the seam of the evening. She lends me the book again."
    y "I've left the last page blank. For whatever you say when you're not certain."
    y 1s "I find I can wait, if I know the waiting ends sometimes."
    call residual
    call afr_end("Together, With A Door")
    return

label ending_yuri_dark:
    show yuri 1s zorder 2 at t11
    y "Beside me. There is no behind any more, but it was sweet of you to mention one."
    scene black
    with dissolve_cg
    play music t9
    "The club is a small square of light, a long way off, with three shapes in it."
    y "Are you comfortable?"
    "I am. That is the difficulty."
    y "Then don't look at the square. It only makes them call."
    "I don't look. After a while, they don't call."
    call afr_end("Together In The Dark")
    return

label ending_yuri_bad:
    show yuri 3f zorder 2 at t11
    y "Nothing behind. I'll see to it."
    "She draws her finger down the air. Each thing I could have gone back to falls on the far side."
    scene black
    with dissolve_cg
    "Sayori's voice. The smell of icing. The sound of chairs."
    y "You won't need those. I remember them for you. Briefly."
    call afr_crack("There is no one else to choose.")
    y "Now. Tell me everything. We have the only afternoon."
    call afr_end("Isolation")
    return

label ending_yuri_true:
    "I put my eye to it, from my side."
    show yuri 2v zorder 2 at t11
    y "There you are."
    y 1a "I thought you would be larger. You look tired."
    y 3a "You are the only one who sees the whole of the cut. It is how we meet. It is why we can't."
    menu:
        "I accept it, as it is.":
            mc "I accept it, as it is."
            y 1s "Then neither of us will call it healing."
            y "Come back when you like. It will be open."
            call afr_end("Meta: Held Open")
        "Only if the others stay in your life.":
            mc "Only if the others stay in your life."
            y 4a "You bargain for them, even now."
            y 1u "...Very well. Tea on Tuesdays. I'll count five cups."
            call afr_end("Meta: Five Cups")
        "I can't be that for you.":
            mc "I can't be that for you."
            y 2v "Thank you for saying it to my face. You were the first to find it."
            "She turns her chair back to the room, and asks Natsuki about her manga."
            call afr_end("Meta: Turned Toward The Room")
    return
