# Yuri route, Chapter 10: Festival Eve
# Parts: the station with her mum, school (Daichi and the staff), the club room, her poem, the rehearsal,
# the eve itself (the original library scene), and the night.

default y10_stance = ""
default y10_key_used = False
default y10_mum_talk = ""
default y10_told_staff = False
default y10_daichi = ""
default y10_poem_reply = ""
default y10_night_reply = ""
default y10_argued = False

label yuri_ch10:
    $ afr_close_promises()
    call y10_station
    call y10_school
    call afr_left_passing("yuri")
    call y10_lunch
    call y10_bookstall
    call y10_clubroom
    call afr_persp_other("yuri", "eve")
    call y10_poem
    call y10_rehearsal
    call y10_eve
    call y10_night
    return

# ---------------------------------------------------------------
# Wednesday evening. Her mum's train, the one that gets in before dark.
# ---------------------------------------------------------------
label y10_station:
    scene bg station_day
    with dissolve_scene_full
    play music t2
    "Yuri asks me on Wednesday, in the small voice she uses for things she's practised. Would I wait with her at the station? Her mum's coming for the festival. She's taken two days off. She's never taken two days off."
    "So at ten to six I'm standing on the platform with her, in a long gold light that makes the rails look like they've been drawn with a pencil. She's early. She's been early for forty minutes. She's holding her bag in both hands, in front of her, like a shield."
    show yuri 1u zorder 2 at t11
    y 1u "I know it's the same train. The six-oh-four. It's always the six-oh-four. I check anyway. I check the board, and then I check the clock, and then I check the board."
    mc "Is it late?"
    y 1a "It's on time. That's the worst thing, because then there's nothing to be nervous about, and I'm nervous anyway."
    if y6_mum_trust >= 2:
        "She glances at me sideways and almost smiles. I think she's remembering the last time we stood here. I do too. It's not the same platform, now. It's got a bench that remembers us."
    else:
        "She glances at me sideways, a little guardedly. I think she's remembering the last time, and the closed door in her mother's voice, and is wondering whether it'll be there again."
    y 2a "She always comes before dark. She never says why. I worked it out when I was twelve. After Dad. She doesn't like the thought of me coming home to a house with no lights on, and she can't be there to turn them on, so she comes when there's still light, and goes when it's still light."
    y 1u "I used to think it was a silly rule. Now I think it's the nicest thing she does."
    "Down the line, a long way off, a light appears, and a thin steel hum starts up in the rails. Yuri's hand finds the edge of my sleeve, and holds it, and lets go, and finds it again."
    "A man in a railway uniform comes out of the staff door further along, a whistle on a cord around his neck, and starts walking the platform edge with the stiff, bored patience of someone who's said the same sentence ten thousand times."
    $ afr_cameo("conductor", "uniform", "serious", "right")
    conductor "Stand clear of the yellow line, please."
    $ afr_cameo_hide("conductor")
    "The train glides in. The doors open on a slow trickle of tired commuters, and for a moment I can't see her mother at all, and Yuri's whole body leans forward, like a sunflower. Then the second carriage door slides back."
    $ afr_cameo("yuri_mum", "casual", "worried", "left")
    "She's thinner than I remembered, and she's carrying the same canvas bag, heavier this time, and she's humming, under her breath, a few flat notes of something. She stops when she sees Yuri. She doesn't hurry. She walks along the platform as though she's afraid that if she runs she'll wake up."
    yuri_mum "You've had your hair cut."
    y 1u "Two weeks ago. It's... I did it myself. It's not even."
    yuri_mum "It's lovely. It's exactly the same as it was when you were nine, and you were very pleased with it then, too."
    "She puts the bag down, and holds her daughter by both shoulders, and looks, and looks. Then she pulls her in, hard and a little clumsily, the way you hug someone you've been practising not to cry in front of. Yuri's face disappears into her coat. Her arms come up, slowly, until they close."
    "I look at the departure board. It says everything is on time."
    $ afr_cameo("yuri_mum", "casual", "neutral", "left")
    yuri_mum "And you've brought a friend again. That's twice."
    "She says it lightly, and then she looks at me properly, and there's a question in it, a mother's question, held behind her teeth."
    menu:
        "Take her bag.":
            "I pick up the canvas bag before I've thought about it. It weighs more than I expected, and it clinks. Tea tins, I think, and books, and something wrapped in newspaper."
            $ y10_mum_talk = "bag"
            $ y6_mum_trust += 1
            $ afr_cameo("yuri_mum", "casual", "happy", "left")
            yuri_mum "Oh. You don't have to. It's heavy."
            mc "It's fine. I'd rather you didn't carry it."
            yuri_mum "Mm. Well. That's the second thing you've got right."
        "Say it's good to see her again.":
            mc "It's really good to see you again, Mrs..."
            $ y10_mum_talk = "hello"
            yuri_mum "Haruka. It's Haruka. You can't call me Mrs. anything, it makes me feel like a landlady."
            $ cast_intro("yuri_mum", "Haruka")
            "She says it so briskly that Yuri's shoulders shake with a silent laugh against her coat."
        "Say Yuri's been writing more than ever.":
            mc "She's been writing a lot. More than I've ever seen. I think you'd like it."
            $ y10_mum_talk = "writing"
            $ attend("yuri", 1)
            yuri_mum "She wrote when she was small, too. On the walls, sometimes. Every wall in the flat had a footnote. I never painted over them."
            y 1u "Mum, don't."
            yuri_mum "I'm not saying anything. I'm only saying that some of them are still there."
    "We walk out through the barrier together, three abreast, past the ticket machines and the little kiosk with the dusty magazines. Yuri's mother has taken her daughter's hand without asking, and Yuri hasn't noticed, or has chosen not to."
    scene bg city_street_day
    with dissolve
    "On the street outside the station, she stops under a lamp that hasn't yet come on. She touches Yuri's cheek, once, with the back of her fingers."
    yuri_mum "I want to tell you something. Both of you. And then we won't say it again, because I'll cry, and I look dreadful when I cry."
    yuri_mum "Her father would have liked this. The club. The poems. He read everything. He said once that he'd never trust a person who didn't have a book in their coat. I've been so frightened these last six years that I'd forgotten that part. That he'd have been glad."
    "Yuri's gone very still. A tram bell rings somewhere, thin and clear."
    yuri_mum "I'm sorry I'm not here. I want you to know that I know. It isn't that I don't want to be. It's that there's a bill every month, and the only way to pay it is to be somewhere else."
    y 1u "I know, Mum. I do know."
    yuri_mum "Knowing isn't the same as it not hurting. I wanted to say that out loud. Both can be true."
    "She doesn't look at me when she says it. I'm not sure whether it's meant for me, or for her, or for a third person who isn't there."
    if y10_mum_talk == "bag":
        "She takes the bag back from me at the corner, gently, and slides something out of the side pocket. It's a small round tin of tea, wrapped in a page of newspaper, and she tucks it into my hand."
        yuri_mum "For the club. The smoky one. It's the only one she'll drink when she's frightened."
        "I thank her. I put it in my pocket. It's warm from the bag."
    if keepsakes["yuri"]:
        $ y10_keep = keepsakes["yuri"][0]
        "In my other pocket, [y10_keep] shifts against my keys. Yuri sees me touch it, and a little colour comes into her face. She says nothing, and her mother says nothing, and for a moment everyone on the pavement knows exactly the same thing."
    hide yuri
    $ afr_cameo_hide("yuri_mum")
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# School. The corridor, and the people who have noticed.
# ---------------------------------------------------------------
label y10_school:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t3
    "On Thursday the corridor's a hive of ladders and glitter. Daichi is on a stepladder halfway down, in the middle of a ring of friends, hanging a banner for the debate society. He's got the whole place laughing, and I can see why. He'd be a joy to know, if you hadn't seen what he does when the corridor is empty."
    $ afr_cameo("student_outgoing", "uniform", "happy", "right")
    student_outgoing "Club boy! You're just the person. Hold the bottom of this. No, not that bit, the other bit. See? He's a natural."
    "I hold the ladder. Everyone smiles. I'm aware of every smile in the corridor, the way you're aware of a draught."
    if daichi_confronted:
        $ afr_cameo("student_outgoing", "uniform", "neutral", "right")
        student_outgoing "You and me are fine, by the way. I want you to know that. I'm not the sort to hold a grudge. I just think you've got the wrong idea about some things."
        "He says it with a friendly smile, and with his hand, very lightly, on the rail beside mine. It's not a threat. It's too well-made to be a threat. It's the shape of one."
        $ y10_daichi = "warned"
    elif daichi_seen:
        $ afr_cameo("student_outgoing", "uniform", "smile", "right")
        student_outgoing "I'm glad you're on the right side of things. It's easy to get the wrong idea about people. Yuri's a sweet girl, but she's, you know. Fragile. You don't want to make a thing of what you think you saw."
        "I should answer. I look at the banner. He smiles at my silence, and it's the smile of a man who's just been given a gift."
        $ y10_daichi = "silent"
    else:
        student_outgoing "You're the new one in the lit club, aren't you? I keep meaning to come to a meeting. I hear Yuri reads her poetry aloud. Honestly, I'd pay money."
        "He says it with a laugh. The ring of friends laughs with him. There's something at the very back of the laugh that I don't like at all."
        $ y10_daichi = "unaware"
    $ afr_cameo_hide("student_outgoing")
    "Behind the ladder, I notice she's there. She's stopped dead at the end of the corridor, her bag clutched in both arms, as if the floor has turned to ice. She sees me holding the ladder. She sees Daichi, grinning at the top. Her face does something I'll remember for a long time. It closes. It's quick and neat, like the lid of a box."
    show yuri 1u zorder 2 at t11
    "She turns, very carefully, and goes the other way."
    hide yuri
    $ afr_cameo("english_teacher", "uniform", "neutral", "left")
    "Ms. Hayashi's standing in the doorway of the staff room with a mug. She's watching the corridor like someone watching a pan that's about to boil over. When she catches my eye she tilts her head, once, towards the empty classroom behind her."
    "Inside, she shuts the door, and sits on the edge of a desk, and lets out a very long breath."
    english_teacher "I'm going to ask you something, and I'd like you to be honest, and I promise I won't do anything with the answer you don't want me to do. Is Daichi being unkind to Yuri?"
    menu:
        "Tell her what you saw.":
            mc "Yes. I've seen it twice. He's careful. He only does it when no-one's looking. He told her nobody would believe her."
            $ y10_told_staff = True
            $ noticed += 1
            $ attend("yuri", 1)
            english_teacher "Thank you. I've suspected for a year. Suspecting isn't evidence. A witness is. Would you be willing to write down what you saw? Dates, and what was said. Not today. Whenever you're ready."
            "She says it with real, level gentleness, and I feel the same loosening I felt when I told her about the loop of weeks I can't name. Somebody who can actually do something has been given the thread."
        "Say you're not sure.":
            mc "I'm not sure. I might have been mistaken."
            $ y10_told_staff = False
            $ control += 1
            english_teacher "Mm. It's hard to say it. I know. It's easier to be unsure."
            english_teacher "I'll watch more carefully, then. But I can only watch what I can see, and he's very good at being somewhere else."
            "I hate myself a bit. I hold my hands together so she can't see them shake."
        "Ask what happens to Yuri if you tell.":
            mc "What would happen to Yuri? If I told you. Would he know it was me? Would it make it worse?"
            $ y10_told_staff = False
            $ aware += 0
            english_teacher "That's the right question. The honest answer is: it might, for a while. Things get worse before they get managed. But if it stays quiet, it only gets worse without anyone managing it at all."
            english_teacher "You don't have to decide today. But decide before the festival, if you can. Crowds are where he's most comfortable."
    $ afr_cameo_hide("english_teacher")
    $ y10_who = afr_most_neglected_except("yuri")
    $ y10_whoname = afr_gname[y10_who]
    "When I come out, [y10_whoname] is standing at the far end of the corridor, with a roll of bunting over her arm, watching the door I've just come through."
    if y10_who == "sayori":
        show sayori 1a zorder 2 at t11
        s 1a "Hi. Don't mind me. I've been standing here for, like, a week. I mean a few minutes. It's fine. I know you were busy."
        "She grins, and there's a flicker behind the grin, a kind of apology for having noticed."
    elif y10_who == "natsuki":
        show natsuki 1c zorder 2 at t11
        n 1c "You've been in there ages. I counted. Don't, don't read anything into that. It's just that the tape's run out and you're the only one tall enough to reach the high bit."
        "It's the most obvious excuse in the world, and I take it, because I think it's the only one she's got. Her ears have gone red."
    else:
        show monika 1a zorder 2 at t11
        m 1b "I was just going to ask whether you'd seen the schedule. But I can see you have. You've got the look of somebody who's read the whole thing, including the footnotes."
        "She smiles, perfectly, and then looks past me, to the closed classroom door, and her smile goes just a little still."
    hide sayori
    hide natsuki
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# The club room, with tea.
# ---------------------------------------------------------------
label y10_clubroom:
    scene bg club_day
    with dissolve_scene_full
    play music t3
    call club_room_look(3, True)
    "The club room smells of hot water and old paper, which is how I know she's already here. She's set up a small tray at the end of the long table: a tin of the smoky tea, a chipped cup, and two proper ones, the good ones with the thin gold rims. She's put them side by side."
    show yuri 1a zorder 2 at t11
    "She's perched on the edge of her chair, stirring nothing. She looks up when the door clicks, and her whole posture shifts a degree, the way a plant leans."
    if y10_mum_talk == "bag":
        y 2a "Oh. You've got the tin. She gave it to you. I wasn't sure she would. She doesn't usually give people the smoky one."
        mc "She said it's the one you'll drink when you're frightened."
        y 1u "...She would say that. In front of someone. Honestly."
        "But she's smiling at the cup, and her ears have gone pink, and I think she might be a little pleased."
    else:
        y 1a "Hello. I made too much. I always make too much. It's a kind of... hospitality, I think. Or a nervous habit."
    "She pours. The steam rises in a thin white thread between us. For a moment neither of us says anything, and the silence has the soft, rounded quality of a pebble held in a pocket."
    y 2v "My mum's gone to the flat to rest. She's up at six, usually. She said she'd come to the readings. She said she'd sit at the back so she doesn't make me nervous. She'll sit at the front. I know her."
    menu:
        "\"I'd like to meet her properly. Properly this time.\"":
            mc "I'd like to sit with her tomorrow. If that's all right. Properly."
            $ attend("yuri", 1)
            y 1u "I think she'd like that. She won't say so. She'll just move her handbag so there's a seat."
        "\"Are you nervous about tomorrow?\"":
            mc "Are you nervous? About tomorrow?"
            $ noticed += 1
            y 1u "I'm so nervous I've started noticing my own pulse. It's a very fast, small animal. I keep telling it that nobody's going to hurt it."
            y 2a "Isn't that a ridiculous thing to say to a pulse?"
        "Offer to read the poem aloud with her.":
            mc "Do you want to read it to me first? Out loud. Just here. Practise."
            $ attend("yuri", 1)
            y 3a "...Would you? Not today. Tomorrow's the real one. But... on the stage, tonight, if it's empty. Would you sit in the third row?"
            mc "Third row. I'll bring a cushion."
    $ y10_who2 = afr_most_neglected_except("yuri")
    if neglect[y10_who2] >= 2 and renpy.random.random() < 0.7:
        "The door opens a crack, and somebody's shadow falls across the tray."
        hide yuri
        call neglect_interrupt("yuri", y10_who2)
        $ y10_argued = True
        scene bg club_day
        with dissolve_scene_full
        show yuri 1u zorder 2 at t11
        "When it's over, the cups have been knocked sideways, and a thin brown stain is crawling across the paper doily. Yuri's already mopping it with a handkerchief, with small, apologetic movements, as if it were her fault."
        y 1u "It's all right. It was only tea. I'm sorry. I'm so sorry. I should have seen it coming."
        mc "It wasn't yours to see."
        "She stops mopping, and looks at the handkerchief, and doesn't say anything. After a moment she folds it into a neat square and puts it in her pocket. It's the kind of person she is. She keeps things, including the bad ones."
        $ attend("yuri", 1)
    else:
        "We drink the tea, and it's strong and a little bitter, and the afternoon light makes the dust in the room look like something precious. I could stay here until the building shut."
    hide yuri
    return

