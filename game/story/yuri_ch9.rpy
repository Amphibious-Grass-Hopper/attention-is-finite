# Yuri route, Chapter 9: What She Kept

default y9_accepted_gift = False
default y9_asked_about_drawer = False

label yuri_ch9:
    scene bg club_day
    with dissolve_scene_full
    play music t6
    call club_room_look(2, False)
    "Small things start going missing from my bag. They're never important. A bus ticket. A pen with the cap chewed. The wrapper from a mint I ate on the way to school."
    "I only notice because I'm a messy person, and it's a little strange to have a tidier bag than I started with."
    "On Thursday I find a folded note tucked into the zip pocket, in tiny, careful writing: 'I took the mint wrapper. I'm sorry. I'll explain if you want. Please don't be cross.'"
    "I read it twice. Then I go and find her."
    scene bg library
    with wipeleft_scene
    show yuri 1u zorder 2 at t11
    "She's at the back of the library, in the green lamplight, with her hands in her lap. She's clearly been waiting. She stands up when I come in, and then sits down again, and then stands, as though she isn't sure which she's allowed."
    y 1u "You read it. Oh. I knew you would. I'm so sorry. I wasn't going to... I mean, I shouldn't have..."
    mc "Yuri, it's fine. I'm not cross. I just want to know."
    "She breathes in. She walks to the little desk in the corner, and opens the bottom drawer, which I realise has a lock on it, with the key already in."
    y 2a "I wanted to show you. Before it got worse. Before it got... bigger than I could explain."
    "She pulls the drawer out, and I look inside."
    "It's a shoebox. It's lined with soft paper, and divided with cardboard into small compartments, and in each compartment there's something tiny. A bus ticket. The pen. The mint wrapper, smoothed flat. A pressed leaf I recognise from my coat."
    "Every item has a label, in the same minute handwriting. A date. A place. And, on every label, the word 'kept'."
    y 1u "I don't know why I do it. I started with the margins. I wrote them down. And then I wanted to keep the things from the days. In case the days went somewhere."
    y 3a "In case they were taken. I think that's what it is. I'm afraid of it being all taken back."
    menu:
        "Tell her it's okay. It's actually a bit sweet.":
            mc "It's okay. It's kind of sweet, honestly."
            $ y9_accepted_gift = True
            $ attend("yuri", 2)
            $ control += 1
            y 4a "You... you think so? I thought it was frightening. I thought it was the sort of thing people write warnings about."
            "She laughs, in a breathless, startled rush. I realise she's been dreading this conversation for days."
        "Tell her you don't want her taking things without asking.":
            mc "I don't mind that you keep things. But I'd like you to ask first."
            $ y9_asked_about_drawer = True
            $ attend("yuri", 1)
            $ aware += 1
            y 1u "Yes. Yes, of course. That's fair. I'll always ask. I promise."
            "She says it very seriously, like a vow. I can tell she'll keep it. I can also tell it hurts a little."
        "Ask what she's afraid will be taken.":
            mc "What do you think will be taken?"
            $ aware += 2
            y 3a "Us. I think. The days. I think the thing that watches... it has a way of making things smaller, and then smaller, until there's only one left."
            y 1u "I keep these so there's more of us. So we're not just a number."
            "It's a heartbreaking thing to say, said so softly."

    "She closes the drawer, very gently. She locks it. She holds the key out to me on the flat of her palm."
    y 2a "I want you to have this. So you know it's not a secret. So you can look whenever you want."
    "I look at the key. It's small, brass, and slightly warm from her hand. I don't know what to do. It's a kind thing, and a heavy one."
    menu:
        "Take the key.":
            mc "Okay. Thank you."
            $ attend("yuri", 2)
            $ control += 1
            "I close my hand around it. She breathes out, a long thin breath, like a person setting down a bag."
        "Gently give it back.":
            mc "Keep it. It's yours. I trust you."
            $ attend("yuri", 1)
            y 1a "Oh. Okay. That's... maybe better. I'm not sure I'd know what to do if you opened it."
            "She slides it into her pocket, and smiles a bit crookedly."
        "Ask her to promise she won't keep things she wasn't given.":
            mc "Would you promise me something? Only keep things I've given you."
            $ aware += 1
            y 1u "I... yes. I can try. I'll try very hard. It's hard to tell the difference, sometimes, between taking and keeping."
            "She says it in all honesty, and I believe her."
    hide yuri

    call afr_meter_flash(1.0)
    "For a split second, I see it on the lid of the shoebox. A tiny stamp of a number, grey and faint, in the corner. It's the same number as the one in the margin of her book. The same number as the one I saw on the shelf in the library."
    "It changes, as I watch. It goes up by one, as if somebody's ticked a box."

    call persp_monika_yuri9

    scene bg corridor
    with dissolve_scene_full
    "At the end of the day, I walk out of the school alone. I put my hand in my pocket and my fingers close on the key. I hadn't realised I'd taken it with me."
    "I stop at the gate and turn it over. On the bow, in letters so small I can barely read them, there's a line that wasn't there before."
    "It says: 'For when it's open.'"
    stop music fadeout 3.0
    return

label persp_monika_yuri9:
    call persp_in("monika")
    scene bg club_day
    with Dissolve(0.5)
    play music t9
    "I watched her put the shoebox in the drawer. I watched her lock it. I counted the labels. Forty-one. It's the same forty-one I've been counting for what feels like years."
    if y9_accepted_gift:
        "He told her it was kind of sweet. I watched her face open like a window. I couldn't have done that. I'd have said something clever and kept my distance."
    elif y9_asked_about_drawer:
        "He asked her about the drawer, and he asked it gently. I could see her deciding whether to trust the question."
    else:
        "He wasn't sure what to say about the box. I could see it. I know that kind of silence from the inside."
    "I want to tell her that it's not her fault. That she isn't a thief. That you can only keep what you can hold in your hands, and she's been holding what's left of a person so carefully."
    "I want to say that I know exactly how she feels."
    "I don't. I smile. I tell her it's a lovely idea, and that she should be proud of how organised it is."
    "She says thank you, in that small stiff voice. And I think of all the people I've told that to, and how they all turned out."
    "I'm not going to be the reason she loses him. I'm going to try very hard to be a friend instead. It's a thing I've read about in books."
    call persp_back
    return
