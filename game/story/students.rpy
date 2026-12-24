# Students: a lunchtime scene in Act 1, Day 2, and festival-morning cameos in every route.
# Sprites: student_<kind>_uniform_<expression>.png (see docs/cast.md). Scenes run without them.

define afr_gname = {"sayori": "Sayori", "natsuki": "Natsuki", "yuri": "Yuri", "monika": "Monika"}

init python:
    def afr_most_neglected():
        top = max(neglect.values())
        return renpy.random.choice([g for g in girls if neglect[g] == top])

    def afr_most_neglected_except(skip):
        # The school alerts are about someone other than the girl you are already with.
        # Drop her before the tie, or a tie can pick her and then throw the alert away.
        pool = [g for g in girls if g != skip]
        if not pool:
            return None
        top = max(neglect[g] for g in pool)
        return renpy.random.choice([g for g in pool if neglect[g] == top])

    def afr_least_attended():
        low = min(attention.values())
        return renpy.random.choice([g for g in girls if attention[g] == low])

# ---------------------------------------------------------------
# Act 1, Day 2: lunch in the classroom. Called from act1_day2.rpy just before the club scene.
label d2_classroom:
    scene bg class_day
    with wipeleft_scene
    "At lunch the classroom turns into a market. Desks get shoved together, lunchboxes snap open, and three conversations run over the top of each other. One of them is about me. I find that out when I hear my name."
    $ afr_cameo("student_outgoing", "uniform", "happy", "left")
    $ afr_cameo("student_sarcastic", "uniform", "crossed", "right")
    "A boy with untidy blond hair leans over my desk like we've known each other for years. A second boy, dark-haired and bored, stays leaning on the wall behind him with his arms folded."
    student_outgoing "Hey! You're the one who joined the Literature Club, right? Everyone's been wondering."
    menu:
        "Yeah, a few days ago.":
            mc "Yeah. A few days ago."
            $ afr_cameo("student_outgoing", "uniform", "laughing", "left")
            student_outgoing "Knew it! I'm Daichi, by the way. Window seat. Say hi sometimes, I get lonely."
        "Why, is that strange?":
            mc "Why? Is that strange?"
            $ afr_cameo("student_outgoing", "uniform", "smile", "left")
            student_outgoing "A bit! Nobody joins a club this late. Nobody joins that club at all. I'm Daichi, anyway. Window seat."
    $ cast_intro("student_outgoing", "Daichi")
    $ afr_cameo("student_sarcastic", "uniform", "smirk", "right")
    student_sarcastic "He's asking because he's nosy. I'm asking because I'd like to know whether you've noticed the clock."
    mc "The clock?"
    $ afr_cameo("student_sarcastic", "uniform", "crossedsmirk", "right")
    student_sarcastic "Five to four. It's been five to four since Monday. Hiro. I sit behind him, so I see everything he copies."
    $ cast_intro("student_sarcastic", "Hiro")
    $ afr_cameo("student_outgoing", "uniform", "neutral", "left")
    $ fav = favourite()
    if attention[fav] > 0:
        if fav == "sayori":
            student_outgoing "You and Sayori walk in together every morning. That's sweet. I'm not teasing. Okay, I'm teasing a bit."
        elif fav == "natsuki":
            student_outgoing "Natsuki glared at me yesterday because I looked at her cupcakes. I think she likes you, though. She glares at you less."
        elif fav == "yuri":
            student_outgoing "Yuri talked to you in the corridor. She doesn't talk in corridors. I've been here two years and I've never heard it."
        else:
            student_outgoing "Monika waved at you from the stairs. She knows everybody's name. It's a bit scary, honestly."
        "I laugh because it seems like the right thing to do. I'm not sure whether he's teasing me, or counting."
    $ afr_cameo("student_shy", "uniform", "neutral", "center")
    "Somebody is standing very still at the end of my desk. I don't know how long she's been there. A girl with long dark hair, holding her lunchbox in both hands."
    student_shy "Um. Sorry. It was five to four yesterday too. I noticed. I thought it was just me."
    $ afr_cameo("student_shy", "uniform", "hair", "center")
    student_shy "I'm Mio. I sit behind you, mostly. Well. Sometimes in front. It changes."
    $ cast_intro("student_shy", "Mio")
    "She smiles a very small apology, and then she's gone before I can answer. The boys have started arguing about whether a clock can be 'committed' to a time. I look at the wall."
    "The hands haven't moved. I can't decide whether that's strange, or whether I've just stopped expecting them to."
    $ afr_cameo_hide("student_outgoing")
    $ afr_cameo_hide("student_sarcastic")
    $ afr_cameo_hide("student_shy")
    return

