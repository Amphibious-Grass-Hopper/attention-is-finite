# Mini lessons: a short class before the club on some days. They use DDLC's own classroom
# background (bg class_day, from the template; nothing to add). Most last under a minute.
# Some carry an event: a teacher nudge about a girl who keeps staring, a classmate noticing
# you've changed who you sit with, or a small corridor moment for one girl.
#   call mini_lesson("day2")      (Act 1 Days 2 and 4, and before many Act 2 chapters)

default lesson_log = []
default lesson_nudged = 0
default lt = narrator

define lesson_poem_lines = [
    "The kettle has forgotten",
    "what it was meant to boil.",
    "It sings to the empty kitchen",
    "anyway, and keeps the whole house warm.",
]

label mini_lesson(where="act2"):
    scene bg class_day
    with dissolve_scene_full
    play music t3
    $ lesson_pick = renpy.random.choice([a for a in ["read", "called", "pair", "seat"] if a not in lesson_log[-2:]])
    $ lesson_log.append(lesson_pick)
    if lesson_pick == "read":
        call lesson_read_aloud
    elif lesson_pick == "called":
        call lesson_called_on
    elif lesson_pick == "pair":
        call lesson_pair_work
    else:
        call lesson_seat_change

    # At most one extra event per lesson.
    # Ties are random. max() on this list would hand every tie to Sayori.
    $ lesson_worst = afr_most_neglected()
    $ lesson_roll = renpy.random.random()
    $ lesson_corridor = False
    if neglect[lesson_worst] >= 2 and lesson_roll < 0.75 and lesson_nudged < 4:
        call lesson_nudge(lesson_worst)
    elif left_girls and lesson_roll < 0.8 and "notice" not in lesson_log[-3:]:
        $ lesson_log.append("notice")
        call lesson_switch_notice
    elif lesson_roll < 0.35:
        $ lesson_corridor = True
    $ afr_cameo_hide("english_teacher")
    $ afr_cameo_hide("maths_teacher")
    $ afr_cameo_hide("student_sarcastic")
    $ afr_cameo_hide("student_academic")
    $ afr_cameo_hide("student_shy")
    hide sayori
    "The bell goes, and the room empties in a scrape of chairs. The club is next."
    if lesson_corridor:
        call expression "lesson_corridor_" + renpy.random.choice(["sayori", "natsuki", "yuri", "monika"])
    stop music fadeout 1.0
    return

# ---------------------------------------------------------------
label lesson_read_aloud:
    call intro_english
    $ afr_cameo("english_teacher", "uniform", "book", "right")
    "[cn_english_teacher] has handed out a photocopied poem, four lines, slightly crooked on the page. She's chosen me to read it aloud. Of course she has."
    english_teacher "Whenever you're ready. Take your time, and mind the punctuation."
    "I look at it. [lesson_poem_lines[0]] / [lesson_poem_lines[1]] / [lesson_poem_lines[2]] / [lesson_poem_lines[3]]"
    menu:
        "Read it plainly.":
            "I read it flat and clear, the way you'd read out a shopping list. It gets to the end without incident."
            english_teacher "Clear. Good. Though I'd have liked a little more kettle."
        "Read it with feeling.":
            "I slow down at the third line. I don't plan to. When I say 'empty kitchen', my voice does something I didn't ask it to."
            "From the next desk there's a small, delighted breath, and I realise Sayori's turned in her seat. She isn't hiding it."
            show sayori 1k zorder 2 at t11
            s 1k "The kettle one. That one's good, isn't it? I felt sad for it. Is that silly?"
            $ attend("sayori", 1)
            $ afr_cameo("english_teacher", "uniform", "bookhappy", "right")
            english_teacher "Not silly at all. That's what the poem's for."
        "Stumble and mumble.":
            "I stumble on 'forgotten', start again, and lose the third line altogether. My ears are very hot."
            $ afr_cameo("student_sarcastic", "uniform", "smirk", "left")
            student_sarcastic "Riveting."
            english_teacher "Again, slower, and don't mind him."
    return

label lesson_called_on:
    call intro_english
    $ afr_cameo("english_teacher", "uniform", "book", "right")
    "[cn_english_teacher] is on the line about the kettle. 'Keeps the whole house warm,' she says. 'What do you think the poem means by that?' She's looking at me. I haven't been looking at her."
    menu:
        "'It means loneliness turned into kindness.'":
            mc "I think it means loneliness being turned into kindness. The kettle's sad, and it makes the house warm anyway."
            $ afr_cameo("english_teacher", "uniform", "bookhappy", "right")
            english_teacher "That's a good reading. Very nearly the one I'd written down."
        "'That the kettle's just doing its job.'":
            mc "Probably that the kettle's just doing its job."
            $ afr_cameo("student_sarcastic", "uniform", "smirk", "left")
            student_sarcastic "Poetry, everyone."
            english_teacher "That is a literal reading. It's allowed. It's just short."
        "'Someone who stays even when nobody asks them to.'":
            mc "I think it's about someone who stays when nobody asks them to. And what that costs them."
            $ aware += 1
            $ afr_cameo("english_teacher", "uniform", "surprised", "right")
            english_teacher "...That isn't in my notes. But yes. Yes, that's rather good."
            "She holds my eye a second longer than she needs to. I'm not sure why that makes the back of my neck go cold."
    return

