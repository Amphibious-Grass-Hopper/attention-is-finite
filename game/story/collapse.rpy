# Shared collapse: too many signs ignored

label collapse_ending:
    call collapse_setup
    menu:
        "Say their names, one by one.":
            jump ending_collapse_named_line
        "Keep not noticing.":
            jump ending_collapse_one_line

label collapse_setup:
    scene black
    with dissolve_scene_full
    "Act 3: Overlap"
    scene bg club_day
    with dissolve_scene_full
    play music t9
    "Festival morning. I have been very good at not noticing."
    show sayori 4a zorder 2 at t41
    show natsuki 4c zorder 2 at t42
    show yuri 1a zorder 2 at t43
    show monika 1b zorder 2 at t44
    show sayori 4a zorder 2 at f41
    s "I made too much tea!"
    show sayori 1a zorder 2 at t41
    show yuri 2a zorder 2 at f43
    y "Don't bend my manga."
    show yuri 1a zorder 2 at t43
    show natsuki 4b zorder 2 at f42
    n "Welcome to the literature club."
    show natsuki 1c zorder 2 at t42
    show monika 1a zorder 2 at f44
    m "Walk home with me?"
    show monika 1a zorder 2 at t44
    "None of them seems to hear the mistake. All four are looking at me."
    call flicker
    "Then all four are looking through me."
    "All four" "We tried one at a time."
    "All four" "You didn't look closely at any of us, so we stopped keeping separate."
    return

label ending_collapse_named:
    call collapse_setup
    jump ending_collapse_named_line

label ending_collapse_one:
    call collapse_setup
    jump ending_collapse_one_line

label ending_collapse_named_line:
    "Sayori. A bow settles. Natsuki. A voice sharpens. Yuri. A cup is set down. Monika."
    "Monika takes a long while to come apart from the others. She is crying when she does."
    call afr_end("Collapse: Named Again")
    return

label ending_collapse_one_line:
    "I ask what's for snacks. Something with all their voices tells me it's lovely that I asked."
    call afr_crack("We are all your favourite now.")
    call afr_end("Collapse: One Girl")
    return
