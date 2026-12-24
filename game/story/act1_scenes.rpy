# Longer club scenes for Act 1

label d1_story_game:
    scene bg club_day
    with wipeleft_scene
    play music t6
    "The room has settled into its usual hum: pages turning, a spoon against a cup, Sayori's pencil tapping."
    "Then the tapping stops. Monika has stood up at the head of the desks, and she waits with her hands loosely clasped until all of us look up."
    show monika 2b zorder 2 at t11
    "Her expression is bright, but I notice she checks each of our faces in turn, as if counting."
    m "Before anyone escapes, a warm-up. A story, one line each, around the circle."
    "Natsuki's mouth twists, and she glances at her manga like it might rescue her."
    n "That's for little kids."
    m 1a "Then you'll be brilliant at it."
    hide monika
    show sayori 4a zorder 2 at t41
    show natsuki 4c zorder 2 at t42
    show yuri 1a zorder 2 at t43
    show monika 1a zorder 2 at t44
    show sayori 4a zorder 2 at f41
    s "Me first! Once there was a girl who owned exactly one umbrella."
    show sayori 1a zorder 2 at t41
    show natsuki 4b zorder 2 at f42
    n "And it was pink and it was hers and nobody else was getting under it."
    show natsuki 1c zorder 2 at t42
    show yuri 2a zorder 2 at f43
    y "One evening, the rain began falling only on the side of the street where she was not."
    show yuri 1a zorder 2 at t43
    show sayori 1g zorder 2 at f41
    s "That's so lonely! She should cross over."
    show sayori 1a zorder 2 at t41
    show monika 1b zorder 2 at f44
    m "You're out of turn. [player]?"
    show monika 1a zorder 2 at t44
    "Four faces turn. It feels like more weight than a warm-up should have."
    menu:
        "She shares the umbrella.":
            $ attend("sayori", 1)
            mc "Someone asks to share, and she says yes."
            show sayori 4r zorder 2 at f41
            s "I knew you'd let them in!"
            show sayori 1a zorder 2 at t41
        "The umbrella stays hers.":
            $ attend("natsuki", 1)
            mc "She keeps it. It's hers. She's allowed."
            show natsuki 1l zorder 2 at f42
            n "Thank you. Somebody gets it."
            show natsuki 1a zorder 2 at t42
        "She follows the rain.":
            $ attend("yuri", 1)
            mc "She crosses over to see why the rain avoids her."
            show yuri 3f zorder 2 at f43
            y "And finds that it was waiting for her to ask..."
            show yuri 1a zorder 2 at t43
        "Somebody takes turns with it.":
            $ attend("monika", 1)
            mc "She lends it out, one day each."
            show monika 1k zorder 2 at f44
            m "A rota. I love her already."
            show monika 1a zorder 2 at t44
    show sayori 4p zorder 2 at f41
    s "My turn again! And then the girl woke up, and it was Tuesday."
    show sayori 1a zorder 2 at t41
    show natsuki 4w zorder 2 at f42
    n "You can't end it like that. She already woke up. Last time."
    show natsuki 1g zorder 2 at t42
    "Natsuki stops. She looks as though she has bitten something hard."
    n "...There wasn't a last time. It's one story."
    show monika 2b zorder 2 at f44
    m "And that's our warm-up! Lovely work, everybody."
    show monika 1a zorder 2 at t44
    "She claps once. By the time her hands part, we're all talking about something else."
    return

label d1_cleanup:
    scene bg club_day
    with wipeleft_scene
    play music t8
    "Near the end of the hour, Natsuki produces a tin from her bag."
    "Natsuki has been rummaging in her bag for a while, and she keeps glancing over her shoulder, like she's hoping nobody notices."
    "Eventually she sets a tin on the desk with a decisive clack, then pretends to be very interested in the ceiling."
    show natsuki 4c zorder 2 at t11
    "Her ears have gone red. I decide not to say anything about it."
    n "I had spare ingredients. That's the only reason these exist."
    scene cg_cupcakes
    with dissolve_cg
    "Cupcakes. Cat faces in icing."
    n 4b "One each. No trading."
    show natsuki 1c zorder 2 at t21
    show sayori 4r zorder 2 at f22
    s "Mine's winking! Yours is asleep, [player]. Swap?"
    show sayori 1a zorder 2 at t22
    show natsuki 4w zorder 2 at f21
    n "What did I just say?"
    show natsuki 1c zorder 2 at t21
    "I count the tin. Six places, six cupcakes. Five have faces. One has nothing at all."
    mc "You missed one."
    n 1g "I didn't miss one."
    "She looks at it for a long moment."
    n 5s "I did its face. I remember doing its face."
    scene bg club_day
    with dissolve_cg
    show yuri 1a zorder 2 at t31
    show natsuki 1g zorder 2 at t32
    show sayori 1b zorder 2 at t33
    show yuri 2a zorder 2 at f31
    y "Icing can slide, if the cake is warm."
    show yuri 1a zorder 2 at t31
    n "They're not warm."
    "Nobody takes the blank one. When we pack up, it's gone, and there's no paper case left behind."
    return

