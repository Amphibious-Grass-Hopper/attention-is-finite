# Route switching: you can walk away from the girl you are with, but only when an event
# makes the pull toward someone else impossible to ignore, and only if you have built
# something real with the girl you leave. Leaving costs her a jealous scene first, and
# her affection then either holds (you left gently) or drops one step (you left abruptly).
# That drop happens once per departure, not again on a later chapter and not again if the
# chapter you left on plays a second time for the girl you moved to.
# Each girl can be left once and never returned to.
#
# Tuning (change after playtesting):
define leave_min = 10     # affection with the current girl needed before you may leave her
define join_min = 3       # affection needed with the girl you move to
define max_switches = 3

default switches = []         # list of (from, to, chapter)
default left_girls = []
default left_state = {}       # girl -> "gentle" or "abrupt"
default switch_pending = None
default legacy_played = []
default act2_ch = 1
default monika_pull_ch = 5
default monika_pull_style = "schedule"
default monika_pull_done = False
# Chapter numbers whose morning (lesson, street, school beat, notebook) has already run.
# A switch keeps the chapter number, so the morning must not run a second time.
default morning_done = []
# Girls who have already taken the one-step attention drop for an abrupt leaving.
default faded_abrupt = []
default school_seen = []
# Routes the player has already arrived on. A late arrival gets one recap, then never again.
default recap_seen = []

init python:
    def can_switch_to(girl):
        if girl == route or girl in left_girls:
            return False
        if len(switches) >= max_switches:
            return False
        return attention[route] >= leave_min and attention[girl] >= join_min

    def mixed_ending_ready():
        high = [g for g in attention if attention[g] >= leave_min]
        return len(switches) >= 2 and len(high) >= 2

    def ensure_route_state():
        # Fill only what a skipped chapter never created. Never wipe a list the player earned.
        lists = ("yw", "nw", "sw", "mw", "morning_done", "faded_abrupt", "sv_seen", "school_seen", "recap_seen", "int_walked")
        scalars = {
            "sp_heavy": 0, "sp_light": 0, "yp_open": 0, "yp_hidden": 0,
            "np_cute": 0, "np_honest": 0, "mp_tidy": 0, "mp_true": 0,
            "y10_stance": "", "n10_stance": "", "m10_door": "",
        }
        for name in lists:
            if not isinstance(getattr(store, name, None), list):
                setattr(store, name, [])
        for name, value in scalars.items():
            if getattr(store, name, None) is None:
                setattr(store, name, value)

# ---------------------------------------------------------------
# The chapter driver. Plays one chapter at a time for whoever the current route is.
# A switch in the middle of a chapter pair carries over to the new girl's matching chapter.
# ---------------------------------------------------------------
label act2_driver:
    $ ensure_route_state()
    $ act2_ch = 1
    $ afr_ended = False
    # Monika never steals anyone loudly. She steers. When and how is random each playthrough.
    $ monika_pull_ch = renpy.random.randint(3, 8)
    $ monika_pull_style = renpy.random.choice(["schedule", "note", "errand"])
    $ monika_pull_done = False
    while act2_ch <= 9:
        $ switch_pending = None
        # One morning per chapter number. Switching does not replay it and does not skip ahead.
        if act2_ch not in morning_done:
            if act2_ch >= 2 and renpy.random.random() < 0.5:
                call mini_lesson("act2")
            if act2_ch >= 3 and nb_street_count < 4 and renpy.random.random() < 0.3:
                call nb_street
            $ gp_today = False
            if act2_ch >= 2 and gp_events - gp_act1 < 4 and renpy.random.random() < 0.35:
                $ gp_who = afr_gp_girl()
                if gp_who:
                    call girl_poem_event(gp_who)
                    $ gp_today = True
            $ promise_due = afr_promise_due() if act2_ch >= 3 else None
            if promise_due:
                call promise_resolve(promise_due)
            elif act2_ch >= 2 and not gp_today and promises_count < 4 and afr_promise_open_count() < 2 and renpy.random.random() < 0.3:
                $ pr_who = afr_gp_girl()
                if pr_who:
                    call promise_ask(pr_who)
            if act2_ch in (3, 5, 7) and act2_ch not in school_seen:
                call school_day(act2_ch)
            if act2_ch == 9 and 9 not in school_seen:
                call school_later
            if act2_ch in (2, 5, 8):
                call journal_offer
            $ morning_done.append(act2_ch)
        if route not in recap_seen:
            if act2_ch > 1:
                call route_recap(route, act2_ch)
            $ recap_seen.append(route)
        call route_chapter(route, act2_ch)
        if afr_ended:
            return
        if not switch_pending:
            call monika_pull_check
        if afr_ended:
            return
        if switch_pending:
            call switch_execute(switch_pending)
            $ switch_pending = None
            # The new girl's matching chapter plays next, so do not advance.
        else:
            $ act2_ch += 1
        call switch_fade
    return