label lesson_pair_work:
    call intro_maths
    "[cn_maths_teacher], covering a free period, has paired us up for a worksheet. I get the quiet one at the end of the row, who's already opened her book."
    $ afr_cameo("student_academic", "uniform", "book", "left")
    student_academic "I'll do the first half. You check my working. Don't be offended, I just like it done properly."
    menu:
        "Let her lead. Check her working.":
            mc "Fine by me. I'll check it as you go."
            "She's very good. I find one mistake, a minus sign, and she looks at it for a full five seconds and then thanks me like I've passed an exam."
            $ afr_cameo("student_academic", "uniform", "happy", "left")
            student_academic "Ha. Good catch. I'd have lost marks."
        "Suggest doing it together.":
            mc "Could we do it together? I'm lost on the second part."
            "She blinks at me. Then she turns the worksheet so we can both see it, and for ten minutes the room goes pleasantly small."
            student_academic "It's easier to explain it out loud, actually. Nobody ever asks."
        "Quietly copy her answers.":
            "I copy the first line. She sees me doing it, and says nothing, and turns the page so I can't."
            $ afr_cameo("student_academic", "uniform", "annoyed", "left")
            student_academic "Page two's the one you should have looked at."
    $ afr_cameo_hide("student_academic")
    return

label lesson_seat_change:
    call intro_english
    $ afr_cameo("english_teacher", "uniform", "book", "right")
    english_teacher "New seating. I'm tired of hearing the back row. Move your things, please."
    "There's a lot of grumbling. She points me at two empty desks, one by the window and one at the end of Sayori's row."
    menu:
        "Take the seat next to Sayori.":
            "I move my bag. Sayori looks up the second I sit, as if the chair had made a noise."
            show sayori 1a zorder 2 at t11
            s 1a "Oh! Hi. You're sitting here. That's... okay. That's good. Do you want a sweet?"
            $ attend("sayori", 1)
            "She pushes a small, slightly squashed packet of strawberry ones across the desk."
        "Take the seat by the window.":
            "The glass is cool when I put my elbow on the sill. The courtyard's a small square of dying grass, and beyond it the next block of the school, rows of windows with the blinds half down."
            "In one of them, on the second floor, a face turns away a fraction too late. I can't tell whose."
        "Offer to swap with someone.":
            "'I don't mind where I am,' I say. A boy in the back row looks at me as though I've offered him a kidney, and swaps."
            "From my new desk, I can see everyone. I like that more than I should."
    return

# ---------------------------------------------------------------
label lesson_nudge(g):
    $ lesson_nudged += 1
    $ lesson_pick_t = renpy.random.choice(["english", "maths"])
    if lesson_pick_t == "english":
        call intro_english
        $ afr_cameo("english_teacher", "uniform", "annoyed", "right")
        $ lt = english_teacher
    else:
        call intro_maths
        $ afr_cameo("maths_teacher", "uniform", "serious", "right")
        $ lt = maths_teacher
    $ lg_name = afr_gname[g]
    "Everyone's half out of their seats when the teacher says my name, and not in a good way."
    if g == "sayori":
        lt "A word. Sayori hasn't looked at the board once. She sits in this room, and I can see her out of the corner of my eye staring at you all lesson. Could you ask her to focus? Gently."
    else:
        lt "A word, if you don't mind. [lg_name], from the club. I can see her window from here, and she's been watching this one all week. Not the board, not the clock. This one. Could you ask her to focus? Gently."
    "She says it carefully, like handing over something that might go off."
    menu:
        "'I'll talk to her.'":
            mc "I'll talk to her. I think I've been a bit absent."
            $ neglect[g] = max(0, neglect[g] - 1)
            $ attend(g, 1)
            lt "Thank you. And, if I may, perhaps be a little less absent."
        "'It's not really my business.'":
            mc "I don't think that's something I can fix."
            lt "It was a request, not an instruction. But I'd think about it."
            "She goes back to her desk. I can feel the room not looking at me."
        "'Is she looking at me, or at the club?'":
            mc "Is she looking at me, or at the club?"
            $ aware += 1
            lt "...Honestly, I couldn't say. That's what worries me."
    $ afr_cameo_hide("english_teacher")
    $ afr_cameo_hide("maths_teacher")
    return

