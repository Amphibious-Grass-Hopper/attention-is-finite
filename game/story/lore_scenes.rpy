# Scenes that carry the characters' backstories (see docs/lore/ for the creator's source texts).
# Content notes: bullying, parental death, self-harm (stated, never shown), abuse. The game's startup warning covers these.

default daichi_seen = False
default daichi_confronted = False
default y7_told_about_self = False

# ---------------------------------------------------------------
# Yuri route: the corridor. Daichi is charming to the MC and cruel to Yuri when he thinks nobody can see.
label yuri_bully_scene:
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "It's the end of the last lesson, and the corridor is loud with chairs and bags and people calling to each other. Yuri is waiting at the corner by the stairs with her book held against her chest. She's been waiting a while. She's pretending she hasn't."
    $ afr_cameo("student_outgoing", "uniform", "happy", "left")
    student_outgoing "Hey! Club boy! You promised to tell me what you actually do in there. Poems? Spells? I need details."
    mc "Mostly tea and arguing."
    $ afr_cameo("student_outgoing", "uniform", "laughing", "left")
    student_outgoing "Knew it! Honestly, I'm jealous. I'd join, but I'd ruin the vibe. I'm too loud for a room full of quiet."
    "He's easy to like. That's what I notice, standing there. He makes it look so effortless. A teacher passing by says his name, and he turns and grins at her, and she smiles back like she can't help it."
    "Somebody calls me from the end of the corridor. It's the maths teacher, wanting the worksheet I forgot. I say I'll be thirty seconds, and I go."
    $ afr_cameo_hide("student_outgoing")
    "It's more like a minute. When I come back round the corner, I stop."
    show yuri 1u zorder 2 at t21
    $ afr_cameo("student_outgoing", "uniform", "smile", "right")
    "Daichi is standing very close to Yuri, with his head tilted and his hands in his pockets. His voice is the same warm voice he used on me. It's light, and friendly, and pitched so only she can hear."
    student_outgoing "Aww, you're shaking. Is it because of me? Sorry. I keep forgetting. You get so nervous. It's honestly kind of sad to watch."
    student_outgoing "Nobody's going to sit with you at the festival, you know. Not even the club. They're just being nice because they feel sorry for you. Everyone can tell. You're a bit much, Yuri. You're creepy."
    $ afr_alt("yuri", "uniform", "sleeves")
    "Yuri doesn't answer. She's looking at the floor. Her hand has gone to her sleeve, and she's pulling the cuff down over her knuckles, over and over, the way you'd rub at a stain."
    student_outgoing "Oh no. Look. You dropped your book."
    "He knocks it out of her arms with the back of his hand. It hits the floor and skids. He puts his foot on it, lightly, almost gently, and then looks up, and sees me."
    $ afr_cameo("student_outgoing", "uniform", "surprised", "right")
    student_outgoing "Whoa! Careful, Yuri! You're so clumsy. Here, let me."
    "Everything about his face changes. In a second he's crouching, picking up the book and the loose pages, handing them back with a big, worried smile. If I hadn't seen it, I'd think he was the helpful one."
    "He leans in as he gives it to her. I don't think I'm meant to hear."
    student_outgoing "Say anything and I'll tell them you're making it up. Who'd believe you?"
    $ daichi_seen = True
    $ afr_alt_clear("yuri")
    menu:
        "Tell Daichi to leave her alone.":
            mc "Daichi. I saw that. Leave her alone."
            $ daichi_confronted = True
            $ aware += 1
            $ afr_cameo("student_outgoing", "uniform", "neutral", "right")
            student_outgoing "Saw what? I was helping her pick up her book."
            "He says it so reasonably, with such a hurt, puzzled little frown, that for a moment I almost doubt myself. Then he looks at Yuri, and I see his eyes go flat."
            student_outgoing "Honestly, man. You've known her a week. Wait till you get to know her. See you!"
            $ afr_cameo_hide("student_outgoing")
            "He walks off, waving to people on the stairs. Four people wave back."
            $ attend("yuri", 2)
            y 1u "You shouldn't have. He'll be worse tomorrow. He's always worse after."
            mc "Always?"
            y 3a "Since first year. It's all right. I'm used to it. I'm not, but... you say that, don't you. That you're used to it."
        "Say nothing to him. Help Yuri with her book.":
            mc "Here. Let me help."
            $ attend("yuri", 2)
            $ afr_cameo("student_outgoing", "uniform", "happy", "right")
            student_outgoing "See? Team effort! Right, I'm off. Bye, Yuri! Eat something!"
            $ afr_cameo_hide("student_outgoing")
            "He walks away, calling to people, and every one of them calls back. Yuri's still crouched on the floor, collecting a page that's got a footprint on it. She hasn't looked up."
            y 3a "Thank you. I'm sorry you had to see that. I wasn't going to say."
            mc "You don't have to apologise."
            y 1u "I always do. It's a habit. I think I'm sorry I exist, mostly."
        "Walk her away from there. Don't confront him.":
            mc "Let's go. The library's open."
            $ attend("yuri", 1)
            $ afr_cameo_hide("student_outgoing")
            "I put myself between them and walk her down the stairs, and neither of us says anything until we're outside."
            y 3a "Thank you. I didn't want a scene. Scenes make it worse."
            "She holds the book so tightly that the cover bends."

    "I think she's about to say something, and then decides against it. Then she says it anyway."
    y 1u "It's every day. It isn't always him. There are others. Whispers. Notes in my bag. Somebody bumps my arm on the stairs. They say my name in a sweet voice, like it's a joke. Weird. Creepy. Too intense."
    y 3a "I've tried being less. I really have. It doesn't matter how small I make myself. They find the thing that's left."
    mc "Have you told anyone? A teacher?"
    y 1u "They'd say it's a misunderstanding. He's charming. He's on the debate team. I'm the girl who hides in the library."
    "She tries to smile at me, and it comes out crooked."
    y 4a "It's easier when I'm with the club. It's the only place where being odd doesn't feel like a crime."
    $ afr_cameo_hide("student_outgoing")
    hide yuri
    return