# A late switch keeps the chapter number. This is the only look back, and it plays once per girl.
# It does not run her earlier chapters and it does not move act2_ch.
label route_recap(rr_girl, rr_upto):
    "For a second I can feel the weeks I didn't spend with her. Not as memories. As the shape of them."
    if rr_girl == "sayori":
        if rr_upto > 1:
            "There would have been a chair saved for me, and a list of small plans, and her smile arriving a moment late."
        if rr_upto > 2:
            "There would have been a bun she had already split, and a joke that landed after she did."
        if rr_upto > 3:
            "There would have been a rainy afternoon at her house, and a tiredness she tidied away before I was meant to see it."
        if rr_upto > 4:
            "There would have been a poem she copied out larger than the rest, as if size could make it stay."
        if rr_upto > 5:
            "There would have been the walk home, and the feeling that we had walked it before."
    elif rr_girl == "natsuki":
        if rr_upto > 1:
            "There would have been a chair she pretended not to have moved, and a tin she didn't want me to open."
        if rr_upto > 2:
            "There would have been a tray that burned, and her saying it didn't matter while she scraped it clean."
        if rr_upto > 3:
            "There would have been a volume of manga with one panel she swore had changed."
        if rr_upto > 4:
            "There would have been a poem she called silly, written harder than a silly thing needs to be."
        if rr_upto > 5:
            "There would have been a shelf she counted, and a gap at the end she wouldn't explain."
    elif rr_girl == "yuri":
        if rr_upto > 1:
            "There would have been the window seat, and a book she hid and then wanted me to see."
        if rr_upto > 2:
            "There would have been tea, and a shop, and her apologising for being happy about both."
        if rr_upto > 3:
            "There would have been a margin with a note in it that neither of us remembered writing."
        if rr_upto > 4:
            "There would have been a poem built out of words I chose, which she would have kept and not quite looked at."
        if rr_upto > 5:
            "There would have been the library after the bell, and a quiet she was afraid to name."
    else:
        if rr_upto > 1:
            "There would have been the chair by the whiteboard, and a question she already knew the answer to."
        if rr_upto > 2:
            "There would have been a meeting that ran perfectly, and a walk home where she answered me before I asked."
        if rr_upto > 3:
            "There would have been notes in a drawer, in her handwriting, from a week I don't remember."
        if rr_upto > 4:
            "There would have been a poem that looked like an agenda, with one line that didn't."
        if rr_upto > 5:
            "There would have been a tally she showed me on purpose, and a smile that arrived half a second late."
    "I didn't live any of it. I only know the shape. The week we're in is this one."
    return

label route_chapter(rc_girl, rc_num):
    if rc_girl not in ["sayori", "natsuki", "yuri", "monika"]:
        return
    $ lbl = "%s_ch%d" % (rc_girl, rc_num)
    if renpy.has_label(lbl):
        call expression lbl
    elif rc_girl not in legacy_played:
        $ legacy_played.append(rc_girl)
        call expression "act2_" + rc_girl
    return

label switch_fade:
    python:
        for g in left_girls:
            if left_state.get(g) == "abrupt" and g not in faded_abrupt:
                faded_abrupt.append(g)
                if attention.get(g, 0) > 0:
                    attention[g] -= 1
    return

