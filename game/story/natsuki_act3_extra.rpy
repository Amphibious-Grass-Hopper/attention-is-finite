# Natsuki route, Act 3: the longer scenes. Called from natsuki_ch10, natsuki_ch11 and natsuki_ch12.
# Shared pieces (lunch beats, the girl you left, perspective, toast, the girl who stops you) are in act3_shared_extra.rpy.
# Her father is only ever calm and quiet. Nothing violent is shown or described.

default n10_manga = ""
default n11_gate_pact = ""
default n11_letter = ""

# ---------------------------------------------------------------
# Chapter 10: lunch in the cooking room.
# ---------------------------------------------------------------
label n10_lunch:
    scene bg cooking_room
    with dissolve_scene_full
    play music t3
    $ n10_present = afr_present_girls("natsuki")
    "At lunch Natsuki has turned the cooking room into a canteen. There's a trestle at the window with a paper cloth on it, and a rack of cooling trays, and a sign in bubble writing that says 'NO TOUCHING' and under it, smaller, 'unless you ask'."
    "She's so busy that she doesn't notice she's smiling. She flits between oven and table with a tea towel on her shoulder, and every time she passes me she says 'sit' and 'eat' and 'don't look at the cupcakes yet, they're shy'."
    $ n10_li = 0
    while n10_li < len(n10_present):
        $ n10_lg = n10_present[n10_li]
        call afr_lunch_girl(n10_lg)
        $ n10_li += 1
    if left_girls:
        $ n10_left_n = afr_gname[left_girls[-1]]
        "[n10_left_n] comes in and doesn't sit at the trestle. She stands by the door. She answers me in one word, the same word she gives the others, and the word isn't kind."
        "There's an onigiri by my elbow that wasn't there when I sat down. She won't look at it."
        "'Don't look at me,' she says. 'If you don't want it, leave it. I'm not asking. And don't share it. I don't care what you do with it. Just don't share it.'"
    show natsuki 1c zorder 2 at t11
    n 1c "Right. Everyone's eaten. I haven't cried. Don't give me that look, it's a stupid thing to say, but I made a pact with myself."
    n 1g "I just. It's a lot. A lot of people in my kitchen. It's never had this many in it. I thought it'd be louder. It's quite quiet, actually. It's the good kind."
    "She wipes her hands on the tea towel, one finger at a time, very carefully, like someone defusing something."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 10: after school, the manga shop on the corner.
# ---------------------------------------------------------------
label n10_manga:
    scene bg city_street_day
    with dissolve_scene_full
    play music t3
    "She drags me out of the building in the free hour and down the hill to the shop. It's not on the way to anywhere. It's a narrow place, squeezed between a launderette and a locksmith, with a bell on the door that sounds like a spoon in a cup. Inside it smells of paper, and dust, and warm radiator."
    show natsuki 1c zorder 2 at t11
    n 1c "Right. Five minutes. Do NOT touch the shelf by the window. That's the good shelf. It's for people who know what they're doing."
    "She goes down the aisle with her fingertips trailing along the spines, the way somebody walks through a field of wheat. She knows every one. She doesn't need the labels. Her whole body relaxes by about a third."
    "At the back, by a tiny stool, there's a stack of old magazines with their covers curling. She stops. She picks one up, and puts it down, and picks it up again."
    n 1l "My mum used to read these. On the stairs. She liked the ones with the sad endings. She said they made her feel less on her own."
    "She says it to the cover, not to me. It's the first time she's said 'my mum' without a flinch round it, as if it were a word she'd been practising on her own."
    menu:
        "\"Do you want to buy it?\"":
            mc "Do you want to get it? I'll pay."
            $ n10_manga = "bought"
            $ attend("natsuki", 2)
            n 4c "No! No, you can't pay! It's ten pounds! That's... that's... fine. Fine. But I'm paying you back, and it's with interest."
            "She buys it. She carries it out under her arm like something that might still be alive. At the door she hands me the bag, and says 'hold this', and then says 'no, I'll hold it' and takes it back."
        "\"What happens in the sad ending?\"":
            mc "What's the sad ending? Tell me."
            $ n10_manga = "told"
            $ noticed += 1
            n 1l "...The girl goes away. And the boy waits for her. He's still waiting at the end. He's got a kettle on."
            n 1g "It's meant to be sad. But I always think, it's the kettle that's the point. He leaves the light on. That's the whole story. He leaves the light on."
        "Say nothing, and put the magazine back on the stack gently.":
            $ n10_manga = "quiet"
            "I take it out of her hands, and put it back on the pile, and square its edges. She stares at the stack. Then she nods, once, with her mouth very tight."
            n 1l "...Thanks. I think I just wanted somebody to know it was there."
    "At the counter, the old man behind it looks up over his glasses, and says to her, in the voice of a regular's grandfather, 'Back again. You're always welcome, you know.' Natsuki goes pink to the tips of her ears."
    n 1c "Shut up, old man. I'm only browsing."
    "She says it so warmly that he laughs into his tea."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: she asks you, before the doors open, not to leave her at the gate.
