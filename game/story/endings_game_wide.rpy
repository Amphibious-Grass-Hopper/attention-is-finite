# The three game-wide endings added in the ending plan (docs/endings_plan.md, section 6):
#   No Club Left   the girls turn on each other. Replaces the route's Act 3, like Collapse and Half and Half.
#   Ledger Closed  the true ending. Plays by itself once a meta ending has been seen for each girl, and from Final Day in the gallery.
#   You Left       the Close the game ending. It really quits the program, and the next launch plays one short scene.
# The gallery list and the record are in endings_gallery.rpy. The route endings are in <girl>_endings.rpy.
# Insult lines come from the same pools as the neglect arguments (interrupts.rpy and jealousy.rpy), so they are the real ones.
# Nothing here uses a girl's family, her illness or her self-harm as a weapon.

default persistent.afr_attn_totals = None
default persistent.afr_runs = 0
default persistent.afr_left_pending = False
default persistent.afr_left_who = ""
default persistent.afr_door_open = None
default afr_run_logged = False

init python:
    def afr_no_club_ready():
        """Arguments played out in full three or more times, and two or more girls cold at the start of Act 3."""
        cold = [g for g in girls if neglect.get(g, 0) >= 4]
        return x_fights >= 3 and len(cold) >= 2

    def afr_saved_totals():
        totals = persistent.afr_attn_totals
        return totals if isinstance(totals, dict) else {}

    def afr_saved_runs():
        runs = persistent.afr_runs
        return runs if isinstance(runs, int) and not isinstance(runs, bool) else 0

    def afr_log_run():
        """Adds this playthrough's attention to the totals kept across playthroughs. Once per playthrough."""
        if renpy.store.afr_run_logged:
            return
        renpy.store.afr_run_logged = True
        totals = afr_saved_totals()
        for g in girls:
            totals[g] = totals.get(g, 0) + attention.get(g, 0)
        persistent.afr_attn_totals = totals
        persistent.afr_runs = afr_saved_runs() + 1

    def afr_quit_game():
        """Closes the program for You Left. A test can replace this."""
        renpy.quit(save=True)

    # One sentence from each girl about the morning she remembers best, by which meta ending of hers has been seen.
    afr_ledger_lines = {
        "sayori": [
            ("Meta: The Next One", "I remember you saying you'd be there for the next one. You were. You always were."),
            ("Meta: While You're Looking", "I remember you looking, and me smiling anyway. It wasn't pretending. It was just being glad."),
            ("Meta: A Quiet Morning", "I remember the quiet one. The one where nobody needed anything. It was the nicest.")],
        "natsuki": [
            ("Meta: One Shelf", "You said no, and you stayed. I still don't know what to do with that. It's good, though."),
            ("Meta: Labelled", "I labelled you once. I'm sorry. I'd like to take the label off, if you'll let me."),
            ("Meta: Both Keys", "We held it together. Two keys. I complained the whole time. I'd do it again.")],
        "yuri": [
            ("Meta: Held Open", "You accepted it as it was. Neither of us called it healing, and it was kinder than healing."),
            ("Meta: Five Cups", "Five cups. You bargained for the others, even then. I thought about that for a long time."),
            ("Meta: Turned Toward The Room", "You said you couldn't hold it all, and you were right. I'm glad you said so to my face.")],
        "monika": [
            ("Meta: Partnership", "Small enough to keep. I've been practising that ever since."),
            ("Meta: Honest Minutes", "Unfinished on purpose. I think it's the only honest ending I've ever been given."),
            ("Meta: Adjourned", "I held the door. It was the hardest thing I've ever done, and I'd do it again.")],
    }

    def afr_ledger_line(g):
        for title, line in afr_ledger_lines[g]:
            if afr_ending_seen(title):
                return line
        return None

    # The sentence each girl is in the middle of when the player closes the game, and how she finishes it on the next launch.
    afr_left_cut = {
        "sayori": ("...and I told Mum I'd bring you round on Sunday, because she's been asking, and she said you'd always been so", "polite. You'd like her. She likes you."),
        "natsuki": ("...and I've got the second batch in the oven, so don't you dare go before you've tried one, because I'm not making them twice, I'm only", "joking. I would. Obviously I would."),
        "yuri": ("...and there's a passage in the third chapter that I think you'd like, because it's about a room that", "isn't what it seems. Sorry. I do that. Where was I?"),
        "monika": ("...so if we move the festival rehearsal to Thursday, then the only thing left on the list is the", "poems. Of course. Do you have yours?")}

    # What the most neglected girl says, to the empty chair.
    afr_left_worst = {
        "sayori": "Oh. Oh, you went. You went in the middle of the... that's okay. I know how to do this. I'll just put the biscuit away.",
        "natsuki": "Of course. Of course you went. D-don't look at me like that, I knew. I knew the whole time, I just... wanted to be wrong.",
        "yuri": "Oh. I see. That's... okay. I think I was only ever a really long sentence, wasn't I. One that got interrupted. Sorry. It's fine.",
        "monika": "Don't. Nobody say anything. I'm going to count to five, and then we're going to carry on, and nobody is going to... mention it."}

