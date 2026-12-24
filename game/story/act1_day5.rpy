# Act 1, Day 5 - Saturday: a day away from school, answered by message

default d5_n_help = ""
default d5_s_slept = False
default d5_y_felt_cold = False
default d5_m_asked = ""
default d5_answered = []

init python:
    def afr_d5_messages():
        # Lines from each girl, shaped by what really happened on Day 4 and by who has been left waiting.
        msgs = {}
        s = ["Sayori: morning. its saturday. nobody needs us anywhere, which is my favourite kind"]
        if d4_chosen == "sayori":
            s.append("Sayori: thank you for the posters. the one i coloured in is still on my desk. i keep checking its real")
        elif neglect["sayori"] >= 2:
            s.append("Sayori: no pressure. i just wanted to be the first one, in case nobody else wrote")
        msgs["sayori"] = s
        n = ["Natsuki: if you're awake, I'm at the store. not for any reason. I ran out of sugar"]
        if d4_chosen == "natsuki":
            n.append("Natsuki: the test batch is in the freezer. don't read into that")
        elif neglect["natsuki"] >= 2:
            n.append("Natsuki: it's fine if you're busy. I'm just saying where I am. in case")
        msgs["natsuki"] = n
        y = ["Yuri: Good morning. Sorry, is it too early? I'm at the bookshop by the station. I can go quiet if you're asleep"]
        if d4_chosen == "yuri":
            y.append("Yuri: I keep thinking about the lanterns. They were crooked. I couldn't bring myself to fix them")
        elif neglect["yuri"] >= 2:
            y.append("Yuri: You don't have to reply. I just didn't want to be something you forgot to answer")
        msgs["yuri"] = y
        m = ["Monika: Good morning! I'm at the cafe on Mill Street going over the festival plans, if you'd like some company. No pressure at all"]
        if d4_chosen == "monika":
            m.append("Monika: I had a lovely time yesterday. I've kept the timetable exactly as we left it")
        else:
            m.append("Monika: I've kept the chair by the window free. I'm not saving it for anyone")
        msgs["monika"] = m
        order = list(girls)
        renpy.random.shuffle(order)
        order.sort(key=lambda g: -attention[g])
        out = []
        for g in order:
            out.extend(msgs[g])
        return out

label act1_day5:
    stop music fadeout 1.0
    scene bg bedroom
    with dissolve_scene_full
    play music t2
    "The phone wakes me before the light does. It takes three tries to work out which way up it goes."
    "Saturday, it says. The date beside it is two days further along than I expected. I check the lock screen again, and it still says it."
    "Nobody in the house mentions it, because nobody in the house is up. I decide this is a normal kind of mistake, the sort a phone makes."
    "Messages are waiting, a bunch of them, arriving a few seconds apart as if each had been waiting for the one before to stop."
    $ d5_msgs = afr_d5_messages()
    $ d5_i = 0
    while d5_i < len(d5_msgs):
        $ d5_m = d5_msgs[d5_i]
        "[d5_m]"
        $ d5_i += 1
    "I can answer all of them. Just not in the same hour, and I can't tell which of them will notice the order."
    call club_hub(5, 2, "Who do I answer first?", "text")
    $ d5_answered = list(visited)

    scene bg bedroom
    with dissolve_scene_full
    play music t2
    "By evening the house smells of someone else's cooking, and my phone has gone quiet. It's a loud sort of quiet."
    if "sayori" not in visited:
        "Across the gap, Sayori's light is on. She is at the window with her phone held against her chest, and she doesn't look up. I don't know if she's waiting or if she's decided not to."
    else:
        "Across the gap, Sayori's light is on. She's at her window, doing something very slowly with a mug."
    "The clock on my desk says nine. The phone says nine. Outside it still looks like four in the afternoon."
    call flicker
    "When I look again, it's dark. I decide I'm tired."
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    return

