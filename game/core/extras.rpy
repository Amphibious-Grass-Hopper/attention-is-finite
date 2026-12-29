# Optional features register their menu destinations during init.

init -20 python:
    _extras_entries = {}

    def register_extra(screen_name, label, icon=None):
        """Adds a translated label and optional icon for a named menu screen."""
        _extras_entries[screen_name] = (label, icon)

    def available_extras():
        return [
            (screen_name, label, icon)
            for screen_name, (label, icon) in _extras_entries.items()
            if renpy.has_screen(screen_name)
            and (screen_name != "gallery" or getattr(renpy.store, "enable_gallery", True))
            and (screen_name != "achievements" or getattr(renpy.store, "enable_achievements", True))
        ]

    # Recognize existing Gallery and Awards add-ons without requiring edits.
    register_extra("gallery", _("Gallery"), "mod_assets/mod_extra_images/gallery.png")
    # register_extra("achievements", _("Awards"), "mod_assets/mod_extra_images/achievements.png")

screen extras():
    tag menu

    default max_tiles = 3

    use game_menu(_("Extras")):
        # Only set the column count. Setting rows as well makes Ren'Py demand
        # a full grid, and the old sum called math, which this game never imports.
        $ extra_count = len(available_extras()) + 1
        $ extra_cols = min(max_tiles, max(1, extra_count))

        fixed:
            vpgrid id "ext":
                cols extra_cols

                xalign 0.5
                yalign 0.5
                spacing 18

                for screen_name, label, icon in available_extras():
                    use extras_tile(label, icon, ShowMenu(screen_name))

                use extras_tile(_("Credits"), "mod_assets/mod_extra_images/about.png", ShowMenu("about"))

screen extras_tile(label, icon, action):
    button:
        style "extras_tile_button"
        action action

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 12

            if icon and renpy.loadable(icon):
                add icon xalign 0.5
            text "[label!t]" style "extras_tile_text"

style extras_tile_button is gui_button:
    xsize 184
    ysize 130
    padding (10, 12)
    background Solid("#ffe4f0")
    hover_background Solid("#ffd0e6")

style extras_tile_text is gui_text:
    xalign 0.5
    text_align 0.5
    font gui.interface_font
    size 22
    color "#2a1a28"
    outlines []
