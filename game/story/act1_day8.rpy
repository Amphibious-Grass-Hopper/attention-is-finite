# Act 1, Day 8 - Tuesday: one afternoon left

default d8_final = ""
default d8_promise = ""
default d8_m_asked = False

label act1_day8:
    stop music fadeout 1.0
    scene bg school_entrance_day
    with dissolve_scene_full
    play music t2
    "Tuesday. The last ordinary day, if the festival starts the way the poster says it does. I read the poster on the way in, twice, and the second time the dates have moved a line."
    "I look away and back, and they haven't. That seems to be how things work now. You get to choose whether you saw it."
    call mini_lesson("day8")

    scene bg club_day
    with wipeleft_scene
    play music t3
    "The clubroom is full of cardboard. Bunting hangs off the whiteboard, and half a banner has been taped to the window and abandoned, and the room smells of glue and tea."
    show monika 1a zorder 2 at t11
    "Monika is standing in the middle of it with a roll of tape on her wrist like a bracelet. She doesn't look as if she slept. She has the kind of smile you can only keep up by not blinking."
    m 1b "Tomorrow is the first day of festival week. After that, the afternoons are short and the jobs are long."
    m 2a "So I wanted to give you today. One afternoon. I'm sorry that's all there is."
    "She says it to the whole room, but her eyes are on me, and in the corner of them there is something I can only call apology."
    m 1c "I tried to keep it equal. I did. It's just that there are four of us and one of you."
    hide monika
    "It's an odd thing to hear said out loud, and I get the feeling that all four of them have been waiting for someone to say it."
    call club_hub(8, 1, "One afternoon left. Who gets it?")
    $ d8_final = visited[0]
    call jealousy_spike(d8_final, None, "day8")

    scene bg school_entrance_night
    with dissolve_scene_full
    play music t6
    "By the time we leave, the sky has gone the grey of an old photograph. The four of them go off in four directions, each one looking back exactly once. I count. I can't help counting."
    "My phone buzzes in my pocket. A message from nobody, the sender line a row of hashes."
    call flicker
    "I open it, and it isn't a message."
    call afr_meter_flash(1.8)
    "Four names. Four numbers. A small jagged word beneath them that I don't have time to read before it's gone."
    python:
        d8_top = max(attention.values())
        d8_leaders = [g for g in girls if attention[g] == d8_top]
    if len(d8_leaders) == 1:
        $ d8_fav = afr_gname[d8_leaders[0]]
        "One of the numbers was bigger than the rest. [d8_fav]'s. I'd like to say I was surprised."
    else:
        "None of the numbers stood above the rest. They sat level. I'd like to say I was surprised."
    "I don't know what the numbers measure. I'm afraid I do."
    "The screen goes dark, and for a second there's a face in it, mine, and behind me, very faintly, someone standing exactly where I'd been looking."
    "When I turn round, there's only the gate."
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    return

# ---------------------------------------------------------------
label d8_sayori:
    scene bg club_day
    with wipeleft_scene
    "Sayori has taken the windowsill, which is the one place in the room that isn't covered in cardboard. She's sitting with her feet tucked under her, hugging a half-finished paper chain."
    show sayori 1a zorder 2 at t11
    "She sees me coming and sits up too straight, like someone who has been told to look as though she was just sitting there."
    s 1b "Hi. I wanted to ask you something, and I'll take it back if it's too much. I've been practising taking it back."
    mc "You can ask."
    s 1x "At the festival, there's a reading at three. Will you sit with me? Not in the front. Somewhere I can see you from the side."
    if d6_window == "ask":
        s 1h "You asked me properly on Sunday. I'd like to be somewhere you can ask again."
    "She holds the paper chain in both hands. The ends have stuck together, and she's trying very hard not to notice."
    menu:
        "Say yes. I'll be there.":
            $ d8_promise = "sayori"
            $ attend("sayori", 3)
            mc "Yes. I'll be there. Three o'clock."
            s 4a "Okay. Okay! I'm going to put it on my hand so I don't lose it."
            "She writes a 3 on the back of her hand, big enough to read from the door."
        "Say you'll try.":
            $ attend("sayori", 1)
            mc "I'll try. I don't know where I'll be."
            s 1a "That's okay. Trying is okay. I'll save the seat anyway, and if it's empty I'll say it was for my coat."
        "Say you can't promise yet.":
            $ neglect["sayori"] += 1
            mc "I can't promise anything yet. Sorry."
            s 1k "That's fine. Don't be sorry. It was a small ask. I made it small on purpose."
            "She says it brightly. When she turns back to the window, she leaves the paper chain on the sill, and doesn't pick it up again."
    hide sayori
    return

