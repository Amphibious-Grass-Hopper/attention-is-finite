# Monika route, Act 3: the longer scenes. Called from monika_ch10, monika_ch11 and monika_ch12.
# Everything here reads the real state: who is present or left, who is neglected, which girl poems were heard,
# and what was chosen earlier in her route.

init python:
    def afr_heard(g):
        mine = [p for p in afr_gpoems[g] if p["id"] in gp_seen]
        return renpy.random.choice(mine) if mine else None

    def afr_present_girls(exclude=None):
        return [g for g in girls if g not in left_girls and g != exclude]

default m10_lunch_dull = False
default m11_toast_cold = ""
default m11_rival_g = ""
default m11_rival_pick = ""
default m11_lantern = ""

# ---------------------------------------------------------------
# Chapter 10: lunch on the bench under the big tree.
# ---------------------------------------------------------------
label m10_lunch:
    scene bg courtyard_day
    with dissolve_scene_full
    play music t3
    $ m10_present = afr_present_girls("monika")
    "At lunch Monika has taken over the bench under the big tree. She's laid out a cloth, and a thermos, and a little stack of paper cups she must have brought from home, and she's pretending it isn't a meeting. 'It's only lunch,' she says. 'Bring your own sandwich. There'll be no minutes.'"
    "She's pinned a sheet to the tree trunk with a drawing pin. I look at it. It says 'LUNCH' at the top and nothing underneath. It's the first blank page I've ever seen her leave on purpose."
    $ m10_li = 0
    while m10_li < len(m10_present):
        $ m10_lg = m10_present[m10_li]
        call m10_lunch_girl(m10_lg)
        $ m10_li += 1
    if left_girls:
        $ m10_left_n = afr_gname[left_girls[0]]
        "There's a gap on the bench that nobody sits in. Monika has put a paper cup there, and filled it, and nobody has asked her why."
        "Once, when she thinks nobody's looking, she reaches out and straightens the cup a quarter-inch. It's a small, strange, private act. She does it the way you'd straighten a photograph of someone who's moved away."
        "[m10_left_n] isn't here, and the bench has the shape of her not being here."
    show monika 1b zorder 2 at t11
    m 1b "I've noticed that I haven't said anything about tomorrow. I'm going to say one thing, and then I'm going to eat my sandwich, and nobody has to say anything back."
    "She says it to her sandwich, and her smile lands half a beat late, as if she'd had to go and fetch it."
    m 1a "I'm glad you came. I know I make it very hard to say no. I do it without noticing, which is worse. I'd like to make it easier. If you ever want to leave a meeting, you can just leave. I'll still like you."
    "She picks up her sandwich, as if that were the end of it. It's the end of something, I think. It's a door left a little open."
    hide monika
    stop music fadeout 2.0
    return

label m10_lunch_girl(g):
    $ lg_hp = afr_heard(g)
    if lg_hp:
        $ lg_title = lg_hp["title"]
        $ lg_line = lg_hp["q2"]
    if g == "sayori":
        show sayori 1a zorder 2 at t11
        "Sayori arrives last, with a lunchbox the size of a briefcase, and sits so close to the edge of the bench that she's half on the grass."
        if neglect["sayori"] >= 3:
            s 1l "Hi. I brought sandwiches. I made too many. I always do. I thought, if I made enough, then it wouldn't matter whether anyone wanted one."
            s 1k "Is there a box on the grid with my name in? It's fine if there isn't. I'd just like to know which way to stand."
            "She's smiling. It's a very good smile, a Sayori smile, bright all the way across, and it doesn't reach the part of her that's asking."
            menu:
                "\"There's a box. It's the biggest one.\"":
                    mc "There's a box. It's the biggest one. I'm sorry I didn't say."
                    $ attend("sayori", 2)
                    s 1a "Oh. Okay. Good. That's... yeah. Good."
                    "She hands me a sandwich without looking, which is how I know I got it right. It's cheese. It's the best sandwich I've ever eaten."
                "Hand her a cup. Say nothing, and sit closer.":
                    $ attend("sayori", 1)
                    "I put the cup in her hand and move along the bench until our shoulders touch. She goes very still, and then she leans, an inch at a time, until she's resting on me. She doesn't mention it. Neither do I."
        else:
            s 1a "I brought a sandwich for everyone. Don't look at the filling. It's a mystery filling. That's a nice way of saying I wasn't paying attention."
            if lg_hp:
                s 1k "I've been thinking about the poem. [lg_title]. The line, '[lg_line]'. I thought it was a funny little thing when I wrote it. Now I keep thinking someone read it properly."
                "She glances at me and away, quickly, the way you do when you've put something on a shelf and aren't sure you'd like it picked up."
            else:
                s 1k "I'm writing something for tomorrow. It isn't done. It might not be done by tomorrow. I think that's okay. I think that's what Monika's trying to teach us."
        hide sayori
    elif g == "natsuki":
        show natsuki 1c zorder 2 at t11
        "Natsuki arrives with her arms folded round a bento box, and plants herself at the far end of the bench, like a person who's been sent to the naughty step and plans to enjoy it."
        if neglect["natsuki"] >= 3:
            n 1g "Oh. It's you. You're here. I wasn't saving a space. The bench is just like that."
            n 1c "...I made too many onigiri, okay? That's all. Don't make it a thing."
            "She pushes one across the cloth with her fingertip, like she's passing a note in class. She doesn't look at me, and her ears have gone red."
            menu:
                "\"Thanks. I've missed your cooking.\"":
                    mc "Thanks. I've missed your cooking. Properly."
                    $ attend("natsuki", 2)
                    n 5s "...Don't say 'missed'. It sounds like I've been counting."
                    n 1l "I haven't. It hasn't even been that long."
                "Eat it in one go, and say it's good.":
                    "I eat it in one go and tell her, through the rice, that it's good. Really good."
                    $ attend("natsuki", 1)
                    n 4w "It's NOT that good. I used the wrong rice. Stop eating it like that, you'll choke."
                    "She's trying so hard to frown. The corners of her mouth won't hold it."
        else:
            n 1c "Right. Monika's picnic. I came because there's food. Obviously. It's the only reason."
            if lg_hp:
                n 1g "...Did you read the thing I wrote? [lg_title]? Don't answer. Actually, do. Was the end rubbish? The bit that goes, '[lg_line]'? I keep thinking it sounds like I'm trying too hard."
                "She's asked it very casually, with her eyes on her rice. Her whole hand is clenched round her chopsticks."
            else:
                n 1g "I'm doing a poem tomorrow. It's about a cupcake. Don't make a face. It's about a cupcake, and it's actually about something else, and I'm not telling you what."
        hide natsuki
    elif g == "yuri":
        show yuri 1a zorder 2 at t11
        "Yuri comes last, with a book and a flask, and sits on the very end of the bench, one hand on the cover as though the book might wander off if she lets go."
        if neglect["yuri"] >= 3:
            y 1u "Hi. Um. I saved the end. I thought you'd want the middle. You usually sit in the middle, with everyone."
            y 1a "It's okay if you want to stay there. I'll just be over here. I'm very good at the end of benches."
            "She says it like a joke she's practised. It lands in me like a small, clean stone."
            menu:
                "Move down to the end, and sit with her.":
                    $ attend("yuri", 2)
                    "I take my sandwich and my cup, and sit on the grass beside the bench end. She stares at me. Then, very slowly, she moves her book to her knee and makes a space for my elbow."
                    y 1a "Thank you. I didn't think you'd... Thank you."
                "Say the middle's too crowded anyway.":
                    mc "It's too crowded in the middle. I'd rather be down here."
                    $ attend("yuri", 1)
                    y 1u "That isn't true, but it's very kind."
        else:
            y 1a "Hello. I brought tea. It's jasmine. I didn't know if anyone would want any, so I made a lot, and now I'm afraid it's going to look like I've made an enormous amount of tea."
            if lg_hp:
                y 1u "I... may as well say it. I reread [lg_title] last night. The line, '[lg_line]'. It's not as dark as I remembered. It's darker, and I like it more, which is concerning."
            else:
                y 2a "I'm bringing something tomorrow. It's pretty short. Short things are harder than they look."
        hide yuri
    return

