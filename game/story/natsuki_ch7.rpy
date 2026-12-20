# Natsuki route, Chapter 7: The Corner of the Street

default n7_walked_her = False
default n7_asked_about_home = False

label natsuki_ch7:
    scene bg corridor
    with dissolve_scene_full
    play music t7
    "She asks on a Thursday, at the end of the day, in the doorway of the club room, with her bag held in front of her like a barrier. She does it so badly that I almost don't realise it's a question."
    show natsuki 1c zorder 2 at t11
    n 1c "I'm walking home the long way. By the canal. It's... you can come. If you're going that way. It's not like I'm asking."
    mc "I'm going that way."
    n 4w "You don't even know which way it is!"
    mc "I'll find out."
    "She stares at me with the exasperated look of a woman who's lost an argument she started. Then she turns on her heel, and says, over her shoulder, 'Keep up, then.'"

    scene bg residential_day
    with wipeleft_scene
    "The canal path is narrow and green and smells of wet stone. The water's very still. There are ducks, and a bike with no front wheel, and a bench with a plaque nobody's cleaned. She walks fast, with her hands in her pockets, and I match her pace without being asked."
    "For a while we don't talk. It's the comfortable kind of quiet, with the sound of our feet and the faint slap of water against the bank. I notice that she walks nearer to me than she did the first week."
    n 1c "I used to come here with my mum. A long time ago. She'd bring bread for the ducks, and I'd tell her it was bad for them, and she'd do it anyway."
    mc "What was she like?"
    n 1g "Loud. She laughed with her whole face. She... never mind. It's just a thing."
    "She says it like a door closing. I don't push. I hold the silence, and after a while she picks the thread up again herself, very quietly, to the water."
    n 1l "She's not around any more. I don't want to talk about it. It's fine. It was ages ago."
    menu:
        "Say you're sorry, and that you're here.":
            mc "I'm sorry. And I'm here, if you ever want to talk about it."
            $ attend("natsuki", 2)
            n 1g "...I know. Stop being nice. It makes it harder."
            "She doesn't mean it. She's walking a little slower."
        "Say nothing. Keep walking beside her.":
            $ attend("natsuki", 2)
            "I don't say anything. I match her pace. After a minute, she lets out a breath she's been holding, and some of the stiffness leaves her shoulders."
        "Ask what her mum would have thought of the cupcakes.":
            mc "What would your mum have thought of the cupcakes?"
            $ attend("natsuki", 1)
            n 1l "She'd have eaten six, and told me they were too sweet. And then she'd have taken one for later."
            "She laughs, a short, damp surprise of a laugh, and wipes her nose on her sleeve, and then glares at me as if I've seen nothing."

    "At the end of the canal path, there's a crossing, and beyond it a long street of narrow brick houses with their curtains drawn. She stops at the corner, on the kerb, with her toes at the edge."
    n 1c "This is me. I mean, this is where you stop."
    mc "I can walk you to your door."
    n 4w "NO. No. It's fine. It's one more street. It's literally that one. You don't need to."
    "She says it fast. She isn't looking at me. She's looking down the road, towards a house I can't see from here, and her face has changed. It's gone small, and tight, the way a hand goes when it's holding something sharp."
    menu:
        "Let her go. Say you'll wait until she's in.":
            mc "Okay. I'll wait here till you're inside. Just to be sure."
            $ n7_walked_her = True
            $ attend("natsuki", 2)
            n 1g "...Why?"
            mc "Because I want to."
            n 1l "That's not a reason. ...Fine. Whatever. Stand there if you want."
        "Insist on walking her to the door.":
            mc "I'd feel better if I saw you in."
            $ control += 2
            n 4w "Don't! I said no! You don't get to decide that!"
            "Her voice cracks on the last word. She looks horrified at herself, and then angry, and then, for one very small second, frightened."
            n 1g "Please. I mean it. Don't."
            "I step back. I say, 'Okay.' It's not enough. It's all I've got."
        "Ask if everything's okay at home.":
            mc "Natsuki. Is everything okay at home?"
            $ n7_asked_about_home = True
            $ aware += 1
            n 1g "It's fine."
            n 1l "It's not a big thing. It's just quiet. And Dad's... Dad's got a lot on. He's tired. It's not his fault."
            "She says it so evenly. She says it like something she's practised until the edges have worn off. I don't want to push, and I don't want to let her go without having said something."
            mc "If it ever stops being fine, you can say."
            n 1c "I won't. But thanks."

    "She crosses the road. She walks very upright, with her bag against her chest, and I see her glance back once, quickly, as if checking I haven't followed."
    "She goes down the street, past three houses, four, five. She stops at one with a green door, and puts her hand in her pocket for her key. She stands there for a long moment with her back to me, not turning it."
    "Then she looks up, at the upstairs window, which is dark. She squares her shoulders. She unlocks the door, and goes in, and it closes behind her without a sound."
    "I wait. A light comes on downstairs. After a minute, another, upstairs. I stay a while longer, to be sure. I don't know what I'm waiting for. The street is perfectly quiet."
    call flicker
    "For half a second, the green door isn't there. There's only a rectangle of flat grey, as if the house had been painted on a board and then left out in the rain. Then it's a door again, with a number, and a brass letterbox."
    "I tell myself it was the light. I walk home along the canal, in the dusk, and there are no ducks."
    stop music fadeout 3.0
    return