# ---------------------------------------------------------------
# The offer. Call this at the end of an event scene in which `girl` pulls at the MC.
# Nothing happens if the player has not built enough with the current girl or the
# new one, so the event just stays a pointed moment.
# ---------------------------------------------------------------
label switch_offer(girl):
    if not can_switch_to(girl):
        return
    $ new_name = girl.capitalize()
    $ old_name = route.capitalize()
    $ afr_share_kind = afr_shared_ready(girl)
    "It would be easy to go to [new_name] now. It would also be easy to stay. I'm not sure there's a way to do both."
    if afr_share_kind == "same":
        "Both of them are still close enough that picking one would be a lie I could hear myself tell."
    elif afr_share_kind == "chair":
        "The girl I left is still in the day. Switching will not put the chair back."
    elif afr_share_kind == "room":
        "This would be another time I changed the story. The room has not got smaller to make it easier."
    menu:
        "Stay with [old_name].":
            "I stay where I am. I tell myself it's a choice and not a habit."
            $ attend(route, 1)
        "Go to [new_name].":
            "I take a step toward her, and I feel something behind me notice."
            $ switch_pending = girl
        "Don't choose. End this week with both of them." if afr_share_kind == "same":
            $ afr_shared_with = girl
            call ending_shared_same
            $ afr_ended = True
        "Stop. She is still part of this." if afr_share_kind == "chair":
            $ afr_shared_with = girl
            call ending_shared_chair
            $ afr_ended = True
        "Don't switch. Let the room stay full." if afr_share_kind == "room":
            $ afr_shared_with = girl
            call ending_shared_room
            $ afr_ended = True
    return

label switch_execute(new):
    $ ensure_route_state()
    $ old = route
    call afr_meter_flash(0.7)
    "For a moment the numbers in the corner of everything rearrange themselves, like furniture being moved in the next room."
    call expression "leave_" + old
    $ left_girls.append(old)
    $ switches.append((old, new, act2_ch))
    $ route = new
    $ afr_route_box = new
    $ attend(new, 2)
    call expression "bridge_" + new
    call jealousy_spike(new, old, "switch%d" % len(switches))
    return

# ---------------------------------------------------------------
# Leaving a girl: her reaction comes first. How you leave decides whether it holds or fades.
# ---------------------------------------------------------------
label leave_sayori:
    scene bg club_day
    with wipeleft_scene
    play music t6
    show sayori 1a zorder 2 at t11
    "Sayori is sitting where I left her, with the pink notebook open and her pen resting on a line she hasn't finished. She isn't writing. She's looking at the pen."
    "When she notices me, her face moves in the usual order. First the smile, then the eyes catching up."
    s 4a "Oh! You're back. I saved your seat."
    "I haven't said anything yet. I can feel how much I haven't said, as a sort of pressure behind my teeth."
    mc "Sayori... I need to tell you something."
    s 1k "Okay."
    "She puts the pen down very precisely, parallel to the edge of the page."
    mc "I think I'm going to spend more time with someone else. Not forever. I just... can't keep doing this the way we've been."
    "There's no sound. A clock somewhere ticks four times, and then a fifth, which is late."
    s 1g "Who?"
    "I tell her. She nods slowly, like someone being told the name of a stop on a train they've already boarded."
    if attention["sayori"] >= leave_min + 4:
        s 1h "I thought it might be. I counted. I wasn't going to say anything, but I'd been counting."
        s 1x "You're allowed. I want to say that first. You're allowed to want it."
        "Her voice is perfectly steady. Her hands aren't. She tucks them under her thighs, and I can see her knuckles through her cardigan."
        s 1g "I've got rules for this, you know. I wrote them for rainy days. Number one is no big decisions."
        mc "It's not raining."
        s 1k "It's always sort of raining."
    else:
        s 1k "Oh. Okay. That makes sense, doesn't it? You've got lots of people."
        s 1a "It's fine. I'm good at sharing. It's one of the things I'm best at."
        "She says it lightly, and it sounds as if she's said it to herself in a mirror."
    menu:
        "Tell her gently that she matters to you.":
            mc "You matter to me. That isn't going to stop. I'm just not able to be everywhere."
            $ left_state["sayori"] = "gentle"
            s 1k "That's a good thing to say. I'll keep it somewhere."
            "She opens the notebook and writes something small at the bottom of a page. She turns it so I can't read it."
        "Say you'll still be her friend.":
            mc "We'll still be friends. That doesn't change."
            $ left_state["sayori"] = "gentle"
            s 4a "Friends. Yes! The best kind."
            "The smile sits in her face like a candle in a draught, bright, and leaning."
        "Leave quickly, before it gets harder.":
            mc "I have to go. I'm sorry."
            $ left_state["sayori"] = "abrupt"
            $ neglect["sayori"] += 2
            s 1d "Oh. Okay. Right now?"
            "I'm already at the door. When I look back, she's still smiling, but it hasn't moved at all, and her pen has rolled off the page."
    hide sayori
    return