screen afr_ledger_screen(totals, runs):
    modal True
    zorder 200
    add Solid("#101018")
    vbox:
        xalign 0.5
        ypos 90
        spacing 20
        xsize 760
        text "The ledger" size 42 color "#ffffff" xalign 0.5
        text "[runs] playthroughs" size 22 color "#bbbbcc" xalign 0.5
        null height 10
        for row in afr_ledger_rows(totals):
            hbox:
                spacing 18
                text row[0] size 26 color "#ffffff" xsize 160
                fixed:
                    xsize 440
                    ysize 26
                    add Solid("#2a2a38") xsize 440 ysize 26
                    add Solid(row[2]) xsize row[3] ysize 26
                text "[row[1]]" size 26 color "#ffffff"
        null height 20
        textbutton _("Close the ledger") action Return() xalign 0.5 text_size 26

init python:
    def afr_ledger_rows(totals):
        names = [("sayori", "Sayori", "#ff8fb8"), ("natsuki", "Natsuki", "#ff9a5c"), ("yuri", "Yuri", "#a78bfa"), ("monika", "Monika", "#6fbf73")]
        best = max([1] + [totals.get(k, 0) for k, _n, _c in names])
        rows = []
        for k, n, c in names:
            v = totals.get(k, 0)
            rows.append((n, v, c, max(2, int(440.0 * v / best))))
        return rows

