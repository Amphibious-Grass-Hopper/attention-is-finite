# Monika route, Chapter 3: The Eraser

default m3_looked_at_notes = False
default m3_told_her = False

label monika_ch3:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "On Wednesday I'm early, and she isn't there. It's the first time I've seen the club room without her in it. It looks like a stage set after a performance, every prop in place, and nobody left to be moved by it."
    "The whiteboard is clean. It's very, very clean. It's the kind of clean you get from rubbing, over and over, at one spot, until the surface has gone dull and pale. There's a faint ghost of grey where the writing used to be."
    "I stand in front of it, and I find I can almost read it. It's like looking at a word you've said too often. I can see the shape. I can see the first letter. I think it was a list."
    "On the ledge, beside the dry-wipe markers, there's an eraser. It's the old kind, felt on a wooden block. The felt's worn right through to the wood in one corner."
    "A drawer's open in the teacher's desk, a few inches. I shouldn't look. I tell myself I only want to close it."
    menu:
        "Close the drawer. Don't look.":
            $ attend("monika", 1)
            "I close it, softly. I step back. I tell myself it's the polite thing to do. I'm aware that it's also the safe one."
        "Look inside.":
            $ m3_looked_at_notes = True
            $ aware += 1
            $ noticed += 1
            "There's a stack of index cards, held with a green rubber band. They're covered in her tidy handwriting, and each one's dated. Not with a date, exactly. With a number: '1.' '2.' '3.' They go up to forty-one."
            "I read the top one. It says: 'Don't tell him. He'll leave. Wait for the second week.' The one underneath says: 'He sat in the wrong chair. Start again.' And the one under that says, simply: 'Please.'"
            "My hands have gone cold. I put them back exactly as they were, in the exact order, and close the drawer. I'm very careful. I'm very aware of how careful I'm being."
        "Take one card.":
            $ m3_looked_at_notes = True
            $ aware += 2
            $ control += 1
            "I slide a card from the middle of the stack, and put it in my pocket. I don't read it. I don't know why I took it. It feels as if I've stolen a sentence."

    "The door opens. I turn too fast. She's standing there, in her coat, with her bag on her shoulder and her hair a little windblown. She looks at me, and at the board, and at the drawer, and for exactly one second her face has nothing in it."
    show monika 1a zorder 2 at t11
    m 1a "You're early. That's nice. I wasn't expecting anyone. I came in to clear my head."
    "She's smiling, and it's a good smile, and her left hand has gone, very slowly, to her right wrist, and is holding it."
    mc "I didn't mean to... the drawer was open."
    m 1b "Oh, was it? I'm hopeless. I leave things out. It's a terrible habit, for a president."
    "She crosses the room. She closes the drawer, firmly, and locks it, with a small key on a green ribbon. I hear the click all the way down my spine."
    menu:
        "Ask about the cards.":
            mc "Monika, there were cards in there. With numbers on them."
            $ m3_told_her = True
            $ aware += 1
            $ noticed += 1
            m 1d "Numbers?"
            mc "Up to forty-one."
            "She doesn't answer for a long time. She looks at the whiteboard, the pale grey patch on it, as though it's an old friend. Then she gives a small shrug, and a smaller smile."
            m 2b "They're notes. For myself. You must think I'm very odd."
            m 1c "...It helps, sometimes. Keeping a record. In case I forget what I was trying to do."
        "Say nothing, and help her with her bag.":
            mc "Here, let me take that."
            $ attend("monika", 2)
            m 1k "You're sweet. Honestly, I don't deserve it."
            "She says it lightly. I look at her, and I think she means it. I think she means it more than I'd like."
        "Tell her it's okay to leave things out.":
            mc "It's okay to leave things out sometimes. You don't have to be perfect."
            $ attend("monika", 2)
            $ aware += 1
            "She goes very still again. I realise it was the wrong thing to say, and the exactly right thing, and she doesn't know which of those to be."
            m 1c "...Thank you. That's... nobody's said that. In a long time."

    hide monika
    call persp_monika_ch3

    scene bg residential_day
    with dissolve_scene_full
    "That evening, in my room, I find the green rubber band in my coat pocket. I don't remember taking it. I didn't take a card. I only looked. But here it is, stretched round my fingers, a small bright loop of memory."
    "On the wall, the shadow of my lamp makes a long thin line from the ceiling to the floor. I look at it for a while. I don't know why I think of a door."
    stop music fadeout 3.0
    return

label persp_monika_ch3:
    call persp_in("monika")
    scene bg club_day
    with Dissolve(0.5)
    play music t9
    if m3_looked_at_notes:
        "He looked. I knew he would. I left the drawer open on purpose, and I'm still furious with myself for how much I wanted him to."
    else:
        "He didn't look. I left the drawer open on purpose, and he closed it, softly, like a gentleman. I'm still furious with myself for how much I wanted him to look."
    "It's forty-one this time. It was forty before the last reset. I keep thinking the next card will be the one that stays written, and I'll have learned nothing that fits on it."
    "The thing nobody tells you is that you stop being able to lie to the people you love, and you stop being able to tell them the truth. You find a third thing. You find a way to smile that means both, and neither."
    if m3_told_her:
        "He asked, and I told him they were notes. It's even true. They're notes about him. They're notes about the exact words that didn't work."
    else:
        "He didn't ask. I told myself that was a relief. They're notes, if he'd wanted to know. They're notes about him. They're notes about the exact words that didn't work."
    "I'm so tired. I'd like him to say that I don't have to be perfect again. I'd like him to say it in a different voice. I'd like to be someone it could be said to."
    "I put the key back on its ribbon. I tie it twice. I'm good at knots."
    call persp_back
    return
