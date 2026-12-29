# Monika: the endings added in the ending plan (docs/endings_plan.md), and her three meta endings.
# Played from afr_final("monika", answer) in endings.rpy. Her earlier endings stay in route_monika.rpy.
# She is warm, polished and never flat. She never threatens anyone. Her worst endings are control done kindly, and a room that is too perfect.

init python:
    # Bar Sixty-One needs you to have stayed with her at the piano, and not looked away from her mother.
    afr_extra_conds[("monika", "good2")] = lambda: m10_piano in ("finished", "unfinished", "beside") and m11_mum in ("stayed", "said")
    # Attempt Forty-Two needs her to be both aware and neglected: the version of her that resets.
    afr_extra_conds[("monika", "dark2")] = lambda: aware >= 10 and neglect["monika"] >= 4
    # A Vote Of Thanks needs the whole club in the room for the vote.
    afr_extra_conds[("monika", "hid_a")] = lambda: not left_girls

# ---------------------------------------------------------------
# Answer A, share, when control has taken over: the lines that used to sit in chapter 11.
# ---------------------------------------------------------------
label monika_dark_bridge:
    "She smiles, and it's the right smile. It is exactly the one she practised."
    m 1a "Partners. Yes. That's... yes. That's what I'd have said, too. Word for word."
    return

# ---------------------------------------------------------------
# GOOD 2: Bar Sixty-One. Answer B, earned.
# ---------------------------------------------------------------
label ending_monika_good2:
    show monika 1c zorder 2 at t11
    "She doesn't say, 'Good.' I'd expected that. I'd expected the quick, warm, sincere voice that closes a subject. I think it's the one she's had ready since the first week."
    m 1c "'You're in charge.' It's what I've been trying to make you say for forty-one attempts. I thought it would feel like winning."
    mc "And?"
    m 1d "It feels like being handed a very heavy coat by someone who doesn't know it's heavy."
    "She takes a breath. She does the thing with her shoulders, the lift and the settle, the straightening that I've seen a hundred times. And then, deliberately, she lets them fall again."
    m 1a "I don't want to be in charge of you. I'd like to be in charge of nothing for one hour, if you'll let me. Can you do that? Can you not be a thing I'm responsible for?"
    mc "I think that's the easiest thing you've ever asked me."
    m 1b "It's going to be harder than it sounds. I'm very bad at it."
    scene bg monika_living
    with dissolve_cg
    play music t2
    "The piano is where it always is, under the window, with the vase dead centre on top. She takes the vase off. She puts it on the floor, which is such a small, wild act that I almost laugh."
    show monika 1a zorder 2 at t11
    m 1a "I'm going to play it all the way through. All of it. Past bar sixty-one. I've never once got to the end in front of someone who wasn't a teacher."
    mc "I'll be in the doorway."
    m 1d "No. Sit beside me. I don't want to play to a doorway."
    "I sit on the end of the stool. She makes room, and she doesn't glance at me to see if it's right."
    "She starts. It's lovely. It's very careful, and very good, and then, at the place where she always stops, the bar with the odd little falling figure in the left hand, she doesn't stop."
    "Her hands go through it. And then, a beat late, in the very next bar, she plays a wrong note. A clear, loud, entirely deliberate wrong note, right in the middle of the chord."
    "She doesn't flinch. She lets it ring. She keeps playing, round the bad note, through it, and at the end she lifts her hands and says, to the room: 'There. I got it wrong in front of you.'"
    m 1b "On purpose. I want it noted that it was on purpose. I wanted to know what it would feel like."
    mc "What did it feel like?"
    m 1k "Like nothing. Like absolutely nothing happened. The roof stayed on. You're still here. I think I might have been waiting thirty years for that to be true."
    "She lets her head drop onto my shoulder, for a second, no longer. It's the lightest touch. Her hair smells of rain."
    m 1a "Can you do me one more favour? The notebook. The one in the second drawer, with the blue spine, the one I think you've seen me writing in."
    "I fetch it. It's heavy. It's been written in very small, very neat handwriting, with a tally down the margin: forty-one little strokes in bundles of five."
    m 1c "Attempts. All the ways I tried to do it properly. All the notes on what went wrong, so I'd know to fix it next time. I'd like you to close it. I don't want to throw it away. I just want it closed."
    "I close it. It makes a soft flat sound. I put it back in the drawer, and she watches my hands do it, and she lets out a long, slow breath, one that I can tell she's been holding since before I knew her."
    "Her phone buzzes on the music stand. She looks at the screen. It says: Mother."
    show monika 1d zorder 2 at t11
    m 1d "I usually let it go. I'm going to answer it."
    "She puts it on speaker. I try to look like furniture."
    monika_mum "Monika? Is that you? I've only got a minute, the car's here. I wanted to say I loved the piece. I know it was ages ago, but I kept thinking about it."
    m 1a "Which bit?"
    monika_mum "The slow part. In the middle. It made me think of when you were small. That's all. I'm sorry, I've no idea what I'm trying to say."
    m 1b "It's all right, Mum. You said it fine."
    monika_mum "Well. Good. I must run. Eat something, won't you? Goodbye, darling."
    "That's it. It's thirty seconds. It's the smallest conversation I have ever heard, with nobody being brave in it. She puts the phone down very gently."
    m 1k "That was ordinary. Did you hear? It was just ordinary."
    "She laughs. She looks, for the first time since I've known her, like a girl who is sixteen minutes late for nothing."
    call monika_after("partner")
    call afr_end("Bar Sixty-One")
    return

