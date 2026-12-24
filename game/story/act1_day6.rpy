# Act 1, Day 6 - Sunday: home, the window across the gap, and one phone call

default d6_window = ""
default d6_caller = ""
default d6_call = ""
default d6_promised = False

init python:
    def afr_d6_caller():
        # The girl (not Sayori, who has the window) who has been left waiting longest. Ties are random.
        pool = ["natsuki", "yuri", "monika"]
        top = max(neglect[g] for g in pool)
        return renpy.random.choice([g for g in pool if neglect[g] == top])

label act1_day6:
    stop music fadeout 1.0
    scene bg bedroom
    with dissolve_scene_full
    play music t2
    "Sunday starts the way Saturday did: a buzz, a bright rectangle, and a date that won't look me in the eye."
    "The phone says Sunday. I put it face down and count to ten. When I turn it over it says Saturday, and then, while I'm still reading, Sunday again."
    call flicker
    "Nobody else in the house seems to have noticed. The house carries on being a house, which is almost worse."
    "I lie there and listen to a tap running somewhere, and the ordinary clink of someone washing up, and I try to feel like a person on a day off."

    # The window across the gap
    "Then a window slides open across the gap, with a sound I'd know anywhere."
    show sayori 1a zorder 2 at t11
    "Sayori is leaning on her sill with her chin on her arm, wearing a jumper two sizes too big. She sees me looking, and her face does its slow restart."
    if "sayori" in d5_answered:
        s 4a "Hi. I just wanted to say the bakery's still on my mind. Isn't that silly? A bun."
        if d5_s_slept:
            s 1l "Also, I slept on you. I've been embarrassed for a whole day. It was a nice sort of embarrassed."
            mc "I didn't mind."
            s 1h "I know. That's the nice sort."
        else:
            s 1b "I told it you said hi."
    else:
        s 1b "Hi. I made toast yesterday and ate it by myself, and I told it you were busy."
        if neglect["sayori"] >= 2:
            s 1g "It's okay. Honest. I'm only saying because it was a very quiet toast."
        else:
            s 4a "It was good toast, though."
    "Her curtains move behind her, though the window is the only one open. I decide it's a draught."
    menu:
        "Open your window and lean out.":
            $ d6_window = "open"
            $ attend("sayori", 1)
            "I push the sash up, and the gap between the houses gets narrower, as it often seems to when I'm not watching it."
            s 1x "Do you think days can wear thin? Like a jumper. Not bad, just soft in the places you use."
            mc "Maybe. Do you feel worn thin?"
            s 1a "A bit. But in the elbows. The elbows are fine."
        "Ask if she's all right.":
            $ d6_window = "ask"
            $ noticed += 1
            $ attend("sayori", 2)
            mc "Are you all right? Properly, not the usual."
            s 1g "I'm good at okay. That's not the same as okay."
            s 1h "But thank you for asking it that way. It's easier when it isn't a trick question."
            "She tries to smile and doesn't quite make it, and then she does, and the second one is nearly real."
        "Wave and keep your curtain open.":
            $ d6_window = "wave"
            $ neglect["sayori"] += 1
            "I wave. She waves back, a beat late, and the beat is long enough that I notice it and then pretend I haven't."
            s 4a "See you tomorrow. I'll save you a seat."
    hide sayori
    scene bg bedroom
    with dissolve_scene_full
    "She closes her window quietly. The gap between the houses goes back to being a gap."

    # The phone call
    $ d6_caller = afr_d6_caller()
    $ d6_cname = afr_gname[d6_caller]
    "In the afternoon the house goes slow. I'm halfway through an old textbook I'm not reading when the phone starts to ring."
    "The screen says [d6_cname]. I look at it for two rings, as if it might be a mistake."
    menu:
        "Answer it.":
            $ d6_call = "answered"
            $ attend(d6_caller, 2)
            $ neglect[d6_caller] = max(0, neglect[d6_caller] - 1)
            call expression ("d6_call_" + d6_caller)
        "Let it ring.":
            $ d6_call = "ring"
            $ ignored += 1
            $ neglect[d6_caller] += 1
            "I let it ring out. The screen lights up with a little voicemail icon, eight seconds long. I don't play it. I don't delete it, either."
            "I put the phone face down. It makes the table feel heavier."
        "Text back that you can't talk.":
            $ d6_call = "text"
            $ attend(d6_caller, 1)
            "I type 'can't talk, sorry' and send it before I've read it over. It looks colder on the screen than it did in my head."
            "The reply comes almost at once, a single word: 'okay'. It's the way she says it, I think, even in text."
    "The afternoon drifts. A cloud covers the window, and the room goes a different grey, and I look at the clock and the clock says it's been seven minutes."
    "It feels like an hour."

    # Homework poem, at home, before bed
    scene bg bedroom
    with dissolve_scene_full
    "In the evening I get the sheet out of my bag. A poem for Monday. The pen has dried, and I have to scribble on the corner of the page before it works."
    call afr_poem_game(6)
    scene bg bedroom
    with dissolve_scene_full
    "I put the page face down on the desk. Through the gap, Sayori's light is still on, and mine goes off while I'm watching it."
    "On Monday the board will say Monday. I tell myself that, and it has the sound of a promise made to someone who isn't asking."
    stop music fadeout 3.0
    scene black
    with dissolve_cg
    return

