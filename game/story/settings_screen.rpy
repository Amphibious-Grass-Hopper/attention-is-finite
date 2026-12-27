# Settings. One page: Display, Skip, Accessibility, then the same sliders
# as the template. Rollback, name, Discord, language and the old tabs are
# not shown. Name is still asked for on New Game.

init offset = 10

screen preferences():

    tag menu

    use game_menu(_("Settings"), scroll="viewport"):

        vbox:
            xoffset 50

            hbox:
                box_wrap True

                if renpy.variant("pc"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Windowed") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")

                vbox:
                    xsize 400
                    style_prefix "check"
                    label _("Accessibility")
                    textbutton _("High Contrast Textboxes"):
                        action ToggleField(persistent, "high_contrast")
                    textbutton _("Reduce Textbox Transparency"):
                        action ToggleField(persistent, "reduce_transparency")
                    textbutton _("Readable Poem Font"):
                        action ToggleField(persistent, "use_alt_poem_font")
                    textbutton _("Self-Voicing"):
                        action Preference("self voicing", "toggle")
                    if renpy.has_screen("_accessibility"):
                        textbutton _("Text and Speech Options"):
                            action Show("_accessibility")

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    hbox:
                        label _("Text Speed")

                        null width 5

                        text str(preferences.text_cps) style "value_text"

                    bar value FieldValue(_preferences, "text_cps", range=180, max_is_zero=False, style="slider", offset=20)

                    hbox:
                        label _("Auto-Forward Time")

                        null width 5

                        text str(round(preferences.afm_time)) style "value_text"

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        hbox:
                            label _("Music Volume")

                            null width 5

                            text str(round(preferences.get_mixer("music") * 100)) style "value_text"

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        hbox:
                            label _("Sound Volume")

                            null width 5

                            text str(round(preferences.get_mixer("sfx") * 100)) style "value_text"

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)

                    if config.has_voice:
                        hbox:
                            label _("Voice Volume")

                            null width 5

                            text str(round(preferences.get_mixer("voice") * 100)) style "value_text"

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"

    text "v[config.version]":
        xalign 1.0 yalign 1.0
        xoffset -10 yoffset -10
        style "main_menu_version"
