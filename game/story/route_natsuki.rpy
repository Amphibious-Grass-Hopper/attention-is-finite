# Natsuki - "The Shelf Is Getting Crowded"

label act2_natsuki:
    scene bg club_day
    with wipeleft_scene
    play music t7
    show natsuki 4c zorder 2 at t11
    n "Took you long enough. I cleared you a space."
    "It's a space on her desk, outlined in masking tape. My pencil is already inside it."
    n 4b "So this afternoon you should read volume four, then taste test, then help me label stuff."
    n 1c "I wrote it down so you don't waste it."
    menu:
        "Go along with it.":
            mc "Okay. We'll do it your way."
            $ control += 2
            n 1l "Good. See how easy it is when nobody argues?"
        "Refuse. You'll choose your own afternoon.":
            mc "I'll decide what I'm doing."
            n 4w "Fine! Decide! Decide wrong!"
            "Ten minutes later she moves the masking tape a little wider."
        "Negotiate.":
            $ control += 1
            mc "Manga and taste test. Labels are yours."
            n 2c "Two out of three. I'll remember I gave you one."
        "Ask why she needs to plan it.":
            mc "Why do you need to plan it all?"
            $ aware += 1
            n 1g "Because if I don't put a thing somewhere, someone else does."
            n 5s "That's just how rooms work."

    show yuri 1a zorder 2 at t22
    show natsuki 1a zorder 2 at t21
    "Yuri comes over to ask about the tea. Halfway through a word she stops moving."
    "Not pausing. Stopped. The steam above her cup has stopped with her."
    show natsuki 1a zorder 2 at f21
    n "So anyway, hold this page."
    menu:
        "Point at Yuri.":
            $ noticed += 1
            $ aware += 1
            mc "Natsuki. Look at her."
            n 2c "...She's fine. She's just not what we're doing."
        "Keep your eyes on the page.":
            $ control += 1
            $ ignored += 1
            "I look at the page. When I look up again, Yuri is gone and so is the chair."
        "Ask if she did that.":
            $ aware += 1
            mc "Did you do that?"
            n 1g "I didn't do anything. I just stopped saving room for her."
        "Laugh it off.":
            $ ignored += 1
            mc "Good statue impression."
            n 5g "Yeah. Hilarious. Page."
    hide yuri
    show natsuki 1c zorder 2 at t11

    call side_visit

    scene bg club_day
    with wipeleft_scene
    play music t7
    show natsuki 1c zorder 2 at t11
    n "The club's better smaller. You noticed, right?"
    menu:
        "Agree.":
            mc "Yeah. It is quieter."
            $ control += 2
            n 1l "Right? You can actually hear yourself."
        "Disagree.":
            mc "I liked it full."
            n 4b "You liked everybody looking at you. That's different."
        "Ask what she means by smaller.":
            mc "What do you mean by smaller?"
            $ aware += 1
            n 2c "Fewer things to keep track of. Fewer people. Fewer..."
            n 1g "Files. Don't know why I said files."
        "Stay neutral.":
            $ ignored += 1
            mc "It's quieter, I suppose."
            n 1a "Quieter. I can work with that."
    call afr_poem("natsuki", "Inventory", "One desk. Two chairs.\nOne tin. Two spoons.\nOne boy, accounted for.\n\nOne of you out there\nwhere I can't reach the label.\n\nI'm getting a taller stool.")
    show natsuki 1a zorder 2 at t11
    n "It's about tidying."
    "She doesn't ask what I think. She files the poem and then, after a moment, my bag."
    return

