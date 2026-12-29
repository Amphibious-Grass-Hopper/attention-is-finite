# Natsuki route, Chapter 11: Festival
# Parts: morning, the stalls, the stage (stall and readings), the gate, dusk, and the last hour with the ending choice.
# It ends by calling one of the ending labels in route_natsuki.rpy.

default n11_opened_door = False
default n11_gate = ""
default n11_final = ""

label natsuki_ch11:
    call n11_gate_morning
    call n11_morning
    call s11_stalls
    call n11_backstage
    call n11_stage
    call n11_gate
    call n11_toast
    call afr_persp_other("natsuki", "festival")
    call n11_dusk
    call n11_roof
    call afr_rival("natsuki")
    call n11_last
    return

label n11_morning:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t7
    "Festival morning is loud and bright and smells of fried dough. Lanterns hang in rows down the corridor. Every classroom has been turned into something else: a haunted house, a tea room, a stall selling fortunes in sealed paper fish."
    "Somebody's put a speaker in the stairwell, and it's playing a song with a lot of trumpets. It's the kind of noise that's meant to make you happy, and does, and a little bit doesn't."
    call festival_crowd
    call festival_opening
    return

label n11_stage:
    scene bg club_festival
    with wipeleft_scene
    show natsuki 1c zorder 2 at t11
    "By late morning Natsuki has moved what's left of the cupcakes to the back of the club room, behind a table covered in a white cloth. She's laid the cupcakes out in rows on tiered stands, with tiny hand-lettered signs. She's tied a pink ribbon in her hair. She's very pale, and she's holding herself as stiffly as a soldier."
    if n10_stance == "keep":
        "The table's been pushed into the far corner, behind a screen of folded banners. She's built a little wall around herself, just high enough that you'd have to try to see in. There's a handwritten sign: 'SORRY, SOLD OUT.' The table's covered in cupcakes."
        n 1c "It's quieter back here. People can't... crowd."
        "She says it carefully, and I think she doesn't want to be asked."
    elif n10_stance == "share":
        "The table's in the middle of the room, in the open, with the door propped wide. She's made a sign: 'TAKE ONE. DON'T MAKE A THING OF IT.' There's already a queue. Sayori's at the front, with a giant smile."
        s 4a "I'm having three. She said I could. Sort of. I think."
        n 4w "I said ONE! You're pushing it!"
        "It's so warm, so ordinary, so perfectly the way it should be, that I want to stand in the doorway for an hour and not blink."
    else:
        "The table's near the door, half in the light. She's made a sign: 'ONE EACH. PLEASE.' There's a short, polite queue. People take a cupcake, and say thank you, and she says, 'It's fine,' in a stiff voice, and watches them go as if she's lost something."
    "Through the door I can hear the crowd, and it's a happy sound, and it never seems to get any closer."

    "At noon, the readings begin in the main hall. We all go. It's packed, and loud, and gold with the afternoon sun coming through the high windows. Natsuki sits beside me, very straight, with her hands folded, saying nothing."
    "Sayori reads first. It's about a cloud shaped like a mitten, and it's funny, and a little sad. Yuri reads second. It's very quiet, and the whole room leans in, and she goes the colour of a tomato when they clap."
    "Then Monika says, in her warm clear voice, 'And now, Natsuki,' and the hall goes still, and a very small girl in a pink ribbon stands up, and I watch her walk to the front like someone walking to a high board."
    show natsuki 1c zorder 2 at t11
    "She's holding a single sheet of paper. She doesn't read it at first. She looks out at the faces, one after another, and I watch her find mine."
    n 1c "This is called 'Space on the Shelf'. It's short. Don't laugh. If you laugh I'll..."
    "She stops. She swallows. She looks down."
    python:
        nw_words = getattr(renpy.store, "nw", None) or []
        if len(nw_words) > 4 and nw_words[4]:
            nw4 = nw_words[4]
            nw_kept = True
        else:
            nw4 = "the gap at the end of the row"
            nw_kept = False
        nw_also = ""
        if nw_words and nw_words[0]:
            nw_also = nw_words[0]
    call afr_poem("natsuki", "Space on the Shelf", "I always leave a gap\nat the end of the row.\n\nIt isn't for a book.\nIt isn't for anything I own.\n\nIt's for whoever might come\nif there was room for them to.\n\nI used to think that was a silly way to live.\nThen someone sat in the chair I'd scooted,\nand I had to move a jar.\n\nIf I could keep one thing, it would be\n" + nw4 + ".\nI'm not asking for more.\nI'm asking for exactly that.\n\nI'm not very good at saying it,\nso I put it on a shelf.")
    if nw_kept:
        "I know that line. It's one I wrote with her, and she kept it."
        if nw_also and nw_also != nw4:
            "I remember choosing [nw_also] as well. She didn't put that one in."
    else:
        "I don't recognise the last line as mine. She wrote this one on her own."
    show natsuki 1g zorder 2 at t11
    "When she finishes, there's a pause so long that I hear the hall's old clock. Then someone, near the back, begins to clap. It spreads. It rolls through the room like a wave, and Natsuki stands there with her paper clutched to her chest, her eyes enormous."
    "She's looking at me. She's mouthing something. I can't tell what it is. I think it might be 'don't'. I think it might be 'don't stop'."
    hide natsuki
    return

