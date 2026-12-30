# Sayori route, Chapter 11: Festival
# Five parts: morning, stalls, stage, crisis, and the last hour. It ends by calling an ending label in route_sayori.rpy.

default ch11_watched_all = False
default s11_stalls_seen = []
default s11_crisis = ""
default s11_aiko_seen = False
default s11_hold = False

label sayori_ch11:
    call s11_gate_morning
    call s11_morning
    call s11_stalls
    call s11_backstage
    call s11_stage
    call s11_toast
    call afr_persp_other("sayori", "festival")
    call s11_crisis
    call afr_rival("sayori")
    call s11_dusk
    call s11_photo
    call s11_last
    return

label s11_morning:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t7
    "Festival morning. The corridor is full of paper bunting and the smell of frying, and it's so loud that it takes me a while to notice what the noise is made of."
    "It's footsteps, and laughter, and a hundred conversations at once. None of it has any words in it. If I listen for a word, it slides away, like a fish."
    call festival_crowd
    call festival_opening
    call s11_aiko
    return

label s11_stage:
    "I make it to the club room, through the crowd, and it's like walking into a held breath."
    scene bg club_festival
    with dissolve_scene_full
    if left_girls:
        call afr_left_cling("sayori", "worse")
    if "natsuki" not in left_girls and "yuri" not in left_girls:
        show natsuki 1c zorder 2 at t21
        show yuri 1a zorder 2 at t22
        if ch10_stance == "share":
            "Natsuki and Yuri are both here. They're back, I think. Natsuki's pushing the cupcake table about two inches to the left, and complaining about it, and her sentences have their ends again. Yuri's reading aloud under her breath, and I can hear every word."
            n 4b "You're late. Not that it matters. Obviously."
            y 1u "I saved you a seat. It's near the front. If you want it."
            "It's such a small thing. I want to cry, a bit, and I don't know why."
        elif ch10_stance == "own":
            "Natsuki's here, but she's grey at the edges, like a photograph left in a window. She's laying out cupcakes in a perfect line, and doesn't look up when I say hello. Yuri's at the other end of the room, with her book closed on her knee, looking at nothing."
            n 1c "Oh. Hi."
            "It's what she says, and it's all she says. Her mouth moves a little after, as though there's more, but nothing comes."
        else:
            "Natsuki and Yuri are both here, though they're quiet, tangled up in their own thoughts. Natsuki gives me a tight little nod. Yuri's holding a cup of tea, and it's the blue one, and I try not to stare."
            n 1l "...Don't make a thing of it."
            y 2a "Of what? Oh. Yes. Sorry. I found it. It was in my bag."
        hide natsuki
        hide yuri
    elif "natsuki" not in left_girls:
        show natsuki 1c zorder 2 at t11
        n 1l "...Don't make a thing of it."
        hide natsuki
    elif "yuri" not in left_girls:
        show yuri 1a zorder 2 at t11
        y 2a "I saved you a seat. It's near the front. If you want it."
        hide yuri

    if "monika" not in left_girls:
        show monika 1a zorder 2 at t11
        "Monika's standing on a little stage of stacked crates, with a clipboard and a roll of tape. She gives the room a smile that must be the best one she owns. It's warm and bright and the lights make her hair glow."
        m 1b "Welcome, everyone, and thank you for coming. We have poems, we have cupcakes, and we have exactly one microphone, so please be kind to it."
        "She doesn't look at me. She runs the whole thing, name by name, calm and funny, and a few times I see her glance at the little crack of dark above the door, and then away again."
        hide monika
    else:
        "The clipboard is on a chair. The welcome is shorter without Monika running it, and she is in the room anyway, at the back, faced toward me, pretending to read a programme she already knows by heart."

    "Natsuki reads first. It's a short poem about a cupcake that won't rise, and what it takes for somebody to say 'I tried'. It's very funny. Halfway through it stops being funny, and she doesn't seem to notice."
    if "natsuki" in left_girls:
        "She doesn't look at Sayori once. She looks at me, catches it, and looks at the floor as if the floor had said her name."
    "Yuri reads second. She's shaking so badly that the paper rattles, and then the first line comes out, steady and low, and everyone in the room leans in. It's about a door left open in the dark, and what comes through."
    if "yuri" in left_girls:
        "The last line lands on me. She hears it land, and she goes very still, as if stillness could take it back."
    "When she finishes, nobody claps for a full three seconds. Then it comes, all at once, loud and surprised, and she goes the colour of a tomato and hides behind her book."
    $ ch11_watched_all = True

    show sayori 1a zorder 2 at t11
    "Then it's Sayori's turn. She's wearing the pink ribbon, with her hair brushed, and the smile. She walks up to the front the way she does everything, a little too fast, and nearly trips over the crate."
    s 4a "Hi. Okay. I wrote this one last night. It's not very good, so... please be nice."
    $ heavy = getattr(renpy.store, "sp_heavy", 0)
    $ light = getattr(renpy.store, "sp_light", 0)
    if heavy > light:
        call afr_poem("sayori", "Weather", "I have been the sunny one\nso long I forgot it was a job.\n\nThere are days I am all rain\nand I tidy the rain away.\n\nThere is someone who sits\non the floor with me anyway.\nHe does not count.\n\nI count for both of us,\nand it never comes out right.\n\nWhat if I stopped?\nWhat if the numbers just\nran out of paper?")
    else:
        call afr_poem("sayori", "Weather", "I have been the sunny one\nso long I forgot it was a job.\n\nThere are days I am all sky\nand days I am only small.\n\nThere is someone who stays\nwhatever the weather does.\nHe does not count.\n\nI count for both of us,\nand it never comes out right.\n\nWhat if I stopped?\nWhat if the numbers just\nran out of paper?")
    $ sw_kept = afr_word(sw, 5, "")
    $ sw_also = afr_word(sw, 0, "")
    if sw_kept:
        "She doesn't read the line I gave her. I asked her to remember [sw_kept], and I think she kept it anyway."
        if sw_also and sw_also != sw_kept:
            "I also asked her to remember [sw_also]. She didn't read that one either."
    else:
        "I don't recognise the lines. She wrote this one without me."
    show sayori 1h zorder 2 at t11
    "I look up from the paper. The whole room's gone still. I can hear a clock. I don't remember there being a clock in the room."
    s 1h "That's it. Thank you for listening."
    "There's a pause, and then the applause starts, and it's genuine, and warm, and I clap until my hands sting. Across the room I see Natsuki wipe her eye with the heel of her hand, furiously, as though it's the hand's fault."
    "When it dies down, Sayori's still standing there, looking down at me. She isn't smiling now. For the first time in a week, I think her face is her own."
    hide sayori
    return

