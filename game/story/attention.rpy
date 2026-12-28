# Hidden attention tracking. Nothing here is shown to the player yet.

default attention = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default noticed = 0       # how often the player pokes at a glitch
default ignored = 0       # how often the player lets one slide
define collapse_threshold = 10   # ignored at or above this ends the game in the shared collapse ending (was 8 before Days 5-8)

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

    def afr_pick_absent(who):
        # The kind ending still loses someone. Ties keep list order, so the same save doesn't shuffle her.
        others = [g for g in ["sayori", "natsuki", "yuri", "monika"] if g != who]
        top = max(neglect[g] for g in others)
        for g in others:
            if neglect[g] == top:
                return g
        return others[0]

    def afr_overhear(who, said, back):
        # Remember the first thing said to someone who is not the route. One line, not a log.
        if afr_said or who == route:
            return
        store.afr_said_to = who
        store.afr_said = said
        store.afr_said_back = back

# ---------------------------------------------------------------
# Free-time hub: the player chooses who to spend each slot with.
# Girls who are not chosen are left watching, which feeds jealousy.
# ---------------------------------------------------------------
default girls = ["sayori", "natsuki", "yuri", "monika"]
default skip_streak = {}
default neglect = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default afr_said_to = ""
default afr_said = ""
default afr_said_back = ""
default visited = []
default d4_chosen = ""
default walked_home = True
default hub_left = 0
default hub_pick = ""
default hub_idx = 0
default int_who = None

# One stolen sentence. The route girl repeats a line you said to someone else, with one word wrong.
# Only if that someone has been left out, and only the first line you actually said.
label afr_stolen(voice):
    if afr_said == "" or afr_said_to == route or neglect[afr_said_to] < 3:
        return
    $ afr_said_name = afr_gname[afr_said_to]
    if voice == "sayori":
        s 1l "You said '[afr_said_back].' To [afr_said_name]. I heard it from the queue."
    elif voice == "natsuki":
        n 1g "'[afr_said_back].' That's what you said to [afr_said_name]. I was right there."
    elif voice == "yuri":
        y 1u "You said '[afr_said_back].' To [afr_said_name]. I wasn't trying to hear it."
    elif voice == "monika":
        m 1b "You told [afr_said_name], '[afr_said_back].' I wrote it down as I heard it."
    $ afr_said = ""
    return

# mode "club" is a normal afternoon in the clubroom. mode "text" is a day away from school: the
# choices are messages to answer, nobody can walk in on a conversation, and a girl who is not
# answered is left with a read receipt instead of a left-out look.
label club_hub(day, slots, prompt, mode="club"):
    $ visited = []
    $ hub_left = slots
    $ int_today = False
    $ int_gone = None
    if mode == "text":
        $ hub_cap_s = "Answer Sayori."
        $ hub_cap_n = "Answer Natsuki."
        $ hub_cap_y = "Answer Yuri."
        $ hub_cap_m = "Answer Monika."
    else:
        $ hub_cap_s = "Go over to Sayori."
        $ hub_cap_n = "Go over to Natsuki."
        $ hub_cap_y = "Go over to Yuri."
        $ hub_cap_m = "Go over to Monika."
    while hub_left > 0 and len(visited) < 4:
        "[prompt]"
        menu:
            "[hub_cap_s]" if "sayori" not in visited:
                $ hub_pick = "sayori"
            "[hub_cap_n]" if "natsuki" not in visited:
                $ hub_pick = "natsuki"
            "[hub_cap_y]" if "yuri" not in visited:
                $ hub_pick = "yuri"
            "[hub_cap_m]" if "monika" not in visited:
                $ hub_pick = "monika"
        $ visited.append(hub_pick)
        $ hub_left -= 1
        $ int_who = None if mode == "text" else int_candidate(hub_pick)
        $ int_choice = None
        if int_who:
            call neglect_interrupt(hub_pick, int_who)
            if int_choice == int_who:
                $ visited.remove(hub_pick)
                $ visited.append(int_who)
                $ hub_pick = int_who
            # Block only this afternoon's walk-out. int_walked keeps the whole
            # playthrough, so the journal can still name who left on an earlier day.
            if int_gone and int_gone not in visited:
                $ visited.append(int_gone)
        if int_choice != "skip":
            call expression ("d%d_%s" % (day, hub_pick))
        $ prompt = "Who next?"
    $ hub_idx = 0
    while hub_idx < 4:
        if girls[hub_idx] not in visited:
            $ skip_streak[girls[hub_idx]] = skip_streak.get(girls[hub_idx], 0) + 1
            if skip_streak[girls[hub_idx]] >= 2:
                $ neglect[girls[hub_idx]] += 1
            if mode == "text":
                call left_out_text(girls[hub_idx])
            else:
                call left_out(girls[hub_idx], day)
        else:
            $ skip_streak[girls[hub_idx]] = 0
        $ hub_idx += 1
    return

# The weekend version: the message was read, and nothing came back.
label left_out_text(g):
    scene bg bedroom
    with dissolve_scene_full
    if g == "sayori":
        if neglect["sayori"] >= 3:
            "Sayori's message has a little 'read' under it. Three dots appear, vanish, appear again. In the end she sends a single smiling face and nothing else."
        else:
            "By the time I get back to Sayori's message she has already added a second one: 'its ok!' and then, a minute later, 'sorry, that looked clingy'."
    elif g == "natsuki":
        if neglect["natsuki"] >= 3:
            "Natsuki's last message is three words, and the first is 'Fine.' After it there is a long gap and then 'I wasn't waiting.' It has been deleted, and the little grey 'message removed' stays."
        else:
            "Natsuki's message ends with 'whatever'. When I look again, 'whatever' has been edited to 'ok' and the edit shows."
    elif g == "yuri":
        if neglect["yuri"] >= 3:
            "Yuri has sent four short messages, one after the other, each apologising for the one before. The last just says 'Sorry. Ignore all of these.'"
        else:
            "Yuri's message is still there, polite and unanswered. Under it she has typed 'no rush' and then, after a long time, 'really'."
    else:
        if neglect["monika"] >= 3:
            "Monika's message has been edited twice. I can see the little 'edited' tag, but not what it used to say. Underneath, in perfect punctuation, she has written 'No problem at all.'"
        else:
            "Monika has replied to my silence with a thumbs-up. It is a very correct thumbs-up. I don't know why it makes me feel worse."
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
