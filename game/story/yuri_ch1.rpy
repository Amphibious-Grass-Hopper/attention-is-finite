# Yuri route, Chapter 1: The Window Seat

default yuri_done = []

label yuri_ch1:
    scene bg club_day
    with dissolve_scene_full
    play music t6
    "The chair by the window is the one nobody sits in. The light there is too bright for reading and the radiator ticks, and in all the weeks I've been coming, I've only ever seen one person choose it."
    "I take it anyway. For a second I think I've made a mistake, because the room's gone so quiet that I can hear the radiator."
    show yuri 1a zorder 2 at t11
    "Yuri is already in her seat, with a book open and held very close to her face, like a shield with pages. She hasn't turned one in a while. I don't think she's reading."
    "I watch her notice me. It takes a few seconds, like the sound of a bell finishing. First her eyes move, then her hand tightens on the cover, then she lowers the book about an inch."
    y 1u "Oh. You're... you're sitting here."
    mc "Is that okay?"
    y 2a "Yes. I mean, yes. It's just, nobody does. It's a really bad chair. It's drafty."
    "She says it fast, as though trying to warn me off, and then goes red when she hears herself."
    y 1u "Sorry. That came out wrong. I'm glad you did. I'm really glad. I just didn't think you would."
    "I think about how much courage it must take to say that out loud. I think she thinks so too, because she hides behind the book again, completely this time, and I can only see her hair and the tips of her ears."
    mc "I'm glad too."
    "There's a long silence. Then a very small voice from behind the book says, 'Would you like to see some things?'"

    $ yuri_done = []
    jump .menu_loop

label .menu_loop:
    if len(yuri_done) >= 2:
        jump .after
    menu:
        "Tell me about the book you've been hiding behind." if "book" not in yuri_done:
            mc "Tell me about the book you've been hiding behind."
            $ yuri_done.append("book")
            jump .book
        "Show me the tea you keep bringing." if "tea" not in yuri_done:
            mc "Show me the tea you keep bringing. Can I try some?"
            $ yuri_done.append("tea")
            jump .tea
        "Read me something, if you want to." if "read" not in yuri_done:
            mc "Would you read me something? Only if you want to."
            $ yuri_done.append("read")
            jump .read
        "Take me to the quiet shelf in the library." if "shelf" not in yuri_done:
            mc "Is there a quiet shelf somewhere? I'd like to see it."
            $ yuri_done.append("shelf")
            jump .shelf

label .book:
    $ attend("yuri", 1)
    y 3a "It's... it's about a lighthouse keeper. Only he's not really keeping the light. He's keeping something in the dark, from the people who sail in."
    "The shy, hunched shape of her loosens as she talks. She sits up straighter. Her hands start to move."
    y 2a "The author writes it so you never see the thing. Only what it does to the keeper. He starts to cut little pieces off his days to keep it fed. He doesn't even notice."
    "I notice her use the word. I don't think she does."
    y 1u "Sorry. I've been going on. I do that. You can tell me to stop."
    mc "I really don't want you to."
    "She looks at me for a moment, properly, and then down at her hands, and she smiles. It's tiny, and it's the first one that hasn't got an apology folded inside it."
    jump .menu_loop

label .tea:
    $ attend("yuri", 1)
    "She takes a flask out of her bag, and two small cups, and a tin the size of a matchbox. She lines them up on the sill, and I see her hands are doing it very carefully."
    y 2a "It's a smoky one. A bit like a campfire, but sweeter. I wasn't sure about it, so I've been trying it out on myself."
    "She pours. It's very dark. It smells of wet pine and something like dried figs."
    y 1u "It might be too strong. I can get you water. Or sugar. There's sugar. I mean, Natsuki hates when I bring too much sugar."
    mc "It's good. Really."
    "I mean it. It tastes like the end of a long walk. She watches me drink as though I'm tasting something she wrote."
    y 4a "Oh. That's... that's a relief. I'm not very good at knowing what people like."
    "She holds her own cup in both hands and breathes the steam. It makes her look younger, somehow, and less afraid."
    jump .menu_loop

