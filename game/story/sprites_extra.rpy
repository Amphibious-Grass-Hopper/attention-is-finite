# Extra sprites. Drop transparent PNGs into game/mod_assets/sprites/.
# File name = <character>_<outfit>_<expression>.png, all lower case. Cast tags (see cast.rpy) may contain underscores.
#   shopkeeper_apron_smile.png  ->  show shopkeeper apron smile
#   sayori_casual_happy.png     ->  show sayori casual happy
# The outfit part is optional: baker_smile.png -> show baker smile.
# They sit alongside the template's own sprites and never replace them.
# Every file is scaled to the same height and stood on the same line, so a taller
# canvas does not lose its head or its feet.

define afr_sprite_zoom = 0.6
define afr_sprite_fit = 730
default afr_alt_saved = {}

transform afr_left:
    xcenter 400
    yanchor 1.0
    ypos 1.03

transform afr_right:
    xcenter 880
    yanchor 1.0
    ypos 1.03

transform afr_center:
    xcenter 640
    yanchor 1.0
    ypos 1.03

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
            try:
                _w, h = renpy.image_size(f)
            except Exception:
                h = 0
            zoom = (float(afr_sprite_fit) / float(h)) if h else afr_sprite_zoom
            renpy.image((tag,) + attrs, Transform(f, zoom=zoom))

    afr_register_sprites()

# Safe way to show a cast member in a scene. If the sprite is not made yet, nothing is shown
# and the scene still reads fine, so scenes can be written before the art arrives.
#   $ afr_cameo("conductor", "uniform", "serious", "right")
#   $ afr_cameo_hide("conductor")
init 11 python:
    def afr_place(pos):
        return getattr(renpy.store, {"left": "afr_left", "right": "afr_right", "center": "afr_center"}.get(pos, pos))

    def afr_cameo(tag, outfit, expr, pos="right", z=1):
        # Censored mode (a setting) hides the hand-made injury sprites, the "_alt" ones.
        if tag.endswith("_alt") and persistent.afr_censored:
            renpy.hide(tag)
            return False
        for e in (expr, "neutral"):
            nm = "%s %s %s" % (tag, outfit, e)
            if renpy.has_image(nm):
                renpy.show(nm, at_list=[afr_place(pos)], zorder=z, tag=tag)
                return True
        return False

    def afr_cameo_hide(tag):
        renpy.hide(tag)

    def afr_alt(girl, outfit, expr, pos="center", z=2):
        # Hand-made <girl>_alt sprites. Censored mode, and missing art, leave the template sprite up.
        # Remember how the template sprite was showing, so afr_alt_clear can put her back.
        attrs = renpy.get_attributes(girl)
        at = renpy.get_at_list(girl)
        shown = afr_cameo(girl + "_alt", outfit, expr, pos, z)
        if shown:
            if attrs:
                afr_alt_saved[girl] = (tuple(attrs), list(at))
            renpy.hide(girl)
        return shown

    def afr_alt_clear(girl):
        renpy.hide(girl + "_alt")
        saved = afr_alt_saved.pop(girl, None)
        if saved:
            renpy.show((girl,) + saved[0], at_list=saved[1], zorder=2)
