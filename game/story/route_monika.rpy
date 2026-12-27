# Monika - "The Club President's Privilege"

label act2_monika:
    scene bg club_day
    with wipeleft_scene
    play music t8
    show monika 1d zorder 2 at t11
    m "You sat here. You really want to help with the timetable?"
    m 1b "Most people pick someone with snacks."
    "The timetable has been rubbed out so often the paper is thin as skin."
    m 1a "Let's test something. Which of us spoke first this afternoon?"
    "I open my mouth. I can see all four of them saying it, at once."
    menu:
        "Answer honestly: you don't know.":
            $ aware += 1
            mc "I can't tell. It sounded like all of you."
            m 1c "Thank you. I needed to know whether it was only me."
        "Play dumb.":
            $ control += 1
            $ ignored += 1
            mc "Sayori, probably?"
            m 1k "Probably! Let's say that."
        "Call her out.":
            $ noticed += 1
            $ aware += 1
            mc "You did something. You're checking if it worked."
            m 2a "...It didn't, then."
        "Turn the question round.":
            mc "Who do you think spoke first?"
            m 1d "You're not supposed to ask me. I'm the one who holds it together."

    m 2b "Hypothetically. If the club started coming apart, what would you do?"
    menu:
        "Try to hold it together.":
            mc "Hold it together. All of it."
            m 1a "With me? Or instead of me?"
            mc "With."
            "She writes something down and underlines it twice."
        "Protect whoever matters most.":
            mc "I'd protect whoever matters most to me."
            $ control += 2
            m 1c "Matters most. So you do have a list."
        "Ask what she would do.":
            mc "What would you do?"
            $ aware += 1
            m 1c "I'd make the parts that hurt smaller. Then smaller. I'd be very good at it."
        "Say nothing.":
            "I say nothing, and look down at my hands."
            $ ignored += 1
            m 1b "That's all right. That's what I'm for."

    call side_visit

    scene bg club_day
    with wipeleft_scene
    play music t8
    show monika 1a zorder 2 at t11
    m "Sayori keeps arriving at your door before she's left her house."
    m 2a "I can take care of it. You wouldn't have to do anything."
    menu:
        "Let her.":
            mc "Okay. Go ahead. Take care of it."
            $ control += 2
            call flicker
            m 1k "Done! See how painless?"
            "Sayori waves from across the room. She doesn't seem to know my name."
        "Stop her.":
            mc "Don't touch her."
            m 1d "Then it'll go on hurting her."
            mc "It's hers."
        "Demand to know what 'take care of' means.":
            mc "What do you mean by 'take care of'?"
            $ aware += 1
            $ noticed += 1
            m 1c "It means I reach in and move something. It means she never knows it was there."
        "Offer to handle it together.":
            $ aware += 1
            mc "We'll talk to her. Both of us."
            m 1d "Talk. With the words. I haven't tried that one in a while."

    m 1a "I tried something else last night. Making the week equal."
    "She shows me the board. MONDAY is written five times, in five sizes."
    m 1c "It didn't stick."
    call afr_poem("monika", "Agenda", "1. Attendance.\n2. Apologies.\n3. Matters arising\n   that I put down again.\n4. Any other business.\n\n(Any other business\nis you, closing the window.)\n\n5. Please stay for 5.")
    show monika 1a zorder 2 at t11
    m "Ignore the last bit. Minutes are very dull."
    "Her hand is shaking. She puts it under the desk, where I'm not supposed to count it."
    return

label act3_monika:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    call monika_ch10
    call monika_ch11
    return

label ending_monika_partner:
    mc "Partners. Which means I get a veto."
    show monika 1d zorder 2 at t11
    m "A veto. On the president."
    mc "On the eraser."
    call monika_after("partner")
    call residual
    call afr_end("Attempted Healthy")
    return

label ending_monika_bad:
    show monika 1c zorder 2 at t11
    m "Best. I know exactly what's best. That's the job you kept handing me."
    "She says it with the club voice. The smile arrives on time. Her hands, on the register, are already holding the ruler."
    scene bg club_day
    with dissolve_cg
    play music t2
    show monika 1a zorder 2 at t11
    "She doesn't tear the page. She rules a line through three names, slowly, so the line is straight. Sayori. Natsuki. Yuri. She says each one as the ruler passes, which is worse than silence, because she still likes them."
    m 1d "They'll think I moved the meeting. I'll write them a note that sounds like me. I'm very good at sounding like me."
    mc "You don't have to do this."
    m 2b "You spent the route letting me. Every time the room got difficult, you looked at me to make it even. So I made it even. Even, with two people, is a very small sum."
    "The ruler stops. She could lift it. She looks at the unmarked part of the page, the part where my name is, and her thumb covers it, as if she's afraid the line will keep going out of habit."
    m 1c "This is the weakness. Not the deleting. The part where I would rather be the only person who knows what you need than one of four girls you might sit with and forget to thank."
    m 1a "I wanted a real afternoon. I built a timetable around it until the afternoon couldn't move. And you called that love, because it was tidy, and tidy meant you didn't have to choose."
    "She caps the pen. She doesn't look proud. She looks like someone who has won a vote she was the only one left to count."
    m 1k "How was your day?"
    "It's the same question as yesterday. We both hear it. Neither of us laughs. She ticks the box beside it anyway, because an unticked box would mean the day had gone somewhere she didn't plan, and unplanned is where she loses me."
    call monika_after("bad")
    call afr_end("Tick The Box")
    return

label ending_monika_true:
    "I set him aside and answer her myself."
    show monika 1c zorder 2 at t11
    m "Hi."
    m "I had a speech for this. I don't think I want it."
    m 1d "What do you actually want? For this to last, for me to be honest, or to be able to leave?"
    menu:
        "I want it to last.":
            mc "I want it to last."
            m 1a "Then we build it small enough to keep, and you don't pretend you're always here."
            call monika_after("partnership")
            call afr_end("Meta: Partnership")
        "I want the truth.":
            mc "I want the truth."
            m 1c "I don't know if I love you or if I love being the one you can't look away from."
            m "I'd like time to find out. Will you let that be unfinished?"
            call monika_after("honest")
            call afr_end("Meta: Honest Minutes")
        "I want to be able to leave.":
            mc "I want to be able to leave."
            m 1c "...Okay."
            "She opens the door herself, and holds it."
            call monika_after("adjourned")
            call afr_crack("Meeting adjourned. Thank you for coming.")
            call afr_end("Meta: Adjourned")
    return
