# Natsuki route, Chapter 11: Festival
# This chapter ends by calling one of the ending labels in route_natsuki.rpy.

default n11_opened_door = False

label natsuki_ch11:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t7
    "Festival morning is loud and bright and smells of fried dough. Lanterns hang in rows down the corridor. Every classroom has been turned into something else: a haunted house, a tea room, a stall selling fortunes in sealed paper fish."
    "Somebody's put a speaker in the stairwell, and it's playing a song with a lot of trumpets. It's the kind of noise that's meant to make you happy, and does, and a little bit doesn't."
    call festival_crowd
    call festival_opening
    scene bg club_festival
    with wipeleft_scene
    show natsuki 1c zorder 2 at t11
    "Natsuki's set up at the back of the club room, behind a table covered in a white cloth. She's laid the cupcakes out in rows on tiered stands, with tiny hand-lettered signs. She's tied a pink ribbon in her hair. She's very pale, and she's holding herself as stiffly as a soldier."
    if n10_stance == "keep":
        "The table's been pushed into the far corner, behind a screen of folded banners. She's built a little wall around herself, just high enough that you'd have to try to see in. There's a handwritten sign: 'SORRY, SOLD OUT.' The table's covered in cupcakes."
        n 1c "It's quieter back here. People can't... crowd."
        "She says it carefully. She doesn't want to be asked."
    elif n10_stance == "share":
        "The table's in the middle of the room, in the open, with the door propped wide. She's made a sign: 'TAKE ONE. DON'T MAKE A THING OF IT.' There's already a queue. Sayori's at the front, with a giant smile."
        s 4a "I'm having THREE. She said I could."
        n 4w "I said ONE! You're pushing it!"
        "It's so warm, so ordinary, so perfectly the way it should be, that I want to stand in the doorway for an hour and not blink."
    else:
        "The table's near the door, half in the light. She's made a sign: 'ONE EACH. PLEASE.' There's a short, polite queue. People take a cupcake, and say thank you, and she says, 'It's fine,' in a stiff voice, and watches them go as if she's lost something."
    "Through the door I can hear the crowd, and it's a happy sound, and it never seems to get any closer."

    "At noon, the readings begin in the main hall. We all go. It's packed, and loud, and gold with the afternoon sun coming through the high windows. Natsuki sits beside me, very straight, with her hands folded, saying nothing."
    "Sayori reads first. It's about a cloud shaped like a mitten, and it's funny, and a little sad. Yuri reads second. It's very quiet, and the whole room leans in, and she goes the colour of a tomato when they clap."
    "Then Monika says, in her warm clear voice, 'And now, Natsuki,' and the hall goes still, and a very small girl in a pink ribbon stands up, and I watch her walk to the front like someone walking to a high board."
    show natsuki 1c zorder 2 at t11
    "She's holding a single sheet of paper. She doesn't read it at first. She looks out at the faces, one after another, and I watch her find mine."
    n 1c "This is called 'Space on the Shelf'. It's short. Don't laugh. If you laugh I'll..."
    "She stops. She swallows. She looks down."
    python:
        nw_words = getattr(renpy.store, "nw", None) or []
        if len(nw_words) > 4 and nw_words[4]:
            nw4 = nw_words[4]
            nw_kept = True
        else:
            nw4 = "the gap at the end of the row"
            nw_kept = False
        nw_also = ""
        if nw_words and nw_words[0]:
            nw_also = nw_words[0]
    call afr_poem("natsuki", "Space on the Shelf", "I always leave a gap\nat the end of the row.\n\nIt isn't for a book.\nIt isn't for anything I own.\n\nIt's for whoever might come\nif there was room for them to.\n\nI used to think that was a silly way to live.\nThen someone sat in the chair I'd scooted,\nand I had to move a jar.\n\nIf I could keep one thing, it would be\n" + nw4 + ".\nI'm not asking for more.\nI'm asking for exactly that.\n\nI'm not very good at saying it,\nso I put it on a shelf.")
    if nw_kept:
        "I know that line. It's one I wrote with her, and she kept it."
        if nw_also and nw_also != nw4:
            "I remember choosing [nw_also] as well. She didn't put that one in."
    else:
        "I don't recognise the last line as mine. She wrote this one on her own."
    show natsuki 1g zorder 2 at t11
    "When she finishes, there's a pause so long that I hear the hall's old clock. Then someone, near the back, begins to clap. It spreads. It rolls through the room like a wave, and Natsuki stands there with her paper clutched to her chest, her eyes enormous."
    "She's looking at me. She's mouthing something. I can't tell what it is. I think it might be 'don't'. I think it might be 'don't stop'."
    hide natsuki

    scene bg club_festival
    with wipeleft_scene
    play music t9
    "Afterwards, in the empty club room, with the paper lanterns still lit and the floor covered in confetti, she finds the key to the shelf cupboard and turns it. The lock clicks. She doesn't take her hand off the handle."
    show natsuki 1c zorder 2 at t11
    "The shelf's emptier than I've ever seen it. There are barely twenty volumes left. She's standing in front of it, with her back to me, very straight. She doesn't say anything."
    n 1c "I counted, this morning. Twenty-three."
    n 1g "There's room. At the end. For the first time ever there's a lot of room. And I can't make myself like it."
    "She turns round. She's got the cards in her hand, the four little index cards with their jars, and she holds them very carefully, as if they're hot."
    n 1l "Last thing. I'm going to ask you, and you've got to say it straight. No jokes. Are you on the shelf, or aren't you?"
    n 4w "And don't say 'it's complicated'. Everything's complicated. I want to know which way you'd put yourself."
    menu:
        "I'm with you, but I'm not an object.":
            mc "I'm with you. But I'm not an object, and I'm not a jar. I walked here."
            if control >= 6 or (n10_stance == "keep" and control >= 4):
                "She smiles, and it's the most beautiful smile I've ever seen on her. And it's not quite for me. It's for the card in her hand."
                n 1l "That's what you'd say. I wrote it. I wrote that one down."
                call ending_natsuki_bad
            else:
                call ending_natsuki_good
        "Put me wherever you want.":
            mc "Put me wherever you want, Natsuki."
            $ control += 2
            call ending_natsuki_bad
        "Speak to her from outside the screen." if aware >= aware_true:
            call ending_natsuki_true
    return
