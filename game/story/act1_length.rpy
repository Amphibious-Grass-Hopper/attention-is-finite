# Extra Act 1 time. Day 0 used to end at the gate. Day 3 used to start already in the club.
# These scenes only mention a girl if the player actually spent the previous afternoon with her.

label d0_class:
    scene bg class_day
    with wipeleft_scene
    play music t3
    "By the time I get to the classroom, the wrappers are gone and so is she."
    "I sit down with the blank one still in my pocket. It has no brand on it. I keep checking, as if a name might appear if I look from a different angle."
    "The English teacher pins a notice to the board without looking at any of us. Literature Club. After school. Room at the end of the corridor. One chair still free, she says, and then she starts the lesson as if a chair were an ordinary thing to mention."
    "I copy the date. I copy it twice, because the first one looks like yesterday's."
    menu:
        "Read the notice again at lunch.":
            $ noticed += 1
            "At lunch I go back to the board. The notice is still there. Under the club's name, in pencil, someone has written a time and then rubbed it out so hard the paper is thin."
            "I can't read the time. I can read that somebody wanted it gone."
        "Ask the boy by the window what the club is like.":
            "The boy in the window seat is already talking to three people at once. I wait for a gap that doesn't come."
            mc "The literature club. Is it..."
            "He grins before I've finished."
            "He says it's the quiet room, and that quiet rooms are either nice or a trap, and that I look like the sort of person who would go and find out. Then someone calls him and he's gone."
        "Leave it.":
            $ ignored += 1
            "I don't go back to the board. The lesson is about a poem I can't keep in my head. Every time I reach the last line, I've lost the first."
    "At the end of the day I walk past the club door. It's shut. I can hear a marker on a board, and then a laugh I know, and then the laugh stopping as if someone has put a hand over it."
    "I don't knock. Tomorrow, I tell myself. The chair will still be there."
    "On the way home the blank wrapper is still in my pocket. I take it out at the corner. For a second I think there's writing on the inside. There isn't. I put it back anyway."
    return

label d3_morning:
    scene bg residential_day
    with dissolve_scene_full
    play music t2
    "Wednesday, and I remember leaving the house. That feels like a small victory, and I don't examine it."
    "Sayori is at the corner again, earlier than me, with her bag between her feet and a sweet she's forgotten to unwrap."
    show sayori 1a zorder 2 at t11
    s "Morning. You look like you slept. I'm choosing to be offended."
    mc "You were early."
    s 1b "I was awake. That's different. Awake just means the ceiling got boring."
    "We walk. She offers me half the sweet once she's remembered the paper. I take it. It's lemon, and a bit warm from her pocket."
    if not visited:
        s 1x "You vanished yesterday. I looked. I'm very good at looking and very bad at finding."
        mc "I was there."
        s 1a "Were you? Then I looked in the wrong chairs. I do that."
    elif visited[-1] == "sayori":
        s 4a "You stayed with me yesterday. I checked, in case I'd made it up."
        mc "You didn't make it up."
        s 1l "Good. I do that too, sometimes. Make the nice bits bigger so they'll fit the day."
        "She bumps my shoulder with hers, lightly, and doesn't apologise for it."
    elif visited[-1] == "natsuki":
        s 1a "You were with Natsuki for ages. She went pink. I saw. Don't tell her I saw."
        mc "I won't."
        s 1x "She pretends she doesn't want a chair next to hers. She moves her bag off it anyway. I notice things like that. It's not a nice hobby."
    elif visited[-1] == "yuri":
        s 1a "You and Yuri were very quiet. The good quiet, I think. I didn't come over. Quiet looks breakable."
        mc "You could have."
        s 1k "I could have. I counted to twenty and then I counted again. That's me being brave and also not."
    else:
        s 1a "Monika had you for the last bit. She does that. She doesn't take the first chair. She takes the one you end on."
        mc "It was just the afternoon."
        s 1x "I know. I'm not cross. I'm just writing it down in my head, where I keep the things I'm not cross about."
    "At the gate she stops and reties a lace that was already tied."
    s 1a "If I fall asleep in the club, poke me. Not hard. Just enough that I know the room is still there."
    mc "I will."
    s 4r "You're good at that. The still-there part."
    hide sayori
    "She goes in ahead of me. I watch the bow at the back of her hair until the corridor turns, and then I follow."
    return
