# Sayori route, Chapter 1: The Chair Beside Her

default sayori_done = []

label sayori_ch1:
    scene bg club_day
    with dissolve_scene_full
    play music t2
    "For a moment nobody says anything. It's the kind of quiet that has weight, like a book put down too carefully."
    "I can feel the other three chairs scooting in, one after another, and I don't dare look to see who's pulling hers in the hardest."
    show sayori 1a zorder 2 at t11
    "Sayori hasn't moved. She's holding a pencil case in both hands, and her mouth has opened a little, as if the word she wanted has wandered off."
    "I'm fairly sure she was about to say something clever. I'm also fairly sure she wasn't ready for me to sit down."
    s 4r "You picked me! I mean, you sat. Sitting counts."
    "She jumps up, and the pencil case goes with her. It's not zipped. Pencils scatter across the floor like a handful of dropped matches."
    s 1l "Oh no. No, no, I've got it."
    "She goes down on her knees to chase them, and gets her sleeve caught on the chair leg, and has to stop and untangle herself. I crouch to help."
    "Our hands reach for the same pencil. It's green, with a chewed end. She snatches her hand back, and then she laughs, a little breathless, and I laugh too."
    s 1a "Sorry. I'm just... really, really happy right now. It's making my hands stupid."
    mc "They're not stupid. They're just excited."
    s 4a "Excited. Yeah. That's the word."
    "Her cheeks have gone pink. She tucks her hair behind her ear, and it comes undone again straight away."

    # The others notice
    scene bg club_day
    with dissolve_scene_full
    show natsuki 1c zorder 2 at t21
    show yuri 1a zorder 2 at t22
    "Across the room, the other two have gone back to what they were doing. Mostly."
    "Natsuki is shuffling the same stack of manga for the third time, squaring the corners until they're knife-sharp. She hasn't looked up. It's very carefully not looking up."
    "Yuri has opened her book, but I notice she's still on the same page she was on twenty minutes ago. Her tea is going cold in front of her, and she hasn't touched it."
    n 5s "Tch. Whatever. It's not like anyone asked."
    "She says it to her manga, not to anyone. Her ears are red."
    "I don't know what I'm supposed to do with that. I want to say something, but anything I say will probably make it worse."
    show yuri 1u zorder 2 at f22
    y "Um... the tea's gone cold. Does anyone want me to make more?"
    "Nobody answers her. She looks at her cup for a second, and then she puts a hand over it, like she's trying to warm it up that way."
    hide natsuki
    hide yuri
    "A chair creaks near the whiteboard. Monika stands, and the whole room turns toward her like flowers following the sun."
    show monika 1a zorder 2 at t11
    m 2b "Okay, festival week! Let's make it a good one. Everyone find something useful to work on, please."
    "She isn't looking at me. She isn't looking at Sayori either. It's a very even, very polite sort of not-looking."
    m 1a "If anyone needs me, I'll be right here."
    "She sits back down, and her smile stays on for a second after she's stopped smiling. Then it catches up with her."
    hide monika

    # The list
    scene bg club_day
    with dissolve_scene_full
    show sayori 1a zorder 2 at t11
    "Sayori has recovered most of her pencils and all of her composure. She sits next to me with a notebook open on her knee, the pink one with the bent corner."
    s 1b "Okay. So. I made a list."
    mc "A list of what?"
    s 4a "Things to do. With you. Before the festival. Or, you know, whenever."
    "She turns the notebook so I can see it. The writing is round and enthusiastic and leans a little to the right, like the words are all trying to get somewhere at once."
    "At the top it says: FORTY THINGS. Underneath, the numbers go down the page, and then onto the next page, and then the one after."
    s 1x "I didn't think you'd actually sit down, so I got a bit carried away."
    mc "Forty is a lot."
    s 1a "It was forty-one, but I crossed one out. It was embarrassing."
    mc "What was it?"
    s 1k "I'm not telling you."
    "I think I'm supposed to laugh. I do. But I notice the way her pen has gone still against the paper, and the way her eyes slide away from the crossed-out line, and I wonder what's under the scribbles."
    s 1b "Anyway! Pick some. Pick whichever ones you like. We've got the whole week, and I've got, like, about thirty-eight more."
    "I scan the page. Most of them are small, the sort of things you'd forget to do even if nobody was stopping you."

    $ sayori_picks = 0
    while sayori_picks < 2:
        menu:
            "Number 12: learn to whistle." if "whistle" not in sayori_done:
                mc "Number twelve. Whistling."
                $ sayori_done.append("whistle")
                $ sayori_picks += 1
                call sayori_ch1_whistle
            "Number 19: count the clouds over the school roof." if "clouds" not in sayori_done:
                mc "Nineteen. The clouds."
                $ sayori_done.append("clouds")
                $ sayori_picks += 1
                call sayori_ch1_clouds
            "Number 23: share one dessert with two spoons." if "dessert" not in sayori_done:
                mc "Twenty-three, I think. The dessert."
                $ sayori_done.append("dessert")
                $ sayori_picks += 1
                call sayori_ch1_dessert
            "Number 31: make a wish at the vending machine." if "wish" not in sayori_done:
                mc "Thirty-one. The vending machine."
                $ sayori_done.append("wish")
                $ sayori_picks += 1
                call sayori_ch1_wish
    call sayori_ch1_close
    return

