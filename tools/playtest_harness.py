#!/usr/bin/env python3
"""State checks for the route-switch rules. Not a playthrough and not Ren'Py lint.

Mirrors the decisions in game/story/switching.rpy, lessons.rpy and the notebook.
If those rules change, change this file in the same commit.
"""
import random
import sys

GIRLS = ["sayori", "natsuki", "yuri", "monika"]


def afr_word(words, index, fallback):
    if isinstance(words, (list, tuple)) and len(words) > index and words[index]:
        return words[index]
    return fallback


def most_neglected(neglect, rng):
    top = max(neglect.values())
    return rng.choice([g for g in GIRLS if neglect[g] == top])


def journal_about(attention, neglect, noticed, ignored, route, left_girls, left_state, sv_seen, yw, nw, sw, mw):
    lines = []
    top = max(attention.values()) if attention else 0
    high = [g for g in GIRLS if attention.get(g, 0) == top and top > 0]
    if not high:
        lines.append("blank")
    elif len(high) > 1:
        lines.append("split")
    else:
        lines.append(high[0])
    left_out = [g for g in GIRLS if neglect.get(g, 0) >= 2 and g != route]
    lines.append("leftout" if left_out else "nobody")
    if noticed > ignored:
        lines.append("noticed")
    elif ignored > noticed:
        lines.append("ignored")
    else:
        lines.append("even")
    if left_girls:
        lines.append("abrupt" if left_state.get(left_girls[-1]) == "abrupt" else "gentle")
    for bag, tag in ((yw, "yuri-word"), (nw, "natsuki-word"), (sw, "sayori-word"), (mw, "monika-word")):
        if bag:
            lines.append(tag)
    return lines


def run_act2(seed, switch_at=None, switch_to="natsuki", pull_ch=6):
    """switch_at is (route, chapter) or None. Returns what the loop did."""
    rng = random.Random(seed)
    act2_ch = 1
    route = "sayori"
    morning_done = []
    school_seen = []
    faded = []
    left_girls = []
    left_state = {}
    attention = {g: 12 for g in GIRLS}
    street_count = 0
    lessons = []
    streets = []
    schools = []
    journals = []
    fades = []
    played = []
    pulls = []
    pull_done = False
    while act2_ch <= 9:
        if act2_ch not in morning_done:
            if act2_ch >= 2 and rng.random() < 0.5:
                lessons.append(act2_ch)
            if act2_ch >= 3 and street_count < 4 and rng.random() < 0.3:
                streets.append(act2_ch)
                street_count += 1
            if act2_ch in (3, 5, 7) and act2_ch not in school_seen:
                schools.append(act2_ch)
                school_seen.append(act2_ch)
            if act2_ch in (2, 5, 8):
                journals.append(act2_ch)
            morning_done.append(act2_ch)
        played.append((route, act2_ch))
        switched = switch_at == (route, act2_ch)
        if switched:
            left_girls.append(route)
            left_state[route] = "abrupt"
            route = switch_to
        elif not pull_done and route != "monika" and act2_ch >= pull_ch:
            pulls.append((route, act2_ch))
            pull_done = True
        if not switched:
            act2_ch += 1
        for g in left_girls:
            if left_state.get(g) == "abrupt" and g not in faded:
                faded.append(g)
                if attention[g] > 0:
                    attention[g] -= 1
                    fades.append((g, played[-1][1]))
    return {
        "route": route,
        "lessons": lessons,
        "streets": streets,
        "schools": schools,
        "journals": journals,
        "fades": fades,
        "played": played,
        "pulls": pulls,
        "attention": attention,
        "morning": morning_done,
    }


