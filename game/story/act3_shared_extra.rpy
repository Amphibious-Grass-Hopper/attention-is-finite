# Act 3, shared scene pieces for the Natsuki, Yuri and Sayori routes. Each one reads who is present, who has left,
# who is neglected, and which girl poems were heard. The route girl is always passed as `host` and is never shown here.

default x_cold = ""
default lg_times = 0
default nl_looks = 0
default x_rival_g = ""
default x_rival_pick = ""

# ---------------------------------------------------------------
# One girl's lunch beat. Used by each route's own lunch scene.
# ---------------------------------------------------------------
label afr_lunch_girl(g):
    $ lg_hp = afr_heard(g)
    if lg_hp:
        $ lg_title = lg_hp["title"]
        $ lg_line = lg_hp["q2"]
    if g == "sayori":
        show sayori 1a zorder 2 at t11
        "Sayori arrives with a lunchbox the size of a briefcase, and sits so near the edge that she's half off the seat."
        if neglect["sayori"] >= 3:
            s 1l "Hi. I brought sandwiches. I made too many. I always do. I thought, if I made enough, then it wouldn't matter whether anyone wanted one."
            s 1k "Is there a place on the plan with my name on it? It's fine if there isn't. I'd just like to know which way to stand."
            "She's smiling. It's a very good smile, bright all the way across, and it doesn't reach the part of her that's asking."
            menu:
                "\"There's a place. It's the biggest one.\"":
                    mc "There's a place. It's the biggest one. I'm sorry I didn't say."
                    $ attend("sayori", 2)
                    s 1a "Oh. Okay. Good. That's... yeah. Good."
                    "She hands me a sandwich without looking, which I think means I got it right. It's cheese. It's the best sandwich I've ever eaten."
                "Hand her a cup, and sit closer.":
                    $ attend("sayori", 1)
                    "I put the cup in her hand and shift along until our shoulders touch. She goes very still, and then she leans, an inch at a time, until she's resting on me. She doesn't mention it. Neither do I."
        else:
            s 1a "I brought a sandwich for everyone. Don't look at the filling. It's a mystery filling. That's a nice way of saying I wasn't paying attention."
            if lg_hp:
                s 1k "I keep thinking about my poem. '[lg_title]'. The line, '[lg_line]'. I thought it was a funny little thing when I wrote it. Now I keep wondering if someone read it properly."
                "She glances at me and away, quickly, the way you do when you've put something on a shelf and aren't sure you'd like it picked up."
            else:
                s 1k "I'm writing something for tomorrow. It isn't done. It might not be done by tomorrow. I think that's okay."
        hide sayori
    elif g == "natsuki":
        show natsuki 1c zorder 2 at t11
        "Natsuki arrives with her arms round a bento box, and plants herself at the far end, like someone sent to the naughty step who plans to enjoy it."
        if neglect["natsuki"] >= 3:
            n 1g "Oh. It's you. You're here. I wasn't saving a space. It's just that that seat's always empty."
            n 1c "...I made too many onigiri, okay? That's all. Don't make it a thing."
            "She pushes one across with her fingertip, like she's passing a note in class. She doesn't look at me, and her ears have gone red."
            menu:
                "\"Thanks. I've missed your cooking.\"":
                    mc "Thanks. I've missed your cooking. Properly."
                    $ attend("natsuki", 2)
                    n 5s "...Don't say 'missed'. It sounds like I've been counting."
                    n 1l "I haven't. It hasn't even been that long."
                "Eat it in one go, and say it's good.":
                    $ attend("natsuki", 1)
                    n 4w "It's NOT that good. I used the wrong rice. Stop eating it like that, you'll choke."
                    "She's trying so hard to frown. The corners of her mouth won't hold it."
        else:
            n 1c "Right. A picnic. I came because there's food. Obviously. It's the only reason."
            if lg_hp:
                n 1g "...Did you read the thing I wrote? '[lg_title]'? Don't answer. Actually, do. Was the end rubbish? The bit that goes, '[lg_line]'? I keep thinking it sounds like I'm trying too hard."
                "She's asked it very casually, with her eyes on her rice. Her whole hand is clenched round her chopsticks."
            else:
                n 1g "I'm doing a poem tomorrow. It's about a cupcake. Don't make a face. It's about a cupcake, and it's actually about something else, and I'm not telling you what."
        hide natsuki
    elif g == "yuri":
        show yuri 1a zorder 2 at t11
        "Yuri comes last, with a book and a flask, and sits on the very end, one hand on the cover as though the book might wander off if she lets go."
        if neglect["yuri"] >= 3:
            y 1u "Hi. Um. I saved the end. I thought you'd want the middle. You usually sit in the middle, with everyone."
            y 1a "It's okay if you want to stay there. I'll just be over here. I'm very good at the end of benches."
            "She says it like a joke she's practised. It lands in me like a small, clean stone."
            menu:
                "Move down to the end, and sit with her.":
                    $ attend("yuri", 2)
                    "I take my sandwich and my cup and move down to the end. She stares at me. Then, very slowly, she moves her book to her knee and makes a space for my elbow."
                    y 1a "Thank you. I didn't think you'd... Thank you."
                "Say the middle's too crowded anyway.":
                    mc "It's too crowded in the middle. I'd rather be down here."
                    $ attend("yuri", 1)
                    y 1u "That isn't true, but it's very kind."
        else:
            y 1a "Hello. I brought tea. It's jasmine. I didn't know if anyone would want any, so I made a lot, and now I'm worried it looks like I've made an enormous amount of tea."
            if lg_hp:
                y 1u "I reread '[lg_title]' last night. The line, '[lg_line]'. It's darker than I remembered. And I like it more. Which is... maybe a bit worrying."
            else:
                y 2a "I'm bringing something tomorrow. It's pretty short. Short things are harder than they look."
        hide yuri
    else:
        show monika 1a zorder 2 at t11
        "Monika is already there when I arrive, with the plan for the day on a clipboard on her knee, and a flask of tea she's pouring into paper cups so evenly that every one has the same line of steam."
        if neglect["monika"] >= 3:
            m 1b "Please sit. I'd like to say that I'm not keeping a list. I'm keeping a very short list. It says: has he eaten, has he slept, has he looked at me."
            m 1c "I tick the first two. I leave the third blank. It's only a box. It's just that it's a very quiet one."
            "She says it with a perfect smile. I realise I can hear every second of the effort in it."
            menu:
                "\"I looked. I've been looking all week.\"":
                    mc "I've been looking all week. I didn't know how to say it."
                    $ attend("monika", 2)
                    m 1a "...Thank you. That's the most generous lie anyone's ever told me. I'll treat it as true."
                    "She puts a tick in the box. She does it so carefully that I know she's going to keep the page."
                "Put the clipboard down, and pour her a cup.":
                    $ attend("monika", 1)
                    "I take the clipboard from her knee, and set it face down on the bench, and put the flask in her hand. She stares at the clipboard as if I'd taken off her glasses."
                    m 1c "Oh. I'd forgotten I could put that down."
        else:
            m 1b "It's only lunch. There'll be no minutes. I said that last time, and I took minutes, and nobody found out."
            if lg_hp:
                $ lg_times = renpy.random.randint(5, 12)
                m 1a "I've been rereading '[lg_title]'. Yours, I mean, if I can call it yours. The line, '[lg_line]'. I told myself I'd read it once. It's been [lg_times] times. Don't tell anyone I counted."
            else:
                m 1a "Tomorrow will be fine. It will. I've planned it so well that it can't... well. It can go wrong. It just won't. Probably."
        hide monika
    return

