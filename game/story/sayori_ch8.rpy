# Sayori route, Chapter 8: The Quiet Weather

default ch8_listened = 0
default ch8_pushed = 0

label sayori_ch8:
    scene bg class_day
    with dissolve_scene_full
    play music t6
    "Monday, and her desk is empty. It's not that she's late. Sayori's never been late for anything in her life that didn't involve a bus or a bed. The empty chair is just sitting there, tucked in, being quiet."
    "I check my phone under the desk. Nothing since last night, when she sent a single picture of a cloud, and the word 'hi'."
    "I looked at that picture for a long time. It was a perfectly ordinary cloud. I couldn't tell you why it made my chest feel tight."
    if nb_sayori_told:
        "I think of the lamp in her window, and of Mrs Ishida looking for it. I didn't look last night. I should have."
    show natsuki 1c zorder 2 at t11
    "At break Natsuki walks over to my desk and stands there, arms folded, frowning at a spot just past my shoulder. It takes me a moment to understand she's come to ask me something."
    n 1c "Is she sick?"
    mc "I don't know. I think it's... a bad day."
    "Natsuki's frown flickers. She's quick and she's not stupid, and I watch her decide not to ask which kind."
    n 4b "Tell her the cupcakes are rubbish without her. Don't say it like that. Say it nicer."
    mc "Nicer how?"
    n 1l "I don't know! Just... nicer. You're good at that."
    "She goes pink, and goes, and leaves a small wrapped cupcake on my desk. The wrapper is perfectly folded. It's the one with the strawberry on."
    hide natsuki
    "I carry it in my bag all afternoon like something alive."
    call intro_maths
    $ afr_cameo("maths_teacher", "uniform", "serious", "right")
    "At the end of the last lesson [cn_maths_teacher] stops me at the door, with my homework in one hand and a blank sheet in the other. It's hers."
    maths_teacher "[player], a quiet word. Sayori's missed three lessons, and it isn't like her. I'm not cross. I just wanted somebody to tell her that her desk is there when she's ready."
    menu:
        "Tell him she's having a hard time.":
            mc "She's having a really hard time. I don't think she'd say so herself."
            $ afr_cameo("maths_teacher", "uniform", "happy", "right")
            maths_teacher "Thank you for telling me. If she wants someone to talk to, there's always the school counsellor, and my door's open too. Those aren't the same thing, and she can have both."
        "Say you'll pass it on.":
            mc "I'll tell her. Thank you."
            maths_teacher "That's all I ask."
    $ afr_cameo_hide("maths_teacher")

    scene bg residential_day
    with wipeleft_scene
    play music t7
    "I get to her house just after four. The sky has gone the colour of an old coin, with a bright seam low in the west, and the whole street smells of wet leaves."
    "Her mum answers the door with her coat still on and her car keys still in her hand. She drove up straight from work when Sayori stopped answering the phone. She looks tired in a way that's about more than today."
    $ afr_cameo("sayori_mum", "home", "sad", "right")
    "She keeps her voice low. 'It's one of her quiet days. She's been in bed since morning. I didn't want to push.'"
    "She says it like she's asking whether she did the right thing. I nod, and I hope I'm right, because I don't know."
    $ afr_cameo_hide("sayori_mum")

    scene bg sayori_room
    with dissolve_scene_full
    "The room is dim, with the curtains closed and one lamp on low. Sayori is lying on her side facing the wall, with the duvet pulled up to her ear. The shape of her under it is so small."
    "On the pillow beside her is the green notebook, shut. On the bedside table, a glass of water that hasn't been touched."
    show sayori 1l zorder 2 at t11
    "She turns her head when I come in. She doesn't sit up. Her face is blank in a way I've almost never seen, not sad exactly, just switched off, like a screen on standby."
    s 1l "Hi."
    "It's a tiny sound. I realise I've been holding my breath since the front door."
    mc "Hi."
    "I don't know what to do with my hands. I think about every film where somebody says the right thing, and I know I don't have it. I have a cupcake and a bad feeling."
    menu:
        "Say: I brought you something. No pressure.":
            mc "I brought you something. You don't have to eat it. It can just sit there."
            $ ch8_listened += 1
            $ attend("sayori", 1)
            "I put the cupcake on the bedside table, next to the water. She looks at it for a while, with that same blankness."
            s 1l "From Natsuki?"
            mc "She said it's rubbish without you. She wanted me to say it nicer."
            "Something in her face moves, very slightly, like a leaf on a still pond."
        "Say: Are you okay? What's wrong?":
            mc "What's wrong? Did something happen?"
            $ ch8_pushed += 1
            s 1h "Nothing happened. That's the stupid thing. Nothing at all."
            "She says it as though she's apologising, and I can feel, right away, that it was the wrong question. There isn't a reason I could fix. I asked for one anyway."
        "Say nothing. Just sit on the floor by the bed.":
            $ ch8_listened += 2
            $ attend("sayori", 2)
            "I lower myself onto the carpet by the bed, with my back against the side of it, and I stay there. I don't talk. I look at the lamp, and I breathe slowly, and let her hear it."
            "After a minute I hear the duvet shift. After another, there's a small hand on my shoulder, resting there as if checking I'm real."

    s 1h "I'm sorry. I know I'm being awful."
    s 1d "I'm not sad about anything. It's like... all the colour went out of the room and I can't find where it went. And I keep smiling anyway, at the wall, in case someone's watching."
    "She says it very flatly. The flatness is what frightens me, much more than tears would have."
    menu:
        "You're not awful. You're having a hard day.":
            mc "You're not awful. You're having a hard day. That's allowed."
            $ ch8_listened += 1
            $ attend("sayori", 1)
            s 1h "It feels like I'm the only one who has them."
            mc "You're not. I don't think anyone tells you that enough."
        "Try to cheer her up. Tell her a joke.":
            $ ch8_pushed += 1
            $ control += 1
            mc "Okay, so there's a bird outside that's trying to learn the doorbell..."
            "She laughs, a small automatic laugh, the kind you give a friend to be polite. It's gone before it lands, and her face closes again."
            "I stop mid-joke. I can feel I've asked her to do work she hasn't got the energy for."
        "Ask what would help right now. Anything.":
            mc "What would help? Anything. I mean it. Even if it's stupid."
            $ ch8_listened += 2
            $ attend("sayori", 2)
            s 1l "Can you stay? And not make me talk?"
            mc "Yes. Of course. I'll stay."
            "She closes her eyes, and the line of her shoulders drops half an inch."

    "We stay there as the light changes. The seam of gold in the west goes orange, then rose, then a deep tired blue. Neither of us moves to put another lamp on."
    "Somewhere downstairs her mum is moving quietly about the kitchen, a kettle, a cupboard, the careful clink of a spoon. I think she's listening for us. I think she's been listening for a long time."
    if ch8_listened >= 4:
        "Eventually Sayori sits up. She takes the cupcake and peels a strip of paper off one side, slowly, as though it's a very difficult puzzle. She eats a corner of it and says nothing."
        "It's not much. Her mum, when I pass her in the hall later, takes one look at my face and then at the plate, and has to turn away to the kettle."
    elif ch8_pushed >= 2:
        "Eventually she sits up and says she's tired, and I should probably go home. She says it politely. She says it like she doesn't want to be a trouble to me."
        "I want to tell her she isn't. I've only just worked out that I've spent the last twenty minutes asking her to be fine, which isn't the same thing."
    else:
        "Eventually she sits up, a little, and takes a sip of water without being asked. It's a small thing. Her mum, when I pass her in the hall later, glances at the glass and says, 'She hasn't done that all day.'"

    call persp_sayori_ch8
    scene bg sayori_room
    with dissolve_scene_full
    show sayori 1l zorder 2 at t11
    "Before I leave, Sayori catches my sleeve. Her grip is weak, but it holds."
    s 1h "Will it come back? The colour?"
    "I don't know. I'm not a doctor, or her mum, or anyone with an answer. I know I've never wanted so much to be."
    menu:
        "I don't know. But I'll be here while we find out.":
            mc "I don't know. But I'll be here while we find out."
            $ ch8_listened += 1
            $ attend("sayori", 2)
            s 1l "That's honest. Thank you for not saying it'll be fine."
            "She lets go of my sleeve, but slowly. Like she's testing the weight of the sentence first."
        "Yes. It always comes back.":
            mc "Yes. It always comes back."
            $ ch8_pushed += 1
            s 1a "...Okay."
            "She smiles, and it's the perfect smile, the exact one from the club. I realise I've just handed her a reason to hide again."
        "Suggest talking to her mum, or someone who can help.":
            mc "Would you want to tell your mum how it feels? Or a doctor? You don't have to do it alone."
            $ ch8_listened += 2
            $ aware += 1
            s 1d "I... maybe. I don't know how to start."
            mc "We could start with me telling her I'm worried. If you want. You'd be there."
            "She's quiet for a long time. Then she nods, once, small, and I let out a breath I didn't know I was holding."

    scene bg residential_day
    with dissolve_scene_full
    "Her mum catches me at the door. She doesn't say thank you. She just puts a hand on my arm, and leaves it there for a moment, as if to check I'm real too."
    "Outside, the evening has gone fully dark. The streetlights flicker on, one after another, down the whole length of the road."
    "There's a stillness over everything that doesn't feel like the loop. It feels like the real world, holding its breath for her."
    "For once, I don't count anything."
    stop music fadeout 3.0
    return

