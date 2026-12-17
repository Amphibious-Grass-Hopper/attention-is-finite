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
    scene bg club_day
    with dissolve_scene_full
    play music t9
    show monika 1d zorder 2 at t11
    "Festival morning. Monika is the only one setting up. She has been for some time."
    m "I can't get them to load in the right order. Arrive. I meant arrive."
    menu:
        "Take half the list.":
            mc "Give me two names."
            m 1c "You'd carry that?"
            mc "You've been carrying four."
        "Tell her she always knows what to do.":
            mc "You always know what to do."
            $ control += 2
            m 1k "Yes. Of course I do."
            "She turns back to the board, alone, and starts rubbing."
        "Ask how long she's been doing this.":
            mc "How long have you been doing this?"
            $ aware += 1
            m 1c "Count the eraser marks. Then stop, please, because I couldn't."

    m 2a "I could lock the door. Just the two of us on stage. Nobody else gets hurt if nobody else is there."
    menu:
        "Leave it unlocked.":
            mc "Leave it unlocked. Please."
            "She keeps her hand on the key until the hand gets tired. Then she gives the key to me."
        "Lock it.":
            mc "...Lock it, then."
            $ control += 2
            call flicker
            m 1a "Click."
        "Ask if that's what she wants, or what's easiest.":
            mc "Is that what you want, or just what's easiest?"
            $ aware += 1
            m 1d "Nobody's asked me to tell those apart."

    m 1a "So. Where does that leave us?"
    menu:
        "Partners. You don't get to decide alone.":
            mc "Partners. You don't get to decide alone."
            if control >= 6:
                call ending_monika_bad
            else:
                call ending_monika_partner
        "You're in charge. Do what you think is best.":
            mc "You're in charge. Do what you think is best."
            call ending_monika_bad
        "Tell her you're listening, not him." if aware >= 2:
            call ending_monika_true
    return

label ending_monika_partner:
    mc "Partners. Which means I get a veto."
    show monika 1d zorder 2 at t11
    m "A veto. On the president."
    mc "On the eraser."
    scene bg residential_day
    with dissolve_cg
    play music t2
    show monika 1a zorder 2 at t11
    "We walk the long way. She still isn't sure the second half of the street will be there."
    m "Sayori cried today. I didn't fix it."
    mc "How was that?"
    m 1c "Horrible. She hugged me afterwards."
    m 1a "I don't know what comes next. That's new. I think I'm allowed to hate it and keep it."
    call residual
    call afr_end("Attempted Healthy")
    return

label ending_monika_bad:
    show monika 1k zorder 2 at t11
    m "Best. I know exactly what's best."
    scene black
    with dissolve_cg
    "Three names are removed from the register, neatly, with a ruler."
    scene bg club_day
    with dissolve_cg
    show monika 1a zorder 2 at t11
    "A spotlight where the window was. Two chairs. No door."
    m "Welcome to the literature club! What a good turnout."
    m "Now ask me how my day was. Like last time."
    "I ask. She has the answer ready. She will have it ready every time."
    call afr_end("Control")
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
            call afr_end("Meta: Partnership")
        "I want the truth.":
            mc "I want the truth."
            m 1c "I don't know if I love you or if I love being the one you can't look away from."
            m "I'd like time to find out. Will you let that be unfinished?"
            call afr_end("Meta: Honest Minutes")
        "I want to be able to leave.":
            mc "I want to be able to leave."
            m 1c "...Okay."
            "She opens the door herself, and holds it."
            call afr_crack("Meeting adjourned. Thank you for coming.")
            call afr_end("Meta: Adjourned")
    return
