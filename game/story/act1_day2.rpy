# Act 1, Day 2 - poems that don't match

label act1_day2:
    scene bg residential_day
    with dissolve_scene_full
    play music t2

    "Sayori is waiting at the corner, which never happens. Usually I wait for her."
    show sayori 1a zorder 2 at t11
    s "Morning! Did you write your poem?"
    mc "I did. You?"
    s 4a "Of course! It's the window one. Like I promised."
    s 1x "I wrote it really fast. It was like my hand already knew it."
    mc "That's lucky."
    s 1b "Mm. Except it got to the end before I did."
    mc "What does that mean?"
    s 4p "It means I need breakfast. Come on!"

    "All morning the classroom clock reads five to four."
    "Nobody mentions it. By lunch I've stopped looking."

    scene bg club_day
    with wipeleft_scene
    play music t3

    show monika 1b zorder 2 at t11
    m "Poems out, everyone! Share with whoever you like."
    m 2b "Though it'd be nice if nobody got left until last."
    "She says it to the room. She looks at me."
    hide monika

    "Who should read mine first?"
    menu:
        "Sayori.":
            $ attend("sayori", 2)
            call d2_sayori
            call d2_yuri
            call d2_natsuki
        "Natsuki.":
            $ attend("natsuki", 2)
            call d2_natsuki
            call d2_sayori
            call d2_yuri
        "Yuri.":
            $ attend("yuri", 2)
            call d2_yuri
            call d2_natsuki
            call d2_sayori
        "Monika.":
            $ attend("monika", 2)
            call d2_monika_first
            call d2_sayori
            call d2_natsuki
            call d2_yuri

    call d2_argument
    call d2_closet

    scene bg club_day
    with wipeleft_scene
    show monika 1a zorder 2 at t11
    "Monika collects the chairs while the others pack up. I help, because nobody else does."
    m "You don't have to."
    mc "It's four chairs."
    m 1b "Five."
    "I count them. Five, one each."
    m 1a "Who did you enjoy reading with today?"
    mc "Does it matter?"
    m 2a "To the club? Very much."
    "She squares the last chair to the desk and checks the clock."
    m 1k "Five to four. Time flies!"
    "Outside, it's nearly dark."

    stop music fadeout 3.0
    scene black with dissolve_cg
    return

label d2_sayori:
    scene bg club_day
    show sayori 1a zorder 2 at t11
    with wipeleft_scene
    s "Me! Okay. Yours first."
    "She reads with her lips moving, then hugs the page to her chest."
    s 4r "I like the bit about the bus stop. It sounds like you were waiting for somebody."
    mc "I suppose I was."
    s 1x "Was it me? You can lie."
    s 1a "Here's mine."
    call afr_poem("sayori", "Window", "I left the window open\nso the morning would know where to find me.\n\nIt came in. It sat on my bed.\nIt asked if you were coming too.\n\nI said yes, yes, of course,\nand kept the other side warm.\n\nPlease don't make me a liar.")
    show sayori 1a zorder 2 at t11
    "I read it to the end. The last line wasn't there when she handed it over. I'm almost sure."
    menu:
        "Point out the last line.":
            $ noticed += 1
            $ attend("sayori", 1)
            mc "The last line. Did you add that just now?"
            s 1b "What last line?"
            "I turn the page back toward her. It ends at 'warm'."
            s 1l "You're funny. You can add one if you want."
        "Pretend you didn't notice.":
            $ ignored += 1
            mc "It's really nice."
            s 4a "Yay! Nice is the best one."
        "Ask if she's okay.":
            $ attend("sayori", 2)
            mc "Are you doing alright?"
            s 1g "Why? Do I look not?"
            s 1k "...I slept weird. I kept waking up to check if it was Tuesday."
            s 1a "Anyway! It isn't."
        "Change the subject.":
            mc "Did you get breakfast in the end?"
            s 4p "Two of them. I couldn't remember if I'd had the first."
    return