# ---------------------------------------------------------------
# Chapter 10: the house phone, and a parcel at the gate.
# ---------------------------------------------------------------
label m10_voicemail:
    scene bg monika_living
    with dissolve_scene_full
    "On the sideboard, an old cream telephone starts to ring. It's the kind with a cord. The ring is loud and round, and it goes on for a very long time in a very big room."
    show monika 1a zorder 2 at t11
    m 1a "That'll be the machine. It's always the machine. Nobody rings this line who wants to speak to a person."
    "A click, and a little hiss, and then a man's voice, filling the whole of the room from a speaker the size of a matchbox."
    monika_dad "Monika. It's your father. Ah, we're at the gate, Marguerite, tell them we're on the list. Right. Monika. Plans have moved. The Hartley dinner's been brought forward, so we can't do tomorrow."
    monika_dad "That is... that is, we might swing by. For twenty minutes. Don't wait for us. I've had something sent. I know it's not the same. Chin up. Do your best. Bye."
    "A second of hiss, and then it clicks off. The whole house goes back to its quiet, all at once, like a held breath."
    m 1c "That was nice of him. He doesn't always ring."
    "I think she means it, which is the worst of it. She's been so thoroughly taught to be grateful for the sound of him leaving a message that she can hear it as a kindness."
    mc "Are you all right?"
    m 1a "Of course. I'm used to it. It's an extremely well-organised kind of absence. He leaves very detailed instructions."
    "At the gate, a bell rings. Not the house phone. The real one, a brass thing on the post, that I'd taken for decoration. A courier in a yellow jacket is standing outside with a long, flat parcel in both hands."
    hide monika
    scene bg monika_house
    with dissolve_scene_full
    "It's taller than I am. It's wrapped in thick brown paper, with the name of a very expensive shop on the label. She signs for it with the same flat neat signature she uses on the club forms."
    show monika 1a zorder 2 at t11
    m 1b "I should say thank you to the van, shouldn't I. It's the only one who's come all week."
    "She puts the parcel against the wall in the hall, with the others, and doesn't open it. There are fourteen leaning there, in a row, like very quiet guests."
    menu:
        "\"Would you like me to open it with you?\"":
            mc "Would you like to open it? I'll hold the paper."
            $ attend("monika", 2)
            "She looks at me with her whole face, for a second, before she can fix it. Then she takes the corner of the paper between two fingers, as if it might hurt her, and pulls."
            m 1c "It's a mirror. It's an enormous, gilded mirror. Oh, that's... I hate it. I'm so sorry. I hate it."
            "She laughs, helplessly, with a hand over her mouth, and I laugh too, and we stand there, the two of us, looking at ourselves reflected in a frame with cherubs in the corners, crying with laughter in a hallway full of expensive guilt."
        "\"You don't have to open them.\"":
            mc "You don't have to open them. Not today."
            $ noticed += 1
            m 1a "Thank you. I think that's what I wanted. For someone to say it was allowed."
        "Say nothing, and carry the parcel upstairs for her.":
            "I carry it up. She follows, and shows me a room at the end of the landing with its door ajar. It's stacked to the ceiling with brown paper and ribbon. It looks like a very polite shipwreck."
            m 1b "That's the apology room. I try not to go in. It's rather like a graveyard for weekends."
    hide monika
    stop music fadeout 1.0
    return