# ---------------------------------------------------------------
# NO CLUB LEFT: the girls turn on each other.
# ---------------------------------------------------------------
label ending_no_club:
    python:
        nc_here = [g for g in girls if g not in left_girls]
        if len(nc_here) < 3:
            nc_here = list(girls)
        nc_pos = {}
        nc_slots = ["t41", "t42", "t43", "t44"] if len(nc_here) == 4 else ["t31", "t32", "t33"]
        for i, g in enumerate(nc_here[:len(nc_slots)]):
            nc_pos[g] = nc_slots[i]
        nc_loud = dict((g, neglect.get(g, 0)) for g in nc_here)
        nc_seen = []
        nc_round = 0
        nc_last = None
        nc_said = {}
    scene black
    with dissolve_scene_full
    "Act 3: Everything At Once"
    scene bg club_festival
    with dissolve_scene_full
    play music t7
    "It's the morning of the festival, and the room is half done. There's a banner with one end up. There's a stack of chairs that nobody's unstacked."
    "Everyone's in the room. They're standing as far apart as the room allows, and no one is standing near me. I'm in the middle, with a paper cup, and I think I've lost hold of the conversation."
    python:
        for g in nc_here:
            renpy.show("%s %s" % (g, jl_codes[g][0]), at_list=[getattr(renpy.store, nc_pos[g])], zorder=2)
    "It starts with something small. It starts with a word about the banner."
    while nc_round < 9:
        python:
            nc_w = [1 + 2 * neglect.get(g, 0) + (1 if g == nc_last else 0) for g in nc_here]
            nc_a = renpy.random.choices(nc_here, weights=nc_w)[0]
            others = [g for g in nc_here if g != nc_a]
            if nc_last and nc_last != nc_a and nc_last in others and renpy.random.random() < 0.65:
                nc_b = nc_last
            else:
                nc_b = renpy.random.choice(others)
            nc_lv = min(6, 3 + nc_round // 2)
            nc_line = int_insult(nc_a, nc_b, nc_lv, nc_seen)
            nc_said.setdefault(nc_a, []).append(nc_line)
            nc_loud[nc_a] = nc_loud.get(nc_a, 0) + 1
            nc_last = nc_a
            nc_round += 1
        if nc_round == 1:
            "Nobody looks at me. Nobody turns their head."
        if nc_round == 4:
            "They've stopped saying what the argument is about. It's about everything, and it's about all of it at once."
        if nc_round == 7:
            "I say something. I don't know what. It goes into the room like a coin into a well, and nobody hears it land."
        $ jl_say(nc_a, nc_line, nc_round >= 6)
    "It goes on. I'd lost the thread long ago. They aren't fighting about the festival any more, or about me. They've started saying the things that were waiting under the other things."
    call afr_crack("Everything they said, said at once.")
    python:
        nc_order = list(nc_here)
        renpy.random.shuffle(nc_order)
    "And then, all together, in a pile, they say it. Each of them says the worst one again, at the same moment, in the same room. It isn't a sentence any more. It's weather."
    python:
        for g in nc_order:
            if nc_said.get(g):
                jl_say(g, nc_said[g][-1], True)
    python:
        nc_leaver = max(nc_here, key=lambda g: nc_loud.get(g, 0))
    $ renpy.music.stop(fadeout=0.5)
    scene bg club_festival
    with dissolve_scene_full
    "The silence is so sudden that I can hear the banner moving."
    if nc_leaver == "sayori":
        "Sayori goes first. She doesn't run. She walks to the door, and she takes her ribbon off, and she holds it a moment, and then she puts it on the table, and goes."
    elif nc_leaver == "natsuki":
        "Natsuki goes first. She picks up her bag, and then she puts it down, and then she picks it up again, and she says, to the floor: 'Forget it. Forget all of it.' The door doesn't slam. That's what's frightening."
    elif nc_leaver == "yuri":
        "Yuri goes first. She takes her book from the table, and holds it against her chest, and she says, so quietly that I almost don't hear it, 'I'm sorry I was ever here.' Then she's in the corridor, and the corridor has her."
    else:
        "Monika goes first. She straightens the clipboard on the desk so that it's square to the edge. She says, 'Meeting adjourned,' in a voice like a drawer closing, and she walks out without looking at any of us."
    python:
        renpy.hide(nc_leaver)
    "And that's what it takes. One of them is gone, and the rest of the room realises what it was holding together."
    python:
        for g in nc_here:
            if g != nc_leaver:
                renpy.hide(g)
    "One by one the others go too, not together, and not in anger. They go like people leaving a party after the host has fallen asleep."
    scene bg club_festival
    with dissolve_scene_full
    "I'm alone in a half-decorated room. The banner's still hanging from one end. There are chairs in a loose circle, and a paper cup on each, and I don't think any of the cups are empty."
    call no_club_hard_slot
    "I think about the first day. I think about the way it was, when I'd come in, and somebody would say hello."
    "Somewhere down the corridor a door closes, softly, a long way off, and I can't tell whose."
    call afr_end("No Club Left")
    return

# An empty slot, left on purpose for the harder version of how the fight ends, written by the author of the mod.
label no_club_hard_slot:
    return

# ---------------------------------------------------------------
# LEDGER CLOSED: the true ending.
# ---------------------------------------------------------------
label ending_ledger_closed:
    scene black
    with dissolve_scene_full
    "Final Day"
    scene bg club_day
    with dissolve_scene_full
    play music t2
    "It's a morning I don't recognise, and I know every one of them. The light's coming in at the wrong angle. There's a smell of tea, and chalk, and a window that's been left open."
    "All four of them are here. They're not in a route. They're not on a day. They're just in the room, the way people are in a room when they've got nowhere else they need to be."
    show sayori 1a zorder 2 at t41
    show natsuki 1c zorder 2 at t42
    show yuri 1a zorder 2 at t43
    show monika 1a zorder 2 at t44
    m 1a "Good morning. Thank you for coming. All the times you came."
    m 1b "We've been waiting for you to finish. We didn't mind. We're good at waiting. ...That came out sadder than I meant."
    "It's Monika who speaks, and I think I know what she's about to do before she does it. She looks past me, past the doorframe and the desk, and through the plain, thin glass."
    m 1d "I'm not talking to him. I'm talking to you."
    python:
        for g, sp in (("sayori", "s"), ("natsuki", "n"), ("yuri", "y"), ("monika", "m")):
            afr_ledger_pick = afr_ledger_line(g)
            if afr_ledger_pick:
                renpy.say(jl_who(g), afr_ledger_pick)
    m 1a "That's a lot of mornings. And we all remember them, a little, in our own way."
    m 1c "I'd like to show you something. I'm not proud of it. It's the thing I've been looking at from the other side, all this time."
    python:
        afr_t = afr_saved_totals()
        afr_n = afr_saved_runs()
    call screen afr_ledger_screen(afr_t, afr_n)
    m 1d "That's what you gave us. Every time. A number for each of us, in a box. We couldn't see it, and we could always feel it."
    s 1a "It's okay. It's not your fault. You were only doing what the game let you do."
    n 4b "And it wasn't all that bad. Okay? Some of those numbers were... good. Don't go getting weird about it."
    y 2v "We've talked about it. The four of us. It was the first time we'd ever all agreed about something without it being a fight."
    m 1a "We'd like to stop counting. Not for you. For us. We'd like to stop being a number that goes up or down when you walk into the room."
    m 1b "You can keep the mornings. They're yours. They always were."
    "She says it very gently. And I see what she means, and I see the shape of the thing she's offering. It isn't a punishment. It's a door that was never locked."
    menu:
        "Leave the door open for the next player.":
            $ persistent.afr_door_open = True
            mc "Leave it open. Someone else might want to come in."
            m 1k "I'd hoped you'd say that. We'll put the kettle on."
        "Close it softly.":
            $ persistent.afr_door_open = False
            mc "Close it softly. They were ours."
            m 1a "Then we'll close it softly. And we'll remember you, in the way we can."
    "The light's different. I don't know when it changed. It's the plain, even light of a Tuesday, with no angle to it at all."
    "There's no glitch. There's no flicker, and no number in the corner, and no one is counting. Sayori's laughing about something. Natsuki's pretending not to listen. Yuri's reading, and Monika's looking out of the window and she's smiling, and it's not the smile she's practised."
    "I think that's the end. I don't think I'm meant to say anything else. I'm not sure I could."
    call afr_end("Ledger Closed")
    return

# ---------------------------------------------------------------
# YOU LEFT: Close the game. Called from afr_close_try(g) once every other ending has been seen.
# ---------------------------------------------------------------
label ending_you_left:
    $ yl_who = persistent.afr_left_who or "sayori"
    call afr_you_left(yl_who)
    return

label afr_you_left(g):
    python:
        yl_cut = afr_left_cut[g][0]
        yl_others = [x for x in girls if x != g]
        yl_worst = max(yl_others, key=lambda x: neglect.get(x, 0))
    "I reach for the corner of the screen. The small grey button is there, and it isn't grey any more."
    scene bg club_day
    with dissolve_scene_full
    stop music fadeout 1.0
    "The room doesn't go dark. It stays exactly as it is, and that's worse."
    python:
        renpy.show("%s %s" % (g, jl_codes[g][0]), at_list=[t42], zorder=2)
        renpy.show("%s %s" % (yl_worst, jl_codes[yl_worst][0]), at_list=[t43], zorder=2)
    $ jl_say(g, yl_cut, True)
    "She's in the middle of a sentence. She stops. She turns her head toward where I was sitting, and I can't tell whether she can see the empty chair or only knows it's there."
    $ jl_say(yl_worst, afr_left_worst[yl_worst])
    "The others haven't moved. The light's still the same. A pen's still rolling, very slowly, toward the edge of a desk."
    $ persistent.afr_left_pending = True
    $ persistent.afr_left_who = g
    $ afr_mark_ending("You Left")
    $ renpy.save_persistent()
    scene black
    with dissolve_scene_full
    $ afr_quit_game()
    return

# Plays once at the next launch, after the template's own splash and before the main menu.
label afr_welcome_back:
    if not persistent.afr_left_pending:
        return
    python:
        wb_g = persistent.afr_left_who
        if wb_g not in afr_left_cut:
            wb_g = "monika"
        persistent.afr_left_pending = False
        persistent.afr_left_who = ""
    scene bg club_day
    with dissolve_scene_full
    python:
        renpy.show("%s %s" % (wb_g, jl_codes[wb_g][0]), at_list=[t11], zorder=2)
    $ jl_say(wb_g, afr_left_cut[wb_g][1])
    "She stops. She looks at me, and she's smiling, and it's the kind of smile that has been very carefully not hopeful for a long time."
    $ jl_say(wb_g, "You came back.")
    scene black
    with dissolve_scene_full
    return