label leave_natsuki:
    scene bg club_day
    with wipeleft_scene
    play music t8
    show natsuki 1c zorder 2 at t11
    "Natsuki is at the back of the room, wrapping a cupcake in cling film with enormous, furious precision. She doesn't look up when I come over, which is how I know she knows."
    n 1c "If you're here to say something, say it fast. I'm busy."
    mc "I'm... going to be spending more time with someone else. I wanted you to hear it from me."
    "The cling film stops halfway over the cupcake, and holds there, tight across its face."
    n 5s "Right."
    n 1c "Right. Like I'm surprised. Like I even asked."
    if attention["natsuki"] >= leave_min + 4:
        "Her voice cracks on 'asked,' just slightly, and she coughs it into a sound that's supposed to be a laugh."
        n 1g "You've been eating my cupcakes for weeks. You said they were the best ones you'd had. Was that a thing you say?"
        mc "It was true. It's still true."
        n 4b "Then why are you doing this?"
        "I don't have a good answer. I've got a handful of true ones and none of them is large enough."
    else:
        n 4b "It's fine. It's not like you owe me anything. I make cupcakes. People eat them. That's the deal."
        "She presses the film down so hard that the frosting squashes."
    menu:
        "Tell her honestly that it isn't about her.":
            mc "It's not about you. You haven't done anything wrong. I just don't want to do this halfway."
            $ left_state["natsuki"] = "gentle"
            n 1g "...Halfway. Yeah. Whatever."
            n 5s "That's... a better reason than I thought you'd have."
            "She turns away and straightens a row of paper cups that was already straight."
        "Tell her you'll still want her cupcakes.":
            mc "I'd still like to taste whatever you're working on."
            $ left_state["natsuki"] = "gentle"
            n 4w "Don't. Don't say stuff to make it easier."
            n 1l "But... fine. You can have the weird ones. Obviously."
        "Leave without arguing.":
            mc "Okay. I'll go."
            $ left_state["natsuki"] = "abrupt"
            $ neglect["natsuki"] += 2
            n 5s "Yeah. Go. See if I care."
            "She doesn't say it loudly. I hear it all the way to the door. When I glance back, the wrapped cupcake is in the bin, the cling film still on."
    hide natsuki
    return

label leave_yuri:
    scene bg club_day
    with wipeleft_scene
    play music t6
    show yuri 1a zorder 2 at t11
    "Yuri is in the window seat with her book open on her knee, but she's looking at the glass instead of the page. Her reflection looks back, a pale outline against the afternoon."
    "I stand near her for a while, so as not to make her jump. She notices anyway, and flinches anyway, and puts a hand to her collar as if apologising for it."
    y 2a "Oh. Hello. I didn't hear... sorry. I was somewhere else."
    mc "Can I sit?"
    y 1u "Of course. If you want."
    "I tell her. It takes a long time, and a lot of false starts, and she listens to every one of them with her eyes on the floor."
    y 3a "I see."
    "That's all she says, at first. Her fingers have found the corner of a page, and she's folding it, flat, and unfolding it, and folding it."
    if attention["yuri"] >= leave_min + 4:
        y 1u "I did wonder. I've been practising not wondering. I thought if I didn't look, it couldn't..."
        y 2a "Sorry. That isn't fair to say. You've been kind. You've been so kind. It's easier when people are unkind, then you know where to put it."
        "She is crying, without sound, in the way that some people do when they've taught themselves not to be heard."
    else:
        y 1u "It's alright. I think I understood. People tend to move toward whoever's easier to talk to."
        y 2a "I'm not. Easy, I mean. I know that."
        "She says it plainly, as if reading a label off a jar."
    menu:
        "Tell her she isn't difficult.":
            mc "You aren't hard to talk to. You're just worth waiting for. And I'm still going to wait, in my own way."
            $ left_state["yuri"] = "gentle"
            y 1u "...Thank you. That was a very careful thing to say."
            y 3a "I'll keep the margins open, in case you want to write something."
        "Offer to borrow her book anyway.":
            mc "Can I still borrow the book? The one you were on the last page of?"
            $ left_state["yuri"] = "gentle"
            y 2a "You... want to? Still?"
            y 1u "I'd like that. It's, um. It's got a very sad ending. I'll mark my favourite page."
        "Say goodbye and go.":
            mc "I'm sorry. I'll see you around."
            $ left_state["yuri"] = "abrupt"
            $ neglect["yuri"] += 2
            y 1u "Yes. Of course."
            "She turns her face to the window, and the reflection does it a fraction later. I leave quickly. I don't look back, because I'm afraid of what's reflected."
    hide yuri
    return