# ---------------------------------------------------------------
# Festival morning: three of the six students, picked at random, each get a short moment.
# Called from every route's chapter 11, so each playthrough shows a different crowd.
label festival_crowd:
    $ fc_picks = renpy.random.sample(["outgoing", "athletic", "artistic", "academic", "sarcastic", "shy"], 3)
    $ fc_i = 0
    $ rg = afr_gname[route]
    while fc_i < 3:
        $ fc_who = fc_picks[fc_i]
        call expression "fc_" + fc_who
        $ fc_i += 1
    "The crowd closes up behind the last of them, like water. For a second I can't remember which of them I spoke to first."
    return

label fc_outgoing:
    $ afr_cameo("student_outgoing", "uniform", "laughing", "center")
    student_outgoing "[player]! There's a queue at your club's table. An actual queue! Go on, [rg]'s been looking over everyone's heads for someone, and I've decided it's you."
    mc "Is she? Are you sure?"
    $ afr_cameo("student_outgoing", "uniform", "smile", "center")
    if left_girls:
        $ lg = afr_gname[left_girls[0]]
        student_outgoing "Hang on, didn't you use to hang around with [lg]? Not judging. Okay, I'm judging a tiny bit."
        "It's a joke, and it lands somewhere that isn't funny. He doesn't seem to notice."
    student_outgoing "I'm sure about everything. I'm usually wrong, but I'm completely sure."
    if daichi_confronted and route == "yuri":
        "He goes off through the bunting with his arms in the air. Everyone he passes lights up. I told him I saw what he did. He is still the one they wave at."
    elif daichi_seen and route == "yuri":
        "He goes off through the bunting with his arms in the air. Everyone he passes lights up. I think about the corridor, and the foot on the book, and I feel the smile go out of my face."
    else:
        "He goes off through the bunting with his arms in the air, and I'm still smiling after he's gone."
    $ afr_cameo_hide("student_outgoing")
    return

label fc_sarcastic:
    $ afr_cameo("student_sarcastic", "uniform", "crossed", "center")
    student_sarcastic "Welcome to the festival of the clock that doesn't move. Mind the lanterns."
    mc "What about them?"
    $ afr_cameo("student_sarcastic", "uniform", "smirk", "center")
    student_sarcastic "They blink in the same order every time. I counted. Don't count, you'll never stop. That's the joke."
    "He doesn't laugh. I look up at the nearest string of lanterns, and then I make myself look away."
    if noticed > ignored:
        student_sarcastic "You've been noticing things, haven't you? Most people here don't. Congratulations. It doesn't help."
    elif ignored > noticed:
        student_sarcastic "You walk straight past everything. I respect it. It's a coping strategy, and a good one."
    $ afr_cameo_hide("student_sarcastic")
    return

