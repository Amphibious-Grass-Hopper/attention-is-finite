# Monika route, Chapter 5: Attendance

default m5_asked_about_marks = False
default m5_stayed = False

label monika_ch5:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "She does the register before every meeting. It's a joke, in the club. 'The president's roll call,' Natsuki calls it, with an eye-roll. She reads each name out in turn, and waits for each answer, and makes a small neat tick."
    "Today I'm watching her do it. I can't help it. There's something about the way she looks up after every name, for a half-second too long, before the tick."
    show monika 1a zorder 2 at t11
    m 1a "Sayori."
    s 4a "Here!"
    m 1a "Natsuki."
    n 1c "Obviously."
    m 1a "Yuri."
    y 1u "H-here. Sorry."
    m 1a "And you."
    mc "Here."
    "She ticks the last box. Her pen stops. She looks at the page for what feels like a long time, and then she says, very lightly, to nobody, 'Four. And me.'"
    "It's meant as a joke. It doesn't land as one. Nobody laughs, and she covers it with a bright little cough, and goes on to the agenda."
    hide monika

    scene bg club_day
    with wipeleft_scene
    "After the meeting, I stay. She's the last to leave the front of the room, tidying the markers, squaring the register on the desk. She doesn't ask me to stay. She doesn't ask me to go."
    show monika 1a zorder 2 at t11
    m 1a "You're quiet. Is something on your mind?"
    menu:
        "Ask what the ticks mean.":
            mc "What are the ticks for, Monika? On the register. They look like more than attendance."
            $ m5_asked_about_marks = True
            $ aware += 1
            $ noticed += 1
            "She stops tidying. Her hand's on the register. She looks at it for a long time."
            m 1c "You notice things. It's one of the best and worst things about you."
            m 1d "I'll show you. But you have to promise not to be frightened."
        "Say you're just tired.":
            mc "I'm just tired. It's been a long week."
            $ attend("monika", 1)
            m 1b "It has. I'm sorry. I've been working you hard."
            "She means it. She's looking at me with real, plain concern, and for a second I wonder if I could have just told her. I let the moment go."
        "Ask if she's okay.":
            mc "Are you okay? You look like you haven't slept."
            $ attend("monika", 2)
            $ aware += 1
            m 1c "I'm... yes. I'm fine. I'm used to it."
            m 2b "Thank you for asking. I'm touched. I wasn't expecting you to see."

    if m5_asked_about_marks:
        "She flips the register to the back. There's a page I hadn't seen, lined in green, with four columns. Each column is headed with a name, and under each, in her neat small hand, there's a row of marks. Tally marks. Some have dozens. One has barely any."
        m 1d "I keep count. It's how I look after people. I notice who's had enough, and who's gone quiet, and who needs a bit more. It's all I've got."
        "I recognise the second column. It's mine. I look at the marks under my own name, hundreds of them, grouped in fives, and I feel something cold go through me."
        m 1c "You can see the pattern, can't you? Who gets the most of you. Who gets the least. It's not a judgement. It's just a ledger."
        call afr_meter_flash(1.2)
        show monika 1d zorder 2 at t11
        "For a split second the page and the air above it swap places. The tally marks float off the paper, and hang, and become the flat grey numbers I've seen on shelves and margins. And I understand, as plainly as I understand my own name, that she's not the one who started this."
        m 1d "You saw it. Oh. You saw it."
        "She puts both hands flat on the desk, and I see her shoulders go. It's so slight. It's a small thing, a bow of the head, as if somebody's lifted a stone from her."
        m 1c "I thought I was the only one who could. For so long. I've been so... alone with it."
        menu:
            "Say you're not alone now.":
                mc "You're not alone. I can see it too."
                $ attend("monika", 3)
                $ m5_stayed = True
                m 1a "...I know. And I'm trying very hard not to hold onto that too tightly."
                "She says it with a small, shaky laugh. I realise she means it. I realise it's a lot, to give somebody your whole weight, and then try to hold it lightly."
            "Ask who is counting.":
                mc "Who's counting, Monika? Who's keeping it?"
                $ aware += 2
                m 1d "I don't know. Someone. Someone who isn't here. Someone who's very kind, and very patient, and doesn't know what it costs."
                m 2b "I try not to hate them. It's not always easy."
            "Say it frightens you.":
                mc "It frightens me. I don't know what to do with it."
                $ attend("monika", 1)
                $ control += 1
                m 1c "I know. I know it does. That's why I haven't shown you before."
                m 1a "But you don't have to do anything. That's what I'm for. I'll handle it."
                "She says it gently. It sounds like a promise. It sounds, a little, like a door being closed."
    else:
        "She doesn't say anything else. She finishes tidying. She closes the register, and puts it in the drawer, and locks it, and the little silver key goes into her pocket."
        "At the door she pauses, and says, without turning, 'If you do ever want to know, I'll tell you.' Her voice is light. Her shoulders, in the doorway, look as though they're holding up a ceiling."

    scene bg corridor
    with wipeleft_scene
    "I walk home slowly. At the corner there's a shop with a mirror in its window, tilted so that you can see the street behind you. I look, and I see, for a heartbeat, a girl at the end of the road, with a clipboard held to her chest, watching me go."
    "I turn. There's nobody there. When I look at the mirror again, there's only the street, and a bus, and a long grey sky."
    "I stand there until the bus has gone. The clipboard girl doesn't come back. I keep expecting the glass to try again, and it doesn't, which is somehow worse."
    "At home I put my bag down and don't unpack it. The green rubber band is still on the bedside table, where I left it, and for a moment I can't remember which day I put it there."
    "If I had asked one more question, I think she would have answered. I also think the answer would have been a door. I don't know which of those I'm more afraid of."
    stop music fadeout 3.0
    return
