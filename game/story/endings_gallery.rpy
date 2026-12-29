# Endings gallery. The button is on the main menu, directly under Load.
# Each girl starts with her first good ending and her first bad ending visible.
# Every other entry is ??? until the ending named in its last field has been reached.
# The line under a locked entry says which ending to reach. After that, the real title
# and the real hint show. A reached ending is marked Seen.
# Ledger Closed can be replayed from Final Day once it has been seen.

init offset = 10

default persistent.afr_endings = []
default afr_replay_title = ""
default afr_replaying = False

init python:
    # (id, group, title, hint, unlocks after this ending, or None if visible from the start)
    afr_ending_catalog = [
        ("Fragile Good", "Sayori", "Fragile Good", "Some things hold if you don't squeeze them.", None),
        ("The Window Across", "Sayori", "The Window Across", "Two lights, one gap.", "Fragile Good"),
        ("An Ordinary Morning", "Sayori", "An Ordinary Morning", "Nothing has to go wrong.", "The Window Across"),
        ("Meta: The Next One", "Sayori", "Meta: The Next One", "Stay where you began.", "Fragile Good"),
        ("Meta: While You're Looking", "Sayori", "Meta: While You're Looking", "It matters that you went away.", "Meta: The Next One"),
        ("Meta: A Quiet Morning", "Sayori", "Meta: A Quiet Morning", "The screen is thinner than it looks.", "Meta: While You're Looking"),
        ("Possessive Bad", "Sayori", "Possessive Bad", "Tidy is not the same as safe.", None),
        ("Everything I Know", "Sayori", "Everything I Know", "Someone was keeping count.", "Possessive Bad"),
        ("Nobody Left To Be Jealous Of", "Sayori", "Nobody Left To Be Jealous Of", "Jealous of no one.", "Everything I Know"),
        ("Uneasy Domestic", "Natsuki", "Uneasy Domestic", "A spare, in case of somebody.", None),
        ("Six O'Clock Light", "Natsuki", "Six O'Clock Light", "The safest room is a kitchen.", "Uneasy Domestic"),
        ("Four Plates", "Natsuki", "Four Plates", "Enough places set.", "Six O'Clock Light"),
        ("Meta: One Shelf", "Natsuki", "Meta: One Shelf", "Some things aren't hers to keep.", "Uneasy Domestic"),
        ("Meta: Labelled", "Natsuki", "Meta: Labelled", "The glass has a name on it.", "Meta: One Shelf"),
        ("Meta: Both Keys", "Natsuki", "Meta: Both Keys", "Two hands on one lock.", "Meta: Labelled"),
        ("Exactly Enough Room", "Natsuki", "Exactly Enough Room", "Everything labelled, nothing lost.", None),
        ("The Locked Pantry", "Natsuki", "The Locked Pantry", "Safe is a door that stays shut.", "Exactly Enough Room"),
        ("The Quiet House", "Natsuki", "The Quiet House", "A house with the noise taken out.", "The Locked Pantry"),
        ("Together, With A Door", "Yuri", "Together, With A Door", "Leave the way out in view.", None),
        ("Return Ticket", "Yuri", "Return Ticket", "A platform, a time, a train.", "Together, With A Door"),
        ("The Margin", "Yuri", "The Margin", "Something written beside the line.", "Return Ticket"),
        ("Meta: Held Open", "Yuri", "Meta: Held Open", "Some wounds are a doorway.", "Together, With A Door"),
        ("Meta: Five Cups", "Yuri", "Meta: Five Cups", "A table with room for everyone.", "Meta: Held Open"),
        ("Meta: Turned Toward The Room", "Yuri", "Meta: Turned Toward The Room", "Honesty can face away.", "Meta: Five Cups"),
        ("Isolation", "Yuri", "Isolation", "A box with names crossed out.", None),
        ("Together In The Dark", "Yuri", "Together In The Dark", "Comfortable is how you stay.", "Isolation"),
        ("The Seam", "Yuri", "The Seam", "Where the two sides meet.", "Together In The Dark"),
        ("Attempted Healthy", "Monika", "Attempted Healthy", "Partners, with a veto.", None),
        ("Bar Sixty-One", "Monika", "Bar Sixty-One", "Play the part you always skip.", "Attempted Healthy"),
        ("A Vote Of Thanks", "Monika", "A Vote Of Thanks", "The chair is offered to someone else.", "Bar Sixty-One"),
        ("Meta: Partnership", "Monika", "Meta: Partnership", "Small enough to keep.", "Attempted Healthy"),
        ("Meta: Honest Minutes", "Monika", "Meta: Honest Minutes", "Unfinished on purpose.", "Meta: Partnership"),
        ("Meta: Adjourned", "Monika", "Meta: Adjourned", "Someone holds the door.", "Meta: Honest Minutes"),
        ("Tick The Box", "Monika", "Tick The Box", "Every day gets a tick.", None),
        ("Attempt Forty-Two", "Monika", "Attempt Forty-Two", "Today, but with one line changed.", "Tick The Box"),
        ("The Last Reset", "Monika", "The Last Reset", "One more, and then none.", "Attempt Forty-Two"),
        ("Collapse: Named Again", "Game-wide", "Collapse: Named Again", "Say each name as if it mattered.", None),
        ("Collapse: One Girl", "Game-wide", "Collapse: One Girl", "Be the favourite of all of them.", "Collapse: Named Again"),
        ("The Same Afternoon", "Game-wide", "The Same Afternoon", "Neither of you gets the rest of the week.", None),
        ("The Chair You Left", "Game-wide", "The Chair You Left", "Leaving badly does not finish the leaving.", "The Same Afternoon"),
        ("Still In The Room", "Game-wide", "Still In The Room", "The meeting was supposed to choose.", "The Chair You Left"),
        ("Half and Half", "Game-wide", "Half and Half", "Five chairs, no one to pull one out.", "The Same Afternoon"),
        ("No Club Left", "Game-wide", "No Club Left", "Everything they said, said at once.", "The Chair You Left"),
        ("Ledger Closed", "Game-wide", "Ledger Closed", "Four mornings, one table.", "Meta: Adjourned"),
        ("You Left", "Game-wide", "You Left", "A sentence left unfinished.", "Ledger Closed"),
    ]
    afr_ending_groups = ["Sayori", "Natsuki", "Yuri", "Monika", "Game-wide"]
    afr_ending_tabs = ["Main", "Good", "Bad", "Hidden", "Meta", "True", "Shared"]
    afr_ending_kind = {
        "Fragile Good": "Main",
        "Possessive Bad": "Main",
        "Uneasy Domestic": "Main",
        "Exactly Enough Room": "Main",
        "Together, With A Door": "Main",
        "Isolation": "Main",
        "Attempted Healthy": "Main",
        "Tick The Box": "Main",
        "The Window Across": "Good",
        "Six O'Clock Light": "Good",
        "Return Ticket": "Good",
        "Bar Sixty-One": "Good",
        "Everything I Know": "Bad",
        "The Locked Pantry": "Bad",
        "Together In The Dark": "Bad",
        "Attempt Forty-Two": "Bad",
        "An Ordinary Morning": "Hidden",
        "Nobody Left To Be Jealous Of": "Hidden",
        "Four Plates": "Hidden",
        "The Quiet House": "Hidden",
        "The Margin": "Hidden",
        "The Seam": "Hidden",
        "A Vote Of Thanks": "Hidden",
        "The Last Reset": "Hidden",
        "You Left": "Hidden",
        "Meta: The Next One": "Meta",
        "Meta: While You're Looking": "Meta",
        "Meta: One Shelf": "Meta",
        "Meta: Labelled": "Meta",
        "Meta: Held Open": "Meta",
        "Meta: Five Cups": "Meta",
        "Meta: Partnership": "Meta",
        "Meta: Honest Minutes": "Meta",
        "Meta: A Quiet Morning": "True",
        "Meta: Both Keys": "True",
        "Meta: Turned Toward The Room": "True",
        "Meta: Adjourned": "True",
        "Ledger Closed": "True",
        "Collapse: Named Again": "Shared",
        "Collapse: One Girl": "Shared",
        "The Same Afternoon": "Shared",
        "The Chair You Left": "Shared",
        "Still In The Room": "Shared",
        "Half and Half": "Shared",
        "No Club Left": "Shared",
    }
    afr_ending_ids = set(e[0] for e in afr_ending_catalog)
    afr_ending_total = len(afr_ending_catalog)
    if afr_ending_total != 45 or len(afr_ending_ids) != 45:
        raise Exception("The endings gallery must list 45 different endings.")
    if set(afr_ending_kind) != afr_ending_ids:
        raise Exception("Every ending needs one category, and only real endings can have one.")
    if [k for k in afr_ending_kind.values() if k not in afr_ending_tabs]:
        raise Exception("An ending is in a category the page does not show.")
    if [e for e in afr_ending_catalog if not e[3]]:
        raise Exception("Every ending needs a hint.")
    if [e for e in afr_ending_catalog if e[4] is not None and e[4] not in afr_ending_ids]:
        raise Exception("An ending unlocks from a title that is not in the gallery.")
    _seen = set()
    for _e in afr_ending_catalog:
        _walk = _e[0]
        _guard = 0
        while _walk is not None:
            if _walk in _seen and _guard:
                break
            _guard += 1
            if _guard > 45:
                raise Exception("The ending hints loop.")
            _walk = dict((e[0], e[4]) for e in afr_ending_catalog).get(_walk)
        _seen.add(_e[0])

    def afr_mark_ending(title):
        if title not in afr_ending_ids:
            return
        found = persistent.afr_endings
        if not isinstance(found, list):
            # None, or something an older build or a damaged file left behind: start a clean list, keeping any titles it held
            persistent.afr_endings = list(found) if isinstance(found, (set, tuple)) else []
            found = persistent.afr_endings
        if title not in found:
            found.append(title)

    def afr_found_list():
        found = persistent.afr_endings
        return found if isinstance(found, (list, set, tuple)) else []

    def afr_ending_seen(title):
        return title in afr_found_list()

    def afr_endings_found():
        found = afr_found_list()
        return len([e for e in afr_ending_catalog if e[0] in found])

    def afr_title_visible(title):
        """True when the gallery is allowed to show this ending's real name."""
        if afr_ending_kind.get(title) == "Hidden":
            return True
        if afr_ending_seen(title):
            return True
        needs = dict((e[0], e[4]) for e in afr_ending_catalog).get(title)
        if not needs:
            return True
        return afr_ending_seen(needs)

    def afr_visible_requirement(title):
        """The nearest earlier ending whose name is already on the page."""
        needs = dict((e[0], e[4]) for e in afr_ending_catalog)
        step = needs.get(title)
        guard = 0
        while step and not afr_title_visible(step):
            step = needs.get(step)
            guard += 1
            if guard > 45:
                break
        return step

    def afr_ending_row(entry):
        if afr_ending_kind.get(entry[0]) == "Hidden":
            return (entry[2], "???")
        if afr_ending_seen(entry[0]):
            return (entry[2], entry[3])
        if entry[4] and not afr_ending_seen(entry[4]):
            return ("???", "Reach %s for a hint." % afr_visible_requirement(entry[0]))
        return (entry[2], entry[3])

    afr_ending_replay = {
        "Fragile Good": "ending_sayori_good",
        "The Window Across": "ending_sayori_good2",
        "An Ordinary Morning": "ending_sayori_hid_a",
        "Meta: The Next One": "ending_sayori_meta_steady",
        "Meta: While You're Looking": "ending_sayori_meta_crossed",
        "Meta: A Quiet Morning": "ending_sayori_meta_quiet",
        "Possessive Bad": "ending_sayori_bad",
        "Everything I Know": "ending_sayori_dark2",
        "Nobody Left To Be Jealous Of": "ending_sayori_hid_b",
        "Uneasy Domestic": "ending_natsuki_good",
        "Six O'Clock Light": "ending_natsuki_good2",
        "Four Plates": "ending_natsuki_hid_a",
        "Meta: One Shelf": "ending_natsuki_meta_steady",
        "Meta: Labelled": "ending_natsuki_meta_crossed",
        "Meta: Both Keys": "ending_natsuki_meta_quiet",
        "Exactly Enough Room": "ending_natsuki_bad",
        "The Locked Pantry": "ending_natsuki_dark2",
        "The Quiet House": "ending_natsuki_hid_b",
        "Together, With A Door": "ending_yuri_together",
        "Return Ticket": "ending_yuri_good2",
        "The Margin": "ending_yuri_hid_a",
        "Meta: Held Open": "ending_yuri_meta_steady",
        "Meta: Five Cups": "ending_yuri_meta_crossed",
        "Meta: Turned Toward The Room": "ending_yuri_meta_quiet",
        "Isolation": "ending_yuri_bad",
        "Together In The Dark": "ending_yuri_dark",
        "The Seam": "ending_yuri_hid_b",
        "Attempted Healthy": "ending_monika_partner",
        "Bar Sixty-One": "ending_monika_good2",
        "A Vote Of Thanks": "ending_monika_hid_a",
        "Meta: Partnership": "ending_monika_meta_steady",
        "Meta: Honest Minutes": "ending_monika_meta_crossed",
        "Meta: Adjourned": "ending_monika_meta_quiet",
        "Tick The Box": "ending_monika_bad",
        "Attempt Forty-Two": "ending_monika_dark2",
        "The Last Reset": "ending_monika_hid_b",
        "Collapse: Named Again": "ending_collapse_named",
        "Collapse: One Girl": "ending_collapse_one",
        "The Same Afternoon": "ending_shared_same",
        "The Chair You Left": "ending_shared_chair",
        "Still In The Room": "ending_shared_room",
        "Half and Half": "ending_mixed",
        "No Club Left": "ending_no_club",
        "Ledger Closed": "ending_ledger_closed",
        "You Left": "ending_you_left",
    }
    if set(afr_ending_replay) != afr_ending_ids:
        raise Exception("Every ending needs a scene to replay.")
    if [lab for lab in afr_ending_replay.values() if not renpy.has_label(lab)]:
        raise Exception("An ending replay points at a scene that does not exist.")

    def afr_ending_picture(title, group):
        slug = "".join(ch.lower() if ch.isalnum() else "_" for ch in title).strip("_")
        own = "mod_assets/cg/endings/%s.png" % slug
        if renpy.loadable(own):
            return own
        shared = {
            "Sayori": "mod_assets/cg/sayori_corner.png",
            "Natsuki": "mod_assets/cg/natsuki_baking.png",
            "Yuri": "mod_assets/cg/yuri_ladder.png",
            "Monika": "mod_assets/cg/monika_street.png",
        }.get(group, "mod_assets/cg/manga_panel.png")
        if renpy.loadable(shared):
            return shared
        return "mod_assets/cg/ending_blank.png"

    def afr_replay_action(title):
        return [SetVariable("afr_replay_title", title), Start("afr_replay_ending")]


screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.8

        spacing gui.navigation_spacing

        if not persistent.autoload or not main_menu:

            if main_menu:

                if persistent.playthrough == 1:
                    textbutton _("ŔŗñĮ¼»ŧþŀÂŻŕěōì«") action If(persistent.playername, true=Start(), false=Show(screen="name_input", message="Please enter your name", ok_action=Function(FinishEnterName)))
                else:
                    textbutton _("New Game") action If(persistent.playername, true=Start(), false=Show(screen="name_input", message="Please enter your name", ok_action=Function(FinishEnterName)))

            else:

                textbutton _("History") action [ShowMenu("history"), SensitiveIf(renpy.get_screen("history") == None)]

                textbutton _("Save Game") action [ShowMenu("save"), SensitiveIf(renpy.get_screen("save") == None)]

            textbutton _("Load Game") action [ShowMenu("load"), SensitiveIf(renpy.get_screen("load") == None)]

            if main_menu:
                textbutton _("Endings") action [ShowMenu("afr_endings"), SensitiveIf(renpy.get_screen("afr_endings") == None)]

            if enable_extras_menu:
                textbutton _("Extras") action [ShowMenu("extras"), SensitiveIf(renpy.get_screen("extras") == None)]

            if _in_replay:

                textbutton _("End Replay") action EndReplay(confirm=True)

            elif not main_menu:
                if persistent.playthrough != 3:
                    textbutton _("Main Menu") action MainMenu()
                else:
                    textbutton _("Main Menu") action NullAction()

            textbutton _("Settings") action [ShowMenu("preferences"), SensitiveIf(renpy.get_screen("preferences") == None)]

            if not enable_extras_menu:
                textbutton _("Credits") action ShowMenu("about")

            if renpy.variant("pc"):

                textbutton _("Help") action [Help("README.html"), Show(screen="dialog", message="The help file has been opened in your browser.", ok_action=Hide("dialog"))]

                textbutton _("Quit") action Quit(confirm=not main_menu)
        else:
            timer 1.75 action Start("autoload_yurikill")


