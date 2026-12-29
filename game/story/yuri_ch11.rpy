# Yuri route, Chapter 11: Festival
# Parts: morning, the stalls, the stage (readings), the back stairs, the platform at dusk, and the last hour with the ending choice.
# It ends by calling one of the ending labels in route_yuri.rpy.

default y11_heard_her_read = False
default y11_stairs_choice = ""
default y11_ticket = False
default y11_final = ""
default y11_daichi_end = ""

label yuri_ch11:
    call y11_gate_morning
    call y11_morning
    call s11_stalls
    call y11_backstage
    call y11_stage
    call y11_stairs
    call y11_toast
    call afr_persp_other("yuri", "festival")
    call y11_poemwall
    call afr_rival("yuri")
    call y11_dusk
    call y11_last
    return

label y11_morning:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t7
    "Festival morning has the particular brightness of a day everyone's been dreading and looking forward to. The corridors are strung with paper lanterns, and there's a smell of frying dough, and a student in a bear costume is losing an argument with a doorway."
    "Everywhere I look, people are smiling at each other. It's a good sound, the whole building humming with it. It makes me suspicious that I can't hear any single word."
    call festival_crowd
    call festival_opening
    return

label y11_stage:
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
    y 1u "This is called 'Seam'. I've been writing it all week."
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
        "One line is from the page we filled in together. She didn't look at me when she read it, and I can't tell whether that was shyness or something else."
        if yw_also and yw_also != yw4:
            "The first word we chose was [yw_also]. She didn't read it. I think that one was mine."
    else:
        "None of it is a line I remember choosing. I think she wrote this one without me."
    show yuri 1a zorder 2 at t11
    "She finishes, and there's a long silence, a full, real one. Then somebody at the back starts to clap, and then everyone does. She stands there, absolutely still, with the paper held in front of her like a shield, and the corner of her mouth trembles, and then, slowly, she smiles."
    "She isn't looking at the audience. She's looking, past them, through the window, at the sky."
    hide yuri
    return

label y11_last:
    scene bg corridor_festival
    with wipeleft_scene
    play music t9
    "Afterwards, when the platform has emptied and the lanterns are lit, she finds me by the library stairs. She's holding her shoebox, and a small brass key I hadn't realised she'd taken back."
    show yuri 1u zorder 2 at t11
    "She keeps her eyes on the brass key in her palm instead of on me, turning it over, once, twice."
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
    y 1u "So how do you want to stand at it? With me. Whatever you pick, I'll try to be kind about it. I think."
    $ y11_peel = afr_peel("yuri")
    if y11_peel:
        call afr_play("yuri", y11_peel, "")
        return
    $ y11_final = ""
    while not y11_final:
        menu:
            "Stand where we can both still see the door.":
                mc "Here. Where the door is still in the room."
                $ y11_final = "A"
            "Stay, and let the door close.":
                mc "I'll stay. Let it close."
                $ y11_final = "B"
            "Look at the place, not at the girl in it." if aware >= aware_true:
                mc "I'm looking at the seam. Not at you. I think that's the one I've been avoiding."
                $ y11_final = "C"
            "{color=#777777}Close the game{/color}":
                call afr_close_try("yuri")
    call afr_final("yuri", y11_final)
    return

