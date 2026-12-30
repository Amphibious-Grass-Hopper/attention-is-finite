# Natsuki route, Chapter 10: Festival Eve
# Parts: the early morning, school, the club room, her poem, the rehearsal, the eve itself (the original scene), the night.

default n10_stance = ""
default n10_saw_cards = False
default n10_dawn = ""
default n10_staff = ""
default n10_poem_reply = ""
default n10_text_reply = ""
default n10_argued = False
default n10_read_poem = False
default n10_poem_line = ""
default n10_night_safe = ""

label natsuki_ch10:
    $ afr_close_promises()
    call n10_dawn
    call n10_school
    call afr_left_passing("natsuki")
    call n10_lunch
    call n10_manga
    call n10_clubroom
    call afr_persp_other("natsuki", "eve")
    call n10_poem
    call n10_rehearsal
    call n10_eve
    call n10_night
    return

# ---------------------------------------------------------------
# Wednesday, before six. The cooking room is her safe room.
# ---------------------------------------------------------------
label n10_dawn:
    scene bg city_street_night
    with dissolve_scene_full
    play music t2
    "I'm up before six because I can't sleep, and out of the house because I can't stay in it. The street has the blue, held-breath look it only gets at this hour. A milk float whines past. Somewhere a gate clangs and a dog tells it off."
    "I don't plan to go to school. I plan to walk. My feet decide for me, and at the end of the road I find I'm on the bus to the one place I know the lights are always on."
    $ afr_cameo("neighbour_young_m", "casual", "neutral", "right")
    "At the stop outside the corner shop, a man in a work jacket is unlocking his bike. It takes me a moment to place him without a carrier bag. It's Kenji, from Natsuki's street, with a flask under his arm and the look of someone who's been awake a lot longer than me."
    neighbour_young_m "You're up early. Or late. I can never tell, on this street."
    mc "She's not at home, is she?"
    "I don't know why I ask. It comes out of me the way a sneeze does."
    neighbour_young_m "No. The light's off, and the green door's shut. She goes out before it gets light, most mornings. I used to think she was doing a paper round."
    if nb_natsuki_adult:
        neighbour_young_m "Did you speak to someone? At school?"
        mc "I did. I don't know what they've done with it."
        neighbour_young_m "Slowly, mostly. That's how they do things. It doesn't mean nothing's happening. Keep going back."
    elif nb_natsuki_heard:
        neighbour_young_m "I thought about what I said to you. About telling someone. I kept meaning to ask if you had."
        "I haven't. It's an awful thing to find out about yourself at six in the morning, next to a bicycle."
        neighbour_young_m "No. Okay. It's all right. It's not too late. It's only that it matters more, the closer it gets."
    else:
        neighbour_young_m "Look after her, will you? Not in a big way. In the small ways. A flask of something. A seat on the bus."
    $ afr_cameo_hide("neighbour_young_m")
    "He wheels the bike out into the road and, over his shoulder, says, \"The festival's tomorrow, isn't it? She's been talking about the cupcakes to the hedge.\" He's gone before I can ask what he means."
    scene bg cooking_room
    with dissolve_scene_full
    "The school's side door has been left on the latch. I think I know before I open it that she's inside, because the warmth reaches the corridor first, along with the smell of butter and burnt sugar and the faint scorched edge of a tray that stayed in a minute too long."
    show natsuki 1c zorder 2 at t11
    "She's alone at the long steel counter in a hooded top three sizes too big for her, with her sleeves pushed over her hands. The big overhead light is off. She's working under the small lamp over the hob, and the whole room is gold and shadow, like a painting of a kitchen."
    "She doesn't hear me. She's humming, very low and very flat, something that might once have been a song. It stops when I step on the one board that creaks."
    n 4w "WHO'S— oh. It's you. Don't DO that. I nearly threw the tin."
    mc "Sorry. I didn't want to knock."
    n 1g "You didn't want to knock. You never want to knock. You just materialise like a, like a, a mildew."
    "It's the worst insult she's ever managed, and she knows it, and the corner of her mouth twitches against her will."
    n 1c "I come here before school. It's quiet. The ovens are free and nobody asks why I'm not eating breakfast, because I'm making it."
    "She goes back to a tray of cooling sponges and begins to ice, with small, exact, unhurried strokes. I think it might be the calmest I've ever seen her, though I can't tell if calm is the right word."
    if n7_walked_her:
        "I remember the walk to the green door, and how she stopped three houses short and made me go home. I don't mention it. I think she's counting on that."
    menu:
        "Ask if she slept at home.":
            mc "Did you sleep at home last night?"
            $ n10_dawn = "asked"
            $ noticed += 1
            n 1l "That's not a, it's not a, that is NOT a baking question."
            n 1g "...I slept. Some. I went back at two when the lights were out, and I was out again at five. It's a system. It works."
            "She says it very fast, a rehearsed paragraph, the way you'd recite a bus timetable. She doesn't look up from the icing."
        "Ask what she's making.":
            mc "What are you making?"
            $ n10_dawn = "baking"
            $ attend("natsuki", 1)
            n 5s "Lemon, mainly. And a coffee one, which is for the teachers, because they'll pretend it's too bitter and then eat four. And the angry ones. Those are for people who've earned them."
            n 1c "You'll get one. Don't look pleased. It's a very angry one."
        "Roll up your sleeves and help.":
            "I take the apron from the hook without asking. It's the frilly pink one. She sees which one I've picked, and her whole face goes red to the roots of her hair, and she turns to the oven and says nothing at all."
            $ n10_dawn = "helped"
            $ attend("natsuki", 2)
    "For a while we don't talk. There's the small domestic racket of a kitchen: the click of the oven timer, the clink of the cooling racks, a spoon scraped round a bowl."
    "She says the next part to the icing, not to me."
    n 1c "It's the one place that's mine. That sounds stupid. It's a room with a bin in it. But nobody can come in and take anything out of it. If I put something on that shelf, it's still there at lunch."
    n 1l "At home I don't put things down. I pick them up again. All the time. In case."
    "She doesn't say in case of what. I think I can guess, from the slightly braced stoop of her shoulders, and the way she's standing, even here, with her back to the wall and a clear line to the door. I could be wrong."
    "Her phone lies face down by the sugar. It lights up once, a thin white rectangle in the gloom. She doesn't touch it. A second later it goes dark, and then it lights up again, and goes dark. Somebody's calling her, and she's letting it ring out, and counting."
    n 1c "Ignore that. It's a company. They keep trying to sell me insurance."
    "It's such an obviously false thing to say that neither of us even pretends to believe it. I put down the whisk and look at her, until she looks at me."
    mc "You can tell me to mind my own business. But I don't want to."
    n 1g "...I know. That's the annoying part."
    "She picks at the edge of the counter with a thumbnail, and doesn't look up."
    n 1l "...Pipe faces. A hundred. Then ask me again. If you're still here when they're done I'll, I might say."
    "I pipe a hundred faces. It takes forty minutes, and the first few are dreadful, and by the end of the tray they look like they've been to war. She puts one on a plate and writes 'YOU' on the rim, and pushes it towards me, and doesn't say anything else. It's enough. It's a kind of answer."
    stop music fadeout 2.0
    hide natsuki
    return