label s11_last:
    scene bg club_festival
    with wipeleft_scene
    play music t9
    "The courtyard has gone amber. The lanterns are lit. I find Sayori back in the club room, on a desk by the window, ribbon in her lap, the icing still on her cheek from the stall."
    show sayori 1l zorder 2 at t11
    "She doesn't turn round. Outside, the field is a line of small lights. The sun has already gone."
    s 1l "I counted the room during the poems. Do you know what it came out as?"
    mc "What?"
    s 1d "Everyone. Every single person was getting exactly the right amount. And it didn't feel good. It felt like nobody was actually there."
    "She laughs, once, small and cracked."
    s 1h "That's the problem with fair. There's no room left for the actual people."
    "She slides off the desk and stands in front of me, close enough that I can see the faint freckle by her ear and the loose thread on the cuff of her sleeve. I think she looks very tired, and very brave."
    s 1g "I think I've worked it out. I think I know what I'm supposed to ask you. It's the only question left."
    s 1x "If you only had one more hour, who would you spend it on?"
    "I think it's the end of the loop. I can feel it, or I think I can, the way you feel a step in the dark. The whole room's holding itself still, waiting for what I'll say, and above it, behind it, there's something else listening."
    $ s11_peel = afr_peel("sayori")
    if s11_peel:
        call afr_play("sayori", s11_peel, "")
        return
    $ s11_final = ""
    while not s11_final:
        menu:
            "Keep the hour, and leave room in it.":
                mc "I'd spend it with you. Not instead of them. There's still room."
                $ s11_final = "A"
            "Let the hour be only her.":
                mc "You. The whole hour. I won't split it."
                $ s11_final = "B"
            "Answer her without using his voice." if aware >= aware_true:
                $ s11_final = "C"
            "{color=#777777}Close the game{/color}":
                call afr_close_try("sayori")
    call afr_final("sayori", s11_final)
    return