label fc_shy:
    $ afr_cameo("student_shy", "uniform", "neutral", "center")
    student_shy "Um. Hello. Sorry, I'm... I'm in the queue. Behind you. I think I always am."
    mc "Always?"
    $ afr_cameo("student_shy", "uniform", "surprised", "center")
    student_shy "Oh, no, I just mean... the queue. For the cupcakes. Sorry."
    $ nl = afr_most_neglected()
    $ nln = afr_gname[nl]
    if neglect[nl] >= 2:
        student_shy "...Sorry, but I think you should know. [nln] was in the club room on her own yesterday. I walked past twice. I didn't know whether to say."
    "She goes pink, and half-bows, and drifts back into the crowd. I'm almost positive the queue she meant was shorter a moment ago."
    $ afr_cameo_hide("student_shy")
    return

label fc_academic:
    if cn_student_academic == "Student":
        $ afr_cameo("student_academic", "uniform", "book", "center")
        student_academic "Programme? I proofread it. Rina. Page three has the same wrong line on every copy, and I can't find where I put it."
        $ cast_intro("student_academic", "Rina")
    else:
        $ afr_cameo("student_academic", "uniform", "book", "center")
        student_academic "Programme? Page three has the same wrong line on every copy."
    mc "Which line?"
    $ afr_cameo("student_academic", "uniform", "annoyed", "center")
    student_academic "That's the thing. When I read it, it's right. It's only wrong when someone else does."
    $ fv = favourite()
    $ fvn = afr_gname[fv]
    $ fvc = attention[fv]
    if fvc > 0:
        student_academic "I keep a tally, for the programme. Who sits with whom. [fvn] has [fvc] next to your name. It's a statistic. I'm not saying anything."
    "She pushes her glasses up and presses a programme into my hand. I read page three, and there's nothing wrong with it. I think."
    $ afr_cameo_hide("student_academic")
    return

label fc_athletic:
    $ afr_cameo("student_athletic", "uniform", "wave", "center")
    student_athletic "Heads up! Banner coming through! Sorry, sorry, that's me, I'm Aya, athletics, I knock things over."
    $ cast_intro("student_athletic", "Aya")
    $ afr_cameo("student_athletic", "uniform", "happy", "center")
    student_athletic "You're in the Literature Club, yeah? Everyone's whispering about it. It's the only door in the building where people are all being very polite."
    mc "Is that bad?"
    $ afr_cameo("student_athletic", "uniform", "neutral", "center")
    student_athletic "I don't know. Nobody's polite on festival day. That's what makes it weird."
    if aware >= 2:
        $ afr_cameo("student_athletic", "uniform", "annoyed", "center")
        student_athletic "Weird question, but do you ever feel like someone's keeping score? Like it's a match, and nobody told you the rules?"
        "She laughs it off. Her eyes stay on me a second longer than the laugh does."
    $ afr_cameo_hide("student_athletic")
    return

label fc_artistic:
    $ afr_cameo("student_artistic", "uniform", "sketch", "center")
    student_artistic "Hold still a second. I drew you in the margin earlier. It's not weird, it's just where you were."
    mc "Can I see?"
    $ afr_cameo("student_artistic", "uniform", "surprised", "center")
    student_artistic "I... don't know if I should. You've got people standing behind you. I didn't mean to draw them. They kept turning up."
    $ cast_intro("student_artistic", "Sora")
    "He shows me a corner of the page and then folds it away. I catch a pencil outline of my own shoulders, and four lines, standing very straight, behind them."
    $ fv = favourite()
    $ lo = afr_least_attended()
    if attention[fv] > attention[lo]:
        student_artistic "The closest one is drawn so dark it's gone through the paper. The furthest one I could hardly finish. It's [afr_gname[fv]], isn't it? The dark one. I don't know why I know."
    else:
        student_artistic "I tried to make one of them darker. The pencil wouldn't. They're all the same weight."
    $ afr_cameo_hide("student_artistic")
    return

