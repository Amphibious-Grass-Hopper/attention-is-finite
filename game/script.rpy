# Attention Is a Finite Resource - entry point

label start:
    $ anticheat = persistent.anticheat
    $ chapter = 0
    $ _dismiss_pause = config.developer

    $ s_name = "Sayori"
    $ m_name = "Monika"
    $ n_name = "Natsuki"
    $ y_name = "Yuri"

    $ quick_menu = True
    $ style.say_dialogue = style.normal
    $ in_sayori_kill = None
    $ allow_skipping = True
    $ config.allow_skipping = True

    $ attention = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
    $ noticed = 0
    $ ignored = 0
    $ control = 0
    $ neglect = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
    $ aware = 0
    $ sayori_done = []
    $ ch4_natsuki_taste = False
    $ ch5_swings = ""
    $ ch6_skipped_group = False
    $ invited_natsuki = False
    $ walked_home = True
    $ visited = []

    call act1_day0
    call act1_day1
    call persp_monika_day1
    call act1_day2
    call persp_sayori_day2
    call act1_day3
    call persp_natsuki_day3
    call act1_day4
    call persp_yuri_day4
    call act2_open
    call expression "act2_" + route
    if ignored >= 8:
        call collapse_ending
    else:
        call expression "act3_" + route
    return