label .read:
    $ attend("yuri", 2)
    "She hesitates for so long that I think I've asked too much. Then she opens a thin paperback, and flips to a page near the back with a pressed leaf for a bookmark."
    y 1u "It's short. It's only about a page. It's about a house where the rooms keep rearranging themselves, only slightly, when no one's looking."
    "She reads in a low, careful voice, without looking up. At first it's a murmur. After a few lines it sounds different. It's steadier, and warmer, and a little unnerved, as though she can hear something just behind the words."
    y 3a "'...and the woman noticed, one evening, that the stairs had one more step than they had that morning. She counted them again, and there were twelve. She counted again, and it was eleven. She did not count a third time.'"
    "She stops. The radiator ticks. For a heartbeat I'm sure someone's turned a page that neither of us touched."
    y 1u "Sorry. That's... that's the bit I like best. Not counting a third time."
    jump .menu_loop

label .shelf:
    $ attend("yuri", 1)
    scene bg corridor
    with wipeleft_scene
    "The library's at the end of a corridor I've never walked down. It smells of dust and old paper and radiator, and the light slants through tall windows in long pale bars."
    show yuri 1a zorder 2 at t11
    "She leads me to the far end, to a shelf in the corner that nobody has dusted. She doesn't say anything. She seems to want me to find it on my own."
    "The books here are all a little odd. A few have no titles on the spines. One has a spine that's blank except for a very small mark, like a stitch."
    y 2a "I come here when it's loud. It's... thinner here. Does that sound strange? The air. It feels like a thin place."
    mc "A thin place?"
    y 1u "Like a seam. Where something could come through, if it wanted. Probably it's the draught. Sorry."
    "She says 'sorry' automatically, but she's watching the corner where the shelves meet, and her eyes are a little wide. I look too. There's nothing there. There's only the faint hum of the lights."
    "For one second I feel something I can't name. It isn't fear exactly. It's the feeling of being between two sentences, in a pause that somebody else is holding."
    jump .menu_loop

label .after:
    scene bg club_day
    with dissolve_scene_full
    play music t6
    show yuri 1a zorder 2 at t11
    "By the time the bell goes, the light in the window's turned gold and thin. Yuri's finished two cups of tea and hasn't noticed. Her book is closed on her knee. She's sitting so that her shoulder's very nearly touching mine."
    "I don't think she knows how close she is. I'm not going to move."
    y 1u "Thank you. For staying. I had a really good time, and I don't think I've said that to anyone in a long time."
    menu:
        "Say you had a good time too.":
            mc "I did too. Really."
            $ attend("yuri", 1)
            y 4a "Then... maybe tomorrow? If you like."
            "She says it so quietly that I almost think I imagined it."
        "Ask what she's afraid of.":
            mc "What are you afraid of, Yuri? When you go quiet?"
            $ aware += 1
            y 1u "That I'm too much. And then, that I'm not enough. And then... I don't know. That something's listening, and I don't know how to say it right."
            "She laughs, a small embarrassed laugh. I don't think she's joking."
        "Offer to walk her to the gate.":
            mc "Can I walk you to the gate?"
            $ attend("yuri", 1)
            y 2a "That... would be nice. I'd like that."
            "We walk the long way round. Neither of us hurries."

    scene bg residential_day
    with wipeleft_scene
    "At the gate she stops, and looks back at the school, a long grey shape in the dusk with a few yellow windows."
    show yuri 1u zorder 2 at t11
    y 1u "Did you ever notice that the building looks different, when you stand just here?"
    "I look. It does. It's slightly flatter, somehow. As if it's been painted on."
    y 3a "I like that spot. It's like where the edge of the picture is."
    "She doesn't say anything else. She goes in, and the dusk takes her, and I stand there for a long time looking at the place where she stood."
    stop music fadeout 3.0
    return
