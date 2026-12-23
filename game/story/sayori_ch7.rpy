# Sayori route, Chapter 7: Cancelled Plans

default ch7_went_to_house = False
default ch7_poem_seen = False

label sayori_ch7:
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "Sunday's plan has been on the corridor noticeboard all week, in Monika's neat handwriting. The convenience store at ten, then lunch, then back to the club to start on the banners."
    "Everyone signed it. Even Yuri, who writes her name so small it looks like she hopes nobody will find it. I've been quietly looking forward to it, in the way you look forward to something that might not go wrong."
    "My phone buzzes against my leg while I'm still standing there."
    scene bg bedroom
    with dissolve_scene_full
    "I read it on the edge of my bed, and then I read it again, because the first time I think I got it wrong."
    "It's from Sayori. It says: 'Can we not do the shop thing? Just this once. I'll make it up to everyone!! I just feel like staying in.'"
    "There are two exclamation marks, and they sit there like someone has propped a door open with a chair."
    "A second message arrives before I can answer. It says: 'you can still go if you want. don't let me spoil it.'"
    "I look at that one for a long time. It's the kind of sentence that's built so you'll feel guilty whichever way you read it, and I'm fairly sure she didn't build it on purpose."
    menu:
        "Message her: I'll come over instead.":
            mc "I'll come over. We don't have to do anything."
            $ ch7_went_to_house = True
            $ attend("sayori", 2)
            "The three dots appear, vanish, and appear again. It's a while before she answers."
            "She writes: 'ok. but don't bring anything. i'm a mess.' Then: 'bring the crunchy biscuits.'"
        "Message her: Are you okay? We can do the shop another day.":
            mc "Are you okay? We can do the shop another day."
            $ attend("sayori", 1)
            "'I'm fine!' she writes, almost immediately. 'Honestly. Go. Tell everyone I said sorry.'"
            "Almost immediately is not what fine looks like. But I can't tell if I'm reading into it, so I say nothing and she goes quiet."
        "Don't answer yet. Ask Monika what to do.":
            $ ignored += 1
            "I type, 'Sayori cancelled, what should I do?' to Monika instead. I tell myself it's because she's president, and she'll know best."
            "Monika's reply is there before I've put the phone down. 'Come to the shop. I'll sort out the rest. She'll be fine.'"
            "It's a lovely message. It's kind and reasonable. I get the strange sense that she typed it before I sent mine."

    if ch7_went_to_house:
        jump ch7_house
    else:
        jump ch7_shop

