# Attention Is a Finite Resource - entry point

# Set True only by the automatic test harness, so the name prompt is skipped there.
define afr_testing = False

label start:
    $ anticheat = persistent.anticheat
    $ chapter = 0
    $ _dismiss_pause = config.developer

    $ s_name = "Sayori"
    $ m_name = "Monika"
    $ n_name = "Natsuki"
    $ y_name = "Yuri"

    $ quick_menu = True
    $ style.say_dialogue = style.normal
    $ in_sayori_kill = None
    $ allow_skipping = True
    $ config.allow_skipping = True

    $ attention = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
    $ noticed = 0
    $ ignored = 0
    $ skip_streak = {}
    $ control = 0
    $ neglect = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
    $ afr_said_to = ""
    $ afr_said = ""
    $ afr_said_back = ""
    $ aware = 0
    $ x_fights = 0
    $ n11_counsellor = False
    $ n11_final = ""
    $ y11_final = ""
    $ m11_final = ""
    $ afr_run_logged = False
    $ yw = []
    $ nw = []
    $ sw = []
    $ mw = []
    $ sayori_done = []
    $ ch4_natsuki_taste = False
    $ ch5_swings = ""
    $ ch6_skipped_group = False
    $ ch7_went_to_house = False
    $ ch7_poem_seen = False
    $ ch8_listened = 0
    $ ch8_pushed = 0
    $ ch9_helped_tidy = False
    $ ch9_asked_others = False
    $ ch10_stance = ""
    $ ch10_stayed_late = False
    $ ch11_watched_all = False
    $ yuri_done = []
    $ y2_took_book = False
    $ y3_wrote_back = False
    $ y3_note_choice = ""
    $ y4_shared_poem = False
    $ y5_stayed_late = False
    $ y5_said_hello = False
    $ y6_agreed_to_share = False
    $ y6_mum_trust = 0
    $ y7_went_to_house = False
    $ lesson_log = []
    $ int_total = 0
    $ nb_sayori_told = False
    $ nb_natsuki_heard = False
    $ nb_natsuki_adult = False
    $ nb_yuri_neighbour = False
    $ nb_monika_resident = False
    $ nb_street_count = 0
    $ int_today = False
    $ int_choice = None
    $ int_wounds = 0
    $ int_used_open = []
    $ int_walked = []
    $ int_gone = None
    $ lesson_nudged = 0
    $ daichi_seen = False
    $ daichi_confronted = False
    $ y7_told_about_self = False
    $ y7_reaction = ""
    $ y8_listened = 0
    $ y8_pushed = 0
    $ y9_accepted_gift = False
    $ y9_asked_about_drawer = False
    $ y10_stance = ""
    $ y10_key_used = False
    $ y11_heard_her_read = False
    $ natsuki_done = []
    $ n2_helped_whisk = False
    $ n2_ate_burnt = False
    $ n3_returned_book = False
    $ n3_said_about_panel = ""
    $ n4_swapped_notebook = False
    $ n5_helped_count = False
    $ n5_moved_things = False
    $ n6_agreed_to_share = False
    $ n7_walked_her = False
    $ n7_asked_about_home = False
    $ n8_listened = 0
    $ n8_pushed = 0
    $ n9_confronted = False
    $ n9_helped_search = False
    $ n10_stance = ""
    $ n10_saw_cards = False
    $ n11_opened_door = False
    $ n10_dawn = ""
    $ n10_staff = ""
    $ n10_poem_reply = ""
    $ n10_text_reply = ""
    $ n10_argued = False
    $ n10_read_poem = False
    $ n10_poem_line = ""
    $ n10_night_safe = ""
    $ n11_gate = ""
    $ y10_mum_talk = ""
    $ y10_told_staff = False
    $ y10_daichi = ""
    $ y10_poem_reply = ""
    $ y10_night_reply = ""
    $ y10_argued = False
    $ y11_stairs_choice = ""
    $ y11_ticket = False
    $ y11_daichi_end = ""
    $ s10_mum_talk = ""
    $ s10_window = ""
    $ s10_poem_title = ""
    $ s10_poem_line = ""
    $ s10_argued = False
    $ s11_stalls_seen = []
    $ s11_crisis = ""
    $ s11_hold = False
    $ s11_aiko_seen = False
    $ monika_done = []
    $ m2_spoke_up = False
    $ m2_walked_home = False
    $ m3_looked_at_notes = False
    $ m3_told_her = False
    $ m4_read_aloud = False
    $ m5_asked_about_marks = False
    $ m5_stayed = False
    $ m6_skipped_group = False
    $ m6_asked_why = False
    $ m7_sat_beside = False
    $ m7_asked_who = False
    $ m8_listened = 0
    $ m8_pushed = 0
    $ m9_read_notebook = False
    $ m9_took_page = False
    $ m10_door = ""
    $ m10_stayed_late = False
    $ m11_took_stage = False
    $ m10_piano = ""
    $ m10_staff = ""
    $ m10_poem_reply = ""
    $ m10_poem_line = ""
    $ m10_argued = False
    $ m11_marble = False
    $ m11_crisis = ""
    $ m11_mum = ""
    $ m11_toast_cold = ""
    $ m11_rival_g = ""
    $ m11_rival_pick = ""
    $ m11_lantern = ""
    $ n10_manga = ""
    $ n11_gate_pact = ""
    $ n11_letter = ""
    $ y10_stall = ""
    $ y11_gate_pact = ""
    $ y11_wall = ""
    $ s10_bakery = ""
    $ s11_gate_pact = ""
    $ s11_photo = ""
    $ x_cold = ""
    $ x_rival_g = ""
    $ x_rival_pick = ""
    $ m10_lunch_dull = False
    $ monika_pull_ch = 5
    $ monika_pull_style = "schedule"
    $ monika_pull_done = False
    $ invited_natsuki = False
    $ walked_home = True
    $ visited = []
    $ d4_chosen = ""
    $ jl_done = []
    $ switches = []
    $ left_girls = []
    $ left_state = {}
    $ switch_pending = None
    $ legacy_played = []
    $ act2_ch = 1
    $ d5_n_help = ""
    $ d5_s_slept = False
    $ d5_y_felt_cold = False
    $ d5_m_asked = ""
    $ d5_answered = []
    $ d6_window = ""
    $ d6_caller = ""
    $ d6_call = ""
    $ d6_promised = False
    $ d7_flash = ""
    $ d7_n_choice = ""
    $ d7_rule = ""
    $ d7_y_note = ""
    $ d8_final = ""
    $ d8_promise = ""
    $ d8_m_asked = False
    $ s3_reply = ""
    $ morning_done = []
    $ gp_events = 0
    $ gp_act1 = 0
    $ promises = []
    $ promises_count = 0
    $ keepsakes = {"sayori": [], "natsuki": [], "yuri": [], "monika": []}
    $ gp_today = False
    $ room_last = []
    $ gp_seen = []
    $ gp_last = None
    $ faded_abrupt = []
    $ sv_seen = []
    $ school_seen = []
    $ recap_seen = []
    $ sp_heavy = 0
    $ sp_light = 0
    $ yp_open = 0
    $ yp_hidden = 0
    $ np_cute = 0
    $ np_honest = 0
    $ mp_tidy = 0
    $ mp_true = 0

    if not afr_testing:
        # New Game already asked, and stored the answer, before it reached here.
        if persistent.playername:
            $ player = persistent.playername
        else:
            "Before we begin..."
            python:
                player = renpy.input("What's your name?", default="", length=12, allow=" abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-'").strip()
            while not player:
                python:
                    player = renpy.input("You'll need a name. What should everyone call you?", default="", length=12, allow=" abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-'").strip()
            $ persistent.playername = player
    else:
        $ player = persistent.playername or "Test"

    call act1_day0
    call act1_day1
    call persp_monika_day1
    call act1_day2
    call persp_sayori_day2
    call act1_day3
    call persp_natsuki_day3
    call act1_day4
    call persp_yuri_day4
    call act1_day5
    call persp_monika_day5
    call act1_day6
    call persp_sayori_day6
    call act1_day7
    call persp_natsuki_day7
    call act1_day8
    call persp_yuri_day8
    call act1_end
    call act2_open
    call act2_driver
    if afr_ended:
        return
    if ignored >= collapse_threshold:
        call collapse_ending
    elif afr_no_club_ready():
        call ending_no_club
    elif mixed_ending_ready():
        call ending_mixed
    else:
        if route not in ["sayori", "natsuki", "yuri", "monika"]:
            $ route = favourite()
        call expression "act3_" + route
    return