# ---------------------------------------------------------------
label n11_gate_morning:
    scene bg school_entrance_day
    with dissolve_scene_full
    play music t3
    "I get to the gate at twenty to seven, and she's already there. She's sitting on the wall with three flat boxes stacked beside her, tied with string, and a fourth on her knees with the lid held down by both hands, as if something inside might escape."
    show natsuki 1c zorder 2 at t11
    n 1c "Don't ask what's in them. They're cupcakes. Obviously. It's a festival. I'm not an idiot."
    n 1g "I've been here since six. I put the kettle on in the cooking room, and then I came out here because I couldn't be in there. It's too quiet when you've finished."
    "She's got flour on her forehead, and a plaster on her thumb, and she looks, in the thin morning light, much younger than she usually works at looking."
    n 1l "Can I tell you something, and you don't make a face? He might come. Today. He doesn't usually. He says it's 'not for him'. But he said, this morning, at the door, 'I might look in.' It was the nicest he's been in about a week."
    n 1g "I don't know what that means. I don't know if it's a good thing. I've been thinking about it with the oven on, and the oven doesn't help."
    menu:
        "\"I'll stay by the gate with you. All day, if you like.\"":
            mc "I'll stay by the gate. All day. If he comes, I'll be right there."
            $ n11_gate_pact = "stay"
            $ attend("natsuki", 2)
            n 5s "...You don't have to be all day. You've got a stall, and the readings. Just. Round about noon. If you're not busy."
            n 1c "I'll hold you to that. I'm going to write it on my hand."
            "She does. She writes 'NOON' on the back of her hand, in biro, in capitals, and holds it up to show me."
        "\"Whatever happens, I won't let you be alone with it.\"":
            mc "Whatever happens, I'm not going to let you be on your own with it."
            $ n11_gate_pact = "promise"
            $ attend("natsuki", 1)
            $ noticed += 1
            n 1l "That's... a big thing to say. You can't promise that. Nobody can."
            mc "I'm saying it anyway."
            n 1g "Okay. Okay. I'm going to hold on to it, even if it's stupid."
        "Say you'll be around, and leave it light.":
            $ n11_gate_pact = "light"
            mc "I'll be around."
            n 1c "Yeah. 'Around'. Good. That's what I wanted. Not a big thing. Just around."
            "I can hear in her voice that it isn't quite what she wanted. It's what she can stand to be given, which isn't the same."
    "Behind her, the first few stallholders are coming up the road with trestles on their shoulders. She stands, and picks up two of the boxes, and holds out a third to me without looking."
    n 1c "Come on. Carry. And mind the middle one, it's got the face on it."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the cupboard behind the stage.