# ---------------------------------------------------------------
# Chapter 10: Monika from the doorway. A perspective of whichever girl you have paid least attention to.
# ---------------------------------------------------------------
label m10_persp_other:
    $ po_who = afr_most_neglected_except("monika")
    if po_who in left_girls:
        $ po_choices = afr_present_girls("monika")
        if not po_choices:
            return
        $ po_who = renpy.random.choice(po_choices)
    $ m10_persp_g = po_who
    call persp_in(po_who)
    scene bg club_festival
    with Dissolve(0.5)
    play music t9
    if po_who == "sayori":
        "I'm standing in the doorway with the tape, and I'm not going in, and nobody has noticed. That's all right. I'm good at doorways."
        "Monika is at the board with her back to me, and she's rubbing out a line with the side of her hand, over and over. It's already gone. She keeps going. It's got a long white smear on it like a cloud."
        "I know that rubbing. I do it with my face in the mirror, when the smile isn't coming. You go over the same place, over and over, to prove to yourself it's still there."
        "I've never said anything. That's what I'm good at. I'm so good at being cheerful that I can be cheerful at a person's face when they're drowning and have them thank me for it. I'd like, once, to be bad at it."
        "She puts the marker down and I see the muscle in her jaw go tight, and then loose. She's counting. She's counting to ten, or a hundred."
        "On the grid, next to every name, there's a job. Next to hers there's nothing. I take a marker, as quietly as a person can, and in the very bottom corner, in the colour that nobody ever uses, I draw a tiny box. I write 'Monika: lunch.'"
        "She'll probably rub it out. I do it anyway. It's the only box I've ever put on a board for someone else, and I put it in a corner in the hope she'll find it when she's ready."
    elif po_who == "natsuki":
        "I'm leaning on the wall outside with a tray of cupcakes, glaring at nothing, so nobody asks why I'm not going in."
        "She's got him. Of course she has. He's carrying her boards, and he's nodding at her clipboard, and she's got her hand on his sleeve like it's nothing. It's not nothing. It's the first time I've seen her touch anybody without checking who was looking."
        "I should be angrier. I'm not. That's the stupid thing. I've been practising being angry for a week, in the mirror, with a spoon. And then I see her wipe the board, and her shoulders, and I know that stoop."
        "It's the stoop of someone who's been told she's the best at everything, and has had to be, because the alternative was a quiet house. I know a quiet house. I'd know the sound of one anywhere."
        "I take the best cupcake, the one with the lopsided face, and I put it on the end of the table nearest her. I don't say it's for her. If I say it's for her, she'll say thank you in that careful way, and I'll want to hit something."
        "I leave. I'm gone before she turns round. She'll think it was a mistake, or the work of the fairies, or a plot. I hope she eats it. I hope she eats it and doesn't tidy the plate."
    else:
        "I've stopped in the corridor with my book against my chest. The door is open a hand's width. I shouldn't be here. I'm not here. I've simply been very still near here."
        "She's standing with her pencil lined up beside her clipboard, a perfect right angle, and as I watch, she moves it a hair, and then a hair back. Her hand's shaking a very little. You'd need to be looking at her hands to see it. I look at people's hands. It's easier than their faces."
        "Once, in the library, she sat opposite me and said nothing for an hour, and when I looked up she'd put a cup of tea at my elbow and gone. I've never mentioned it. I think about it, a lot. It's what she's like when nobody's keeping score."
        "I want to say something. I've got a whole sentence in my mouth. It's a good one. It says: you don't have to be perfect, and I'd like you anyway, and I'm not very good at saying so, but I'm trying."
        "I open my mouth, and the sentence turns into a cough. She looks up. I look at my shoes. By the time I look back, she's turned away, and I've missed it. It's a very small door, and I've missed it."
        "I take out my pencil and write the sentence on a scrap, in the margin of a page of the festival programme. I fold it very small and put it in the crack of the door, at the height of her hand. It might be nothing. It might be the thing."
    call persp_back
    return

