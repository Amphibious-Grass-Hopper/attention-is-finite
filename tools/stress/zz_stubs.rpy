init -10:
    image monika 1a = Solid("#8884", xysize=(200,400))
    image monika 1b = Solid("#8884", xysize=(200,400))
    image monika 1c = Solid("#8884", xysize=(200,400))
    image monika 1d = Solid("#8884", xysize=(200,400))
    image monika 1k = Solid("#8884", xysize=(200,400))
    image monika 2a = Solid("#8884", xysize=(200,400))
    image monika 2b = Solid("#8884", xysize=(200,400))
    image natsuki 1a = Solid("#8884", xysize=(200,400))
    image natsuki 1c = Solid("#8884", xysize=(200,400))
    image natsuki 1g = Solid("#8884", xysize=(200,400))
    image natsuki 1l = Solid("#8884", xysize=(200,400))
    image natsuki 2c = Solid("#8884", xysize=(200,400))
    image natsuki 4b = Solid("#8884", xysize=(200,400))
    image natsuki 4c = Solid("#8884", xysize=(200,400))
    image natsuki 4w = Solid("#8884", xysize=(200,400))
    image natsuki 5g = Solid("#8884", xysize=(200,400))
    image natsuki 5s = Solid("#8884", xysize=(200,400))
    image sayori 1a = Solid("#8884", xysize=(200,400))
    image sayori 1b = Solid("#8884", xysize=(200,400))
    image sayori 1d = Solid("#8884", xysize=(200,400))
    image sayori 1g = Solid("#8884", xysize=(200,400))
    image sayori 1h = Solid("#8884", xysize=(200,400))
    image sayori 1k = Solid("#8884", xysize=(200,400))
    image sayori 1l = Solid("#8884", xysize=(200,400))
    image sayori 1x = Solid("#8884", xysize=(200,400))
    image sayori 2b = Solid("#8884", xysize=(200,400))
    image sayori 2d = Solid("#8884", xysize=(200,400))
    image sayori 4a = Solid("#8884", xysize=(200,400))
    image sayori 4p = Solid("#8884", xysize=(200,400))
    image sayori 4r = Solid("#8884", xysize=(200,400))
    image yuri 1a = Solid("#8884", xysize=(200,400))
    image yuri 1s = Solid("#8884", xysize=(200,400))
    image yuri 1u = Solid("#8884", xysize=(200,400))
    image yuri 2a = Solid("#8884", xysize=(200,400))
    image yuri 2v = Solid("#8884", xysize=(200,400))
    image yuri 3a = Solid("#8884", xysize=(200,400))
    image yuri 3f = Solid("#8884", xysize=(200,400))
    image yuri 4a = Solid("#8884", xysize=(200,400))
    image bg club_day = Solid("#345")
    image bg class_day = Solid("#345")
    image bg corridor = Solid("#345")
    image bg residential_day = Solid("#345")
    transform t11:
        xalign 0.5
    transform f11:
        xalign 0.5
    transform t21:
        xalign 0.3333333333333333
    transform f21:
        xalign 0.3333333333333333
    transform t22:
        xalign 0.6666666666666666
    transform f22:
        xalign 0.6666666666666666
    transform t31:
        xalign 0.25
    transform f31:
        xalign 0.25
    transform t32:
        xalign 0.5
    transform f32:
        xalign 0.5
    transform t33:
        xalign 0.75
    transform f33:
        xalign 0.75
    transform t41:
        xalign 0.2
    transform f41:
        xalign 0.2
    transform t42:
        xalign 0.4
    transform f42:
        xalign 0.4
    transform t43:
        xalign 0.6
    transform f43:
        xalign 0.6
    transform t44:
        xalign 0.8
    transform f44:
        xalign 0.8
    define dissolve_scene_full = Dissolve(0.01)
    define wipeleft_scene = Dissolve(0.01)
    define dissolve_cg = Dissolve(0.01)
    define audio.t2 = "<silence 0.1>"
    define audio.t3 = "<silence 0.1>"
    define audio.t6 = "<silence 0.1>"
    define audio.t7 = "<silence 0.1>"
    define audio.t8 = "<silence 0.1>"
    define audio.t6g = "<silence 0.1>"
    define audio.t7a = "<silence 0.1>"
    define audio.t9g = "<silence 0.1>"
    define audio.t7g = "<silence 0.1>"
    define audio.t9 = "<silence 0.1>"
    define audio.t10 = "<silence 0.1>"
    define audio.s_kill_glitch1 = "<silence 0.1>"
    define s = DynamicCharacter("s_name")
    define n = DynamicCharacter("n_name")
    define y = DynamicCharacter("y_name")
    define m = DynamicCharacter("m_name")
    define mc = DynamicCharacter("player")
    default player = "Sam"
    default persistent.anticheat = 0
    style normal is say_dialogue
    style edited is say_dialogue
    screen tear(*args):
        null
    screen poem(p):
        text p
    python:
        class Poem(object):
            def __init__(self, who, text="", title="", **kw):
                self.t = title + "\n" + text
            def show(self, *a, **k):
                renpy.say(None, self.t.split("\n")[0])

image bg notebook = Solid("#fdf6ee")
image bg bedroom = Solid("#334")
image bg sayori_bedroom = Solid("#433")
image bg house = Solid("#343")
image bg kitchen = Solid("#443")

init offset = 30
screen afr_wordpick(rno, total, stem, opts, filled, title="Poem draft"):
    timer 0.001 action Return(renpy.random.randint(0, 4))

init 100 python:
    _zz_attend = attend
    def attend(g, n=1):
        _zz_attend(g, n * 3)

init 200 python:
    afr_testing = True
    persistent.playername = "Test"

# stand-in for the template's game_menu screen, so Grok's Endings and Settings screens can be linted here
screen game_menu(title, scroll=None):
    frame:
        vbox:
            text title
            transclude
