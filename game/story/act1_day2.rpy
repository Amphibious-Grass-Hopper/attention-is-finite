# Act 1, Day 2 - poems that don't match (revised)

label act1_day2:
    scene bg bedroom
    with dissolve_scene_full
    "I wake to light across the floor and the sound of someone, somewhere, setting a plate down."
    "My shoes are still on. I don't remember lying down, and I don't remember not lying down."
    "The window shows Sayori's curtains drawn. I don't know what I expected."
    scene bg residential_day
    with wipeleft_scene
    play music t2

    "Sayori is waiting at the corner. That alone is strange, because I'm usually the one who waits."
    "She's leaning against the wall with her bag at her feet and her eyes half closed, and I slow down so I don't startle her."
    show sayori 1a zorder 2 at t11
    "She opens one eye, then the other. A small, slow smile spreads."
    s "Morning. Did you write your poem?"
    mc "I did. You?"
    s 4a "Of course. The window one. Like I promised."
    "She tugs at the strap of her bag, not quite meeting my eyes."
    s 1x "It came out really fast. It was like my hand already knew it."
    mc "That's lucky."
    s 1b "Mm. Except it got to the end before I did."
    mc "What does that mean?"
    "She starts to answer, then her eyes fall on a vending machine at the end of the street and her whole attention goes there."
    s 4p "It means I need something sugary. Come on."
    "I follow. I don't think I've misheard her. I just think she doesn't want to explain."

    "All morning the classroom clock reads five to four."
    "Nobody mentions it. I try to look at the second hand and find that I've forgotten what I wanted to check. By lunch I've stopped looking."
    call d2_classroom
    call mini_lesson("day2")

    scene bg club_day
    with wipeleft_scene
    play music t3

    "In the clubroom the desks have been pushed into a loose ring. Poems lie face-down in front of everyone, the way they do when nobody wants to go first."
    "Monika stands by the whiteboard, tapping the cap of her marker against her palm."
    show monika 1b zorder 2 at t11
    "She waits until the rustling stops. Her smile is bright and patient."
    "Monika claps her hands together once, softly, and the whole room turns toward her without being asked. It's the way she does everything, easily, as if she's been doing it all her life."
    m 2b "Okay, poems out, everyone! I've been looking forward to this all week."
    m 1a "Share with whoever you like... though I'll admit I'm curious who'll get you first."
    "She says it lightly, and then her smile slips for half a second, like she's heard herself say it."
    m 2b "I mean, it'd be nice if nobody got left until last."
    "I can't tell if that was a joke. I'm not sure she can either."
    "She says it to the room. Her eyes find me, and then go politely elsewhere."
    hide monika

    "Four people, each holding paper, each pretending not to wait for me."
    "I only have time to read with part of them, and I can't help feeling that wherever I go, the others will notice."
    call club_hub(2, 3, "Who do I show my poem to?")

    call d2_argument
    call d2_closet

    scene bg club_day
    with wipeleft_scene
    "Afterwards the room empties by degrees, until it's only me, Monika and the sound of the clock."
    "I start stacking chairs, because nobody else is going to, and because I don't know what else to do with my hands."
    show monika 1a zorder 2 at t11
    "Monika appears at the other end of the row. She lifts a chair without looking, matching my pace, and her expression is soft and a little tired."
    m "You don't have to."
    mc "It's four chairs."
    m 1b "Five."
    "I count them. Five, one each."
    m 1a "Who did you enjoy reading with today?"
    mc "Does it matter?"
    m 2a "To the club? Very much."
    "She squares the last chair to the desk and checks the clock."
    m 1k "Five to four. Time flies."
    "Outside, it's nearly dark."

    stop music fadeout 3.0
    scene black with dissolve_cg
    return