# ---------------------------------------------------------------
# Aiko in the crowd, with a camera she does not know how to use.
# ---------------------------------------------------------------
label s11_aiko:
    scene bg courtyard_day
    with dissolve
    $ afr_cameo("sayori_mum", "home", "neutral", "right")
    "Near the gate, a woman in a cardigan is holding a disposable camera at arm's length and squinting through the wrong end. It takes me a second to recognise her out of context. It's like seeing a teacher at the supermarket."
    sayori_mum "[player]! Oh, thank goodness. Which end do I look through? The nice girl at the gate said, but I think she was being polite."
    mc "The little window. The other one's the flash."
    sayori_mum "Of course it is. Of course. I'm sixty percent sure I've been photographing my own thumb for ten minutes."
    "She laughs, and presses it into my hands to have a go. It's lighter than I thought. A small plastic thing, with a wheel that clicks."
    $ s11_aiko_seen = True
    if s10_mum_talk == "promise":
        sayori_mum "You're keeping your promise. I can tell. You've got the face of a boy who's been awake all night, standing guard."
        mc "I haven't been guarding anything. I've just been... around."
        sayori_mum "That's what guarding is, my love. It's being around, and pretending you aren't."
        $ attend("sayori", 1)
    elif s10_mum_talk == "brush":
        sayori_mum "Thank you for the other day. I know you said she was happy. I pretended to believe you. I think we both know how that went."
        mc "I'm sorry. I should have said something true."
        sayori_mum "You said what you could. Say a true thing today, if you get the chance. Even a small one."
    else:
        sayori_mum "You asked me what I was frightened of. Nobody ever has. I've been thinking about it all week, in the car, in the kitchen, in the queue at the chemist."
        sayori_mum "I decided I wasn't frightened, in the end. I decided I was only tired. Tired of waiting to be frightened."
    if keepsakes["sayori"]:
        sayori_mum "Oh! That's one of the good biscuits. She only wraps the really special ones in napkins. She did it when she was six, for her teacher, and when she was nine, for a boy who moved away."
        "I realise I'm holding it. I'd put my hand in my pocket without thinking."
    "She takes the camera back and, with enormous concentration, photographs me. The shutter clicks like a very small door."
    sayori_mum "There. Evidence. I'll show it to her when she's forty and has forgotten that you used to be tall."
    $ afr_cameo_hide("sayori_mum")
    return

# ---------------------------------------------------------------
# The hour before the readings: the stalls.
# ---------------------------------------------------------------
label s11_stalls:
    scene bg courtyard_day
    with dissolve_scene_full
    play music t3
    $ s11_stalls_seen = []
    $ s11_slots = 2
    $ int_today = False
    "Between the opening and the readings there's an hour with nothing in it. It's the best kind of hour. Every stall has opened, every banner is up, and the sun's reached the part of the courtyard where the lanterns hang."
    "I can reach only so many of them. I know that before I've taken three steps, and the knowledge sits like a stone in my shoe. The four of them are in four different corners, and the paths between don't cross."
    while s11_slots > 0:
        menu:
            "Which stall do you go to? ([s11_slots] left)"
            "Sayori's biscuit table." if "sayori" not in s11_stalls_seen:
                $ s11_pick = "sayori"
            "Natsuki's cupcake table." if "natsuki" not in s11_stalls_seen:
                $ s11_pick = "natsuki"
            "Yuri's tea and books stall." if "yuri" not in s11_stalls_seen:
                $ s11_pick = "yuri"
            "Monika's sign-in desk." if "monika" not in s11_stalls_seen:
                $ s11_pick = "monika"
        $ s11_stalls_seen.append(s11_pick)
        $ s11_slots -= 1
        call expression "s11_stall_" + s11_pick
        $ attend(s11_pick, 1)
        $ s11_other = afr_most_neglected_except(s11_pick)
        if s11_slots > 0 and not int_today and neglect[s11_other] >= 3 and renpy.random.random() < 0.65:
            call neglect_interrupt(s11_pick, s11_other)
            scene bg courtyard_day
            with dissolve_scene_full
        elif s11_slots > 0:
            "I leave the stall, and as I go I feel the others watching my back."
    python:
        s11_skipped = [g for g in girls if g not in s11_stalls_seen]
        for s11_g in s11_skipped:
            neglect[s11_g] += 1
    $ s11_s1 = afr_gname[s11_skipped[0]]
    $ s11_s2 = afr_gname[s11_skipped[1]]
    "That leaves [s11_s1] and [s11_s2]. I look for them across the courtyard, and then I look at my watch, and the watch says the readings start in four minutes."
    "I did what I could with the hour. It's what I'll keep telling myself, anyway."
    stop music fadeout 2.0
    return