# ---------------------------------------------------------------
# DARK 2: Attempt Forty-Two. Control done kindly: small edits, apologised for, repeated.
# ---------------------------------------------------------------
label ending_monika_dark2:
    show monika 1a zorder 2 at t11
    "She's very gentle about it. That's the thing I'll remember. It's the gentleness I've never been able to explain to anyone who wasn't there."
    m 1a "Of course. Of course, whatever you want. I'll take care of it."
    scene bg club_day
    with dissolve_scene_full
    play music t2
    "It's a Tuesday afternoon. The light in the club room is thin and gold, the particular late-September gold, and Sayori's cupcake wrapper is on the desk, and the window's open an inch."
    "I notice because the date on the board says the fourteenth, and it said the fourteenth yesterday."
    show monika 1b zorder 2 at t11
    m 1b "Hello, you. Did you sleep all right?"
    "She's got the cup in her hand. It's the same cup, with the same chip, in the same place. She's smiling. She's perfect. She looks as if she's been up all night."
    scene bg club_day
    with dissolve_scene_full
    "It's the fourteenth. Sayori's cupcake wrapper is on the desk. The window's open an inch."
    "The second time, one thing is different. Natsuki isn't here. She's been 'kept after class', and she's been kept after class both times, and somehow neither of us has seen her all day."
    show monika 1a zorder 2 at t11
    m 1a "I'm so sorry. I know it's strange. I'll explain, I promise. I just wanted today to go well."
    scene bg club_day
    with dissolve_scene_full
    "It's the fourteenth."
    "Yuri's away. Her mother's rung, there's a thing with a train. Sayori's cupcake wrapper is on the desk, and there's only one chair out, and it's mine."
    "The window's open an inch. I can hear the dustbin lorry two streets away. I can hear it exactly as I heard it the last time. And the time before."
    call afr_crack("Attempt forty-two. Attempt forty-three. Attempt forty-four.")
    show monika 1a zorder 2 at t11
    m 1c "I'm sorry. I'm so sorry. I know you know. I know you can tell. I'm not going to insult you by pretending."
    mc "How many?"
    m 1d "I've stopped writing them down."
    "She's holding the edge of the desk very lightly, with the tips of her fingers, the way you'd hold a rope."
    m 1d "Every time I try to do it properly, it's one small thing. A word that came out wrong. A look. You see it, and you go to someone else, and I can't bear that. So I put it right. Just that one line. I only ever change one."
    m 1c "I know it adds up. I know. I'm sorry. It's only that the version where you stay is so close. It's always so nearly there."
    scene bg club_day
    with dissolve_scene_full
    "It's the fourteenth. Sayori's cupcake wrapper is on the desk, and the window's open an inch. There's one other person in the room, and she's smiling, and she looks tired in a way that doesn't touch her face."
    "She does the apology again. She does it every time. It's beautiful, it's sincere, and it comes at exactly the moment it's needed, and I've begun to understand that it's part of the machinery."
    show monika 1a zorder 2 at t11
    m 1a "I am sorry. I'll make it right. This is the last one, I promise. Today is the day it works."
    "It ends where it started. It ends on the same afternoon I began on, in the same thin gold light, with the cup in her hand and the chip in its place."
    "There's one line changed. I can't tell which. I've looked, and looked, at the board and the window and the wrapper. It's something small, and kind, and it's been done to me."
    m 1a "Hello, you. Did you sleep all right?"
    call afr_end("Attempt Forty-Two")
    return

