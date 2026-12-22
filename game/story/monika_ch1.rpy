# Monika route, Chapter 1: The Chair at the Whiteboard

default monika_done = []

label monika_ch1:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    "Monika's chair is the one by the whiteboard. It's always been the one by the whiteboard. Sitting in it, I get a view of the whole room, and a view of her view, which is stranger than I expected."
    "She's not in it. She's standing a few feet away, with a marker held in one hand and the cap in the other, watching me sit down. She's very still. She hasn't put the cap back on."
    show monika 1d zorder 2 at t11
    "It takes her a moment to arrange her face. I watch it happen. First comes surprise, quick and unguarded, and for an instant she looks very young. Then the smile comes up over it, warm and bright and in exactly the right place."
    m 1d "You sat here. You really want to help with the timetable?"
    m 1b "Most people pick someone with snacks."
    mc "I thought you could use a hand."
    "It's an ordinary sentence. She looks at me as if it weighs something. I can't tell whether she's pleased, or is working out how to be."
    m 1a "That's kind. It really is. Sit, sit. You're making the board look untidy."
    "The timetable behind her has been rubbed out and rewritten so many times that the paper's gone thin as skin. There are ghosts of old words under the new ones. Mondays and Tuesdays, stacked."

    m 2a "Let's test something, if you don't mind. Quick one. Which of us spoke first this afternoon?"
    "I open my mouth. I can see them all. Sayori, Natsuki, Yuri, her. I can see all four of them saying it, at once, in a single clean line, like a chord. I can't pull one voice out of it."
    $ spoke_asked = False
    $ spoke_done = False
    while not spoke_done:
        menu:
            "Answer honestly: you don't know.":
                mc "I can't tell. It sounded like all of you at once."
                $ aware += 1
                $ attend("monika", 1)
                m 1c "Thank you. I needed to know whether it was only me."
                "She says it so softly that I almost miss the second half. She smiles, and writes something on her clipboard, and I realise it's the first thing she's said that wasn't polished."
                $ spoke_done = True
            "Play dumb.":
                mc "Sayori, probably?"
                $ control += 1
                $ ignored += 1
                m 1k "Probably! Let's say that."
                "She says it brightly. She's already ticking something off. It's the speed that makes me uneasy."
                $ spoke_done = True
            "Ask why she wants to know." if not spoke_asked:
                mc "Why? What's it for?"
                $ aware += 1
                $ noticed += 1
                m 1d "It's... a quirk. I like to know how people hear things. It helps me run meetings."
                "It's a very good answer. It's so good that I wonder how many times she's had to give it."
                $ spoke_asked = True
                m 2a "Anyway. You still haven't said. Which of us spoke first?"
    $ monika_done = []
    jump .menu_loop

label .menu_loop:
    if len(monika_done) >= 2:
        jump .after
    m 1b "Right. There are a few jobs on the list. Pick two. I'd do them all myself, but you'd only feel useless."
    menu:
        "Help rewrite the timetable." if "timetable" not in monika_done:
            mc "Let's start with the timetable. It looks like it's been through a war."
            $ monika_done.append("timetable")
            jump .timetable
        "Carry the festival boxes." if "boxes" not in monika_done:
            mc "I'll carry the festival boxes. I'm good for that."
            $ monika_done.append("boxes")
            jump .boxes
        "Practise the welcome speech with her." if "speech" not in monika_done:
            mc "Can I hear the welcome speech? I'll be your audience."
            $ monika_done.append("speech")
            jump .speech
        "Take the club key round to the others." if "key" not in monika_done:
            mc "Shall I take the spare key round? Make sure everyone's got one?"
            $ monika_done.append("key")
            jump .key

label .timetable:
    $ attend("monika", 1)
    "She hands me a marker. It's still warm from her hand. She stands very close, at my elbow, pointing, while I rewrite Monday."
    m 1a "Natsuki likes the first slot. She won't say, but she's always early. Yuri prefers after four, when the corridor's quiet. Sayori has to be told twice, and then once more, and then she'll turn up with a biscuit."
    "She says it so warmly, and so exactly, that I realise she's known them far longer than I have. Longer than seems possible. I write it all down. I don't ask."
    m 2a "You've got a lovely hand. Steady. People usually rush the Thursdays."
    "She's looking at my handwriting, not at me. I think she's trying to remember something, and I think she gets there, because her smile slips, very briefly, to somewhere gentler."
    jump .menu_loop