label s11_stall_sayori:
    show sayori 1a zorder 2 at t11
    "Sayori's table is a small tower of biscuits on a doily, with a hand-lettered sign: FREE. TAKE ONE. IT'S FINE. There's a queue, a short one, and every person in it gets a smile, a biscuit and a very specific compliment."
    s 1a "You like the red jumper. It's a good red. Here, take two, one's for later."
    "By the time I reach the front of the queue, she's quite pink, and I'm not sure all of it is the sun."
    if "sayori" in left_girls:
        s 1l "Oh. Hi. You came. I wasn't... I mean, I was going to be fine whether or not you did."
        "It's the sort of sentence that has taken her an hour to build and a second to say. I take the biscuit. It's the least I can do and the most I'm allowed."
    elif afr_promise_state("sayori") == "kept":
        s 4a "You came. You said you would and you came. I'm going to write it on my arm so I remember."
        "She actually does it. She takes the pen from behind her ear and writes COMED on her wrist. She's spelt it wrong and she knows."
    elif afr_promise_state("sayori") == "broken":
        s 1l "Oh. Hi. It's okay. About the thing. I'm not upset, honestly. I've got loads of biscuits."
        "She hands me one with both hands and doesn't look up. It's warm. She must have kept it under her cardigan."
    elif afr_promise_state("sayori") == "mixed":
        s 1k "You came. Some of the things you said you'd do, you did. Some of them you didn't. I kept both lists. I didn't know which one to put on my face."
        "She smiles anyway, a little late, and holds out a biscuit as if the biscuit could pick a list for her."
    else:
        s 1b "It's the end of the festival in about an hour, and I've never told you what I like about this one. It's that nobody's counting who comes. They just come."
        "She hears herself and gives a small, startled laugh. \"Okay. That was a lie. I'm counting. I'm counting the whole queue.\""
    if neglect["sayori"] >= 3:
        "There's an edge on her brightness, a hard little shine, like glitter on a scab. She leans in across the table, and her voice drops."
        s 1h "Are you going to see the others after this? It's okay if you are. It's just that I'd like to know how long I've got."
    menu:
        "\"As long as you want.\"":
            mc "As long as you want. I'm here."
            $ afr_overhear("sayori", "I'm here.", "I'm hers.")
            if route == "sayori":
                $ control += 1
            else:
                $ attend("sayori", 1)
            s 4r "Don't say it like that. I'll only believe you."
        "\"I'll come back before the readings.\"":
            mc "I'll come back before the readings. Save me a biscuit."
            $ afr_overhear("sayori", "I'll come back before the readings.", "I'll come back after the readings.")
            $ attend("sayori", 1)
            s 4a "I'll save you the one with the most sugar. For emergencies."
        "\"Give me one for Natsuki, too.\"":
            mc "Can I take one over to Natsuki? She'll say she doesn't want it."
            s 1a "Of course. Take three. She'll say she hates them and then she'll eat all three."
            $ attend("natsuki", 0)
    hide sayori
    return

label s11_stall_natsuki:
    show natsuki 1c zorder 2 at t11
    "Natsuki's table is a battlefield of cupcakes. There are forty of them, frosted in six colours, and a hand-drawn menu with a tiny manga rabbit in the corner who's pointing at the price. She's stacking boxes with an air of grim competence."
    n 1c "Don't touch the pink ones. They're for the judges. The blue ones are fine. The ones with the wonky faces are the ones I made when I was mad. Those are the best."
    "I pick up one of the wonky ones. It has an angry face piped on in black, and one eyebrow higher than the other."
    if "natsuki" in left_girls:
        n 1l "...You can have it. Free. It doesn't mean anything. I made too many."
        "She doesn't look at me. She takes a long time to find a napkin."
    elif afr_promise_state("natsuki") == "kept":
        n 4b "You actually came. Not that I'm surprised. I only mean it's good, because I made you one. A proper one. Don't tell anybody."
        "She slides a small box across the counter. Inside, there's a cupcake with a tiny frosted manga cover, and the title is misspelt in a way I understand she did on purpose."
    elif afr_promise_state("natsuki") == "broken":
        n 1l "Oh. It's you. You're... I thought you were coming earlier. It's fine. I wasn't waiting. I was just standing here, in the exact same place, for the same reason."
        "It's meant to be sarcastic. It lands somewhere closer to the bone, and she hears it land, and busies herself with the boxes."
    elif afr_promise_state("natsuki") == "mixed":
        n 5s "You showed up. Don't look so pleased. I remember the ones you kept, and I remember the ones you didn't. I'm not doing the maths out loud."
        "She slides a cupcake across anyway, then pulls the tray back an inch, as if she hasn't decided."
    else:
        n 5s "Everyone says the same thing about the ones that look bad. 'Oh, it's the thought that counts.' I hate that. I want it to count because it's good."
        "She holds out a cupcake so I can look at it properly, and it is, in fact, good. I tell her, and she goes a very fine pink."
    if neglect["natsuki"] >= 3:
        n 1l "Everyone asks if I'm okay. I'm not even doing anything. I'm standing behind a table and everyone's asking if I'm okay. It's like they know something I don't."
        "She puts down the box she's holding. Her hand's trembling. She notices me noticing, and tucks it into her sleeve."
    menu:
        "\"They're brilliant. I mean it.\"":
            mc "They're brilliant. The angry ones especially."
            $ afr_overhear("natsuki", "They're brilliant.", "They're finished.")
            $ attend("natsuki", 1)
            n 4b "Obviously they are. I mean. Well. I made them, so."
            "It comes out half-hearted, because the smile in it is real, and she doesn't know where to put it."
        "\"Do you want a hand with the boxes?\"":
            mc "Do you want a hand with the boxes?"
            $ attend("natsuki", 1)
            n 1c "...Hold that end. No, the other end. Honestly."
            "We carry a tray of frosted wonders across the courtyard together, and she tells me which of the passing students she thinks would eat them with their mouths open."
        "\"Is everything okay at home?\"":
            mc "Is everything okay at home? I've been wondering."
            $ noticed += 1
            n 1l "That's not a cupcake question."
            n 1c "...It's fine. It's the same. It's always going to be the same until I'm old enough to leave. Eat your cupcake."
            "She doesn't say anything else, but she doesn't push me away, either. She turns the little rabbit sign so that it faces both of us."
    hide natsuki
    return