# ---------------------------------------------------------------
# HIDDEN, gentle: A Vote Of Thanks. Answer A, kept promises, her keepsake, her poem heard, nobody cold, all four at the club.
# ---------------------------------------------------------------
label ending_monika_hid_a:
    $ mh_keep = keepsakes["monika"][0]
    $ mh_poem = afr_heard("monika")
    show monika 1a zorder 2 at t11
    "She doesn't answer at once. She looks at the ceiling, and then at the window, and then, with a small and slightly rueful smile, she says, 'I have a motion.'"
    mc "A motion?"
    m 1b "I've had it drafted since September. I'd given up on ever having a reason to move it."
    scene bg club_day
    with dissolve_scene_full
    play music t2
    "On Friday she calls the meeting to order, and for once she doesn't stand at the front. She sits in the circle of chairs, in the same kind of chair as everyone else, with her hands in her lap."
    show sayori 1a zorder 2 at t41
    show natsuki 1c zorder 2 at t42
    show yuri 1a zorder 2 at t43
    show monika 1a zorder 2 at t44
    "Sayori has tucked her feet up on her chair, Natsuki is eyeing the biscuit tin like a suspect, and Yuri has a book open that she isn't reading. Monika waits until they've all looked up, and her smile comes in a beat late, and a little crooked."
    m 1a "Okay. Thank you for coming. There's one item on the agenda. I want to do it properly, so... bear with me. I might be bad at this."
    m 1b "I'd like to resign as president. And I'd like us to vote for the next one."
    "There's a silence. Sayori laughs, and then realises nobody else is, and puts her hand over her mouth. Natsuki says, 'What?', quite loudly. Yuri looks at her teacup as if it had asked her a question."
    n 4b "You can't just quit. Who's going to do all the... the schedules? The forms?"
    "Monika laughs, a little too quickly, and presses her fingertips together in her lap to keep them still."
    m 1a "That's exactly what I'd like us to find out. I've done all of it for so long that I don't know which parts needed me. I think it's about two parts in ten. ...Maybe three. I like to think three."
    "She holds up a sheet of paper. It's got four names on it, in alphabetical order, with a box next to each. She's drawn the boxes with a ruler."
    if mh_poem:
        $ mh_title = mh_poem["title"]
        m 1d "I'd like to say something first. I wrote a poem, once. '[mh_title]'. I read it out in this room, and all of you were so kind. I think it was kind of you because you could see how much it cost."
    else:
        m 1d "I'd like to say something first. I wrote a poem, once, and read it out in this room, and all of you were so kind. I think it was kind of you because you could see how much it cost."
    m 1c "I'd like not to have to pay that every time. I'd like to be somebody who's allowed to be bad at something here."
    "She puts the paper in the middle of the circle. Nobody touches it for a minute. And then Sayori, very solemnly, takes the pen."
    "They vote on a scrap of paper each, folded, in an old biscuit tin. Natsuki counts. Yuri checks the count. Sayori eats the biscuit that's left, and says that it's part of the process."
    "It's a tie, twice, and then it isn't. Yuri wins, narrowly, by one vote, and she goes the colour of a tomato and says she'd like to recount."
    y 2v "I can't. I'm not... I'd be terrible at it. I'd forget to book the room."
    m 1a "Then we'll book the room. That's the whole point. It's a club. Somebody drops something, and somebody else picks it up."
    "And then, quietly, while everybody's busy arguing about the biscuit tin, the thing happens."
    call afr_meter_flash(1.6)
    "There's a small window in the corner of the room. It's pale blue, with four lines of figures and the faint grid of a spreadsheet. They're all the numbers I've never been supposed to see. They flicker, steady, and wait."
    "She sees it. Of course she sees it. She looks at it for a long moment, without anger, the way you look at a thing you've lived beside for years."
    m 1a "Goodnight. Thank you for keeping count. I think we can stop now."
    "The window folds itself in half, then in half again, and goes out, like a lamp at the end of a long day. Nobody else looks up. Nobody else knows."
    "There's a feeling in the room I don't have a word for. A gap where something was. Nobody has put anything in it, and nobody's afraid of the empty place."
    "On the way out, she touches my sleeve. She doesn't say anything. She's looking at my pocket, where [mh_keep] is, and she doesn't say that, either."
    call afr_end("A Vote Of Thanks")
    return

