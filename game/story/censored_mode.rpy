# The hand-made injury sprites (<girl>_alt_...) are packed into censored.rpa,
# not into mod_assets.rpa. This file still ships in the normal scripts archive,
# so the button exists even if that rpa is left out. With the rpa present,
# Censored mode stops afr_cameo from showing those sprites.

init 999 python:
    build.archive("censored", "mod")
    # First matching pattern wins, and options.rpy already sends every
    # game/mod_assets file to mod_assets. Put the alt sprites ahead of that.
    build.base_patterns.insert(0, (
        "game/mod_assets/sprites/*_alt_*.png",
        build.make_file_lists("censored"),
    ))


default persistent.afr_censored = False

init python:
    if "afr_censor_toggle" not in config.always_shown_screens:
        config.always_shown_screens.append("afr_censor_toggle")

screen afr_censor_toggle():
    zorder 150
    if renpy.get_screen("preferences"):
        textbutton ("Censored mode: On" if persistent.afr_censored else "Censored mode: Off"):
            style_prefix "navigation"
            xpos 470
            ypos 655
            action ToggleField(persistent, "afr_censored")
            tooltip "Hides injury imagery"