# ---------------------------------------------------------------
# Chapter 11: the toast, after the readings.
# ---------------------------------------------------------------
label m11_toast:
    scene bg club_festival
    with dissolve_scene_full
    play music t3
    call club_room_look(2, True)
    $ m11_tp = afr_present_girls("monika")
    "At three the club room is allowed to be ours again. The queue's gone down to a trickle, and the banner's finally fallen off the wall."
    if "natsuki" not in left_girls:
        "Natsuki has brought up a tray of what's left of the cupcakes like a general presenting the spoils."
    else:
        "What's left of the cupcakes is on a tray by the window. Nobody says who carried it."
    "Monika taps a paper cup with a pencil. It doesn't make much of a sound. Everyone looks up anyway."
    show monika 1a zorder 2 at t22
    m 1a "Very small speech. I promise. I only want to say that nobody has to say anything clever."
    $ m11_ti = 0
    $ m11_toast_cold = ""
    while m11_ti < len(m11_tp):
        $ m11_tg = m11_tp[m11_ti]
        call m11_toast_girl(m11_tg)
        $ m11_ti += 1
    show monika 1b zorder 2 at t22
    m 1b "Then I'll go last, and I'll be quick. To the people who came, and the people who stayed, and the people who stayed even though they didn't have to."
    if left_girls:
        $ m11_lg = afr_gname[left_girls[0]]
        m 1c "And to [m11_lg]. Who isn't here. Who I hope is having a lovely day."
        "It's very quiet for a moment. Nobody argues. I think we're all a bit afraid to touch it."
    "We raise the cups. They make a soft, silly paper noise."
    if m11_toast_cold != "":
        $ m11_cn = afr_gname[m11_toast_cold]
        "[m11_cn] is the last to lift hers. She holds it just under her chin and looks at me, and I know exactly what the look is. It's the one you give someone whose answer you've been waiting for."
        menu:
            "Raise my cup to her first.":
                $ attend(m11_toast_cold, 2)
                $ neglect[m11_toast_cold] = max(0, neglect[m11_toast_cold] - 1)
                "I turn, and I hold my cup out to her, only to her, in front of everyone. It's a little ridiculous. Her face goes through four expressions, and she settles on something very quiet."
                if m11_toast_cold == "sayori":
                    s 1a "Thanks. I'm going to keep thinking about that for a week."
                elif m11_toast_cold == "natsuki":
                    n 1c "...Idiot. You'll get the lemonade all over your sleeve."
                else:
                    y 1a "Oh. Um. Thank you."
                "Monika watches. She doesn't tidy it. She doesn't say it was kind. She looks into her cup, and drinks, and her smile is so quiet that it's almost not a smile."
            "Raise my cup to Monika first.":
                $ attend("monika", 1)
                $ neglect[m11_toast_cold] += 1
                "I turn to Monika, and I hold my cup out to her, because she's standing there with hers, and it feels like a rule. Behind me there's the very faint creak of a paper cup being gripped too hard."
                call afr_meter_flash(1.0)
            "Raise it to all of them at once.":
                $ noticed += 1
                "I turn the cup in a slow circle. 'To all of you.' Nobody says anything. It's not the right answer, exactly. It's the answer that doesn't wound anybody, and I realise, as I say it, that that's a kind of cowardice too."
    "The cupcakes go round."
    if "natsuki" not in left_girls:
        "Natsuki shouts at someone for taking two."
    if "sayori" not in left_girls:
        "Sayori tells a long story about a biscuit that I can't follow, and the people who are still here laugh."
    if "yuri" not in left_girls:
        "Yuri laughs too, behind her hand, and then, to her own surprise, without it."
    hide monika
    stop music fadeout 2.0
    return

label m11_toast_girl(g):
    $ tg_hp = afr_heard(g)
    if tg_hp:
        $ tg_title = tg_hp["title"]
        $ tg_line = tg_hp["q1"]
    if g == "sayori":
        show sayori 1a zorder 2 at t21
        "Sayori goes first, holding her cup in both hands like it might be taken off her."
        if neglect["sayori"] >= 4:
            s 1l "To not being forgotten. Sorry. That's a bit heavy for a cupcake."
            $ m11_toast_cold = "sayori"
        elif tg_hp:
            s 1k "To the good biscuit. I mean the whole tin. I mean, to the line in my poem, '[tg_line]', that I wrote and then didn't expect anyone to hold up to the light. Thank you for the light."
        else:
            s 1a "To tomorrow. Which is mostly a biscuit tin, and sometimes a person. I'd like to see it."
        hide sayori
    elif g == "natsuki":
        show natsuki 1c zorder 2 at t21
        "Natsuki steps up next, scowling at her cup as if it were the one that insisted on a speech."
        if neglect["natsuki"] >= 4:
            n 1g "To the people who don't need to be asked twice. ...Ignore me. It's not about anyone."
            $ m11_toast_cold = "natsuki"
        elif tg_hp:
            n 1l "To '[tg_title]'. Which is a stupid poem. ...A fair poem. Okay? Don't look at me like that."
        else:
            n 4w "To cupcakes! And to whoever ate the one I put aside! I KNOW it was you!"
        hide natsuki
    elif g == "yuri":
        show yuri 1a zorder 2 at t21
        "Yuri is last, and holds her cup a little too carefully, like a page she's afraid of creasing."
        if neglect["yuri"] >= 4:
            y 1u "To the people in the middle of rooms. I'd like to be one of them someday."
            $ m11_toast_cold = "yuri"
        elif tg_hp:
            y 1a "To '[tg_title]'. And to being read by somebody who didn't need it explained."
        else:
            y 2a "To the quiet part of a loud afternoon. It's the bit I like best."
        hide yuri
    return