# ---------------------------------------------------------------
# School. The staff have noticed, in their own way.
# ---------------------------------------------------------------
label n10_school:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t3
    "By eight the corridor is full of bunting and half the school is on ladders. Every few steps I get a different smell: paint, hot glue, somebody's lunch that was never meant to be opened before nine."
    $ afr_cameo("english_teacher", "uniform", "neutral", "right")
    "Ms. Hayashi catches me at the foot of the stairs. She doesn't call my name. She simply steps into my path with a stack of laminated signs and a carefully neutral expression, which is how I know she's been waiting."
    english_teacher "A word. Not here. Just walk with me for a moment, and carry these, and we'll look like two people being useful."
    "I take the signs. We go up the stairs together, past a boy painting a banner and a girl asleep on a coat."
    if nb_natsuki_adult:
        english_teacher "You came to see me, a couple of weeks ago. About Natsuki. I haven't said anything since, because I didn't want to make a performance of it. But I'd like you to know that it didn't vanish into a drawer."
        english_teacher "There's a person here, whose name I'm not going to say on a staircase, whose job is exactly this. They've been keeping an eye. They've spoken to her once, sideways, over a cup of tea. It was not a disaster. That's about as good as it gets, in the beginning."
        $ n10_staff = "told"
        "I feel something loosen in my chest, an elastic I didn't know was taut. Someone else is carrying part of it. I'd forgotten that was allowed."
    else:
        english_teacher "I've noticed Natsuki's been here when I arrive. Every day. Before the caretaker. I'm not asking you to tell me anything you shouldn't. I'm asking whether you've seen the same."
        menu:
            "Tell her what you know.":
                mc "She's in the cooking room before six. She doesn't want to go home. I think things are bad there, and I don't know how bad."
                $ n10_staff = "told"
                $ nb_natsuki_adult = True
                $ noticed += 1
                $ aware += 0
                english_teacher "Thank you. That was a hard thing to say, and you said it plainly. I'm going to take it to someone whose job this is. Today. You've done the right thing, and it won't be held against her."
                "She says it with such steady, level conviction that the word 'trust' comes into my head as a physical thing, like a handrail."
            "Say you haven't seen anything.":
                mc "I haven't really noticed. She's just keen, I think."
                $ n10_staff = "denied"
                $ control += 1
                english_teacher "Mm. Perhaps. If you ever do, my door's always unlocked, and so is a lot of other people's."
                "I hate how easy it was to say. I hate that she lets me off. I carry the signs the rest of the way with my face hot."
            "Say you need time to think.":
                mc "I think I need to think about what I say. I don't want to make it worse for her."
                $ n10_staff = "waited"
                english_teacher "That's honest, and it's fair. 'Worse' is the thing that frightens everybody. It's why most people say nothing. Let me tell you a secret. Saying nothing is usually worse."
    english_teacher "One more thing. Tell her the counsellor's door is open on Friday. Not a summons. A door. Tell her there's a kettle."
    $ afr_cameo_hide("english_teacher")
    $ n10_who = afr_most_neglected_except("natsuki")
    $ n10_whoname = afr_gname[n10_who]
    "As I deliver the signs I notice that [n10_whoname] is standing outside the stage door, perfectly still, a program in her hand."
    if n10_who == "sayori":
        show sayori 1a zorder 2 at t11
        "Sayori's got a roll of tape round her wrist like a bracelet. She sees me looking, and waves with her whole arm, and I'm fairly sure she's been waving at a corridor for ten minutes."
        s 1a "Hi. I've got all the tape. I feel a bit important. Are you busy? You look a bit busy."
        "There's a fraction of a pause before 'busy'. The kind a person leaves when they're trying not to ask for anything."
    elif n10_who == "yuri":
        show yuri 1a zorder 2 at t11
        "Yuri's holding a stack of programmes against her chest the way you hold a flotation aid. When she sees me looking she nods, once, very quickly, and then studies the floor as if it's recently become interesting."
        y 1u "Um. I'm sorry, I'm not following you. I'm just... standing near where you walk. It's a good spot."
    elif n10_who == "monika":
        show monika 1a zorder 2 at t11
        "Monika's tucked into the shadow of the stage door, clipboard under one arm, watching the whole corridor like someone checking a stage plot. She sees me, and her smile arrives at exactly the right moment, and I think, though I can't be sure, that she's rehearsed it."
        m 1b "Good morning. I hope the carrying's going well. I just wanted to... check you'd got the right signs. That's all."
    else:
        show natsuki 1c zorder 2 at t11
        "Natsuki's leaning against the door with her bag at her feet, glaring at a poster of last year's festival as if she's been personally slighted by it."
        n 1c "Don't look at me. I'm waiting for the hall to open. It's not that I wanted to see if you were coming."
    hide sayori
    hide yuri
    hide monika
    hide natsuki
    "I can't be in two places. I stand there a moment, a stack of signs in my hands, and then someone calls my name from the far end of the hall."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# The club room: cupcake trials, and a dry run of the stall.