label n11_last:
    scene bg club_festival
    with wipeleft_scene
    play music t9
    "Afterwards, in the empty club room, with the paper lanterns still lit and the floor covered in confetti, she finds the key to the shelf cupboard and turns it. The lock clicks. She doesn't take her hand off the handle."
    show natsuki 1c zorder 2 at t11
    "The shelf's emptier than I've ever seen it. There are barely twenty volumes left. She's standing in front of it, with her back to me, very straight. She doesn't say anything."
    n 1c "I counted, this morning. Twenty-three."
    n 1g "There's room. At the end. For the first time ever there's a lot of room. And I can't make myself like it."
    "She turns round. She's got the cards in her hand, the four little index cards with their jars, and she holds them very carefully, as if they're hot."
    n 1l "Last thing. I'm going to ask, and, and you've got to say it straight. No jokes. Are you on the shelf, or not?"
    "The corners of the cards are bending in her grip. She's looking at my shoulder, not my face."
    n 4w "And don't say 'it's complicated'. Everything's complicated. I just... I want to know which way you'd put yourself."
    $ n11_peel = afr_peel("natsuki")
    if n11_peel:
        call afr_play("natsuki", n11_peel, "")
        return
    $ n11_final = ""
    while not n11_final:
        menu:
            "Step off the shelf. I'll still come back.":
                mc "I'm not a jar. I'll come back to the shelf. I won't live on it."
                $ n11_final = "A"
            "Leave me where you already put me.":
                mc "Leave me where you already decided. I walked into that."
                $ n11_final = "B"
            "Speak from this side of the glass." if aware >= aware_true:
                $ n11_final = "C"
            "{color=#777777}Close the game{/color}":
                call afr_close_try("natsuki")
    call afr_final("natsuki", n11_final)
    return