# ---------------------------------------------------------------
label d5_sayori:
    scene bg sayori_house_out
    with wipeleft_scene
    "I text her back, and before I can lock the screen her front door opens. She must have been standing behind it."
    show sayori 1b zorder 2 at t11
    "She is in a cardigan buttoned one hole off, holding a little purse in both hands, like a small, serious animal. She sees me, and her whole face has to restart."
    s "Hi. That was quick. I wasn't waiting. I was... near the door."
    mc "Bakery?"
    "I don't know why I say it. She just looks like someone who's about to ask."
    s 4a "Bakery."
    scene bg bakery
    with wipeleft_scene
    "The bakery is nearly empty. Sunlight lies across the counter in a long bar, and the buns behind the glass have that polished look that only happens in the first hour. The woman at the till doesn't look up from her crossword."
    show sayori 4a zorder 2 at t11
    "Sayori walks the length of the counter with her hands behind her back, as you do in a museum, reading every label as though it might be a clue."
    s "I always buy the same thing, and then I look at all the other things and feel bad."
    mc "You could try one of the others."
    s 1a "That feels like cheating on the first one."
    "She says it so seriously that I can't tell whether it's a joke. I'm not sure she can either."
    menu:
        "Buy her the usual.":
            mc "I'll get the usual. You can look at the others for free."
            $ attend("sayori", 2)
            s 1h "Oh. That's... okay. That's actually really nice. Thank you."
            "She holds the bun in both hands for a second, like a hot mug, and then she remembers it's meant to be eaten."
        "Pick something new for her.":
            mc "Close your eyes. I'll choose."
            $ attend("sayori", 2)
            s 1l "Okay. But I'm going to be brave about it."
            "She screws her eyes shut so tightly that her whole nose wrinkles. I point at the bun with the strawberry on top, and the woman at the till slides it across without a word."
            s 4a "Strawberry. I knew it. I could tell by how you were breathing."
    scene bg bakery
    with dissolve_scene_full
    "We sit on the low bench by the window to eat. The window is the kind that makes the street look like a picture of itself."
    show sayori 1a zorder 2 at t11
    s "Weekends are weird. Everything goes quiet, and I notice more."
    mc "Is that bad?"
    s 1x "Not bad. It's like when someone turns the telly off and you hear the fridge."
    "She goes quiet. Her bun is only half eaten, and she's turning it round and round in its paper."
    if attention["sayori"] >= attention["natsuki"] and attention["sayori"] >= attention["yuri"] and attention["sayori"] >= attention["monika"]:
        s 1b "You keep picking me. I keep waiting for someone to say it's too much."
        mc "Is it?"
        s 4a "No. I just like to check."
    else:
        s 1b "You don't have to stay long. Other people have probably asked you things."
        mc "I'm here. That's the thing I picked."
        s 4a "Okay. I'll try and be a good thing to have picked."
    "Her head tips, very slowly, toward my shoulder, and stops an inch short. Her eyes have gone heavy."
    menu:
        "Let her sleep.":
            $ d5_s_slept = True
            $ attend("sayori", 2)
            "I don't move. She doesn't say anything, and a moment later her head comes to rest, light as a coat someone has hung up."
            "The sun creeps along the floor. The clock above the door says ten past. I look away, and I look back, and it says ten past."
            "The woman at the till glances over, and her face softens, and she goes back to her crossword without a sound."
            "When Sayori wakes, she does it in stages, and the last stage is horror."
            s 1l "I'm so sorry! I do that. It's not you. I mean, it is you, but only because you're warm."
            mc "It's fine. You needed it."
            s 1h "...Yeah. I think I did."
        "Wake her gently.":
            $ attend("sayori", 1)
            mc "Sayori. Did you want your bun?"
            "She jolts, and then smiles, which is something she's good at doing before she's awake."
            s 1l "I wasn't asleep. I was thinking with my eyes closed."
            "It's not true, but it's a small, dignified lie, and I let her have it."
    scene bg bakery
    with dissolve_scene_full
    "We leave while the light is still doing its slow slide. As the door swings shut behind us, the bell over it rings twice."
    show sayori 1a zorder 2 at t11
    "Sayori stops with one foot still over the threshold, and her face goes oddly careful."
    s 1b "It did that yesterday."
    mc "We weren't here yesterday."
    s 1g "No. I know. That's what's funny."
    call flicker
    $ noticed += 1
    hide sayori
    return

