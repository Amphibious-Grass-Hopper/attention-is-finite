# Yuri route, Chapter 11: Festival
# This chapter ends by calling one of the ending labels in route_yuri.rpy.

default y11_heard_her_read = False

label yuri_ch11:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t7
    "Festival morning has the particular brightness of a day everyone's been dreading and looking forward to. The corridors are strung with paper lanterns, and there's a smell of frying dough, and a student in a bear costume is losing an argument with a doorway."
    "Everywhere I look, people are smiling at each other. It's a good sound, the whole building humming with it. It makes me suspicious that I can't hear any single word."
    call festival_crowd
    call festival_opening
    scene bg club_festival
    with wipeleft_scene
    show natsuki 1c zorder 2 at t21
    show sayori 1a zorder 2 at t22
    if y10_stance == "closed":
        "The club room feels smaller than usual. Natsuki's setting out cupcakes with a kind of grim precision, and Sayori's beside her, talking, though Natsuki isn't answering. They both look up when I come in, and both look away a little too fast."
        n 1c "Oh. It's you."
        s 1l "Hi. We saved you a seat. Well. Some seat."
        "I wonder how many people have started speaking in half-sentences, and whether I've done that to them."
    elif y10_stance == "open":
        "The club room's full of morning light, and the three of them are talking over each other, laughing, arguing about a banner. Natsuki spots me first, and brandishes a cupcake like a weapon."
        n 4b "You're late! Eat this. It's got the good icing."
        s 4a "She made you one specially. She'd deny it."
        "It's so ordinary, and so warm, that I almost cry. The cut is a long way off. The room feels held."
    else:
        "The club room's busy and bright. Natsuki and Sayori are arranging the poems on a long table, in an order only they understand. They glance at me, and smile, a little tentatively, as if checking something."
        n 1c "You look like you didn't sleep."
        s 1a "She means you look nice."
        n 1l "I do NOT mean that."
    hide natsuki
    hide sayori

    show monika 1a zorder 2 at t11
    "Monika calls the room to order with three taps on the table. She's very good at it. She's warm and funny, and she makes a joke about a stolen stapler that gets a real laugh from Natsuki. It's only when she thinks nobody's watching that her gaze goes to the corner of the room, and stays there for a moment longer than it should."
    hide monika
    "Natsuki reads a short poem about burning the first batch of everything, and what it feels like to keep trying. It's very funny. In the middle of it, her voice catches, and the room goes quiet, and she carries on without looking up."
    "Sayori reads a poem about a cloud shaped like a mitten. It's silly and warm, and halfway through she stops, and says, 'Sorry, I lost my place,' and then finds it again, and the clapping is louder than it needs to be."

    show yuri 1u zorder 2 at t11
    "Then it's Yuri's turn. She walks up to the front slowly, with her paper held in both hands. She's so pale that the lanterns make her look as though she's been drawn in chalk."
    "She stands there for a moment. She takes a breath. She finds my eyes, and holds them, and I find I can't look away."
    y 1u "This is called 'Seam'. I wrote it last night."
    $ y11_heard_her_read = True
    python:
        yw_words = getattr(renpy.store, "yw", None) or []
        if len(yw_words) > 4 and yw_words[4]:
            yw4 = yw_words[4]
            yw_kept = True
        else:
            yw4 = "stay where I am"
            yw_kept = False
        yw_also = ""
        if yw_words and yw_words[0]:
            yw_also = yw_words[0]
    call afr_poem("yuri", "Seam", "There is a place in every room\nwhere the light is thinner.\nI used to stand beside it\nand pretend I couldn't feel it.\n\nThen someone sat beside me\nin the draughty chair,\nand the thin place didn't seem so lonely.\n\nI have kept your tickets.\nI have kept the shape of your hand\non the margin of a page.\n\nI am not asking the seam to close.\nI am asking it to stay open\njust long enough\nfor someone to say hello.\n\nIf it opens, I would " + yw4 + ".\nI have already decided.")
    if yw_kept:
        "One line is from the page we filled in together. She didn't look at me when she read it."
        if yw_also and yw_also != yw4:
            "The first word we chose was [yw_also]. She didn't read it. I still know it was mine."
    else:
        "None of it is a line I remember choosing. She wrote this one without me."
    show yuri 1a zorder 2 at t11
    "She finishes, and there's a long silence, a full, real one. Then somebody at the back starts to clap, and then everyone does. She stands there, absolutely still, with the paper held in front of her like a shield, and the corner of her mouth trembles, and then, slowly, she smiles."
    "She isn't looking at the audience. She's looking, past them, through the window, at the sky."
    hide yuri

    scene bg corridor_festival
    with wipeleft_scene
    play music t9
    "In the afternoon, when the crowds have thinned and the paper lanterns are limp in the heat, she finds me by the stairs. She's holding her shoebox, and a small brass key I hadn't realised she'd taken back."
    show yuri 1u zorder 2 at t11
    y 1u "Would you come to the library? One more time. I know it's silly. I just... I want to do this where it started."
    scene bg library
    with wipeleft_scene
    "The library's empty. The sound of the festival comes through the windows, thinned out, like music from a long way off. The green lamp's lit. The corner's waiting."
    show yuri 1a zorder 2 at t11
    "She puts the shoebox on the desk, and opens the lid, and looks at it for a long moment. Then she closes it again, very gently, and sets her hands on top."
    y 2a "I've been thinking about how to say this all week. I wrote it down, and then I threw it away, because it sounded like a poem."
    y 1u "I'm happy. That's the thing. I've never been this happy. And I'm frightened, because the happier I am, the closer the cut comes. Like it knows."
    y 3a "I think it's what happens when you let someone see you. There's a place that opens, and it doesn't close again. And you can't go back to not having been seen."
    "She looks at me. She looks past me, at the place where the line is, and her face softens, as though she's seeing an old friend."
    y 1u "Tell me how you'd like to stand at it. With me. Whatever you choose, I'll do my best to be kind about it."
    menu:
        "Beside you, with a door behind us both.":
            mc "Beside you. And we both know where the door is."
            if control >= 6 or (y10_stance == "closed" and control >= 4):
                "She smiles, and it's a lovely smile. It isn't quite aimed at me."
                y 2a "That's what you'd say."
                call ending_yuri_dark
            else:
                call ending_yuri_together
        "With only you, and nothing behind.":
            mc "Only you. Nothing behind us."
            $ control += 2
            call ending_yuri_bad
        "Look directly into the cut and answer her." if aware >= aware_true:
            call ending_yuri_true
    return
