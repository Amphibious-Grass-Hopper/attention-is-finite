# Monika route, Chapter 11: Festival
# This chapter ends by calling one of the ending labels in route_monika.rpy.

default m11_took_stage = False

label monika_ch11:
    scene bg club_festival
    with dissolve_scene_full
    play music t7
    call club_room_look(2, True)
    "The festival is loud and bright and a bit chaotic, which I think is the best sort. There are paper stars on the windows, and a queue of parents at the door, and a banner that has already come loose at one corner."
    call festival_crowd
    call festival_opening
    scene bg club_festival
    with dissolve_scene_full
    "I arrive early, as she asked. Everyone's there. Sayori, in a cardigan, carrying a tray of biscuits she hasn't dropped yet. Natsuki, arguing with a stall of cupcakes. Yuri, at the back of the room, with a small bright face and a very tight grip on her notes."
    show monika 1a zorder 2 at t11
    m 1a "Welcome! Thank you for coming. We're running a few minutes late, which is exactly on time for us."
    "She's in a white blouse and a green ribbon. She's perfect. She's so perfect that I can hear it, a faint high note, like a glass being rubbed."
    hide monika
    $ afr_cameo("monika_mum", "formal", "neutral", "left")
    $ afr_cameo("monika_dad", "formal", "neutral", "right")
    "By the door, two people in very good coats are standing exactly where the queue starts, as if the queue had been arranged round them. I'd know them anywhere. She has her mother's height, and her father's way of being looked at."
    $ afr_alt("monika", "formal", "smile")
    "Monika crosses the room to them, and her smile is the one I've learned to watch. It's perfect, and it's the first one she's had to hold up since she walked in."
    $ afr_alt_clear("monika")
    monika_dad "A school festival. Well. It's a decent turnout. Student clubs are an excellent line on an application, Monika, but I'd hoped for something a little more... marketable."
    m 1a "It's a literature club, Dad. It's about the writing."
    monika_mum "Darling, you look thin. Have you been eating properly? We can only stay twenty minutes. The Hendersons are expecting us at four."
    "She reaches out and straightens Monika's green ribbon, a quick, practised movement. For a second her hand stays there, at her daughter's hair. Then she looks at her watch."
    "Neither of them looks at the paper stars. Neither asks which stall is hers."
    call monika_parents_festival
    menu:
        "Introduce yourself, and say what Monika has done for the club.":
            mc "Hello. I'm [player]. I'm in the club. Monika's the reason it exists. I think you should look at the poetry wall. She wrote half of it."
            $ attend("monika", 1)
            $ afr_cameo("monika_mum", "formal", "surprised", "left")
            monika_mum "...Did she?"
            "For a moment, they both look at the wall, and the wall looks back. It's the longest anyone has looked at it all day."
        "Stay out of it. Let her handle it.":
            "I stay where I am. Monika catches my eye across the room, only for a second, and then she turns her full attention back to her parents with the same flawless smile."
    "They leave at the nineteenth minute. Monika waves at the door long after it has closed. Then she turns, and her face has made itself neat again, and she's the president."
    $ afr_cameo_hide("monika_mum")
    $ afr_cameo_hide("monika_dad")

    scene bg festival_stage
    with dissolve_scene_full
    "The readings start at two. One by one, they stand. Sayori reads a short, light thing about rain and strawberries, and the audience laughs in the right places. She sits down, relieved, and glances at me with a tiny thumbs-up."
    "Natsuki's poem is about a cupcake that refuses to rise. It's funny, and then, in the last line, it isn't. She sits very fast, with her arms crossed, as if the applause were a weather system."
    "Yuri reads in a hush. It's about a window, and a person on the other side of it. She doesn't look up. When she finishes, nobody moves for a second, and then there's a soft, uncertain rush of hands."
    show monika 1a zorder 2 at t11
    m 1a "And now... our president."
    "It's said in a small voice by Sayori, but she means it affectionately. Monika crosses to the front. She doesn't have her clipboard. I notice it at once: her hands are empty, and she doesn't know what to do with them."
    m 1b "I wrote something. Or tried to. I've had it in a drawer for a long time."
    if m10_door == "open":
        "She takes out a small sheet of paper. It's folded in four, and soft, with the creases gone white. She unfolds it carefully."
    elif m10_door == "locked":
        "She takes out a sheet of paper. It's crisp, and clean, and typed. I've never seen her read from anything typed."
    else:
        "She takes out a sheet of paper. It's creased and uneven, with some lines struck through in pencil."
    m 1a "It's called 'Minutes'."
    "She reads. The poem is short. It's a list, in the form of an agenda: apologies for absence, matters arising, any other business. Each item is a name. Beside each name is a very small, very honest sentence."
    "'Item three: Natsuki. Matters arising: she's braver than she thinks. Action: tell her.' 'Item four: Yuri. Any other business: I'd like to sit beside her, and say nothing, and not be afraid.'"
    "When she gets to the last item, she stops."
    m 1d "Item seven."
    "She looks up. She looks, I think, at me."
    if m10_door == "open":
        m 1a "Item seven: him. Matters arising: he held the door. Action: I'd like to find out what comes next."
    elif m10_door == "asked":
        m 1a "Item seven: him. Matters arising: he asked. Action: ask me again."
    elif m10_door == "locked":
        m 1a "Item seven: him. Matters arising: he trusts me. Action: I don't know what I'm going to do with that."
    else:
        m 1a "Item seven: him. Matters arising: he didn't answer. Action: I'll decide it for both of us."
    $ mw_kept = afr_word(mw, 5, "")
    $ mw_also = afr_word(mw, 0, "")
    if mw_kept:
        "Under the last item, in pencil, is a line from the page we wrote together: '[mw_kept]'."
        if mw_also and mw_also != mw_kept:
            "Higher up, in the margin, is [mw_also]. I remember choosing that one. She hasn't crossed it out either."
    "The room claps, warmly. She smiles at them. She sits, and her hand, on the chair arm, is shaking very slightly."
    hide monika

    scene bg corridor_festival
    with wipeleft_scene
    "At four, when the crowd thins, she finds me by the stairs. She's holding the green ribbon, with nothing on it. She must have taken the key off."
    show monika 1a zorder 2 at t11
    m 1a "So. Where does that leave us?"
    "The others have gone to look at the stalls. The corridor is quiet, and the afternoon light slants across it in long gold bars."
    menu:
        "Take the stage together. 'Partners. You don't get to decide alone.'":
            mc "Partners. You don't get to decide alone."
            $ m11_took_stage = True
            if control >= 6:
                call ending_monika_bad
            else:
                call ending_monika_partner
        "Tell her she's in charge. 'You know best.'":
            mc "You're in charge. Do what you think is best."
            call ending_monika_bad
        "Put your eye to the thing that counts, and answer her yourself." if aware >= aware_true:
            call ending_monika_true
    return