label .boxes:
    $ attend("monika", 1)
    "The boxes are in the stationery cupboard, stacked to the ceiling. Each is labelled in her neat green marker: BANNERS. LANTERNS. SPARE CUPS. One at the bottom, smaller than the rest, says, in a different pen, DON'T OPEN YET."
    m 1b "That one's mine. It's nothing. Just old minutes."
    "She takes it herself, and carries it down the corridor as if it's heavy. It looks like it weighs almost nothing."
    "I carry the rest. By the time we reach the club room, my arms are shaking and my forehead's damp, and she's holding the door for me with the brightest smile in the world, which doesn't once slip. I feel looked after, and I feel measured. I'm not sure those are different."
    jump .menu_loop

label .speech:
    $ attend("monika", 2)
    show monika 1a zorder 2 at t11
    "She stands at the front, with her back very straight, and her hands loosely clasped. She clears her throat. She takes a breath."
    m 1b "Welcome, everyone. I'm so glad you came. We've got poems, we've got cupcakes, and we've got a great deal of heart."
    "It's perfect. It's a flawless little speech. Her voice carries to the back of the room, and warms as it goes, and I could listen to it for an hour."
    mc "That's really good."
    m 1a "Thank you. I've said it so many times that I can do it asleep."
    "She laughs. It's a lovely laugh. It's also a half-second too early, and it goes on a half-second too long. I catch it, and she catches me catching it."
    m 2b "Practice makes perfect. Or at least, repetition makes familiar."
    jump .menu_loop

label .key:
    $ attend("monika", 1)
    scene bg corridor
    with wipeleft_scene
    "The key's a small silver one on a green ribbon. I go round the club with it, one at a time. Sayori laughs, and drops it, and picks it up by the wrong end. Natsuki scowls, and takes it, and says she doesn't need one, and pockets it. Yuri takes hers in both hands, like a candle."
    "When I come back, Monika's at the whiteboard. She's not writing. She's looking at the corner of the room, at nothing, with her arms folded."
    scene bg club_day
    with wipeleft_scene
    show monika 1a zorder 2 at t11
    m 1a "Everyone got theirs? Good. That's... good. I just like to know where everyone is."
    "She says it very lightly. She doesn't look away from the corner."
    jump .menu_loop

label .after:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    show monika 1a zorder 2 at t11
    "By the time the bell goes, the timetable's finished, and the boxes are stacked in the corner, and she's got a little more colour in her cheeks than she had at the start. She's sitting on the edge of the desk, swinging one foot, looking at what we've done."
    m 1a "Thank you. I mean it. You made that look easy."
    m 1b "I don't get to say that to many people. They tend to be busy being looked after."
    menu:
        "Say you had a good time.":
            mc "I had a good time. It's nice, seeing how you do it."
            $ attend("monika", 1)
            m 1k "Then you'll come back tomorrow."
            "It isn't a question. It lands warmly, and I realise I'd already decided to."
        "Ask if she ever gets tired of looking after everyone.":
            mc "Do you ever get tired? Of keeping it all together?"
            $ aware += 1
            $ attend("monika", 2)
            "The foot stops swinging. For a second, nothing in her face moves at all."
            m 1c "Sometimes. But it's a job someone has to do. And I'm good at it."
            m 2b "It's very kind of you to ask. Hardly anyone does."
        "Offer to walk her home.":
            mc "Can I walk you home?"
            $ attend("monika", 1)
            m 2a "I'd like that. I really would. But I'm going to have to say not today. I've got to lock up."
            "She says it warmly. She says it quickly. I have a feeling she'd rehearsed it, and I don't know why."

    scene bg residential_day
    with wipeleft_scene
    "On the way home, I realise I haven't thought about the afternoon in terms of what happened. I've been thinking about how it felt. It felt like being gently, expertly arranged, like a chess piece, by someone who really liked chess pieces."
    "I look in my bag for my keys. I find, folded neatly in the front pocket, a small green sticky note in her handwriting. It says, 'You're doing really well. Don't worry about the clock.'"
    "I look at the sky, at the clock on the shop on the corner. It says five to four. It said that when I left the club."
    stop music fadeout 3.0
    return