# ---------------------------------------------------------------
# Festival opening: the front desk, then the principal's speech. Called from every route's chapter 11
# straight after festival_crowd. The receptionist and English teacher come back from earlier scenes.
label festival_opening:
    $ rg = afr_gname[route]
    scene bg reception
    with dissolve_scene_full
    $ afr_cameo("receptionist", "uniform", "happy", "right")
    "Visitors queue at the front desk with their coats over their arms. The receptionist has a guest book open in front of her, and a pen on a very short chain."
    receptionist "Guest book, please. Name and time. Welcome, welcome."
    $ cast_intro("receptionist", "Ms. Mori")
    "I write my name. The column above mine is full, in a dozen different hands, and every line says 6:12."
    $ afr_cameo("receptionist", "uniform", "neutral", "right")
    receptionist "Funny, that. They've all been signing in at 6:12 since nine. I stopped correcting them."
    mc "Is the time wrong?"
    receptionist "The pen's right. I'm only the one who holds it."
    "Right at the top of the page, above everyone, there's a line I almost miss. [rg]. 6:12. The ink isn't dry."
    "I look up. The queue behind me is looking at the book, and not at me."
    $ afr_cameo_hide("receptionist")

    scene bg festival_stage
    with wipeleft_scene
    $ afr_cameo("english_teacher", "uniform", "book", "left")
    $ afr_cameo("principal", "uniform", "clipboard", "right")
    "The opening speech is already starting. I slide into a folding chair at the back, between a mother with a camera and a boy who's asleep."
    principal "Good morning, everyone, and welcome to our school's fifth cultural festival. For those who don't know me, I'm Mr. Aoki, your principal."
    $ cast_intro("principal", "Mr. Aoki")
    $ afr_cameo("english_teacher", "uniform", "annoyed", "left")
    english_teacher "Fourth."
    $ afr_cameo("principal", "uniform", "clipboardhappy", "right")
    principal "Fourth. Thank you, Ms. Hayashi, who wrote this speech and will be correcting me throughout."
    $ cast_intro("english_teacher", "Ms. Hayashi")
    "A ripple of laughter goes through the hall, and it arrives a fraction late, like the sound of a film that's slipped out of time with its picture."
    if route == "monika":
        principal "I'm told our Literature Club's president organised this entire afternoon almost single-handedly. Please don't tell her I said so. She'll offer to do the rest."
    else:
        principal "The Literature Club reads at two, this year. It's had a quiet term, but I'm told it has been a close one."
    $ afr_cameo("principal", "uniform", "serious", "right")
    principal "A club is only as strong as the attention its members give each other. I'd ask you to be generous with yours today."
    "He says it kindly. It's what he said to Monika in the corridor, almost word for word, and I wonder if he knows."
    if aware >= 3:
        "For a moment he looks straight to the back row, to me, and not at the room. Then he looks down at the clipboard, as if he'd lost his place."
    $ afr_cameo("english_teacher", "uniform", "bookhappy", "left")
    english_teacher "Which is the end of the speech. Enjoy it."
    "The applause is loud, and a half-second late, and the whole hall claps in one single beat. Nobody else seems to notice."
    $ afr_cameo_hide("english_teacher")
    $ afr_cameo_hide("principal")
    return

# ---------------------------------------------------------------
# One school-day beat per chosen chapter number. The driver only calls this from the
# morning that has not already run, so a route switch cannot play it twice.
label school_day(sd_ch):
    if sd_ch in school_seen:
        return
    $ school_seen.append(sd_ch)
    scene bg corridor
    with dissolve_scene_full
    if sd_ch == 3:
        call school_daichi
    elif sd_ch == 5:
        call school_mio
    else:
        call school_hiro
    return

label school_daichi:
    "Between classes the corridor is a river of bags. The boy from the window seat is coming the other way, and he grins like we already agreed to stop."
    $ afr_cameo("student_outgoing", "uniform", "happy", "center")
    $ sd_with = afr_gname[route]
    student_outgoing "There you are. I was starting to think the club had eaten you."
    student_outgoing "You've been glued to [sd_with] all week. People notice. I'm people."
    if left_girls:
        $ sd_left = afr_gname[left_girls[-1]]
        student_outgoing "Also, [sd_left] looked like she'd lost a seat. I'm not asking. I'm just saying I saw it."
    else:
        student_outgoing "Anyway. Save me a poem, or whatever it is you do in there."
    "He bumps my shoulder and goes, already waving at someone else. I think he means it kindly. I'm not sure the building does."
    $ afr_cameo_hide("student_outgoing")
    return

