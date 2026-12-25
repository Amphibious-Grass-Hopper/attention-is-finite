# Sayori route, Chapter 9: What She Fixed

default ch9_helped_tidy = False
default ch9_asked_others = False

label sayori_ch9:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "Two days later she's back, and she's tidying. I notice it from the door, before I've even put my bag down."
    "The club room is cleaner than I've ever seen it. The paint pots are lined up by colour on the windowsill. The brown paper is rolled and tied. Every desk has been pushed into a neat, exact row, so that you could lay a ruler along it and not find a gap."
    show sayori 1a zorder 2 at t11
    "Sayori is on a chair, reaching up to straighten the festival banner, with a duster in her back pocket and her sleeves pushed up. She's smiling. It's a good smile, a bright one, and I feel the relief of it all the way down my arms."
    "It takes me a moment to see that it hasn't moved since I came in."
    s 4a "You're here! Look at it! Doesn't it look nice?"
    mc "It looks... really tidy."
    s 1k "I know! I had so much energy! I woke up and it was all just there, waiting."
    "She hops down from the chair without a wobble. Sayori, who once tripped over a flat floor, steps off a chair as lightly as a cat. I notice that more than I notice the banner."
    menu:
        "Say: You look better. I'm glad.":
            mc "You look better. I'm really glad."
            $ attend("sayori", 1)
            s 1a "I am! I really am. I decided I'm going to fix everything."
            "She says it brightly, and it lands like a stone dropped in a pool."
        "Ask: Are you sure you're not overdoing it?":
            mc "Are you sure you're not overdoing it? After Monday?"
            $ aware += 1
            s 1x "Monday was Monday. That's all done now. I tidied it away."
            "She says it so lightly that I hear my own question, back to front, in her voice."
        "Offer to help her finish.":
            mc "Can I help? I'm not as good at straight lines as you, apparently."
            $ ch9_helped_tidy = True
            $ attend("sayori", 2)
            s 4a "Yes! Please! You can do the shelf!"
            "I follow her gaze. The shelf is Natsuki's. It's where her manga lives."
    hide sayori

    scene bg club_day
    with dissolve_scene_full
    "I start in the corner, where Natsuki's manga collection takes up most of the lowest two shelves. I've always liked looking at it. The spines are cracked and the corners soft. You can tell where she's read her favourites a dozen times."
    "I've been moving books for a minute before it occurs to me that there are fewer than there were."
    "Not many fewer. A gap here, a gap there. Like someone's taking one out every day, just before anyone comes in."
    if ch9_helped_tidy:
        "I'm holding the last volume in my hand when I see the thing beneath it. It's not a book. It's a small flat rectangle of dust-free shelf, the exact size of a missing cupcake tin."
        "I could swear the tin was there yesterday. I know it was. There's a ring on the wood where it sat."
    else:
        "From the doorway I hear Sayori humming. It's a happy tune, but it wobbles at the end of each line, like something being sung to keep a door shut."
    scene bg club_day
    show natsuki 1c zorder 2 at t21
    show yuri 1a zorder 2 at t22
    "When the door opens, it's Natsuki and Yuri, coming in together. They've obviously met in the corridor, and for once it's not an argument. It's a small, pleased conversation about a library book."
    "They stop at the threshold, the way people do when a room doesn't match their memory of it."
    n 1c "Why's it so... empty?"
    y 2a "Is it? I thought it was just clean. It's very clean."
    "Natsuki walks to the shelf. She stands in front of it for a long time. Her hand goes out, and hovers, and comes back to her side."
    n 1l "Where's my... there was a blue one. Volume six."
    "She says it carefully, as though checking a word she's not sure she knows. She doesn't say, someone took it. She doesn't say, I read it yesterday. She says, there was a blue one."
    "Then I watch her look at me, and the sharp, quick Natsuki that I know frowns, and puts her chin up, and says nothing at all."
    y 1u "I... my cup's gone too. The tea one. I might have left it at home."
    "She's looking at the windowsill, at the spot where the little blue cup has always stood, a ring of faint tea stain on the sill beneath it, polished away."
    menu:
        "Tell them you noticed it too.":
            mc "I noticed it too. Things have been... moving."
            $ noticed += 1
            $ aware += 1
            $ ch9_asked_others = True
            n 4b "Moving where? Things don't move."
            y 1u "They do if someone's moving them. Sorry. That sounded..."
            "Natsuki and Yuri look at each other. It's the first time I've seen them look at each other like allies, and not like rivals. It's brief, but it's there."
        "Say it's probably nothing. Someone tidied.":
            mc "It's probably nothing. Sayori just tidied."
            $ ignored += 1
            n 1c "Yeah. Sure. She did."
            "She isn't convinced. She isn't arguing, either, and that is somehow worse."
        "Ask them if they feel okay.":
            mc "Do you two feel okay? Is anything... missing, for you?"
            $ attend("natsuki", 1)
            $ attend("yuri", 1)
            $ ch9_asked_others = True
            n 1l "That's a weird thing to ask."
            y 2a "No, it's a kind thing. It's just... I don't know how to answer."
            "It's a long moment. Then Natsuki says, very quietly, 'I keep forgetting what I came in for. Is that normal?'"

    hide natsuki
    hide yuri
    "A shadow crosses the floor, long and thin, from the door. When I look up Monika's already there, with her bag on one shoulder and her face composed into something warm and polite."
    show monika 1a zorder 2 at t11
    m 1a "Oh, doesn't it look lovely? Sayori's been working so hard."
    "She says it to the room. Then she sees the empty shelf, and her smile stops, mid-line, like a video with a dropped frame. It lasts maybe half a second, and then it's gone."
    m 2b "I'll find those for you, Natsuki. They'll turn up."
    "It's the gentlest, most reasonable sentence, and I see Natsuki's hands tighten on her bag strap. She didn't say what she'd lost."
    hide monika

    call persp_monika_ch9

    scene bg club_day
    with dissolve_scene_full
    show sayori 1a zorder 2 at t11
    "At the end of the day, when the others have gone, Sayori finds me by the window. She's carrying a small stack of paper and a pencil, and she's biting her lip in the way she does when she's about to say something she's rehearsed."
    s 1k "Can I tell you my plan? I think it's a good one."
    mc "Go on."
    s 4a "If the club is smaller, there's less to count. Fewer people to give hours to. I did the sums. If it's just a few of us, it comes out even. Everyone gets the same, and nobody gets left behind."
    "It sounds so reasonable that it takes a full breath before I hear what it actually says."
    s 1d "I'm not mean about it. I don't take anyone away. I just... they get a bit quiet. And then they're fine. They don't mind. I checked."
    "She holds out the paper, as proof. It's a list, in her round clear handwriting. At the top it says 'Fair shares.' Under it are four columns. One of them has a neat line drawn straight through it."
    menu:
        "Take her hands. Tell her this isn't fair, it's disappearing.":
            mc "This isn't fair, Sayori. It's making them vanish. Please stop."
            $ aware += 2
            $ attend("sayori", 1)
            s 1h "But if I stop, there's too many of them. And not enough of you."
            "She says it as if it's a fact of arithmetic, and the horror of it is how little she wants it to be true."
        "Tell her she doesn't have to count. Say there's enough of you.":
            mc "You don't have to count. There's enough of me. I promise."
            $ attend("sayori", 2)
            s 1l "You can't promise that. The numbers say."
            mc "The numbers are wrong."
            "It's a brave thing to say, and for a second I think I've reached her. Then her eyes slide away, towards the corner of the room, as if there's someone there she's afraid will hear."
        "Look at the list. Don't say anything.":
            $ control += 2
            $ ignored += 1
            "I look at the list. I look for a long time. Somehow I don't tell her it's wrong."
            s 1a "You see? It's fine. It's actually really fair."
            "Her smile locks into place, and I realise, belatedly, that my silence has just told her I agree."

    call afr_meter_flash(1.0)
    show sayori 1a zorder 2 at t11
    "For one second the whole room glitches. The desks flicker out and back in. The window goes white and then the normal grey. Sayori doesn't blink."
    s 1x "Did you see that? It's getting louder. I think whoever's watching is getting tired of waiting."
    "She says it so calmly that I almost don't hear it."
    s 1d "Festival Eve is soon. I have to finish before then."
    mc "Finish what?"
    "She doesn't answer. She looks past me again, and smiles."
    scene bg corridor
    with wipeleft_scene
    "I walk home alone. Every desk I pass in the corridor has been pushed into the same exact row."
    "At the corner there's a gap in the fence, one panel missing, a neat rectangle of garden behind it. I stand there for a while before I realise I can't remember if that panel was ever there."
    stop music fadeout 3.0
    return

label persp_monika_ch9:
    call persp_in("monika")
    scene bg club_day
    with Dissolve(0.5)
    play music t9
    "They're missing again. A blue manga. A little cup. It's the third time this week, and it's getting harder to put them back."
    if ch9_helped_tidy:
        "I put them back. I always put them back. He helped her tidy yesterday, and I watched her smile at the shelf as if it were a trophy. That's when I stopped being sure I could stop her."
    else:
        "I put them back. I always put them back. I'm the one who remembers where everything goes. It's the only thing I'm sure of."
    "I count the club the way I always count. Four, and him. One of the four is doing the counting for me, now, and she's much better at it than I ever was."
    "I should stop her. I know exactly how. I wrote the thing that could. And I stand in the corridor with my hand on the door and I find I can't make myself press it."
    "Because she's right about one thing. There isn't enough of him to go round. There never was. I've known that since the very first loop."
    "I smile, and I go in. It's what I do. I'm very good at it, and I hate it more every time."
    call persp_back
    return