# ---------------------------------------------------------------
# Yuri route chapter 7: her house. Her father, her mother, the bullying, and that she hurts herself.
# Stated plainly and with feeling. Nothing is shown.
label yuri_father_scene:
    scene bg yuri_bedroom
    with dissolve_scene_full
    show yuri 1u zorder 2 at t11
    $ afr_alt("yuri", "casual", "book")
    "The rain's eased off. She stands up, and goes to the foot of the bed, and kneels, and pulls out a flat cloth parcel from underneath it. It's wrapped three times and tied. She carries it back to me in both hands, the way you'd carry something that might spill."
    $ afr_alt_clear("yuri")
    y 3a "This is the other thing. I've never shown anyone. I don't think you'll find it very interesting. I just want you to see it."
    "She unties it. Inside there's a thin, soft-cornered book with a cloth cover, and a handful of photographs with the colour fading out of them. In the top one a small boy is laughing at the camera, with a gap where his front teeth should be."
    y 1u "That's my dad. When he was seven. He's got a ridiculous haircut. He said his mum cut it with a bowl."
    y 3a "He died when I was eleven. He worked on a building site, and a load came loose from a crane. They said it was quick. I think they say that to everybody."
    "She says it very quietly, and very steadily. She's looking at the photograph, not me."
    y 1u "He wrote me stories. This is the book. He made me the explorer in all of them. I walked across deserts and I swam under cities. I wasn't scared of anything, and there was always a way home."
    y 3a "I keep it with me. I carry it in my bag when I'm... when it's very hard. I'd protect it with my life. I know how that sounds. It's the only thing I've got that's still him."
    menu:
        "Ask if you can see the first page.":
            mc "Would you read me the first page? If you want to."
            $ attend("yuri", 2)
            "She opens it very carefully. She reads, and her voice isn't the shy one. It's slower, warmer, almost like she's borrowing his. 'Once upon a time, there was a girl who was never lost, because she always knew where the books were.'"
            show yuri 4a zorder 2 at t11
            $ afr_alt("yuri", "casual", "tears")
            "When she stops, she's crying without any fuss, tears just running down, and she doesn't wipe them."
            $ afr_alt_clear("yuri")
        "Tell her you're so sorry.":
            mc "Yuri. I'm so sorry. That's... I'm so sorry."
            $ attend("yuri", 1)
            y 4a "Thank you. People usually say it was a long time ago. It was. It doesn't feel like it was."
        "Just sit closer.":
            $ attend("yuri", 2)
            "I shift along the bed until my shoulder's against hers. She breathes out, and leans, just slightly, and the whole of her weight is a very small thing."
    y 3a "Mum took a job in another city after that. It paid more. It paid for this flat, and the books, and the heating. I understand. She's not being neglectful. She's doing everything she can."
    y 1u "She comes by train, some weekends. She brings tea, and a snack from when I was little, and she folds a note into my hand like I'm still seven. And then she's on the afternoon train again before it's dark. I think the dark is when it's hardest for her. It's when she sees him."
    y 3a "I'm so grateful. I am. And I can't tell her. If I tell her, she'll come back, and she'll lose the job, and then it'll all have been for nothing."
    "The rain has stopped altogether. There's a clock somewhere in the house, ticking."
    y 1u "I should tell you the rest. I'd rather you heard it from me than saw it."
    y 3a "When it all gets too big. When the day's been too loud and there's nowhere to put it. I hurt myself."
    "She says it so quietly that I almost don't catch it."
    y 1u "I cut. My arms. I've done it for a long time. I wear sleeves in the summer so nobody asks. I'm not telling you so that you'll fix it. I'm telling you because I want one person to know all of me. And because I'm so scared you'll be frightened of me."
    $ afr_alt("yuri", "casual", "cuff")
    "She pulls her cuff down over her hand, tight, and holds it there. She doesn't push it up. She doesn't have to. I look at her face."
    $ afr_alt_clear("yuri")
    y 3a "I keep a craft knife in my bag. I tell myself it's for crafts. It isn't, really. It's so that I feel like I could choose."
    $ y7_told_about_self = True
    menu:
        "Tell her you're not frightened. Ask her to let someone help.":
            mc "I'm not frightened of you. I'm not. But I'm scared for you, and I don't want you to do this alone."
            mc "Would you talk to someone? A doctor, or a counsellor. Your mum, even. I'll come with you. I'll sit outside the door if you want me to."
            $ attend("yuri", 2)
            $ aware += 1
            y 3a "...I don't know if I can. But you didn't say it's disgusting. You didn't say I'm being dramatic. I thought you would."
            y 1u "I'll think about it. I really will. I won't say yes because it'll make you happy. Is that all right?"
            mc "That's all right. That's better."
        "Ask her to give you the knife for a while.":
            mc "Yuri. Would you let me keep the knife? Just for a while. Not for ever. I'll give it back if you ask."
            $ attend("yuri", 1)
            "She stares at me. Then she gets up, goes to her bag, and comes back with a small plastic case. She puts it on my knee the way she put the book there. Then she takes her hands away."
            y 3a "I don't know why that was so easy. I thought it would be the hardest thing in the world."
            y 1u "I'll tell you if I want it back. That's a promise. Please don't let it be a secret."
        "Say you'll always be there, whatever happens.":
            mc "I'm here. I'll always be here. Whatever happens, I'm not going anywhere."
            $ attend("yuri", 3)
            $ control += 1
            "Her eyes go wide, and wet, and fierce. She takes my hand with both of hers, and holds it a little too tightly."
            y 4a "You mean that. Don't say it if you don't mean it. Please. I don't think I could get through losing someone again."
            "She says it so softly, like a simple fact. I think she's smiling. I'm not sure she knows what her face is doing."
    "Neither of us says anything for a long time. The rain starts again, gently. After a while she wraps the book up again, three times, and ties it, and puts it back under the bed."
    "Nothing has been fixed. But there's less in the room than there was."
    hide yuri
    return