# ---------------------------------------------------------------
# Chapter 11: the last lantern.
# ---------------------------------------------------------------
label m11_lantern:
    scene bg school_entrance_night
    with dissolve_scene_full
    play music t6
    "When the hall's finally dark, she asks me to come out to the school gate. There's one lantern left, a small, plain paper one, in the corner of the cloakroom where somebody forgot it. She's carrying it in both hands."
    show monika 1a zorder 2 at t11
    m 1a "Everything else is down. This is the last one. I don't want to hang it on the string with the rest. I'd like to put it somewhere a bit more... private."
    "She hooks it over the iron post at the gate. It's the only light in the road. The paper's thin enough that I can see the little candle in it, a quivering gold bead, and the pencil writing on the inside."
    m 1b "I write things on them. I've done it every festival. They're only for me. I never show anyone."
    m 1d "This year I'd like to show someone. If that's all right."
    "I lean in. The writing's tiny and very neat. It says: 'Let someone see the back of the page.'"
    if m11_marble:
        m 1c "It's what I was doing when I read the second poem. It's the exact same thing. I thought, if I do it once in front of everybody, I'll never be able to put it back."
    menu:
        "Write something beside it, in pencil.":
            $ m11_lantern = "wrote"
            $ attend("monika", 2)
            "She hands me the pencil. I'm not sure what to say. I write, in my worst handwriting, underneath hers: 'I saw.' It's two words. She reads them three times, her lips moving."
            m 1b "Oh. That's... that's far more than I asked for."
        "Tell her the back of the page is the best bit.":
            $ m11_lantern = "told"
            $ noticed += 1
            mc "The back of the page is the best bit. It's where the person is."
            m 1c "...Is that really what you think?"
            mc "It's what I've found."
            "She looks at the lantern. She looks at me. She nods once, very small, like someone signing for something important."
        "Say nothing. Let it be hers.":
            $ m11_lantern = "left"
            "I stand beside her with my hands in my pockets, and I let it be hers. The candle gutters. The breeze comes up the road. She looks at the lantern for so long that I wonder whether she's forgotten I'm there."
            m 1a "Thank you. For knowing when not to. It's a terribly rare skill."
    call afr_meter_flash(1.0)
    "For a moment the flame in the lantern doesn't flicker. It holds, perfectly still, a flat gold petal, and the road holds with it. A second later it stirs again, and the world resumes, and she's smiling at me as if nothing had happened."
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: whichever girl you have neglected most stops you in the corridor before the last question.
# ---------------------------------------------------------------
label m11_rival:
    $ m11_rival_g = afr_most_neglected_except("monika")
    if m11_rival_g in left_girls or neglect[m11_rival_g] < 3:
        return
    scene bg corridor_festival
    with dissolve_scene_full
    play music t8
    $ m11_rn = afr_gname[m11_rival_g]
    "I'm halfway to the stairs when someone steps out of the shadow of the stage door. I know before I turn who it is. [m11_rn] doesn't say my name. She stands in my way, and takes a breath, and I watch her decide."
    if m11_rival_g == "sayori":
        show sayori 1l zorder 2 at t11
        s 1l "I'm not going to make a scene. I want to say that first. I'm not going to make a scene, and I'm not going to be angry, and I'm not going to be the person who says 'what about me.'"
        s 1k "I'm only going to say, I'm still here. I've been here the whole time. I kept the seat by the window for you, even on the days you didn't come. I'd like to be a thing you look at, even if it's only once."
        "She's smiling. It's the saddest smile I've ever seen, because it's holding its shape so hard."
    elif m11_rival_g == "natsuki":
        show natsuki 1g zorder 2 at t11
        n 1g "Don't say anything. I've rehearsed this and I'll lose my place."
        n 1c "I'm not good at this. I'm good at cupcakes and shouting. So here it is. You spent all week with her. And I didn't say a word, because that's the rule, you don't beg, you don't ever beg."
        n 5g "But I'm begging. Sort of. A bit. Look at me for ten seconds. That's all. It doesn't even have to mean anything."
    else:
        show yuri 1u zorder 2 at t11
        y 1u "I'm sorry. I know you're busy. I know it's the end of the day and you're supposed to be somewhere."
        y 1a "I only wanted to say that I've been holding a sentence all week, and I'd like to put it down. It's: please don't forget I'm in the building."
        "She doesn't look up as she says it. Her hands are shaking round the strap of her bag, and she doesn't hide them."
    menu:
        "Go to her. Take ten minutes.":
            $ m11_rival_pick = "went"
            $ attend(m11_rival_g, 3)
            $ neglect[m11_rival_g] = 0
            $ control -= 1
            "I take her round the corner to the little window at the end of the landing, where the festival's being taken down and nobody can see us. We don't say anything very important. We say it for ten minutes. At the end, her shoulders have come down from round her ears."
            if m11_rival_g == "sayori":
                s 1a "Thank you. That's all I wanted. That's the whole thing. I'm so sorry it was so little."
            elif m11_rival_g == "natsuki":
                n 1l "...Okay. Okay. That's. Yeah. That was fine. Don't tell anyone I asked."
            else:
                y 1a "I feel like I've set down something heavy. Thank you."
        "Tell her you can't. Not now.":
            $ m11_rival_pick = "refused"
            $ ignored += 1
            $ neglect[m11_rival_g] += 1
            mc "I can't, not right now. I'm sorry. There's something I have to do."
            if m11_rival_g == "sayori":
                s 1l "Of course. Yeah. Of course. Sorry. I knew that. I'll be here."
            elif m11_rival_g == "natsuki":
                n 1g "Right. Sure. I knew that. That's fine. I'm completely fine."
            else:
                y 1u "I understand. I did say I understood."
            "She goes, with a very steady back. I watch her round the corner and I hate how good she is at it."
        "Ask what she wants most.":
            $ m11_rival_pick = "asked"
            $ noticed += 1
            mc "What do you want most? Right now. Not what's polite."
            if m11_rival_g == "sayori":
                s 1x "...To not be the one who's okay."
                "It's so quiet I almost don't catch it. She laughs, a short wet laugh, and covers her mouth."
            elif m11_rival_g == "natsuki":
                n 1l "I want somebody to turn up. Just once. Without being asked."
                "She says it to the floor. She doesn't look up for a long time."
            else:
                y 1u "I want to be chosen for something I'm not ashamed of."
                "She says it carefully, like a line of poetry she's decided to trust."
            "I don't have an answer. I don't try to pretend I do. I tell her I heard it. That's all I can promise."
    hide sayori
    hide natsuki
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 12: the Wednesday after, on the kinder endings.
# ---------------------------------------------------------------
label m12_week(kind):
    scene bg courtyard_day
    with dissolve_scene_full
    play music t2
    $ m12w_present = afr_present_girls("monika")
    "On Wednesday we have lunch under the big tree. There's no cloth and no cups. Monika's brought a single sandwich, in the wrong kind of bag, and she's holding it like something she's been told to look after."
    show monika 1b zorder 2 at t11
    if kind == "partner":
        m 1b "I rang my mother. Last night. I said, 'It's me.' She said, 'I know who it is.' We talked for eleven minutes. I counted. Then I stopped counting, and it was fourteen."
    elif kind == "partnership":
        m 1c "I've written one line a day, in the notebook. Yesterday's was: 'I didn't tidy the table before I left.' I'm very proud of it. Please nobody laugh."
    else:
        m 1a "I told them. About the loop. About the cards, and the marks. I left out a few things. I'm not ready for those. It's rather a lot of furniture to carry in all at once."
    if m11_mum == "stayed" or m11_mum == "said":
        m 1b "She came on Sunday. Mother. She left the car at the gate. She sat on the piano stool beside me, and I played it to the end, and she said, after, 'I never knew how it finished.'"
    hide monika
    if "sayori" in m12w_present:
        show sayori 1a zorder 2 at t11
        "Sayori drifts over last, a biscuit in each hand, and sits down on the grass as if it had asked her to. She's watching a beetle, not us."
        s 1a "I found a box at the bottom of the grid. In the corner. In green. I don't remember drawing it. It says 'Monika: lunch.' I think the festival did it."
        "She says it so lightly. She doesn't look at me, or at Monika, or at anything. She looks at the grass, and she's smiling at it."
        hide sayori
    if "natsuki" in m12w_present:
        show natsuki 1c zorder 2 at t11
        "Natsuki comes up behind the bench with something held against her chest, and she's already scowling, as if the cupcake might say something first."
        n 1c "I made a cupcake for the table. It's got an 'M' on it. It's not for anyone. It just happens to have an 'M' on it."
        "Monika takes it as though it were a small, shy animal. She turns it over, and over, and she doesn't say a word, and I think Natsuki knows that's the best review she's ever had."
        hide natsuki
    if "yuri" in m12w_present:
        show yuri 1a zorder 2 at t11
        "Yuri hovers at the edge of the shade with a folded page, and takes a step in, and takes half a step back."
        y 1a "I've got a tiny thing. It's only a page. It's called 'Hands.' I'd like to leave it here and not be in the room when it's read."
        "She sets a folded sheet on the bench beside Monika, and goes, quickly, and then, at the corner of the building, she looks back. Monika's hand is already on the paper. It isn't shaking at all."
        hide yuri
    show monika 1b zorder 2 at t11
    "The bell goes. The courtyard empties. She stays where she is a moment, with her hand flat on the page, and the sandwich in her other hand, still not eaten."
    m 1a "It's quite a lot, isn't it. Being looked at. I'd forgotten it could be this kind of thing."
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 10: the English teacher, about whoever has been staring.
# ---------------------------------------------------------------
label m10_hayashi:
    $ mh_who = afr_most_neglected_except("monika")
    if mh_who in left_girls or neglect[mh_who] < 2:
        return
    $ mh_name = afr_gname[mh_who]
    scene bg class_day
    with dissolve_scene_full
    play music t3
    "The class has gone, and I'm packing my bag when Ms. Hayashi says my name. She's sitting on the edge of her desk with a stack of marking on her knee and the look of someone who's been working up to this since third period."
    $ afr_cameo("english_teacher", "uniform", "neutral", "right")
    english_teacher "A small thing. It's about [mh_name]. I don't want to make anything of it. But I've noticed she's been looking at you for most of the lesson, and not at the board."
    english_teacher "I don't mind a student looking at a classmate. I mind when she looks like that. It's the look of a person who's rehearsing what she'd say if you turned round."
    menu:
        "\"I think I've been neglecting her.\"":
            mc "I think I've been neglecting her. I didn't mean to."
            $ noticed += 1
            english_teacher "Honesty. Good. It's rarer than you'd think, and it's usually the only part that's any use."
            english_teacher "Talk to her. Not a speech. Just turn up. That's most of friendship, as far as I can tell. The rest is cake."
        "\"I'll ask her to focus.\"":
            mc "I'll ask her to focus in class."
            $ control += 1
            english_teacher "No. You'll do no such thing. I'm not asking you to manage her attention. I'm asking you to notice that you have it."
            "She says it mildly, and it goes straight through me. I stand there with my bag half-zipped and feel the shape of the thing I've been calling a choice."
        "Say nothing, and promise to think about it.":
            mc "I'll think about it."
            english_teacher "That's honest too. Don't think too long. Thinking is how most of us miss things."
    $ afr_cameo_hide("english_teacher")
    stop music fadeout 1.5
    return

