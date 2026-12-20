# Extra sprites. Drop 832x1216 transparent PNGs into game/mod_assets/sprites/.
# File name = <character>_<outfit>_<expression>.png, all lower case, no spaces.
#   shopkeeper_apron_smile.png  ->  show shopkeeper apron smile
#   sayori_casual_happy.png     ->  show sayori casual happy
# The outfit part is optional: baker_smile.png -> show baker smile.
# They sit alongside the template's own sprites and never replace them.

define afr_sprite_zoom = 0.6

init python:
    def afr_register_sprites():
        for f in renpy.list_files():
            if not (f.startswith("mod_assets/sprites/") and f.lower().endswith(".png")):
                continue
            stem = f.rsplit("/", 1)[1][:-4]
            parts = tuple(p for p in stem.split("_") if p)
            if len(parts) < 2:
                continue
            renpy.image(parts, Transform(f, zoom=afr_sprite_zoom))

    afr_register_sprites()
