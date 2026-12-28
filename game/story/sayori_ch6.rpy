# Sayori route, Chapter 6: Equal Shares

default ch6_skipped_group = False

label sayori_ch6:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "Saturday, and the club room has become a workshop. Someone has dragged in a roll of brown paper, and there are paint pots on the windowsill, and the whole place smells of poster paint and warm cardboard."
    "The festival is only a few days away. It's close enough to smell, and to feel in your shoulders, and every time somebody laughs it sounds slightly too loud."
    show sayori 4a zorder 2 at t21
    show natsuki 1c zorder 2 at t22
    "Sayori is kneeling on the floor with a marker, drawing an enormous sun on a sheet of card, and getting more of it on her hands than on the paper. Natsuki is standing over her, arms folded, directing."
    n 1c "Not like that. You've got the rays too close. It looks like a hedgehog."
    s 4p "It's a hedgehog sun! That's what I wanted!"
    n 4b "Nobody wants a hedgehog sun, you dork."
    "She says it exasperated, but she crouches and takes the marker, and starts showing her how to draw a straight line without a ruler. Her hands are quick and sure. For a minute they are bent over the same page, heads almost touching."
    "I'm holding a brush I haven't dipped yet. I feel strangely like I'm watching through glass."
    hide natsuki
    hide sayori

    show monika 1a zorder 2 at t11
    "A hand touches my elbow, lightly, the way a nurse might. It's Monika, and she's smiling, and she's holding a clipboard against her chest like a shield."
    m 1a "Do you have a second? I won't keep you."
    "She doesn't wait for me to say yes. She walks me to the window, where the light is flat and white and nobody can read lips against it."
    m 2a "How have things been? With the club?"
    mc "Good, I think. Busy."
    m 1b "Busy. Yes."
    "She turns the clipboard over. On the back, in her neat small handwriting, are four names, each with a tally under it. I can see Sayori's has a lot of marks. I can see another that has only two."
    m 2b "I'm not trying to make you feel bad. Honestly. I just keep notes. It helps me look after people."
    m 1a "You've been spending a lot of time with Sayori."
    $ ms = attention["sayori"]
    $ mn = attention["natsuki"]
    $ my = attention["yuri"]
    "She doesn't say numbers. She doesn't have to. For a moment the tallies on her clipboard seem to hum, and I could swear that one of them reads [ms] and another [mn] and a third [my]."
    m 2a "It's lovely. I think she's happier than I've seen her in a long time."
    m 1c "But the others notice. They try very hard not to. Natsuki especially. It makes her go a bit spiky."
    m 1a "Would you mind spreading it out a bit? Just for a week? Equal shares."
    "She says it so reasonably that it's several seconds before I realise she hasn't asked a question."
    menu:
        "Agree. You'll try.":
            mc "Okay. I'll try to be fairer."
            $ control += 1
            $ attend("monika", 1)
            m 1k "Thank you. That's a relief. You really do make this easier."
            "She looks lighter, and a bit smaller, like someone who's put down a heavy bag. For a second her shoulders sag, and she catches them and straightens."
        "Say it isn't a competition.":
            mc "It's not a competition, is it?"
            $ aware += 1
            m 1d "No. Of course not."
            m 1c "It's just that when one person takes more, someone else gets less. That's arithmetic."
            "I wonder what she's carrying that makes her so exact about it."
        "Ask why she keeps notes.":
            mc "Why do you keep notes on all of us?"
            $ noticed += 1
            m 1d "Why do I... I'm the president. It's my job to notice."
            m 2a "And I'm good at it. I'm very good at it. It's one of the few things I've got."
            "She says it brightly, and it comes out too honest. She looks at the floor for a moment, and then back up with the smile restored."
        "Say you'll do what Sayori needs.":
            mc "I'll do whatever Sayori needs. She's my friend."
            $ control += 1
            $ attend("sayori", 1)
            m 1c "I know she is."
            m 1a "I just hope that's what she needs. And not just what she wants."
            "It's a good line, and I can't tell whether it's wisdom or a warning."
    show monika 1a zorder 2 at t11
    "Behind us, on the floor, a marker cap clicks. I turn. Sayori is looking up at us from the paper, with her mouth just slightly open and her hands very still."
    "She can't have heard. We were quiet, and we were by the window, and the others were making noise. I look at her, and she looks at me, and I know she knows."
    hide monika

    scene bg corridor
    with wipeleft_scene
    "I step out for water, because I need to be somewhere without paint. The corridor is cool and empty and tastes of chalk."
    "Footsteps behind me, small and quick. They stop, and start again, as though the person has changed their mind twice."
    show sayori 1g zorder 2 at t11
    s 1g "I wasn't listening."
    mc "I didn't say you were."
    s 1x "I wasn't. I was drawing. I just... happen to be good at hearing the bits that are about me."
    "She turns her marker in her fingers, round and round, like a baton she's forgotten how to hold. There's a black smear across her cheekbone."
    s 1h "[player]? Why do you spend so much time with everyone else?"
    menu:
        "You're the one that matters most.":
            mc "You're the one that matters most."
            $ control += 1
            $ attend("sayori", 2)
            s 4r "Say it again. No, don't. I want to keep the first one clean."
            "She tucks it somewhere inside her cardigan, like a letter. I can't shake the feeling that I've given her something she'll try to live on."
        "Everyone in the club matters.":
            mc "Everyone in the club matters."
            s 1k "Equally."
            s 1a "That's a good answer. Monika would like that answer."
            "It's the right answer. I can tell it's the right answer by how small she makes herself, and by how quickly she tells me it's fine."
        "I have to, someone has to eat the cupcakes.":
            mc "I have to. Someone has to eat the cupcakes."
            s 4p "Such a hero!"
            "She laughs until she notices I've stopped, and keeps going a little past that."
        "Are you jealous?":
            mc "Are you jealous?"
            $ aware += 1
            s 1g "Is that what it is?"
            s 1h "I thought jealous was about people. This feels like it's about minutes."
    "She leans on the wall next to me, and for a while neither of us says anything. Down the corridor, someone laughs, and a door shuts."
    s 1x "I don't want to be a person who takes up the room. I really don't. I've got a rule about it. It's rule... something."
    s 1a "But there's this thing I keep doing, where I want a bit more than I said. And then a bit more than that. It sneaks."
    mc "Wanting isn't a crime."
    s 1k "It's not. It's just very, very heavy, when you're the only one holding it."
    "I want to say that she isn't. I want to tell her it's already shared, that I've got half. But I'm aware that I'm also the person who's agreed, a minute ago, to give out portions."

    call side_visit(True)

    scene bg club_day
    with wipeleft_scene
    play music t2
    show sayori 1a zorder 2 at t11
    "When I come back, it's nearly time for the group reading, the one Monika has put on the board three weeks in a row. Everyone's drifting towards the middle of the room, picking up chairs."
    s "I had an idea while you were gone. You were gone a really long time."
    "It was two minutes."
    s 4a "Let's skip the group reading. Just us, in the corner, with the snacks."
    "She says it fast, with her chin down, like someone offering a gift they aren't sure is allowed. Behind her, I can see Yuri hesitating by the cushions, and Natsuki not looking at us very obviously."
    menu:
        "Agree.":
            mc "Okay. Just us."
            $ control += 2
            $ ch6_skipped_group = True
            $ neglect["natsuki"] += 1
            $ neglect["yuri"] += 1
            s 4r "Yes! I'll tell them. I'll tell them so they stay told."
            "She's gone before I can stop her. When she comes back she's holding two cups of tea and a packet of biscuits, and she hasn't looked at anyone's face."
            "From across the room, Yuri puts her book down very gently, as though it might wake somebody."
        "Keep the group together.":
            mc "We promised to read together."
            $ attend("natsuki", 1)
            $ attend("yuri", 1)
            s 1g "Okay. Together."
            "She holds my sleeve under the table for the whole reading, where nobody can see. It's a tiny, tight pressure, like a pulse."
        "Offer half and half.":
            $ control += 1
            mc "Half with them, half with you."
            s 1b "Which half is mine? Can I have the second one? The end of things is better."
            "The second half. I realise too late that I should have asked which one was shorter."
        "Let her decide.":
            mc "You decide. I trust you."
            $ control += 2
            s 1l "Me? You shouldn't let me. I'm really good at deciding."
            "She decides in the time it takes to blink, and I only realise afterwards that I never saw her face while she did."

    s 1a "Here. I wrote it while I was waiting."
    call afr_poem("sayori", "Saving", "I saved you a seat.\nI saved you the last biscuit.\nI saved you the good part of the afternoon.\n\nI saved, and saved, and saved,\n\nand if you have to go\nI can put you back\nto just before.")
    show sayori 1a zorder 2 at t11
    mc "Put me back where?"
    s 4a "Just before what? You're doing the face again."
    "I don't know what face. I put it away, and it goes slowly, like a loose tooth."
    if ch6_skipped_group:
        "At the far side of the room, I notice that Yuri has taken her cup out of the circle of chairs, and is holding it in both hands, as though it has stopped being for sharing."
        "Natsuki is gone. Her bag is gone. There's nothing left on her desk except a single folded paper cup, perfectly flat, as if it had been ironed."
    else:
        "The group reading goes on around us, and for once everything stays where it is. I stay between two people at all times, and nobody counts."
        "Natsuki catches my eye over her notebook and gives me a sharp little nod. It could mean thanks. It could mean don't push your luck."

    # A pull from Yuri
    show yuri 1u zorder 2 at t11
    "As the room empties, Yuri comes up beside me with her book held against her chest. She waits, as she always does, until there's a gap in the noise."
    y 1u "I only wanted to say... the thing you said about the margins. I haven't stopped thinking about it."
    y 2a "It's silly. I wrote a reply in the book, and I don't know whether to leave it there. Would you mind reading it? Only if you've time."
    "She isn't asking for anything. That's what makes it so hard to refuse. She's already half-turned, to make it easy to say no."
    hide yuri
    call switch_offer("yuri")
    if switch_pending or afr_ended:
        return

    scene bg residential_day
    with wipeleft_scene
    "On the way home she asks what I'm doing tonight, then answers for me, correctly."
    "I don't notice it until she's gone round the corner. It's only when I'm in my own kitchen, with the light off, that I realise she described my evening a full hour before I had it."
    "She said 'toast, and a podcast about lighthouses, and you'll fall asleep before the second one ends.'"
    "I did all three. In that order. I check the toast twice, to see if it's still warm."
    stop music fadeout 3.0
    return