label act3_natsuki:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    scene bg club_day
    with dissolve_scene_full
    play music t9
    show natsuki 4c zorder 2 at t11
    "Festival morning. One stall, one tray, two cupcakes."
    n 4b "Don't say anything. It's exactly enough."
    "Through the door I can hear a crowd. It never gets any closer."
    menu:
        "Ask her to open the door.":
            mc "People are waiting. Let them in."
            n 1g "And if you like theirs better?"
            "She opens it an inch. Sound comes through. So does Yuri's voice, asking for tea."
        "Lock it for her.":
            mc "Here. I'll lock it."
            $ control += 2
            n 1l "You did that without being told."
        "Ask what happens at home when she leaves things out.":
            mc "What happens at home when you leave things out?"
            $ aware += 1
            n 5s "You know what happens. They stop being there."
            n 1g "I'd rather be the one who puts them away."

    n 2c "Also I found these."
    "Three small cards, each with a name, each labelled like a jar. A fourth says SAVE 2."
    n "That one's a whole other you, sitting on a shelf, not even looking at me."
    menu:
        "That one's mine to keep.":
            mc "That one's mine to keep."
            n 4w "Then why isn't it here?"
            mc "Because not everything has to be here to be kept."
            "She holds the card a long time. She puts it back without bending it."
        "Delete it, if it helps.":
            mc "Delete it, if it helps you."
            $ control += 2
            call flicker
            "The card is gone. I can't remember what was on it. She seems taller."
        "Ask what she wants it for.":
            mc "What do you want it for?"
            $ aware += 1
            n 1g "So I know there isn't a version where you picked someone else."

    n 1c "Okay. Last thing. Are you on the shelf, or aren't you?"
    menu:
        "I'm with you, but I'm not an object.":
            mc "I'm with you, but I'm not an object."
            if control >= 6:
                call ending_natsuki_bad
            else:
                call ending_natsuki_good
        "Put me wherever you want.":
            mc "Put me wherever you want."
            call ending_natsuki_bad
        "Speak to her from outside the screen." if aware >= 2:
            call ending_natsuki_true
    return

label ending_natsuki_good:
    mc "I'm here because I walked here. That's better than being put."
    show natsuki 5s zorder 2 at t11
    n "Is it? It's a lot scarier."
    mc "Probably both."
    scene bg residential_day
    with dissolve_cg
    play music t2
    show natsuki 1a zorder 2 at t11
    n "I made a spare. Not for you. In case."
    mc "In case of who?"
    n 1g "Somebody. There might be a somebody."
    "She carries the tin with both arms the whole way, but she lets me walk on the outside."
    n 1l "Text when you get home. Or don't. No, do."
    call residual
    call afr_end("Uneasy Domestic")
    return

label ending_natsuki_bad:
    show natsuki 1l zorder 2 at t11
    n "Good. Hold still."
    scene black
    with dissolve_cg
    "The corridor goes first. Then the window. Then whatever was outside the window."
    scene bg club_day
    with dissolve_cg
    show natsuki 1a zorder 2 at t11
    "Only two things in the room have edges. Her, and me."
    n "See? No clutter."
    mc "What day is it?"
    n 4c "I threw those out."
    call afr_crack("THERE IS EXACTLY ENOUGH ROOM.")
    n "Here. Your one's on the left."
    call afr_end("Control")
    return

label ending_natsuki_true:
    "I talk past him, to her."
    show natsuki 4w zorder 2 at t11
    n "Who's that? That's not his voice."
    n 1g "Oh. You're the big one. The one with all the other shelves."
    n 2c "I could lock them. Your other games. I'd be careful."
    menu:
        "No. They're not yours.":
            mc "No. They're not yours."
            n 4b "Nobody's ever just said no to me and stayed."
            mc "I'm still here."
            n 1c "...Yeah. Okay. I'll keep this one shelf and I'll keep it nice."
            call afr_end("Meta: One Shelf")
        "Do it, then.":
            mc "Do it, then."
            n 1l "You'll miss them."
            "The quit button greys out, one letter at a time."
            call afr_crack("I labelled you.")
            call afr_end("Meta: Labelled")
        "Share it with me. We decide together.":
            mc "Share it with me. We decide together."
            n 5s "Together means you get to move things."
            mc "And you get to complain."
            n 1a "...I'm going to complain so much."
            call afr_end("Meta: Both Keys")
    return
