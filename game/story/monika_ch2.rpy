# Monika route, Chapter 2: Minutes

default m2_spoke_up = False
default m2_walked_home = False

label monika_ch2:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "On Tuesday, she runs the meeting. It's the first time I've watched her do it properly, from a chair near the front, with nothing to do but notice. I have never seen anything like it."
    show monika 1a zorder 2 at t11
    "She stands beside the whiteboard with her clipboard held loosely, as if she doesn't need it. She doesn't raise her voice. She lets a pause do the work, and the room settles around it. Natsuki stops fidgeting. Yuri puts her book down. Sayori sits up so fast she knocks her pencil case off the desk."
    m 1b "Right. Festival week. Apologies for the weather, which is entirely my fault."
    "A laugh goes round, small and real. She smiles, and the smile's warm, and it lands on each of us in turn like a hand on a shoulder. I find I'm smiling too, without remembering deciding to."
    "She goes through the agenda in four minutes. Every item comes with a name attached, and a time, and a small joke. Somebody asks a question, and she answers it before they've finished. Twice, someone starts to disagree, and she's already moved on to the thing that makes them agree."
    "It's flawless. It's the kind of flawless that you don't notice until you try to remember what you actually decided."
    mc "How does she do that?"
    "I say it under my breath. Nobody hears. Nobody but her. She doesn't turn her head, but I see the corner of her mouth twitch."
    hide monika

    "At the end, they all drift off in a murmur of chairs and bags. I'm slow, packing. By the time I look up, she's at my desk, with her jacket over one arm, and her bag on her shoulder."
    show monika 1a zorder 2 at t11
    m 1a "Are you going my way? It's no trouble if you're not. I only thought we'd talk."
    menu:
        "Say yes. Walk with her.":
            mc "I'm going your way. Let's walk."
            $ m2_walked_home = True
            $ attend("monika", 2)
            m 1k "Lovely."
        "Say you've got to get back.":
            mc "I'd love to, but I've got to get home. Another time?"
            $ attend("monika", 1)
            $ ignored += 1
            m 2b "Of course. Another time. I'll hold you to it."
            "She says it sweetly. I can tell she's put it somewhere. I have a feeling it's a list."
        "Ask what she wants to talk about.":
            mc "What did you want to talk about?"
            $ aware += 1
            m 1d "Oh. Nothing in particular. I've just noticed you've been looking tired."
            "I haven't said I was tired. I haven't looked in a mirror in two days. I look at her. She's smiling, and it's very kind, and I can't tell if she knows something I don't."

    if m2_walked_home:
        scene bg residential_day
        with wipeleft_scene
        "It's a cold bright afternoon with long shadows. The school drops behind us, and the road opens out into a row of tidy gardens. She walks with her hands in her coat pockets, at exactly my pace. I don't remember adjusting for her."
        show monika 1a zorder 2 at t11
        "She asks me about my day. She asks the right follow-up question every time, and she waits for the answers. She remembers things I mentioned a week ago and brings them up exactly when they're useful. It feels like being a very interesting person."
        m 1a "I'm not prying. I just think you're easy to talk to. You go quiet when you're thinking, and you've got this way of tilting your head."
        mc "I do?"
        m 1b "You do. It's nice. People don't, usually. They fill the gaps."
        "I can't tell whether I'm being flattered or read. Both, I think. Possibly it makes no difference."
        m 1a "How's your sister? Is she still in the play?"
        "I stop walking."
        "I don't have a sister. I've never mentioned a sister. I'm sure of that, in the same part of me that's sure what my name is. But when I try to say so, my mouth fills with the word 'yes', and I hear myself say, 'She's fine. She's nervous.'"
        "Monika nods warmly. She hasn't broken stride. Her hands, in her coat pockets, have closed into fists."
        menu:
            "Tell her you don't have a sister.":
                mc "Monika. I don't have a sister."
                $ m2_spoke_up = True
                $ noticed += 1
                $ aware += 2
                $ attend("monika", 1)
                "She stops. For a second there's no expression at all, not a smile, not a frown, only a face being held very still. It's so quick I'd have missed it if I hadn't been looking."
                m 1c "No. You don't. I'm sorry. I got you muddled with... someone else."
                m 2b "That's embarrassing. Please forget I said it."
                "She smiles. It's a perfect smile. I'm sure I'm supposed to be reassured by it. I find I'm just watching her hands."
            "Play along. Say your sister's fine.":
                mc "She's fine. Thanks for asking."
                $ control += 2
                $ attend("monika", 1)
                m 1k "I'm so glad. Family's important."
                "We walk on. I tell myself I misheard. The word 'sister' sits in my mouth for the rest of the street, like a coin I can't spit out."
            "Ask where she heard that.":
                mc "Who told you I had a sister?"
                $ aware += 1
                $ noticed += 1
                m 1d "You did, I think. Didn't you?"
                "She's so sure, and so gentle about it, that I almost say yes. It's only when I'm back in my own kitchen that I realise I never did."
        "At the end of my road, she stops, and looks up at the sky. It's a flat clean blue. The clock on the shop on the corner says five to four."
        m 1a "This is where I turn off. Thank you for the walk. I'd say it was nothing, but it wasn't. It was quite a lot, for me."
        "She says it in a rush, to the sky. She's pink to the tips of her ears. Then she's gone, and I'm left standing under a perfectly blue afternoon with a head full of unasked questions."
    else:
        scene bg residential_day
        with wipeleft_scene
        "On my own, the walk is quiet. I keep thinking about the meeting. I'm sure there was something I should have said, and I can't remember what."
        "When I get home, I find a green sticky note on my front door. It says, in her tidy hand: 'You looked tired. I put the kettle on in your head. Don't forget to drink something.'"
        "It's absurd. It's thoughtful. I sit on the step for a long time, holding it, wondering how long she'd been waiting there."

    "That night I lie on my bed and try to remember if I've ever had a sister. I think I might have had a cousin, once, who looked like me. I can't be sure. The more I look, the less there is."
    "I fall asleep with the lamp on. I dream of a long room with a whiteboard at one end, and a woman at the whiteboard, rubbing something out, over and over, with the flat of her hand."
    stop music fadeout 3.0
    return