label d2_sayori:
    scene bg club_day
    with wipeleft_scene
    "Sayori has fallen quiet over her poem. She has her cheek propped on her fist, and she's rubbing the paper's corner between two fingers until it frays."
    "I'm not sure if she wants company or if I'd be interrupting. I decide to sit anyway, a polite distance away."
    show sayori 1a zorder 2 at t11
    "She notices before I'm settled. Her eyes widen, then crinkle."
    s "Oh. You picked me. I thought you might go for Yuri."
    mc "Why Yuri?"
    s 1x "She's... good at it. Poems, I mean."
    "She laughs at herself, quietly, and hands me her page without waiting for an answer."
    s 1a "You first. Please. I need to see your face when you read it."
    "I read it, and her eyes follow mine down the lines."
    s "Do you like the bit about the bus stop?"
    mc "I wrote that."
    s 4r "I know. I like it. It sounds like you were waiting for somebody."
    mc "I suppose I was."
    s 1x "Was it me? You can lie."
    s 1a "Here's mine."
    call afr_poem("sayori", "Window", "I left the window open\nso the morning would know where to find me.\n\nIt came in. It sat on my bed.\nIt asked if you were coming too.\n\nI said yes, yes, of course,\nand kept the other side warm.\n\nPlease don't make me a liar.")
    show sayori 1a zorder 2 at t11
    "I read it to the end. The last line wasn't there when she handed it over. I'm almost sure."
    "She watches me read, her fingers laced tightly in her lap. I wonder if I should say something, or if I'm only imagining the last line."
    menu:
        "Point out the last line.":
            $ noticed += 1
            $ attend("sayori", 1)
            mc "The last line. Did you add that just now?"
            "Her brow furrows."
            s 1b "What last line?"
            "I turn the page toward her. It ends at 'warm'."
            s 1l "You're funny. You can add one if you want."
        "Pretend you didn't notice.":
            $ ignored += 1
            mc "It's really nice."
            "She lets out a breath I didn't realise she was holding."
            s 4a "Good. Nice is the best one."
        "Ask if she's okay.":
            $ attend("sayori", 2)
            mc "Are you doing alright?"
            "Her smile falters for a heartbeat, then she smooths it out."
            s 1g "Why? Do I look not?"
            s 1k "...I slept weird. I kept waking up to check if it was Tuesday."
            s 1a "Anyway. It isn't."
        "Change the subject.":
            mc "Did you get breakfast in the end?"
            s 4p "Two of them. I couldn't remember if I'd had the first."
    return

label d2_natsuki:
    scene bg club_day
    with wipeleft_scene
    "Natsuki has dragged her chair into the corner by the window. She's hunched over her notebook, curtain of pink hair half hiding her face, and she's chewing the end of her pen."
    "She definitely knows I'm walking over, because her shoulders rise a little more with every step. I get the feeling I should say something light, but my mind goes blank."
    show natsuki 1c zorder 2 at t11
    "When I stop at her desk she looks up, narrows her eyes, and snatches my poem out of my hand before I can offer it."
    n "Let me see that. I'm only reading it because Monika said to."
    "She reads quickly, her lips pressed flat, then goes back to the top and reads it again more slowly. I can't tell whether that's good or bad."
    n 2c "It's not terrible."
    mc "High praise."
    n 4b "It's, like, decent. Don't let it go to your head. ...Read mine."
    "She pushes a crumpled page across the desk without looking at me, her face turned to the glass."
    call afr_poem("natsuki", "Top Shelf", "I keep the good ones high\nwhere nobody can bend them.\n\nYou can look.\nYou can ask.\nYou can't just take.\n\nThere's only so much room up there.\nI measured.")
    show natsuki 1a zorder 2 at t11
    n "It's about books."
    mc "I didn't say anything."
    n 5g "You had a face."
    "Her cheeks are pink, and she swipes at her nose with the back of her wrist as though she hopes I won't see."
    "While she puts the poem away, her manga slides off the corner of the desk and falls open."
    "One panel shows the baker holding the last roll. The next shows a clubroom."
    scene cg_manga_panel
    with dissolve_cg
    "Four desks pushed together. A boy, seen from behind. No speech bubbles, only a caption: DON'T LOOK AWAY."
    scene bg club_day
    show natsuki 1c zorder 2 at t11
    with dissolve_cg
    "She's already lunging for it, face burning, and her hand is on the page before I can read more."
    menu:
        "Ask her about it.":
            $ noticed += 1
            $ attend("natsuki", 1)
            mc "Is your bakery manga set in a school now?"
            n 1g "What? No."
            "She flips through it, faster and faster. Bread, bread, bread."
            n 4w "If you want to make stuff up, write it in a poem."
        "Pretend you didn't see it.":
            mc "Here. I think you dropped this."
            $ ignored += 1
            "I hand her the book, closed. She checks the spine for creases before she takes it."
            n 1l "Thanks. You didn't bend it. Good."
        "Joke that the book is broken.":
            $ noticed += 1
            mc "I think your copy's broken."
            n 4w "It's mint. Take that back!"
            call flicker
            n 1c "...Take it back anyway."
        "Stay quiet.":
            "I say nothing."
            $ attend("natsuki", 1)
            "I keep looking at the spot where the panel was, until she notices where I'm looking."
            "She shuts the book and holds it shut with both hands, and her voice is smaller than I expect."
            n 2c "That page isn't yours."
    return