# ---------------------------------------------------------------
label n11_backstage:
    scene bg festival_stage
    with dissolve_scene_full
    play music t3
    "At a quarter to two, she's gone. The programme's open on the lectern at her name, and the chair beside it's empty, and the girl who's meant to introduce her is asking everyone, politely and then less politely, where she's got to."
    "I find her in the props cupboard behind the stage, sitting on an upturned bucket among paper lanterns and a large cardboard moon, with her poem in both fists and her face to the wall."
    show natsuki 1g zorder 2 at t11
    n 1g "Go away. I'm not hiding. I'm doing a thing. It's a... breathing thing."
    mc "How's it going?"
    n 1l "Terribly. I've got to the bit where I forget the first line. I've done it six times. I can recite it in my sleep, but when I stand up it all goes."
    "She's gripping the page so hard it's crumpled. I realise she's not frightened of the audience. She's frightened of the half-second when everyone will look at her, because she's always known what that feels like when it goes wrong."
    if n10_poem_reply == "stage":
        n 1c "You said I could read it exactly as it is. In the club room. I've been thinking about it. I said 'even the minutes bit?' and you said 'especially'. That's the line I'm holding on to."
    elif n10_poem_reply == "gap":
        n 1c "You asked who the gap was for. And I said I didn't know. I've worked it out. It's for me. It was always for me."
    else:
        n 1c "You asked about the crossed-out lines. I'm not reading them. But they're in my pocket. It helps. It's a small, true thing in the right place."
    menu:
        "\"Read it to me first. Right now.\"":
            mc "Read it to me. Just me. Right here, on the bucket."
            $ attend("natsuki", 2)
            "She reads. Her voice shakes on the first line, and I hold up one finger, and she starts again, and the second time it doesn't."
            n 1g "...Huh. It was fine. It was fine when it was only you."
            mc "Then think of it as only me."
        "\"You don't have to read it at all.\"":
            mc "You don't have to. No one's going to be angry. I'll tell them you're ill."
            $ noticed += 1
            n 1c "Don't. Don't give me an out. I'll take it. I always take the out."
            n 1l "...Thanks, though. For offering it. Nobody's ever offered, before. They just say 'you'll be fine'."
        "Take her hand, and count to four.":
            $ attend("natsuki", 1)
            "I hold out my hand. She looks at it as though it were a live thing. Then she grips it, hard, and we count to four, in and out, in the dust and the lantern light."
            n 4c "That's the stupidest thing I've ever done in my life. Do it again."
    "From the stage, the introduction starts. 'And now, an author who needs no introduction, which is lucky, since she told me not to give her one.' A ripple of laughter. Natsuki wipes her face on her sleeve and stands up very straight."
    n 1c "Don't clap too early. Wait for the full stop. And if I stop, count to three and I'll start again."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the toast.
# ---------------------------------------------------------------
label n11_toast:
    scene bg club_festival
    with dissolve_scene_full
    play music t3
    call club_room_look(2, True)
    $ n11_tp = afr_present_girls("natsuki")
    $ x_cold = ""
    "By three, the club room's ours. The queue's gone down to a trickle, and the cupcake table's been reduced to a few crumbs and a placard that says 'SOLD OUT (almost)' in Natsuki's furious capitals."
    show natsuki 1c zorder 2 at t22
    n 1c "Right. Everyone take a cup. It's lemonade. It's not very good. I'll make a speech and you'll all say 'hear hear' in a normal voice."
    $ n11_ti = 0
    while n11_ti < len(n11_tp):
        $ n11_tg = n11_tp[n11_ti]
        call afr_toast_girl(n11_tg)
        $ n11_ti += 1
    show natsuki 1c zorder 2 at t22
    n 1g "My turn. It's short. To the people who came. I didn't think anyone would."
    n 1l "I'm not good at this. At people. But I made forty-three cupcakes and every single one is gone, and somebody told me the lemon one tasted like being looked after. So. That's. Yeah. Cheers."
    if left_girls:
        $ n11_lg = afr_gname[left_girls[0]]
        n 1g "And to [n11_lg]. If she'd turned up, I'd have saved her the one with the face."
        "Nobody says anything. It's a small, ordinary sentence and it makes the room smaller."
    "We raise the cups. They make a soft, silly paper noise."
    call afr_toast_cold
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the roof, at dusk.
# ---------------------------------------------------------------
label n11_roof:
    scene bg school_entrance_night
    with dissolve_scene_full
    play music t6
    "When the stalls are down she takes me up the back stairs, past a door marked STAFF, and out onto the flat roof above the cooking room. It's cold, and windy, and the whole town's lit up in the dusk like something a child's put together out of sweets."
    show natsuki 1c zorder 2 at t11
    "She's brought the last cupcake. It's lopsided. She splits it down the middle with her thumbnails, very carefully, and hands me half on a napkin."
    n 1c "I always make one that isn't for sale. It's the one I'm not sure about. I eat it myself, usually, in the cooking room, with the light off."
    n 1g "I wanted to eat it somewhere else this year."
    "We sit on the ledge with our legs over the drop. She takes an envelope out of her pocket. It's crumpled and soft. The address has been crossed out three times and written again."
    n 1l "It's to my mum. I've written one every year since I was nine. I don't post them. I don't know where to. I keep them in a biscuit tin under my bed."
    n 1g "This one's different. It says... it says I'm okay. Not great. But okay. It says I've got a kettle and a light on. It says she can come back, if she wants, but I'll understand if she doesn't."
    menu:
        "\"Do you want to post it?\"":
            mc "Do you want to post it? We could find her. There are ways."
            $ n11_letter = "post"
            $ attend("natsuki", 1)
            n 1l "I don't know. Maybe. Not today. Maybe the counsellor knows how. It's a thing people do, apparently. Find people."
            "She puts the envelope back in her pocket, but she lets the corner stay out, as though it were a question she's not finished asking."
        "\"Read it out. To the wind.\"":
            mc "Read it out. Here. There's nobody up here but me and the sky."
            $ n11_letter = "read"
            $ attend("natsuki", 2)
            "She reads it. It's short. It's the plainest thing I've ever heard, and the wind takes about half of it. At 'I've got a kettle and a light on,' she stops. She wipes her face on her wrist and does the last line again."
            n 5s "...Okay. I said it. Out loud. To a roof. I feel like I've been sick, but in a good way."
        "Say nothing. Eat the cupcake.":
            $ n11_letter = "kept"
            "I eat the cupcake. It's the best one yet, the lemon one, with a tiny bitter edge of peel, and I tell her so. She nods, and puts the letter back, and presses her pocket flat with her palm."
            n 1c "Right. Well. That's quite enough of that."
    call afr_meter_flash(1.0)
    "For a moment the lights of the town hold absolutely still, a field of yellow stars, and the wind drops, and she's looking at me with her mouth a little open. Then the wind returns, and she shakes her head."
    n 1c "Did you see that? Never mind. It's probably the cold. Come on. I'm freezing, and I've got forty-three tins to wash."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 12: the note on the harder ending, and the Wednesday after on the kinder ones.
