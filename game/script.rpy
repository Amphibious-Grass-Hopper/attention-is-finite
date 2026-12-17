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

    call act1_day1
    call act1_day2
    call act1_day3
    call act1_day4
    return