# ---------------------------------------------------------------
label n10_clubroom:
    scene bg club_day
    with dissolve_scene_full
    play music t3
    call club_room_look(3, True)
    "By lunch, Natsuki has colonised the club room. She's set up a trestle table under the window and laid it in tiers, like a tiny, furious wedding cake shop. There's a hand-drawn menu on the wall, a little manga rabbit pointing at each price."
    show natsuki 1c zorder 2 at t11
    "She's standing in the middle of it with a clipboard she's definitely stolen from Monika, ticking things off with a pencil she bites."
    n 1c "Right. Taste test. You're the least picky person I know, so you're a terrible judge. But you'd, you'd tell me if something was actually bad. Probably. So."
    "She holds out six cupcakes, one at a time, with the grave ceremony of a magician. I eat them. They're all wonderful. I say so, and she tuts at me with her whole face."
    menu:
        "\"They're perfect. Don't change a thing.\"":
            mc "They're perfect. Honestly. I wouldn't change any of them."
            $ attend("natsuki", 1)
            n 1g "You always say that. It's useless. How am I supposed to improve?"
            "But she writes something on the clipboard, with a little extra flourish, and I'm almost sure it says 'GOOD'."
        "\"The coffee one's too sweet.\"":
            mc "The coffee one's a bit too sweet. It could take a pinch of salt."
            $ attend("natsuki", 2)
            n 4w "I KNEW IT. I knew it! I said it to the hob and the hob didn't listen!"
            "She scribbles furiously. When she looks up, her whole face is lit, and then she notices, and tries to put it out. Somebody's finally told her the truth about her cake, and I think it might be the best thing that's happened to her all week."
        "\"Which one's your favourite?\"":
            mc "Which one's your favourite? Not which one's best. Which one do you like?"
            $ noticed += 1
            n 1l "That's a weird thing to ask. Nobody asks that."
            n 1c "...The lemon. With the little face. It's the one my mum used to make. Not the face. The lemon. I think. I might have invented that."
            "She puts the lemon one in my hand, and curls my fingers round it, and takes her own hand away quickly."
    $ n10_who2 = afr_most_neglected_except("natsuki")
    if neglect[n10_who2] >= 2 and renpy.random.random() < 0.7:
        "Somebody barges through the door without knocking."
        hide natsuki
        call neglect_interrupt("natsuki", n10_who2)
        $ n10_argued = True
        scene bg club_day
        with dissolve_scene_full
        show natsuki 1c zorder 2 at t11
        "When it's over, there's a cupcake on the floor, face-down. Natsuki crouches to pick it up. She doesn't say anything for a long time."
        n 1l "Doesn't matter. I made loads. I always make too many. It's a thing."
        "She wraps the ruined one in a napkin and puts it in the bin very carefully, as though it could still feel it."
        $ attend("natsuki", 1)
    else:
        "For the rest of the lunch hour we plan the stall: who stands where, which sign goes on which stand, how not to be in the queue yourself. She delegates like a general, and I carry things."
    hide natsuki
    return

