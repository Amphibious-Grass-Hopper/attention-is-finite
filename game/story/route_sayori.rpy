# Sayori - "The Smile That Won't Stay"
# Chapters 1-6 (Act 2) are in sayori_ch1 to sayori_ch6.rpy. Act 3 and the endings below
# are the older draft, to be replaced by chapters 7-12.

label act2_sayori:
    call sayori_ch1
    call sayori_ch2
    call sayori_ch3
    call sayori_ch4
    call sayori_ch5
    call sayori_ch6
    return

label act3_sayori:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    scene bg club_day
    with dissolve_scene_full
    play music t9
    show sayori 1a zorder 2 at t11
    "Festival morning. The room is decorated and nearly empty."
    s 4a "Look! Only the important things showed up."
    "Three desks are missing. The floor where they stood is very clean."
    s 1x "I didn't do it on purpose. I just wished really tidily."
    menu:
        "Ask her to bring the others back.":
            mc "I want them here too."
            s 1g "Even if they take some of you?"
            mc "They don't take. I give it."
            "Somewhere behind me a chair scrapes. One desk returns."
        "Tell her it's peaceful like this.":
            mc "It's kind of peaceful like this."
            $ control += 2
            s 4r "Isn't it? Nothing to miss out on."
        "Ask why she's so afraid of missing out.":
            mc "Why are you so afraid of missing out?"
            $ aware += 1
            s 1h "Because you have days I'm not in. Loads. I looked at how many."

    s 1k "My face keeps doing the thing. Where it's late."
    s 1d "If I stop smiling for a bit, will you still be here when it comes back?"
    menu:
        "You don't have to smile for me to stay.":
            mc "You don't have to smile for me to stay."
            s 1h "That's not one I've heard. I don't have anywhere to put it."
            "Then, for the first time all week, she cries without trying to look pleased about it."
        "I like it when you smile.":
            mc "I like it when you smile."
            $ control += 1
            s 1a "Then I'll fix it."
            "The smile appears, exactly centred, and does not move again while we talk."

    s 1x "There's something else. It isn't you I'm jealous of sharing."
    "She looks past me. Past the wall behind me."
    s "It's whoever keeps choosing what you say."
    menu:
        "Stay, and keep some room for the others.":
            mc "I'm staying. But I want to keep some room for the others."
            if control >= 6:
                call ending_sayori_bad
            else:
                call ending_sayori_good
        "Give her the whole club, just the two of you.":
            mc "Just the two of us, then. The whole club."
            call ending_sayori_bad
        "Answer her as yourself, not as [player]." if aware >= 2:
            call ending_sayori_true
    return

label ending_sayori_good:
    mc "I'm staying. They're staying too."
    s 1k "Both?"
    mc "Both. You'll have to share. I'll help you practise."
    scene bg residential_day
    with dissolve_cg
    play music t2
    show sayori 1a zorder 2 at t11
    "It is Tuesday again. It may often be Tuesday."
    s "Today's rule: one worry each, out loud, then snacks."
    s 1x "Mine is that you'll forget this one."
    mc "Then remind me."
    s 4a "Okay. I will. Gently. Only once."
    "Behind her the date on a shop window flickers, settles, flickers. We've stopped checking."
    call residual
    call afr_end("Fragile Good")
    return

label ending_sayori_bad:
    show sayori 4a zorder 2 at t11
    s "You mean it? Then watch. I've been getting good at this."
    scene bg club_day
    with dissolve_cg
    show sayori 1a zorder 2 at t11
    "Natsuki's manga goes first. Then the smell of tea. Then the name of the girl who made it."
    s "Is anything missing?"
    mc "I don't think so."
    s 4r "Perfect!"
    call flicker
    "She has not blinked since I answered. Her smile is the same size it was, to the pixel."
    s 1a "Walk home with me?"
    s "Walk home with me?"
    s "Walk home with me?"
    call afr_end("Possessive Bad")
    return

label ending_sayori_true:
    "I don't answer through him. I answer."
    show sayori 1g zorder 2 at t11
    s "...Oh."
    s 1h "Your voice is different without him in front of it."
    s "I've been jealous of you. You can leave. You have a whole outside to leave into."
    menu:
        "I'll come back.":
            mc "I'll come back."
            s 1k "You can't promise that for all of the times."
            s 1x "You can promise it for the next one, though."
            "She writes NEXT on the board and underlines it. It's the only date there."
            call afr_end("Meta: The Next One")
        "I can't promise that.":
            mc "I can't promise that."
            s 1h "Thank you for not making one up."
            s 1a "Then I'll have today properly, while you're looking."
            "She smiles. It arrives on time. She holds it until the window goes dark."
            call afr_end("Meta: While You're Looking")
        "What would you want, if I weren't watching?":
            mc "What would you want, if I weren't watching?"
            "She thinks for so long that the screen dims."
            s 1x "A morning I didn't have to be good at."
            call afr_crack("Close the game gently, okay?")
            call afr_end("Meta: A Quiet Morning")
    return