label d2_argument:
    scene bg club_day
    with wipeleft_scene
    play music t7
    "A raised voice cuts through the room's soft rustle. It's Natsuki, and it's not the usual kind of sharp."
    "She and Yuri have ended up at the same desk, and a poem lies between them like something that's been dropped."
    "I'm not sure whether to step in. I'm not sure it's my place, and I'm not sure they'd want it."
    show natsuki 4c zorder 2 at t21
    show yuri 1a zorder 2 at t22
    show natsuki 4b zorder 2 at f21
    n "I'm just saying. A poem should end. Yours just stops and stares at people."
    show natsuki 1c zorder 2 at t21
    show yuri 2a zorder 2 at f22
    y "Some things aren't finished, though. It feels wrong to pretend they are."
    show yuri 1a zorder 2 at t22
    $ d2_read_n = "natsuki" in visited
    $ d2_read_y = "yuri" in visited
    show natsuki 4w zorder 2 at f21
    if d2_read_n and d2_read_y:
        n "Ask him! He read both. Which is better, an ending or no ending?"
    elif d2_read_n:
        n "Ask him! He read mine. Which is better, an ending or no ending?"
        show natsuki 1c zorder 2 at t21
        show yuri 2a zorder 2 at f22
        y "He hasn't read mine yet. That isn't really fair."
        show yuri 1a zorder 2 at t22
        show natsuki 4w zorder 2 at f21
        n "Fine. He can answer for what he's actually read."
    elif d2_read_y:
        n "Ask him! He read hers, and he hasn't read mine. So he can't say I'm biased."
        show natsuki 1c zorder 2 at t21
        show yuri 2a zorder 2 at f22
        y "He's only read mine. I don't think that counts as a fair test."
        show yuri 1a zorder 2 at t22
    else:
        n "Ask him! He hasn't read either of ours, so he's the only one in the room who can't be biased."
        show natsuki 1c zorder 2 at t21
        show yuri 2a zorder 2 at f22
        y "That's... actually a fair point. Sorry. Go on, then."
        show yuri 1a zorder 2 at t22
    show natsuki 1c zorder 2 at t21
    "I hadn't noticed them both turn to me."
    $ edge_asked = False
    $ edge_done = False
    while not edge_done:
        menu:
            "A clear ending is better.":
                $ attend("natsuki", 1)
                mc "I like knowing where it stops."
                show natsuki 1l zorder 2 at f21
                n "See? Some things have edges."
                show natsuki 1a zorder 2 at t21
                show yuri 4a zorder 2 at f22
                y "Right. Edges are safe, I suppose."
                show yuri 4a zorder 2 at t22
                $ edge_done = True
            "Leaving it open is better.":
                $ attend("yuri", 1)
                mc "I like having something left to wonder about."
                show yuri 3a zorder 2 at f22
                y "Yes. A door left open an inch."
                show yuri 1a zorder 2 at t22
                show natsuki 5s zorder 2 at f21
                n "That's how you let stuff in."
                show natsuki 5s zorder 2 at t21
                $ edge_done = True
            "They're both good.":
                $ ignored += 1
                mc "They both work."
                show natsuki 4w zorder 2 at f21
                n "That's not an answer, that's a nap."
                show natsuki 1c zorder 2 at t21
                $ edge_done = True
            "Ask why it matters so much." if not edge_asked:
                $ noticed += 1
                mc "Why does it matter what I think?"
                show yuri 2v zorder 2 at f22
                y "I don't know. It didn't, last week."
                show yuri 1a zorder 2 at t22
                "Neither of them seems able to say what happened last week."
                $ edge_asked = True
                show natsuki 1c zorder 2 at f21
                n "Don't dodge it. Edges, or open? Pick one."
                show natsuki 1c zorder 2 at t21
    show monika 2b zorder 2 at f33
    show natsuki 1c zorder 2 at t31
    show yuri 1a zorder 2 at t32
    m "Poems can do both! Who wants tea?"
    show monika 1a zorder 2 at t33
    "Both of them answer at once, and the argument is gone, as if she'd lifted it off the table."
    return

