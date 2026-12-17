# Day 1 visits (optional, chosen from the hub)

label d1_natsuki:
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
            mc "Sure. I'll sit with you."
            $ attend("natsuki", 2)
            n 1l "Fine. But you turn the pages when I say."
            "We get through half a chapter. At the good parts she leans closer and pretends she isn't."
        "Just for a minute.":
            mc "Just for a minute, if that's okay."
            $ attend("natsuki", 1)
            "I perch on the edge. She gives me a sidelong look, and her lips press together."
            n 5g "A minute. Wow. I'm honoured."
        "Maybe later.":
            mc "Maybe later, if that's okay."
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

    return

label d1_yuri:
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
            mc "I think I've felt something like that too."
            $ attend("yuri", 2)
            $ noticed += 1
            y 3f "You have?"
            "Her whole face opens for a second, then she pulls it back behind her hair."
            y 1s "Then please don't describe it yet. I'd like to find the words together."
        "Ask why she's telling you.":
            mc "Why are you telling me?"
            $ attend("yuri", 1)
            y 2v "Because... you were looking, when I noticed it."
            "She says it as if it's a confession."
        "Stay quiet and listen.":
            $ attend("yuri", 2)
            "I hold the cup and wait. After a while her shoulders come down by half an inch."
            y 1s "...Thank you. Most people fill the space."
        "Talk about the tea instead.":
            mc "This tea is lovely. What blend is it?"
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

    return

label d1_monika:
    scene bg club_day
    with wipeleft_scene
    "At the whiteboard, Monika has stopped pretending to write. She's watching the clock, then the room, then the clock again."
    "Maybe she's counting something. I couldn't say what. I carry my cup across the floor, and I'm not sure she's noticed me until she turns."
    show monika 1a zorder 2 at t11
    "Her smile is warm, and it's a smile I recognise. I just can't remember where from."
    m "Oh, hi. You caught me daydreaming. I like to check in with new members now and then."
    m 2b "How are you finding the club?"

    menu:
        "Everything feels fine.":
            mc "Honestly? Everything feels fine."
            $ ignored += 1
            m 1k "I'm really glad."
            "Her shoulders drop, as if she's been holding them up all day."
        "Mention the little oddities.":
            mc "Some small things have felt... off."
            $ noticed += 1
            $ attend("monika", 2)
            "I hesitate. It sounds ridiculous out loud, and I'm not sure why I'm telling her."
            m 1d "Oddities?"
            "She lets me get as far as the word 'whiteboard'. Her eyes sharpen, then soften at once."
            m 1b "You're probably just tired. Tell me if it happens again, okay?"
            m 2a "Me. Not the others."
        "Ask if she's noticed anything strange.":
            mc "Have you noticed anything strange lately?"
            $ noticed += 1
            $ attend("monika", 1)
            "Monika is quiet for one second too long. Her smile doesn't move, but it stops reaching her eyes."
            m 1a "Only that you're more observant than I expected."
        "Change the subject.":
            mc "Anyway, how's the festival planning going?"
            "Her face brightens, relief hidden in it."
            m 1a "Sure. We can talk about anything you like."

    return

label d1_sayori:
    scene bg club_day
    with wipeleft_scene
    "Sayori's head is resting on her folded arm, her pencil still moving across the margin of her notebook, slower and slower."
    "I can't tell if she's drawing or just keeping her hand busy. I pull my chair around beside hers, and the legs scrape loudly."
    show sayori 1a zorder 2 at t11
    "She jerks upright, blinks at me, and the sleepy smile spreads over her face before she's fully awake."
    s "Oh. You came over. I was only resting my eyes."
    mc "You were drooling a bit."
    s 1l "That's just my brain leaking. It's fine, I've got a lot of it."
    "She turns the notebook toward me. In the margin, five little stick figures stand in a row, holding hands."
    s 1a "I'm drawing everyone. See? That's you. I gave you the tall hair."
    mc "That's not my hair."
    s 1b "It's the way I remember it."
    "I count the figures again. There are five, but I've only been counting four others in the room, plus me. Or is it five? I lose my place and start again."
    menu:
        "Ask who the fifth figure is.":
            $ noticed += 1
            $ attend("sayori", 1)
            mc "Who's the one on the end?"
            "Her pencil hovers. Her eyes go unfocused for a second, as if she's looking down a long corridor."
            s 1g "I... don't know. I just kept drawing."
            s 1a "Maybe she's a friend I haven't met yet."
        "Tell her it's a good drawing.":
            $ attend("sayori", 2)
            mc "I like it. You've got everyone's smile right."
            "Pink spreads up her neck. She tugs her sleeve over her knuckles."
            s 4a "You're just being nice. ...Thanks, though."
        "Offer to draw her something back.":
            mc "Here. I'll draw you one back."
            $ attend("sayori", 2)
            "I take the pencil and draw something lopsided. It's meant to be a cloud. She studies it very seriously."
            s 4r "That's the worst cloud I've ever seen. Can I keep it?"
    "She tucks the notebook against her chest, and for a second she looks completely content."
    return