label d8_natsuki:
    scene bg club_day
    with wipeleft_scene
    "Natsuki is guarding a table at the back with two trays of cupcakes, each under a clean tea towel, like she expects someone to try for them. She has set up a handwritten sign: NOT FOR TOUCHING. It is clearly meant for me."
    show natsuki 1c zorder 2 at t11
    "She makes a performance of not seeing me, and gives up halfway through, and glares at the tea towel instead."
    n 1c "These are for the festival. Obviously. I'm not making them for any reason."
    n 5g "...There's a stall. Mine. It isn't an event, so don't turn it into one. I'll be there at noon."
    if d7_n_choice == "honest":
        n 1l "I'll have a C ready. Not for you. For the... the ones who ask for the best one."
    elif d7_n_choice == "burnt":
        n 1l "And no burnt ones, before you start. I'm not doing that again just to watch you be polite."
    n 4w "You can come. If you've got nothing better to do. That's all I'm saying."
    menu:
        "Say you'll come at noon.":
            $ d8_promise = "natsuki"
            $ attend("natsuki", 3)
            mc "I'll be there at noon. I'll bring an appetite."
            n 5g "...That's a stupid thing to bring. Obviously you'll bring it."
            "She turns away to straighten a tea towel that is already straight, and I see her wipe her nose on her sleeve."
        "Say you'll try to get away.":
            $ attend("natsuki", 1)
            mc "I'll try to get away. I might be pulled in a few directions."
            n 5s "Yeah. I figured. Everyone is."
            n 1c "Whatever. It's a stall, not a wedding. Come if you come."
        "Say you can't promise yet.":
            $ neglect["natsuki"] += 1
            mc "I can't say yet, Natsuki. I'm sorry."
            n 5s "Right. Sure. Don't worry about it. I didn't have a plan."
            "She pulls the tea towel straight over the tray, and tucks the corners, and says nothing else, and I'd have preferred it if she'd shouted."
    hide natsuki
    return

label d8_yuri:
    scene bg club_day
    with wipeleft_scene
    "Yuri is on the window seat with a book open on her knee and a pencil behind her ear. She isn't reading. Her eyes keep going to the place on the floor where the light is thin."
    show yuri 1a zorder 2 at t11
    "I take the long way round the cardboard so she can hear me coming. She looks up anyway, and her smile arrives quickly and then lingers."
    y 1s "Oh. Hi. I wasn't sure you'd... sorry. I was going to ask you something, and I've been rewriting it for an hour."
    mc "You can just say it."
    y 2a "Would you read with me? After the festival closes, in the library. We don't have to talk. We could just be in the same room with our books."
    if d7_y_note == "someone":
        y 3a "And there's something I wanted to show you. A page. I think you were right, about the handwriting. I think it's for me."
    elif d5_y_felt_cold:
        y 3a "And I'd like to show you the cold place again. I think it's wider. I'd like to know somebody else can feel it."
    "She presses the pencil against her palm, not hard, just enough that the end leaves a small round mark."
    menu:
        "Say yes. After the festival.":
            $ d8_promise = "yuri"
            $ attend("yuri", 3)
            mc "Yes. After the festival. In the library."
            y 1u "Thank you. I'll bring a second chair. It's easier to leave a chair empty than to need one."
            "She's smiling. It's the real one, the small one, and it comes out a bit crooked and stays."
        "Say you'll try.":
            $ attend("yuri", 1)
            mc "I'll try. It might be a long day."
            y 2a "Of course. Of course. I'll leave the chair anyway. It's... it's fine either way. It's really fine."
        "Say you can't promise yet.":
            $ neglect["yuri"] += 1
            mc "I can't promise yet. I'm sorry."
            y 2v "No, it's fine. I should have known. I'm sorry for asking."
            "She looks down at the book, and turns a page she hasn't read. The pencil stays pressed into her hand a long time."
    hide yuri
    return

