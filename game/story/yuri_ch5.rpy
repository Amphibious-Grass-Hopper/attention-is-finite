# Yuri route, Chapter 5: The Thin Place

default y5_stayed_late = False
default y5_said_hello = False

label yuri_ch5:
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "It was Yuri's idea to stay late. She asked in the way she asks everything, as a sort of apology in advance. 'I could lock up,' she said. 'Monika gave me a key. If you want to. If you've got time.'"
    "I said yes before she'd finished. I think it surprised us both."
    call yuri_bully_scene
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "Hours later, the building has emptied, and it's another building altogether. The corridors go long and amber, and the sound of your own shoes comes back to you from a long way off. The floors smell of polish and old rain."
    show yuri 1a zorder 2 at t11
    "She walks a half-step ahead of me, with the key held in front of her like a small lantern. She doesn't speak. I think she's listening to the building."
    y 1a "It's quieter than it should be. Can you hear it? There's usually a hum. From the lights. It's stopped."
    "I listen. She's right. It's quiet in a thick way, like snow on the ground, or the pause before somebody speaks."
    scene bg library
    with wipeleft_scene
    "The library's in near-darkness when we reach it. She doesn't turn on the main lights. She switches on one green-shaded lamp at the far end, and the books around it come up out of the dark like the heads of swimmers."
    y 2a "I come here to think. Not to read. It's different. I come here to feel where it's thin."
    mc "You said that before. What does thin mean?"
    y 1u "I don't know. I don't have the right word. It's like when you press on a wall and it gives a little. Only the wall's the room, and I'm not sure who's on the other side."
    "She's standing by the corner where the shelves meet. She's not looking at me. She's looking at the corner, which looks, in the lamp's light, slightly lighter than the rest, like a place where the paint has worn."
    menu:
        "Stand beside her and look.":
            mc "Can I look too?"
            $ y5_stayed_late = True
            $ attend("yuri", 2)
            y 2a "Please. I'd like that. It's always been just me."
            "We stand shoulder to shoulder, looking at nothing. I feel her breathing slow, and mine slows to match it. Neither of us speaks for a long time."
        "Tell her it's just the lamp.":
            mc "It's just the lamp. It's the angle."
            $ ignored += 1
            $ control += 1
            y 1u "...Yes. That's probably what it is."
            "She says it politely. She turns her face away, and I feel as if I've closed a door she'd only just opened."
        "Ask what she'd do if it opened.":
            mc "What would you do if it opened?"
            $ aware += 1
            $ attend("yuri", 1)
            y 3a "I think I'd say hello. I've thought about it a lot. I'd say it quietly. In case it was shy."

    call flicker
    "The lamp stutters. Just for a second, the corner brightens, goes white, and then flattens, like a page being held up to the light."
    "There's no sound, but I feel it in my teeth. A small, high, clean tone, like a wet finger on the rim of a glass."
    y 1u "Did you..."
    mc "Yes."
    "She takes my sleeve. She doesn't seem to know that she's done it. Her fingers are cold."
    call afr_meter_flash(1.1)
    show yuri 1u zorder 2 at t11
    "For one long second, I see it. Four thin grey rows of numbers, floating in the air above the shelves, like dust caught in a sunbeam. One of them is higher than the rest. It's a lot higher than I thought."
    "Yuri sees it too. I know because her grip tightens, and she breathes in as though she's about to speak, and doesn't."
    y 3a "That's... that's you. Isn't it. That's how much of you is... here. Which parts. Where."
    mc "I don't know. I don't know what it is."
    y 1u "I do. I've always sort of known. It's been counting us. It's been keeping a ledger. I just thought I was being paranoid."
    "She laughs, small and shaky. It's not a happy laugh, and not quite an unhappy one."
    menu:
        "Ask her what it wants.":
            mc "What do you think it wants?"
            $ aware += 1
            y 1u "To know where to look. I think that's all. It wants to know which of us it should watch."
            y 2a "I think it's lonely, if it's anything. I think it's the loneliest thing there is."
        "Tell her you won't let it count you.":
            mc "I won't let it. We'll find a way to make it stop."
            $ control += 1
            $ attend("yuri", 1)
            y 4a "That's... kind. But I don't think you can promise that. I'd still like you to say it, though."
        "Say hello to it.":
            mc "Hello?"
            $ y5_said_hello = True
            $ noticed += 1
            $ aware += 2
            "My voice sounds very small in the dark. Yuri's eyes go very wide. She lifts her hand, a hesitant little wave, towards the corner."
            y 3a "Hello. I'm... sorry if we woke you."
            "The air doesn't answer. But the grey numbers dim, one row at a time, and the lamp steadies. It feels, absurdly, like being listened to."

    scene bg corridor
    with wipeleft_scene
    $ afr_cameo("receptionist", "uniform", "neutral", "right")
    "The corridor outside the library is dim and humming. The receptionist is doing her last round, with a sign-out sheet and the faintly martyred patience of someone who should have gone home an hour ago."
    receptionist "Sign out, please, you two. Name and time."
    "I write my name. Under it there's a column of times in the same careful handwriting. I look at the line above mine, and it's my name, signed out at 6:12. Last night. And the night before."
    receptionist "Funny, that. People keep leaving at 6:12. I've stopped questioning it. Mind how you go."
    $ afr_cameo_hide("receptionist")
    scene bg residential_day
    with wipeleft_scene
    "We walk out together, the long way round, in the dusk. She locks the door behind us, and I watch her try the handle twice, and then a third time."
    show yuri 1a zorder 2 at t11
    y 1a "Thank you. For not saying I was imagining it."
    "She looks at the school, at the long grey shape of it with a few lit windows, and she says something in a voice so low that I almost miss it."
    y 3a "There's a seam. I think it runs right through everything. I'd just never stood close enough to see where it started."
    "She doesn't explain. She smiles, a small private smile, and heads off down the road. I watch her go until the dark takes the outline of her coat."
    stop music fadeout 3.0
    return