label ch7_shop:
    scene bg store_day
    with wipeleft_scene
    play music t7
    "I get to the convenience store at five to ten, and the others are already outside under the awning, huddled against a thin drizzle."
    show natsuki 1c zorder 2 at t21
    show yuri 1a zorder 2 at t22
    "Natsuki is checking her phone for the third time, and trying to look as if she isn't. Yuri has a tote bag held tightly in both hands. She looks like she's mentally rehearsing the aisle layout."
    n 1c "She's not coming, is she."
    mc "She said she's sorry. She wasn't feeling up to it."
    "Natsuki's mouth tightens. She looks away, towards the road, and for a second there's nothing in her face except a kind of angry tiredness."
    n 4b "Whatever. It's just paper. We don't need her for paper."
    "She says it to the road. Nobody believes it, and she knows nobody believes it, and she goes into the shop first so we can't see her face."
    y 2a "I think... she's been really tired lately. Sayori, I mean. I didn't want to say."
    mc "You've noticed too."
    y 1u "I notice a lot of things. I just don't say them in time."
    hide natsuki
    hide yuri
    show monika 1a zorder 2 at t11
    "Monika arrives last, under a transparent umbrella that makes her look as if she's standing in a bubble. She takes in the three of us, counts, and her smile doesn't change at all."
    m 1a "Right. Sayori's resting. That's fine. Let's get everything we need, and we'll bring her back a present."
    "She says it so smoothly that I almost miss it. She never asked why."
    scene bg store_counter_day
    with dissolve_scene_full
    show monika 1a zorder 2 at t11
    "Inside it hums with fridges and bright lights, and it smells faintly of warm bread. We find the paper, the paint and the ribbon in the one aisle that sells them, and we take them to the counter. Natsuki picks out the exact right shade of pink without being asked, then pretends it's the nearest tin. I carry the bags. The drizzle thickens, and thins, and thickens."
    show store_clerk uniform neutral zorder 1 at right
    "The boy behind the till rings everything up without really looking at any of us. His name tag is turned round the wrong way, and he hasn't noticed."
    store_clerk "That all of it? Do you want a bag?"
    mc "We've got our own, thanks."
    show store_clerk uniform happy zorder 1 at right
    store_clerk "Good. Honestly, you're the first people today who didn't just buy a drink and leave."
    "Natsuki mutters something about it having a surprisingly good paper aisle. The boy grins, as if he's been told a secret, and goes back to the till."
    show store_manager uniform serious zorder 1 at left
    "A woman in a cardigan comes out from the back with a clipboard, takes one look at his name tag, and closes her eyes for exactly as long as it takes to not say anything."
    store_manager "Turn that round. Please. Politely."
    show store_manager uniform neutral zorder 1 at left
    "He fixes it with a mumbled apology, and she gives us the small, tired smile of someone who has said that sentence before. Then she's gone again."
    hide store_manager
    hide store_clerk
    "At the till, Monika puts a hand on my sleeve. It's light and warm, and it lasts exactly one second longer than it should."
    m 2b "You came. I'm glad you did."
    menu:
        "Smile back. It was nice to be here.":
            mc "It was nice. I'm glad too."
            $ attend("monika", 1)
            m 1k "Good."
            "Behind her, Yuri is quietly looking at the floor."
        "Say that you're worried about Sayori.":
            mc "I keep thinking about Sayori, though."
            $ attend("sayori", 1)
            m 2a "Of course you do."
            "It sounds like a kindness. It doesn't quite sound like agreement."
    "On the way out I look back at the shop window. There's a poster of a smiling cartoon pencil, and in the glass, over the pencil, is my own reflection. For half a second I'm sure there's a pale rectangle floating beside it, with something small written inside."
    "I blink, and it's only rain."
    jump ch7_poem

label ch7_house:
    scene bg sayori_house_out
    with wipeleft_scene
    play music t7
    "Sayori's house is the one next to mine, and I've crossed that gap so many times that my feet do it without me. Today I stop at the gate anyway."
    "The curtains are drawn in her room. The garden's got that look gardens get when nobody's looked at them for a few days."
    call nb_elderly_sayori
    "Her mum's car is parked crooked outside, which means she's driven up again. She only does that when something in Sayori's voice on the phone sounds wrong. She opens the door before I knock, with a tea towel over one shoulder, and her eyes look worried and relieved at the same time."
    "She doesn't say much. She just says, 'She'll be glad,' and steps aside."
    scene bg sayori_room
    with dissolve_scene_full
    show sayori 1l zorder 2 at t11
    "Sayori is sitting on the floor with her back against the bed, wearing an oversized jumper that I think was mine once. Her hair isn't brushed. There's a half-built sandcastle of cushions around her, as if she meant to make a fort and lost interest."
    s 1l "You came. I said not to."
    mc "You said bring biscuits."
    "I hold up the packet. She looks at it, and something in her face tries to climb into a smile, and gets halfway."
    s 1a "Oh. The good ones."
    "She holds out a hand without looking, and I put one in it. She eats it very slowly, as though it's an important job."
    s 1h "I'm sorry I cancelled. I didn't want everyone to see me being like this."
    mc "Like what?"
    s 1d "Boring. Dull. I'm supposed to be the bright one. Today the bright one's broken."
    menu:
        "You don't have to be bright for me.":
            mc "You don't have to be bright for me."
            $ attend("sayori", 2)
            s 1h "That's a nice thing to say. I don't know where to put it."
            "She's said that before. It takes me a moment to realise why it sounds familiar."
        "Say nothing. Sit next to her.":
            $ attend("sayori", 2)
            $ aware += 1
            "I sit down beside her instead, our shoulders touching, and look at the same patch of carpet she's looking at."
            "It's a long time before either of us speaks. It's the most comfortable silence I've had all week."
        "Tell her the others missed her.":
            mc "Natsuki's furious that you're not there. In the good way."
            $ attend("natsuki", 1)
            s 4r "Really? She's mad at me?"
            mc "She picked your favourite pink, and then pretended it was an accident."
            "Sayori laughs, an actual laugh, short and surprised, and then she looks guilty for it."

    s 1l "Can I show you something? Don't read it out. Just have it."
    "She reaches under the bed and brings out her notebook, the green one with the sticker. She opens it to a page and hands it over with both hands, like a plate she's afraid to drop."
    $ ch7_poem_seen = True
    jump ch7_poem