# ---------------------------------------------------------------
label d6_call_natsuki:
    "The line opens with the noise of a kitchen: a fridge door, a rattle of metal."
    n "I'm fine."
    mc "I didn't ask yet."
    n "...Right. Yeah. I knew that. I just— okay."
    n "I made too many. The batch, I mean. I don't need all of them. There's a freezer and it's full and that's a fact about a freezer."
    mc "Do you want me to take some?"
    n "I'm not asking you to take them. I'm saying they exist."
    if neglect["natsuki"] >= 2:
        n "Also you took ages to answer yesterday. Not that I was counting. I was counting."
    else:
        n "Also don't look at your phone while you're at the club. It's rude. Not that I'd know."
    if d5_n_help == "leave":
        n "You saw I was short at the till. I saw you see. I'm not saying anything about it. I'm just saying I saw."
    elif d5_n_help == "pay":
        n "I owe you for the butter. I'm writing it down. It's in a little book. Don't smile. I can hear you smiling."
    elif d5_n_help == "carry":
        n "Thanks for the bag. It wasn't heavy. It was a bit heavy."
    "Behind her, somewhere, a door closes, and her voice drops to almost nothing."
    n "I have to go. Monday. Don't forget the Monday thing."
    "She hangs up before I can ask what the Monday thing is."
    return

label d6_call_yuri:
    "She rings once and stops. Then, after a long minute, the phone rings again. I get the feeling she's working up to it in two goes."
    y "Hello. Sorry. It's me. I mean, you know that. I was going to type, and then my thumb. Sorry."
    mc "It's fine. Hi."
    "Then she doesn't say anything. The line is so quiet I can hear a page turning at her end."
    menu:
        "Ask what she's reading.":
            mc "What are you reading?"
            y "Oh. It's an old one. A man keeps finding that the rooms in his house have gotten a little smaller."
            y "He keeps measuring them. I don't think he's wrong. I think the house is just very honest."
            "She stops, and I hear her breathe, as if she's surprised she said all that."
        "Stay on the line, and don't fill it.":
            "I don't say anything. I let the silence be there, and after a while it's not an awkward one. It's more like we're in the same room with the lights off."
            y "Thank you. This is... easier than talking, actually. I didn't know you could do this."
    if neglect["yuri"] >= 2:
        y "I didn't want to be something you forgot. That's all. It's not meant to be heavy."
    elif d5_y_felt_cold:
        y "I went back to the shop. I put my hand by the wall again. It's still cold. I thought you should know that it's still true."
    y "Okay. I'll let you go. I'll see you tomorrow. Sorry. Goodnight. It isn't night. Goodnight anyway."
    return