def main():
    problems = []

    def check(cond, msg):
        if not cond:
            problems.append(msg)

    # Same chapter plays for both girls. Morning events for that chapter happen once.
    switched = run_act2(1, switch_at=("sayori", 6), switch_to="natsuki", pull_ch=6)
    check(("sayori", 6) in switched["played"], "sayori chapter 6 did not play")
    check(("natsuki", 6) in switched["played"], "natsuki did not get the same chapter")
    check(switched["played"].count(("sayori", 6)) == 1, "sayori chapter 6 played more than once")
    check(switched["lessons"].count(6) <= 1, "lesson rolled more than once for chapter 6")
    check(switched["streets"].count(6) <= 1, "street rolled more than once for chapter 6")
    check(switched["journals"].count(6) == 0, "journal is not offered on chapter 6")
    check(switched["journals"].count(5) == 1, "journal missing on chapter 5")
    check(switched["journals"].count(8) == 1, "journal missing on chapter 8")
    check(switched["schools"] == [3, 5, 7], "school beats were %s" % switched["schools"])
    check(switched["fades"].count(("sayori", 6)) == 1, "abrupt fade was %s" % switched["fades"])
    check(switched["attention"]["sayori"] == 11, "abrupt leave should cost one point, got %s" % switched["attention"]["sayori"])
    check(len(switched["streets"]) <= 4, "more than four street scenes")
    # Monika may pull on the new girl at the same chapter, because the switch skipped her this pass.
    check(switched["pulls"] == [("natsuki", 6)], "Monika pull was %s" % switched["pulls"])

    # No switch: pull lands on the original route, fade never runs, chapter 6 is not doubled.
    plain = run_act2(1, switch_at=None, pull_ch=6)
    check(plain["played"].count(("sayori", 6)) == 1, "chapter 6 doubled without a switch")
    check(plain["fades"] == [], "fade ran without a departure")
    check(plain["pulls"] == [("sayori", 6)], "pull without a switch was %s" % plain["pulls"])
    check(plain["route"] == "sayori", "route changed without a switch")

    # Across seeds, a repeated chapter never repeats its morning.
    for seed in range(30):
        result = run_act2(seed, switch_at=("sayori", 4), switch_to="yuri", pull_ch=3)
        check(result["lessons"].count(4) <= 1, "seed %s repeated the lesson" % seed)
        check(result["streets"].count(4) <= 1, "seed %s repeated the street" % seed)
        check(result["fades"] == [("sayori", 4)], "seed %s fade %s" % (seed, result["fades"]))
        check(("yuri", 4) in result["played"], "seed %s missed the new chapter" % seed)
        check(result["pulls"] == [("sayori", 3)], "seed %s pull was %s" % (seed, result["pulls"]))

    # A pull that was due on the switch chapter waits for the new girl, and only happens once.
    held = run_act2(3, switch_at=("sayori", 4), switch_to="yuri", pull_ch=4)
    check(held["pulls"] == [("yuri", 4)], "held pull was %s" % held["pulls"])
    # A pull that already happened does not happen again after the switch.
    early = run_act2(2, switch_at=("sayori", 6), switch_to="natsuki", pull_ch=4)
    check(early["pulls"] == [("sayori", 4)], "early pull was %s" % early["pulls"])

    # Equal neglect does not always hand the lesson to Sayori.
    winners = []
    rng = random.Random(7)
    neglect = {g: 3 for g in GIRLS}
    for _ in range(40):
        winners.append(most_neglected(neglect, rng))
    check(len(set(winners)) > 1, "tie-break always chose %s" % winners[0])
    check(all(w in GIRLS for w in winners), "tie-break left the cast")
    neglect["yuri"] = 9
    check(most_neglected(neglect, rng) == "yuri", "highest neglect did not win")

    # A skipped poem does not invent a word the player picked. A played one keeps it.
    check(afr_word([], 4, "stay where I am") == "stay where I am", "empty poem list")
    check(afr_word(None, 4, "the gap at the end of the row") == "the gap at the end of the row", "missing poem list")
    check(afr_word(["a", "b", "c", "d", "the chair"], 4, "no") == "the chair", "earned word was dropped")
    check(afr_word(["only"], 5, "the line I didn't finish") == "the line I didn't finish", "short list indexed past the end")

    # The notebook does not name a favourite nobody earned, and it does name a real one.
    blank = journal_about(
        {g: 0 for g in GIRLS}, {g: 0 for g in GIRLS}, 0, 0, "sayori", [], {}, [], [], [], [], [],
    )
    check(blank[0] == "blank", "empty attention was described as %s" % blank[0])
    earned = journal_about(
        {"sayori": 4, "natsuki": 1, "yuri": 0, "monika": 0},
        {"sayori": 0, "natsuki": 0, "yuri": 3, "monika": 0},
        2, 0, "sayori", ["natsuki"], {"natsuki": "abrupt"}, ["yuri"], ["margin"], [], [], [],
    )
    check(earned[0] == "sayori", "notebook favourite was %s" % earned[0])
    check("leftout" in earned, "neglected girl missing from the notebook")
    check("abrupt" in earned, "abrupt leaving missing from the notebook")
    check("yuri-word" in earned and "natsuki-word" not in earned, "notebook quoted a poem that was not written")

    if problems:
        print("%d problem(s):" % len(problems))
        for msg in problems:
            print(" -", msg)
        return 1
    print("playtest harness: switch loop, fade, tie-break, poem fallback and notebook checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