label sayori_ch1_whistle:
    scene bg corridor
    with wipeleft_scene
    "We end up on the stairs behind the gym, because Sayori says whistling needs good acoustics."
    show sayori 1a zorder 2 at t11
    s 1b "Okay. Watch my mouth. Not in a weird way."
    "She purses her lips and blows. What comes out is a thin, breathy hiss, like a very small kettle."
    s 1l "That's not it. Hang on."
    "She tries again. This time she puffs her cheeks out, and a little squeak escapes, and she stops, clapping a hand over her mouth, shoulders shaking."
    mc "I think you're blowing too hard."
    s 4p "Is that what everyone says?"
    "I try it myself, which turns out to be a mistake. All I manage is a dry rasp, and she's laughing so hard she has to sit on the step."
    s 4a "You're worse than me! You're so much worse than me!"
    "I'm not sure when I last saw her laugh like that. It's the kind of laugh that goes all the way through a person."
    "And then, in the middle of it, I think I see something else. For half a second her shoulders slump, and the laugh thins into a breath, like someone letting go of a rope."
    "I blink, and it's gone. She's wiping her eyes with the back of her hand, still grinning."
    s 1a "Okay. We'll practice. Number twelve, in progress."
    $ attend("sayori", 1)
    hide sayori
    return

label sayori_ch1_clouds:
    scene bg residential_day
    with wipeleft_scene
    "She says we need somewhere flat to count clouds, so we climb onto the low wall by the school gate and sit with our legs hanging down."
    show sayori 1a zorder 2 at t11
    s 1b "Rules. You can't count the same one twice. And you can't count the ones behind the other ones."
    mc "That seems like a lot of rules."
    s 4a "It's the only way to keep it fair."
    "We count in silence for a while. The sky is huge and pale and slow, the clouds shouldering past each other like people on a crowded train."
    s 1x "That one looks like a rabbit. And that one looks like... a teapot, kind of. And that one..."
    "She trails off. I follow her eyes to a long grey smear stretching across the horizon, getting darker at the edges."
    s 1g "It looks heavy."
    mc "Heavy?"
    s 1h "Sorry. That's a weird thing to say. Just, some of them look like they're carrying something, you know?"
    "I don't know. I want to tell her I do. I'm not sure if that would be true, or if it would just be kind."
    menu:
        "Say you know what she means.":
            mc "I think I know what you mean."
            $ attend("sayori", 1)
            s 1k "Yeah?"
            s 1a "...Thanks for not saying it's just a cloud."
        "Say it's just a cloud.":
            mc "It's only a cloud."
            s 4a "Yeah! Exactly. Only a cloud."
            "She says it like she's testing whether it will hold her weight."
    "A raindrop hits the wall between us, a single dark coin. We both look at it."
    s 1b "Forty-two."
    mc "I counted forty-one."
    s 1a "Then I must be counting something you can't see."
    "She says it cheerfully. I laugh, because it's easier than asking."
    hide sayori
    return

