# Sayori route, Chapter 4: Poems for Two

default ch4_natsuki_taste = False

label sayori_ch4:
    scene bg class_day
    with dissolve_scene_full
    play music t2
    "Thursday is the kind of day that arrives already tired. The corridor lights buzz, and every window has gone the colour of dishwater."
    "I find Sayori waiting outside the classroom with a thermos in each hand. One is dented and one is new, and she looks very proud of both."
    show sayori 1a zorder 2 at t11
    s 1b "Hot chocolate. The dented one is yours. It's the better one, it's just ugly."
    mc "That's the kind of thing a person says when they've kept the good one."
    s 4a "Maybe! Maybe I'm a bad person! Drink it."
    "It's too sweet, and a little too hot, and I drink it all the way down in the corridor while she watches me, as if I'm taking a test."
    "I'd like to think she's less tired than last week. Her eyes look brighter, anyway. I can't tell whether that's because she slept, or because she's decided not to be tired in front of me."
    s 1x "Monika said she's got something for the club today. Something about pairs."
    mc "Pairs?"
    s 1a "I think she wants us to write for each other. I really hope it's you. I mean, I hope it's me. I mean, if it's anyone else, I'd... be fine."
    "She waves a hand to cover the mess of that sentence, and the thermos wobbles, and I take it off her before it falls."

    scene bg club_day
    with wipeleft_scene
    play music t6
    "The club room has been rearranged. The desks are pushed together into one long table, with pencils laid down the middle like a fence."
    "Natsuki is already there, arms folded, perched on the edge of a chair she plainly doesn't intend to sit on. Yuri is at the far end, pretending to read the spine of a book she's holding upside down."
    show monika 2b zorder 2 at t11
    m 2b "Okay, good, you're here. We're doing something a bit different today."
    "She gives us a smile that's warm all the way to the edges. I try to find the seam in it, and I can't."
    m 1a "Poems for two. Everyone writes a short one, and then swaps with a partner, and the partner writes a reply."
    m 2a "It's not about being good. It's about listening. I think we've all been a bit... scattered lately."
    "Nobody laughs at 'scattered.' Yuri's book stops moving."
    m 1b "I'll put the pairs on the board. Please don't argue, because it'll only make it harder."
    "She turns to the whiteboard and writes quickly, neatly. SAYORI + [player]. NATSUKI + YURI. And underneath, in smaller letters: MONIKA. (Odd one out. I'll float.)"
    "I watch Natsuki read it. She makes a small, sharp sound, a sort of sniff, and looks away so fast that she nearly knocks a pencil off the table."
    show monika 1a zorder 2 at f11
    m "Did you want to swap, Natsuki?"
    show natsuki 1c zorder 2 at t21
    n 5s "No. Why would I want to swap? It's fine. I'd rather do mine alone, anyway."
    m 1d "That's not an option, I'm afraid. Everyone needs a partner."
    n 1g "Then it's whoever. It's fine. Yuri's fine."
    show yuri 1u zorder 2 at t22
    y 1u "Oh. Um. If you'd like, we could... I mean, only if you don't mind."
    n 4b "I don't mind. Don't make it a thing."
    "They sit together at the far end, a careful half-metre apart. It looks like a painting of two people who've never been introduced."
    hide natsuki
    hide yuri
    hide monika

    scene bg club_day
    with dissolve_scene_full
    show sayori 4r zorder 2 at t11
    s 4r "It's us! It's actually us. I'm not going to say anything about it. I'm not."
    mc "You just did."
    s 1l "I know, I'm sorry, I'm going to be very quiet now."
    "She sits so close that our elbows touch, and I can feel her shake with the effort of not talking. She holds a pen like a conductor holds a baton."

    # Optional hub: a small pull
    "Before we start, there's a little gap in the room, where everyone's shuffling. Natsuki catches my eye over the top of her notebook."
    show natsuki 1c zorder 2 at t21
    "She waves a plastic cup at me, quickly, like she hopes no one will see. There's a cupcake on a paper plate in front of her, with a crooked face drawn in frosting."
    n 4w "Hey. Taste this. It's, um. A trial one. I need an honest opinion, and you're the only person who doesn't lie about cake."
    "I can feel Sayori go still beside me. She's looking at her pen very hard."
    menu:
        "Go and try it.":
            mc "Okay. Give me a second, Sayori."
            $ ch4_natsuki_taste = True
            $ attend("natsuki", 2)
            $ neglect["sayori"] += 1
            "I go, and it's quick, and Natsuki is suspiciously pleased. The cupcake is good, with a bit of lime in it that I don't expect."
            n 4b "Honestly. Don't flatter me."
            mc "It's really good. The lime is a surprise."
            n 1l "Well, obviously. I'm not an idiot."
            "When I come back, Sayori has already started. Her pen is moving, and her smile is perfectly in place. She doesn't look up for a long time."
        "Say you'll try it later.":
            mc "Save me one. I'll find you after."
            $ attend("sayori", 1)
            n 5s "Whatever. I'll probably have eaten it."
            "Her voice is brisk, and a bit too high. I have the sense that I've missed some kind of window, and I'm not sure what was on the other side."
            s 1k "That was nice of you. To say later."
            "She says it very evenly. A moment later she presses her thumb against her pen until the nail goes white."
    hide natsuki

    # The poem game
    call sayori_poem_game(4)

    show sayori 1a zorder 2 at t11
    "She's been watching me the whole time, without really watching. Now she holds out her hand, palm up, and I put the page into it."
    "She reads it. I try not to watch her read it, which means I watch her read it. Her lips move on the longer words."
    if sp_heavy >= 4:
        "Halfway down, her face changes. It doesn't fall. It goes still, the way the surface of a pond goes still when something small has sunk."
        s 1h "Oh. This is... a lot more honest than I expected."
        mc "Is it too much?"
        s 1g "No. No. It's like you reached in and found the thing I keep behind the biscuits."
        s 1k "I didn't know you could hear that. I thought it only made noise on my side."
        $ attend("sayori", 1)
    elif sp_light >= 4:
        "Her whole face lifts as she reads, in slow stages, like someone opening shutters one by one."
        s 4r "You wrote a happy one! It sounds like a window. It sounds like it's being opened by someone who really wants the room to be nice."
        mc "I think I wanted it to be nice."
        s 4a "I can tell. It's all over it. It's like being tucked in."
        "She says it so happily, and I'd love to leave it there, but a little twist of worry runs through me. She said 'tucked in' the way you'd say 'rescued.'"
    else:
        "She reads it twice, once quickly and once slowly. I can see her making a choice in the second reading."
        s 1x "It goes up and down. Like weather. I like that you didn't pick a side."
        mc "I couldn't tell which side was yours."
        s 1a "Both. It's both. It's always both."
    "Then she slides her own page across the desk, face down, and puts a finger on the top of it, keeping it there."
    s 1x "Before you read mine. I want to say something."
    s 1g "I wrote it before you finished. I didn't mean to. It just came out, and I couldn't stop. Please don't be freaked out."
    mc "Why would I be freaked out?"
    s 1d "Just read it. And then, um. Look at the last line."
    "She lifts her finger. I turn the page over."
    call sayori_reply_poem
    show sayori 1g zorder 2 at t11
    "I read it again, more slowly. Every line has one of my words in it. Not some of them, all of them, in the right order, set in her round, leaning handwriting."
    "I check the time stamps on my phone, as if that could settle it. I'd written mine at the same table, in the same ten minutes. Her ink is dry. Mine still smudges."
    mc "Sayori. When did you write this?"
    s 1h "I... don't know. It was already there when I looked. Like I'd done it ages ago, and just hadn't turned the page."
    "She laughs, but it sounds like it's being squeezed out of a tube."
    s 1a "It's a good one though, isn't it? Say it's a good one."
    menu:
        "It's beautiful. And a bit scary.":
            mc "It's beautiful. And a bit scary."
            $ noticed += 1
            $ attend("sayori", 1)
            s 1k "Both. Yeah. Both is allowed."
            "She lets her breath out slowly. It sounds like she's been holding it since Tuesday."
        "It's a good one.":
            mc "It's a good one. Really."
            $ ignored += 1
            s 4a "Okay! Good! I'm glad it's good."
            "She turns the page back over, with the same finger, as though she's putting a lid on something."
        "Ask her how she knew your words.":
            mc "How did you know which words I'd pick?"
            $ aware += 1
            $ noticed += 1
            s 1g "I didn't. I just, wrote down the ones that felt like yours."
            s 1d "Is that cheating? It doesn't feel like cheating. It feels like listening."

    # Monika passes
    "A shadow crosses the page. Monika is standing behind us, with her hands clasped lightly behind her back, reading the two poems over our shoulders. I'm not sure how long she's been there."
    show monika 1a zorder 2 at t11
    m 1a "That's very in sync."
    "She says it pleasantly. She doesn't look at me. She looks at the page, at the place where our words meet, and I see her eyes move along the line, and stop."
    m 2a "How long did you take over these?"
    s 1a "Ten minutes?"
    m 1b "Ten minutes. Yes. It looks like it."
    "For a moment she looks as though she might say something else. Her lips part. Her fingers tighten on each other, behind her back, in a way she probably thinks nobody sees."
    m 1k "Well. Keep it up. Everyone, ten more minutes."
    hide monika
    "She goes back to the whiteboard. As she turns, I hear her say something quietly to herself. It might be 'still just before.' It might be nothing at all."
    "Sayori's hand finds mine under the table. Her fingers are cold. She squeezes once, hard, and then lets go."

    "She doesn't let the minute end there. She turns her poem over, blank side up, and draws a very small window in the corner."
    s 1a "That's us. You don't have to say it's good. It's a window. Windows are easy."
    menu:
        "Add a line to the drawing.":
            mc "It needs a person in it."
            $ attend("sayori", 2)
            "I draw a stick figure with a bow that is mostly a circle. She laughs into her sleeve."
            s 4r "He looks like he's about to fall out. I'll hold the frame. That's my job."
        "Tell her you like that she drew it at all.":
            mc "I like that you drew it. The poem was already enough."
            $ attend("sayori", 1)
            s 1l "Enough is a nice word. I don't hear it much. People say more. More is heavier."
        "Turn it back to the words.":
            mc "The poem's the bit that matters."
            $ control += 1
            s 1k "Right. Yes. The words. I'll be serious."
            "She turns it over. The window is hidden. She keeps her thumb on the corner, as if she might flip it back."

    # A pull from Natsuki
    show natsuki 1c zorder 2 at t21
    "Natsuki has come over with the page she wrote with Yuri. She holds it against her chest at first, then puts it down in front of me, face up."
    n 5s "Yuri answered mine properly. She read it like she meant it. Nobody does that."
    "She says it to the paper. Then she looks at Sayori's poem, then at mine, then straight at me, and her chin lifts a fraction."
    n 1g "I'm just saying. Some people actually listen. Some people don't just write what you were going to say."
    "She walks away before anyone can answer. At the door she stops, with her hand on the frame, like she'll turn around, and then she doesn't."
    hide natsuki
    call switch_offer("natsuki")
    if switch_pending or afr_ended:
        return

    # Night
    scene bg bedroom
    with wipeleft_scene
    play music t2
    "I get a text at ten past midnight. It's from Sayori, and it's very short. It says: i wrote another one."
    "A second text arrives before I can reply. It says: it already knows what you'll say."
    "And then a third, much later, when I've been staring at my screen for long enough that my eyes have gone grainy. It just says: sorry. i'm fine. goodnight."
    "I type 'goodnight' and delete it. I type 'are you okay' and delete that too. In the end I send a picture of the sky from my window, a dull yellow rectangle with one star."
    "Her reply is a single strawberry. Then, a minute later, another one."
    "I fall asleep with the phone on my chest, and I dream of a long table where all the pages are already written."
    stop music fadeout 3.0
    return
