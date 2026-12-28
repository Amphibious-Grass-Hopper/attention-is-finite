# Monika route, Chapter 4: Poems for Two

default m4_read_aloud = False

label monika_ch4:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "Partners day, and she doesn't need to announce it. She's already walked across the room, and put a hand on the back of my chair, and said, quietly, in a voice meant only for me, 'I thought you and I could take the office.'"
    show monika 1a zorder 2 at t11
    "The office is a small side room off the club room, with a cracked window, a filing cabinet, and a battered upright piano under a dust sheet. Nobody uses it. It smells of old paper and cold radiators. She's brought two chairs in. She's put them quite close."
    m 1a "Is this all right? I know it's a bit small. I thought we'd get less interruption."
    mc "It's fine. It's nice."
    m 1b "Good. Because I'm horribly competitive about poems, and I'd hate anyone to hear me lose."
    "She's laughing as she says it. She isn't joking. I can tell, because her hand, on the arm of the chair, has gone tight."
    call monika_poem_game(4)
    call monika_reply_poem
    show monika 1a zorder 2 at t11
    "She's watching me read it. I can feel it, like a lamp on my neck. When I look up, she's got her chin on her hand, and a very careful expression, as if she's waiting for a verdict from a judge she's decided not to fear."
    m 1b "Well? Is it any good? You can be honest. I'm a big girl."
    menu:
        "Say it's the most honest thing she's written.":
            mc "I think it's the most honest thing you've written. Isn't it?"
            $ aware += 1
            $ attend("monika", 2)
            m 1d "...Is it?"
            m 1c "That's... yes. It might be. I've never put the numbers on the real ones."
            "She says it so quietly. She puts the paper down. She puts her hand on top of it, as if it might blow away."
        "Say you liked the last line.":
            mc "I liked the last line. 'Please don't leave the room.'"
            $ attend("monika", 2)
            m 1a "Did you? It's not very professional."
            mc "It isn't. That's why."
            "She laughs, and it's the real one, the one that breaks a bit in the middle. She covers her mouth. She looks, for a moment, astonished at herself."
        "Say it's very well formatted.":
            mc "It's really neat. Great formatting."
            $ control += 1
            $ ignored += 1
            m 1k "Thank you! I do like a good margin."
            "She says it brightly. She takes the page, and folds it, and puts it in her folder. I can see I've given her exactly the answer she wanted, and exactly the wrong one."

    if mp_true > mp_tidy:
        "I look at the words again while she's finding her pen. Most of them are the true ones. I've given her the tired lines, the holding-up lines, the please. If the poem were a room, I'd have left the lights on."
        "She sees. I watch her read the page again, down the margin, with her finger, the way you check a bill. She stops at item four. She doesn't look up for a long moment."
    else:
        "I look at the words again while she's finding her pen. Most of them are the tidy ones. The turnout, the timetable, the snacks. I've kept it neat. She's good at neat. I'm not sure it was kind."
        "She sees. She reads it down the margin, with her finger, the way you check a bill, and I see the very small flicker, at item four, of something like disappointment, folded away so fast it might not have happened."

    "She doesn't file it straight away. She leaves the page on the piano lid, under the dust sheet's folded edge, as if the room might finish reading it for her."
    m 1a "Stay a minute. The others will assume we're still working. They're very good at assuming."
    "We sit. The radiator ticks. From the clubroom I can hear Natsuki arguing with a cupboard, and Sayori laughing once, and then not laughing."
    menu:
        "Ask if she meant the last line.":
            mc "Did you mean it? The line about not leaving."
            $ attend("monika", 1)
            m 1c "I meant the writing of it. Meaning it out loud is a different job."
            "Her thumb finds the corner of the page and bends it, then smooths it flat. I pretend I didn't see the bend."
        "Sit without talking.":
            $ attend("monika", 2)
            "I don't fill it. She looks at me once, as if she's checking I'm still choosing to be here, and then she looks at the window."
            m 1b "This is nicer than a meeting. Don't tell the meeting."
        "Say we should get back.":
            mc "We should go back. They'll wonder."
            $ control += 1
            m 1k "Of course. Wondering is untidy."
            "She says it lightly. She picks the page up a second before she needed to."

    scene bg corridor
    with wipeleft_scene
    "On my way out, a bright voice calls my name. I turn. Sayori's standing by the lockers, holding a juice box with a straw in it, and swinging it slightly, back and forth. She's smiling a bit too much."
    show sayori 1k zorder 2 at t11
    s 1k "Hey! You were in the office with Monika for ages. It looked really cosy. I'm not jealous! I'm just saying. I noticed."
    s 1l "She's so clever. She always knows what to say. I'm really glad you've got someone like that. Someone who... who can do it right."
    "She says it brightly, and the straw trembles in her fingers. I'm not sure she knows she's looking at the door of the office, with the particular, fixed attention of someone trying not to."
    hide sayori
    call switch_offer("sayori")
    if switch_pending or afr_ended:
        return

    scene bg residential_day
    with wipeleft_scene
    "I read her poem again on the way home, under a streetlight. There's a note in the margin that I hadn't seen. It's in very small, very tidy handwriting, and it says: 'Please keep this. Don't let me file it.'"
    "I put it in my inside pocket, next to the green rubber band. It's warm there. It's the warmest I've been all day."
    stop music fadeout 3.0
    return
