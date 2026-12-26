# Yuri route, Act 3: the longer scenes. Called from yuri_ch10, yuri_ch11 and yuri_ch12.
# Shared pieces (lunch beats, the girl you left, perspective, toast, the girl who stops you) are in act3_shared_extra.rpy.
# Self-harm is only ever spoken of in words, and is supported. Bullying is shown without graphic detail.

default y10_stall = ""
default y11_gate_pact = ""
default y11_wall = ""

# ---------------------------------------------------------------
# Chapter 10: lunch in the reading garden behind the library.
# ---------------------------------------------------------------
label y10_lunch:
    scene bg courtyard_day
    with dissolve_scene_full
    play music t3
    $ y10_present = afr_present_girls("yuri")
    "Yuri has a bench behind the library that the staff pretend not to know about. It's under a crab apple, in a strip of garden nobody's ever planted anything in on purpose, and it's the only place in the school where I've heard the wind."
    "She's put a blanket on the seat, and a tin of shortbread in the middle, and a flask. It's the most deliberate thing I've ever seen her do outside a book."
    $ y10_li = 0
    while y10_li < len(y10_present):
        $ y10_lg = y10_present[y10_li]
        call afr_lunch_girl(y10_lg)
        $ y10_li += 1
    if left_girls:
        $ y10_left_n = afr_gname[left_girls[0]]
        "There's a corner of the blanket with nobody on it. Yuri has put a cup there, and then moved it a little closer to the middle, and then back."
        "She doesn't say [y10_left_n]'s name. She looks at the cup for a moment, and then looks away at the apple tree, as if the cup were something she'd rather read than say."
    show yuri 1a zorder 2 at t11
    y 1a "I don't usually do this. Have people here. It's... I think I wanted somebody to see it."
    y 2a "The tree's meant to be a bad tree. It's the wrong kind for this soil. It still flowers every year. I like that about it. It doesn't seem to know it's wrong."
    "She says it to the blossom, very quietly. Then she pours the last of the tea, and the steam rises, and a petal comes down and lands in my cup, and neither of us moves it."
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 10: the secondhand bookstall.
# ---------------------------------------------------------------
label y10_bookstall:
    scene bg city_street_day
    with dissolve_scene_full
    play music t3
    "In the free hour she takes me to a bookstall at the end of the high street, a trestle under a striped awning, run by a man in a cardigan who looks like he'd rather be asleep. It's the sort of stall that sells books by the yard."
    show yuri 1a zorder 2 at t11
    y 1a "My dad used to bring me here. Saturdays. It was his one rule: you could have any book you could carry home. I carried home eleven, once. I think he was impressed. He didn't say."
    "She goes along the trestle with her fingers hovering, not touching, the way you pass a sleeping animal. She stops at a battered green paperback with a broken spine."
    y 3a "He wrote in the margins. In pencil. Not clever things. Tiny things. 'Yes.' 'Not sure.' 'Ask her what she thinks.' I used to find them in every book, like crumbs on a trail."
    "She opens the paperback. On the inside cover, in faded pencil, a stranger's handwriting: 'Ask her what she thinks.' She goes absolutely still."
    y 1u "That isn't his. It can't be. It's just that, it's the same sentence. People write the same sentence."
    menu:
        "\"Buy it. It doesn't have to be his to be yours.\"":
            mc "Buy it. It doesn't have to be his. It's already telling you something."
            $ y10_stall = "bought"
            $ attend("yuri", 2)
            y 1a "...Yes. I think that's what he'd say. He'd say a book isn't a relic. It's a conversation."
            "She pays with exact change. She carries it home under her arm, and I see her, three times, take it out and read the sentence again."
        "\"What would you say, if someone asked what you think?\"":
            mc "If someone asked what you think, what would you say?"
            $ y10_stall = "asked"
            $ noticed += 1
            y 1u "About the book? ...I'd say it's sad, and kind, and that the ending is a bit of a cheat. And I'd say I've never been asked, not by anyone, not in a way where they waited."
            "I wait. It's the least I can do. It takes her a whole minute. At the end of it she says, quietly, 'It's the first time anyone's waited,' and I feel the sentence go in like a key."
        "Say nothing. Stand next to her at the stall.":
            $ y10_stall = "quiet"
            "I don't say anything. I stand beside her, and we turn pages together, and the man in the cardigan wakes and sleeps and wakes. After ten minutes she puts the book back, very gently, and squares it with its neighbours."
            y 1a "Thank you for not making it a moment. It's the only way I can cope with moments."
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: before the doors open.
# ---------------------------------------------------------------
label y11_gate_morning:
    scene bg school_entrance_day
    with dissolve_scene_full
    play music t3
    "At ten to seven, the library door's already unlocked, and she's already inside, sitting at the desk under the green lamp with her programme open in front of her and her coat still on. It's cold in here. The radiators haven't started."
    show yuri 1u zorder 2 at t11
    y 1u "I couldn't sleep. I did what I always do. I made a list of the things that could go wrong, and then I put them in order of how likely they were, and then I made a second list of what I'd do about each of them."
    y 1a "It's a very long list. The last item is: the stairs."
    "She doesn't say Daichi's name. She doesn't have to. She has her hands flat on the desk on either side of the programme, pressing it down, as if it might lift off."
    if y10_told_staff:
        y 3a "Ms. Hayashi said she'd be near the hall at two. And Mr. Aoki's going to be walking the corridors. I know that. I've told myself that. It helps a bit. It's like a coat. It keeps most of the cold out."
    else:
        y 1u "I didn't tell anyone. I thought about it, and I couldn't. If I tell, it becomes true in a new way. At the moment it's only true in a way I can manage."
    menu:
        "\"I'll walk you to the stage myself.\"":
            mc "I'll walk you there. All the way to the wings. I'll be where you can see me."
            $ y11_gate_pact = "walk"
            $ attend("yuri", 2)
            y 1a "That's... a lot of promise for one morning. Yes. Yes please. I'd like that very much."
            "She writes it in the margin of her programme, in the tiny hand she uses for things that matter: 'He'll be in the wings.'"
        "\"If it goes wrong, we leave. Together. No explanation.\"":
            mc "If it goes wrong, we leave. The two of us. We don't have to explain to anyone."
            $ y11_gate_pact = "leave"
            $ noticed += 1
            y 1u "I'd... that's allowed? I can leave? I've always thought I had to see it through."
            mc "You don't. Seeing it through is for things you've chosen."
            y 3a "I'm going to think about that for the rest of my life."
        "Say you'll be at the festival all day.":
            $ y11_gate_pact = "around"
            mc "I'll be around all day. You'll know where to find me."
            y 1a "Thank you. That's a good thing to know. I'll try not to need it."
            "She doesn't believe she'll need it. I can see it in her. I can also see how carefully she doesn't believe it."
    "The radiators clank, and the pipes start to hum, and at the other end of the library a window blind goes up on its own. The morning comes in over the shelves, a long gold bar, and falls on the green lamp. She turns it off. It's the first time I've seen her do it."
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: rehearsing to a fire extinguisher.
# ---------------------------------------------------------------
label y11_backstage:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t3
    "At half past one I can't find her. She's not at the poetry wall, or the tea stall, or in the library. In the end I follow a very quiet murmuring down the back corridor behind the stage, where the bunting hasn't reached and the fire doors have little green men over them."
    show yuri 1a zorder 2 at t11
    "She's standing facing a red extinguisher with her poem in both hands, reading to it. It has a very good listening face. She's got to the second verse. She's doing the voice she uses at home when nobody's there: slower, lower, with the ends of the lines let go."
    y 1a "...and a window is only a door that nobody's asked to open. And. Oh."
    "She sees me, and the colour goes to her ears. She lowers the page about an inch."
    y 1u "I was practising. It's been a good audience. It hasn't interrupted once."
    mc "Is it working?"
    y 3a "In here, yes. I can do it. It's only when I think of the hall. When I think of all the faces looking up at once. They'd be perfectly kind. It's not that. It's that I'd be seen. Not the poem. Me."
    if y10_poem_reply == "kept":
        y 1a "You asked to keep it. The draft. I keep thinking about that. Nobody's ever wanted to keep something I'd only half finished."
    elif y10_poem_reply == "read":
        y 1a "You read it out loud, in the library, in your own voice. It sounded like a different poem. A braver one. I'm trying to read it that way."
    else:
        y 1a "I've been thinking about the beetles. Of all the things to be made brave by. But it's true. It was the smallest thing that held the biggest weight."
    menu:
        "\"Read it to me again, from the top. I'll be the extinguisher.\"":
            mc "Read it again. Right here. I'll stand where it is, and I'll be very quiet and very red."
            $ attend("yuri", 2)
            "She laughs, properly, a short bright laugh that she smothers with her programme. Then she reads. I stand with my back against the wall and my face as neutral as an extinguisher, and by the third line the shake has gone out of her voice."
        "\"You could read it from the side. Not the lectern.\"":
            mc "You could read from the side, by the stage steps. It'd be less like a spotlight."
            $ noticed += 1
            y 1a "Is that allowed? I'd assumed there was a rule."
            mc "There's always a rule. But nobody here's checking."
            "I watch her think about it, and then I watch her decide that rules are, after all, only another kind of marginal note."
        "Say nothing. Hold the page for her while she breathes.":
            $ attend("yuri", 1)
            "I hold the page. She breathes in and out, slowly, with her eyes on the green man over the fire door. Her fingers brush mine, on the paper, and neither of us mentions it."
    y 1a "Thank you. I think I'm ready. I think. If I'm not, I'll tell the extinguisher."
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the toast.
# ---------------------------------------------------------------
label y11_toast:
    scene bg club_festival
    with dissolve_scene_full
    play music t3
    call club_room_look(2, True)
    $ y11_tp = afr_present_girls("yuri")
    $ x_cold = ""
    "By three the club room has been given back to us. The queue's trickled to a stop, and the paper stars have started to droop on their threads, and Yuri has laid out her teapot on a tray in the middle of the table with the ceremony of a person setting up a chess game."
    show yuri 1a zorder 2 at t22
    y 1a "I've made enough for everyone. It's chamomile. It's pretty mild. If you hate it, you're allowed to say so. I'll be completely fine. I might cry a bit in the stairwell, but that's my business."
    $ y11_ti = 0
    while y11_ti < len(y11_tp):
        $ y11_tg = y11_tp[y11_ti]
        call afr_toast_girl(y11_tg)
        $ y11_ti += 1
    show yuri 1a zorder 2 at t22
    y 1a "I'll go last. I'll be quick. I've never done this. To the people who came."
    y 3a "And to the thin places. Wherever they are. I'd like them to be places where something good can come through."
    if left_girls:
        $ y11_lg = afr_gname[left_girls[0]]
        y 1u "And to [y11_lg]. I hope she's drinking something warm."
        "It's a small, kind sentence. It lands in the room like a cup being set down very softly on a saucer."
    "We raise the cups. The china makes a little ringing noise, so much nicer than paper."
    call afr_toast_cold
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the poetry wall.
# ---------------------------------------------------------------
label y11_poemwall:
    scene bg club_festival
    with dissolve_scene_full
    play music t9
    call club_room_look(1, True)
    "At the end of the afternoon I'm at the poetry wall, where members of the public have been pinning scraps of their own writing all day. There are a hundred of them, on lined paper, on napkins, on the back of a raffle ticket. It looks like a hedge that grew words."
    "In the middle, at about the height of my chin, there's a sheet I haven't seen before. It's folded in half like a card. On the front, in tiny, careful pencil: 'Please open.'"
    show yuri 1u zorder 2 at t11
    "She's standing at the other end of the wall, apparently reading the notice about the raffle. Her ears have gone the colour of the paper stars."
    call afr_poem("yuri", "Window Seat", "On the bus, I always take the window.\nIt isn't for the view.\nIt's so that someone has to ask\nbefore they sit.\n\nFor eleven years nobody asked.\nI got very good at the glass.\n\nThis week, someone said,\n'Is this seat taken?'\nand I said, before I could think,\n'Not by anyone who matters.'\n\nI've been turning that over.\nI think it was a lie.\nI think I meant:\nnot by anyone yet.")
    "I read it twice. When I look up, she's right beside me, not looking at it, looking at me, with her hands knotted in front of her."
    y 1u "I didn't sign it. I thought if you read it first, and it was awful, you could unpin it and nobody would ever know."
    menu:
        "\"I'm not taking it down. It's the best thing on this wall.\"":
            mc "I'm not taking it down. It's the best thing here."
            $ y11_wall = "kept"
            $ attend("yuri", 2)
            y 1a "...You can't say that. There's a poem by a seven-year-old about a hamster."
            mc "I said what I said."
            "She laughs, helplessly, into her hand. The pin on the corner of the paper trembles."
        "\"Who's the someone? In the poem?\"":
            mc "Who asked, in the poem? Who said 'is this seat taken'?"
            $ y11_wall = "asked"
            $ noticed += 1
            y 3a "...Do you really need me to say?"
            mc "I think I'd like to hear it. Just once."
            y 1u "It's you. It was always going to be you. It was you before I knew it was."
        "Pin a note beside it. Write one word: 'Yes.'":
            $ y11_wall = "yes"
            $ attend("yuri", 1)
            "I find a pencil on a string, and I write on the pinned card, under 'Please open', the only thing I can think of that's the right size. 'Yes.' She reads it from three feet away, and her whole body breathes out."
    call afr_meter_flash(0.9)
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 12: the note on the harder endings, and the Wednesday after on the kinder ones.
# ---------------------------------------------------------------
label y12_note(kind):
    if kind != "bad" and kind != "dark":
        return
    scene bg library
    with dissolve_scene_full
    play music t9
    "The library's open, and the green lamp is off. On the desk where she always sits, there's a book, closed, with a single slip of paper marking a page. I turn to it. It's the green paperback, with the broken spine."
    "The slip says: 'Thank you for asking.' Under it, in pencil, smaller, the same sentence as inside the cover: 'Ask her what she thinks.'"
    "I sit in her chair. I don't read. I stay until the lights go out in the corridor and the caretaker puts his head round the door, and sees me, and withdraws without a word, as if I'd been exactly where I belonged."
    stop music fadeout 2.0
    return