# ---------------------------------------------------------------
# Her poem. The draft she's afraid of.
# ---------------------------------------------------------------
label y10_poem:
    scene bg library
    with dissolve
    show yuri 1u zorder 2 at t11
    "She asks me to come to the library after the others have left, and when I get there, the green lamp's lit, and she's standing at the desk with a single sheet of cream paper in front of her. She's holding the edge of it, and not the paper. There's a little crease already in the margin from her thumb."
    y 1u "It's not the festival one. That one's still... in pieces. This is the one I wrote first, and then I didn't dare use."
    y 2a "It's about my dad. I've never shown it to anyone. Can you read it? Not so you can tell me it's good. Just so someone has."
    call afr_poem("yuri", "Ticket Stubs", "I keep every ticket.\nBus, train, the cinema once,\nthe museum where he held my hand\nup to a glass case of beetles.\n\nI keep them in a shoebox\nbecause a shoebox is the right size\nfor a person's smaller days.\n\nHe went to work on a Tuesday.\nThe ticket for that morning's bus\nis the only one I never found.\n\nI have asked everybody\nin the same quiet voice\nwhether a thing can be missing\nand still be kept.\n\nNobody ever says yes.\nSo I keep the box, and the shelf,\nand the gap where one ticket is not.")
    "I read it in silence. I read the middle verse twice, and then the last one, and when I look up, she's watching my hands, not my face, as though that's where the verdict will appear."
    $ y10_poem_line = "the gap where one ticket is not"
    menu:
        "\"A thing can be missing and still be kept.\"":
            mc "I think it can. A thing can be missing and still be kept. That's what the whole poem says, isn't it? You've answered your own question."
            $ y10_poem_reply = "kept"
            $ attend("yuri", 2)
            $ aware += 0
            y 3a "I... that's the thing I didn't know I'd written. I thought it was a poem about a gap. It's a poem about holding on."
            "She presses her fingertips to the paper, very lightly, as though it might be warm."
        "\"Read this one tomorrow. Instead of Seam.\"":
            mc "Read this one tomorrow. I mean it. It's the true one."
            $ y10_poem_reply = "read"
            $ control += 1
            y 1u "I couldn't. Not in front of everyone. Not with my mum in the room. It would be like undressing."
            y 2a "But... thank you for thinking it's strong enough. I'll keep thinking about it."
            "She folds it in half, and half again, and slides it into the shoebox, and puts the lid on, as one closes a door in a house where someone's sleeping."
        "\"Tell me about the beetles.\"":
            mc "Tell me about the beetles. And the glass case."
            $ y10_poem_reply = "beetles"
            $ noticed += 1
            $ attend("yuri", 1)
            y 2v "Oh. They were enormous. Green, like little jewels. He knelt down so he could see the same way I did. He said, 'Look, they don't know they're dead. They look like they're only resting.' I was seven."
            y 1u "I've never told anyone about the beetles."
            "She laughs, a short surprised sound, and wipes the corner of her eye with the heel of her hand, and then, as if to apologise to herself, laughs again."
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Thursday night: the dress rehearsal.
# ---------------------------------------------------------------
label y10_rehearsal:
    scene bg festival_stage
    with dissolve_scene_full
    play music t3
    $ y10_present = [g for g in girls if g not in left_girls]
    "The hall is nearly empty by the time they get to the poems, a few teachers in the front row, and a scatter of students on the stairs eating chips. The lights are the hard white work lights, and the stage looks smaller than it will tomorrow."
    "Ms. Hayashi comes up the side steps with a clipboard under one arm and a pencil behind her ear, and the chatter in the front rows dies down without her having to ask."
    $ afr_cameo("english_teacher", "uniform", "neutral", "left")
    english_teacher "Running order. Sayori. Natsuki. Yuri. Monika. We'll take the lights out at the end, for effect. Don't start until I nod."
    $ afr_cameo_hide("english_teacher")
    if "sayori" in y10_present:
        show sayori 1a zorder 2 at t11
        "Sayori's cloud poem is shorter than it was. She's trimmed a verse, and she reads it with her eyes closed, and the hall seems to lean in, to catch it. It ends with a joke, and the teachers laugh."
        hide sayori
    else:
        "Sayori's name is called and nobody stands. Ms. Hayashi lowers her pencil, then crosses the name off."
    if "natsuki" in y10_present:
        show natsuki 1c zorder 2 at t11
        "Natsuki reads like she's arguing with a wall. It's loud, and sharp, and funny, and at the end of it she stares out into the dark rows daring someone to say something, and no-one does."
        hide natsuki
    else:
        "There's a gap in the running order where Natsuki should be. Ms. Hayashi notes it, and does not mention it."
    show yuri 1u zorder 2 at t11
    "Then it's Yuri. She walks out too slowly, and stops in the middle of the stage, in the exact centre of the white circle of the spotlight, and for a moment she doesn't speak. Someone at the back of the hall coughs."
    "She looks at the third row. I'm in the third row. I've brought a cushion, though I'd forgotten I said I would, and it's in my lap like an idiot. She sees it. Something in her face loosens."
    if y10_poem_reply == "kept":
        "She reads 'Seam'. It's the festival one, and it's very good. But in the pause before the last verse, she says, almost under her breath, 'A thing can be missing and still be kept,' and the line isn't in the poem, and the hall goes completely quiet."
    elif y10_poem_reply == "read":
        "She reads 'Seam', a clear voice, very steady, and she never once looks away from my face. At the end I realise I've been holding the cushion so hard that its seams have given."
    else:
        "She reads 'Seam', and it's careful and spare and lovely, and at the very end she gives me the briefest, softest glance, and I think she might be thinking of green beetles in a glass case."
    $ afr_cameo("student_outgoing", "uniform", "neutral", "right")
    "At the back, in the shadow of the double doors, somebody's leaning against the wall with his arms folded, and a smirk like a paper cut. Daichi's here. He's supposed to be on lights. He's holding his phone up, at chest height, pointed at the stage."
    if y10_told_staff:
        "Before I can move, Ms. Hayashi has risen from the front row. She doesn't hurry. She walks along the aisle to the back of the hall with the unhurried tread of a woman who's looked at a lot of phones. She says something quiet. He lowers it. She holds out her hand, palm up, and after a long second he puts it in it."
        english_teacher "Lights are that way, Daichi. Third switch on the left. I'd hate for you to miss the cue."
        "He goes. He doesn't look at me. His jaw is working. I think it's the first time anyone's ever said no to him without raising a voice."
        $ y10_daichi = "stopped"
        $ afr_cameo_hide("student_outgoing")
    else:
        "I should stand up. I should walk down the aisle, and say something, and take the phone. I don't. I sit in the third row with a cushion in my lap, watching a boy film a girl read a poem about her dead father."
        "She's too deep in the verse to see him. When she finishes, the hall claps, and he claps too, slowly and ironically, and then slips out through the doors with his phone in his pocket."
        $ y10_daichi = "filmed"
        $ control += 1
        $ afr_cameo_hide("student_outgoing")
    "Monika's turn is last, and it's flawless, and nobody remembers it."
    if "monika" not in y10_present:
        "The lights drop, and there's only the dull red glow of the exit sign. Nobody mentions that there was no fourth poem."
    "Afterwards, Yuri's still standing in the centre of the stage, with her paper in both hands, looking at nothing. I climb up the little wooden steps, and stand beside her, in the white circle, and she says, without looking at me:"
    y 1u "It's smaller than I thought. The stage. I always imagined it would be large enough to hide in."
    hide yuri
    stop music fadeout 2.0
    return
