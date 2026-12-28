# Endings gallery. The button is on the main menu, directly under Load.
# Titles and hints are the display text from the ending plan. A hidden ending, and
# You Left, show as ??? with no hint until that ending has actually been reached.
# The file labels of the two renamed endings are unchanged. Only the names shown here moved.
# Ledger Closed can be replayed from Final Day once it has been seen. The scene itself
# is ending_ledger_closed, in endings_game_wide.rpy.

init offset = 10

default persistent.afr_endings = []

init python:
    # (id, group, title, hint, hidden until seen)
    afr_ending_catalog = [
        ("Fragile Good", "Sayori", "Fragile Good", "Some things hold if you don't squeeze them.", False),
        ("The Window Across", "Sayori", "The Window Across", "Two lights, one gap.", False),
        ("Possessive Bad", "Sayori", "Possessive Bad", "Tidy is not the same as safe.", False),
        ("Everything I Know", "Sayori", "Everything I Know", "Someone was keeping count.", False),
        ("Meta: The Next One", "Sayori", "Meta: The Next One", "Stay where you began.", False),
        ("Meta: While You're Looking", "Sayori", "Meta: While You're Looking", "It matters that you went away.", False),
        ("Meta: A Quiet Morning", "Sayori", "Meta: A Quiet Morning", "The screen is thinner than it looks.", False),
        ("An Ordinary Morning", "Sayori", "An Ordinary Morning", "", True),
        ("Nobody Left To Be Jealous Of", "Sayori", "Nobody Left To Be Jealous Of", "", True),
        ("Uneasy Domestic", "Natsuki", "Uneasy Domestic", "A spare, in case of somebody.", False),
        ("Six O'Clock Light", "Natsuki", "Six O'Clock Light", "The safest room is a kitchen.", False),
        ("Exactly Enough Room", "Natsuki", "Exactly Enough Room", "Everything labelled, nothing lost.", False),
        ("The Locked Pantry", "Natsuki", "The Locked Pantry", "Safe is a door that stays shut.", False),
        ("Meta: One Shelf", "Natsuki", "Meta: One Shelf", "Some things aren't hers to keep.", False),
        ("Meta: Labelled", "Natsuki", "Meta: Labelled", "The glass has a name on it.", False),
        ("Meta: Both Keys", "Natsuki", "Meta: Both Keys", "Two hands on one lock.", False),
        ("Four Plates", "Natsuki", "Four Plates", "", True),
        ("The Quiet House", "Natsuki", "The Quiet House", "", True),
        ("Together, With A Door", "Yuri", "Together, With A Door", "Leave the way out in view.", False),
        ("Return Ticket", "Yuri", "Return Ticket", "A platform, a time, a train.", False),
        ("Together In The Dark", "Yuri", "Together In The Dark", "Comfortable is how you stay.", False),
        ("Isolation", "Yuri", "Isolation", "A box with names crossed out.", False),
        ("Meta: Held Open", "Yuri", "Meta: Held Open", "Some wounds are a doorway.", False),
        ("Meta: Five Cups", "Yuri", "Meta: Five Cups", "A table with room for everyone.", False),
        ("Meta: Turned Toward The Room", "Yuri", "Meta: Turned Toward The Room", "Honesty can face away.", False),
        ("The Margin", "Yuri", "The Margin", "", True),
        ("The Seam", "Yuri", "The Seam", "", True),
        ("Attempted Healthy", "Monika", "Attempted Healthy", "Partners, with a veto.", False),
        ("Bar Sixty-One", "Monika", "Bar Sixty-One", "Play the part you always skip.", False),
        ("Tick The Box", "Monika", "Tick The Box", "Every day gets a tick.", False),
        ("Attempt Forty-Two", "Monika", "Attempt Forty-Two", "Today, but with one line changed.", False),
        ("Meta: Partnership", "Monika", "Meta: Partnership", "Small enough to keep.", False),
        ("Meta: Honest Minutes", "Monika", "Meta: Honest Minutes", "Unfinished on purpose.", False),
        ("Meta: Adjourned", "Monika", "Meta: Adjourned", "Someone holds the door.", False),
        ("A Vote Of Thanks", "Monika", "A Vote Of Thanks", "", True),
        ("The Last Reset", "Monika", "The Last Reset", "", True),
        ("Collapse: Named Again", "Game-wide", "Collapse: Named Again", "Say each name as if it mattered.", False),
        ("Collapse: One Girl", "Game-wide", "Collapse: One Girl", "Be the favourite of all of them.", False),
        ("Half and Half", "Game-wide", "Half and Half", "Five chairs, no one to pull one out.", False),
        ("No Club Left", "Game-wide", "No Club Left", "Everything they said, said at once.", False),
        ("Ledger Closed", "Game-wide", "Ledger Closed", "Four mornings, one table.", False),
        ("You Left", "Game-wide", "You Left", "", True),
        ("The Same Afternoon", "Game-wide", "The Same Afternoon", "Neither of you gets the rest of the week.", False),
        ("The Chair You Left", "Game-wide", "The Chair You Left", "Leaving badly does not finish the leaving.", False),
        ("Still In The Room", "Game-wide", "Still In The Room", "The meeting was supposed to choose.", False),
    ]
    afr_ending_groups = ["Sayori", "Natsuki", "Yuri", "Monika", "Game-wide"]
    afr_ending_ids = set(e[0] for e in afr_ending_catalog)
    afr_ending_total = len(afr_ending_catalog)
    if afr_ending_total != 45 or len(afr_ending_ids) != 45:
        raise Exception("The endings gallery must list 45 different endings.")
    if len([e for e in afr_ending_catalog if e[4]]) != 9:
        raise Exception("The endings gallery must hide exactly 9 endings.")
    if [e for e in afr_ending_catalog if not e[4] and not e[3]]:
        raise Exception("Every ending that is not hidden needs a hint.")

    def afr_mark_ending(title):
        if title not in afr_ending_ids:
            return
        found = persistent.afr_endings
        if found is None:
            persistent.afr_endings = []
            found = persistent.afr_endings
        if title not in found:
            found.append(title)

    def afr_ending_seen(title):
        found = persistent.afr_endings or []
        return title in found

    def afr_endings_found():
        found = persistent.afr_endings or []
        return len([e for e in afr_ending_catalog if e[0] in found])

    def afr_ending_row(entry):
        if afr_ending_seen(entry[0]):
            return (entry[2], "Seen")
        if entry[4]:
            return ("???", "")
        return (entry[2], entry[3])


# The template's own menu, with one button added under Load. Main menu only.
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
    use game_menu("Endings"):
        viewport:
            xfill True
            yfill True
            yinitial 0.0
            scrollbars "vertical"
            mousewheel True
            draggable True
            vbox:
                spacing 14
                xsize 760
                text "[afr_endings_found()] of [afr_ending_total]" size 28 color "#ffffff"
                if afr_ending_seen("Ledger Closed"):
                    textbutton _("Final Day"):
                        action Start("ending_ledger_closed")
                        text_size 26
                for group in afr_ending_groups:
                    text group size 26 color "#ffbbdd"
                    for entry in afr_ending_catalog:
                        if entry[1] == group:
                            $ row = afr_ending_row(entry)
                            text row[0] size 22 color "#ffffff"
                            if row[1]:
                                text row[1] size 18 color "#dddddd"