label d8_monika:
    scene bg club_day
    with wipeleft_scene
    "Monika has retreated to the corkboard, and the rota is there, and she's looking at it as if it were a window she can't open. The tally strokes have all been tidied into a single column."
    show monika 1a zorder 2 at t11
    "She hears me and puts the pen down very neatly, and turns, and by the time she faces me she has put on her smile."
    m 1b "I wondered if you'd come over. I didn't expect you to, so this is a pleasant surprise."
    m 2a "I'd like to put your name on the schedule. Just one slot. I'll make it fair, I promise. Whatever you choose, I'll say it was my idea."
    jump d8_monika_menu

label d8_monika_menu:
    menu:
        "Say yes, put it on the schedule.":
            $ d8_promise = "monika"
            $ attend("monika", 3)
            $ control += 1
            mc "Yes. Put me on it."
            m 1k "Thank you. I'll write it in pen."
            "She does, in a small hand, and she doesn't let me see the slot."
        "Say you'd rather decide for yourself.":
            $ attend("monika", 1)
            $ noticed += 1
            mc "I'd rather decide for myself, Monika. Not because I don't trust you."
            m 1c "No. That's fair. That's actually fair."
            m 1a "I'll leave it blank. I'll look at it every hour, and I won't fill it in."
        "Ask what 'a very long time' means." if not d8_m_asked:
            $ d8_m_asked = True
            $ noticed += 1
            $ aware += 1
            mc "You said you'd been trying to keep it equal for a very long time. How long?"
            "She doesn't answer at first. Her marker rolls off the ledge, and she watches it fall."
            m 1d "Long enough that I've started writing the date twice."
            m 1a "I'll tell you. Not today. Today I only want an answer to the slot."
            jump d8_monika_menu
    hide monika
    return

# ---------------------------------------------------------------
# Yuri - after Day 8
# ---------------------------------------------------------------
label persp_yuri_day8:
    call persp_in("yuri")
    scene bg yuri_bedroom
    with dissolve_scene_full
    play music t6
    "The candle is down to a thumb of wax again. I've stopped trying to read by anything else."
    "I wrote his name on a scrap tonight, and then I turned the scrap over so I couldn't see it, and I wrote it again on the other side. I don't think that counts as a habit yet."
    if d8_final == "yuri":
        "He chose me for the last afternoon. I'd spent so long rewriting my question that I didn't hear the answer at first, and I made him say it twice."
        if d8_promise == "yuri":
            "He said yes to the library. I've put out a second chair. I keep checking it's still there."
        else:
            "He couldn't promise the library, and I said it was fine. It was fine. I said it was fine eleven times, to the book, and the book believed me."
    else:
        $ fname = afr_gname[d8_final]
        "He spent the last afternoon with [fname]. I watched the two of them through the gap in the door, and I did what I do: I held very still and made myself smaller, in case being quiet could make it kinder."
    if d7_y_note == "someone":
        "I think I understand the margin now. I think whoever wrote 'be kind' wasn't speaking to me. I think they were speaking to everyone."
    "Tonight the cold place in my room has moved. It used to be by the window. Now it's beside the desk, in a line as thin as a page, and when I put my hand near it, the hand feels as if it's being looked at."
    "So I'll say it to them. Whoever is on the other side of the seam. The one with the numbers."
    "I take the pencil and write it small, in the margin, where it would pass for a line from a poem. It reads: I know you can see how much of him each of us gets. Please don't make him choose by counting."
    "The candle gutters. In the dark the page seems to take a breath, and I hold very still, so as not to frighten it."
    call persp_back
    return

# ---------------------------------------------------------------
label act1_end:
    scene black
    with dissolve_cg
    "Is it still your attention if you didn't choose where it went?"
    "End of Act 1."
    return
