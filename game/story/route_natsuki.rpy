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
    call natsuki_ch10
    call natsuki_ch11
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
    call natsuki_after("good")
    call afr_end("Uneasy Domestic")
    return

label ending_natsuki_bad:
    show natsuki 1l zorder 2 at t11
    n "Good. Then stop moving. If you move, I have to start again."
    "She isn't angry. She's careful, the way she is with icing, when one wobble ruins the face."
    scene bg club_day
    with dissolve_cg
    play music t2
    show natsuki 1c zorder 2 at t11
    "The others aren't thrown out. That's what I expected, and it would have been easier. They're just not in the room. Their things are. She has put every one of them on the shelf, with a label, in handwriting that tries very hard to be neat and still shakes on the capitals."
    n 1g "Sayori's sweets. Yuri's bookmark. Monika's marker. If they're labelled, nobody can say I lost them. If they're labelled, they have a place, and the place isn't next to you."
    mc "You didn't have to."
    n 4b "You told me to hold still. Or you spent the week deciding where I stood and calling it looking after me. I stopped being able to tell."
    "She puts a cupcake on the desk. The cat face is perfect. She hates that it's perfect. I can see it in the way she won't look at it."
    n 1l "I used to leave a gap. For when somebody came. Then somebody came, and it was you, and the gap filled up, and I thought if I kept everything else exactly where I put it, you couldn't be moved either."
    n 5s "That's the stupid part. I know it's stupid. I did it anyway, because the last time I didn't hold on, people put their jars on my shelf and smiled like I should be grateful for the company."
    "Her arms are folded so tightly I can see the mark of her own fingers."
    n 1c "There's exactly enough room now. That's what I wanted. Say it back, so I know I won."
    "I don't know how to say she won the wrong thing. She is waiting with her chin up, and the chin is trembling, and if I tell her the room is too small she will hear it as me leaving."
    "So I sit in the left-hand chair, the one she pointed at, and the label with my name on it stays where she stuck it, and neither of us peels it off."
    call natsuki_after("bad")
    call afr_end("Exactly Enough Room")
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
            call natsuki_after("shelf")
            call afr_end("Meta: One Shelf")
        "Do it, then.":
            mc "Do it, then."
            n 1l "You'll miss them."
            "The quit button greys out, one letter at a time."
            call afr_crack("I labelled you.")
            call natsuki_after("labelled")
            call afr_end("Meta: Labelled")
        "Share it with me. We decide together.":
            mc "Share it with me. We decide together."
            n 5s "Together means you get to move things."
            mc "And you get to complain."
            n 1a "...I'm going to complain so much."
            call natsuki_after("keys")
            call afr_end("Meta: Both Keys")
    return
