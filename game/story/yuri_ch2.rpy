# Yuri route, Chapter 2: Tea and a Cat

default y2_fed_cat = False
default y2_took_book = False

label yuri_ch2:
    scene bg city_street_day
    with dissolve_scene_full
    play music t6
    "Saturday, and the bookshop is at the bottom of a street that I've walked past a hundred times without ever really seeing. It's narrow, with a bay window piled with paperbacks, and a bell over the door that rings a half-second late."
    "Yuri's waiting outside, under the awning. She's wearing a long cardigan with deep pockets, and she's holding her bag in front of her with both hands. She looks like someone about to be called into an exam."
    show yuri 1u zorder 2 at t11
    y 1u "You came. I was sure you wouldn't. Not that I thought you were lying. I just... I rehearsed what I'd say if you didn't."
    mc "What would you have said?"
    y 2a "That it was fine. That I'd had a nice walk."
    "She says it with a small, shy honesty that makes my chest ache. I don't tell her I nearly turned back twice. I think it'd help, and I think she'd be sorry, and both of those feel like the wrong trade."
    mc "I'm glad I did."
    y 1a "Me too."
    "She holds the door. The bell rings, a beat late, and a smell of old paper and warm dust spills out into the street."

    scene bg bookshop
    with wipeleft_scene
    "Inside, it's all shelves, from the floor to a ceiling I can barely see, with a rolling ladder, and green-shaded lamps, and a tiny staircase that goes nowhere. Yuri goes quiet, the way people do in churches."
    "A grey cat is lying on top of a stack of atlases like a draped coat. It opens one eye as we pass, and shuts it again, unimpressed."
    show yuri 3a zorder 2 at t11
    y 3a "That's Marlowe. He's the owner. Technically it's a man called Mr Okafor, but Marlowe has the business sense."
    "It's a small joke. It's the first I've heard her make out loud. I laugh, and she looks startled, and then pleased, and then hides her face in her cardigan collar."
    "She leads me down the aisles like a tour guide who's afraid of her own tour. She pulls out a book, and tells me a single fact about it, and slides it back. She does it again. Each time she speaks a little faster."
    y 2a "This one's about a girl who finds a second door in her wardrobe. It's not Narnia. It's worse. The second door leads to her own room, only a day earlier, and she has to decide whether to warn herself."
    mc "What does she do?"
    y 3a "She leaves a note. And then she spends the whole book trying to work out if it was her handwriting."
    "Her whole face has lit. She's talking with her hands, and she's lost the stoop in her shoulders, and the words are coming faster than she can arrange them."
    y 3a "And the thing is, the author never says. You have to decide. You decide, and the decision's about you, not the girl, and then you can't stop thinking about it for days. It's the best thing. It's the very best kind of horror, the kind that happens in the reader."
    "She stops. She's out of breath. She stares at me, and I watch the light go out of her face, as slowly as a dimmer switch."
    y 1u "I'm sorry. I did it again. I got carried away. You don't need to listen to all that."
    menu:
        "Tell her you want to hear all of it.":
            mc "I want to hear all of it. Honestly. It's the most interesting thing anyone's said all week."
            $ attend("yuri", 2)
            y 4a "...Really?"
            mc "Really. Tell me what she did with the note."
            "Her mouth wobbles. It's a smile and a flinch at the same time. She tells me. She tells me for a good ten minutes, in the aisle, while Marlowe pretends to sleep."
        "Say it was a lot, but gently.":
            mc "You do get carried away. It's kind of great, though."
            $ attend("yuri", 1)
            y 1u "Kind of great. That's not... that's not a bad thing to be."
            "She repeats it to herself, under her breath, as though trying out how it sits."
        "Change the subject. Point at the cat.":
            mc "Is he allowed on the atlases?"
            $ ignored += 1
            y 2a "Oh. Yes. He sleeps on Asia. Mr Okafor says it's a political statement."
            "She's laughing again, but I've watched the light go out of her face, and I know I've just made it easier for her to put it away."

    "There's a stack of cheap second-hand paperbacks by the till, each with a little handwritten price in pencil. Yuri's been standing by them for a while, pretending not to look."
    y 1u "I'd like to buy you one. If that's okay. As a thank you."
    "She says it to the stack of books. It's not a question. It's a leap."
    menu:
        "Say yes, and let her choose.":
            mc "Yes. Choose for me. I trust you."
            $ attend("yuri", 2)
            $ y2_took_book = True
            "She goes still, in the way a bird does when someone's holding out their hand. Then she runs one finger along the spines, and stops, and pulls one out."
            y 2a "This one. It's... It's about a woman who lives above a lighthouse. It's not the same one. It's another one."
            "It's got a soft, worn cover, with a torn corner. She pays for it with a note she's folded very small in her palm."
        "Say no, but offer to buy her tea instead.":
            mc "It's kind. But let me get you tea. There's a place two doors down."
            $ attend("yuri", 1)
            y 1u "Oh. Tea. That's... that's even better."
            "She's visibly relieved. I realise that being given something is harder for her than giving it."
        "Pick a book yourself.":
            mc "Actually, can I pick one? Then you can tell me why I chose well."
            $ attend("yuri", 1)
            "I choose one at random, with a green spine. She blinks at it, and then says, with a very slight shake in her voice, 'That's... actually a really good choice.'"
            "I don't know if it's true. I don't think it matters."

    # The tearoom
    scene bg cafe_day
    with wipeleft_scene
    "The tearoom has four tables and one waitress, who keeps tucking her hair behind her ear and looks about as flustered as I feel."
    show waitress uniform neutral zorder 1 at right
    "She shows us to the window table. The window's slightly steamed. When she realises she's still holding the menus the wrong way up, she turns them over with great dignity."
    show waitress uniform laughing zorder 1 at right
    waitress "Sorry! First week. The tea's very good, though. That part I'm sure of."
    hide waitress
    show yuri 1a zorder 2 at t11
    "Yuri sits opposite, with her paperback on the table in front of her like a small, shy chaperone. She's calmer now. Her hands are around the cup, and she's watching the steam, not me."
    y 1a "Thank you for today. I'm sorry if it was strange."
    mc "It wasn't strange."
    y 2a "It's strange for me, though. I'm not very good at... at this. Being next to someone. I'm good at being near them. That's different."
    "I think about that sentence for a long time. It seems important, and I can't tell why."
    if y2_took_book:
        y 1a "What's the first line of the book?"
        "I open it, and read it out. It's 'The lamp has been lit, though no one remembers lighting it.' Yuri closes her eyes, and mouths the next line before I read it. It's right."
    else:
        y 1a "Do you want to see what Marlowe left on my bag?"
        "She turns it round. There are three long grey hairs on the strap. She's smiling at them with a kind of helpless tenderness, and I try to look at the tea so she can have it to herself."

    "Over her shoulder, on the wall, there's a little shelf with a dozen cheap paperbacks for customers. One of them has a spine I can read from here."
    "It reads, in slightly smudged print: 'I'll sit by the window, if you want me to.'"
    "That's what I said to Yuri yesterday. Word for word, in the club room, with nobody else in earshot. I feel the hairs on my arms lift."
    menu:
        "Point it out.":
            mc "Yuri. Look at that book. The spine."
            $ noticed += 1
            $ aware += 1
            y 1u "Which one?"
            "She turns, and looks. Her face doesn't change, but her hand goes flat on the table, as if holding it down."
            y 3a "...Oh. It says 'I'll find a different book.' I think? It's a bit smudged."
            "I look again. It does say that. I don't know which of us read it wrong."
        "Say nothing.":
            $ ignored += 1
            "I say nothing. I look at it for three more seconds, and then it's a normal spine, with a normal title, about a gardener. I'm not sure what I saw."
            y 1u "You went quiet. Is something wrong?"
            mc "No. Just tired."
            "She nods, and I can tell she knows I'm lying and won't say."
        "Ask Yuri if she's ever noticed things like that.":
            mc "Yuri, does that ever happen to you? When things seem to know what you said?"
            $ aware += 2
            y 1u "...All the time. I thought it was just me. I thought I was making it up, the way I do."
            y 3a "I never told anyone. I thought it'd sound mad."
            "She looks at me, with a kind of dizzy hope. I realise I may have just told her she's not alone."

    "At the counter, the owner is wiping the same spot for the fourth time. A young man in a black apron is steaming milk behind her, and doesn't look up."
    show cafe_owner uniform neutral zorder 1 at right
    show barista uniform neutral zorder 1 at left
    cafe_owner "Was everything all right? She told me it's her first week. If anything was strange, that's on her, not you."
    mc "It was lovely. Thank you."
    show cafe_owner uniform happy zorder 1 at right
    cafe_owner "Come back, both of you. The window table likes company."
    show barista uniform happy zorder 1 at left
    barista "She means it. She's been telling people that table is lucky since March."
    "He says it so flatly that I can't tell if it's a joke. Then the corner of his mouth moves, a very little, and I think it was."
    hide cafe_owner
    hide barista

    scene bg residential_day
    with wipeleft_scene
    "On the way home, Marlowe's followed us as far as the corner. He sits on the kerb and watches us leave. Yuri waves at him, a small shy flutter of the fingers."
    "I catch myself looking back. For a second there's no street behind us, only a painted backdrop of one, with the paint still a little wet at the edges. Then it's brick again, and the cat's gone."
    stop music fadeout 3.0
    return