label d3_word_game:
    scene bg club_day
    with wipeleft_scene
    play music t8
    "The last few minutes before the meeting are mostly chair noise and tea. Then the noise thins, and I realise Monika is waiting for it to."
    show monika 1b zorder 2 at t11
    "She taps her marker twice against the board, and her smile is the kind that makes people sit up without knowing why."
    m "Meeting time. Today, everyone names one thing they want for the club."
    show monika 1a zorder 2 at t41
    show sayori 1a zorder 2 at t42
    show natsuki 1c zorder 2 at t43
    show yuri 1a zorder 2 at t44
    show sayori 4a zorder 2 at f42
    s "I want us to stay all five. Forever and ever, or at least until exams."
    show sayori 1a zorder 2 at t42
    show natsuki 4c zorder 2 at f43
    n "I want people to stop moving my things."
    show natsuki 1c zorder 2 at t43
    show yuri 3a zorder 2 at f44
    y "I just want... one conversation that gets to finish."
    show yuri 1a zorder 2 at t44
    show monika 1a zorder 2 at f41
    m "I want everybody to have a nice time. An equally nice time."
    "She writes each answer on the board. Then she waits, marker raised."
    m 1b "And you, [player]?"
    show monika 1a zorder 2 at t41
    menu:
        "For Sayori to smile like she means it.":
            mc "I'd like Sayori to smile like she really means it."
            $ attend("sayori", 2)
            show sayori 1g zorder 2 at f42
            s "I do mean it! I'm doing it right now. Look, I'm..."
            "It takes her a second to find the smile."
            show sayori 1k zorder 2 at t42
        "To finish Natsuki's manga with her.":
            mc "I'd like to finish Natsuki's manga with her."
            $ attend("natsuki", 2)
            show natsuki 1l zorder 2 at f43
            n "All of it? That's a lot of afternoons."
            "She is already counting them."
            show natsuki 1a zorder 2 at t43
        "To hear how Yuri's book ends.":
            mc "I'd like to hear how Yuri's book ends."
            $ attend("yuri", 2)
            show yuri 3f zorder 2 at f44
            y "Then I'll have to read it to you. Somewhere quiet, maybe."
            show yuri 1a zorder 2 at t44
        "To know what Monika really thinks.":
            mc "I'd like to know what Monika really thinks."
            $ attend("monika", 2)
            $ noticed += 1
            show monika 1d zorder 2 at f41
            m "About what?"
            "The marker squeaks. She has written my name and nothing after it."
            show monika 1a zorder 2 at t41
    "She wipes the board. My answer is the last to go, and it doesn't go completely."
    return

