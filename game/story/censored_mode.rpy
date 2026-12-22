# Censored mode: a setting that hides the hand-made injury sprites (the "<girl>_alt_..." files).
# It shows as a button on the Settings screen, bottom left of the settings panel.
# Scenes show those sprites with afr_cameo("yuri_alt", ...), which checks the setting.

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
