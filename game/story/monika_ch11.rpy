# Monika route, Chapter 11: Festival
# This chapter ends by calling one of the ending labels in route_monika.rpy.

default m11_took_stage = False

label monika_ch11:
    scene bg class_day
    with dissolve_scene_full
    play music t7
    "The festival is loud and bright and a bit chaotic, which I think is the best sort. There are paper stars on the windows, and a queue of parents at the door, and a banner that has already come loose at one corner."
    "I arrive early, as she asked. Everyone's there. Sayori, in a cardigan, carrying a tray of biscuits she hasn't dropped yet. Natsuki, arguing with a stall of cupcakes. Yuri, at the back of the room, with a small bright face and a very tight grip on her notes."
    show monika 1a zorder 2 at t11
    m 1a "Welcome! Thank you for coming. We're running a few minutes late, which is exactly on time for us."
    "She's in a white blouse and a green ribbon. She's perfect. She's so perfect that I can hear it, a faint high note, like a glass being rubbed."
    hide monika

    scene bg club_day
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
    "The room claps, warmly. She smiles at them. She sits, and her hand, on the chair arm, is shaking very slightly."
    hide monika

    scene bg corridor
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
        "Put your eye to the thing that counts, and answer her yourself." if aware >= 2:
            call ending_monika_true
    return