# ---------------------------------------------------------------
# A girl you left, passing in the corridor. Any girl except the host.
# ---------------------------------------------------------------
label afr_left_passing(host):
    $ lp_pool = [g for g in left_girls if g != host]
    if not lp_pool:
        return
    $ lp_g = lp_pool[0]
    $ lp_n = afr_gname[lp_g]
    scene bg corridor
    with dissolve_scene_full
    play music t9
    "I'm between lessons, with a stack of programmes, when I see [lp_n] at the far end of the corridor. She's alone. There are other people around her. She's still, somehow, the only person in the corridor who isn't moving."
    if lp_g == "sayori":
        show sayori 1g zorder 2 at t11
        "She sees me, and the old wave starts, and she puts it down halfway. Her hand ends up at her side as if she never meant to lift it."
        s 1g "Don't stop. I'm not standing here for you. Your class got out late. I wasn't counting. I just know when it gets out."
        s 1x "And I didn't save you anything. So don't look at the windowsill."
        "There's a biscuit in a napkin on the windowsill, the end of the tin, the one she always keeps back. She sees me see it. She goes before I can say so, and she doesn't look at anyone else on the way."
    elif lp_g == "natsuki":
        show natsuki 1c zorder 2 at t11
        "She sees me, and the flat look she uses on everyone else stays on. It stays on a second too long, like she's holding it there with both hands."
        n 1c "What. I'm walking. You're in the way."
        n 4w "I know you had maths. I know you sit third from the window. Don't ask me how. I'm not your anything."
        "She shoves past. Something papery hits my bag as she goes. I don't look until she's round the corner. It's a cupcake, the one with the extra strawberry, wrapped so carefully the paper hasn't creased."
    elif lp_g == "yuri":
        show yuri 1a zorder 2 at t11
        "She sees me and steps back, the small sharp retreat, and this time she doesn't come forward again."
        y 1a "I don't have anything to say to you."
        y 2v "I know the page you stopped on. I wasn't looking for it. The book fell open there. It has fallen open there every day this week."
        "She goes with the book held tight. Later, when I open mine, there's a slip in her handwriting marking that same page. I never gave her the book."
    else:
        show monika 1c zorder 2 at t11
        "She sees me, and the smile doesn't arrive at all. She keeps walking until she's level with me, and she slows about as much as a person does when they don't mean to stop."
        m 1c "You're between lessons. I don't need you. The programmes are already counted."
        m 2b "Your name is on tomorrow's spare list. Not because I put it there for you. The list was short. Don't read the pencil in the margin. That's for me."
        "She goes with her back straight. I look anyway. In the margin, in pencil so small I have to tilt the page: the first line of the poem I wrote on Tuesday, copied out, crossed through, and copied out again underneath."
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    stop music fadeout 2.0
    return