# ---------------------------------------------------------------
# After the readings. The back stairs, and a shoebox.
# ---------------------------------------------------------------
label y11_stairs:
    scene bg school_stairs_day
    with wipeleft_scene
    play music t8
    "The crowd pours out of the hall into the afternoon, and I lose her. One moment she's on the stage, white-faced and astonished at the sound of her own applause. The next, there's only a drift of people and paper lanterns, and a faint, thin smell of frying dough."
    "I find her mother first. She's standing at the foot of the main stairs with her canvas bag against her chest and her handkerchief pressed to her mouth. She sees me and takes the handkerchief away, and she doesn't pretend to be anything but what she is."
    $ afr_cameo("yuri_mum", "casual", "happy", "left")
    yuri_mum "I didn't know it could be like that. I knew she wrote. I didn't know she could make a room go quiet."
    mc "She made me forget to breathe."
    yuri_mum "Yes. Well. She did that to me at four weeks old."
    "She laughs, and presses the handkerchief against one eye. It's a small, helpless, happy laugh. Then it stops, and her head turns, as if someone's said her name in another room."
    $ afr_cameo("yuri_mum", "casual", "worried", "left")
    yuri_mum "Where's she gone? She said she was fetching the box. She said it was in the library, and it would take a minute, and that was ten minutes ago."
    "My stomach does something small and cold. I say, \"I'll go.\" She says, \"I'm coming,\" and we both turn, and we're moving before either of us has decided."
    scene bg school_stairs_day
    with dissolve
    "The back stairs run behind the library, a narrow concrete flight that smells of chalk and rain. At the top, on the little landing where the light from the high window falls in a dusty slab, there are four people."
    show yuri 1u zorder 2 at t11
    "Yuri's flat against the wall, with her arms wrapped round herself. Her face is perfectly still, the way a rabbit's is still. In front of her, with his back to me, Daichi is holding the shoebox. He's got the lid off. He's holding it in one hand, casually, like a boy holding a hat."
    $ afr_cameo("student_outgoing", "uniform", "smile", "right")
    student_outgoing "No, no, honestly, I think it's sweet. It's a really sweet thing to keep. Look at this one. A bus ticket. From the nineteenth of March. What did you do on the nineteenth of March, Yuri? Cry on a bus?"
    "Two of his friends are on the step behind him, grinning, with their phones low. One of them says, \"Read the back,\" and the other laughs."
    student_outgoing "And look, there's, aww, there's a whole one for, what is this, a cinema. Did somebody take you to the cinema? Was it a boy?"
    "He tips the box. A little drift of paper slides out, and falls, and flutters down the steps, a hundred small coloured rectangles, tumbling like leaves. One of them lands on my shoe. It says ADMIT ONE."
    "Yuri makes a sound. It isn't a word. It's the noise a person makes when a very old stitch comes undone."
    menu:
        "Step between them and say it, loud.":
            $ y11_stairs_choice = "stood"
            $ attend("yuri", 2)
            $ aware += 1
            mc "Put it down, Daichi. Now. And delete whatever you've filmed. I'm not going to ask twice."
            "My voice comes out much louder than I meant. It rings off the concrete. For a moment all four of them freeze, and I realise that nobody has ever said this on these stairs."
            student_outgoing "Whoa. Easy. We're just having a laugh. She's fine. Aren't you fine, Yuri?"
            "He says it with that same warm, reasonable smile, and I see her flinch, a flinch like a muscle that's learned the answer. I step in front of her. My legs are shaking. I don't move them."
        "Go for an adult. Run.":
            $ y11_stairs_choice = "ran"
            $ y11_daichi_end = "caught"
            $ attend("yuri", 1)
            $ noticed += 1
            "I don't say a word. I turn and take the stairs three at a time, past her mother, who's still coming up, and out through the library into the corridor, scanning every lanyard for someone I trust."
            $ afr_cameo("english_teacher", "uniform", "surprised", "left")
            "Ms. Hayashi is at the stalls with a plastic cup. I get as far as 'back stairs' and she's already put the cup down. She says nothing at all. She goes, fast and composed. Mr. Aoki sees her face and falls into step beside her without needing to be told."
            $ afr_cameo_hide("english_teacher")
        "Freeze.":
            $ y11_stairs_choice = "froze"
            $ control += 1
            "I stand there. The paper tickets keep falling. I think, very clearly, I should do something, and my body replies, very calmly, no."
            "It takes a very long time for a sound to come from somewhere behind me."
    "Footsteps on the concrete, behind me, slow and level. Nobody on the landing turns to look until a voice comes up the stairwell."
    yuri_mum "Put it down."
    "It isn't loud. I don't think I've ever heard anyone say two words so quietly, or with so much in them. Yuri's mother has come up onto the landing, with her canvas bag still pressed to her chest, and her face has gone absolutely white and absolutely calm."
    $ afr_cameo("yuri_mum", "casual", "guarded", "left")
    student_outgoing "Oh, hello! You must be Yuri's mum. I was just..."
    yuri_mum "I know what you were doing. I watched the last of it from the bottom of the stairs. Put the box on the floor, please. Gently. It was her father's, and she keeps it in the order she was given."
    "He opens his mouth. For the first time since I've known him, nothing charming comes out. He looks at the two friends, who are suddenly busy with their phones. He looks at the ticket on my shoe. He bends, with slow ill grace, and sets the box down on the step."
    yuri_mum "Thank you. Now you're going to stay exactly where you are while I speak to your principal. I think he's coming up the stairs."
    "He is. Mr. Aoki arrives, a little out of breath, with Ms. Hayashi at his shoulder. He looks at the landing, the box, the scatter of tickets, the three boys. He looks at them, one at a time, for a long moment, without saying a word."
    $ afr_cameo("principal", "uniform", "serious", "left")
    principal "Gentlemen. My office. Now, please. All of you."
    if y10_told_staff:
        "He says it with a heavy, flat calm that has a lot of paperwork in it. Ms. Hayashi has a notebook already open. She doesn't look at me, but I see the small nod she gives the page. It's the one I wrote, with three dates and four quotes, in my own bad handwriting."
        $ y11_daichi_end = "caught"
        $ attend("yuri", 1)
    elif y11_stairs_choice == "ran":
        "He says it with a heavy, flat calm. Ms. Hayashi turns to me and says, very quietly, \"You'll need to write down what you saw. Today, while it's fresh.\" I nod. It's the thing I should have done a week ago, and I'm doing it now."
        $ y11_daichi_end = "caught"
        $ attend("yuri", 1)
    elif y11_stairs_choice == "stood":
        "I think it's a good thing there were three of us. A witness, a mother, a headmaster. I don't think it'll be a clean story. But maybe, for the first time, it's a story with the right number of people in it."
        $ y11_daichi_end = "caught"
    else:
        "He says it with the same weary civility, and I think: maybe this is the one time it isn't going to be enough to say it was a joke. There are three adults standing on the stairs, and not one of them is smiling."
        $ y11_daichi_end = "caught"
    $ afr_cameo_hide("principal")
    $ afr_cameo_hide("student_outgoing")
    hide yuri
    $ afr_cameo_hide("yuri_mum")
    "They go. Two of the boys follow quickly, like water going downhill. The third walks slowly, the way a person walks who's still deciding what his face should be."
    "At the foot of the stairs he turns, once, and looks up at Yuri. It isn't charm, and it isn't menace. It's just a boy's face, without anything on it. He looks about twelve. I don't know what I feel about that."
    show yuri 1u zorder 2 at t11
    "And then there's nobody on the landing but the three of us, and a hundred scattered tickets, in the dusty slab of light."
    y 1u "I'm sorry. I'm so sorry. I should have... they're all out of order. I had them in order."
    "She drops to her knees on the concrete and begins to pick them up. Her fingers are shaking so badly that she keeps dropping the ones she's got. Her mother kneels beside her, setting her canvas bag on the step. She doesn't say it'll be all right. She picks up a ticket, and reads it, and puts it carefully in the box."
    "I kneel too. I find a cinema ticket under the banister, and a train ticket in a corner of the step, and one, folded in half, that has her father's initials pencilled on the back in a hand I recognise from the margin. We work for a long time. Nobody speaks. Daylight moves across the landing, an inch at a time."
    $ y11_ticket = True
    "When the box is full again, she puts the lid on, and holds it in both hands against her chest, and breathes. It's a long breath, and a shaky one, and when it's out, she looks up at both of us."
    y 1u "It's out of order. All of it. And I think... I think it's all right."
    hide yuri
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Dusk on the platform. Her mother's last train before dark.
# ---------------------------------------------------------------
label y11_dusk:
    scene bg station_night
    with dissolve_scene_full
    play music t6
    "Her mother's train is at ten to six, because it has to be. By then the sky behind the station has gone a smoky orange, and the signs on the platform have started to hum with their own light. We walk her there together, the three of us, past the kiosk and the ticket machines, with the shoebox under Yuri's arm."
    show yuri 1a zorder 2 at t21
    $ afr_cameo("yuri_mum", "casual", "neutral", "right")
    "On the platform, they stop at the yellow line, and her mother puts the canvas bag down and takes a long, deliberate breath, like someone about to jump into cold water."
    yuri_mum "I wasn't going to give you this today. I thought it would be too much. But after the stairs, I think I'd rather you had it than that I kept it any longer."
    "She takes an envelope out of the inside pocket of her coat. It's small and brown and soft with handling. There's no name on it. It's been opened and closed so many times that the flap has gone as thin as cloth."
    yuri_mum "It was in his coat. The one they gave back, afterwards. I found it in the lining, in the first week. I should have said. I thought, if I give it to her, she'll know that he was holding it when it happened, and that's not a thing a child should have to know."
    "She puts the envelope into Yuri's hands. Yuri doesn't open it. She doesn't need to. I see it in the way she's gone still, with her whole body, from her shoulders to her heels. I think she knows what's in it. She wrote a poem about it."
    y 3a "The Tuesday ticket."
    yuri_mum "The six-fifty. He bought it every morning on the way out. He'd always put it in his top pocket, and he'd always forget, and I'd find it in the wash."
    yuri_mum "I'm sorry I kept it so long. I think I thought it was the last thing he'd touched that hadn't been... changed by it. I wanted one thing to stay that way. It wasn't fair of me to want it for both of us."
    "Yuri opens the envelope. Inside is a single narrow strip of orange card, creased across the middle, printed in grey: a time, a stop, a price. It's smaller than I'd imagined. It weighs nothing."
    y 1u "A thing can be missing... and still be kept."
    "She whispers it, and a tear runs straight down her cheek, quick and bright, and she doesn't wipe it. Her mother pulls her into her coat, the canvas bag forgotten at their feet, and Yuri's face disappears into the grey wool. Her shoulders shake, and the sound she makes is not a sob, it's more like a very old window finally opening."
    "I look at the departure board. It says the train is on time. I look at it for a long time."
    $ afr_cameo_hide("yuri_mum")
    hide yuri
    if y6_mum_trust >= 3:
        "When she steps back, she holds out her hand to me, across the yellow line. I shake it, and she holds it a moment longer than a handshake needs."
        $ afr_cameo("yuri_mum", "casual", "smile", "right")
        yuri_mum "You've kept your promise. The one about not going anywhere. I'd like you to know I noticed. I don't say it to many people."
    else:
        $ afr_cameo("yuri_mum", "casual", "neutral", "right")
        yuri_mum "Thank you for being there. Both times. I don't say it lightly. I'm a suspicious woman."
        "She almost smiles. It's most of one."
    "The train slides in, long and silver, with a hush and a whistle, and the doors open onto an empty carriage. She picks up her bag. Yuri takes a step forward, then stops, and I see the question arrive in her face, small and brave."
    show yuri 1u zorder 2 at t11
    y 1u "Mum. Would you... could you stay? Just till the morning. I know it isn't the plan. There's the, you've got work. But I'd like it. I'd like it if you were in the house when I woke up."
    "The conductor on the platform lifts his whistle. Her mother looks at him, and at the open door, and at her daughter, and I watch her do an entire year of arithmetic in about two seconds."
    $ afr_cameo("yuri_mum", "casual", "happy", "right")
    yuri_mum "I've taken Monday as well. I was going to say, in the morning. I thought it would sound too much like asking."
    "She steps back from the train. The doors close without her. Yuri laughs, a wet, astonished, helpless laugh, and I turn my face to the board to give them something that looks like privacy."
    call afr_crack("A seam. A seam. A seam. A seam.")
    "For one second, above the departure board, the word hangs in the dusk in small grey letters, as if someone has written on the sky with the side of a pencil."
    y 3a "Did you see that? It said seam. I thought it was only me."
    "She isn't frightened. She's looking at it the way she looked through the cut in the library, with the open, shy courtesy of a person greeting an old acquaintance. Then it fades, and the station lights come on all at once, and the evening is just an evening."
    if keepsakes["yuri"]:
        $ y11_keep = keepsakes["yuri"][0]
        "In my pocket, [y11_keep] is warm against my leg. I take my hand out, and put it in again."
    call afr_stolen("yuri")
    hide yuri
    $ afr_cameo_hide("yuri_mum")
    stop music fadeout 2.0
    return