label d3_walk:
    scene bg corridor
    with wipeleft_scene
    stop music fadeout 2.0
    play music t2
    "At the school gate I slow down. I'm not sure whether I'm waiting for someone, or whether someone has been waiting for me."
    $ fav = favourite()
    if fav == "sayori":
        show sayori 1a zorder 2 at t11
        s "I waited! Only a bit. Only the whole time."
        scene bg residential_day
        show sayori 1a zorder 2 at t11
        with wipeleft_scene
        s 1x "Do you remember the park with the yellow swing?"
        mc "We never went on it. It was always taken."
        s 4a "We did once. You pushed me so high I saw over the roofs."
        mc "I don't remember that."
        s 1k "No. I suppose you wouldn't."
        s 1a "It was a good one, though. I'm keeping it."
        s 1d "If you forget things, can I remember them for both of us? Even the ones that didn't happen to you?"
        menu:
            "Of course you can.":
                mc "Of course you can."
                $ attend("sayori", 1)
                s 4r "Then I'll have loads. I'll never run out of you."
            "Just keep the real ones.":
                mc "Just keep the real ones."
                s 1g "Which ones are those?"
                "I can't find a quick answer. She is still waiting at her door when she closes it."
    elif fav == "natsuki":
        show natsuki 1c zorder 2 at t11
        n "I'm not following you. I live this way. Today."
        scene bg residential_day
        show natsuki 1c zorder 2 at t11
        with wipeleft_scene
        n 2c "You know what happens if you lend people things? They come back bent. Or they don't come back."
        mc "Is this about volume two?"
        n 4b "It's about everything!"
        n 1g "...At home, if I leave something out, it isn't mine any more. So I don't leave stuff out."
        "She walks a few steps before looking at me."
        n 5s "The club's the one place I thought there was enough shelf."
        menu:
            "There's room for you.":
                mc "There's room for you."
                $ attend("natsuki", 1)
                n 1l "I didn't ask for room. I asked... whatever. Good."
            "There's room for everyone.":
                mc "There's room for everyone."
                n 2c "Everyone. Right."
                "She takes the next turning without saying goodbye."
    elif fav == "yuri":
        show yuri 1a zorder 2 at t11
        y "Could I walk with you? I... practiced asking that."
        scene bg residential_day
        show yuri 1a zorder 2 at t11
        with wipeleft_scene
        y 3a "I like this hour. Nothing is quite one colour."
        y 2a "When I was small I believed a story stopped when I shut the book. That they waited for me."
        mc "That's a nice thought."
        y 2v "Is it? Imagine being the one who waits. In the dark between pages, unsure whether you'll be opened."
        y 1u "Sorry. I don't know why I said it like that."
        menu:
            "I'd open it again.":
                mc "I'd open it again."
                $ attend("yuri", 1)
                y 3f "Would you? Even knowing it can tell when you do?"
            "Characters can't wait.":
                mc "Characters can't wait."
                $ ignored += 1
                y 4a "No. Of course not."
                "She holds her bag closer and speaks of nothing much until her street."
    else:
        show monika 1a zorder 2 at t11
        m "I don't usually go this way. I thought I'd see what it's like."
        scene bg residential_day
        show monika 1a zorder 2 at t11
        with wipeleft_scene
        scene cg_monika_street
        show monika 1a zorder 2 at t11
        with dissolve_cg
        m 1d "It's longer than I pictured. There's a whole second half."
        mc "You've never seen the street?"
        m 1k "Never from here!"
        m 2a "Can I ask you something silly? When you go home, what do you do with the rest of the day?"
        mc "Eat. Homework. Sleep."
        m 1c "And none of us are in it."
        m 1a "That's good. That's healthy. You should have plenty that isn't us."
        menu:
            "I could message you.":
                mc "I could message you."
                $ attend("monika", 1)
                m 1c "Please don't offer. I'd get used to it."
            "Ask if she goes home too.":
                mc "Monika, do you go home too?"
                $ noticed += 1
                "She stops at the corner. She doesn't seem to know which way to face."
                m 1k "Everyone goes home, silly."
    return

label d4_lunch:
    scene bg canteen_table
    with wipeleft_scene
    "At lunch I find a corner of the canteen and open my textbook, and a note slides out of it and lands on my knee. I don't remember anyone coming near the table."
    "The paper is folded small. No name on the outside."
    "It's a list, in small neat writing."
    "S: [attention['sayori']]. N: [attention['natsuki']]. Y: [attention['yuri']]. M: [attention['monika']]."
    if attention["monika"] > attention["yuri"]:
        "The last number has been crossed out and made bigger, then crossed out again."
    elif attention["monika"] == attention["yuri"]:
        "The last two numbers are the same. Someone has drawn a line between them, and then rubbed it out."
    else:
        "Under the last number, someone has written: that's fine."
    menu:
        "Keep the note.":
            $ noticed += 1
            "I put it in my pocket. On the way to the club I check, and the numbers have moved."
        "Throw it away.":
            $ ignored += 1
            "I drop it in the bin. It's probably someone's maths."
        "Turn it over.":
            $ noticed += 1
            "On the back: you aren't meant to have this yet."
    return