label d2_yuri:
    scene bg club_day
    with wipeleft_scene
    "Yuri is sitting very straight at the edge of the room, with her poem laid in front of her and both hands pressed flat on either side of it, as if it might float away."
    "I hesitate behind her chair. She hasn't noticed me, and I realise I don't know how to approach someone that carefully still."
    "I clear my throat as quietly as I can. She starts anyway, and a tuft of long hair slips over her shoulder."
    show yuri 1a zorder 2 at t11
    y "Oh! I didn't hear you come over. Sorry... I was kind of hoping you would. Not that I was watching for you or anything."
    "Her fingers fidget at the edge of her sleeve, and I get the sense she's rehearsed this."
    "She takes my poem by the edges, carefully, and reads it with her head tilted."
    y 3a "You end before the thing happens. The bus never arrives. I like that you let it stay missing."
    mc "I ran out of ideas."
    y 1s "Sometimes that's where the honest part begins."
    y 2a "Mine is... kind of personal. Um, could you not look at me while you read it?"
    "I look at the page. I can feel her not looking at me."
    call afr_poem("yuri", "Seam", "There is a seam in the afternoon.\nI ran my thumb along it\nand it did not give.\n\nOn my side: tea, dust, my own breathing.\nOn yours:\nI cannot say.\n\nYou, who are not quite in the chair.\nYou, holding him still so he can read this.\n\nDo you take sugar?")
    show yuri 2v zorder 2 at t11
    "You, who are not quite in the chair. I shift in mine."
    "I'm not sure what I'm supposed to feel. It's a lovely poem, and it also makes the back of my neck prickle."
    menu:
        "Ask who it's written to.":
            $ noticed += 1
            $ attend("yuri", 1)
            mc "Who's 'you'?"
            "Her fingers curl tighter around her sleeve."
            y 2v "I thought I knew when I started."
            y 1u "Halfway down, it stopped being you. It was someone just behind you."
        "Act as if it's an ordinary poem.":
            $ ignored += 1
            mc "The tea details are good."
            "She blinks, as if something has been pulled shut."
            y 4a "Oh. Y-yes. Thank you."
        "Compliment the writing.":
            $ attend("yuri", 2)
            mc "It's the best thing I've read here."
            "Her eyes go round. A flush climbs from her collar to her hairline."
            y 3f "Maybe don't say that where the others can hear..."
            y 1s "...Could you say it again? Quieter, this time?"
        "Change the subject.":
            mc "How's that last page going?"
            "She's almost relieved, and almost disappointed."
            y 1a "I finished it last night. This morning there was another."
    return

label d2_monika:
    scene bg club_day
    with wipeleft_scene
    "Monika is perched on the edge of the teacher's desk, a clipboard resting across her knees, and she's watching the rest of the club with a look that is warm and entirely unreadable."
    "I think I've been standing here longer than I meant to. When I finally move, she turns to me as though she's been expecting it."
    show monika 1a zorder 2 at t11
    m "Oh. Me first? I wasn't expecting that."
    "She says it lightly, but her smile pauses before it finishes."
    "She reads my poem without moving her eyes much."
    m 1b "Bus stop. That's new."
    mc "New compared to what?"
    m 1k "To what I expected from you."
    "She laughs, and it sounds almost real."
    m 2b "Here. I kept mine short."
    call afr_poem("monika", "Good Host", "Pour evenly.\nAsk each one a question.\nRemember who takes what.\n\nLaugh half a second after\nso it looks like the first time.\n\nIf a guest sees the clock,\nmove the clock.")
    show monika 1a zorder 2 at t11
    m "It's just about running a club."
    "I read the last line again. I'm not sure if I'm meant to ask about it."
    menu:
        "Ask about the clock line.":
            $ noticed += 1
            mc "Why would you move the clock?"
            "Her eyes flicker, only for a moment."
            m 1d "Why would a guest be watching it?"
            "She takes the poem back before I can answer."
        "Say it sounds tiring.":
            $ attend("monika", 2)
            mc "Sounds like a lot of work."
            "For a moment she has no face ready at all."
            m 1c "...It is, a bit."
            m 1a "Go on. The others are waiting."
        "Say you like it.":
            $ attend("monika", 1)
            mc "I like it. It's neat."
            m 1k "Neat is what I was going for."
    return
