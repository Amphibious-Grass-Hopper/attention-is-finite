# Sayori route, Chapter 2: Strawberry Season

default invited_natsuki = False

label sayori_ch2:
    scene bg bedroom
    with dissolve_scene_full
    "I wake up late, which is unusual, and my room is full of the wrong kind of light."
    "My phone says Wednesday. I'm almost sure yesterday was Wednesday too, but when I check the date it's quietly stopped arguing."
    "There's a message waiting from Sayori, sent at 6:03 this morning. It just says: STRAWBERRIES!!! and then a lot of tiny red hearts."
    "Underneath is a second message, sent a minute later. It says: sorry for the exclamation marks. I'm trying to use less."
    "I look at that one for a while. Then I get dressed."

    scene bg residential_day
    with wipeleft_scene
    play music t2
    "She's waiting at the corner, which is her way. She's wearing a pale yellow cardigan with the sleeves pulled down over her hands, and she's bouncing very slightly on her toes."
    show sayori 1a zorder 2 at t11
    s 4a "You wore the grey shirt! That's a good one. If we spill on it, you won't be sad."
    mc "Are we going to spill on it?"
    s 1b "Statistically, yes."
    "She links her arm through mine without asking, and then seems to realise what she's done. Her grip tightens for a second, then loosens, as if she's checking whether I mind."
    "I don't. I'm pretty sure I don't. I leave my arm where it is."
    menu:
        "Ask if Natsuki would like to come.":
            mc "Should we ask Natsuki? She likes sweets."
            $ invited_natsuki = True
            s 1k "Oh. Sure."
            s 1a "No, that's a nice thought. She'd probably like the bakery."
            "Her smile doesn't change, but the arm in mine goes very slightly stiff, and then, deliberately, relaxes."
            "I send the text before I can think better of it."
        "Keep it just the two of you.":
            mc "Let's just go, okay? Just us."
            $ attend("sayori", 1)
            s 1k "...Just us?"
            s 4r "Okay. Just us. I'll try to make it good."

    scene bg club_day
    with wipeleft_scene
    "The bakery is on the little street behind the station, wedged between a dry cleaner and a shop that sells nothing but umbrellas."
    "It smells of warm sugar and butter before you even get the door open. Inside there's a glass counter, three tables, and a chalkboard that says STRAWBERRY SEASON in swirling pink letters."
    show sayori 4r zorder 2 at t11
    s 4r "It's open. It's actually open. Look at that."
    "She says it like she's been waiting all week for it to be true."
    "The woman behind the counter, a round, tired-looking lady with flour on her wrists, smiles as we come in and says it's the last week for the good ones."
    s 1l "The last week?"
    "I watch her face change. It's a tiny movement, the way a pond changes when a leaf touches it."
    s 1x "I hate that strawberries are only here for a bit. Everything good is only here for a bit."
    if invited_natsuki:
        "The door chimes behind us. Natsuki has stopped on the threshold, and she looks as though she's already regretting the whole thing."
        show natsuki 1c zorder 2 at t21
        show sayori 1a zorder 2 at t22
        n 1c "I was in the area. I'm not here because you invited me. I'm here because I'm doing research."
        mc "Research?"
        n 4b "On, uh. Competitive pastry. Obviously. Don't look at me like that."
        s 4a "Competitive pastry! That's a thing!"
        n 5s "It is NOW."
        "Her ears are pink. She marches to the counter and stares very hard at the display, as if the cakes might do something clever if she looks away."
    else:
        "I take a step toward the counter, and she doesn't take her hand from my sleeve."

    "We order more than we should. Sayori points at everything, and the woman puts it in a box, and the box gets heavier and heavier."
    s 1b "Two strawberry shortcakes, one strawberry tart, a slice of the strawberry cheesecake, and one of the things with the little hats on."
    mc "Those are macarons."
    s 4p "They're hats!"
    "She wants to carry the box. I offer, and she says no, and then yes, and then no again, and in the end we compromise by both holding it."

    # The disaster
    scene bg residential_day
    with wipeleft_scene
    "The step outside the bakery is the kind of step that has opinions. It's higher than it looks, and the kerb is slick from the morning's drizzle."
    "I watch what's about to happen in slow motion, the way you can sometimes see it a second before. Sayori's foot catches the edge."
    show sayori 1l zorder 2 at t11
    s 1l "Oh!"
    "She goes forward and I go with her, and the box leaves both our hands, turning over once in the air. It lands lid down, with a very soft, very final sound."
    "There's a long, long pause."
    "I open the box, as gently as I can. Whipped cream has found its way into every corner. The tart has fallen onto the shortcake, and one of the hats is gone entirely."
    "Sayori is crouching on the pavement with cream on her sleeve, looking at the wreck. I wait for her to cry, or to apologise, or to say something small and brave."
    "Instead she laughs. It starts as a snort, and then it's the whole thing, a helpless, honking laugh that doubles her over."
    s 4p "It's a hat massacre! The hats didn't make it!"
    "I laugh too, because I can't help it. The woman at the counter is peering out of the window, and she's laughing as well."
    "And then I notice something strange. Sayori's laugh keeps going, but her face doesn't catch up. For one second, maybe two, she's grinning and her eyes are somewhere else entirely."
    "Then the smile arrives. It's the late kind, the kind that sits down a moment after the rest of her."
    s 1a "Sorry. I've got cream in my hair, haven't I?"
    mc "A little."
    s 1b "I knew it. I can feel it. It's like wearing a cloud."

    if invited_natsuki:
        show natsuki 1c zorder 2 at t21
        n 1c "...You're both idiots. Hold still."
        "She pulls a packet of tissues out of her bag, the tiny kind with a cat on them, and crouches to dab at Sayori's sleeve with fierce, practical little strokes."
        n 5s "You can't just laugh at that. That was a good box."
        s 1k "I know. I'm sorry."
        n 1g "...Don't say sorry like that. Say it like you mean it. Or don't say it."
        "Natsuki doesn't look at her. Something passes between them that I'm not part of, a quiet agreement about a thing I haven't been told."
        n 4b "There. Fine. You look like a person."
        "She stands up and brushes off her knees. Then she looks at the ruined box, and I watch her make a decision."
        n 1c "I'll fix it. The tart, anyway. The base is fine. If someone's got a spoon."
        "I've got a plastic spoon in my pocket from yesterday, which I hold out. She takes it with a look that says she knew I'd have one."
        $ attend("natsuki", 1)
        "While she's busy, Sayori leans close, so quietly it's almost not words."
        s 1x "She's nice, isn't she. She's actually really nice."
        mc "She is."
        s 1h "Good. I'm glad. I want everyone to be... near you. Properly."
        "She says it as if it's a thing she's been practising, and she isn't quite sure it's true."
    else:
        "We sit on the kerb and eat what we can salvage, passing the box back and forth, picking out the pieces that still look like food."
        "The sun has come out, a warm, unsteady patch of it, and it lands right on her hands."

    "Whatever else it was, it was a good disaster. I'm not sure how I know that, but I do."

    # Quiet beat
    scene bg club_day
    with wipeleft_scene
    "We end up back at the little table in the bakery window, with a fresh box that the woman gave us for half price and a look that said don't come back until you've learned to walk."
    show sayori 1a zorder 2 at t11
    "Sayori is holding a single strawberry up to the light, turning it very slowly, the way you'd look at something you're about to say goodbye to."
    s 1x "Did you know they only last a few weeks? They come in, they're perfect, and then they're gone."
    mc "They come back next year."
    "I say it before I think, the way you'd say something obvious. She doesn't answer right away."
    s 1g "Next year."
    "She says it carefully, like a word in another language. I see her wince, a tiny flinch at the corner of her eye, as if something sharp has brushed it."
    s 1h "Sorry. I just... forgot what year it was for a second."
    menu:
        "Tell her you'll go again next year.":
            mc "We'll come back next year. Same table. I'll even bring a bigger box."
            $ attend("sayori", 1)
            s 4r "Okay! That's number forty-three. I'm adding it."
            "She writes it down. Her handwriting looks steadier than before, and I try not to wonder why that feels like a victory."
        "Tell her to eat them all now.":
            mc "Then let's eat them all now. No leftovers."
            s 4p "That's a really good plan. That's a really, really good plan."
            "She eats two in a row, and then stops, and puts her fork down. I can't tell whether she's full or whether the plan has finished."
        "Ask what's wrong.":
            mc "Is something bothering you?"
            $ noticed += 1
            s 1k "Nope!"
            s 1a "Nope. Just full of cake."
            "It's a very good lie. It would have worked on someone who hadn't spent ten years next to her."
    "We count the forks on the way out. I could have sworn we took five. There are six on the table."
    "Neither of us says anything, and neither of us picks up the extra one."
    stop music fadeout 3.0
    return