# ---------------------------------------------------------------
label n12_note(kind):
    if kind != "bad":
        return
    scene bg cooking_room
    with dissolve_scene_full
    play music t9
    "On the counter in the cooking room there's a single clean tin, with a lid, and a folded square of paper on top. It says, in her small square writing: 'These are the last ones. Don't make a thing of it.'"
    "I open it. They're all lopsided. They're all, every single one, got a tiny face on."
    "I stand there with the lid in my hand for a long time. The room is warm. Somebody's left a light on over the hob. I don't know if it's for me, or for her, or for nobody. I leave it on."
    stop music fadeout 2.0
    return

label n12_week(kind):
    if kind == "bad":
        return
    scene bg cooking_room
    with dissolve_scene_full
    play music t2
    $ n12w_present = afr_present_girls("natsuki")
    "On Wednesday afternoon, there's a sign on the cooking room door. It says 'OPEN' in bubble letters, with a drawing of a cupcake wearing a very small hat."
    show natsuki 1c zorder 2 at t11
    if n11_letter == "read" or n11_letter == "post":
        n 1c "I rang the number. The one the counsellor gave me. I said I wanted to find out about my mum. She said she'd look. It might take months. It might not be anything. But somebody wrote it down."
    else:
        n 1c "I've got a plan. It's a very small one. The plan is: one thing a day, that's for me. Yesterday it was a manga. Today it's this."
    if n11_gate == "stood" or n11_gate == "fetched":
        n 1g "He didn't come in. At the gate. But he called, on Sunday. He asked if I'd eaten. It's the first time he's asked. I said yes. I didn't say what."
    n 1l "Anyway. It's a lot. Sit down. Everyone's coming. I made too much. Obviously."
    hide natsuki
    if "sayori" in n12w_present:
        show sayori 1a zorder 2 at t11
        s 1a "I brought biscuits. They're the good ones. I put one at the bottom of the tin. Hehe. You'll never find it."
        hide sayori
    if "yuri" in n12w_present:
        show yuri 1a zorder 2 at t11
        y 1a "I brought a book. It's about a baker. I haven't read it. I thought you'd know whether it was any good."
        hide yuri
    if "monika" in n12w_present:
        show monika 1b zorder 2 at t11
        m 1b "I took the liberty of making a rota for the washing-up. It's only a suggestion. I've put myself on Tuesdays."
        hide monika
    show natsuki 1c zorder 2 at t11
    "She sets a plate in the middle of the table. On it, there's one lopsided cupcake, with a small, crooked face. She looks at it for a long time. Then she picks it up, and holds it out to the room, and says, with her chin up, 'It's for sharing.'"
    "It's the first time I've ever seen her give away the one she's not sure about."
    hide natsuki
    stop music fadeout 2.0
    return

