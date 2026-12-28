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
    "Wednesday. At least, the board says Wednesday, and Monika stands next to it as if on guard."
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
    $ afr_route_box = route
    $ attend(route, 3)
    "I sit down. Three other chairs are pushed in, all at once."
    call jealousy_spike(route, None, "chair")
    return

default sv_seen = []

# A short visit to someone who isn't the primary girl.
# already_out: the caller is already in the corridor, so don't walk out a second time.
# Each other girl gets this once. When they have all had it, the corridor stays empty.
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
    python:
        sv_names = ["sayori", "natsuki", "yuri", "monika"]
        sv_others = [g for g in sv_names if g != route and g not in sv_seen]
        sv_girl = None
        if sv_others:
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
            sv_seen.append(sv_girl)
    if sv_girl is None:
        "The corridor is empty. Whoever was out here has already had their minute."
        return
    if sv_girl == "sayori":
        "Sayori is halfway down the corridor, holding a bun in both hands as if she has forgotten what a bun is for. She sees me, and the smile arrives after the eyes."
        show sayori 1k zorder 2 at t11
        s "Oh. Don't mind me. I'm just practising being fine."
        "There's a crumb on her cuff. I think she has been standing here longer than someone stands when they are only passing through."
        menu:
            "Stop and talk with her.":
                mc "Hey. Have you got a minute?"
                $ attend("sayori", 1)
                $ noticed += 1
                s 1x "You stopped. Okay. That'll last me a while."
                s 1a "I saved you the middle. The middle is the sweet part. I don't know why I did that."
                "She looks pleased, and a little frightened of being pleased."
            "Say you have to get back.":
                mc "Sorry, I need to get back."
                $ ignored += 1
                s 1a "Go on, then. I'll be exactly here."
                "When I come back past, she is exactly there. The bun is gone. She isn't."
    elif sv_girl == "natsuki":
        "Natsuki is by the window with a lunch tin held against her chest. When she hears me, she turns the dent in the tin toward the wall."
        show natsuki 1c zorder 2 at t11
        n "If you're looking for her, she's inside. Obviously."
        "Her ears are pink. I think she came out so nobody would see her waiting, and then I saw her."
        menu:
            "Ask how she's been.":
                mc "How have you been, Natsuki?"
                $ attend("natsuki", 1)
                $ noticed += 1
                n 1g "...Nobody's asked that since the first Tuesday. Whichever one that was."
                n 5s "Don't make it a thing. There was a spare cupcake. It was going to get thrown out. That's the only reason."
                "She doesn't hold the tin out. She also doesn't put it away."
            "Walk past.":
                mc "I just needed some water."
                $ ignored += 1
                n 5s "Yeah. Figures."
                "In the window, her reflection stays facing me after she has turned."
    elif sv_girl == "yuri":
        "Yuri is against the wall with a book closed against her chest, not open. She looks up, then at the book, as if she would rather I had seen that."
        show yuri 1u zorder 2 at t11
        y "I was just getting some air. I'll go back in. Sorry."
        "It's the same corridor as always. She is looking at one part of it as if the light is thinner there."
        menu:
            "Stop and talk with her.":
                mc "Stay a minute?"
                $ attend("yuri", 1)
                $ noticed += 1
                y 1u "You stopped. I didn't think you would."
                y 2a "You don't have to. I mean it. The chair in there was very loud, and this bit of floor is quieter."
            "Say you have to get back.":
                mc "Sorry, I need to get back."
                $ ignored += 1
                y 2a "Of course. I'll be here. Or I won't. It's the same corridor."
    else:
        "Monika is by the noticeboard with a pen uncapped and nothing written under it yet. She smiles when she sees me. Her hand closes on the pen a second later than the smile."
        show monika 1a zorder 2 at t11
        m "Water. Good. You've been in there a while."
        menu:
            "Stop and talk with her.":
                mc "Have you got a minute?"
                $ attend("monika", 1)
                $ noticed += 1
                m 1b "I do. I was hoping you'd use it."
                m 1a "I won't write this down. Not yet. You don't have to look so worried."
                "I think she already has."
            "Say you have to get back.":
                mc "Sorry, I need to get back."
                $ ignored += 1
                m 1c "Then you should. I'll mark that you came out."
                "She doesn't have a clipboard with her. I can't tell if that makes it better."
    return

# The notebook. Qualitative only: no scores, no thresholds said out loud.
label journal_offer:
    "The notebook from the poem days is in my bag. The page with the names is still mostly blank."
    menu:
        "Open it.":
            call relationship_journal
        "Leave it shut.":
            "I leave it shut. The page can stay blank a bit longer."
    return