# A girl you left is still in the club. Cold to the others, and cold to you.
# The cold is the act. Under it she is more fixed on you than she was when
# you were hers, and she hates being caught at it.
# heat "worse" is the festival day: the same act, and it is failing.
label afr_left_cling(host, heat="warm"):
    $ lc_pool = [g for g in left_girls if g != host]
    if not lc_pool:
        return
    $ lc_g = lc_pool[-1]
    $ lc_n = afr_gname[lc_g]
    $ lc_h = afr_gname[host]
    "[lc_n] is still here. She hasn't looked at [lc_h] once. She hasn't looked at me either, which would mean more if she hadn't already been facing the door I came in by."
    if lc_g == "sayori":
        show sayori 1h zorder 2 at t22
        s 1h "[lc_h]. Get out of his light. You don't live there. Nobody does. Least of all me, so don't start."
    elif lc_g == "natsuki":
        show natsuki 4w zorder 2 at t22
        n 4w "Off him. You've had the week. I don't want him. I want you to stop standing there like he's yours."
    elif lc_g == "yuri":
        show yuri 2v zorder 2 at t22
        y 2v "Step back from him. You've had hours. I am not asking for the hours. I am telling you to move."
    else:
        show monika 2b zorder 2 at t22
        m 2b "You've put him in every box. Take one out. I don't want the box. I want it empty."
    if host == "sayori":
        show sayori 1g zorder 2 at t21
        s 1g "You can talk to him. You don't have to go through me to do it."
    elif host == "natsuki":
        show natsuki 1c zorder 2 at t21
        n 1c "He's not a tray of cakes. Stop grabbing."
    elif host == "yuri":
        show yuri 1u zorder 2 at t21
        y 1u "I didn't mean to stand so close. I'm not sorry he came over."
    else:
        show monika 1c zorder 2 at t21
        m 1c "He's allowed to be in more than one place. I won't apologise for the afternoon."
    if lc_g == "sayori":
        show sayori 1g zorder 2 at t22
        s 1g "I'm not sharing him out, and I'm not keeping him. I just don't want your hands on him. Don't make that into a feeling. It isn't one."
    elif lc_g == "natsuki":
        show natsuki 1g zorder 2 at t22
        n 1g "I'm not being nice about it and I'm not being soft about it. Leave him alone. That's the whole sentence. Don't add one."
    elif lc_g == "yuri":
        show yuri 1u zorder 2 at t22
        y 1u "I am angry with her. I am angry with you as well. Do not decide that the second one is smaller."
    else:
        show monika 1c zorder 2 at t22
        m 1c "This is not affection. This is a correction. Stop writing him into your afternoon."
    if host == "sayori":
        hide sayori
    elif host == "natsuki":
        hide natsuki
    elif host == "yuri":
        hide yuri
    else:
        hide monika
    if lc_g == "sayori":
        show sayori 1x zorder 2 at t11
        s 1x "Don't. Don't do the face. I'm not waiting on you. I got here first. The window seat had a bag on it because I put a bag on it. Not yours. Don't sit in it."
        "The bag on the window seat is mine. She put it there before I arrived. She won't look at it now."
        if heat == "worse":
            s 1h "I know how many times you looked at her today. I wasn't counting. The number is eleven. Stop looking at me like I counted."
    elif lc_g == "natsuki":
        show natsuki 1c zorder 2 at t11
        n 1c "I didn't save you one. If there's a cupcake on that chair, I ran out of plates. Eat it or don't. I don't care which."
        "It's the one with the extra strawberry. She only does that for a person she's decided matters, and she knows I know, and her ears have gone red."
        if heat == "worse":
            n 4w "I make yours first. Every morning. Even the mornings I tell myself I'm finished. It's not for you. The first one comes out wrong if I don't. Shut up."
    elif lc_g == "yuri":
        show yuri 1a zorder 2 at t11
        y 1a "I have nothing to say to you. Stand where you like. I am not watching where you stand."
        "She is standing so that the line of the door, the line of my shoulder and the line of her book are the same line. She has done the geometry on purpose. She will not admit the geometry."
        if heat == "worse":
            y 2v "I know the page you stopped on. I have known it for nine days. I turn to it when the room is empty. Then I am angry. Then I turn to it again. Do not be kind about that."
    else:
        show monika 1c zorder 2 at t11
        m 1c "You're late. Sit. I don't need a conversation. I need the chair filled, and not by her."
        "The agenda in front of me has one line in pencil that isn't on anyone else's. It's the title of the poem I wrote on Tuesday."
        if heat == "worse":
            m 2b "I've moved your name four times so it never sits next to hers. I call it pacing. I have stopped believing that. I have not stopped moving it. Don't thank me. It isn't for you."
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return