# ---------------------------------------------------------------
# Her festival poem: the first draft.
# ---------------------------------------------------------------
label n10_poem:
    scene bg club_day
    with dissolve
    show natsuki 1g zorder 2 at t11
    "The room empties out in the afternoon. By four it's just the two of us and the long gold light on the cupcake stands. She's been very quiet for a while, and now she takes a piece of lined paper out of her blazer and smooths it flat on the desk with the heel of her hand."
    n 1g "It's the festival poem. It's a first draft. If you tell me it's good I'll know you're lying, so don't."
    "She pushes it across. Her handwriting is small and square. There are two lines crossed out so hard they've torn the paper."
    call afr_poem("natsuki", "Twenty Minutes", "It takes twenty minutes\nto walk from the school gate\nto the green door.\n\nI know because I've timed it\nslow, and fast,\nand the way where I don't look at anything.\n\nSomeone once said they'd come back\nand I counted the minutes,\nand there were more than I had numbers for.\n\nNow I make small things\nthat rise, or don't.\nI put them on a shelf.\nI leave a gap.\n\nIf you're reading this:\nthe gap is not for you.\nIt's for the person I'll be\nwhen I stop counting.")
    "I read it twice. The second time I read it with my hand over my mouth, because I don't trust my face."
    $ n10_poem_line = "the gap is not for you"
    n 1c "Well?"
    menu:
        "\"The last verse. Is it for me?\"":
            mc "'The gap is not for you.' Who is it for?"
            $ n10_poem_reply = "gap"
            $ attend("natsuki", 1)
            n 1l "It's for... I don't know. Her. Me. The one that isn't scared. I wrote it down in a sort of a trance and then I looked at it and thought, that's a stupid, soppy thing."
            n 5s "But I'd like to be her. I think. If she's allowed."
        "\"Read it on stage. Exactly like that.\"":
            mc "Read it on stage. Exactly like that. Don't change a word."
            $ n10_poem_reply = "stage"
            $ attend("natsuki", 2)
            n 1g "Even the minutes bit? That's. That's my house. That's the walk."
            mc "Especially the minutes bit."
            n 1l "...Okay."
            "She presses the heel of her hand under one eye, quickly, like someone wiping a window."
        "\"The crossed-out lines. What did they say?\"":
            mc "The lines you crossed out. What did they say?"
            $ n10_poem_reply = "crossed"
            $ noticed += 1
            n 1g "...That's the bit I'm not reading to anyone. Not even you."
            "She looks at the torn place on the paper instead of at me."
            n 1l "One was about her. The other was... him. I couldn't leave them in. They were true. That's worse than mean."
            "She takes the page back and folds it exactly in half and puts it in the inside pocket of her blazer, against her heart, and pats it twice."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Thursday: the dress rehearsal.
