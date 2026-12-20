# Yuri route, Chapter 10: Festival Eve

default y10_stance = ""
default y10_key_used = False

label yuri_ch10:
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "The school the night before the festival is full of people trying not to be in the way. Everyone's moving banners, or carrying chairs, or whispering last-minute fixes into each other's ears. It's loud, and bright, and entirely too busy for a quiet girl with a lamp."
    "I find her in the library at last. The door's ajar, and the main lights are off, and the green lamp is burning at the far end. She's sitting very upright, with her hands folded, and the shoebox on the desk in front of her."
    show yuri 1u zorder 2 at t11
    "She doesn't look up when I come in. I think she's been waiting a long time to be found."
    y 1u "You came. I wasn't sure... I thought you'd be with the others. With everybody. It's the eve, after all."
    mc "I wanted to be here."
    "She nods very slightly. It's the small nod of someone who's been told something she doesn't dare believe yet."
    y 2a "I want to show you the corner. Properly. Before tomorrow. I think it's close to the end of what it can do."
    "She stands, and picks up the lamp by its cord, and carries it, the way you'd carry something alive, to the corner where the shelves meet."
    "The corner's brighter than I remember. It's a clean pale line, a hand's breadth wide, running from the floor to the top of the shelving, so straight that it doesn't look like anything natural. The books on either side of it lean very slightly away."
    y 3a "It's open now. A bit. Do you see? The thin place isn't thin any more. It's a cut."
    "It makes no sound. It has no edge. I know, in the way you know the room's gone cold, that something is looking through it."
    y 1u "Take out your key."
    "I'd forgotten I had it. It's in my pocket. It's warm, which it shouldn't be."
    "In the pale line of the cut, at about the height of my hand, there's a small round keyhole. It's very neat. It wasn't there a second ago."
    y 1u "I don't know what happens if you use it. It might close. It might open. I think it depends on what you want."
    menu:
        "Open it, together.":
            mc "Let's open it. Together. Whatever's there."
            $ y10_stance = "open"
            $ y10_key_used = True
            $ aware += 2
            $ attend("yuri", 2)
            "She takes a quick, shaky breath. She puts her hand over mine, and we turn the key together. It turns very easily, like it's been oiled."
        "Keep it shut. Hold the key.":
            mc "I don't want it opened. Not yet. Maybe not ever."
            $ y10_stance = "closed"
            $ control += 2
            "I close my fingers around the key. She looks at me for a moment, with a look I can't read, and then nods, as if she'd expected it."
            y 1a "That's fair. It's yours to decide. I only wanted it to be a choice."
        "Give the key to her.":
            mc "It's your cut. You decide."
            $ y10_stance = "hers"
            $ attend("yuri", 1)
            y 2a "...Oh. Nobody's ever given me that. I don't know what to do with it."
            "She holds the key in both hands, very carefully. It looks heavy there."

    if y10_key_used:
        "The corner doesn't open like a door. It opens like an eye, slowly, from the middle outward, and the light that spills from it is the soft white of a screen in a dark room."
        "I can't see anything on the other side. I can only feel it. It's the feeling of being looked at by someone very kind who's had a very long day."
        call afr_meter_flash(1.2)
    else:
        "The line in the air brightens, and dims, and brightens, as though breathing. It doesn't open. It waits."
        call afr_meter_flash(0.8)
    show yuri 3a zorder 2 at t11
    "And then Yuri does something I don't expect. She turns, not to me, but a few degrees to the side. She lifts her chin, and looks out through the cut, at whoever's there."
    y 3a "Hello. I think you've been reading with us for a long time. I wanted to say thank you."
    y 1u "I'm not sure if you can hear me. I'm Yuri. You know that. You know most things about me. I'd just like to say it myself."
    "Her voice is steady, and very small. I look where she's looking, and I see nothing, only the cold pale line, and my own reflection in the lamp's green glass."
    y 2a "I don't know what you want from us. I don't think you're cruel. I think you've kept us here because you couldn't bear for it to end."
    y 1u "I know that feeling. I keep things. I've kept every ticket. I know what it's like to be afraid that a good day will just stop."
    y 3a "So, please, whatever's on the other side, be kind to him. He's been kind to me. He didn't have to be."
    call afr_crack("I am trying to be.")
    "The words aren't on the screen of the world, exactly. They're in the air between us, in a font that doesn't belong, and they're gone as soon as I've read them."
    "Yuri's face doesn't change. But a tear runs down her cheek, quick and clean. She doesn't wipe it."
    y 4a "Thank you. That's all I wanted. I wanted to be heard."
    hide yuri

    "The door bangs somewhere down the corridor. The spell breaks. Footsteps, laughter, Monika's voice calling, 'Is anyone still in there? It's nearly curfew!'"
    show monika 1a zorder 2 at t11
    "She appears in the library doorway, with her jacket over her arm and a faint flush, as though she's been running. Her gaze goes straight to the corner. She doesn't say anything. She doesn't look surprised."
    m 2b "Oh. You found it."
    "It's very quiet. She's not looking at us. She's looking at the line in the air, and her hand has gone to her sleeve, and she's twisting the cuff."
    m 1c "Yuri, you should lock up. Both of you should go home. It's... it's a big day tomorrow."
    "She says it so gently that it sounds like a wish."
    hide monika

    scene bg residential_day
    with wipeleft_scene
    "Outside, it's cold and clear, and all the stars are out, small and very sharp. Yuri walks beside me with the shoebox under her arm. She hasn't said a word since the library."
    "At the gate she stops. She takes something from her pocket, and holds it out. It's the key."
    y 1a "I think this is yours. Whichever way it turned."
    mc "Yuri..."
    y 2a "Tomorrow. Whatever you decide. I wanted tonight to be... honest. That's all."
    "She says it with a small, shy smile, and goes in. The porch light stays on until I'm halfway down the road."
    stop music fadeout 3.0
    return
