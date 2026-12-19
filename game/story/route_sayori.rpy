# Sayori - "The Smile That Won't Stay"
# Chapters 1-12 are in sayori_ch1 to sayori_ch12.rpy. This file holds the Act 3 entry point
# and the ending labels (called from sayori_ch11).

label act3_sayori:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    call sayori_ch10
    call sayori_ch11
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
    call sayori_after("good")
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
    call sayori_after("bad")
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
            call sayori_after("next")
            call afr_end("Meta: The Next One")
        "I can't promise that.":
            mc "I can't promise that."
            s 1h "Thank you for not making one up."
            s 1a "Then I'll have today properly, while you're looking."
            "She smiles. It arrives on time. She holds it until the window goes dark."
            call sayori_after("looking")
            call afr_end("Meta: While You're Looking")
        "What would you want, if I weren't watching?":
            mc "What would you want, if I weren't watching?"
            "She thinks for so long that the screen dims."
            s 1x "A morning I didn't have to be good at."
            call afr_crack("Close the game gently, okay?")
            call sayori_after("quiet")
            call afr_end("Meta: A Quiet Morning")
    return