# ---------------------------------------------------------------
label n10_rehearsal:
    scene bg festival_stage
    with dissolve_scene_full
    play music t3
    $ n10_present = [g for g in girls if g not in left_girls]
    "The rehearsal runs late, and nobody minds. There's a feeling in the hall like the end of a long exam, when everyone's too tired to worry any more."
    $ afr_cameo("english_teacher", "uniform", "neutral", "left")
    english_teacher "Right. Three minutes each. Natsuki, you're last, because I'd like us to end on a high. Sayori, you're first."
    $ afr_cameo_hide("english_teacher")
    if "sayori" in n10_present:
        show sayori 1a zorder 2 at t11
        "Sayori reads a short, sunny poem about a cloud shaped like a mitten, and halfway through she forgets her place and starts again, laughing, and the whole hall laughs with her. It's the warmest thing I've seen all week. She gives a little bow to the empty rows."
        hide sayori
    else:
        "Sayori's name is called. She doesn't stand. She's in the second row, looking at the door I came in by, and when I look back she looks at her shoes as if she'd been looking at them the whole time."
    if "yuri" in n10_present:
        show yuri 1a zorder 2 at t11
        "Yuri goes second. Her paper rattles against the microphone, and she holds it down with her other hand, and then, in the middle of the first line, forgets to be afraid. The hall goes quiet in a way that has nothing to do with manners."
        hide yuri
    else:
        "Yuri's name is called. She stays where she is, book closed, looking at the place I stand and not at me. It is a thin difference. She is working hard at it."
    if "monika" in n10_present:
        show monika 1a zorder 2 at t11
        "Monika runs the cues from the wings, and when it's her turn, she reads for exactly three minutes, flawless and unreadable. In the pause at the end, I see her glance at the dark above the stage door, and look away."
        hide monika
    else:
        "Monika doesn't take the cues. She stands in the wings with empty hands, watching the place I am, and she looks away the second I notice. The lights take four attempts without her."
    if left_girls:
        call afr_left_cling("natsuki")
    show natsuki 1c zorder 2 at t11
    "Natsuki walks out last, small and square-shouldered on the big old stage. She stands at the microphone for what feels like a full minute without speaking. Then she takes a breath so deep I can see it in her shoulders."
    if n10_poem_reply == "stage":
        "She reads it. Exactly as written, the walk, the minutes, the gap. Her voice cracks on 'green door' and she doesn't stop. When she's done, the hall is silent for three full seconds before Ms. Hayashi, in the front row, starts to clap, very slowly, with the stopwatch still in her hand."
        n 1l "...That was fine. It was fine. Don't make a thing of it."
        $ n10_read_poem = True
    elif n10_poem_reply == "crossed":
        "She reads it, but she skips the last verse, and I can see her skip it. Her eyes jump. She finishes on the minutes and says, 'That's it,' and steps back, and I'm the only one in the hall who knows how much is missing."
        n 1g "It's a draft. Don't look at me like that."
        $ n10_read_poem = False
    else:
        "She reads something else. It's shorter, and funnier, and it's about a cupcake that won't rise. It's very good. It isn't the one she showed me, and she doesn't look at me once while she reads it."
        n 1c "That's the one. That's the festival one. The other one was just a draft."
        $ n10_read_poem = False
    if n10_staff == "told":
        "As people drift towards the doors, I see Ms. Hayashi talking to Natsuki, low and brief and nothing like a lecture. Natsuki's arms are crossed. She isn't backing away. She nods once, and Ms. Hayashi touches the back of the chair next to her, not Natsuki, just the chair, and goes."
        n 1l "She said there's a kettle. On Friday. She said it like it was a big deal. It's a kettle."
        mc "It's a good kettle."
        n 1g "You don't know that. You've never seen it."
        mc "I've got a feeling."
        "She looks at me for a long moment. Then she snorts, once, and it's the best laugh I've heard all day."
    if neglect["natsuki"] >= 3:
        "As the hall empties, I notice she's lingering. She straightens a chair that doesn't need straightening, and another. She's waiting for something. It takes me too long to realise it's for me."
    hide natsuki
    stop music fadeout 2.0
    return