# ---------------------------------------------------------------
label d5_natsuki:
    scene bg store_aisle_day
    with wipeleft_scene
    "The store smells like floor cleaner and the warm end of the lunch shelf. I find her in the baking aisle, which in a shop this size is about four metres long and mostly flour."
    "She is carrying a basket in both arms because the handle has snapped, and she hasn't noticed that it's the most obviously guilty basket in the building: sugar, butter, flour, and one slim paperback pushed down between the bags like a spy."
    show natsuki 1c zorder 2 at t21
    "Then she sees me, and every part of her stops at once."
    n 4b "You! No. Not you. I mean, why are you here?"
    mc "You messaged."
    n 1l "I said where I was. I didn't say come."
    "Her ears have gone pink. She turns the basket very casually, so the paperback faces the shelf."
    $ afr_cameo("store_clerk", "uniform", "neutral", "right")
    "At the till, a tired-looking clerk watches us over the scanner with the patience of someone who has seen this kind of conversation before."
    store_clerk "Back again, are we? That's twice since yesterday. Same basket."
    n 4w "It is not the same basket! It's a basket. They're all the same."
    "She says it to the clerk, but her eyes check my face to see whether I caught 'since yesterday'."
    mc "I thought yesterday was school."
    n 5s "It was school. I wasn't here yesterday."
    $ afr_cameo("store_clerk", "uniform", "confused", "right")
    store_clerk "Funny. I could've sworn."
    "She shrugs and goes back to her scanner. I'm fairly sure she wasn't joking, and fairly sure she'd have a reason for being sure."
    "At the till Natsuki sets everything down and goes through her pockets. She goes through them again. She's a few coins short, and I can see the exact moment she decides she'd rather put the butter back than ask."
    menu:
        "Quietly cover the difference.":
            $ d5_n_help = "pay"
            $ attend("natsuki", 2)
            "I slide the coins on the counter while she's still staring at the butter. She looks at them. She looks at me."
            n 4w "I didn't ask you to! I'll pay you back. I mean it. Don't smile."
            mc "I'm not smiling."
            n 1l "You're doing the thing where you aren't smiling on purpose."
            "She doesn't speak again until we're outside, and she is holding the bag a little too tightly."
        "Offer to carry the bag.":
            $ d5_n_help = "carry"
            $ attend("natsuki", 2)
            mc "Want me to take that? It's heavy, and your basket's broken."
            n 5g "It's not heavy. It's fine. I can—"
            "She hears herself, and her shoulders drop a centimetre."
            n 1l "Fine. But I'm keeping the manga. You don't get to hold the manga."
            "I take the bag. She watches me do it as though she expects it to be a trick."
        "Pretend you didn't notice.":
            $ d5_n_help = "leave"
            $ ignored += 1
            "I look at a rack of chewing gum with great interest. I hear the butter go back on the shelf, and the small, flat sound of her not saying anything."
            n 5s "...Right."
            "She pays for what she can. I don't look up until she's finished, and I'm not sure which of us I've just protected."
    $ afr_cameo_hide("store_clerk")
    scene bg store_day
    with wipeleft_scene
    show natsuki 1c zorder 2 at t11
    "On the pavement outside, she stops and turns to me, holding her bag the way you'd hold something someone might try to take."
    n 1c "Don't tell the others I come here on Saturdays. They'd turn it into a club event with a sign-up sheet."
    mc "I won't."
    n 5g "...Good. And you're allowed to go now. That's not me kicking you out. It's just... a fact about the pavement."
    "She doesn't walk away. She stands there another few seconds, fiddling with the strap, as if the pavement might change its mind."
    hide natsuki
    return

