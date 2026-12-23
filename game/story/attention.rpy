# Hidden attention tracking. Nothing here is shown to the player yet.

default attention = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default noticed = 0       # how often the player pokes at a glitch
default ignored = 0       # how often the player lets one slide

init python:
    def attend(girl, amount=1):
        attention[girl] = max(0, attention[girl] + amount)

# Very short tear, for the first crack
label flicker:
    play sound "sfx/s_kill_glitch1.ogg"
    show screen tear(20, 0.1, 0.1, 0, 40)
    $ renpy.pause(0.2, hard=True)
    stop sound
    hide screen tear
    return

# Show a poem on paper, then carry on
# Show a poem on paper using the template's own Poem.show(), which handles the
# paper sound, the dismiss prompt and the music. The poem stays up until you click.
label afr_poem(who, title, text):
    $ afr_p = Poem(who, text=text, title=title)
    $ afr_p.show()
    return

# One line in the glitched text style
label afr_crack(line):
    call flicker
    $ style.say_dialogue = style.edited
    "[line]"
    $ style.say_dialogue = style.normal
    return

init python:
    def favourite():
        """The girl with the most attention. If several are tied, one is picked at random."""
        top = max(attention.values())
        tied = [g for g in ["sayori", "natsuki", "yuri", "monika"] if attention[g] == top]
        return renpy.random.choice(tied)

# ---------------------------------------------------------------
# Free-time hub: the player chooses who to spend each slot with.
# Girls who are not chosen are left watching, which feeds jealousy.
# ---------------------------------------------------------------
default girls = ["sayori", "natsuki", "yuri", "monika"]
default neglect = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default visited = []
default d4_chosen = ""
default walked_home = True
default hub_left = 0
default hub_pick = ""
default hub_idx = 0
default int_who = None

label club_hub(day, slots, prompt):
    $ visited = []
    $ hub_left = slots
    $ int_today = False
    $ int_walked = []
    while hub_left > 0 and len(visited) < 4:
        "[prompt]"
        menu:
            "Go over to Sayori." if "sayori" not in visited:
                $ hub_pick = "sayori"
            "Go over to Natsuki." if "natsuki" not in visited:
                $ hub_pick = "natsuki"
            "Go over to Yuri." if "yuri" not in visited:
                $ hub_pick = "yuri"
            "Go over to Monika." if "monika" not in visited:
                $ hub_pick = "monika"
        $ visited.append(hub_pick)
        $ hub_left -= 1
        $ int_who = int_candidate(hub_pick)
        $ int_choice = None
        if int_who:
            call neglect_interrupt(hub_pick, int_who)
            if int_choice == int_who:
                $ visited.remove(hub_pick)
                $ visited.append(int_who)
                $ hub_pick = int_who
            $ int_hi = 0
            while int_hi < len(int_walked):
                if int_walked[int_hi] not in visited:
                    $ visited.append(int_walked[int_hi])
                $ int_hi += 1
        if int_choice != "skip":
            call expression ("d%d_%s" % (day, hub_pick))
        $ prompt = "Who next?"
    $ hub_idx = 0
    while hub_idx < 4:
        if girls[hub_idx] not in visited:
            $ neglect[girls[hub_idx]] += 1
            call left_out(girls[hub_idx], day)
        $ hub_idx += 1
    return

label left_out(g, day):
    scene bg club_day
    with dissolve_scene_full
    if g == "sayori":
        if neglect["sayori"] >= 3:
            "Sayori hasn't touched her tea. She's watching me across the room with her chin on her arm, and when I meet her eyes her smile arrives half a second after I do."
        else:
            "Sayori is drawing in the margin of her notebook. Every few lines she glances up, then down again, as if she's checking I'm still there."
    elif g == "natsuki":
        if neglect["natsuki"] >= 3:
            "Natsuki has turned her chair so her back is to me. In the dark of the window I can see her reflection watching, her jaw set, her eyes bright."
        else:
            "Natsuki is flipping pages she isn't reading. When I look over, she scowls at the book, as if it's the book's fault."
    elif g == "yuri":
        if neglect["yuri"] >= 3:
            "Yuri hasn't turned a page in ages. Her tea has gone cold, and her fingers are pressed white against the cover. She looks away the moment I notice."
        else:
            "Yuri is half hidden behind her book. Every so often her eyes lift over the edge, then dive back down, and her cheeks colour."
    else:
        if neglect["monika"] >= 3:
            "Monika is straightening papers that are already straight. Her smile hasn't changed, but her eyes keep going from me to the others and back, like she's adding something up."
        else:
            "Monika is writing on her clipboard. When she catches me looking she smiles, easy and warm, and turns the page over."
    return

# A broken status window that flashes the hidden attention numbers for a moment.
screen afr_meter(vals, glitchy=True):
    zorder 190
    frame:
        xalign 0.98
        yalign 0.05
        background Solid("#000000cc")
        padding (16, 12)
        vbox:
            spacing 4
            text "ATTENTION" size 16 color "#ff4466" outlines []
            for nm in ["sayori", "natsuki", "yuri", "monika"]:
                text ("%s  %d" % (nm.upper(), vals[nm])) size 18 color "#ffffff" outlines []
            if glitchy:
                text "#@!_ ERR" size 14 color "#ff4466" outlines []

label afr_meter_flash(hold=0.9):
    play sound "sfx/s_kill_glitch1.ogg"
    show screen afr_meter(attention, True)
    $ renpy.pause(hold, hard=True)
    hide screen afr_meter
    stop sound
    return