label n10_eve:
    scene bg cooking_room
    with dissolve_scene_full
    play music t7
    "The night before the festival, every light in the cooking room is on. I can see it from the end of the corridor, a yellow square of warmth in a long dark building, with steam on the windows and the faint, deep smell of baking that seeps out under the door."
    "I knock. Nobody answers. I try the handle, and it opens."
    show natsuki 1c zorder 2 at t11
    "She's in the middle of the room, with her sleeves rolled to the elbow and flour to the wrists, surrounded by trays. There must be a hundred cupcakes. They're on every surface. They're on the windowsills. They're lined up along the floor in neat rows, each with a tiny, careful face."
    "She doesn't look up. She's piping a cat's whiskers with a steady, sure hand, and the tip of her tongue is between her teeth."
    n 1c "You're late. It's eleven. I've done sixty-two."
    mc "You've done a hundred and four."
    n 1g "...I've done sixty-two. I counted. It's sixty-two."
    "She puts the piping bag down very carefully. She looks at the trays, and her mouth tightens, and I watch her do the count in her head, and get a different answer, and not like it."
    n 1l "Well. It doesn't matter. They're all for tomorrow."
    "She picks up the bag again. Her hand's shaking. It's so fine a tremor that it only shows in the icing, a tiny wobble in each curved line."
    mc "Have you slept?"
    n 4w "That is NOT the question! The question is whether you're going to stand there like a lamp, or make yourself useful!"
    "She hands me an apron, with the same fierce impatience she'd use to throw a punch. I put it on. It's pink, with a frill. She watches me do it, and her mouth does something complicated, and she turns away fast."
    "We work for a long time. She teaches me to pipe a face. I make eleven bad ones, and she puts the worst on a plate and labels it 'HIS' in felt-tip. By midnight we've found a rhythm, and the room is warm, and it's very quiet except for the tick of the oven."
    n 1l "Can I tell you something? It's nothing."
    mc "Sure."
    n 1g "I made a list. A few weeks ago. I was angry, and I just wrote it, and I put it in my bag and forgot."
    n 1c "I found it today. I think I've been carrying it. I want to show you. But you can't say anything. If you say anything I'll throw this at you."
    "She holds up a piping bag, as a warning. Then she reaches into the front pocket of her apron and draws out four little cards. They're index cards, the kind you use for revision, each one with a name written in neat angry capitals, and a small drawing of a jar."
    $ n10_saw_cards = True
    "On the first it says 'SAYORI'. On the second, 'YURI'. On the third, 'MONIKA'. On the fourth, I read my own name, and underneath it, in smaller, shakier letters, 'SAVE 2.'"
    n 1g "It's a thing I do. At home. If something's good I put it in a jar. So it doesn't get used up. So nobody can, it's just so it's there. And I couldn't fit you in a jar, so. Cards."
    n 1l "I thought if I labelled everyone I'd know where they were. That it'd stop the counting. It didn't."
    menu:
        "Tell her you're not a jar, but you're not going.":
            mc "I'm not a jar, Natsuki. But I'm not going anywhere."
            $ n10_stance = "share"
            $ attend("natsuki", 2)
            n 1g "...That's not an answer."
            mc "It's the only true one I've got."
            n 5s "...Fine. It'll do."
        "Ask her to tear them up.":
            mc "Will you tear them up? Not because they're wrong. Just so you don't have to carry them."
            $ n10_stance = "share"
            $ attend("natsuki", 1)
            $ aware += 1
            n 1g "...I can't. If I tear them up, I won't know where everyone is."
            "She slips them back in her pocket. She doesn't say no. She doesn't say yes. She says, 'Maybe later.' I think that's more than I deserved."
        "Say you'll let her keep them. If it helps.":
            mc "Keep them, if it helps. I don't mind being on a card."
            $ n10_stance = "keep"
            $ control += 2
            n 1l "...You mean that."
            "She looks at me with an odd, hungry relief, and I realise, with a small cold drop, that I may have said exactly what she wanted to hear, and not what was true."

    call afr_meter_flash(1.1)
    "The oven clicks. The lights dim, once, and come back. And there's a flat grey panel hanging in the steam over the trays, with rows of numbers, flickering, and a fifth row, much smaller than the rest, that keeps counting up."
    show natsuki 1g zorder 2 at t11
    "Natsuki sees it. She doesn't scream. She looks at it the way she looks at a recipe that's gone wrong: head on one side, and her mouth set. She puts down her piping bag."
    n 1g "That's not mine. That wasn't in the plan."
    n 4w "Hey. HEY. You. The big one. I know you're there. I'm sick of being counted!"
    "Her voice rings off the steel. She's pointing straight through the ceiling, at nothing, and her whole small body is trembling. I think it's fury, and I think it's fear, and I can't tell which is winning."
    n 1c "I've been very good. I've been so, so good. I made the shelf. I made the cakes. I left room. And you still keep... you keep taking them off. One at a time."
    call afr_crack("I am sorry. I did not mean to count you.")
    "The words hang in the air, in that flat wrong font, and they're gone before I can finish reading. Natsuki doesn't blink."
    n 1l "...That's not good enough. But thanks for saying it."
    hide natsuki

    "Her phone buzzes against the metal tray. She looks at the screen, and the colour leaves her face in one clean movement, like a tide going out."
    n 1l "It's Dad."
    "She takes it into the corner, and turns her back. I don't mean to hear. His voice carries anyway, because it's so quiet. That's what's wrong with it. It's very quiet and very even, the voice of someone who has never had to raise it."
    natsuki_dad "It's after midnight. Where are you."
    n 1l "School. It's the festival tomorrow, I told you, I said I'd... yes. Yes. I'm coming."
    natsuki_dad "Twenty minutes."
    "The call ends. She stands there with the phone against her chest for a long time, and when she turns round she's put her face back on, in the way people do, one piece at a time."
    n 1c "I have to go. Twenty minutes. It's fine. It's just that he worries."
    menu:
        "Say you can walk her home.":
            mc "I can walk you. It's on the way to nowhere, but I'll do it."
            n 1l "No. Please don't. If he sees someone... no. It's fine."
        "Tell her she doesn't have to pretend with you.":
            mc "You don't have to say it's fine. Not to me."
            $ attend("natsuki", 1)
            n 1l "I know. That's... I know. I can't talk about it right now. Not here."
        "Say nothing, and hold the door.":
            "I pick up her bag and hold it out. She takes it, and her fingers press against mine for half a second, hard, then let go."
    "A step in the corridor. Then a knock, light and rapid. The door opens, and Monika's there, in her coat, with her breath still visible, as if she's come in from far away."
    show monika 1a zorder 2 at t11
    m 2b "Sorry. I saw the light, and I thought someone ought to be here. It's so late."
    "She looks at the cupcakes, hundreds of them, and her face does something I haven't seen it do. For a moment she looks truly, helplessly moved."
    m 1b "Oh. Natsuki. These are lovely. Every single one."
    n 1c "Don't be nice to me. I'll cry. I've not got the time."
    m 2a "I'm not being nice. I'm being accurate."
    "It's very quiet. Natsuki's looking at the floor. Monika's looking at Natsuki, and at me, and at the small grey panel which is already fading. She doesn't say anything about it. She doesn't have to."
    m 1a "Come on. I'll see you to your door. It's twenty minutes, if we leave now."
    n 1l "...You don't have to."
    m 2a "I know."
    "They go out together. Monika holds the door, and doesn't look back at me, and I think that's a kindness. I think she knows more about that house than I do."
    hide monika

    scene bg residential_day
    with wipeleft_scene
    "I carry six trays home, in two boxes, on the last bus, with the windows steamed. I eat one on my doorstep at one o'clock in the morning. It's lemon. There's a little face on it, and it looks cross."
    "On the lid of the box, in tiny angry capitals, someone's written: 'THE SPARE IS IN THE FRIDGE. DON'T GET ANY IDEAS.' Underneath, smaller, with a wobble: 'Thanks for staying.'"
    stop music fadeout 3.0
    return