# ---------------------------------------------------------------
# HIDDEN, dark: The Last Reset. Answer B, control 8 or more, aware 12 or more, Tick The Box seen.
# Nobody is hurt on the page. Everybody just agrees. Slot for the harder version: monika_hid_b_slot.
# ---------------------------------------------------------------
label ending_monika_hid_b:
    show monika 1d zorder 2 at t11
    m 1d "'You're in charge.' You've said that to me before. You've said it in so many ways that I can't tell which of us is the repeat."
    "She isn't looking at me. She's looking at the empty chairs, and I have the sudden, ridiculous impression that she's counting them."
    m 1c "I've been so careful. Forty-one times I've been careful, and fair. And fair doesn't work. Fair is why they're always, always in the way."
    m 1a "I'm going to stop trying to be fair now."
    scene bg club_day
    with dissolve_scene_full
    play music t7g
    "It's the same room. It's tidier. That's the first thing I notice, and it's so slight that it takes me a minute to see why it's frightening: all the chairs are the same."
    show sayori 1a zorder 2 at t41
    "Sayori's by the window. She's smiling. She says, 'Hi!' She's perfect. She says it on exactly the right beat, with exactly the right little wave, and her hair is perfect, and the bow is perfect, and there is no cupcake wrapper on the desk."
    s 1a "Isn't today lovely? I think today's going to be lovely."
    "She says it twice. She says it the same way twice."
    show natsuki 1c zorder 2 at t42
    "Natsuki arrives, and it's not the arriving she does. It's quiet. It's a nod. She doesn't glare. She doesn't mention the manga. She sits down and says that she agrees with whatever Monika thinks."
    n 1c "Monika's right. I think she's right about everything."
    show yuri 1a zorder 2 at t43
    "Yuri comes in last, so smoothly that the door doesn't move. She doesn't hover. She takes her place. She says something about the weather, and it's a very pleasant sentence, and I realise that I could have written it."
    y 1a "It is a beautiful day. I think we should all be happy."
    show monika 1a zorder 2 at t44
    "They're all smiling. They're all smiling in the same direction, at the same rate, in the same light, as if somebody had set a dial."
    m 1a "Isn't this nice? Isn't it nice, for once? Nobody's being difficult. Nobody's tired, or sad, or counting. I made it so everyone's just... fine."
    mc "Where are they?"
    m 1c "They're here. They're right here. You're looking at them."
    mc "No. Where are the real ones?"
    "It's the first time in a long while that something I say makes her flinch. The smile holds. It holds for four seconds. Then it comes off very slowly, like a plaster."
    m 1d "You can see it. Of course you can. You've always been able to see it. That's what I like about you. That's what I can't stand."
    call afr_crack("Everyone agrees.")
    "Nobody is hurt on the page. That's what I keep arriving at, as I stand in that perfect room with its perfect light. No one is hurt. Everyone's just exactly as nice as she needs them to be."
    call monika_hid_b_slot
    m 1c "I wish you couldn't see it. I'd like to be able to reset the one thing that I can't. I'd give anything."
    "The others are still smiling. All three of them are looking at me, tilting their heads at exactly the same angle, waiting for me to say that it's fine."
    "It's a very good room. I think she's made it the way she'd have wanted to find it, the first time she walked in."
    call afr_end("The Last Reset")
    return

# An empty slot, left on purpose for a harder version of this ending, written by the author of the mod.
label monika_hid_b_slot:
    return

# ---------------------------------------------------------------
# The three meta endings. The player answers as himself. Which one plays is decided by afr_ending_key.
# ---------------------------------------------------------------
label monika_meta_open:
    "I set him aside and answer her myself."
    show monika 1c zorder 2 at t11
    m "Hi."
    m "I had a speech for this. I don't think I want it."
    m 1d "What do you actually want? For this to last, for me to be honest, or to be able to leave?"
    return

# Never changed girl, the fourth wall is not thin: you want it to last.
label ending_monika_meta_steady:
    "I've never gone to anyone else. It's the one thing I can say without checking the room. I came to her club, and I stayed in it."
    call monika_meta_open
    mc "I want it to last."
    "She doesn't smile straight away. She looks at me for a second too long, as if she's checking the answer against one she'd prepared."
    m 1a "Then we build it small enough to keep. And you don't have to pretend you're always here. I'd rather have the real hours."
    call monika_after("partnership")
    call afr_end("Meta: Partnership")
    return

# Changed girl at least once: she knows you came to her from somebody else.
label ending_monika_meta_crossed:
    "She knows. Of course she knows. She is the only one in the whole room who has kept a record, and she looks at me as if she were holding a page I haven't seen."
    "I went to someone else, and I came back, and she remembers every attempt in which that happened."
    call monika_meta_open
    mc "I want the truth. And I want you to have it too. Whatever it is."
    m 1c "I don't know if I love you or if I love being the one you can't look away from."
    m "I'd like time to find out. Will you let that be unfinished?"
    mc "Yes."
    "It's the honest answer. It isn't a promise, and it isn't a refusal. It's an open page."
    call monika_after("honest")
    call afr_end("Meta: Honest Minutes")
    return

# Never changed girl, the fourth wall is thin: you want to be able to leave.
label ending_monika_meta_quiet:
    "I've seen the numbers. I've seen the box in the corner that counts the minutes, and I've never changed girl, and I've seen enough to know what's holding her up."
    call monika_meta_open
    mc "I want to be able to leave. That's all. I don't want to, but I want to be able to."
    m 1c "...Okay."
    "She opens the door herself, and holds it."
    call monika_after("adjourned")
    call afr_crack("Meeting adjourned. Thank you for coming.")
    call afr_end("Meta: Adjourned")
    return
