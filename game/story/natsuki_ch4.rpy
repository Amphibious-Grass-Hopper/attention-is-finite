# Natsuki route, Chapter 4: Poems for Two

default n4_swapped_notebook = False

label natsuki_ch4:
    scene bg club_day
    with dissolve_scene_full
    play music t7
    call club_room_look(2, False)
    "Monika's rule for the day is partners, and Natsuki's reaction is exactly what I'd have bet money on. She puts her pencil down, very slowly, and says, to nobody, 'I'm going to be sick.'"
    show natsuki 1c zorder 2 at t11
    "I'm trying to work out whether to cross the room when she gets up first. She storms over with her notebook clutched to her chest, and plants herself in front of my desk, glaring."
    n 1c "I'm only picking you because everyone else is hopeless. Sayori would just draw a flower. Yuri would write four pages about the sea."
    n 4w "It's not because I like you. It's because you're the least bad. Okay?"
    mc "Okay."
    n 1l "...Don't say it like that. You sound like you know something."
    "I try not to know anything. I fail, I think. She pulls the chair round so hard that it squeals, and sits, and folds her arms on the desk, and stares at the blank page between us as though it owes her money."
    hide natsuki

    scene bg club_day
    with wipeleft_scene
    "We're by the shelf. The afternoon light falls through the window in a long slant, catching dust. She's turned her notebook so I can't see it, and she's writing in tiny letters, and she keeps glancing at me and then away, like a bird deciding whether to land."
    n 1c "You go first. I want to see how bad you are."
    mc "I'm not great at this."
    n 4b "That's the point! If you're bad, I look better!"
    call natsuki_poem_game(4)
    call natsuki_reply_poem
    show natsuki 1g zorder 2 at t11
    "She reads it twice. Then a third time. I watch her mouth move, very slightly, on a line near the end. She lowers the page to her lap and looks at the window."
    "The silence goes on long enough that I begin to think I've done something wrong."
    n 1g "That's... fine. It's okay. It's not terrible."
    mc "Thanks?"
    n 1l "I mean it's good. Shut up. It's good. I didn't think you'd pick that one. The thing about not looking away."
    menu:
        "Say you meant it.":
            mc "I meant it."
            $ attend("natsuki", 2)
            n 5s "...Okay."
            "That's all. One word. It lands somewhere I can't see, and I notice her hand has stopped gripping the page."
        "Say you picked it because it sounded like her.":
            mc "I picked the words that sounded like you."
            $ attend("natsuki", 2)
            $ aware += 1
            n 4w "They do NOT sound like me! I'm not... I'm not that... "
            n 1l "...Do they?"
            mc "A bit."
            "She's quiet. She looks at the page again, for a long moment, and for once she isn't trying to be angry about it."
        "Say it was random, and you didn't think much.":
            mc "It was pretty random. I just clicked."
            $ ignored += 1
            n 1c "...Oh. Right. Okay. That makes sense."
            "She slides the page into her notebook, and shuts it, firmly. I can see I've disappointed her, and I don't understand how."

    if np_honest > np_cute:
        "I look back at the words afterwards, while she's putting her pens away. Most of them are the honest ones. The staying. The quiet. I'd chosen them without noticing, the way you pick the soft apple from a bowl."
        "She noticed. I can tell, from the way she's folded the paper, very small, and put it in the inside pocket of her bag, where she keeps the things she doesn't want anybody to find."
    else:
        "I look back at the words afterwards, while she's putting her pens away. Most of them are the cute ones. The cupcakes, the cat tins, the vanilla. I've kept it light. I'm not sure if that was kind, or if it was only safe."
        "She noticed. She doesn't say it. She looks at me, with her chin up, and says, 'It's cute,' in a flat little voice, and slides it into her notebook."

    "She doesn't get up. She lines her pens up, pink, red, the chewed one, and then she ruins the line by picking the chewed one up again."
    n 1c "You can go. I'm not keeping you. I've got manga. I've always got manga."
    menu:
        "Stay until she tells you to properly.":
            mc "I'll go when you mean it."
            $ attend("natsuki", 2)
            n 4w "I do mean it! I... ugh."
            n 1l "Five minutes. And don't look like you won."
            "We read a page of something with too many sound effects. She corrects my pronunciation of a word that isn't a word. I let her."
        "Ask which pen is the real one.":
            mc "Why's that one chewed?"
            $ attend("natsuki", 1)
            n 1g "It's not. It's just old. Old things look like that."
            "She puts it in her pocket instead of the case. I don't point it out."
        "Go, since she said to.":
            mc "All right. I'll leave you to it."
            $ neglect["natsuki"] += 1
            n 1c "Good. Finally someone who listens."
            "She says it to the pens. The pens don't answer, and neither do I."

    scene bg corridor
    with wipeleft_scene
    "On my way out, Yuri catches my sleeve. It's so unexpected that I nearly drop my bag. She's holding a book to her chest, and she's gone a little pink, and she looks as if she's decided to do something brave."
    show yuri 1u zorder 2 at t11
    y 1u "I saw you two. Natsuki. She seemed... she was happy. I wanted to tell you. It's not something she shows."
    y 2a "I'm not trying to... I'm only saying that I noticed. Because I think she's a bit lonely. And so am I. A bit. Sorry. That came out wrong."
    "She says it so honestly, and so apologetically, that I can't be anything but moved. She looks at the floor. I think she's afraid she's said too much."
    hide yuri
    call switch_offer("yuri")
    if switch_pending or afr_ended:
        return

    scene bg residential_day
    with wipeleft_scene
    "I read her poem again on the walk home, at a crossing, with the light changing. There's a tiny line in the corner, so small that I'd missed it. In very careful, very rounded writing, it says: 'Thank you for not laughing.'"
    "I fold it up, and put it in my wallet. It's the first time I've ever carried a poem in my wallet. It feels like carrying a coin I'm not sure I've earned."
    stop music fadeout 3.0
    return