label school_mio:
    "The stairs are quieter than the corridor. Mio is on the landing with her lunchbox in both hands, as if she came up and then forgot why."
    $ afr_cameo("student_shy", "uniform", "neutral", "center")
    $ sd_neg = afr_most_neglected_except(route)
    if sd_neg and neglect[sd_neg] >= 2:
        $ sd_negn = afr_gname[sd_neg]
        student_shy "Um. Sorry. I keep seeing [sd_negn] on her own. I didn't know if you knew. You probably know. Sorry."
        "She says it to the lunchbox more than to me. I don't have an answer that isn't an excuse."
    else:
        student_shy "The clock's still wrong. I checked. You don't have to say anything. I just wanted it said to someone."
        "She smiles a very small apology and goes down the stairs before I can decide whether to thank her."
    $ afr_cameo_hide("student_shy")
    return

label school_hiro:
    "Hiro is leaning on the banister the way he leans on everything, as if it owes him an explanation."
    $ afr_cameo("student_sarcastic", "uniform", "crossed", "center")
    if len(left_girls) >= 2:
        student_sarcastic "You change desks a lot for a club of four. I'm not keeping score. The building is."
    elif left_girls:
        $ sd_left = afr_gname[left_girls[-1]]
        student_sarcastic "You used to sit with [sd_left]. Now you don't. I'm not asking why. I'm watching whether you know."
    elif noticed > ignored:
        student_sarcastic "You keep looking at things that aren't moving. That's either taste or a problem."
    else:
        student_sarcastic "You walk past the weird stuff. Smart. The weird stuff walks past you anyway."
    "He doesn't wait for an answer. I don't think he wanted one. He wanted it heard."
    $ afr_cameo_hide("student_sarcastic")
    return

# Chapter 9. Someone who already spoke notices that the week has moved.
label school_later:
    if 9 in school_seen:
        return
    $ school_seen.append(9)
    scene bg corridor
    with dissolve_scene_full
    if left_girls:
        "Daichi catches me between classes. He is still grinning, but he looks at the space beside me before he looks at my face."
        $ afr_cameo("student_outgoing", "uniform", "smile", "center")
        $ sd_left = afr_gname[left_girls[-1]]
        $ sd_with = afr_gname[route]
        student_outgoing "You used to be with [sd_left]. Now it's [sd_with]. I'm not keeping a chart. Other people are."
        "He says it like a joke. He doesn't laugh after it. He bumps my shoulder and goes, already waving at someone who isn't me."
        $ afr_cameo_hide("student_outgoing")
    else:
        $ sd_neg = afr_most_neglected_except(route)
        if sd_neg and neglect[sd_neg] >= 2:
            "Mio is on the same landing as before, with the same lunchbox, as if the stairs have been holding her place."
            $ afr_cameo("student_shy", "uniform", "sad", "center")
            $ sd_negn = afr_gname[sd_neg]
            student_shy "Um. I said it already. About [sd_negn]. She's still on her own. I didn't know if it had changed. It hasn't. Sorry."
            "She goes down before I can tell her whether I already knew. I think she could see that I did."
            $ afr_cameo_hide("student_shy")
        else:
            "Hiro is on the banister again. He looks me over the way you look at a clock you already know is wrong."
            $ afr_cameo("student_sarcastic", "uniform", "crossed", "center")
            student_sarcastic "Nothing's moved. That's the weird part. You look like a person something happened to, and the timetable didn't notice."
            "He doesn't wait to be told he's right. I think he already decided he was."
            $ afr_cameo_hide("student_sarcastic")
    return
