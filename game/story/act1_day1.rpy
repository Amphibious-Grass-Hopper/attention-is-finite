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

    call d1_story_game

    scene bg club_day
    with wipeleft_scene
    "After the warm-up the room loosens. People drift toward their own corners, and I'm left holding a cup of tea with no particular place to be."
    "I can feel the afternoon in front of me like a short, bright bridge. I only have time to cross part of it, and I'm not sure whose side I want to end up on."
    call club_hub(1, 3, "Who do I want to spend my free time with?")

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
            mc "Of course."
            $ attend("sayori", 2)
            "Her whole face lifts, slowly, like a curtain."
            s 4r "Yes. No take-backs."
        "Should we ask the others?":
            mc "Should we ask the others?"
            "Her smile doesn't change, but something behind it does."
            s 1g "Oh. Sure..."
            s 1a "I mean, sure. The more the merrier."
            "She doesn't ask them. Neither do I."
        "I can't today.":
            mc "I can't today."
            s 1k "That's okay."
            "She smiles. It stays there a moment too long."
            s 1d "That's okay."
            call flicker
            s 1a "Tomorrow, then?"
        "Only if you can keep up.":
            mc "Only if you can keep up."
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
