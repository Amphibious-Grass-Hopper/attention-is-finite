# Backgrounds. Your own scenes live in game/mod_assets/bg/<name>.jpg (1280x720).
# A few story places have no picture yet; they use the closest template background so the game always runs.

init python:
    def afr_bg(name, fallback=None):
        for ext in ("jpg", "png"):
            path = "mod_assets/bg/%s.%s" % (name, ext)
            if renpy.loadable(path):
                renpy.image(("bg", name), path)
                return
        renpy.image(("bg", name), ImageReference(("bg", fallback or "club_day")))

    # Pictures supplied
    afr_bg("bakery")
    afr_bg("bookshop")
    afr_bg("cafe_day")
    afr_bg("city_street_day")
    afr_bg("city_street_night")
    afr_bg("courtyard_day")
    afr_bg("courtyard_night")
    afr_bg("library")
    afr_bg("monika_bedroom")
    afr_bg("monika_house")
    afr_bg("monika_kitchen")
    afr_bg("monika_living")
    afr_bg("natsuki_bedroom")
    afr_bg("natsuki_house")
    afr_bg("natsuki_kitchen")
    afr_bg("natsuki_living")
    afr_bg("park_day")
    afr_bg("park_night")
    afr_bg("piano_room")
    afr_bg("riverbank_day")
    afr_bg("riverside_night")
    afr_bg("sayori_house_out")
    afr_bg("sayori_kitchen")
    afr_bg("sayori_living")
    afr_bg("sayori_room")
    afr_bg("school_entrance_day")
    afr_bg("school_entrance_night")
    afr_bg("school_roof_night")
    afr_bg("school_stairs_day")
    afr_bg("school_stairs_night")
    afr_bg("station_day")
    afr_bg("station_night")
    afr_bg("store_day")
    afr_bg("store_counter_day")
    afr_bg("store_counter_evening")
    afr_bg("store_aisle_day")
    afr_bg("store_aisle_evening")
    afr_bg("store_inside", "store_counter_day")   # old name, kept
    afr_bg("store_evening")
    afr_bg("yuri_bedroom")
    afr_bg("yuri_house")
    afr_bg("yuri_kitchen")
    afr_bg("yuri_living")

    afr_bg("cooking_room", "kitchen")
    afr_bg("club_festival", "club_day")
    afr_bg("corridor_festival", "corridor")
    afr_bg("festival_stage", "club_day")
    afr_bg("counsellor_room", "club_day")
    afr_bg("staff_room", "class_day")
    afr_bg("train_interior", "station_day")
    # Being made by the user: the picture is picked up automatically once the file exists
    afr_bg("canteen", "class_day")
    afr_bg("reception", "school_entrance_day")

    # Old names kept so earlier scenes still work
    afr_bg("tearoom", "kitchen")
    afr_bg("canal_path", "residential_day")
    afr_bg("park_swings", "residential_day")
