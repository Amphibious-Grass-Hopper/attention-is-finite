# Hidden attention tracking. Nothing here is shown to the player yet.

default attention = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default noticed = 0       # how often the player pokes at a glitch
default ignored = 0       # how often the player lets one slide

init python:
    def attend(girl, amount=1):
        attention[girl] += amount

# Very short tear, for the first crack
label flicker:
    play sound "sfx/s_kill_glitch1.ogg"
    show screen tear(20, 0.1, 0.1, 0, 40)
    $ renpy.pause(0.2, hard=True)
    stop sound
    hide screen tear
    return

# Show a poem on paper, then carry on
label afr_poem(who, title, text):
    window hide
    show screen poem(Poem(who, text=text, title=title))
    with Dissolve(1.0)
    $ renpy.pause()
    hide screen poem
    with Dissolve(0.5)
    window auto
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
        return max(attention, key=attention.get)