label y12_week(kind):
    if kind == "bad" or kind == "dark":
        return
    scene bg courtyard_day
    with dissolve_scene_full
    play music t2
    $ y12w_present = afr_present_girls("yuri")
    "On Wednesday the crab apple has dropped its blossom. The bench is white with it. She's already there, with the blanket and the flask, and she's cleared a space beside her without comment, as though a space were a thing you could simply keep."
    show yuri 1a zorder 2 at t11
    if y11_stairs_choice == "stood":
        y 1a "I've been thinking about the stairs. Not how it went. How I felt, when I stood there. I felt like a tall person. I've never felt tall."
    else:
        y 1a "I've been thinking about the stairs. I'm not proud of how it went. But I'm learning that you can be proud of what you did next."
    if y11_ticket:
        y 3a "I put the ticket in the book. The green one. Between the pages where he'd written 'yes'. It's the right place for it. It's a bookmark, and a memory, and a thing that happened, all at once."
    y 1u "Mum rang last night. She said, 'I'm in the garden.' She doesn't have a garden. She meant the window box. She'd put a basil plant in it. She wanted me to know."
    hide yuri
    if "sayori" in y12w_present:
        show sayori 1a zorder 2 at t11
        s 1a "I brought crumpets. I wasn't sure if you could eat them in a garden. I think you can eat anything in a garden. That's the rule, that's what gardens are for."
        hide sayori
    if "natsuki" in y12w_present:
        show natsuki 1c zorder 2 at t11
        n 1c "I made the shortbread. Don't say it's better than yours. It's not better. It's just got more butter in it."
        hide natsuki
    if "monika" in y12w_present:
        show monika 1b zorder 2 at t11
        m 1b "I brought a blanket, in case there was a draught. I see you've already got one. I'll sit on mine, so there's two. It's a very efficient bench."
        hide monika
    show yuri 1a zorder 2 at t11
    "A petal comes down and lands in her cup, and she looks at it, and then, deliberately, she leaves it there."
    y 2a "It's strange. It's not exactly happiness. It's more like the feeling of a window when somebody's finally opened it. A bit of draught, and a lot of light."
    hide yuri
    stop music fadeout 2.0
    return