# ---------------------------------------------------------------
# Whoever you have paid least attention to, seen from her side. phase is "eve" or "festival".
# ---------------------------------------------------------------
label afr_persp_other(host, phase):
    $ po_pool = [g for g in girls if g != host and g not in left_girls]
    if not po_pool:
        return
    $ po_who = afr_most_neglected_except(host)
    if po_who not in po_pool:
        $ po_who = renpy.random.choice(po_pool)
    call persp_in(po_who)
    scene bg club_festival
    with Dissolve(0.5)
    play music t9
    if po_who == "sayori":
        if phase == "eve":
            "I'm in the doorway with the tape, and nobody's noticed. That's all right. I'm good at doorways."
            "They're all at the board with their backs to me. I count the people in the room. I always do. There are three, and a space where a fourth ought to be, and I know whose shape that is."
            "I've been so good. I've smiled at the right moments. I've brought the right biscuit. And it turns out that being good at something doesn't mean anyone's looking at you while you do it."
            "I take a marker and, in the very bottom corner of the board, in the colour nobody uses, I draw a tiny box. I write my name in it. It's the only box I've ever put on a board for myself, and I put it in a corner, in case it's too much."
        else:
            "The hall's loud, and I'm holding a tray, and I'm trying to smile at all the right moments. I've done it so many times that my face does it without me. It's a funny thing. It means I'm free to look at what's actually happening."
            "He's on the far side of the room, with somebody else, and the look on his face is the one he never gives me. It's not that he doesn't like me. He does. I know he does. It's that with me, he's easy. With her, he's careful. And I've started to wonder which of those a person would rather be."
            "I give a woman a biscuit, and she tells me it's lovely, and I say thank you. I think: I'm going to be fine. It's what I say. It's become something like a prayer. I say it in the voice that I've always had ready, the one that sounds the way a window looks from the outside."
    elif po_who == "natsuki":
        if phase == "eve":
            "I'm outside the door with a tray of cupcakes, glaring at a poster so nobody asks why I'm not going in."
            "They're laughing in there. I can hear it through the wood. He's got a laugh I like. It's not the one he does in front of people. It's the one where he's forgotten to be careful."
            "I should be angrier. I've been practising it all week, in the mirror, with a spoon. But then I think of my mum with her suitcase, saying she'd be back. And I think, if she'd stayed in a doorway like this one, and just listened, would she have heard something that made her stay?"
            "I leave the best cupcake on the end of the table. I don't say it's for him. If I say it's for him, he'll say thank you in that careful way, and I'll want to hit something."
        else:
            $ nl_looks = renpy.random.randint(3, 7)
            "I've been counting the number of times he's looked at me today. It's [nl_looks]. I know it's pathetic. I do it anyway. It's the same part of me that counts the stairs in my house, so I know which ones creak."
            "He's with her now, by the poetry wall. She's got the kind of face that makes people say 'oh' when she walks into a room. I don't have that face. I have a face that makes people say 'what?' and I've always been fine with that, until the last week."
            "I'll go and stand next to him. It's not about her. It's about the fact that if I don't, I'll be the one who stayed in the corner, and I've had enough of corners to last me the rest of my life."
    else:
        if phase == "eve":
            "I've stopped in the corridor with my book against my chest. The door is open a hand's width. I shouldn't be here. I'm not here. I'm just standing very still near here."
            "Through the gap I can see his back, and the corner of a table. That's all. It's very little. I've lived on less."
            "I have a whole sentence in my mouth. It says: I'm still in the building. It says: if you needed me I'd come. It's a good sentence. I open my mouth, and it turns into a cough, and by the time I've recovered, the moment's gone."
            "I write the sentence in the margin of a programme, and fold it very small, and slide it into the crack of the door, at the height of a hand. It might be nothing. It might be the thing."
        else:
            "I've been standing near the poetry wall for twenty minutes, pretending to read the same poem. It's one of mine. I'm very good at pretending to read things. It's a good way of being somewhere without having to be anyone."
            "He walks past. He's talking to someone, and he slows, and half a second of his attention comes down on me like a hand on a shoulder. 'Hi.' That's all. And then he's gone, and I find I've been holding my breath so long the poem's gone blurry."
            "I'd like to say something to him. I've written a sentence. It's a very good sentence. It says: I'm still here, I'm just quiet. I fold it up small. I think about the poem I've written, the one I'm going to read, and I decide that's the sentence. That's how I'll say it. Out loud, to a whole room, where nobody can say no."
    call persp_back
    return

