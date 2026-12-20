# Act 2 opening, route lock and side visits shared by every route

default route = "sayori"
default control = 0     # how far the player lets her take over
default aware = 0       # how far she is allowed to know

label act2_open:
    $ persistent.afr_act2 = True
    scene black
    with dissolve_scene_full
    "Act 2: Tightening"
    scene bg club_day
    with dissolve_scene_full
    play music t6
    "Monday. At least, the board says Monday, and Monika stands next to it as if on guard."
    "There are still five of us. There is still tea. There is noticeably less afternoon."
    "The clock starts at half past three and by the time I've sat down it says four."
    show monika 1b zorder 2 at t11
    m "Festival week! So we all need to use our time sensibly."
    m 2a "There isn't enough for everyone to have all of it."
    "Nobody laughs. It didn't sound like a joke."
    hide monika
    "Four people are each busy with something, and each has left the chair beside her empty."
    $ fav = favourite()
    if fav == "sayori":
        "Without meaning to, I've already turned toward Sayori."
    elif fav == "natsuki":
        "Without meaning to, I've already turned toward Natsuki."
    elif fav == "yuri":
        "Without meaning to, I've already turned toward Yuri."
    else:
        "Without meaning to, I've already turned toward Monika."
    "Whose chair do I take?"
    menu:
        "Sayori's.":
            $ route = "sayori"
        "Natsuki's.":
            $ route = "natsuki"
        "Yuri's.":
            $ route = "yuri"
        "Monika's.":
            $ route = "monika"
    $ attend(route, 3)
    "I sit down. Three other chairs are pushed in, all at once."
    call jealousy_spike(route, None, "chair")
    return

# A short visit to someone who isn't the primary girl
label side_visit:
    scene bg corridor
    with wipeleft_scene
    "I step out for water. One of the others is in the corridor."
    if route != "sayori":
        show sayori 1k zorder 2 at t11
        s "Oh! Don't mind me. I'm just practising being fine."
        menu:
            "Stop and talk with her.":
                mc "Hey. Have you got a minute?"
                $ attend("sayori", 1)
                $ noticed += 1
                s 1x "You stopped. Okay. That'll last me a while."
            "Say you have to get back.":
                mc "Sorry, I need to get back."
                $ ignored += 1
                s 1a "Go on, then. I'll be exactly here."
                "When I come back past, she is exactly there. Exactly."
    else:
        show natsuki 1c zorder 2 at t11
        n "If you're looking for her, she's inside. Obviously."
        menu:
            "Ask how she's been.":
                mc "How have you been, Natsuki?"
                $ attend("natsuki", 1)
                $ noticed += 1
                n 1g "...Nobody's asked that since the first Tuesday. Whichever one that was."
            "Walk past.":
                "I mumble something about needing water and keep walking."
                $ ignored += 1
                n 5s "Yeah. Figures."
                "In the window, her reflection stays facing me after she has turned."
    return

# Something of the other girls leaking into an ending
label residual:
    if route != "yuri" and attention["yuri"] >= 4:
        "On the desk there is a cup of tea I didn't pour. It is still hot."
    elif route != "natsuki" and attention["natsuki"] >= 4:
        "There is a cupcake wrapper in my pocket, folded very small, very neatly."
    elif route != "sayori":
        "For one frame, the person beside me is wearing a red bow."
    else:
        "For one frame, the voice saying my name is Monika's."
    return

label afr_end(title):
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    "Ending: [title]"
    return