# ---------------------------------------------------------------
# The night before. Messages, and a step in the cold.
# ---------------------------------------------------------------
label n10_night:
    scene bg bedroom
    with dissolve_scene_full
    play music t6
    "My phone buzzes at ten past two. I'm lying on my back, not asleep, counting the cracks in the ceiling, and when I pick it up the screen is so bright it makes me wince."
    "It's from her. There's no name on it, just a small pink cupcake emoji she's put in her own contact, and then, below it, a message that's been typed and deleted so many times that the little 'typing' dots have appeared and vanished in front of me, over and over."
    "'you awake'"
    mc "Yes."
    "'ok. dont make it a thing.'"
    "'im on the step. not the front step. the back. theres a bit of the yard you can sit on if you dont turn the light on.'"
    "'hes asleep. he passed out at nine. its fine. i just cant be inside right now. the walls are too close'"
    menu:
        "Ask if she's safe tonight.":
            mc "Are you safe? Honestly. Just for tonight."
            $ n10_night_safe = "asked"
            $ attend("natsuki", 1)
            "'yes'"
            "'i mean it. hes out. he wont wake up till about ten. i know the pattern. i know which nights are which.'"
            "'thats the horrible part. i know the nights'"
        "Say you'll stay on the line.":
            mc "I'll stay on if you want. Call or text. Whatever's easiest."
            $ n10_night_safe = "stay"
            $ attend("natsuki", 2)
            "'texting. i cant talk in case.'"
            "'but stay. dont go. just be on the other end.'"
        "Say you could come over.":
            mc "I could come over. It's two in the morning, but I could be there in half an hour."
            $ n10_night_safe = "come"
            $ control += 1
            "'NO'"
            "'no. no no. please dont. if he sees someone at the door he'll'"
            "'...sorry. i didnt mean to shout. in text. you cant shout in text'"
    "A pause. I lie there, holding the phone in both hands, as if it could slip."
    "'can i tell you what she said? my mum. i never say it out loud.'"
    mc "Yes."
    "'she woke me up in the night and she was whispering and she said we were leaving. i was eight. i had my shoes on the wrong feet. she said she'd come back for me. she said it twice. i swear i'll come back. she said that.'"
    "'it wasnt true. i dont think she meant to lie. i think she thought it was true when she said it. thats what i cant forgive. that she believed it.'"
    "'and every time someone says theyll stay theres a voice going i swear i swear. her voice. i hate it. so i test you. cupcakes at four in the morning. counting the shelf. writing you on a card. like youre a thing i can check'"
    "I read it three times. It's the longest message she's ever sent me. I don't think anything I type is going to be big enough, but I can't tell if that means I shouldn't type."
    menu:
        "\"I'm not her. And you're allowed to test me.\"":
            mc "I'm not her. And you're allowed to test me. I'd rather be tested than doubted in silence."
            $ attend("natsuki", 2)
            $ n10_text_reply = "test"
            "'...youre allowed to be a bit offended'"
            "'im not though. thats the weird thing. i thought id be mad'"
        "\"She was frightened. That's not the same as lying.\"":
            mc "She was frightened, Natsuki. I think that's different from lying. It still hurt you. It can be both."
            $ attend("natsuki", 1)
            $ aware += 1
            $ n10_text_reply = "both"
            "'its both. yes. thats exactly it. i never had the word. both.'"
            "'idiot. how do you know that'"
        "\"Would you tell Ms. Hayashi's kettle person this?\"":
            mc "Would you tell this to the person with the kettle? On Friday? You don't have to. I think you'd be listened to."
            $ noticed += 1
            $ n10_text_reply = "kettle"
            "'maybe. i dont know. i havent said it to anyone. i just said it to you at two in the morning on a phone like a coward'"
            mc "It's not cowardly. It's practice."
            "'...maybe'"
    "The dots come and go again. The house is silent around me, and across the city, in a small yard in the dark, I picture a girl in an oversized hoodie sitting on a cold step with a glowing screen against her cheek. I think I can guess how she's holding it."
    if keepsakes["natsuki"]:
        $ n10_keep = keepsakes["natsuki"][0]
        "'did you keep [n10_keep]. i saw you put it in your blazer. dont lie'"
        mc "Yes. I've got it right here."
        "'ok. good. dont lose it. its the only one i dont have a spare of'"
    "'big day tomorrow'"
    "'i might be sick. or i might be fine. i cant tell the difference any more'"
    "'will you sit near the front. so i can see you. not like in a creepy way. like a lighthouse'"
    mc "Front row. Dead centre. I'll bring a flag."
    "'dont you dare'"
    "'goodnight'"
    "'...thank you for answering'"
    "The screen dims. I put it face-up on the pillow and stare at it, until the dark gets into the room, and sleep takes me without asking, somewhere between one breath and the next."
    call afr_meter_flash(0.9)
    "My last thought, before I go under, is that the little line of text at the top of the screen has changed. It no longer says her name. It says a number, and the number is one more than it was yesterday."
    stop music fadeout 3.0
    return