label relationship_journal:
    scene bg notebook
    with dissolve_scene_full
    "I open it on my knee. The handwriting is mine, and some of it I don't remember meaning."
    python:
        j_lines = []
        j_top = max(attention.values()) if attention else 0
        j_high = [g for g in girls if attention.get(g, 0) == j_top and j_top > 0]
        if not j_high:
            j_lines.append("I haven't really sat with anyone yet. The page looks like I meant to.")
        elif len(j_high) > 1:
            j_lines.append("I've been splitting my time. The page won't pick a name for me.")
        else:
            j_lines.append("Most of the afternoons have gone to %s. I didn't write that down on purpose." % afr_gname[j_high[0]])
        j_left_out = [afr_gname[g] for g in girls if neglect.get(g, 0) >= 2 and g != route]
        if j_left_out:
            j_lines.append("I keep not seeing %s. The blank next to the name is starting to look like a choice." % " and ".join(j_left_out))
        else:
            j_lines.append("Nobody has been left waiting long enough that I had to write it down. I don't trust that.")
        if noticed > ignored:
            j_lines.append("I've been writing down the strange things. The page is getting crowded.")
        elif ignored > noticed:
            j_lines.append("There are gaps where I decided not to look. The gaps are the longest lines.")
        else:
            j_lines.append("Some things I wrote down. Some I crossed out. They take up the same amount of page.")
        if left_girls:
            j_who = afr_gname[left_girls[-1]]
            if left_state.get(left_girls[-1]) == "abrupt":
                j_lines.append("I left %s quickly. The sentence is short because I didn't stay to finish it." % j_who)
            else:
                j_lines.append("I left %s, and I tried to say it kindly. The page can tell I tried." % j_who)
        if sv_seen:
            j_lines.append("In the corridor I stopped for %s." % " and ".join(afr_gname[g] for g in sv_seen if g in afr_gname))
        if yw:
            j_lines.append("Yuri's page still has a line of mine on it. I can read it. I'm not sure she meant me to keep it.")
        if nw:
            j_lines.append("Natsuki's page has a word I picked, underlined so hard the paper is thin.")
        if sw:
            j_lines.append("Sayori copied one of my lines. She wrote it larger than the rest, as if size could make it stay.")
        if mw:
            j_lines.append("Monika's page is a list. One item is in my handwriting, and she hasn't crossed it out.")
        if int_walked:
            j_walk = [afr_gname[g] for g in int_walked if g in afr_gname]
            if j_walk:
                j_lines.append("%s left the room. I wrote the door, not what was said." % " and ".join(j_walk))
        if int_total:
            j_lines.append("There was an argument that wasn't about a poem. I didn't write down who started it.")
        if int_wounds:
            j_lines.append("Someone said a thing that can't be put back. I didn't copy it onto the page.")
        if nb_sayori_told:
            j_lines.append("Mrs Ishida watches the lamp in the evening. I wrote it down so I would remember the street is watching too.")
        if nb_natsuki_adult:
            j_lines.append("I said I would tell a teacher what I was told about Natsuki. I wrote the promise, not the guess.")
        elif nb_natsuki_heard:
            j_lines.append("Someone on Natsuki's street hears the green door. I haven't told anyone who could do more than listen.")
        if nb_yuri_neighbour:
            j_lines.append("The woman next door keeps asking Yuri in. She keeps thanking her and taking nothing. I didn't write the woman's name where Yuri might see it.")
        if nb_monika_resident:
            j_lines.append("A man on Monika's road has never heard the piece end. I didn't write the bar.")
        if daichi_confronted:
            j_lines.append("I told Daichi I saw him. The page doesn't have his answer. I already know it.")
        elif daichi_seen:
            j_lines.append("I saw the corridor. I picked up the book. I didn't say his name.")
    $ j_i = 0
    while j_i < len(j_lines):
        $ j_line = j_lines[j_i]
        "[j_line]"
        $ j_i += 1
    "I close it before I can add a number. Numbers are how this started."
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
    $ afr_mark_ending(title)
    # A gallery replay should not add a playthrough, and it should not start the final day by itself.
    if not afr_replaying and title not in ("Ledger Closed", "You Left"):
        $ afr_log_run()
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    "Ending: [title]"
    if not afr_replaying and afr_true_ready() and not afr_ending_seen("Ledger Closed"):
        call ending_ledger_closed
    return
