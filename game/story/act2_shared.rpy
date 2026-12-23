# Act 2 opening, route lock and side visits shared by every route

default route = "sayori"
default control = 0     # how far the player lets her take over
default aware = 0       # how far she is allowed to know
# True-ending gate. Noticing on a full route can pass it (Natsuki, the lowest, tops out at 14).
# Never taking those choices stays at 0, and two casual notices are no longer enough.
define aware_true = 6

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

# A short visit to someone who isn't the primary girl.
# already_out: the caller is already in the corridor, so don't walk out a second time.
label side_visit(already_out=False):
    if not already_out:
        scene bg corridor
        with wipeleft_scene
        "I step out for water."
    else:
        hide sayori
        hide natsuki
        hide yuri
        hide monika
    "One of the others is in the corridor."
    python:
        sv_names = ["sayori", "natsuki", "yuri", "monika"]
        sv_others = [g for g in sv_names if g != route]
        sv_top = max(attention[g] for g in sv_names)
        sv_weights = []
        for g in sv_others:
            sv_weights.append(1 + neglect.get(g, 0) * 2 + max(0, sv_top - attention.get(g, 0)))
        sv_roll = renpy.random.randint(1, sum(sv_weights))
        sv_girl = sv_others[-1]
        for g, w in zip(sv_others, sv_weights):
            sv_roll -= w
            if sv_roll <= 0:
                sv_girl = g
                break
    if sv_girl == "sayori":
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
    elif sv_girl == "natsuki":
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
    elif sv_girl == "yuri":
        show yuri 1u zorder 2 at t11
        y "I was just getting some air. I'll go back in."
        menu:
            "Stop and talk with her.":
                mc "Stay a minute?"
                $ attend("yuri", 1)
                $ noticed += 1
                y 1u "You stopped. I didn't think you would."
            "Say you have to get back.":
                mc "Sorry, I need to get back."
                $ ignored += 1
                y 2a "Of course. I'll be here. Or I won't. It's the same corridor."
    else:
        show monika 1a zorder 2 at t11
        m "Water. Good. You've been in there a while."
        menu:
            "Stop and talk with her.":
                mc "Have you got a minute?"
                $ attend("monika", 1)
                $ noticed += 1
                m 1b "I do. I was hoping you'd use it."
            "Say you have to get back.":
                mc "Sorry, I need to get back."
                $ ignored += 1
                m 1c "Then you should. I'll mark that you came out."
    return

# Something of the other girls leaking into an ending.
# Each girl who isn't the route, and who was actually attended, can leak. More than one may.
label residual:
    if route != "yuri" and attention["yuri"] >= 4:
        "On the desk there is a cup of tea I didn't pour. It is still hot."
    if route != "natsuki" and attention["natsuki"] >= 4:
        "There is a cupcake wrapper in my pocket, folded very small, very neatly."
    if route != "sayori" and attention["sayori"] >= 4:
        "For one frame, the person beside me is wearing a red bow."
    if route != "monika" and attention["monika"] >= 4:
        "For one frame, the voice saying my name is Monika's."
    return

label afr_end(title):
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    "Ending: [title]"
    return