# ---------------------------------------------------------------
# Chapter 11: Monika at the gate, before anything starts.
# ---------------------------------------------------------------
label m11_gate:
    scene bg school_entrance_day
    with dissolve_scene_full
    play music t3
    "I get to the gate at ten past seven, because I'm afraid of being late for the one day I can't be. The sky is the colour of a clean plate. There are bunting flags already out along the fence, and a smell of paint and wet pavement."
    "She's there before me. Of course she is. She's sitting on the low wall by the gate, with a flask in each hand and her bag between her feet, perfectly still, like someone waiting for a train she's been told is late."
    show monika 1b zorder 2 at t11
    m 1b "Oh good. I'd begun to think I'd got it wrong. I did say ten past. I didn't say please. I'm sorry. It's a bad habit, saying it as if it's a list."
    "She holds out a flask. It's still warm. I take it, and she looks at my hand, and the flask, and not at me."
    if m10_door == "open":
        m 1a "I've got your key. I mean, you've got my key. I kept looking at my pocket this morning to check it wasn't there. It's the oddest feeling. I think it's what people mean when they say lighter."
    elif m10_door == "locked":
        m 1c "I thought about it all night. The door. I didn't lock it, in the end, you'll be glad to know. But I wanted to, and I'm telling you so that you'll know that I didn't, and that it was hard."
    elif m10_door == "asked":
        m 1d "You asked me what I wanted. I've been trying to think of a different answer, all night, and I haven't one. It's still the same. I want you to ask me tomorrow, too."
    else:
        m 1a "I decided, in the end, to leave it unlocked. I know you didn't say. I decided for both of us. I'm sorry for that. I'd like, in future, to decide for myself and ask for yours."
    m 1b "I'm very nervous. It's rather silly, because I've done a hundred things like this. But I've never done one I wanted to go well."
    menu:
        "\"It's going to be good. Whatever happens.\"":
            mc "It's going to be good. Whatever happens."
            $ attend("monika", 1)
            m 1c "Thank you. I know you can't promise that. I'm going to hold on to you having said it."
        "\"Tell me what scares you most.\"":
            mc "What scares you most?"
            $ aware += 1
            m 1d "That it will be wonderful, and it'll still end. That I'll finally have a good day, and I'll watch it go, and I'll be the only one who knows what that means."
        "Sit on the wall beside her, and say nothing.":
            $ attend("monika", 2)
            "I sit. The wall's cold through my trousers. We watch the road and the first people coming down it with boxes and bags, and she leans a quarter-inch towards me. It isn't a lot. It's a day's worth."
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: what whoever was nearest saw when the hall stopped.
# ---------------------------------------------------------------
label m11_persp_other:
    $ pc_pool = afr_present_girls("monika")
    if not pc_pool:
        return
    $ pc_who = renpy.random.choice(pc_pool)
    call persp_in(pc_who)
    scene bg club_festival
    with Dissolve(0.5)
    play music t9
    if pc_who == "sayori":
        "My tray stopped. That's the strange thing. Not the music, or the stars. My tray. It tipped, and a biscuit left it, and I was watching it go, and it stayed there, in the air, for the longest time. Then it came back, and I was holding it, and nobody had noticed."
        "I looked for the person who had. She was at the poetry wall, with her tea, and a boy. She wasn't looking at the biscuit. She was looking at him, like he was a window that had just opened."
        "I've felt that before. A little. When it's quiet at the bottom of the day, and the room goes slightly flat, as though everyone had agreed to say a line over again. I told myself it was tiredness. I tell myself a lot of things."
        "Monika knows. I think I've always known she knows. She never says. I'd like to ask her, one day, what it's like, to carry it. I'd like to hold the other end of it, just so it's two people's."
    elif pc_who == "natsuki":
        "Everything stopped. My hand was halfway to a cupcake. I looked at it, and it didn't move, and my stomach turned over, and then the whole thing went backwards, like a video. It was ten seconds. I counted. That's what I do. I count things that scare me."
        "She did it. I don't know how I know. She was standing there, with the stupid tea, looking at the middle distance, and her face was exactly the face you'd have if you'd been through it all before. Like somebody who's heard the joke and has to laugh anyway."
        "I want to be angry. I really do. I'd rather be angry, it's simpler. But I looked at her, and I thought of my mum standing at the door with her suitcase, in the exact same stupid polite position. 'I'll be back.' The look of someone who isn't sure they're allowed to say what they mean."
        "I'm going to make her something. A cupcake, or a soup, or something. I'm not going to say anything. I'm just going to put it in front of her, and let her work out what it means."
    else:
        "I was reading a page of the programme when the room closed. It wasn't a sound. It was the absence of one, as if the whole afternoon had taken a breath, and I felt it in my teeth. I looked up. The hall was a photograph. And then it let go."
        "Only two people moved. A boy, whom I've been watching for weeks, who looked very surprised. And Monika, who didn't look surprised at all. She looked tired. Like a woman who'd been up all night for a reason she couldn't say."
        "I've written about this. Not in so many words. In my poems, the one called 'Seam', where I write about a place in the day where the stitches show. I thought it was a metaphor. I think it might have been a report."
        "I'm very frightened, and I'm also, a little, relieved. It means I'm not imagining it. It means the thin place is a real place, and she's been standing in it all this time, and nobody's been holding the other side."
    call persp_back
    return