# ---------------------------------------------------------------
# Natsuki route chapter 2: a small tell while baking (kept short; the full account is in chapter 7).
label natsuki_sleeve_beat:
    show natsuki 1g zorder 2 at t11
    $ afr_alt("natsuki", "uniform", "sleeves")
    "She pushes her sleeve up to read the timer on the oven, and then yanks it back down so fast that she knocks a spoon off the counter. It's a warm room. The window's open. She's wearing a long-sleeved shirt under her blazer."
    $ afr_alt_clear("natsuki")
    "I don't say anything. She watches me not say anything, and her shoulders come down by about a centimetre."
    n 1l "I brought the sugar from the shop. The flour as well. I'm not allowed to keep stuff at home, so don't ask. It's just easier here."
    return

# ---------------------------------------------------------------
# Monika route chapter 7: the piano room. Her parents, the house, being displayed.
label monika_family_scene:
    "The piano room is dim, and Monika hasn't switched on the lamp. Her hands are on the keys, not playing, and she's looking at them as if they belong to somebody else."
    show monika 1c zorder 2 at t11
    m 1c "I'll tell you why I practised. You asked once, and I said something about discipline. That wasn't... that wasn't true."
    m 1d "My parents have money. Old money, the kind people mention in a lowered voice. They're always somewhere else. Geneva, Singapore, a conference, a gala. My house is marble. It's very beautiful. It never kept anyone's footprints."
    m 1c "When I was little I thought if I was good enough, they'd stay. So I learned piano until my fingertips split. I came top in everything. I ran until I was sick. I thought: if I'm impressive, they'll look at me."
    "She says it lightly, almost brightly, like reading out a menu."
    m 1d "They did look. When they came back, they brought presents. A coat from Paris. A watch. A laptop I hadn't asked for. Apologies, in luxury. I used to line them up on the bed and tell myself it meant something."
    m 1c "And then there were the dinners. 'Look at her grades.' 'Isn't she beautiful?' 'She plays like an angel, play something, darling.' Hands on my shoulders. Not affection. Placement. Like a vase."
    "Her fingers are resting on the keys. They aren't moving at all."
    m 1d "I was seen all the time. Seen in front of a hundred people. And not once did anyone know me. It took me a very long time to learn that those aren't the same thing."
    m 1c "I was raised to be impressive. I wasn't raised to be held."
    m 1d "I don't say this to be pitied. I say it because you were about to tell me I'm wonderful, and I couldn't bear it, not tonight."
    $ afr_alt("monika", "formal", "tears")
    "She laughs a little, and it's wet at the edges, and she covers it with a cough. I think what comes next is mine to answer, and I can't tell how much of it she'll keep."
    $ afr_alt_clear("monika")
    hide monika
    return

# Monika route chapter 11: the parents at the festival (extra beat before they leave).
label monika_parents_festival:
    "A man in a navy suit stops beside them, with a wine-coloured lanyard and a hand already held out. He's the sort of person who is introduced rather than introducing himself."
    "Monika's father has come up on her other side, broad and tanned, already beaming at the man in the suit."
    monika_dad "Hartley! Good to see you. This is my daughter. Straight A's. Head of this thing. Isn't she beautiful?"
    "He puts a hand on her shoulder as he says it. It sits there. It doesn't squeeze, or hold. It's placed, like a hand on a trophy."
    "Monika smiles the perfect smile. 'Pleased to meet you.' It's so good that I'd believe it, if I hadn't seen it up close."
    "Her mother arrives a step behind him, in a cream coat, holding her handbag in front of her like a small shield. Her eyes go to Monika's face, and then, quickly, to somewhere past it."
    monika_mum "We brought you something. We felt dreadful about your birthday."
    $ afr_alt("monika", "formal", "gift")
    "She takes out a small box from her handbag. It's pale blue, with a white ribbon, and she presses it into Monika's hands. It's a necklace, and it's very beautiful, and Monika thanks her with great sincerity. She doesn't open it."
    $ afr_alt_clear("monika")
    return