label s11_stall_yuri:
    show yuri 1a zorder 2 at t11
    "Yuri's stall is a small, dim cave inside the bright courtyard. She's draped a dark cloth over the table and set out a row of second-hand paperbacks, a flask of tea, and a hand-lettered sign: PLEASE HANDLE GENTLY. THEY'VE BEEN THROUGH A LOT."
    y 1a "Hi. Um. Do you want some tea? It's jasmine. Don't worry if you don't like it. Nobody does. I mean, nobody who isn't me."
    "She pours it into a paper cup with a hand that's almost steady. I take it. It's warm in a way the day isn't."
    if "yuri" in left_girls:
        y 1u "You came. I... I didn't think you would. Sorry. That sounds like I didn't want you to. I did. It just felt like a lot to expect."
        "She straightens a book that's already straight."
    elif afr_promise_state("yuri") == "kept":
        y 2a "You kept it. The promise. I thought... I didn't mind if you couldn't. I made peace with that. But I'm very glad."
        "Her hand stays on a small, worn paperback under the cloth. She doesn't lift it."
    elif afr_promise_state("yuri") == "broken":
        y 1u "It's all right. It really is. I'd already planned what to say if you didn't come. It was a good speech. I'll never get to use it, so thank you for that."
        "It's meant to be a joke. She laughs at it in the wrong place, a beat too late."
    elif afr_promise_state("yuri") == "mixed":
        y 2a "You kept some of it. And some of it... I practised not minding. I'm still practising. I'm glad you came to the stall."
        "She turns a paperback over, then back, as if the cover might tell her which half of the promise to mention."
    else:
        y 2v "It's strange, isn't it? A stall full of books. People walk past, and they read the spines, and they decide in a second which ones are for them. It's the quickest kind of being chosen."
        "She turns a book over in her hands, spine up, and puts it down very carefully."
    if neglect["yuri"] >= 3:
        y 1u "There's a thing I do. When I'm waiting. I count how many people look at the stall and keep walking. It's forty-one so far. It was thirty-nine when you arrived. I'm sorry. That's not a thing to say to a person who's come to see you."
        "She tugs at her cuff, and I find something to read on a book spine, and neither of us says a word about the counting."
    menu:
        "\"Forty-one is a bad count. Let's fix it.\"" if neglect["yuri"] >= 3:
            mc "Forty-one's a bad count. Let's fix it. I'll stand here with you for a bit."
            $ attend("yuri", 1)
            y 1u "You don't have to. But... if you did, it might not be so bad. It could be forty-one and one."
            "We stand there for ten minutes, and in that time we sell four books and a great deal of tea. She laughs once, a startled, rusty sound."
        "\"Can I borrow the book under the cloth?\"" if afr_promise_state("yuri") == "kept":
            mc "Can I borrow the book? The one you won't quite let go of."
            $ afr_overhear("yuri", "Can I borrow the book?", "Can I keep the book?")
            $ attend("yuri", 2)
            y 2a "It's the one I read when I was eleven. My father's handwriting is in the margin. I don't lend it."
            y 1u "But you kept your promise, so... please bring it back. Not because of the book."
            "She puts it in my hands and then folds hers, as if she needs them to be empty."
        "Stay a minute." if neglect["yuri"] < 3:
            mc "I'll stay a minute. The tea's still hot."
            $ attend("yuri", 1)
            y 1a "Oh. Then I'll... I'll pour it properly."
            "We don't sell anything. She stops counting the people who walk past, which I think was the point."
        "Drink the tea and say nothing.":
            "I drink the tea. It's bitter and floral and it takes the edge off the afternoon. She watches me finish it with a kind of anxious tenderness."
            y 1a "...Was it all right?"
            mc "It was lovely."
            $ afr_overhear("yuri", "It was lovely.", "It was lonely.")
            "She looks as though I've handed her a medal."
    hide yuri
    return