# ---------------------------------------------------------------
# Chapter 12: the kinder note, and the harder one.
# ---------------------------------------------------------------
label m12_note(kind):
    if kind == "bad":
        scene bg club_day
        with dissolve_scene_full
        play music t9
        "On the whiteboard, under 'Matters Arising', there's a single line in a very careful hand. It says: 'Thank you for the festival. I've arranged things so you won't need to worry about it.'"
        "I read it three times. It's an agenda item that has been completed. There's a tick beside it. I think of the lantern on the gate post, and the second poem, and the time she stood in the doorway of her own club room and let me carry the ladder."
        "I wipe the board with my sleeve. The line comes off in a long grey smear, and underneath it, very faintly, in the ghost of an older marker, there's another line. I can only read two words of it. They say 'please' and 'stay'."
        stop music fadeout 2.0
    elif kind == "adjourned":
        scene bg school_entrance_night
        with dissolve_scene_full
        play music t9
        if m11_lantern == "wrote":
            "The lantern's still on the gate post. Nobody's taken it down. The candle's long since out, but the paper's whole, and my two words are on the inside in pencil, under hers: 'I saw.'"
        elif m11_lantern == "told":
            "The lantern's still on the gate post. Nobody's taken it down. The candle's out. On the inside, in tiny neat pencil: 'Let someone see the back of the page.' And someone has, since, drawn a very small star next to it."
        else:
            "The lantern's still on the gate post. Nobody's taken it down. The candle's out, and the pencil on the paper is the same as it was. It's just a note she wrote to herself. I don't take it down. I don't think it's mine to take."
        stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 10: a girl you left, passing in the corridor.
