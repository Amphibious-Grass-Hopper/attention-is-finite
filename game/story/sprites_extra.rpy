# Extra sprites. Drop 832x1216 transparent PNGs into game/mod_assets/sprites/.
# File name = <character>_<outfit>_<expression>.png, all lower case. Cast tags (see cast.rpy) may contain underscores.
#   shopkeeper_apron_smile.png  ->  show shopkeeper apron smile
#   sayori_casual_happy.png     ->  show sayori casual happy
# The outfit part is optional: baker_smile.png -> show baker smile.
# They sit alongside the template's own sprites and never replace them.

define afr_sprite_zoom = 0.6

init 10 python:
    def afr_register_sprites():
        # longest tag first, so "sayori_mum" wins over "sayori"
        tags = sorted(afr_cast_tags, key=len, reverse=True)
        for f in renpy.list_files():
            if not (f.startswith("mod_assets/sprites/") and f.lower().endswith(".png")):
                continue
            stem = f.rsplit("/", 1)[1][:-4]
            tag = None
            for tg in tags:
                if stem.startswith(tg + "_"):
                    tag = tg
                    break
            if tag is None:
                tag = stem.split("_")[0]
            attrs = tuple(p for p in stem[len(tag):].split("_") if p)
            if not attrs:
                continue
            renpy.image((tag,) + attrs, Transform(f, zoom=afr_sprite_zoom))

    afr_register_sprites()