# ---------------------------------------------------------------
# After the readings. A man at the gate.
# ---------------------------------------------------------------
label n11_gate:
    scene bg school_entrance_day
    with wipeleft_scene
    play music t8
    "The readings let out at three, and the crowd flows into the courtyard like water finding a drain. I'm looking for a cup of something cold when I notice that the noise by the main gate has changed. It's thinned. It's the quiet of a room where somebody's just said something that can't be unsaid."
    show natsuki 1g zorder 2 at t21
    "Natsuki is standing very straight beside the gatepost, with a cupcake box in both hands. She's stopped halfway through handing it to someone, and the someone has turned away, and she hasn't noticed."
    $ afr_cameo("natsuki_dad", "home", "neutral", "right")
    "He's standing a polite three feet in front of her. A tall man in an ironed shirt, hands at his sides, a face you'd forget if you passed it in the street. He doesn't look drunk. He doesn't look angry. He looks, at first glance, like every other father at the festival, and that's the most frightening thing about him."
    natsuki_dad "I rang you. Four times."
    n 1l "My phone was off. It was in my bag. I was reading. I had a, I told you. I told you there was a thing."
    natsuki_dad "I know what you told me. I'd like you to come home now."
    "He says it softly, with perfect courtesy. A woman at the cake stall glances over and smiles at him, the way you smile at a man who's being patient with a difficult child, and I want to shout at her."
    call afr_meter_flash(0.8)
    "For a split second, over the gate, a small grey panel flickers into the air. It has a row of numbers on it, and the smallest one in the corner jumps from four to seven. It's gone before anyone but me looks up."
    n 1l "I have to stay. It's the festival. I'm, it's not finished, I haven't done the, there's the stall, and Monika needs..."
    natsuki_dad "That's enough."
    "Not a shout. He doesn't need one. The words fall on her like a shutter. She's gone small. It happens in front of me, in a second: her shoulders drop an inch, her chin tucks, and the girl who read her heart out to a full hall twenty minutes ago is replaced by someone whose whole body is listening for the next sound."
    menu:
        "Step in beside her.":
            $ n11_gate = "stood"
            $ attend("natsuki", 2)
            "I walk over before I've decided to, and stop at her shoulder, close enough that our sleeves touch. It's not a heroic gesture. My knees are shaking."
            mc "Hello. I'm a friend of Natsuki's. She's got the closing poem in half an hour, and everyone's expecting her. I thought it might be nice if you stayed to hear it."
            "He looks at me for a long moment, politely, with eyes that don't change. I realise that I've been measured, and found small."
            natsuki_dad "That's kind. I'm sure she's very grateful."
            n 1l "...He's not, he's, it's fine. He's just worried."
        "Go and find a teacher. Quickly.":
            $ n11_gate = "fetched"
            $ n11_opened_door = True
            $ attend("natsuki", 1)
            $ noticed += 1
            "I don't say anything. I don't want to make it worse. I turn and walk, fast, not running, through the crowd and into the hall, scanning every lanyard for a face I trust."
            $ afr_cameo("english_teacher", "uniform", "surprised", "left")
            "Ms. Hayashi is stacking chairs. I tell her in one breath. She puts down the chair she's holding, and doesn't ask me a single question, and goes out through the door at a fast, composed walk that I'll remember for a long time."
            $ afr_cameo_hide("english_teacher")
            "By the time we get back to the gate, Mr. Aoki's there too, with the tea-and-biscuits smile of a man who has done this before."
        "Freeze.":
            $ n11_gate = "froze"
            $ control += 1
            "I stand there. I'm holding a paper cup. It's the stupidest thing I've ever done, and I do it for what feels like a full minute, watching a grown man say quiet things to a small girl, and I can't make my legs move."
            "She doesn't look at me. I think that's how I know she'd expected nothing else."
    if n11_gate == "fetched" or n10_staff == "told":
        $ afr_cameo("principal", "uniform", "neutral", "left")
        "The principal has appeared at the edge of us, in a good grey suit, smiling at nothing in particular, as though this were a pleasant coincidence."
        principal "Good afternoon. Mr. Kuroda, isn't it? I thought I recognised you. I'm so glad you could make it. Might I borrow you for ten minutes? There's tea, and a form we've been meaning to go through with you about Natsuki's trip."
        "It's a lie, and so smooth that I almost believe it. He hesitates. It's the first time I've seen him do it. He glances at the crowd, at the woman at the cake stall, at the three or four people now watching with the careful politeness of witnesses."
        natsuki_dad "I don't think we have time."
        principal "It won't take long. And it's, well, a little formal. I'd rather not do it in front of the other parents."
        "He goes. Of course he goes. He has an audience, and he's too practised to refuse in front of one."
        $ afr_cameo_hide("natsuki_dad")
        "Ms. Hayashi's already at Natsuki's elbow, speaking quietly. I catch the end of it: 'You don't have to go anywhere. You can sit with me. The kettle's on.'"
        n 1l "I'm okay. I'm, I've got to do the closing. I said I would."
        english_teacher "Then you'll do the closing, and I'll sit in the front row, and afterwards we'll talk about what happens at eight o'clock. All right? That's all."
        "She doesn't say what the plan is. She doesn't have to. For the first time I can remember, there are more adults on Natsuki's side of the gate than the other."
        $ n11_opened_door = True
        $ attend("natsuki", 1)
    else:
        natsuki_dad "She's got an hour. Then she comes home. I'd like it understood."
        "He says it to me, not to her. He's looking at me the way you look at a lock. Then, to Natsuki, with no change of tone at all: 'You're making a scene.' And he's walking away, straight-backed, through the bunting and the paper stars."
        $ afr_cameo_hide("natsuki_dad")
        "Nobody has stopped him. Nobody, I think, even noticed. The woman at the cake stall goes back to the cupcakes."
        "Natsuki doesn't move until he's out of sight. Then she lets out a breath I think she's been holding since the moment he arrived, and a tremor goes right through her, head to heel, like a wire that's been struck."
        n 1l "It's fine. It's an hour. I've got an hour."
        $ control += 1
    $ afr_cameo_hide("principal")
    show natsuki 1g zorder 2 at t11
    "She puts the cupcake box down on the wall, very carefully, and squares it with the edge of the stone. Then she looks at her own hands, front and back, as if checking they're still hers."
    n 1c "Don't say anything. Not yet. If you say something I'll fall over. I'll say it in a minute."
    "We sit on the wall in the afternoon sun, shoulder to shoulder, not talking. A child goes by with a balloon and a face like a tiger. After a very long time she lifts a hand and, with enormous reluctance, lets it drop onto my sleeve."
    n 1l "Thanks for being here. Even if you only stood there. Most people just... don't."
    if n11_gate == "froze":
        mc "I didn't come over. I froze. I'm sorry."
        n 1g "I know. I saw. It's all right. A lot of people freeze. I'd rather you froze and stayed than ran."
        "It isn't forgiveness exactly. It's more like being handed my own coat, after I'd given up on getting it back."
    elif n11_gate == "fetched":
        n 1g "You went to get someone. Without me asking. I'd have said no, if you'd asked."
        mc "I know. That's why I didn't ask."
        n 5s "...Good. Idiot. Good."
    else:
        n 1g "He's careful. When there's people. Don't, don't look at me like that. I'm just saying. You pick things up."
        "I don't have anything to say to that. I put my own hand over hers, and she lets me."
    hide natsuki
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Dusk. The closing, and the people who stayed.
# ---------------------------------------------------------------
label n11_dusk:
    scene bg courtyard_day
    with dissolve_scene_full
    play music t6
    "By the closing, the courtyard has turned amber, and somebody's put the lanterns on. A hundred small lights come up in the dusk, uneven and slightly wrong, like stars hung by someone who's only seen them in a book."
    if n11_opened_door:
        "At the edge of the crowd, in a folding chair, Ms. Hayashi has saved a seat for Natsuki, and she's put her handbag on the next seat for me. It's the kind of thing you do for a person without ever mentioning it."
    $ n11_left = len(left_girls)
    if n11_left >= 1:
        $ n11_lg = afr_gname[left_girls[0]]
        "On the far side of the courtyard, [n11_lg] is watching, a small figure at the edge of the light. I wave. She doesn't wave back. She doesn't go, either."
    show natsuki 1c zorder 2 at t11
    "Natsuki finds me by the tea urn. She's holding two paper cups and her face has been washed, quite recently, and her eyes are red at the corners in the way that means she's been very brave in a toilet cubicle."
    n 1c "Here. It's hot. I put in too much sugar. That's your problem, not mine."
    "I take it. It's very sweet, and I drink it all."
    call afr_stolen("natsuki")
    if n10_read_poem:
        n 5s "I read the whole thing. 'Twenty Minutes'. The proper one, at the rehearsal. I told you I would, and I didn't think I would, and I did. Ms. Hayashi clapped. Really slowly. It was awful."
        mc "I know. I was there."
        n 1l "I know you were. I could see your face. It was like... a lighthouse. Don't tell anyone I said that."
    else:
        n 1l "I didn't read the other one. The real one. I couldn't. I kept thinking he'd be at the back. But I will. One day. I'd like to read it to someone who isn't scared of it."
    n 1g "Eight o'clock. That's the deadline. Ms. Hayashi says there's a thing she can do, a, a form, and a person, and a conversation that isn't tonight but could be Monday."
    n 1c "It's not magic. It's paperwork. I looked it up. It takes ages. It doesn't mean it isn't something."
    if n11_opened_door:
        mc "It's something."
        n 5s "Yeah. It's something."
        $ n11_counsellor = True
    else:
        menu:
            "Offer to go with her on Friday.":
                mc "Would you want me to come with you to the counsellor? On Friday?"
                n 1l "...Maybe. Ask me again on Friday. I might say yes. I might say yes before I know I've said it."
                $ n11_counsellor = True
            "Leave it for her to bring up.":
                mc "Only if you want to talk about it. I'm not going to push."
                n 1g "...Okay. Thanks. I mean it. Don't make me say it twice."
    if keepsakes["natsuki"]:
        $ n11_keep = keepsakes["natsuki"][0]
        "She nods at my pocket. \"You've still got [n11_keep], haven't you? You keep patting it.\" I hadn't realised. I pat it again, and she almost smiles."
    "A bell rings somewhere in the school, thin and silvery, and the courtyard hushes. The festival is ending. It's the longest day of my life, and it's gone in a breath."
    n 1c "Come on. We're doing the last thing. Don't dawdle."
    call afr_crack("A place. A place. A place. A place.")
    "The words flicker at the edge of the lanterns and fade, and nobody else looks up. Natsuki stops. She looks at the place where they were, and her hand tightens on her cup."
    n 1g "A place. That's the shelf. I always thought that voice was talking about me."
    hide natsuki
    stop music fadeout 2.0
    return