# ---------------------------------------------------------------
label d5_yuri:
    scene bg bookshop
    with wipeleft_scene
    "The bookshop is so quiet that the bell over the door seems rude. The only other person is Yuri, at the end of a long shelf, reading a spine and not touching it."
    "She hasn't noticed me. She tilts her head slightly, as if the spine had said something."
    show yuri 1a zorder 2 at t11
    "I wait until she exhales before I come closer. She startles anyway, and puts something behind her back with the guilty speed of a child."
    y 1s "Oh! Sorry. Hi. I didn't hear you. I was— nothing. I wasn't doing anything."
    mc "What's behind your back?"
    y 2a "It's nothing important. It's just two copies of the same book."
    "She brings them round like evidence. They're identical, cloth-bound, a little worn at the corners."
    y 3a "One's to read. One's to keep clean. My dad used to... it's silly. A book that's never opened isn't really a book."
    "She says it fast, and then looks at the floor. I think 'dad' was a slip."
    menu:
        "Ask which one is the clean one.":
            mc "Which one is the clean one?"
            $ attend("yuri", 2)
            y 1u "Whichever one I don't open. I haven't decided yet. It's harder than it sounds."
            "She holds them side by side and frowns, and for the first time since I walked in she looks completely comfortable."
        "Say you'd read the worn one.":
            mc "I'd read the worn one. It's had more practice."
            $ attend("yuri", 2)
            y 2v "Oh. That's... that's exactly what he would've said."
            "She pulls her sleeve down over her hand, and the little smile she gives the books isn't for me."
        "Ask about her dad.":
            mc "You said your dad. Was that his rule?"
            $ attend("yuri", 1)
            y 3f "I'm sorry. I didn't mean to bring that up. It's not a... it's not a sad story. Mostly."
            y 1a "Can I tell you another time? When it isn't a shop?"
            mc "Of course."
    scene bg bookshop
    with dissolve_scene_full
    "She leads me toward the back wall, past a rack of calendars, and then she stops with her hand lifted, not quite touching the plaster."
    show yuri 2a zorder 2 at t11
    y 2a "Can you do something odd? Put your hand here. Not on the wall. Near it."
    "I do. The air is cold, like the inside of a fridge, in a strip no wider than my palm."
    y 3a "The shop's longer at the front than the back. I paced it on Tuesday. The shelves behind this wall go nowhere."
    y 2v "I think it's a seam. I think it's the same one as the clubroom. It follows me, a bit, wherever I go."
    menu:
        "Hold your hand there, and say you feel it.":
            $ d5_y_felt_cold = True
            $ noticed += 1
            $ attend("yuri", 2)
            mc "It's cold. You're right. It's really cold."
            "Her breath catches, and she looks at my hand as if I'd put something precious on the table."
            y 1u "Thank you. Nobody's ever said that. They say it's the air conditioning."
        "Say it's probably the air conditioning.":
            $ neglect["yuri"] += 1
            mc "It might just be the air conditioning."
            y 2a "Yes. Probably. That makes sense."
            "She says it kindly. She doesn't believe it, and she doesn't ask me to. I take my hand away, and it's still cold."
    "On the way out the bell rings twice. She doesn't look up. She just pulls her cuffs down and holds the books against her chest, the clean one on top."
    hide yuri
    return

