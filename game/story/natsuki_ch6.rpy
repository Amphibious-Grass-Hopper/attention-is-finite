# Natsuki route, Chapter 6: Equal Shares

default n6_agreed_to_share = False

label natsuki_ch6:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "It's the week before the festival, and the club room smells of poster paint and tape. Banners are drying across three desks. Someone's put a radio on, very low. For once, it's actually playing a song."
    show monika 1a zorder 2 at t11
    "Monika catches me at the window, with her clipboard held against her chest, like a shield. She's smiling, and it's warm, and I feel the small cold tug at the back of my neck that I've started to associate with her warmth."
    m 1a "Have you got a moment? I'll be quick."
    m 2a "I wanted to say how lovely it is to see Natsuki so happy. She's been brighter since you started spending time together. It's wonderful."
    mc "She's been great."
    m 1b "I'm sure. It's only... I wonder whether the others have noticed. Sayori especially."
    m 1c "Would you mind spreading it around a bit? Only for a few days. Equal shares. Just so nobody feels left out."
    "She says it so reasonably that it takes me a second to realise it isn't a question. I think about the shelf, and the numbers, and the gap that was exactly the width of a paperback."
    menu:
        "Agree. You'll try.":
            mc "Okay. I'll try to be more even."
            $ n6_agreed_to_share = True
            $ attend("monika", 1)
            m 1k "Thank you. I knew I could rely on you."
            "She means it. I know she means it. That's the unsettling part."
        "Say Natsuki needs the time.":
            mc "I think Natsuki needs it more. She doesn't ask for things."
            $ attend("natsuki", 1)
            $ control += 1
            m 2b "I know. That's the problem. People who don't ask are the first to be forgotten."
            "She says it so kindly that it sounds like a warning."
        "Ask why she's keeping count.":
            mc "Why are you keeping count, Monika?"
            $ aware += 1
            $ noticed += 1
            "Her smile doesn't fall. It just stops, as if a hand has pressed pause on it. A second goes by. Then it resumes, a shade too bright."
            m 1a "I'm the president. It's my job to look after everyone."
    hide monika

    scene bg corridor
    with wipeleft_scene
    "I don't know how Natsuki finds out. I think she's very good at noticing things, and very bad at letting anyone know she's noticed. I find her by the lockers, taking books out of her bag and putting them back in again, with a bright, frozen face."
    show natsuki 1c zorder 2 at t11
    n 1c "I heard. Not on purpose. The window was open."
    mc "Natsuki..."
    n 4w "It's fine! It's totally fine! She's right! You should spend time with other people. I'm only one person. It's not a big deal."
    "She's talking too fast, and she won't look at me. She's holding her bag in both hands, tight against her chest, and her knuckles are white."
    n 1c "I'm not upset. I just don't care. I've got a lot to do anyway. Banners. Cupcakes. I'm busy."
    "It's a lie so transparent that I think she wants me to see through it. I think she's daring me to."
    menu:
        "Tell her you don't want to spread it around.":
            mc "I don't want to be fair, if it means being further from you."
            $ attend("natsuki", 3)
            $ n6_agreed_to_share = False
            n 1g "...That's a stupid thing to say."
            n 1l "That's the stupidest thing you've said. I mean it. Don't say it again. ...Say it again later."
            "She's turned away, but I can see her shoulders relax by an inch."
        "Let her go. Say you'll check on her.":
            mc "Okay. But I'll come and find you. Tomorrow."
            $ attend("natsuki", 1)
            n 1c "Whatever. I won't be there."
            "She says it as if it's a promise to herself. She's already walking away, very straight, very fast. She doesn't look back. I know she's counting her steps."
        "Say nothing and let her go.":
            $ ignored += 1
            $ control += 1
            "I let her go. I tell myself it's the fair thing. I tell myself a lot of things. The corridor feels very long after she's gone."
    hide natsuki
    call side_visit(True)

    scene bg class_day
    with wipeleft_scene
    "When I get back to the club room, it's nearly empty. The paint's dry. The radio's been turned off. There's only Sayori, by the window, with a juice carton and her chin on her hand, watching the playground."
    show sayori 1l zorder 2 at t11
    "She doesn't turn round. I can see her face reflected in the glass, and it isn't smiling. It's a face I haven't seen on her much, all the colour pulled back, like a drawing before it's been filled in."
    s 1l "Hey. You've been with Natsuki a lot, haven't you."
    mc "Yeah."
    s 1a "It's good! It's really nice. She's lucky. I'm just... I do the sums sometimes. I don't mean to."
    s 1x "It's okay. I'll be fine. I always am."
    "She doesn't say it sadly. She says it the way you say a thing you've learned by heart."
    hide sayori
    call switch_offer("sayori")
    if switch_pending or afr_ended:
        return

    scene bg residential_day
    with wipeleft_scene
    "That evening, at home, I find a tin on my doorstep. It's blue, with a faded picture of a cat. It's the same tin from the club room. I haven't seen her put it down."
    "Inside there's a single cupcake, a little lopsided, with a smudged cat face. Taped to the lid, there's a note in tiny, angry writing: 'NOT AN APOLOGY. JUST LEFTOVERS.'"
    "I eat it on the step, in the cold, as the streetlights come on. It's strawberry in the middle. I think it might be the nicest thing anyone's ever given me, and I don't have a word for what to do with that."
    stop music fadeout 3.0
    return
