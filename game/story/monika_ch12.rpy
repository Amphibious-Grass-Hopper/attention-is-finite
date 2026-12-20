# Monika route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_monika.rpy.

label monika_after(kind):
    if kind == "partner":
        scene bg club_day
        with dissolve_cg
        play music t2
        "On Monday the sheet on the corkboard has been taken down. In its place there's a smaller one, on lined paper, in pencil: 'Meeting at 3:30. Come if you like. Stay if you want. Leave if you need to.'"
        show monika 1a zorder 2 at t11
        "She's at the whiteboard. It's blank. She's not wiping it, or writing on it. She's just looking at it, with a cup of tea in her hand that someone else made."
        m 1b "I'm trying a thing. It's called not knowing what happens next."
        mc "How is it?"
        m 1a "Awful. I'd like to do it again tomorrow."
        show sayori 1a zorder 2 at t21
        show natsuki 1c zorder 2 at t22
        "The door opens, and the others come in, one by one, arguing about the biscuits. Nobody looks at the clock. Monika doesn't, either. I notice, because I've been watching her hands, and they've stopped counting."
        hide sayori
        hide natsuki
        "After, in the music corridor, she plays me the tune that turns aside. This time, she lets it turn. It goes somewhere I didn't expect, and she laughs, and says, 'Oh. So that's where it goes.'"
    elif kind == "bad":
        scene black
        with dissolve_cg
        "I do exactly what she says. It's very easy. She's so good at it. Every morning there's a schedule, and every schedule is a kindness, and I follow each one, and I'm never late."
        scene bg club_day
        with dissolve_cg
        show monika 1a zorder 2 at t11
        "There are four chairs at the long table. Only two are ever used. Nobody's said anything about the others. I've stopped noticing the empty ones, the way you stop noticing a clock."
        m 1a "How was your day?"
        "I tell her. She listens, and nods, and ticks something. It's a good day. It's the same day. I think, at the very edge of a thought, that I've told her this before, and that she'll ask me again tomorrow."
        "The lock on the door is very quiet. I never hear it turn. I only notice, now and then, that there's a ribbon on her wrist, and that it's green, and that she's smiling."
    elif kind == "partnership":
        scene bg residential_day
        with dissolve_cg
        play music t2
        show monika 1a zorder 2 at t11
        "We build it small, as she said. A Tuesday and a Friday. A rule that the whiteboard stays blank on weekends. A key that lives in a shared jar, not around a neck."
        m 1b "I'm going to be bad at this. I'd like you to tell me when."
        mc "I will."
        m 1a "That's the nicest thing anyone's ever promised me. Please don't let it go to my head."
        "She looks, for a moment, at something to my left. A bit above and behind. The place where, if there's anything watching, it would be. She nods, slightly, and I think it's thanks."
    elif kind == "honest":
        scene bg club_day
        with dissolve_cg
        play music t6
        show monika 1c zorder 2 at t11
        "We don't finish it. That's the whole agreement. She keeps a notebook, a new one, and in it she writes the date and the minutes and a single honest line."
        m 1c "Today's line: I don't know if I love you, or if I love being someone you can't look away from."
        mc "That's allowed."
        m 1a "Is it? Good. Tomorrow's will be different. Or it won't, and then we'll know something."
        "She closes the book, without the rubber band. She leaves it on the table, open to the day. I find, at the end of the week, that I've started doing the same."
    elif kind == "adjourned":
        scene black
        with dissolve_cg
        show monika 1c zorder 2 at t11
        "She holds the door. She waits until I'm through. She waits until I've gone down the corridor, and past the corner, and a little way beyond it. She is, I think, being very careful not to watch."
        "Behind me, the club room is quiet. Then there's a single, soft sound. It might be a chair. It might be a pen being put down, a bit crooked, on a table."
        "I stand there a long time, in a corridor with no more corridor in it. And then, because I can't not, I turn and look."
        "The door is open. The light is on. She's at the whiteboard, facing the room, and she's writing, very slowly, something I can't read. She doesn't look back. I think it's the kindest thing she's ever done."
    return
