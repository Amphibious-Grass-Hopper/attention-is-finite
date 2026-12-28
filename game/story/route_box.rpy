# The dialogue box takes the colour of the girl whose route you are on.
# It stays off through Act 1. It turns on when her route is chosen, and it
# follows a switch. The colour is a tint of the normal box, not a solid fill.

default afr_route_box = ""

init 999 python:
    def afr_window_bg(st, at):
        girl = getattr(store, "afr_route_box", "") or ""
        plain = Transform("gui/textbox.png", xalign=0.5, yalign=1.0)
        # Opacity sits in the middle of the asked range, so the scene shows through.
        colours = {
            "sayori": "#3DB7FF",
            "natsuki": "#FFB6D9",
            "yuri": "#5C2D91",
            "monika": "#12A36A",
        }
        if girl not in colours:
            return plain, None
        tinted = Transform(
            "gui/textbox.png",
            xalign=0.5,
            yalign=1.0,
            matrixcolor=TintMatrix(colours[girl]),
            alpha=0.62,
        )
        return tinted, None

    style.window.background = DynamicDisplayable(afr_window_bg)

    def afr_restore_box():
        if store.afr_route_box:
            return
        stack = renpy.get_return_stack() or []
        if "act2_driver" in stack or store.morning_done or store.switches:
            store.afr_route_box = store.route

    config.after_load_callbacks.append(afr_restore_box)