label lesson_switch_notice:
    $ lg = left_girls[-1]
    $ lg_name = afr_gname[lg]
    $ cur_name = afr_gname[route]
    "On the way out, someone drops into step beside me. It's the sarcastic boy from the third row, who's never spoken to me except to be rude."
    $ afr_cameo("student_sarcastic", "uniform", "crossed", "left")
    student_sarcastic "So. You and [cur_name] now. What happened with [lg_name]?"
    menu:
        "'Nothing happened.'":
            mc "Nothing happened. We're fine."
            student_sarcastic "Right. 'Fine.' It's all very fine, isn't it? The whole school's talking about it. I'm just saying."
        "'It's complicated.'":
            mc "It's complicated."
            $ afr_cameo("student_sarcastic", "uniform", "smirk", "left")
            student_sarcastic "That's what they all say. Look, she keeps looking at your desk. Just so you know."
        "Ignore him.":
            "I keep walking. He keeps pace, grinning, for another ten steps, and then peels off."
    $ afr_cameo_hide("student_sarcastic")
    return

# ---------------------------------------------------------------
# Small corridor moments, one per girl. Short, and only now and then.
label lesson_corridor_sayori:
    scene bg corridor
    with wipeleft_scene
    "Sayori's at her locker, laughing at something in a cardboard box, and the box has her mum's handwriting all over it."
    show sayori 1a zorder 2 at t11
    s 1a "Look! A care package! There's a note in every single sock. Every one. 'Eat something.' 'Call me.' 'You are enough.' Mum's relentless."
    s 1k "I'll save you the sweets. I always do."
    "She's smiling, and she means it. It's also the third time she's read the same note."
    hide sayori
    return

label lesson_corridor_natsuki:
    scene bg corridor
    with wipeleft_scene
    show natsuki 1g zorder 2 at t11
    $ afr_alt("natsuki", "uniform", "sleeves")
    "In the corridor, Natsuki's pushing her sleeve down over her wrist so hard that the cuff's gone grey."
    $ afr_alt_clear("natsuki")
    show natsuki 1c zorder 2 at t11
    n 1c "What are you looking at? I'm cold. It's cold. You don't have to look at me like that."
    "A teacher passing by asks if she's all right, and she tells her, quite politely, to mind her own business, and then she's walking away fast, and I can't tell whether she's angry or about to cry."
    hide natsuki
    return

label lesson_corridor_yuri:
    scene bg corridor
    with wipeleft_scene
    "At the end of the corridor, a boy's laughing at the top of his voice, and Yuri's bag is lying open on the floor."
    $ afr_cameo("student_outgoing", "uniform", "happy", "right")
    student_outgoing "Whoops! Didn't see you. Sorry, Yuri. So clumsy of me."
    $ afr_cameo_hide("student_outgoing")
    show yuri 1u zorder 2 at t11
    y 1u "It's fine. It's fine. I've got it."
    "She's already on her knees, gathering her things. She doesn't look up, and she doesn't look at anyone. Nobody stops to help. A few people look away from her, quickly, like they've been caught."
    hide yuri
    return

label lesson_corridor_monika:
    scene bg corridor
    with wipeleft_scene
    "Monika's standing in front of the glass trophy case by the stairs, looking at her own name on a certificate for the fourth year running."
    show monika 1a zorder 2 at t11
    m 1a "Oh. Hello. Don't mind me, I'm checking they dusted it. They always do. Somebody always does."
    m 1b "It's strange. The more of them there are, the quieter it gets at home."
    "She laughs, light and bright, and turns it into a joke before I can answer."
    hide monika
    return

# ---------------------------------------------------------------
# Teachers are only ever addressed as Mr / Ms / Mrs / Miss and a surname.
# The first time one appears, the name is introduced and every later line uses it.
label intro_english:
    if cn_english_teacher == "English teacher":
        $ cast_intro("english_teacher", "Ms. Hayashi")
        "This is our English room. The woman at the board is the same teacher who pinned up the literature club notice, then started the lesson as if the notice were nothing."
        "She writes Ms. Hayashi on the board at the start of every term, as if she doesn't trust us to remember it."
        "Nobody has ever heard her first name. She'd probably find it shocking if we asked."
    return

label intro_maths:
    if cn_maths_teacher == "Maths teacher":
        $ cast_intro("maths_teacher", "Mr. Kimura")
        "The maths teacher is Mr. Kimura. He covers free periods with the weary patience of a man who'd rather be marking."
        "He calls everyone by their surname, as if that makes the lesson more official."
    return