screen afr_endings():
    tag menu
    default afr_ending_tab = "Main"
    default afr_ending_page = 0
    use game_menu("Endings"):
        vbox:
            xfill True
            yfill True
            spacing 12
            text "[afr_endings_found()] of [afr_ending_total]" size 28 color "#2a1a28" font gui.interface_font outlines []
            if afr_ending_seen("Ledger Closed"):
                textbutton _("Final Day"):
                    action Start("ending_ledger_closed")
                    text_size 26
            hbox:
                box_wrap True
                spacing 16
                for tab in afr_ending_tabs:
                    textbutton tab:
                        action [SetScreenVariable("afr_ending_tab", tab), SetScreenVariable("afr_ending_page", 0)]
                        selected afr_ending_tab == tab
                        text_size 22
            text "[afr_ending_tab] endings" size 26 color "#9a3d6a" font gui.interface_font outlines []
            $ afr_page_rows = [e for e in afr_ending_catalog if afr_ending_kind[e[0]] == afr_ending_tab]
            $ afr_page_count = max(1, (len(afr_page_rows) + 11) // 12)
            $ afr_page_now = min(afr_ending_page, afr_page_count - 1)
            $ afr_page_slice = afr_page_rows[afr_page_now * 12:(afr_page_now + 1) * 12]
            grid 4 3:
                xfill True
                spacing 8
                for i in range(12):
                    vbox:
                        xsize 210
                        xalign 0.5
                        spacing 4
                        if i < len(afr_page_slice):
                            $ entry = afr_page_slice[i]
                            $ row = afr_ending_row(entry)
                            if afr_ending_seen(entry[0]):
                                button:
                                    action afr_replay_action(entry[0])
                                    background None
                                    padding (0, 0)
                                    xysize (210, 118)
                                    xalign 0.5
                                    fixed:
                                        xysize (210, 118)
                                        add Transform(Image(afr_ending_picture(entry[0], entry[1])), xysize=(210, 118), fit="contain")
                                        add "ending_tick" xalign 1.0 yalign 1.0 xoffset -2 yoffset -2
                            else:
                                add "ending_blank" xysize (210, 118) xalign 0.5
                            text row[0]:
                                xalign 0.5
                                text_align 0.5
                                xsize 210
                                font gui.interface_font
                                size 18
                                bold True
                                color "#2a1a28"
                                outlines []
                            if row[1]:
                                text row[1]:
                                    xalign 0.5
                                    text_align 0.5
                                    xsize 210
                                    font gui.interface_font
                                    size 15
                                    color "#5c4654"
                                    outlines []
            if len(afr_page_rows) > 12:
                hbox:
                    xalign 0.5
                    spacing 28
                    textbutton _("<"):
                        action SetScreenVariable("afr_ending_page", max(0, afr_page_now - 1))
                        sensitive afr_page_now > 0
                        text_size 28
                    text "[afr_page_now + 1] / [afr_page_count]" size 22 color "#2a1a28" font gui.interface_font outlines [] yalign 0.5
                    textbutton _(">"):
                        action SetScreenVariable("afr_ending_page", afr_page_now + 1)
                        sensitive afr_page_now + 1 < afr_page_count
                        text_size 28

# Starts the completed ending itself, not the route that led there.
label afr_replay_ending:
    $ afr_replaying = True
    python:
        for g in ("sayori", "natsuki", "yuri", "monika"):
            if not keepsakes.get(g):
                keepsakes[g] = ["the thing she kept"]
    $ afr_replay_label = afr_ending_replay.get(afr_replay_title)
    if afr_replay_label:
        call expression afr_replay_label
    $ afr_replaying = False
    return
