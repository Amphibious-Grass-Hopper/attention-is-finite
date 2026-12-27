#!/usr/bin/env python3
"""State checks for the route-switch rules. Not a playthrough and not Ren'Py lint.

Mirrors the decisions in game/story/switching.rpy, lessons.rpy and the notebook.
If those rules change, change this file in the same commit.
"""
import random
import sys
from pathlib import Path

GIRLS = ["sayori", "natsuki", "yuri", "monika"]


def afr_word(words, index, fallback):
    if isinstance(words, (list, tuple)) and len(words) > index and words[index]:
        return words[index]
    return fallback


def most_neglected(neglect, rng):
    top = max(neglect.values())
    return rng.choice([g for g in GIRLS if neglect[g] == top])


def int_level(girl, current, neglect, attention):
    return neglect.get(girl, 0) + max(0, (attention[current] - attention[girl]) // 3)


def int_candidate(current, visited, neglect, attention, int_today, int_total, rng, cap=5):
    """Mirror of int_candidate. A tie at the top level is random. Level must clear 1."""
    if int_today or int_total >= cap:
        return None
    eligible = []
    best_lv = 1
    for girl in GIRLS:
        if girl == current or girl in visited:
            continue
        level = int_level(girl, current, neglect, attention)
        if level > best_lv:
            best_lv = level
            eligible = [girl]
        elif level == best_lv and level > 1:
            eligible.append(girl)
    if not eligible:
        return None
    best = rng.choice(eligible)
    if rng.random() < min(0.9, 0.18 * best_lv):
        return best
    return None


def street_worst(neglect, rng):
    top = max(neglect[g] for g in GIRLS)
    return rng.choice([g for g in GIRLS if neglect[g] == top])


def school_alert(neglect, route, rng):
    pool = [g for g in GIRLS if g != route]
    top = max(neglect[g] for g in pool)
    return rng.choice([g for g in pool if neglect[g] == top])


def artist_has_contrast(attention):
    return max(attention.values()) > min(attention.values())


def journal_about(attention, neglect, noticed, ignored, route, left_girls, left_state, sv_seen, yw, nw, sw, mw, int_walked=None, int_total=0, int_wounds=0, nb_sayori_told=False, nb_natsuki_adult=False, nb_natsuki_heard=False, nb_yuri_neighbour=False, nb_monika_resident=False, daichi_confronted=False, daichi_seen=False):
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
    if int_walked:
        lines.append("walkout")
    if int_total:
        lines.append("interrupt")
    if int_wounds:
        lines.append("wound")
    if nb_sayori_told:
        lines.append("ishida")
    if nb_natsuki_adult:
        lines.append("teacher")
    elif nb_natsuki_heard:
        lines.append("kenji")
    if nb_yuri_neighbour:
        lines.append("emi")
    if nb_monika_resident:
        lines.append("watanabe")
    if daichi_confronted:
        lines.append("confronted")
    elif daichi_seen:
        lines.append("witnessed")
    return lines


def promise_state(promises, girl):
    kept = len([p for p in promises if p["girl"] == girl and p["state"] == "kept"])
    broken = len([p for p in promises if p["girl"] == girl and p["state"] == "broken"])
    if kept and broken:
        return "mixed"
    if kept:
        return "kept"
    if broken:
        return "broken"
    return "none"


def promise_kept(attention, promise):
    return attention[promise["girl"]] - promise["att0"] >= promise["need"]


def day8_meter_line(attention):
    top = max(attention.values())
    leaders = [g for g in GIRLS if attention[g] == top]
    if len(leaders) == 1:
        return leaders[0]
    return "tied"


def ending_for(route, ignored, switches, attention, leave_min=10):
    if ignored >= 10:   # keep in step with collapse_threshold in attention.rpy
        return "collapse"
    high = [g for g in attention if attention[g] >= leave_min]
    if len(switches) >= 2 and len(high) >= 2:
        return "mixed"
    if route not in GIRLS:
        route = max(attention, key=attention.get)
    return "act3_" + route


def run_act2(seed, switch_at=None, switch_to="natsuki", pull_ch=6, leave_how="abrupt"):
    """switch_at is (route, chapter) or None. Returns what the loop did."""
    rng = random.Random(seed)
    act2_ch = 1
    route = "sayori"
    morning_done = []
    school_seen = []
    recap_seen = []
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
    recaps = []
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
            if act2_ch == 9 and 9 not in school_seen:
                schools.append(9)
                school_seen.append(9)
            if act2_ch in (2, 5, 8):
                journals.append(act2_ch)
            morning_done.append(act2_ch)
        if route not in recap_seen:
            if act2_ch > 1:
                recaps.append((route, act2_ch))
            recap_seen.append(route)
        played.append((route, act2_ch))
        switched = switch_at == (route, act2_ch)
        if switched:
            left_girls.append(route)
            left_state[route] = leave_how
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
        "recaps": recaps,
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
    check(switched["schools"] == [3, 5, 7, 9], "school beats were %s" % switched["schools"])
    check(switched["fades"].count(("sayori", 6)) == 1, "abrupt fade was %s" % switched["fades"])
    check(switched["attention"]["sayori"] == 11, "abrupt leave should cost one point, got %s" % switched["attention"]["sayori"])
    check(len(switched["streets"]) <= 4, "more than four street scenes")
    # Monika may pull on the new girl at the same chapter, because the switch skipped her this pass.
    check(switched["pulls"] == [("natsuki", 6)], "Monika pull was %s" % switched["pulls"])
    check(switched["recaps"] == [("natsuki", 6)], "late recap was %s" % switched["recaps"])
    check(switched["played"].count(("natsuki", 6)) == 1, "the recap moved or repeated the chapter")

    # No switch: pull lands on the original route, fade never runs, chapter 6 is not doubled.
    plain = run_act2(1, switch_at=None, pull_ch=6)
    check(plain["played"].count(("sayori", 6)) == 1, "chapter 6 doubled without a switch")
    check(plain["fades"] == [], "fade ran without a departure")
    check(plain["pulls"] == [("sayori", 6)], "pull without a switch was %s" % plain["pulls"])
    check(plain["route"] == "sayori", "route changed without a switch")
    check(plain["recaps"] == [], "a recap played for the girl who started at chapter 1")

    gentle = run_act2(1, switch_at=("sayori", 6), switch_to="natsuki", pull_ch=6, leave_how="gentle")
    check(gentle["fades"] == [], "a gentle leaving still cost a point: %s" % gentle["fades"])
    check(gentle["attention"]["sayori"] == 12, "gentle attention was %s" % gentle["attention"]["sayori"])
    check(gentle["recaps"] == [("natsuki", 6)], "gentle switch recap was %s" % gentle["recaps"])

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
    check(afr_word(["rain", "sky", "small", "bright", "heavy", "biscuit"], 0, "") == "rain", "first earned word was dropped")
    check(afr_word([], 0, "") == "", "an empty poem grew a second line")

    # Endings. Ignored wins over a mixed route. Two real bonds and two switches mix. Otherwise the route.
    attn = {"sayori": 12, "natsuki": 11, "yuri": 4, "monika": 1}
    check(ending_for("sayori", 10, ["a", "b"], attn) == "collapse", "high ignored did not collapse")
    check(ending_for("sayori", 0, ["a", "b"], attn) == "mixed", "two bonds and two switches did not mix")
    check(ending_for("yuri", 0, ["a"], attn) == "act3_yuri", "a single switch left the route")
    check(ending_for("nope", 0, [], {"sayori": 1, "natsuki": 3, "yuri": 0, "monika": 0}) == "act3_natsuki", "missing route did not fall back")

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
    check("walkout" not in earned and "wound" not in earned, "notebook described a fight that did not happen")
    fought = journal_about(
        {"sayori": 4, "natsuki": 1, "yuri": 0, "monika": 0},
        {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0},
        0, 0, "sayori", [], {}, [], [], [], [], [],
        int_walked=["yuri"], int_total=1, int_wounds=1,
    )
    check("walkout" in fought and "interrupt" in fought and "wound" in fought, "notebook missed a real argument: %s" % fought)
    remembered = journal_about(
        {g: 1 for g in GIRLS}, {g: 0 for g in GIRLS}, 0, 0, "yuri", [], {}, [], [], [], [], [],
        nb_natsuki_adult=True, nb_natsuki_heard=True, daichi_confronted=True, daichi_seen=True,
        nb_sayori_told=True, nb_yuri_neighbour=True, nb_monika_resident=True,
    )
    check("teacher" in remembered and "kenji" not in remembered, "the teacher promise lost to the earlier rumour")
    check("confronted" in remembered and "witnessed" not in remembered, "confronting Daichi was stored as only watching")
    check("ishida" in remembered and "emi" in remembered and "watanabe" in remembered, "a neighbour was forgotten: %s" % remembered)

    flat = {g: 4 for g in GIRLS}
    attn0 = {g: 0 for g in GIRLS}
    interrupters = set()
    for seed in range(80):
        pick = int_candidate("natsuki", [], flat, attn0, False, 0, random.Random(seed))
        if pick:
            interrupters.add(pick)
    check(interrupters == {"sayori", "yuri", "monika"}, "an interruption tie left someone out: %s" % interrupters)
    without_sayori = set()
    for seed in range(80):
        pick = int_candidate("sayori", [], flat, attn0, False, 0, random.Random(seed))
        if pick:
            without_sayori.add(pick)
    check(without_sayori == {"natsuki", "yuri", "monika"}, "excluding Sayori still biased the tie: %s" % without_sayori)
    higher = dict(flat)
    higher["yuri"] = 9
    strict = {int_candidate("sayori", [], higher, attn0, False, 0, random.Random(seed)) for seed in range(25)}
    strict.discard(None)
    check(strict == {"yuri"}, "a higher interruption level did not win: %s" % strict)
    blocked = int_candidate("sayori", [], higher, attn0, False, 5, random.Random(1))
    check(blocked is None, "the fifth interruption did not close the cap")

    street = {street_worst(flat, random.Random(seed)) for seed in range(40)}
    check(street == set(GIRLS), "a street tie always chose %s" % street)
    uneven = dict(flat)
    uneven["monika"] = 8
    check(all(street_worst(uneven, random.Random(seed)) == "monika" for seed in range(10)), "the street ignored the highest neglect")

    school = {school_alert(flat, "sayori", random.Random(seed)) for seed in range(30)}
    check("sayori" not in school and school == {"natsuki", "yuri", "monika"}, "the school alert could still hide a tied girl: %s" % school)
    split = {"sayori": 1, "natsuki": 1, "yuri": 4, "monika": 4}
    school_high = {school_alert(split, "sayori", random.Random(seed)) for seed in range(20)}
    check(school_high == {"yuri", "monika"}, "the school alert missed a real tie: %s" % school_high)

    check(not artist_has_contrast({g: 3 for g in GIRLS}), "equal attention still looked like a favourite")
    check(artist_has_contrast({"sayori": 4, "natsuki": 4, "yuri": 1, "monika": 1}), "a real gap was treated as a tie")

    root = Path(__file__).resolve().parents[1]
    for girl in GIRLS:
        chapter = (root / "game" / "story" / ("%s_ch6.rpy" % girl)).read_text()
        check("call side_visit" in chapter, "%s chapter 6 does not call side_visit" % girl)
    interrupts = (root / "game" / "story" / "interrupts.rpy").read_text()
    check("define int_cap = 5" in interrupts and "int_total >= int_cap" in interrupts, "the interruption cap is not the five club afternoons")
    street_src = (root / "game" / "story" / "neighbours.rpy").read_text()
    check("nb_worst = afr_most_neglected()" in street_src and "max(girls, key=" not in street_src, "the street still breaks ties by list order")
    school_src = (root / "game" / "story" / "students.rpy").read_text()
    check("afr_most_neglected_except(route)" in school_src, "the school alert still picks before it filters")
    check('if attention[fv] > attention[lo]' in school_src, "the festival drawing still treats a tie as a favourite")

    hub_src = (root / "game" / "story" / "attention.rpy").read_text()
    hub_body = hub_src.split("label club_hub", 1)[1].split("\nlabel ", 1)[0]
    check("$ int_walked = []" not in hub_body, "club_hub still wipes walk-out history")
    check("int_gone not in visited" in hub_body, "club_hub no longer blocks this afternoon's walk-out")
    check("int_walked[int_hi]" not in hub_body, "club_hub still blocks every girl who ever walked out")

    promise_src = (root / "game" / "story" / "promises.rpy").read_text()
    promise_branch = promise_src.split('"Promise.":', 1)[1].split('"Say you\'ll try.":', 1)[0]
    check(promise_branch.find("$ attend(g, 1)") < promise_branch.find("$ promises.append"), "Promise. still snapshots attention before the immediate +1")
    attn = {"sayori": 4, "natsuki": 0, "yuri": 0, "monika": 0}
    attn["sayori"] += 1
    promised = {"girl": "sayori", "att0": attn["sayori"], "need": 2}
    check(not promise_kept(attn, promised), "Promise. counted the immediate +1 toward need 2")
    attn["sayori"] += 1
    check(not promise_kept(attn, promised), "Promise. kept after only +1 follow-through")
    attn["sayori"] += 1
    check(promise_kept(attn, promised), "Promise. did not keep after +2 follow-through")
    check(promise_state([
        {"girl": "sayori", "state": "kept"},
        {"girl": "sayori", "state": "broken"},
    ], "sayori") == "mixed", "mixed promises were not reported as mixed")

    day8_src = (root / "game" / "story" / "act1_day8.rpy").read_text()
    check("d8_leaders" in day8_src and "len(d8_leaders) == 1" in day8_src, "Day 8 still names a favourite on a tie")
    check(day8_meter_line({"sayori": 5, "natsuki": 5, "yuri": 1, "monika": 0}) == "tied", "Day 8 treated a tied max as a unique favourite")
    check(day8_meter_line({"sayori": 6, "natsuki": 5, "yuri": 1, "monika": 0}) == "sayori", "Day 8 missed a unique max")

    stall_src = (root / "game" / "story" / "sayori_ch11.rpy").read_text()
    for girl in GIRLS:
        check('afr_promise_state("%s") == "mixed"' % girl in stall_src, "%s stall still falls through on mixed promises" % girl)

    if problems:
        print("%d problem(s):" % len(problems))
        for msg in problems:
            print(" -", msg)
        return 1
    print("playtest harness: switch loop, fade, recap, endings, tie-break, poem fallback and notebook checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