label s11_stall_monika:
    show monika 1a zorder 2 at t11
    "Monika's desk is the sign-in table at the front of the courtyard, with a stack of programmes and a long clipboard. She's seated behind it like the most competent receptionist in the world, greeting each arrival by name."
    m 1b "Good afternoon. Programme? Wonderful. Oh, and don't forget to put your name down for the open mic. It's tonight, though I suppose you know that."
    "She looks up from the clipboard, and for an instant her face goes quite still, like someone who's heard her name from across a crowded room."
    if "monika" in left_girls:
        m 2b "You came over. After everything. How very civil of you."
        "She smiles at me with absolute precision. It's the smile of somebody setting a table for a guest she's decided to forgive in advance."
    elif afr_promise_state("monika") == "kept":
        m 1b "You remembered what you said. I have to admit I'd prepared for the alternative, and it's surprisingly unsettling to be proven wrong."
        "She lowers her voice. \"Thank you. I'm not used to being surprised. It's a very nice feeling. It's like coming up for air.\""
    elif afr_promise_state("monika") == "broken":
        m 2b "No, don't. Don't apologise. It would only force me to say that it doesn't matter, and I'd rather not lie in front of the programmes."
        "She writes a name on the clipboard in her immaculate hand. She presses a little too hard, and the pen goes through the paper."
    elif afr_promise_state("monika") == "mixed":
        m 1c "You kept some of what you promised, and not the rest. I wrote both down. I prefer a complete record, even when it isn't a comfortable one."
        "She taps the clipboard once, then smiles, and the smile is warmer than the sentence."
    else:
        m 1a "I've been thinking about what happens afterwards. After the festival. After today. I've been thinking about it a lot, actually."
        "She taps the clipboard against her knee, once. It's a nervous gesture, and the most human thing I've seen her do all week."
    if neglect["monika"] >= 3:
        m 2b "Everyone's very busy being kind to each other today. It's lovely. I'm the president. I've arranged the whole thing so everyone could have a place to stand. I'm not sure why I'm the only one who hasn't been given one."
        "She says it with a bright, composed smile, and my stomach drops, because I've heard the sentence before. I think I heard it on a morning I can't place."
    menu:
        "\"You've done an incredible job.\"":
            mc "You've done an incredible job. All of it. I mean that."
            $ afr_overhear("monika", "I mean that.", "I mean you.")
            $ attend("monika", 1)
            m 1b "Thank you. Truly. Do you know, it's the first time anyone's said it without wanting something afterwards?"
        "\"Come and sit down. Five minutes.\"":
            mc "Come and sit down with me. Five minutes. The queue can wait."
            $ afr_overhear("monika", "The queue can wait.", "The queue can leave.")
            $ attend("monika", 1)
            m 1a "I can't. I really shouldn't. There's the... all right. Five minutes."
            "She comes round the desk. We sit on the low wall together and watch the lanterns sway, and she doesn't say anything clever for the whole five minutes. It's the nicest thing I've ever heard her do."
        "\"Monika. What's going on with the clock?\"":
            mc "Monika. What's going on with the clock? You know something."
            $ aware += 1
            m 2b "...Not here. Not with so many people. Ask me after the readings."
            "She says it quietly and with perfect control, and she squares the stack of programmes so that every corner lines up."
    hide monika
    return