label persp_sayori_ch8:
    call persp_in("sayori")
    scene bg sayori_room
    with Dissolve(0.5)
    play music t6
    if ch8_listened > ch8_pushed:
        "He's sitting on the floor by my bed and not saying anything. I keep waiting for it to be awkward, and it isn't."
    else:
        "He's sitting on the floor by my bed. He tried to fix it for a while, and I could hear how much he wanted to, and now he's gone quiet. I keep waiting for it to be awkward, and it's a little bit awkward, and a little bit not."
    $ sc8 = sorted([attention["sayori"], attention["natsuki"], attention["yuri"], attention["monika"]], reverse=True)
    $ s8a = sc8[0]
    $ s8b = sc8[1]
    $ s8c = sc8[2]
    $ s8d = sc8[2] + 1
    "I can see the numbers if I look. They're pale grey, tucked in the corner of everything like dust. [s8a], and [s8b], and a [s8c] that keeps turning into a [s8d]."
    "I don't want to look. I look anyway. It's a bad habit. It's like pressing a bruise."
    "But right now, with him there, with his shoulder against the mattress and his breathing slow and even, the numbers go very quiet."
    "He isn't spending anything. He's just here. And I think that might be the only thing I've ever wanted, and I don't know how to say it without it becoming one more thing to count."
    "So I say, 'Can you stay?' and I let it be small."
    call persp_back
    return