label d6_call_monika:
    "I pick up, and open my mouth, and she's already speaking."
    m "Yes, I'm well, thank you. And you."
    "It wasn't what I was going to say. I wasn't going to say anything yet."
    mc "I didn't ask."
    m "...No. You were about to. I'm sorry. I'm still on yesterday's schedule."
    m "I only wanted to confirm Monday. Same time. Same room. I like to hear it said by the person it's about."
    m "Do you promise?"
    menu:
        "Promise her.":
            $ d6_promised = True
            $ attend("monika", 2)
            mc "I promise. Same time, same room."
            m "Thank you. I'll write it down as 'yes'. I won't write it as 'probably'."
            "Her voice is lighter, and a bit breathless, as if she'd been carrying it up a stairway."
        "Say you'll try.":
            $ attend("monika", 1)
            mc "I'll try. I can't promise the whole day."
            m "Trying is a very good answer. I'll write it down as 'yes' anyway. It's easier to read."
    if d5_m_asked == "waitress":
        m "And, about the cafe. You noticed. I'd like to tell you I didn't mind. I did, a little. I'm glad it was you."
    elif d5_m_asked == "planner":
        m "The planner is yours, if you want it. When it's done. Not before. It's not very good yet."
    if neglect["monika"] >= 2:
        m "You were very kind to the others yesterday. I could tell. I don't mind. I'm only mentioning that I'd noticed."
    "She says goodnight when it's mid-afternoon. A second later she laughs at herself, a short real sound that makes me like her better."
    return

# ---------------------------------------------------------------
# Sayori - after Day 6
# ---------------------------------------------------------------
label persp_sayori_day6:
    call persp_in("sayori")
    scene bg sayori_room
    with dissolve_scene_full
    play music t2
    "It's quiet in my room. The kind of quiet where you can hear the clock deciding what to do."
    "I've left the window open a crack, because I like to know it can be opened. The curtain moves, and I tell myself it's the wind."
    if "sayori" in d5_answered:
        "He wrote to me first yesterday, or second. It's hard to remember which. We went to the bakery, and it was so ordinary that I almost forgot to be scared of it."
        if d5_s_slept:
            "I fell asleep on him. I'm still embarrassed, but it's the warm sort. I haven't slept like that in a long time, as if somebody had put a blanket on the whole afternoon."
    else:
        "He didn't write to me yesterday. Or he did, but not first, and that's all right. I had toast. I told it that he was busy. It was a good listener."
    if d6_window == "ask":
        "Today he asked if I was all right, properly, and I told him the truth, a little. It came out as a joke, but it was the truth with a joke on top, like icing on something that hasn't risen."
    elif d6_window == "open":
        "He opened his window and leaned out, and for a minute I didn't have to be funny. I could just be a person on a windowsill."
    else:
        "He waved. It was a real wave, I think. I waved back too late, and I saw him notice, and then I saw him not say."
    if d6_call == "answered":
        $ ccname = afr_gname[d6_caller]
        "Later, I saw his light, and I saw him with the phone at his ear. I'm not sure who it was. I think it was [ccname]. I didn't count how long. It was eleven minutes."
    elif d6_call == "ring":
        "Later, I saw his phone light up on the desk and go dark again and light up. He didn't pick it up. I felt something awful, and then I felt guilty for feeling it, and then I ate a biscuit."
    else:
        "Later, I saw him type something and look at it for a long time. I know that look. It's the look of someone deciding how kind to be."
    "I want to be a person who is glad that he has friends. I am glad. I'm gladder than I'm anything else. It's just that the gladness has a very small room, and it keeps getting crowded."
    "I open the biscuit tin. There are four plain ones on top, and under them a strawberry one I didn't buy. I put it back."
    "On the back of my hand, in pen, there are four little people holding hands. The pen has smudged. When I look again, there are five. I think I drew a fifth without noticing."
    "Through the gap, his light goes out. Mine stays on a while. Somebody has to keep it on."
    call persp_back
    return