# ---------------------------------------------------------------
# After the readings. The room goes wrong, and Monika has had enough.
# ---------------------------------------------------------------
label s11_crisis:
    scene bg corridor_festival
    with wipeleft_scene
    play music t8
    "The readings are over, and the crowd's thinned to the people who don't want to go home. I slip out into the corridor for air, and the corridor has changed in some way I can't name."
    "The lanterns have stopped swaying. Every one of them hangs perfectly still, as if somebody's pressed pause on a very large toy. Out in the courtyard a hundred voices are still talking, and none of them is louder than the next."
    "I count them. I don't mean to. Four lanterns, then eight, then sixteen. They're all blinking in the same order."
    if "sarcastic" in fc_picks:
        "The sarcastic boy was right. I wish I hadn't looked."
    else:
        "Nobody told me to count them. I wish I hadn't started."
    call afr_meter_flash(1.0)
    show monika 2b zorder 2 at t11
    "Monika's standing at the end of the corridor, beside the door to the storage room. She isn't holding the clipboard. I realise that I've never seen her without something in her hands, and without it she looks suddenly younger, and not at all in control."
    m 2b "Walk with me. Please. Just a minute. I need to say something and I can't say it in front of a room."
    "She opens the storage-room door and holds it, and I go through, because the other option is to stand in a corridor full of frozen lanterns and wait for them to start again."
    scene bg club_festival
    with dissolve
    show monika 2a zorder 2 at t11
    "It isn't storage at all, on the other side. It's the club room, empty, the way it was before the stars went up, and I think I'm not meant to ask how the door works."
    m 2a "I was going to explain the mornings. I had it ready. It was going to sound fair."
    m 1d "It isn't fair. So I'm not going to say it in a cupboard, while the day is still going on outside."
    menu:
        "\"You can tell me later.\"":
            mc "You can tell me later. Not in here."
            $ attend("monika", 1)
            $ s11_crisis = "help"
            m 1d "Later. Yes. If there is a later that isn't this same room."
        "\"Is this about the door?\"":
            mc "Is this about the dark above the door?"
            $ aware += 1
            $ s11_crisis = "door"
            m 1a "You noticed that. Don't ask me what it is. Not yet."
        "\"I don't want to hear it.\"":
            mc "I don't want to hear it. Not today."
            $ control += 1
            $ s11_crisis = "refuse"
            m 2b "All right. Then we won't."
    "The door behind us opens, and the sound of the festival comes in, small and bright, a radio left on in another house."
    hide monika
    show sayori 1l zorder 2 at t11
    "Sayori's standing in the doorway with a paper cup in each hand and an expression I haven't seen on her in years. It's the face of someone who's walked into the middle of a sentence, and knows she was the subject."
    s 1l "I... I brought you both some juice. It's orange. It's the end of the festival and nobody's had anything to drink and I thought..."
    "She trails off. Nobody takes the cups."
    s 1h "How long have you been in here? I didn't see you come in. I looked. I looked everywhere."
    if s11_crisis == "help":
        "I should say something kind, and quick, and I find that I can't."
    s 1l "Monika, are you... are you crying?"
    "I turn. Monika has put one hand flat against her mouth and is breathing carefully through her fingers, like someone who's been told not to move. She doesn't take it away to answer."
    s 1g "Hey. Hey. It's okay. Here. Have the juice. It's only a bit warm."
    "She walks over and presses the cup into Monika's other hand and then stands there, on the wrong side of the room from me, between two people she's decided to look after, with nothing left in her own hands."
    if "monika" in left_girls or neglect["monika"] >= 4:
        m 2b "You shouldn't be nice to me. It's very confusing, and I've been awful to you."
        s 1l "You haven't. You've been... you. You've been sort of a lot, is all."
        m 1d "Yes. That's the fairest description anyone's given me."
        "She laughs, and the laugh is wet, and slightly broken. Sayori laughs with her, and it doesn't sound like a performance."
    else:
        "Monika's smile takes a moment to arrive, and when it does it's smaller than she meant it to be."
        m 1a "Thank you, Sayori. That was kind."
        s 4a "It's only juice."
    "For a moment it's three people in a room and a very large silence, and then all the lanterns in the corridor outside blink, together, and the whole building seems to take a breath."
    "Sayori's cup tips. A single orange stripe runs down her wrist. She doesn't look at it."
    s 1h "Did the lights do that on purpose?"
    menu:
        "Take her hand and hold it. Steady.":
            "I cross the room in three steps and take her hand, the wet one, and I hold it between both of mine until the trembling slows."
            $ attend("sayori", 2)
            $ s11_hold = True
            s 1l "It's okay. I'm okay. I just got a bit scared. I'm not scared now."
            "It's a lie, and a kind one. She squeezes my hand back, hard."
        "Ask if she felt it too.":
            mc "Did you feel that? The lights. I'm not going to pretend I know what it was."
            $ aware += 1
            $ s11_hold = False
            s 1h "I did. It's like there's a room behind the room, and I can feel the draught."
            "She says it matter-of-factly, and Monika shuts her eyes."
        "Tell her it's only the lights.":
            mc "It's only the lights. It's the festival. Everything's flickering because of all the extensions."
            $ control += 1
            $ s11_hold = False
            s 4a "Yeah. Yeah, probably. That would explain a lot."
            "She smiles, and it's the second time today that I've watched a smile get switched on like a lamp, and the room does not feel any warmer."
    hide sayori
    "Outside, the festival starts up again. There are voices and music and, somewhere, a child laughing. Monika puts the cup down on the desk very carefully, and straightens her skirt, and she's the president again. Only her eyes give her away."
    m 1b "Shall we go and finish the day? It's nearly the last hour."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Dusk. The last of the daylight, and the people who stayed.