label d2_natsuki:
    scene bg club_day
    show natsuki 1c zorder 2 at t11
    with wipeleft_scene
    n "Don't just stand there. Hand it over."
    "She reads it fast, then reads it again slowly."
    n 2c "It's not terrible."
    mc "High praise."
    n 4b "It is, actually, so shut up and read mine."
    call afr_poem("natsuki", "Top Shelf", "I keep the good ones high\nwhere nobody can bend them.\n\nYou can look.\nYou can ask.\nYou can't just take.\n\nThere's only so much room up there.\nI measured.")
    show natsuki 1a zorder 2 at t11
    n "It's about books."
    mc "I didn't say anything."
    n 5g "You had a face."
    "While she puts the poem away, her manga falls open on the desk."
    "One panel shows the baker holding the last roll. The next shows a clubroom."
    scene cg_manga_panel
    with dissolve_cg
    "Four desks pushed together. A boy, seen from behind. No speech bubbles, only a caption: DON'T LOOK AWAY."
    scene bg club_day
    show natsuki 1c zorder 2 at t11
    with dissolve_cg
    menu:
        "Ask her about it.":
            $ noticed += 1
            $ attend("natsuki", 1)
            mc "Is your bakery manga set in a school now?"
            n 1g "What? No."
            "She flips through it. Bread, bread, bread."
            n 4w "If you want to make stuff up, write it in a poem."
        "Pretend you didn't see it.":
            $ ignored += 1
            "I hand her the book, closed."
            n 1l "Thanks. You didn't bend it. Good."
        "Joke that the book is broken.":
            $ noticed += 1
            mc "I think your copy's broken."
            n 4w "It's mint! Take that back!"
            call flicker
            n 1c "...Take it back anyway."
        "Stay quiet.":
            $ attend("natsuki", 1)
            "I keep looking at the panel until she notices where I'm looking."
            "She shuts the book and holds it shut with both hands."
            n 2c "That page isn't yours."
    return

label d2_yuri:
    scene bg club_day
    show yuri 1a zorder 2 at t11
    with wipeleft_scene
    y "I hoped you might come to me. Not that I was watching the order."
    "She holds my poem carefully, by the edges."
    y 3a "You end before the thing happens. The bus never arrives. I like that you let it stay missing."
    mc "I ran out of ideas."
    y 1s "Sometimes that's where the honest part begins."
    y 2a "Mine is... rather personal. Please don't look at me while you read."
    call afr_poem("yuri", "Seam", "There is a seam in the afternoon.\nI ran my thumb along it\nand it did not give.\n\nOn my side: tea, dust, my own breathing.\nOn yours:\nI cannot say.\n\nYou, who are not quite in the chair.\nYou, holding him still so he can read this.\n\nDo you take sugar?")
    show yuri 2v zorder 2 at t11
    "You, who are not quite in the chair. I shift in mine."
    menu:
        "Ask who it's written to.":
            $ noticed += 1
            $ attend("yuri", 1)
            mc "Who's 'you'?"
            y 2v "I thought I knew when I started."
            y 1u "Halfway down, it stopped being you. It was someone just behind you."
        "Act as if it's an ordinary poem.":
            $ ignored += 1
            mc "The tea details are good."
            y 4a "Oh. Yes. Thank you."
        "Compliment the writing.":
            $ attend("yuri", 2)
            mc "It's the best thing I've read here."
            y 3f "You shouldn't say that where the others can hear."
            y 1s "...Would you say it again, quietly?"
        "Change the subject.":
            mc "How's that last page going?"
            y 1a "I finished it last night. This morning there was another."
    return

label d2_monika_first:
    scene bg club_day
    show monika 1a zorder 2 at t11
    with wipeleft_scene
    m "Me first? I wasn't expecting that."
    "She reads my poem without moving her eyes much."
    m 1b "Bus stop. That's new."
    mc "New compared to what?"
    m 1k "To what I expected from you!"
    m 2b "Here. I kept mine short."
    call afr_poem("monika", "Good Host", "Pour evenly.\nAsk each one a question.\nRemember who takes what.\n\nLaugh half a second after\nso it looks like the first time.\n\nIf a guest sees the clock,\nmove the clock.")
    show monika 1a zorder 2 at t11
    m "It's just about running a club."
    menu:
        "Ask about the clock line.":
            $ noticed += 1
            mc "Why would you move the clock?"
            m 1d "Why would a guest be watching it?"
            "She takes the poem back before I can answer."
        "Say it sounds tiring.":
            $ attend("monika", 2)
            mc "Sounds like a lot of work."
            "For a moment she has no face ready at all."
            m 1c "...It is, a bit."
            m 1a "Go on. The others are waiting."
        "Say you like it.":
            $ attend("monika", 1)
            mc "I like it. It's neat."
            m 1k "Neat is what I was going for."
    return