label d4_festival_talk:
    scene bg club_day
    with wipeleft_scene
    play music t6
    "The desks are pushed together and the floor is covered in coloured paper, scissors and half-finished lanterns."
    "I pick my way through it toward the others, and I'm halfway there when I hear Sayori laugh, a real one this time."
    show sayori 4a zorder 2 at t21
    show natsuki 4c zorder 2 at t22
    show sayori 4r zorder 2 at f21
    s "Last year's festival was so fun! Remember the lanterns?"
    show sayori 1a zorder 2 at t21
    show natsuki 4b zorder 2 at f22
    n "There wasn't a club last year."
    show natsuki 1c zorder 2 at t22
    show sayori 1b zorder 2 at f21
    s "Then where did I see the lanterns?"
    show sayori 1g zorder 2 at t21
    show yuri 2a zorder 2 at f31
    show sayori 1g zorder 2 at t32
    show natsuki 1c zorder 2 at t33
    y "I remember them too. The red ones. Someone was holding the ladder."
    show yuri 1a zorder 2 at t31
    show natsuki 1g zorder 2 at f33
    n "...There was lemon icing. I threw a whole batch out."
    show natsuki 1g zorder 2 at t33
    "The three of them stare at one another. It's the first time all week they've looked anywhere but at me."
    show monika 1d zorder 2 at f41
    show yuri 1a zorder 2 at t42
    show sayori 1g zorder 2 at t43
    show natsuki 1g zorder 2 at t44
    m "Posters from other clubs. That's all. We've all seen posters."
    show monika 1b zorder 2 at t41
    "It's a thin explanation. All three accept it gratefully."
    return

label d1_classroom:
    scene bg class_day
    with dissolve_scene_full
    play music t2
    "The last bell goes, and the classroom empties around me in the usual order."
    "Chairs, bags, somebody asking about homework that was never set."
    "I stay in my seat a minute longer than I need to."
    "I joined the literature club because Sayori asked, and because she asked a second time."
    "I kept going for reasons I haven't examined very hard."
    "Tea, mostly. Cupcakes. A room where people notice if you aren't in it."
    "That last one is nice. I'd say it's nice."
    scene bg corridor
    with wipeleft_scene
    "Halfway down the corridor I pass the noticeboard. Our club poster is pinned in the middle."
    "FIVE MEMBERS AND GROWING, it says, in Monika's tidy capitals."
    "The word GROWING has been gone over twice."
    "Under it, in pencil, very small, someone has written: from what?"
    "I mean to look closer, but the clubroom door is already open."
    return

label d2_closet:
    scene bg club_day
    with wipeleft_scene
    play music t6
    "Monika asks me to fetch the good teapot from the closet."
    "It's on the second shelf, behind a stack of old handouts."
    "The top handout is our own meeting sheet. Date, members present, activities."
    "The date is this coming Friday. It's been filled in."
    "Under activities: Poems. Argument. Tea. He fetches the teapot."
    menu:
        "Read the rest.":
            $ noticed += 1
            "There is one more line. He reads this, and then she—"
            show monika 1a zorder 2 at t11
            "A hand slides the sheet out of mine."
            m "Old drafts! I'm a terrible hoarder."
            mc "It says Friday."
            m 1k "Then I'm a terribly organised hoarder."
            "She folds it small enough to close her fist around."
        "Put it back.":
            $ ignored += 1
            "I square the stack and take the teapot. When I turn round, Monika is already looking."
            show monika 1a zorder 2 at t11
            m "Found it all right?"
            mc "Just the teapot."
            m 1k "Perfect. Just the teapot."
    return

label d4_goodbyes:
    scene bg club_day
    with wipeleft_scene
    play music t2
    "We clear up slowly. No one seems to want to be the first to leave."
    show sayori 1a zorder 2 at t11
    s "Hey. On Monday, will you say hi to me first?"
    mc "If I see you first."
    s 1k "I'll make sure you do, then."
    s 1x "I can get up really early. I can get up before Monday."
    hide sayori
    show natsuki 1c zorder 2 at t11
    n "Don't eat anything this weekend that you'd compare to mine."
    mc "That rules out food."
    n 4w "It rules out cupcakes! Don't be dramatic."
    n 1g "...And don't forget which ones were mine. Somebody might tell you different."
    hide natsuki
    show yuri 1a zorder 2 at t11
    y "Here, the book. I'm done with it for now."
    scene cg_bookmark
    with dissolve_cg
    "The bookmark is at the very back. On it she has drawn a small window, shaded from the far side."
    y 2a "If you find writing in the margins that isn't mine, please don't write back."
    mc "Is that likely?"
    y 1u "I've been writing back for days now."
    scene bg club_day
    with dissolve_cg
    return