label leave_monika:
    scene bg club_day
    with wipeleft_scene
    play music t9
    show monika 1a zorder 2 at t11
    "Monika is alone at the whiteboard when I find her, with her back to me and a marker in her hand, capped. She's looking at the board, which is wiped clean, and I get the feeling she's been looking at it for some time."
    m 1a "Oh, hello. I thought you'd be along. I had a feeling."
    "She turns, and her smile is exactly as polished as ever. It's the smile of someone who has practised it in a lot of rooms."
    mc "Monika, I need to tell you something."
    m 2b "Is it that you're going to spend your time with someone else?"
    "I stare at her. She laughs, gently, like a person who's guessed a riddle."
    m 1k "I'm sorry. You've got a very readable face. I try not to use it, but sometimes it just... shows up."
    if attention["monika"] >= leave_min + 4:
        "Then, quietly, with the smile still in place, she says something I'm not sure she meant me to hear."
        m 2a "It's all right. I knew the arithmetic. I just hoped, this time, that I'd got it wrong."
        "She turns the marker over in her fingers. Her hands have gone very still, as if she's trying to stop them from doing something."
        m 1d "I won't be unkind about it. I want you to know that. Whatever else happens. I won't be unkind."
    else:
        m 1b "Good for you. You should follow what feels right."
        "It's very good. It's a very good thing to say, and it comes out a quarter-second early."
    menu:
        "Tell her it isn't a rejection.":
            mc "I'm not rejecting you. I just can't give everyone everything, and I can't pretend I can."
            $ left_state["monika"] = "gentle"
            m 1c "No. That's... fair. That's honest."
            m 1k "I'd forgotten what that sounded like."
        "Thank her for looking after everyone.":
            mc "Thank you. For all of it. For keeping the club together."
            $ left_state["monika"] = "gentle"
            m 2a "That's the nicest thing anyone's said to me in a long time. I'm going to be very professional about it."
            "She laughs. It sounds real, and it costs her something."
        "Say nothing and leave.":
            $ left_state["monika"] = "abrupt"
            $ neglect["monika"] += 2
            "I nod, and I go, because I don't know what else is allowed. Behind me, the marker uncaps with a small click."
            "When I glance back from the door, she's writing something on the board. Four names, in a column. She draws a line through one."
    hide monika
    return

# ---------------------------------------------------------------
# Arriving: a short catch-up so the new girl's matching chapter makes sense.
# ---------------------------------------------------------------
label bridge_sayori:
    scene bg residential_day
    with wipeleft_scene
    play music t2
    $ old = left_girls[-1]
    show sayori 1a zorder 2 at t11
    "Sayori is on the corner, which is where she always is. She's holding two thermoses, and she looks like she's been told something and doesn't believe it yet."
    s 4a "Hi! I didn't know if you'd... I mean, hi."
    "She hasn't asked where I've been. She's just looking at me, brighter than before, with her chin up a little, like someone who's decided to be brave on purpose."
    if old == "natsuki":
        s 1x "I heard Natsuki was a bit loud this week. Was she? It's okay, you don't have to say."
    elif old == "yuri":
        s 1x "Yuri's very quiet today. She had a look. You know the one. I didn't say anything."
    else:
        s 1x "Monika said you might have a lot on. She said to be easy on you. So I'm being easy."
    s 1k "Anyway. Strawberries are nearly gone, so we should hurry."
    "I don't know what she knows. I don't know how much she's added up. But she falls into step beside me, and her shoulder knocks mine, and neither of us moves away."
    hide sayori
    return

