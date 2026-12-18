# Custom main menu: bright artwork at first, dark after Act 2 has been reached.
# To go back to the template's own menu, delete this file.

init offset = 10

define config.name = "Attention Is a Finite Resource"

image afr_menu_bright = "mod_assets/menu/menu_bright.png"
image afr_menu_dark = "mod_assets/menu/menu_dark.png"

screen main_menu():

    tag menu

    style_prefix "main_menu"

    if persistent.afr_act2:
        add "afr_menu_dark"
    else:
        add "afr_menu_bright"

    # Translucent panel behind the buttons, so the girls stay visible
    add Solid("#000000b0"):
        xsize 310
        ysize config.screen_height

    use navigation

    vbox:
        xpos 20
        ypos 24
        xsize 270
        text "[config.name!t]":
            style "afr_menu_title"
        text "[config.version]":
            style "afr_menu_version"

    key "K_ESCAPE" action Quit(confirm=False)

style afr_menu_title is main_menu_text:
    size 30
    xalign 0.0
    text_align 0.0
    color "#ffffff"
    outlines [(2, "#000000", 0, 0)]

style afr_menu_version is main_menu_text:
    size 16
    xalign 0.0
    text_align 0.0
    color "#dddddd"
    outlines []

# Keep the choice buttons low so they never sit on a girl's face.
# (The template centres them at y=270, right over the sprites' heads.)
style choice_vbox:
    xalign 0.5
    ypos 545
    yanchor 1.0
    spacing 8