# ---------------------------------------------------------------
# The girl you have neglected most stops you before the last question. host is never shown.
# ---------------------------------------------------------------
label afr_rival(host):
    $ x_rival_g = afr_most_neglected_except(host)
    if x_rival_g in left_girls or neglect[x_rival_g] < 3:
        return
    scene bg corridor_festival
    with dissolve_scene_full
    play music t8
    $ x_rn = afr_gname[x_rival_g]
    "I'm halfway to the stairs when someone steps out of the shadow of the stage door. I think I know who it is before I turn. [x_rn] doesn't say my name. She stands in my way, and takes a breath, and I watch her decide."
    if x_rival_g == "sayori":
        show sayori 1l zorder 2 at t11
        s 1l "I'm not going to make a scene. I want to say that first. I'm not going to make a scene, and I'm not going to be angry, and I'm not going to be the person who says 'what about me.'"
        s 1k "I'm only going to say, I'm still here. I've been here the whole time. I kept the seat by the window for you, even on the days you didn't come. I'd just like you to look at me. Even once."
        "She's smiling. It's the saddest smile I've ever seen, because it's holding its shape so hard."
    elif x_rival_g == "natsuki":
        show natsuki 1g zorder 2 at t11
        "She's staring at the floor, one fist wound into the hem of her cardigan, and her ears are bright red."
        n 1g "D-don't say anything yet. I had this worked out, and if you talk I'll lose my place."
        n 1c "I'm not good at this. I'm good at cupcakes and shouting. So... here it is. You spent all week with someone else. And I didn't say a word, because that's the rule, you don't beg, you don't ever beg."
        n 5g "But I'm begging. Sort of. A bit. Look at me for ten seconds. That's all. It doesn't even have to mean anything."
    elif x_rival_g == "yuri":
        show yuri 1u zorder 2 at t11
        y 1u "I'm sorry. I know you're busy. I know it's the end of the day and you're supposed to be somewhere."
        y 1a "I just wanted to say... I've been holding onto a sentence all week, and I want to put it down. It's: please don't forget I'm in the building."
        "She doesn't look up as she says it. Her hands are shaking round the strap of her bag, and she doesn't hide them."
    else:
        show monika 1c zorder 2 at t11
        m 1c "I'm not going to argue. I've never won an argument by arguing. I just wanted to say one true thing out loud, even if it's out of order."
        m 1d "You've given a great deal of this week to somebody else. I don't mind. I'd like you to know that I don't mind, and I'd like you to know that it hurts, and I can say both, because I've had a lot of practice."
        "She says it evenly. It's the evenness that frightens me, I think. It's the evenness of someone who's learned to speak at the pitch where it can't break."
    menu:
        "Go to her. Take ten minutes.":
            $ x_rival_pick = "went"
            $ attend(x_rival_g, 3)
            $ neglect[x_rival_g] = 0
            $ control -= 1
            "I take her round the corner to the little window at the end of the landing, where the festival's being taken down and nobody can see us. We don't say anything very important. We say it for ten minutes. At the end, her shoulders have come down from round her ears."
            if x_rival_g == "sayori":
                s 1a "Thank you. That's all I wanted. That's the whole thing. I'm so sorry it was so little."
            elif x_rival_g == "natsuki":
                n 1l "...Okay. Okay. That's. Yeah. That was fine. Don't tell anyone I asked."
            elif x_rival_g == "yuri":
                y 1a "I feel like I've set down something heavy. Thank you."
            else:
                m 1b "Thank you. I'll put that somewhere safe. It's the only thing on the agenda I wanted."
        "Tell her you can't. Not now.":
            $ x_rival_pick = "refused"
            $ ignored += 1
            $ neglect[x_rival_g] += 1
            mc "I can't, not right now. I'm sorry. There's something I have to do."
            if x_rival_g == "sayori":
                s 1l "Of course. Yeah. Of course. Sorry. I knew that. I'll be here."
            elif x_rival_g == "natsuki":
                n 1g "Right. Sure. I knew that. That's fine. I'm completely fine."
            elif x_rival_g == "yuri":
                y 1u "I understand. I did say I understood."
            else:
                m 1a "Of course. It's all right. I put it on the list for another day."
            "She goes, with a very steady back. I watch her round the corner and I hate how good she is at it."
        "Ask what she wants most.":
            $ x_rival_pick = "asked"
            $ noticed += 1
            mc "What do you want most? Right now. Not what's polite."
            if x_rival_g == "sayori":
                s 1x "...To not be the one who's okay."
                "It's so quiet I almost don't catch it. She laughs, a short wet laugh, and covers her mouth."
            elif x_rival_g == "natsuki":
                n 1l "I want somebody to turn up. Just once. Without being asked."
                "She says it to the floor. She doesn't look up for a long time."
            elif x_rival_g == "yuri":
                y 1u "I want to be chosen for something I'm not ashamed of."
                "She says it carefully, like a line of poetry she's decided to trust."
            else:
                m 1d "To stop being the person who knows how it goes."
                "She says it so softly that I realise she's never said it aloud, not to a wall, not to a notebook."
            "I don't have an answer. I don't try to pretend I do. I tell her I heard it. That's all I can promise."
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# One girl's line in the toast. Sets x_cold if she is very neglected.
# ---------------------------------------------------------------
label afr_toast_girl(g):
    $ tg_hp = afr_heard(g)
    if tg_hp:
        $ tg_title = tg_hp["title"]
        $ tg_line = tg_hp["q1"]
    if g == "sayori":
        show sayori 1a zorder 2 at t21
        if neglect["sayori"] >= 4:
            s 1l "To not being forgotten. Sorry. That's a bit heavy for a cupcake."
            $ x_cold = "sayori"
        elif tg_hp:
            s 1k "To the good biscuit. I mean the whole tin. I mean, to the line in my poem, '[tg_line]', that I wrote and then didn't expect anyone to hold up to the light. Thank you for the light."
        else:
            s 1a "To tomorrow. Which is mostly a biscuit tin, and sometimes a person. I think I'd like to see it."
        hide sayori
    elif g == "natsuki":
        show natsuki 1c zorder 2 at t21
        if neglect["natsuki"] >= 4:
            n 1g "To the people who don't need to be asked twice. ...Ignore me. It's not about anyone."
            $ x_cold = "natsuki"
        elif tg_hp:
            n 1l "To '[tg_title]'. It's a stupid poem. It's not... it's okay, maybe. Don't look at me like that, I wrote it."
        else:
            n 4w "To cupcakes! And to whoever ate the one I put aside! I KNOW it was you!"
        hide natsuki
    elif g == "yuri":
        show yuri 1a zorder 2 at t21
        if neglect["yuri"] >= 4:
            y 1u "To the people in the middle of rooms. I'd like to be one of them someday."
            $ x_cold = "yuri"
        elif tg_hp:
            y 1a "To '[tg_title]'. And to being read by somebody who didn't need it explained."
        else:
            y 2a "To the quiet part of a loud afternoon. It's the bit I like best."
        hide yuri
    else:
        show monika 1a zorder 2 at t21
        if neglect["monika"] >= 4:
            m 1c "To the plan. May it survive the people who made it. ...I'm joking. Mostly."
            $ x_cold = "monika"
        elif tg_hp:
            m 1b "To '[tg_title]'. Which I haven't stopped thinking about since it was written. It's a very rude poem. It insists on being remembered."
        else:
            m 1b "To a day that goes the way it should. Once. Just once. I'd like to see what that looks like."
        hide monika
    return

