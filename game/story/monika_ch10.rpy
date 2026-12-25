# Monika route, Chapter 10: Festival Eve

default m10_door = ""
default m10_stayed_late = False

label monika_ch10:
    scene bg club_festival
    with dissolve_scene_full
    play music t8
    call club_room_look(2, True)
    "The night before the festival, the club room looks like a stage set. Paper lanterns on a string. A banner that says WELCOME in four colours. A table of snacks arranged by height. Everything is exactly where the sheet says it should be."
    "There's nobody here but her."
    show monika 1a zorder 2 at t11
    m 1a "Oh. You came. I told everyone to go home early. They went. I think they were glad."
    "She's up on a stepladder, hanging the last lantern, with a pin between her teeth. She takes it out, and smiles at me over her shoulder, and for a second I can see exactly how many hours she's been here."
    m 1b "I'm nearly finished. Do you mind holding the ladder? It's a bit wobbly. It's always been a bit wobbly."
    "I hold it. It isn't wobbly. I think she's asked so that she has a reason to come down slowly."
    mc "Where are the others?"
    m 1a "Home. Safe. Sleeping, I hope. Sayori's mother was picking her up, and Natsuki said she'd be here at seven, and Yuri went to the library and I didn't stop her."
    "It's an odd list. It's the list of someone who has counted them out of the building, one by one, and checked the door."
    scene black
    with dissolve_scene_full
    "She turns the big light off. The lanterns come on, soft and low, a ring of small gold moons. It's very beautiful. I wonder, for a moment, whether she made it this beautiful so I wouldn't look at the door."
    scene bg club_day
    with dissolve_scene_full
    show monika 1a zorder 2 at t11
    m 1a "May I ask you something? You can say no."
    mc "Go on."
    m 1d "There's a key to this room. It's on a green ribbon. It's in my pocket. I could lock the door tonight, and keep it locked. I could make it so that nobody else comes. Nobody would get hurt, because nobody would be here to be hurt."
    m 1c "It's a terrible idea. I know it is. I've had it in my head for weeks, very politely, like a guest who won't leave."
    m 1a "What I'd like to know is whether you want me to."
    menu:
        "Ask her to leave it unlocked.":
            mc "Please leave it unlocked."
            $ m10_door = "open"
            $ attend("monika", 2)
            "She puts her hand on the pocket. She keeps it there for so long that her hand starts to shake."
            m 1c "...All right."
            "She takes the key out. It's small and silver on its faded green ribbon. She holds it out, palm up, and I take it. It's warm. I put it in my own pocket, and she watches it go in, and breathes out."
            m 1b "Oh. That's so much lighter than I expected."
        "Ask what she wants, and not what's easiest.":
            mc "What do you want? Not what's easy."
            $ m10_door = "asked"
            $ aware += 1
            $ attend("monika", 1)
            m 1d "I want you to ask me that again tomorrow."
            m 1c "I want to find out whether I'd say the same thing twice."
            "She half-laughs. It cracks in the middle. She doesn't hand me the key, and she doesn't take it out of her pocket either. It sits between us, an unanswered thing."
        "Tell her to do whatever she thinks is best.":
            mc "You know best. Whatever you decide is fine."
            $ m10_door = "locked"
            $ control += 2
            m 1a "...Thank you for trusting me."
            "She says it very gently. Then she goes to the door. She doesn't lock it. She only touches the lock, and rests her fingers there, and turns back to me with an expression I can't read."
            m 1d "You see how easy that was? How easy you made it? I'd like you to think about that tonight."
        "Say nothing.":
            $ m10_door = "silent"
            $ control += 1
            "I don't answer. I can't find the words. She waits, and the silence stretches, and I watch her read it, and make of it what she needs."
            m 1a "I see. Thank you for being honest."
            "She isn't upset. She says it so lightly that I realise she's already decided something, in the privacy of her head, and is tidying up after the decision."

    "We sit for a while on the club room floor, with our backs against the table leg, because I can't think of anywhere else I'd rather be. The lanterns make slow shadows on the ceiling."
    menu:
        "Stay with her until she's sleepy.":
            $ m10_stayed_late = True
            $ attend("monika", 2)
            "She talks. About small things. A teacher who hums when he's marking. The best brand of pencil. A cat she once saw sitting in the rain, completely calm, and how she'd envied it. Eventually her head slides, a quarter-inch at a time, to my shoulder."
            "She's asleep before the lanterns go out. I don't move. The clock says 3:41, then 3:42, and I let it."
        "Walk her home.":
            $ attend("monika", 1)
            "We walk through streets that are cold and silver. At her door, she turns and says, 'Thank you for this. It's the best Festival Eve I've had.' I say it's the first. She smiles, very small, and says, 'Is it?'"
        "Go home and let her rest.":
            $ ignored += 1
            "I say goodnight at the door. She says it back. She doesn't ask me to stay, and I don't offer, and the quiet between us is full and careful, and sits there like a shared secret."
    hide monika

    if aware >= aware_true:
        scene bg club_day
        with dissolve_scene_full
        call afr_meter_flash(1.5)
        "For a moment, the lanterns don't move. All of them, at once, hold still, as if someone were looking very hard."
        "I see a broken window hover at the edge of the room. There are four rows of numbers in it, and one of them is blinking. I look at it, and it turns away."
        show monika 1d zorder 2 at t11
        m 1d "Did you see that?"
        mc "I think so."
        m 1c "Then you're ready. Come early tomorrow."
        hide monika
    stop music fadeout 3.0
    return