label ch7_poem:
    if ch7_poem_seen:
        call afr_poem("sayori", "Sums", "Today there are twenty-four hours.\nI gave you nine.\nI gave the others six, and the rest\nI kept for myself, which is not enough.\n\nI keep counting, and the numbers keep\ncoming out the same.\n\nThere is only one of you.\nThere is only so much of one of you.\n\nIf I take a little more,\nsomebody has a little less.\nIt seems very unfair,\nand I can't find who to be cross with.")
        show sayori 1h zorder 2 at t11
        "It isn't a good poem. I mean that kindly. It's an honest one, which is worse. There's a little column of numbers down the side of the page, scribbled and crossed out, and the same sums done over and over."
        "I think I can see where the numbers come from. I try not to look too hard, but it's like trying not to read a sign."
        call afr_meter_flash(1.4)
        show sayori 1h zorder 2 at t11
        s 1h "That's the thing. I counted. I wasn't going to. It's like it counts by itself."
        mc "Who told you the numbers?"
        s 1d "Nobody. I just... can see them. Is that weird? You can't, can you?"
        menu:
            "Tell her the truth. A little.":
                mc "I think I saw something too. Just for a second."
                $ aware += 2
                s 4p "Oh! Oh, thank goodness. I thought it was just me being silly."
                "For the first time all day, her whole face lets go. It's like watching someone put down something heavy."
            "Tell her it's only a poem.":
                mc "It's only a poem. You can't count people."
                $ control += 1
                s 1x "No. No, of course."
                "She closes the notebook very gently, and the page with the numbers goes inside, where I can't see it."
        "She hugs the notebook against her chest and gives me a thin, grateful smile."
        s 1a "Thank you for coming. Even if it's just so I'd have someone to eat the biscuits with."
        "We eat the rest of the packet between us. It's the quietest, truest afternoon of the whole week, and I feel selfish for how much I like it."
    else:
        "Back at the club that afternoon, with the new paper laid out on every desk, Monika puts the little pink notebook she found in the corner on the table where everyone can see."
        "It isn't mine, and it isn't anyone's I recognise. It's open to a page of tiny sums, written down the margin, crossed out and done again."
        "Nobody says whose it is. Everyone looks at the floor, in a way that tells me everyone has a guess."
        call afr_poem("sayori", "Sums", "Today there are twenty-four hours.\nSomeone gave nine of them away.\nSomeone gave six to the others,\nand the rest she kept for herself,\nwhich is not enough.\n\nThere is only one of him.\nThere is only so much of him.\n\nIf I take a little more,\nsomebody has a little less.\nIt seems very unfair,\nand I can't find who to be cross with.")
        "I read it twice. I recognise the handwriting. I also recognise, with a small cold drop in my stomach, that the sums don't add up to twenty-four. They add up to what I've actually spent. Down to the hour."
        call afr_meter_flash(1.2)
        "Monika folds the page along its crease and tucks it back, very carefully, into the notebook."
        show monika 2b zorder 2 at t11
        m 2b "We'll return that to its owner."
        "She says it lightly. She looks, for a fraction of a second, like she's trying not to look at me at all."
        hide monika

    scene bg residential_day
    with dissolve_scene_full
    "That evening I walk home in the last of the rain. The puddles are full of orange light, and every one of them has my reflection in it, a few seconds late."
    "I stop at my gate. I look up at her window. The curtains are open, and the lamp is on, and there's a small shape in the glass that raises a hand, and holds it there."
    "I raise mine. It's only when I've gone inside that I wonder which of us moved first."
    stop music fadeout 3.0
    return