# After the cups go up, a cold girl waits to see who you raise yours to first.
label afr_toast_cold:
    if x_cold == "":
        return
    $ xc_n = afr_gname[x_cold]
    "[xc_n] is the last to lift her cup. She holds it just under her chin and looks at me, and I think I know what the look is. It's the one you give someone whose answer you've been waiting for."
    menu:
        "Raise my cup to her first.":
            $ attend(x_cold, 2)
            $ neglect[x_cold] = max(0, neglect[x_cold] - 1)
            "I turn, and hold my cup out to her, only to her, in front of everyone. It's a little ridiculous. Her face goes through four expressions, and settles on something very quiet."
            if x_cold == "sayori":
                s 1a "Thanks. I'm going to keep thinking about that for a week."
            elif x_cold == "natsuki":
                n 1c "...Idiot. You'll get the lemonade all over your sleeve."
            elif x_cold == "yuri":
                y 1a "Oh. Um. Thank you."
            else:
                m 1b "Oh. That's... well. Thank you. I'll put it on the list."
        "Raise my cup to everyone else first.":
            $ neglect[x_cold] += 1
            "I turn to the room, because the others are standing there with theirs, and it feels like a rule. Behind me there's the very faint creak of a paper cup being gripped too hard."
            call afr_meter_flash(1.0)
        "Raise it to all of them at once.":
            $ noticed += 1
            "I turn the cup in a slow circle. 'To all of you.' Nobody says anything. It's not the right answer, exactly. It's the answer that doesn't wound anybody, and I realise, as I say it, that that's a kind of cowardice too."
    return