# ---------------------------------------------------------------
label m10_left_passing:
    if not left_girls or left_girls[0] == "monika":
        return
    $ lp_g = left_girls[0]
    $ lp_n = afr_gname[lp_g]
    scene bg corridor
    with dissolve_scene_full
    play music t9
    "I'm between lessons, with a stack of programmes, when I see [lp_n] at the far end of the corridor. She's alone. There are other people around her. She's still, somehow, the only person in the corridor who isn't moving."
    if lp_g == "sayori":
        show sayori 1a zorder 2 at t11
        "She waves. She waves with her whole arm, like she always has, and it's so exactly the old wave that for a second I think nothing's changed. Then I see her hand's a little too high, a little too bright. It's a wave you use to say, look how well I'm doing."
        s 1a "Hi. Big day tomorrow. I'm doing the biscuits. They're in the oven. Well, they're in a bag. I'm just checking on the oven."
        s 1l "...You look tired. You should sleep. Don't forget to eat something that isn't a cupcake."
        "She says it like a mother saying goodbye to a child at a station. She turns away before I can answer, and her bow bobs a moment in the crowd, and then it's gone."
    elif lp_g == "natsuki":
        show natsuki 1c zorder 2 at t11
        "She sees me. Her whole face does something complicated and violent, and then settles into the flat look she wears at the supermarket checkout. She walks straight towards me, and straight past, and doesn't look."
        n 1c "Morning."
        "One word. I think I've been hit by a lorry made of syllables. I turn, to say something, and she's already at the corner, and she stops, with her back to me, and says, to the wall, not loudly:"
        n 1g "You didn't have to be sorry. I'd rather you'd said. That's all."
        "She goes. I stand there. I've got no idea what I'd have said, and I know that was the point."
    else:
        show yuri 1a zorder 2 at t11
        "She's holding a book to her chest in both arms, as though it were a child. She looks up, and sees me, and her whole body does the thing it does when someone's said her name at the wrong volume: a small, sharp retreat."
        y 1u "Hi. Hello. I'm so sorry, I'm in your way. I was just... passing."
        y 1a "I'm glad about tomorrow. I'm glad it's going to be good for you. I mean that. I'm sorry. I can't say a sentence without apologising. I do mean it."
        "She nods, twice, to nobody, and goes. It's the politest thing I've ever had done to me, and I'd give a great deal to have been shouted at."
    hide sayori
    hide natsuki
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: behind the curtain, before the readings.
# ---------------------------------------------------------------
label m11_backstage:
    scene bg festival_stage
    with dissolve_scene_full
    play music t3
    "At a quarter to two I go to find her, and I find her where I knew I would, in the wings, in the narrow dark between the curtain and the back wall. It smells of dust and old velvet. The hall's filling up on the other side. I can hear a thousand shoes on a wooden floor."
    show monika 1a zorder 2 at t11
    "She's standing with a page in her hand, her back against the wall, doing something with her breath. In, for four. Out, for four. She's counting under her breath, and she doesn't know I can hear."
    m 1a "Oh. Don't mind me. It's only a thing I do. It's a method. You count to four, and you count back down."
    mc "Is it working?"
    m 1c "It always has. Until today. Today I keep getting to three."
    "She laughs. It's a very small, very honest sound. I realise that I've never heard her laugh without choosing to."
    if m10_piano == "finished":
        m 1b "I keep thinking about bar sixty-one. I thought I'd be able to take it with me. But it turns out you don't take a thing like that anywhere. You have it once, and it's yours, and you play the next piece with the same hands."
    elif m10_piano == "unfinished":
        m 1d "I haven't finished it yet. The piece. I keep promising myself. But I think if I can read a poem to a room, I can finish a tune. It's the same muscle."
    else:
        m 1d "I keep thinking that if this goes badly, I'll have a place to put it. A drawer. A shelf. A very tidy shelf. And that's the most frightening thing of all."
    menu:
        "Hold her hand until the count gets to four.":
            $ attend("monika", 2)
            "I take her hand. It's very cold. We count together, in, two, three, four, out, two, three, four. On the third round, her fingers close round mine, a little, and stay."
            m 1b "Four. Look at that. It's four."
        "Tell her she doesn't have to go on.":
            mc "You don't have to go out there. We can go and sit on the roof. I'll tell them you're ill."
            $ noticed += 1
            m 1c "That's the kindest offer I've had in months. And I'd take it, for a day. But I think I'd like to be someone who walked out there, at least once, to see what it was like."
        "Tell her you'll be in the front row.":
            mc "I'll be in the front row. Dead centre. You'll see me."
            $ attend("monika", 1)
            m 1a "That's what I'm afraid of, and what I'm hoping for. I'll look at you at the beginning, and at the end. In between I'll look at the back wall. It's what the teachers say to do."
    if "sayori" not in left_girls:
        "A hand knocks twice on the other side of the curtain. It's Sayori, I think, from the cheerful rhythm of it, whispering 'five minutes!'."
    else:
        "A hand knocks twice on the other side of the curtain, and a stagehand's voice says 'five minutes.'"
    "Monika straightens, and her hand lets go of mine. She doesn't go quickly. She goes in a straight line, with her page held against her chest, towards the little gap in the velvet."
    hide monika
    stop music fadeout 2.0
    return