label y10_eve:
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "The school the night before the festival is full of people trying not to be in the way. Everyone's moving banners, or carrying chairs, or whispering last-minute fixes into each other's ears. It's loud, and bright, and entirely too busy for a quiet girl with a lamp."
    "I find her in the library at last. The door's ajar, and the main lights are off, and the green lamp is burning at the far end. She's sitting very upright, with her hands folded, and the shoebox on the desk in front of her."
    show yuri 1u zorder 2 at t11
    "She doesn't look up when I come in. I think she's been waiting a long time to be found."
    y 1u "You came. I wasn't sure... I thought you'd be with the others. With everybody. It's the night before and everything."
    mc "I wanted to be here."
    "She nods very slightly. It's the small nod of someone who's been told something she doesn't dare believe yet."
    y 2a "I want to show you the corner. Properly. Before tomorrow. I think it's almost out of time. Or I'm almost out of... I don't know. Come and see."
    "She stands, and picks up the lamp by its cord, and carries it, the way you'd carry something alive, to the corner where the shelves meet."
    "The corner's brighter than I remember. It's a clean pale line, a hand's breadth wide, running from the floor to the top of the shelving, so straight that it doesn't look like anything natural. The books on either side of it lean very slightly away."
    y 3a "It's open now. A bit. Do you see? The thin place isn't thin any more. It's a cut."
    "It makes no sound. It has no edge. I can't tell how, but I think something is looking through it, the way you sometimes notice the room has gone cold."
    y 1u "Take out your key."
    "I'd forgotten I had it. It's in my pocket. It's warm, which it shouldn't be."
    "In the pale line of the cut, at about the height of my hand, there's a small round keyhole. It's very neat. It wasn't there a second ago."
    y 1u "I don't know what happens if you use it. It might close. It might open. I think it depends on what you want."
    menu:
        "Open it, together.":
            mc "Let's open it. Together. Whatever's there."
            $ y10_stance = "open"
            $ y10_key_used = True
            $ aware += 2
            $ attend("yuri", 2)
            "She takes a quick, shaky breath. She puts her hand over mine, and we turn the key together. It turns very easily, like it's been oiled."
        "Keep it shut. Hold the key.":
            mc "I don't want it opened. Not yet. Maybe not ever."
            $ y10_stance = "closed"
            $ control += 2
            "I close my fingers around the key. She looks at me for a moment, with a look I can't read, and then nods, as if she'd expected it."
            y 1a "That's fair. It's yours to decide. I only wanted it to be a choice."
        "Give the key to her.":
            mc "It's your cut. You decide."
            $ y10_stance = "hers"
            $ attend("yuri", 1)
            y 2a "...Oh. Nobody's ever given me that. I don't know what to do with it."
            "She holds the key in both hands, very carefully. It looks heavy there."

    if y10_key_used:
        "The corner doesn't open like a door. It opens like an eye, slowly, from the middle outward, and the light that spills from it is the soft white of a screen in a dark room."
        "I can't see anything on the other side. I can only feel it. It's the feeling of being looked at by someone very kind who's had a very long day."
        call afr_meter_flash(1.2)
    else:
        "The line in the air brightens, and dims, and brightens, as though breathing. It doesn't open. It waits."
        call afr_meter_flash(0.8)
    show yuri 3a zorder 2 at t11
    "And then Yuri does something I don't expect. She turns, not to me, but a few degrees to the side. She lifts her chin, and looks out through the cut, at whoever's there."
    y 3a "Hello. I think you've been reading with us for a long time. I wanted to say thank you."
    y 1u "I'm not sure if you can hear me. I'm Yuri. You know that. You know most things about me. I'd just like to say it myself."
    "Her voice is steady, and very small. I look where she's looking, and I see nothing, only the cold pale line, and my own reflection in the lamp's green glass."
    y 2a "I don't know what you want from us. I don't think you're cruel. I think you've kept us here because you couldn't bear for it to end."
    y 1u "I know that feeling. I keep things. I've kept every ticket. I know what it's like to be afraid that a good day will just stop."
    y 3a "So, please, whatever's on the other side, be kind to him. He's been kind to me. He didn't have to be."
    call afr_crack("I am trying to be.")
    "The words aren't on the screen of the world, exactly. They're in the air between us, in a font that doesn't belong, and they're gone as soon as I've read them."
    "Yuri's face doesn't change. But a tear runs down her cheek, quick and clean. She doesn't wipe it."
    y 4a "Thank you. That's all I wanted. I wanted to be heard."
    hide yuri

    "The door bangs somewhere down the corridor. The spell breaks. Footsteps, laughter, Monika's voice calling, 'Is anyone still in there? It's nearly curfew!'"
    show monika 1a zorder 2 at t11
    "She appears in the library doorway, with her jacket over her arm and a faint flush, as though she's been running. Her gaze goes straight to the corner. She doesn't say anything. She doesn't look surprised."
    m 2b "Oh. You found it."
    "It's very quiet. She's not looking at us. She's looking at the line in the air, and her hand has gone to her sleeve, and she's twisting the cuff."
    m 1c "Yuri, you should lock up. Both of you should go home. It's... it's a big day tomorrow."
    "She says it so gently that it sounds like a wish."
    hide monika

    scene bg residential_day
    with wipeleft_scene
    "Outside, it's cold and clear, and all the stars are out, small and very sharp. Yuri walks beside me with the shoebox under her arm. She hasn't said a word since the library."
    "At the gate she stops. She takes something from her pocket, and holds it out. It's the key."
    y 1a "I think this is yours. Whichever way it turned."
    mc "Yuri..."
    y 2a "Tomorrow. Whatever you decide. I wanted tonight to be... honest. That's all."
    "She says it with a small, shy smile, and goes in. The porch light stays on until I'm halfway down the road."
    stop music fadeout 3.0
    return