label sayori_ch1_dessert:
    scene bg club_day
    with wipeleft_scene
    "Natsuki's cupcakes are the only dessert within reach, and Sayori swears that borrowing one without telling her counts as a crime of love."
    show sayori 1a zorder 2 at t11
    "She's got a plastic spoon in each hand, and the single cupcake on a paper plate in front of her, which she's guarding like treasure."
    s 1b "Two spoons. One dessert. That's the rule."
    mc "What if Natsuki finds out?"
    s 4p "Then we run. Together. It's number twenty-four."
    "We eat the cupcake in tiny, careful bites, taking turns, which is much harder than it sounds. She gets frosting on her nose and doesn't notice, and I can't decide whether to tell her."
    menu:
        "Tell her about the frosting.":
            mc "You've got frosting on your nose."
            s 1l "I do? Where? Here?"
            "She wipes the wrong side. I point, and she tries again, and ends up with it on her cheek, and we both lose it."
            $ attend("sayori", 1)
        "Wipe it off for her.":
            "Before I can think about it, I reach out and brush it away with my thumb."
            "She freezes. Her eyes go wide, and then so does her smile, slowly, like a sunrise that's been held up by traffic."
            s 4r "Oh. Okay. That was... okay."
            $ attend("sayori", 2)
            "I'm not sure who's more surprised."
    show natsuki 4w zorder 2 at f21
    n "Is that... was that MY cupcake?!"
    show natsuki 4w zorder 2 at t21
    "She's standing in the doorway with her bag half on her shoulder. I haven't heard her come in. I'm not sure how long she's been standing there."
    s 1l "Maybe?"
    n 1c "I made six! There were exactly six, one each! You could have just asked!"
    s 1b "We did the one that was already open."
    n 5s "...It had a cat on it. I took ages on that one."
    "Her voice drops, and she looks at the empty plate instead of at us. I realise I'm holding the last bit of frosting on my spoon like evidence."
    mc "I'm sorry. It was really good."
    n 1g "...Was it?"
    mc "Honestly. The best one I've had."
    n 4b "Well. Obviously. I'm not an idiot."
    "She stalks out, but I catch the corner of her mouth twitching, and I decide not to say anything about that."
    hide natsuki
    hide sayori
    return

label sayori_ch1_wish:
    scene bg corridor
    with wipeleft_scene
    "The vending machine by the south stairs hums quietly in the empty corridor. It's older than the rest of the school, with a faded picture of a fizzy drink that doesn't exist any more."
    show sayori 1a zorder 2 at t11
    s 1b "The trick is you have to wish while the can's still falling. If you wish after it lands, it doesn't count."
    mc "Who told you that?"
    s 4a "Nobody. I made it up. I made up most of these."
    "She presses the button, and the can clunks down. We both watch the slot, and I find myself holding my breath."
    "I wish. I'm not even sure what for. Something vague and warm, with her in it."
    "When I look up, Sayori has her eyes closed tight and her fists clenched, and her lips are moving, just barely."
    mc "What did you wish for?"
    s 1k "I can't tell you. It won't work."
    mc "Even if it's a small one?"
    s 1x "It's a small one. It's just... really, really big."
    "She opens her eyes. The can has been sitting in the slot for a while, and neither of us has picked it up."
    call flicker
    "The machine hums, and the button lights up again, though nobody has pressed it. I can hear coins moving somewhere inside it, as though it's counting."
    s 1a "Did you see that?"
    menu:
        "Say you saw it.":
            mc "Yeah. I saw it."
            $ noticed += 1
            $ attend("sayori", 1)
            s 1g "Oh. Good. I thought it was just me."
            "She looks relieved, and a little frightened, in about equal amounts."
        "Say it was nothing.":
            mc "I didn't see anything."
            $ ignored += 1
            s 1a "Oh. Right. Must have been me."
            "Her voice is very steady. It sounds like she's rehearsing it."
    "She gives me the can. It's still cold."
    hide sayori
    return

label sayori_ch1_close:
    scene bg residential_day
    with wipeleft_scene
    play music t2
    "By the time we leave, the light has gone the colour of weak tea. Sayori's list is open on her arm, and she keeps looking at it, like she's checking that she hasn't made it up."
    show sayori 1a zorder 2 at t11
    s 1b "That's two off. Thirty-eight to go."
    mc "Thirty-nine?"
    s 4a "You counted the crossed-out one. I can tell."
    "We've reached the corner. She slows, the way she always does, and I wait, because I always do."
    s 1x "Thank you for sitting."
    mc "For sitting?"
    s 1a "Down. Next to me. It's a small thing. It's just really, really big."
    "She says it so lightly, but she's gripping the notebook with both hands, and I can see her knuckles."
    mc "I'll sit there tomorrow too."
    s 4r "Promise?"
    menu:
        "Promise.":
            mc "Promise."
            $ attend("sayori", 1)
            s 1k "...Okay."
            "She smiles. It's small and real, the sort you only get to see once in a while, like a bird on a wire."
        "Say you'll try.":
            mc "I'll try."
            s 1a "Trying counts."
            "Her smile doesn't move, but something behind it does. I get the feeling I've said the wrong word, and I don't know which one."
    s 1b "Strawberries tomorrow. Number nine. Wear something you don't mind getting messy."
    hide sayori
    "She walks away backwards for a few steps, waving, and nearly steps in a puddle."
    "I watch her until she turns the corner. When I look down, my hand is still holding the can from the vending machine, and it's still cold."
    "It's been in my hand for hours."
    stop music fadeout 3.0
    return
