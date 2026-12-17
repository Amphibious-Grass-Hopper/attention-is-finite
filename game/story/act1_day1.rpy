# Act 1, Day 1 - "Tuesday" (revised: transitions, MC thoughts, expressions)

label act1_day1:
    call d1_classroom

    scene bg club_day
    with wipeleft_scene
    play music t3

    "The clubroom smells like tea and warm paper. For a moment I stay in the doorway."
    "I'm fairly sure I've done this before, walked in and stood here, but I couldn't say when."
    "Monika is at the whiteboard with her back to me, marker in hand, not writing."

    show monika 1a zorder 2 at t11
    "She notices me in the reflection of the glass and her shoulders loosen. The smile that follows looks almost too ready."
    m "Hi. Come in, don't hover. We're nearly all here."
    "She turns back to the board. A date is written there, crossed out, written again. I tell myself that's just how she plans."
    "Then she wipes it all away with the side of her sleeve, still smiling at nothing."
    hide monika

    show sayori 4a zorder 2 at t11
    "A chair squeaks behind me. Sayori is half out of hers, one arm stretched to wave, and she nearly takes her own tea with it."
    "I move before I think and steady the cup. She blinks at my hand, then at me, and a slow, sleepy grin comes over her face."
    s "Thanks. I'd have worn that. Again."
    s 1a "I saved you the seat next to me. Obviously I kept it warm."
    mc "Did you?"
    s 1b "...I sat in it for a bit. That counts."
    "I can't tell whether she's joking. With Sayori it's often both."

    "She pushes her poem across the desk, then pulls it back, then pushes it again."
    show sayori 2d zorder 2 at f11
    s "I changed the ending. The window one. Did you like it?"
    mc "I thought yours was about a kite."
    "I'm almost sure it was. A kite on a rooftop, going up and up."
    show sayori 1g zorder 2 at t11
    "Her smile stays where it is, but her eyes drift a little, as if she's looking for the line in her head."
    s "Oh. A kite... Maybe that was it. Yesterday's a bit blurry."
    s 1a "I'll write the window one tonight. Then it'll be right."
    "Is it strange that nobody finds it strange? I can't decide, so I let it go."

    "She digs in her bag and the sweets come out in a clatter, wrapper by wrapper, across the desk."
    s 4a "One each. I counted."
    "I count them while she's busy tucking a stray strand of hair behind her ear. There are six."
    show sayori 1b zorder 2 at t11
    "She counts them too, lips moving, and frowns."
    s "Huh. Who did I count twice?"

    show monika 2b zorder 2 at f22
    show sayori 1a zorder 2 at t21
    "Monika has drifted over without a sound, the way she does. She smiles at the sweets, then slides the sixth into her bag before anyone can reach for it."
    m "A spare. Lucky us."
    show monika 1a zorder 2 at t22
    "I watch her hand close on it a fraction too tightly. Maybe I'm reading into it."
    show sayori 1x zorder 2 at f21
    s "You can have first pick, [player]. Don't tell the others you're my favourite."
    mc "You said that out loud."
    s 4p "...Then they'd better act surprised."
    "Her laugh is warm and a little tired, and she hides it behind her sleeve."
    hide sayori
    hide monika

    scene bg club_day
    with wipeleft_scene
    "Across the room something thumps, soft and then not so soft."
    "Natsuki is at the closet, up on her toes, one hand pinning the door open and the other reaching toward the top shelf."
    "The box she wants is two fingers' width out of reach. She stretches again, and her heels lift off the floor."
    "I know I should look away. I'm not sure if she'd want me to see this."
    show natsuki 5g zorder 2 at t11
    "She catches me looking in the glass of the cabinet. Her face goes pink to the tips of her ears, and she drops back onto her heels as if nothing happened."
    n "What? I'm not— I was just checking something."
    "Her eyes slide away to the shelf, then back to me, then to the shelf again."
    menu:
        "Offer to get it for her.":
            $ attend("natsuki", 2)
            mc "I could reach it, if you want."
            "I brace for the snap, but it comes later than I expect."
            n 1g "I didn't ask."
            n 5s "...It's the blue box. Mind the corners."
            "I lift it down. She takes it with both hands, and checks the corners before she looks at me."
            n 1l "Fine. Thanks. Don't make it weird."
        "Pretend not to have noticed.":
            mc "Sorry, I thought I heard something fall."
            n 5g "It's nothing. Obviously."
            "She looks at the box, then at me, with an expression I can't read. Disappointed? Relieved? I might be imagining it."
            "I find an empty seat. A minute later, I hear her drag a stool over, and the box comes down with a scrape."
        "Say you're not offering, just curious.":
            $ attend("natsuki", 1)
            mc "I'm not offering. I'm just, you know. Standing nearby."
            n 4w "That's the worst excuse I've ever heard."
            "Her mouth twitches anyway. She jerks her chin at the shelf."
            n 5s "Blue one. And don't bend it."

    "She settles at the desk with the manga open in front of her, a small frown on her face that eases a little each page."
    "I'm not sure whether I'm allowed to stay, so I hover. She nudges the empty chair out with her foot, never looking up."
    n 1c "You can sit. If you want. It's just a chair."
    menu:
        "Sit and read with her.":
            $ attend("natsuki", 2)
            n 1l "Fine. But you turn the pages when I say."
            "We get through half a chapter. At the good parts she leans closer and pretends she isn't."
        "Just for a minute.":
            $ attend("natsuki", 1)
            "I perch on the edge. She gives me a sidelong look, and her lips press together."
            n 5g "A minute. Wow. I'm honoured."
        "Maybe later.":
            "I say it as gently as I can. Her eyes drop to the page, and her fingers tighten on its corner."
            n 5s "Whatever. It's not like it matters."
            "She doesn't open the book. She squares it against the edge of the desk, twice."

    "When she starts talking, it's quietly, to the page more than to me."
    n 1a "The girl in this one runs a bakery. There's this customer who keeps coming back."
    mc "For the bread?"
    n 4w "For the bread, obviously. And also, not for the bread."
    "Her cheeks colour at her own joke. She tucks her hair behind one ear, and looks away from me."
    n 1c "She saves him the last roll every day. Acts like it's just left over."
    mc "Does he figure it out?"
    n 2c "He'd better. It's been three volumes."

    "On the cover, the volume number says three."
    "When I look again, it says three."
    "I don't know why I looked again."

    call d1_story_game

    scene bg club_day
    play music t3
    with wipeleft_scene
    "The smell arrives before she does: bergamot, steam, a hint of something older and darker underneath."
    "Yuri is by the window with a teapot in both hands. She is standing very still, and she is trying to decide something."
    "I think she's deciding whether to cross the room. I've seen her do that more than once and I never know if I'm supposed to help."
    show yuri 1a zorder 2 at t11
    "When I glance up, she flinches, then smiles apologetically, as if she'd been caught at something."
    y "Oh. I... I made a little too much tea."
    y 2a "That is, I made exactly enough. If you'd like some. You needn't."
    "She pours without looking at the cup. The tea stops precisely below the rim."
    "Her eyes flick to me, then to the window, then back to the cup. I'm not sure what to say, so I wait."
    y 1u "May I tell you something slightly strange?"
    y 1a "Some rooms have a thin place in them. Where it feels as though the silence is... listening."
    y 2v "I never noticed one here until today."
    "She says it so quietly that I lean in without meaning to. I can't tell whether she's frightened or fascinated. Probably both."

    menu:
        "Tell her you've felt something like that.":
            $ attend("yuri", 2)
            $ noticed += 1
            y 3f "You have?"
            "Her whole face opens for a second, then she pulls it back behind her hair."
            y 1s "Then please don't describe it yet. I'd like to find the words together."
        "Ask why she's telling you.":
            $ attend("yuri", 1)
            y 2v "Because... you were looking, when I noticed it."
            "She says it as if it's a confession."
        "Stay quiet and listen.":
            $ attend("yuri", 2)
            "I hold the cup and wait. After a while her shoulders come down by half an inch."
            y 1s "...Thank you. Most people fill the space."
        "Talk about the tea instead.":
            $ ignored += 1
            "Her lashes drop. For a second I think I've hurt her, but then she nods."
            y 4a "Yes. The tea. Of course."

    "She lingers. It takes her a while to find a way to say whatever comes next."
    y 1a "Do you read much at home? You needn't pretend."
    mc "Less than I'd like."
    y 3a "That is a very honest answer. I have a book for people who say that."
    "She takes a paperback from her bag. It has a black cover and a cracked spine, and she holds it carefully, like something that might bruise."
    y 2a "It's about a house with one more window inside than outside."
    "A window. I look across at Sayori, who is trying to balance a pencil on her nose, and then back."
    y 1u "You may borrow it when I've finished. I've been on the last page for a while."
    "She laughs, short and embarrassed, and covers her mouth. I think she doesn't notice that she's smiling at me."

    "The room has gone quiet around us. Natsuki is back in her chair, Sayori has given up on the pencil."
    "At the whiteboard, Monika is watching the clock, then us, then the clock again."
    "Maybe she's counting something. I couldn't say what."
    "She sets the marker down and comes over, taking her time, and she pauses at the end of our desk with her head tilted."
    show monika 1a zorder 2 at t11
    "Her smile is warm, and it's a smile I recognise. I just can't remember where from."
    m "Sorry to interrupt. I like to check in with new members now and then."
    m 2b "How are you finding the club?"

    menu:
        "Everything feels fine.":
            $ ignored += 1
            m 1k "I'm really glad."
            "Her shoulders drop, as if she's been holding them up all day."
        "Mention the little oddities.":
            $ noticed += 1
            $ attend("monika", 2)
            "I hesitate. It sounds ridiculous out loud, and I'm not sure why I'm telling her."
            m 1d "Oddities?"
            "She lets me get as far as the word 'whiteboard'. Her eyes sharpen, then soften at once."
            m 1b "You're probably just tired. Tell me if it happens again, okay?"
            m 2a "Me. Not the others."
        "Ask if she's noticed anything strange.":
            $ noticed += 1
            $ attend("monika", 1)
            "Monika is quiet for one second too long. Her smile doesn't move, but it stops reaching her eyes."
            m 1a "Only that you're more observant than I expected."
        "Change the subject.":
            "I ask about the festival instead. Her face brightens, relief hidden in it."
            m 1a "Sure. We can talk about anything you like."

    call d1_cleanup

    scene bg club_day
    with wipeleft_scene
    stop music fadeout 2.0
    "The light turns orange. Chairs scrape, bags zip, and Natsuki says goodbye to nobody in particular on her way out."
    "I'm still gathering my things when I realise Sayori is waiting by the door, pretending she isn't."
    show sayori 1a zorder 2 at t11
    "She's chewing the end of her sleeve. When she sees me look, she lets it go and puts her hands behind her back."
    play music t2
    s "Walk home with me?"
    "She asks it lightly, but her eyes stay on me a little too long."

    menu:
        "Of course.":
            $ attend("sayori", 2)
            "Her whole face lifts, slowly, like a curtain."
            s 4r "Yes. No take-backs."
        "Should we ask the others?":
            "Her smile doesn't change, but something behind it does."
            s 1g "Oh. Sure..."
            s 1a "I mean, sure. The more the merrier."
            "She doesn't ask them. Neither do I."
        "I can't today.":
            s 1k "That's okay."
            "She smiles. It stays there a moment too long."
            s 1d "That's okay."
            call flicker
            s 1a "Tomorrow, then?"
        "Only if you can keep up.":
            $ attend("sayori", 1)
            s 4p "Careful. I'm very fast when there are snacks involved."

    scene bg residential_day
    with wipeleft_scene
    show sayori 1a zorder 2 at t11
    "At the corner she stops, the way she always does."
    scene cg_sayori_corner
    with dissolve_cg
    "She turns to me with her hands folded in front of her, light behind her hair, looking relaxed and a little far away."
    s 1x "Today was nice. It felt like the first one."
    mc "The first what?"
    "Her smile wavers, just barely."
    s 1l "Tuesday, silly."
    s 1a "See you yesterday."
    scene bg residential_day
    with dissolve_cg
    "She's halfway down the street before I hear it."

    stop music fadeout 3.0
    scene black with dissolve_cg
    return