# ---------------------------------------------------------------
label d5_monika:
    scene bg cafe_day
    with wipeleft_scene
    "The cafe on Mill Street has a chalkboard menu and one very good window seat. I find her there, of course, with a planner open in front of her and a tea she hasn't touched."
    show monika 1a zorder 2 at t11
    "She looks up before I'm halfway across the floor, which is how I know she's been watching the door."
    m 1b "You came. I hoped you might. Sit."
    $ afr_cameo("waitress", "uniform", "happy", "right")
    "A waitress arrives with a second cup and sets it in front of the empty chair as if it had already been ordered."
    waitress "Same as yesterday for you, too, then?"
    "Monika's smile doesn't move. Her hand does. It flattens on the planner, covering the page."
    m 1d "Yesterday was school. But she's always been very friendly."
    $ afr_cameo("waitress", "uniform", "confused", "right")
    waitress "Oh. Right. Sorry. I must be thinking of someone else."
    "She goes. Her smile stays on her face for a beat too long, like a video someone has paused."
    $ afr_cameo_hide("waitress")
    show monika 1a zorder 2 at t11
    "Monika turns her cup a quarter turn on the saucer. She does it again. I don't think she knows she's doing it."
    m 2b "Sorry. I'm usually better at small talk. It's just that I've been up late, planning, and I've lost the knack."
    menu:
        "Ask what's in the planner.":
            $ d5_m_asked = "planner"
            $ attend("monika", 2)
            mc "What's in the planner?"
            m 1a "Dates. Rooms. Who's bringing what. It's very dull."
            m 1b "Mostly, it's a way of making the week go the way I've written it."
            "She laughs, and it's a good laugh, and a moment too short."
        "Ask about the waitress.":
            $ d5_m_asked = "waitress"
            $ noticed += 1
            $ attend("monika", 1)
            mc "Why did she say yesterday?"
            m 1c "People mix things up. It's a small town and a smaller week."
            m 1d "You noticed, though. That's... good. I think it's good."
        "Say nothing, and drink the tea.":
            $ d5_m_asked = "tea"
            $ attend("monika", 2)
            "I pick up the cup and drink. It's exactly the temperature I like. I didn't tell anyone my temperature."
            m 1k "Good. I wasn't sure how you took it."
            "She says it lightly. She doesn't look at the cup again."
    "Out of the window, a bus goes by. In the glass I can see the cafe, the two of us, her planner, and the chair she said she'd kept free, which has somebody's cardigan on it."
    "It's grey, and a little too small for either of us. I don't remember anyone leaving it."
    hide monika
    return

# ---------------------------------------------------------------
# Monika - after Day 5
# ---------------------------------------------------------------
label persp_monika_day5:
    call persp_in("monika")
    scene bg monika_bedroom
    with dissolve_scene_full
    play music t9
    "My room is very tidy. I tidy it when I can't do anything else, and tonight I have run out of things to put straight."
    "Saturday again. That is the part I can't stop turning over: I have lived this Saturday, or one very close to it, and I was so careful this time to keep us out of the cafe."
    "I went anyway. I told myself that was for the festival, and I wrote it in the planner so it would be true."
    if "monika" in visited:
        "He came. He sat in the chair that I'd kept, and he drank the tea without being told how I take it for him. I could have cried, and I made it into a little joke instead."
        "The waitress said yesterday. I felt it go through the room like a draught under a door, and he saw it. He didn't make me explain."
        "I'd forgotten how much it costs to be seen not explaining."
    else:
        $ vname = visited[0].capitalize()
        "He didn't come. He went to [vname] first, and I know because I watched the door until the tea went cold, and then I watched the door a little more."
        "The waitress said yesterday, and I was alone with it. Do you know what it is to have the only witness be someone who doesn't know she's one?"
    "I'm trying to be fair. That is the whole plan: fair, and kind, and nobody gets a bigger share than anyone else, so nobody has to be hurt this time."
    $ a_m = attention["monika"]
    "There's a number in the corner of my eye and it isn't mine to read. [a_m]. I can feel its edges. I know exactly how thin it is."
    "I take my pen. I write the date down twice, to see which one holds."
    call persp_back
    return