label bridge_natsuki:
    scene bg club_day
    with wipeleft_scene
    play music t8
    $ old = left_girls[-1]
    "The club room smells of sugar and burnt toast. Natsuki is at the kitchen counter in the corner, not looking at me, with flour on her sleeves and a very pointed expression."
    show natsuki 1c zorder 2 at t11
    n 1c "Oh. You came."
    n 4b "I'm not saying it's good that you did. I'm just saying you came. It's a fact."
    "She slides a tray along the counter, toward me, without a word. The cupcakes on it are lopsided and strange, each with a different face."
    if old == "sayori":
        n 5s "Sayori's been humming all afternoon. She's doing that thing where she's fine. It's really annoying."
    elif old == "yuri":
        n 5s "Yuri hasn't touched her tea in an hour. I'm not saying that's related. I'm just noticing."
    else:
        n 5s "Monika's been very cheerful. I don't trust it. Don't ask me why."
    n 1g "Don't look at me like that. Just. Taste one. You can tell me which one's bad."
    "They're all good. That's the problem. I stand there, holding a cupcake with a surprised little face on it, and she watches me chew with her arms folded very tightly, as if she's afraid they'll come undone."
    hide natsuki
    return

label bridge_yuri:
    scene bg club_day
    with wipeleft_scene
    play music t6
    $ old = left_girls[-1]
    "The window seat is empty, which is odd, until I see the book on the sill. Someone has left it open and facing the door, with a bookmark standing up in the middle like a flag."
    show yuri 1a zorder 2 at t11
    "Yuri is behind the bookshelf, pretending to look for something. She's been there a while, I think. Her tea has gone cold in her hand."
    y 2a "Oh! Sorry. I wasn't... I was just looking for a thing."
    y 1u "I didn't think you'd come over. I'm glad. I mean, it's fine either way."
    if old == "sayori":
        y 3a "Sayori's very kind to everyone. I hope she's all right. I don't know how to ask."
    elif old == "natsuki":
        y 3a "Natsuki was quite upset, I think. She doesn't show it, but she tidied the same shelf four times."
    else:
        y 3a "Monika was writing on the board when I came in. She rubbed it out as soon as I looked."
    "She lifts the book and holds it out to me, with both hands, like something fragile."
    y 1u "I marked a page. In case you wanted somewhere to start."
    "I take it. The bookmark has a thin line of faded writing along its edge that I can't read, and I don't ask."
    hide yuri
    return

label bridge_monika:
    scene bg club_day
    with wipeleft_scene
    play music t9
    $ old = left_girls[-1]
    "The room is nearly empty. Everyone's drifted off into corners, as if the afternoon had cleared a space. Monika is at the front, tidying the same pile of papers into a slightly different pile."
    show monika 1a zorder 2 at t11
    m 1b "You found me. I hoped you might."
    "She smiles, and for once I can see how much work it is. It sits on her face like something carried a very long way."
    if old == "sayori":
        m 2a "I saw Sayori leave. She walked carefully, like the floor might be wet. I want to be better at that, for her."
    elif old == "natsuki":
        m 2a "Natsuki took the long way out. She does that when she's trying not to be seen. She does it very visibly."
    else:
        m 2a "Yuri left her tea. She never leaves her tea. I put a lid on it."
    m 1c "Would you sit? There's a free chair. It's been free for a while."
    "I sit. The chair is warm, as if someone's only just got up from it, or as if it's been waiting with great patience."
    m 1k "Thank you. I know that wasn't easy. For anyone."
    hide monika
    return

