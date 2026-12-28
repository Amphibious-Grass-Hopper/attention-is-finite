# Mod artwork

image ending_blank = "mod_assets/cg/ending_blank.png"
image ending_tick = "mod_assets/cg/ending_tick.png"
image cg_bookmark = "mod_assets/cg/bookmark.png"
image cg_drawing = "mod_assets/cg/drawing.png"
image cg_cupcakes = "mod_assets/cg/cupcakes.png"
image cg_manga_panel = "mod_assets/cg/manga_panel.png"

# Blank scene pictures for moments where a girl stands in a place (no characters drawn in them).
# Put your blank picture at game/mod_assets/cg/<name>.png and it is used automatically.
# Until it exists, the closest background is used. The girl's own sprite is shown on top in the script.
init python:
    def afr_cg_slot(name, fallback):
        path = "mod_assets/cg/%s.png" % name
        if renpy.loadable(path):
            renpy.image(("cg_" + name,), path)
        else:
            renpy.image(("cg_" + name,), ImageReference(("bg", fallback)))
    afr_cg_slot("sayori_corner", "residential_day")
    afr_cg_slot("monika_street", "city_street_day")
    afr_cg_slot("natsuki_baking", "cooking_room")
    afr_cg_slot("yuri_ladder", "club_festival")