# ---------------------------------------------------------------
# The night before. A message, and a page of her father's book.
# ---------------------------------------------------------------
label y10_night:
    scene bg bedroom
    with dissolve_scene_full
    play music t6
    "It's a little after midnight when my phone lights up on the desk. I've been reading the same paragraph of a textbook for an hour without taking it in. The message has a photograph attached, and the photograph takes a long time to load."
    "It's a page. An old book, in lamplight, the paper soft and yellowed and furred at the edges. There's a line of cramped printing and, in the margin, a few words in blue ink, written very quickly by someone with a small, slanting hand."
    "'This is the page. The one I told you about. I didn't know if I should send it. I've been sitting here with my thumb on the button for twenty minutes.'"
    mc "I'm glad you did. What does it say? I can't quite read the margin."
    "'It says: Read this to her when she's old enough. Don't skip the sad part. She'll want to know it was allowed.'"
    "'He never read it to me. He didn't get the chance. So I read it to myself, a bit at a time. I think I'm about two thirds of the way through him.'"
    "I look at the photograph for a very long time, at the slanted blue letters, at the soft thumbprint in the corner where the paper has gone grey. It seems enormous, for something that fits on a phone."
    if y10_daichi == "filmed":
        "'I saw him. At rehearsal. I saw him with his phone. I pretended I hadn't.'"
        "'I'm not going to ask you whether you saw. You were looking at me. I could tell you were looking at me.'"
        menu:
            "Tell her you saw, and you're sorry.":
                mc "I saw him. I should have walked down and stopped it. I didn't. I'm sorry."
                $ y10_night_reply = "sorry"
                $ attend("yuri", 1)
                "'thank you for saying it. I know you were afraid. I'm used to being the one who is afraid first. It's nice not to be.'"
            "Tell her you'll deal with it tomorrow.":
                mc "I'll make sure he doesn't film anything tomorrow. I'll sit by the doors."
                $ y10_night_reply = "doors"
                $ attend("yuri", 1)
                "'you can't be everywhere. but thank you. I'd like it if you were somewhere I could see.'"
            "Say nothing about it. Ask about the book.":
                mc "Which part of the book are you on now?"
                $ y10_night_reply = "book"
                "'...Oh. the part with the lighthouse. It's about a boy who is afraid of the dark and builds a light out of jam jars. I think it's a bit about me. I think my father was a bit about me, before he knew me.'"
    elif y10_daichi == "stopped":
        "'Ms. Hayashi took his phone. I saw. I pretended I hadn't, but I did.'"
        "'I don't know how to feel. I think I feel... lighter, and then guilty for feeling lighter, and then lighter again.'"
        mc "Lighter's allowed. You don't have to feel guilty for it."
        "'I keep wanting to apologise to him. Isn't that ridiculous? I'm so used to apologising that I'd do it to the man who's hurt me.'"
        $ y10_night_reply = "lighter"
    else:
        "'I've been thinking about tomorrow all night. About the poem. About the hall.'"
        $ y10_night_reply = "none"
    "There's a gap. The little dots appear and disappear, appear and disappear, the way they do when someone's choosing every word."
    "'Can I tell you something that isn't a poem? You can leave it. You can pretend I didn't.'"
    mc "Tell me. I'm here."
    "'there were bad nights. before the club. I used to hurt myself when everything got too loud. only in small ways. I'm not going to describe it. I don't want to describe it. I only want you to know.'"
    "'I haven't for nineteen days. I count those, too. It's the only thing I count that goes up instead of down.'"
    "My hands have gone cold. I read it again. I sit with it. I don't type the first thing that comes into my head, which is a stupid, panicked, helpful sentence, and I wait until the stupid sentence has gone."
    menu:
        "\"Thank you for telling me. Nineteen is a lot.\"":
            mc "Thank you for telling me. Nineteen days is a real thing. I'm proud of you. And I'm glad you're here."
            $ attend("yuri", 2)
            $ y10_night_text = "proud"
            "'you're allowed to be proud. I've started to be, a bit. In very small amounts.'"
            "'I told my mum. Wednesday night, after you'd gone. I said it all at once, looking out of the window. she didn't say anything for a whole street's worth of quiet. and then she took my hand.'"
        "\"Have you got someone you can tell if it gets loud again?\"":
            mc "If it gets loud again, is there someone you can call? Not just me. A person whose job it is. I'd like you to have a few."
            $ attend("yuri", 1)
            $ noticed += 1
            $ y10_night_text = "someone"
            "'there's a counsellor. she's quiet, with a green cardigan. I've seen her three times. I didn't tell you because I thought you'd stop thinking of me as, as a person.'"
            "'I'm not sure that happened. you're still here.'"
        "\"I'm staying. And you can be loud with me.\"":
            mc "I'm staying. And you're allowed to be loud with me. As loud as you like. I'll turn the lights on."
            $ attend("yuri", 2)
            $ control += 1
            $ y10_night_text = "loud"
            "'...you can't promise that. no-one can.'"
            "'but thank you for wanting to. I'll keep it. like a ticket.'"
    "The little dots flicker on and off again. I lean back in the chair and look at the ceiling, and the ceiling looks at me, the way ceilings do after midnight."
    if keepsakes["yuri"]:
        $ y10_keep2 = keepsakes["yuri"][0]
        "'did you keep [y10_keep2]?'"
        mc "It's in my pocket. I check on it a lot."
        "'ok. good. I think that makes two things that are in two places at once. it's a very nice number.'"
    "'goodnight. I'm going to read the next page. it's the sad part. I don't think I'll skip it.'"
    mc "Goodnight, Yuri."
    "The screen dims. I put the phone on the pillow, and sit for a minute in the dark, with the quiet around me like a held breath. Somewhere across the city, in a small flat that smells of old books, a girl is turning a page."
    call afr_meter_flash(0.9)
    "And at the edge of my vision, on the dark window glass, a thin white line draws itself down from the top corner to the bottom, perfectly straight, like a ruler. It stays for as long as I look at it. When I blink, it's gone."
    stop music fadeout 3.0
    return
