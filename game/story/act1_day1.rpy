# Act 1, Day 1 - "Tuesday" (first draft)

label act1_day1:
    call d1_classroom

    scene bg club_day
    with wipeleft_scene
    play music t3

    "Tuesday afternoon. The clubroom smells like tea and warm paper."
    "By now I know the routine well enough to stop hovering in the doorway."

    show sayori 4a zorder 2 at t11
    s "There you are!"
    s 1a "I saved your seat. I guarded it with my life."
    mc "From who? There are five of us."
    s 1b "...You never know."

    show monika 1b zorder 2 at f22
    show sayori 1a zorder 2 at t21
    m "Good, everyone's here. Take your time settling in."
    show monika 1a zorder 2 at t22

    "On the whiteboard behind her, someone has written the date."
    "Monday's date is crossed out. So is today's. She's circling Thursday."
    "Then she wipes the whole thing away with her sleeve, still smiling."

    show sayori 2d zorder 2 at f21
    s "Did you like the ending I changed? In my poem?"
    mc "What poem?"
    s 2b "Yesterday's! About the window."
    "I remember her poem. It was about a kite."
    show sayori 1a zorder 2 at t21

    show monika 1d zorder 2 at f22
    m "You wrote about a kite yesterday, Sayori."
    show monika 1a zorder 2 at t22
    show sayori 1g zorder 2 at f21
    s "Oh... Did I?"
    s 4a "Then I'll write the window one tonight! Easy."

    show sayori 4a zorder 2 at f21
    s "Anyway, I brought snacks. One each. I counted."
    "She lays them out on the desk. There are six."
    show sayori 1b zorder 2 at f21
    s "Huh. Who did I count twice?"
    show sayori 1a zorder 2 at t21
    show monika 2b zorder 2 at f22
    m "A spare, then. Lucky us."
    "Monika puts the sixth one in her bag before anyone can reach for it."
    show monika 1a zorder 2 at t22
    show sayori 1x zorder 2 at f21
    s "You can have first pick, [player]. Don't tell the others it's because you're my favourite."
    mc "You said that out loud. In front of the others."
    s 4p "Then they'd better act surprised!"

    scene bg club_day
    show natsuki 4c zorder 2 at t11
    with wipeleft_scene
    n "Hey. You. You're tall enough."
    n 4b "The box on the top shelf. My manga. Don't drop it."
    "I lift it down. She takes it before it even reaches the desk."
    n 1c "...You can sit, if you want. I'm not going to make you."

    menu:
        "Sit and read with her.":
            $ attend("natsuki", 2)
            n 1l "Fine. But you turn pages when I say."
            "We get through half a chapter. She leans closer at the good parts and pretends she doesn't."
        "Just for a minute.":
            $ attend("natsuki", 1)
            n 5g "A minute. Wow. I'm honoured."
        "Maybe later.":
            n 5s "Whatever. It's not like it matters."
            "She doesn't open the book. She squares it against the edge of the desk, twice."

    n 1a "Okay, so. The girl in this one runs a bakery, and there's this customer who keeps coming back."
    mc "For the bread?"
    n 4w "For the bread, obviously! And also not for the bread."
    n 1c "She saves him the last roll every day. She acts like it's just left over."
    mc "Does he figure it out?"
    n 2c "He'd better. It's been three volumes."

    "On the cover, the volume number says three."
    "When I look again, it says three."
    "I don't know why I looked again."

    call d1_story_game

    scene bg club_day
    play music t3
    show yuri 1a zorder 2 at t11
    with wipeleft_scene
    y "Oh. I made a little too much tea."
    y 2a "That is... I made exactly enough, if you'd like some."
    "She pours without looking at the cup. It stops precisely below the rim."
    y 1u "May I tell you something slightly strange?"
    y 1a "Some rooms have a thin place in them. Where it feels as though a silence is... listening."
    y 2v "I've never noticed one here until today."

    menu:
        "Tell her you've felt something like that.":
            $ attend("yuri", 2)
            $ noticed += 1
            y 3f "You have?"
            y 1s "Then please don't describe it yet. I want to find the words together."
        "Ask why she's telling you.":
            $ attend("yuri", 1)
            y 2v "Because you were looking when I noticed it."
        "Stay quiet and listen.":
            $ attend("yuri", 2)
            y 1s "...Thank you. Most people fill the space."
        "Talk about the tea instead.":
            $ ignored += 1
            y 4a "Yes. The tea. Of course."

    y 1a "Do you read much at home? You needn't impress me."
    mc "Less than I'd like."
    y 3a "That's an honest answer. I have a book for people who say that."
    "She takes a paperback from her bag. It has a black cover and a cracked spine."
    y 2a "It's about a house with one more window inside than outside."
    "A window. I glance across at Sayori, who is trying to balance a pencil on her nose."
    y 1u "You may borrow it when I've finished. I've been on the last page for a while."

    scene bg club_day
    show monika 1a zorder 2 at t11
    with wipeleft_scene
    m "Got a second? I like to check on new members."
    m 2b "How are you finding the club?"

    menu:
        "Everything feels fine.":
            $ ignored += 1
            m 1k "I'm really glad."
            "Her shoulders drop, as if she's been holding them up all day."
        "Mention the little oddities.":
            $ noticed += 1
            $ attend("monika", 2)
            m 1d "Oddities?"
            "She lets me get as far as the word 'whiteboard'."
            m 1b "You're probably just tired. Tell me if it happens again, okay?"
            m 2a "Me. Not the others."
        "Ask if she's noticed anything strange.":
            $ noticed += 1
            $ attend("monika", 1)
            "Monika is quiet for one second too long."
            m 1a "Only that you're more observant than I expected."
        "Change the subject.":
            m 1a "Sure. We can talk about anything you like."

    call d1_cleanup

    scene bg club_day
    show sayori 1a zorder 2 at t11
    with wipeleft_scene
    stop music fadeout 2.0
    "The light has turned orange. Chairs scrape. Bags zip."
    play music t2
    s "Walk home with me?"

    menu:
        "Of course.":
            $ attend("sayori", 2)
            s 4r "Yes! No take-backs."
        "Should we ask the others?":
            s 1g "Oh. Sure..."
            s 1a "I mean, sure! The more the merrier."
            "She doesn't ask them. Neither do I."
        "I can't today.":
            s 1k "That's okay."
            s 1d "That's okay."
            call flicker
            s 1a "Tomorrow, then?"
        "Only if you can keep up.":
            $ attend("sayori", 1)
            s 4p "Hey! I'm extremely fast when there's snacks."

    scene bg residential_day
    with wipeleft_scene
    show sayori 1a zorder 2 at t11
    "At the corner she stops, the way she always does."
    scene cg_sayori_corner
    with dissolve_cg
    s 1x "Today was nice. It felt like the first one."
    mc "The first what?"
    s 1l "Tuesday, silly."
    s 1a "See you yesterday!"
    scene bg residential_day
    with dissolve_cg
    "She's halfway down the street before I hear it."

    stop music fadeout 3.0
    scene black with dissolve_cg
    return
