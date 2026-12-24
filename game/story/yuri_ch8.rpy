# Yuri route, Chapter 8: The Overfull Day

default y8_listened = 0
default y8_pushed = 0

label yuri_ch8:
    scene bg corridor
    with dissolve_scene_full
    play music t8
    "The festival rehearsal is in the main hall, and the main hall is full. Every club in the school is there, with their banners and their drums and their laminated schedules, and all of them seem to be talking at once."
    "The noise is a solid thing. It presses on my ears and rolls along the floor, and every few seconds somebody shrieks, or a door slams, or a chair goes over. I lose Yuri almost at once."
    "I find her by the stage steps, with her back to the wall. She's holding her script with both hands, and she isn't looking at it. Her eyes are fixed on the middle distance, a little too wide."
    if nb_yuri_neighbour:
        "I think of the woman next door, who keeps asking her in for tea. I don't say it. Yuri doesn't know she's being watched, and this hall is not the place to tell her."
    show yuri 1u zorder 2 at t11
    "She's standing very straight, and very still. Her lips are moving, I think, counting something. Her knuckles are white."
    mc "Yuri?"
    "She doesn't answer. She hasn't heard. I put a hand lightly on her arm, and she flinches so hard that her script goes flying, pages fanning across the floor."
    y 1u "Sorry. Sorry, sorry. I'm fine. I'm fine, I just... there are a lot of people. It's fine."
    "She tries to bend down, to gather the pages, and her hands are shaking so badly that she can't pick them up."
    menu:
        "Gather the pages. Offer to go somewhere quiet.":
            mc "Leave those. Let's go somewhere quiet. I'll get them."
            $ y8_listened += 2
            $ attend("yuri", 2)
            y 1u "I don't want to be a trouble."
            mc "You're not. Come on."
            "I scoop up the script and put a hand, not on her arm, but near it, open, like an offer. She looks at it. After a moment she takes hold of my sleeve instead."
        "Tell her to take a deep breath.":
            mc "Okay, deep breath. In through your nose. You're fine."
            $ y8_pushed += 1
            y 1u "I know. I know I'm fine. I'm doing it. I'm sorry."
            "She tries. She does it perfectly, like a diagram, and her eyes are still wild. I can tell I've given her one more thing to get right."
        "Tell her it's just noise, and she'll be okay in a minute.":
            mc "It's just noise. You'll be okay in a minute."
            $ y8_pushed += 2
            y 2a "Yes. Of course. Just noise."
            "She nods, politely. She goes grey around the mouth. I realise I've just told her that her fear is smaller than it feels."

    scene bg corridor
    with wipeleft_scene
    "There's a back stairwell that nobody uses, behind the gym, with a window on each landing. We go down it one step at a time. The noise thins out behind us, then dulls, then drops to a murmur, and then it's only the sound of our shoes on concrete."
    "We sit on the bottom step. The light's grey and soft. There's a smell of floor wax and rain."
    show yuri 1u zorder 2 at t11
    "For a long time she doesn't say anything. She's got her knees drawn up and her arms wrapped around them, and her chin's resting on top. Her breathing is shallow and quick. It slows, bit by bit, until it's almost normal."
    y 1u "It does that. Sometimes. If there's too much. It's like all the sounds get louder at once, and I can't pick one to listen to, and then I can't hear any of them."
    y 2a "It's not anything. It doesn't mean anything's wrong. It's just my head."
    menu:
        "It sounds exhausting.":
            mc "That sounds exhausting."
            $ y8_listened += 1
            $ attend("yuri", 1)
            y 1u "It is. Nobody's ever said that. They usually say 'oh, you'll get used to it.'"
            y 4a "Thank you. For not saying that."
        "Ask what helps.":
            mc "What helps? When it happens?"
            $ y8_listened += 2
            $ attend("yuri", 2)
            y 3a "Quiet. And a surface to look at. And someone not asking me to say how I feel. It's... you're doing all three."
            "She almost laughs. It's a tired, surprised sound."
        "Suggest she skips the rehearsal. Tell her it's no big deal.":
            mc "You could skip the rehearsal. It's no big deal."
            $ y8_pushed += 1
            y 1u "I can't. I said I'd do it. If I skip it, then I'm a person who skips things."
            "She says it so seriously that I understand how long she's been carrying that sentence."

    "Somewhere above us, a door opens and closes. The roar of the hall rises, and falls, like a tide. She flinches, and I make myself not react."
    y 1u "Can I... would it be all right if I sat here a bit longer? I don't have to talk."
    mc "Take as long as you want. I'll stay."
    "I don't say anything else. I sit next to her, with a careful gap, and look at the strip of grey sky in the window. After a while her head tilts, very slightly, towards my shoulder, and stops an inch away."
    "I stay exactly where I am. I think it might be the bravest thing I've ever done."
    if y8_listened >= 4:
        "By the time she lifts her head, the light's gone gold. She's stopped shaking. She looks younger, and a little embarrassed, and entirely like herself."
        y 4a "I think I can go back now. If you'll walk in with me."
        mc "Of course."
        "She smiles, a crooked small smile that I haven't seen before. It's not shy. It's something closer to trust."
    elif y8_pushed >= 2:
        "By the time she lifts her head, she's already composed her face. It's perfect, and polite, and entirely closed."
        y 1a "I'm fine now. Thank you. I'm sorry I wasted your time."
        "I want to say she hasn't. But I can hear it, the way my earlier words have built a little wall around her, and she's on the other side of it, smiling politely."
    else:
        "By the time she lifts her head, the light's gone soft. She looks tired, but steadier."
        y 1a "Thank you. I think I'm okay."
        "It isn't quite a smile. It's a start."

    call persp_yuri_ch8
    scene bg corridor
    with dissolve_scene_full
    show yuri 1a zorder 2 at t11
    "Before we go back in, she stops at the top of the stairs. She doesn't look at me. She's looking at the door."
    y 1u "Do you think it would be wrong to tell someone? About the days that are like this?"
    menu:
        "I think telling someone would help.":
            mc "I think it'd help. A friend. Your mum. A doctor, maybe. Someone who can look after you properly."
            $ y8_listened += 1
            $ aware += 1
            y 2a "I don't know if I'm brave enough. But... I think I might want to be."
            mc "I'll come with you, if you ask."
            "She nods, once, as though writing it down."
        "I think you're stronger than you think.":
            mc "I think you're stronger than you think."
            $ y8_pushed += 1
            y 1a "That's kind. Thank you."
            "It's a nice sentence. It doesn't land anywhere. She says thank you the way you'd thank a stranger for holding a door."
        "Say you're always here to listen.":
            mc "You can always tell me. Any time. I won't think it's silly."
            $ y8_listened += 1
            $ attend("yuri", 1)
            y 4a "That's... I think I can hold onto that."

    scene bg corridor
    with wipeleft_scene
    "We go back in. The hall's as loud as ever, but it's just a hall now. She finds a seat near the aisle, close to the door. She takes out a pencil, and I notice that her hands are steady."
    stop music fadeout 3.0
    return

label persp_yuri_ch8:
    call persp_in("yuri")
    scene bg corridor
    with Dissolve(0.5)
    play music t6
    "There's a sound like a tide in my ears, and I can't find the edge of it. There's a hand on the step beside mine, and it's very still. That's the one thing I can hold onto."
    "I don't know why he stayed. People usually can't. They need me to be fine, in a few minutes, and when I'm not, they find something else to do with their faces."
    if y8_listened > y8_pushed:
        "He isn't doing anything with his face. He's looking at the window."
    else:
        "He tried to help, and I could hear that he was trying. I don't blame him. He's gone quiet now, and he's looking at the window, and I'm grateful for that part."
    "I think there's a word for what it is, to be kept company without being managed. I've read it in books. I've never had it said to me. I think the word is 'safe'. But I don't trust it yet. It might get taken back."
    "So I count his breaths instead. In. Out. In. I don't count them to keep a tally. I count them because it's the only quiet sound in the building, and I'd like to keep it."
    call persp_back
    return