# ---------------------------------------------------------------
# The rare mixed ending: you kept two girls' hearts high and never quite chose.
# ---------------------------------------------------------------
label ending_mixed:
    scene black
    with dissolve_scene_full
    play music t9
    "Act 3: Fracture"
    scene bg club_day
    with dissolve_scene_full
    "Festival morning. The room is decorated, and the room is full. Every girl is here, and every girl has a chair, and every chair is turned a little toward me."
    "I didn't pick, and I kept not picking. I've been so careful about it that I'm not sure whether it was kindness or fear."
    "It's quiet. It's the particular quiet of five people who've all noticed the same thing and are waiting for someone else to say it."
    show sayori 1k zorder 2 at t41
    show natsuki 1g zorder 2 at t42
    show yuri 3a zorder 2 at t43
    show monika 1d zorder 2 at t44
    "Nobody is angry. That's the worst part. They're all being so kind about it."
    s 1k "You're allowed to be tired. We know you are."
    n 5s "You can't hold it all. We could see you trying."
    y 3a "I wish you'd told us it was so heavy."
    m 1d "It's my fault, too. I set the rules. I thought if the numbers were fair, nobody would have to be left."
    "Every one of them has their hands folded, and every one of them is holding on to something small, a pen, a plate, a bookmark, a marker."
    "I open my mouth to speak, and a line of text appears in the air, in my own handwriting: Say it to all of them. Say you can't. Say you won't."
    "I can read it from here, and so can they."
    mc "I don't know how to choose. I'm sorry. I don't think I'm made to."
    "A small laugh moves through the room. Not cruel. Just tired and kind."
    s 4a "That's the first honest thing you've said all week."
    "The light shifts, and the room dims by one level, like a theatre. The chairs stay where they are. The girls, one at a time, stand."
    "They go to the door, not together, not apart. Monika is last. She looks back for a second, and I see her mouth the number of the day. She mouths it twice."
    "It's Tuesday. It was Tuesday before, and it's Tuesday again, and I'm sitting in the middle of five chairs with nobody left to pull one out for."
    call residual
    call afr_end("Half and Half")
    return

# ---------------------------------------------------------------
# Monika's pull. Random chapter (3 to 8) and random style each playthrough.
# It only plays on the three routes that are not hers, and only when the usual gates are met.
# If the gates are not met at the chosen chapter, it is tried again after the next chapter.
# ---------------------------------------------------------------
label monika_pull_check:
    if route == "monika" or monika_pull_done:
        return
    if act2_ch < monika_pull_ch:
        return
    if not can_switch_to("monika"):
        return
    $ monika_pull_done = True
    call expression "monika_pull_" + monika_pull_style
    call switch_offer("monika")
    return

label monika_pull_schedule:
    $ cur_name = route.capitalize()
    scene bg corridor
    with wipeleft_scene
    play music t8
    "There's a new sheet on the corkboard. It isn't the big colourful one from before. It's small, in pencil, and it only has my name on it."
    "The boxes are different. Fewer of them. Wider. Every one of them has been left a little blank, and in the corner, in her small neat handwriting: 'Flexible. Ask me.'"
    show monika 1a zorder 2 at t11
    m 1a "I hope you don't mind. I moved a few things so you'd have more room. I thought you looked tired."
    "She says it so kindly that I can't find anything to push against. It's a gift. It's also, I notice, a gift that happens to remove [cur_name]'s Thursday."
    m 1b "You don't have to use it. It's just there. Like a door that's been left on the latch."
    hide monika
    return

label monika_pull_note:
    $ cur_name = route.capitalize()
    scene bg residential_day
    with wipeleft_scene
    play music t8
    "There's a green sticky note on my front door. It's the same green as the ones at the club, and it's stuck dead centre, at exactly my eye level."
    "'You looked like you could use a quiet evening. No agenda. If you'd like company, I'll be at the usual bench by six. If not, I understand completely. M.'"
    "I stand there, with the note on my finger. It's very polite. It's so polite that it's hard to see where the weight is."
    show monika 1a zorder 2 at t11
    m 1a "Oh! I wasn't expecting you to find it so fast. I was just passing."
    "She's holding a paper bag from the bakery. It's got two pastries in it. She doesn't try to explain the second one."
    "I think of [cur_name], and the plans we had. I think of the bench."
    hide monika
    return

label monika_pull_errand:
    $ cur_name = route.capitalize()
    scene bg club_day
    with wipeleft_scene
    play music t8
    show monika 1a zorder 2 at t11
    m 1a "Oh good, you're here. Would you mind carrying something for me? It's only a box. It looks heavier than it is."
    "It's heavier than it looks. We carry it down three flights, and across the courtyard, and along a path I've never used. She talks the whole way, easily, about nothing. About a teacher who hums. About a cat. I realise, halfway, that I'm laughing."
    m 1b "Thank you. That was exactly what I needed."
    "I put the box down. It isn't anywhere in particular. There's nothing to deliver. She looks at the box, and then at me, and does me the courtesy of looking a bit embarrassed."
    m 1c "Fine. I just wanted an hour. I know it's not the done thing. I know you're in the middle of something with [cur_name]."
    hide monika
    return
