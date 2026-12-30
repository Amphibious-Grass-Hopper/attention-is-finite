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

    scene bg club_day
    with wipeleft_scene
    show monika 1a zorder 2 at t11
    m 2b "Before we pack up, a quick exercise. Nothing to hand in. I'll say a line, and you finish it out loud."
    m 1a "Don't overthink it. Just say the first thing that feels right."
    "She says it as a warm-up, but I notice she's watching each of us as we think."
    hide monika
    call afr_class_exercise(1)
    show monika 1a zorder 2 at t11
    m 2b "Lovely. Now, a little homework. A short poem for tomorrow, whatever you like."
    "She holds out a sheet of paper. I'm not sure what kind of poem I'd write, or who I'd be writing it for."
    hide monika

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

    $ walked_home = True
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
            mc "Sorry, I can't today."
            $ walked_home = False
            $ neglect["sayori"] += 1
            s 1k "That's okay."
            "She smiles. It stays there a moment too long."
            s 1d "That's okay."
            call flicker
            s 1a "Tomorrow, then?"
            mc "Tomorrow."
            "She nods and slips out first. I wait a minute so it doesn't look like I'm following her, then pick up my bag."
        "Only if you can keep up.":
            mc "Only if you can keep up."
            $ attend("sayori", 1)
            s 4p "Careful. I'm very fast when there are snacks involved."

    if walked_home:
        call d1_walk_together
    else:
        call d1_walk_alone
    call d1_home
    return

label d1_walk_together:
    scene bg residential_day
    with wipeleft_scene
    show sayori 1a zorder 2 at t11
    "We take the long way, past the shuttered florist and the bus stop with the broken bench."
    "The blank wrapper is still in my pocket. At the corner I take it out. For a second I think there's writing on the inside. There isn't. I put it back before she can ask."
    "Sayori hums half a tune and loses it, then finds it again, then loses it. I don't say anything. It's nice not to say anything."
    "At the corner she stops, the way she always does."
    scene cg_sayori_corner
    show sayori 1a zorder 2 at t11
    with dissolve_cg
    "She turns to me with her hands folded in front of her, light behind her hair, looking relaxed and a little far away."
    s 1x "Today was nice. It felt like the first one."
    mc "The first what?"
    "Her smile wavers, just barely."
    s 1l "Tuesday, silly."
    s 1a "See you yesterday."
    scene bg residential_day
    with dissolve_cg
    "She's halfway down the street before the words reach me."
    scene bg sayori_house_out
    with wipeleft_scene
    "Her house is next to mine, close enough that our gutters nearly touch. I watch her cross the little front garden."
    show sayori 1a zorder 2 at t11
    "She fishes for her key, drops it, picks it up, and drops it again. I almost go over to help."
    s 4r "I'm okay! Go in, go in. Your dinner's getting cold."
    mc "You can't know that."
    s 1b "I always know that."
    hide sayori
    "The door closes behind her. A light comes on upstairs a few seconds later."
    return

label d1_walk_alone:
    scene bg residential_day
    with wipeleft_scene
    "The street is quiet without her. I realise I've been listening for the sound of her humming, even though she isn't here."
    "The blank wrapper is still in my pocket. I take it out at the corner. For a second I think there's writing on the inside. There isn't. I put it back anyway."
    "I try to remember why I said no. I had a reason, I think. It was probably small."
    "The corner comes up. I walk past it quickly, like it's something I shouldn't stare at."
    scene bg sayori_house_out
    with wipeleft_scene
    "Her house is next to mine. I'm halfway across the front garden when I notice the porch light is already on."
    show sayori 1a zorder 2 at t11
    "Sayori is standing at her gate. Not at the door. At the gate, one hand on the latch, as if she'd been there a while."
    mc "How did you get here before me?"
    s 1l "I walked."
    mc "I left after you."
    s 1x "Yes. I know."
    "She says it like it's the most ordinary thing in the world. I look back down the street. There's nobody on it."
    s 1a "See you yesterday."
    hide sayori
    "She goes inside before I can ask what she means. The latch clicks, and then clicks again, a second after the first."
    return

label d1_home:
    stop music fadeout 3.0
    scene bg kitchen
    with wipeleft_scene
    "The house is dim when I get in. There's a note on the fridge, held up by a magnet shaped like a lemon."
    "Working late, plate in the oven. Be good. There's no name on it, only a heart."
    "I think that's Mum's handwriting. I look at it for longer than I mean to."
    "Dinner is lukewarm and a bit dry, but it's something to do with my hands. The clock on the stove says 7:12."
    "I wash the plate and set it on the rack. When I look up, the clock still says 7:12."
    "I wait. A minute passes, I'm fairly sure, and then the numbers change to 7:13, like nothing happened."
    scene bg bedroom
    with wipeleft_scene
    "My room is the way I left it. Bed made, bag dumped by the desk, curtains open."
    "From the window I can see straight into Sayori's room, across the gap between our houses. Her lamp is on."
    "She's sitting at her desk with her back to me, writing. Or maybe not writing. Her hand isn't moving."
    "I tell myself I shouldn't be watching. I keep watching anyway."
    "She stops, and after a moment she turns her head. Not toward the window, just toward the room, like someone listening for a noise."
    "Then her lamp goes out. Mine stays on. I'm not sure why that feels like a decision."
    "I sit at the desk instead, with my shoes still on, and take out the sheet of paper Monika gave me. The poem for tomorrow."
    call afr_poem_game(1)
    scene bg bedroom
    with dissolve_scene_full
    "I lie down without bothering with the light. I can still see the page behind my eyes."
    "My eyes close before I get as far as reading it back."
    scene black
    with dissolve_cg
    $ renpy.pause(1.0)
    return