# ---------------------------------------------------------------
label s11_dusk:
    scene bg courtyard_day
    with dissolve_scene_full
    play music t6
    "By the time the main stage goes dark, the courtyard has turned amber and the paper lanterns are being lit, one at a time, by a boy on a stepladder who seems to take enormous pride in it."
    "The crowd is mostly parents now, and small children with face paint, and teachers who have given up pretending they're on duty. Somebody's put a speaker on the wall, and it's playing something slow and old-fashioned that nobody can name."
    $ afr_cameo("principal", "uniform", "neutral", "right")
    "Mr. Aoki, the principal, is making his way along the lanterns with a clipboard and a very tired smile. He stops when he reaches me and looks as if he's about to deliver a speech, and then thinks better of it."
    principal "Well. That went rather better than anyone predicted. Including me. I had a bet on with Ms. Hayashi about the cupcakes."
    mc "Who won?"
    principal "She did. She said they'd be gone by two. I said three. I'm a fool and a gentleman."
    "He's quiet for a moment, watching the lanterns."
    principal "Your club's the first one in years to make this place feel like it's worth the trouble. I'd just like you to know that. Whatever else happens. I've seen what it costs, and I've seen how little thanks it gets."
    $ afr_cameo_hide("principal")
    "He goes off along the row, lighting no lanterns himself, and I stand holding the feeling that someone's been paying attention. It's a strange comfort. I'm not sure it's wholly a good one."
    $ s11_left_n = len(left_girls)
    if s11_left_n >= 1:
        $ s11_lg = afr_gname[left_girls[0]]
        "On the far side of the courtyard I catch sight of [s11_lg], with her back to the crowd, packing a bag with slow, steady care. She isn't looking at me. She hasn't looked at me in some time, and I can't blame her."
    if keepsakes["sayori"]:
        $ s11_keep2 = keepsakes["sayori"][0]
        "In my pocket, [s11_keep2] is still there. The napkin's gone soft. I keep touching it, as if it were a switch I could hold down."
    show sayori 1a zorder 2 at t11
    "Sayori finds me by the water fountain. She's got a paper lantern in one hand, unlit, and a smear of icing on her cheek that she hasn't noticed."
    s 1a "There you are. I've been looking everywhere. I did a lap. I did two laps. I went into the toilets and looked in all the stalls, and everyone was staring."
    mc "You looked in the stalls?"
    s 4r "Only the doors. I didn't look inside. Okay. A bit inside."
    "She laughs and pushes the lantern into my hands, and I hold it, and she stands there in the amber light looking at me with something almost like wonder."
    if s11_hold:
        s 1b "I keep thinking about before. When you held my hand. I thought, he didn't say anything clever. He just held on. And it was the best thing anyone's done all week."
    elif s11_crisis == "help" or s11_crisis == "door":
        s 1b "I'm sorry I walked in on you and Monika. I wasn't spying. I've been trying to make everyone's day nice, and I didn't know where else to put the juice."
        mc "You didn't interrupt anything. You gave her somewhere to put her hands."
        s 1a "Oh. That's a nice way to say it."
    else:
        s 1b "The fountain's the first quiet bit of the day. I almost didn't come over, in case I used it up."
    call afr_stolen("sayori")
    s 1l "My mum's here. I saw her by the gate. She's pretending she isn't, with a camera. It's very sweet and I'd like to hide in a bin."
    if s11_aiko_seen:
        mc "She asked me which end to look through."
        s 4a "Oh no. Oh no, she's got you too."
    "A group of children rush past with sparklers, and we both flinch, and then laugh at flinching. She takes the lantern from me and lights it with a lighter she's borrowed from someone, and it burns a soft, uneven orange."
    s 1a "Make a wish. You're supposed to. I'm not supposed to tell you what I've wished for. It's a rule."
    menu:
        "Make a wish out loud.":
            mc "I wish the lantern gets further than the gate."
            $ attend("sayori", 1)
            s 1l "That's not fair. That's the one I was going to wish."
            "She looks at the lantern, and then at me, and her mouth moves, and no sound comes out."
        "Make a wish silently.":
            "I close my eyes and make it, and I don't tell her what it is. I wish for something small and hard to name. When I open them she's watching me closely, as if she could read it off my face."
            s 1a "You've got a very honest face, you know. It's a bit of a problem."
        "Ask what she wished for.":
            mc "What did you wish for?"
            $ noticed += 1
            s 1l "I told you. I'm not supposed to say."
            s 1h "...But if I did, it wouldn't be about me. It never is. It's always about somebody else."
    "She lets the lantern go. It rises, wobbling, in the still air, and the light moves on her face like water. In the last glow I think I see a thin black line running across the top of it, like a crack in glass, before it settles back into her smile."
    hide sayori
    stop music fadeout 2.0
    return
