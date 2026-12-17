# Act 1, Day 0 - "Morning" (shared)

label act1_day0:
    scene bg residential_day
    with dissolve_scene_full
    play music t2

    "Every school morning follows the same order. Alarm, snooze, alarm, regret."
    "Then I go next door and find out whether Sayori is up."
    "She never is."

    "Today, though, the front door is already open and a pan is clattering somewhere inside."
    show sayori 4r zorder 2 at t11
    s "[player]! Don't come in! I'm making breakfast and it's going great!"
    "Something on the stove hisses. She yelps."
    s 1g "It's going okay! It's going! ...Is toast supposed to be that colour?"
    mc "Which colour is that?"
    s 1b "Sort of the colour of a roof."

    menu:
        "Take over the toast.":
            $ attend("sayori", 1)
            "I turn off the grill and open a window. She stands very straight, hands behind her back, like a kid who knows she's been caught."
            s 1l "I wanted to do something nice. I'm better at the thinking part than the doing part."
            mc "The thinking part's the nice bit."
            s 4r "See, that's why you're my best friend."
        "Tell her it's the thought that counts.":
            mc "It's the effort that matters."
            s 4a "Right? That's what I said to the smoke alarm."
        "Ask what the occasion is.":
            $ attend("sayori", 1)
            mc "Why breakfast?"
            s 1x "Hm. I just wanted to start the day with something good in it."

    "We scrape the roof-coloured toast into the bin and she decides jam fixes everything."
    "It nearly does. It gets all over her sleeve. She licks the sleeve."
    s 4p "Strawberry! My favourite! Also my second favourite and my third."
    mc "What's the fourth?"
    s 4a "Cake, but I don't want to hurt the jam's feelings."

    "She has a bag of sweets in her blazer pocket. She always does."
    "Every few steps she pulls one out, unwraps it, and offers me the other half of what she's already bitten."
    show sayori 1a zorder 2 at t11
    scene bg residential_day
    with wipeleft_scene
    show sayori 1a zorder 2 at t11
    s "Okay, okay, don't laugh. I tied my laces myself today."
    mc "They're different colours."
    s 1b "...They're both laces."
    mc "One's blue and one's brown."
    s 4p "Then I'm balanced!"
    "She takes two steps, catches a toe on the pavement and pitches forward."
    "I get a hand under her elbow in time. Her bag swings round and thumps me in the ribs."
    s 4r "Rescue! You're so fast! Ow, my knee. No, it's fine. Ow."
    menu:
        "Check she's all right.":
            $ attend("sayori", 2)
            mc "Let me see."
            "It's a small graze. She shrugs it off and talks about clouds."
            s 1x "You're always checking. I don't think anyone else does that."
        "Tease her gently.":
            $ attend("sayori", 1)
            mc "That's the third time this week."
            s 4p "It's a streak! I'm going for a record."
        "Ask if she slept okay.":
            $ attend("sayori", 2)
            $ noticed += 1
            mc "Did you sleep properly last night?"
            s 1g "Oh. You noticed the bags."
            s 1a "I slept a lot. It just doesn't always, you know. Count."
            "She says it brightly, then holds the grin a beat too long."

    "We walk the rest of the road without talking much."
    "She hums, loses the tune, starts again. A few streets from the school she goes quiet."
    show sayori 1k zorder 2 at t11
    s "[player]? Do you ever feel like the sky's a bit heavy? Like it's sitting on your head, but kindly?"
    mc "Sometimes."
    s 1x "Mine's been like that a bit. It's nothing. It's weather."
    "She looks up at the rooftops, and for that moment she looks older and tired."

    menu:
        "Tell her you're here if it gets heavier.":
            $ attend("sayori", 3)
            mc "If the weather gets bad, tell me. I'll carry an umbrella."
            s 1h "An umbrella. For both of us?"
            mc "It's a big umbrella."
            s 4r "I knew I picked a good one."
        "Say it'll pass.":
            $ attend("sayori", 1)
            mc "It always clears up."
            s 1a "Yeah. It does, doesn't it."
        "Change the subject with a joke.":
            mc "Is the sky wearing laces too?"
            s 4p "Ha! Odd ones!"
            "She laughs. It's real, mostly."

    scene bg corridor
    with wipeleft_scene
    "At the gate she remembers she's meant to be at the literature club early."
    s 1b "I'm supposed to help Monika set up! I'm late! I'm always late! Why didn't you say?"
    mc "I did. Twice."
    s 1l "Oh. You did."
    "She sprints for the doors, leaving a trail of wrappers. A single one lands in my hand."
    "It's blank. No brand, no ingredients."
    "I put it in my pocket anyway."

    stop music fadeout 2.0
    return
