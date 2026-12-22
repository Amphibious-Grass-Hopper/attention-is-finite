# Extra cast. Each role has a speaker, so scripts can write  store_clerk "Hello."
# Until a character introduces themselves they show under their role name (the placeholder).
# When they say their name in the story, give it to them with one line:
#     $ cast_intro("store_clerk", "Haruka")
# From then on every line they speak shows that name. It is saved with the game and survives rollback.
# Sprite files use the same tag: mod_assets/sprites/<tag>_<outfit>_<expression>.png

init python:
    def cast_intro(tag, name):
        setattr(renpy.store, "cn_" + tag, name)

default cn_store_clerk = "Store clerk"
define store_clerk = Character("[cn_store_clerk]")
default cn_store_manager = "Store manager"
define store_manager = Character("[cn_store_manager]")
default cn_waitress = "Waitress"
define waitress = Character("[cn_waitress]")
default cn_barista = "Barista"
define barista = Character("[cn_barista]")
default cn_cafe_owner = "Cafe owner"
define cafe_owner = Character("[cn_cafe_owner]")
default cn_conductor = "Conductor"
define conductor = Character("[cn_conductor]")
default cn_station_attendant = "Station attendant"
define station_attendant = Character("[cn_station_attendant]")
default cn_principal = "Principal"
define principal = Character("[cn_principal]")
default cn_english_teacher = "English teacher"
define english_teacher = Character("[cn_english_teacher]")
default cn_maths_teacher = "Maths teacher"
define maths_teacher = Character("[cn_maths_teacher]")
default cn_receptionist = "Receptionist"
define receptionist = Character("[cn_receptionist]")
default cn_student_outgoing = "Student"
define student_outgoing = Character("[cn_student_outgoing]")
default cn_student_shy = "Student"
define student_shy = Character("[cn_student_shy]")
default cn_student_sarcastic = "Student"
define student_sarcastic = Character("[cn_student_sarcastic]")
default cn_student_academic = "Student"
define student_academic = Character("[cn_student_academic]")
default cn_student_athletic = "Student"
define student_athletic = Character("[cn_student_athletic]")
default cn_student_artistic = "Student"
define student_artistic = Character("[cn_student_artistic]")
default cn_student_friendly = "Student"
define student_friendly = Character("[cn_student_friendly]")
default cn_student_reserved = "Student"
define student_reserved = Character("[cn_student_reserved]")
default cn_neighbour_young_m = "Neighbour"
define neighbour_young_m = Character("[cn_neighbour_young_m]")
default cn_neighbour_young_f = "Neighbour"
define neighbour_young_f = Character("[cn_neighbour_young_f]")
default cn_neighbour_elderly = "Neighbour"
define neighbour_elderly = Character("[cn_neighbour_elderly]")
default cn_resident = "Resident"
define resident = Character("[cn_resident]")
default cn_monika_mum = "Monika's mum"
define monika_mum = Character("[cn_monika_mum]")
default cn_monika_dad = "Monika's dad"
define monika_dad = Character("[cn_monika_dad]")
default cn_sayori_mum = "Sayori's mum"
define sayori_mum = Character("[cn_sayori_mum]")
default cn_sayori_dad = "Sayori's dad"
define sayori_dad = Character("[cn_sayori_dad]")
default cn_natsuki_mum = "Natsuki's mum"
define natsuki_mum = Character("[cn_natsuki_mum]")
default cn_natsuki_dad = "Natsuki's dad"
define natsuki_dad = Character("[cn_natsuki_dad]")
default cn_yuri_mum = "Yuri's mum"
define yuri_mum = Character("[cn_yuri_mum]")
default cn_yuri_dad = "Yuri's dad"
define yuri_dad = Character("[cn_yuri_dad]")

# Tags that contain underscores; used to split sprite file names correctly.
define afr_cast_tags = ["sayori_alt", "natsuki_alt", "yuri_alt", "monika_alt", "store_clerk", "store_manager", "waitress", "barista", "cafe_owner", "conductor", "station_attendant", "principal", "english_teacher", "maths_teacher", "receptionist", "student_outgoing", "student_shy", "student_sarcastic", "student_academic", "student_athletic", "student_artistic", "student_friendly", "student_reserved", "neighbour_young_m", "neighbour_young_f", "neighbour_elderly", "resident", "monika_mum", "monika_dad", "sayori_mum", "sayori_dad", "natsuki_mum", "natsuki_dad", "yuri_mum", "yuri_dad"]
