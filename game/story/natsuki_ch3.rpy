# Natsuki route, Chapter 3: Margins of Panels

default n3_returned_book = False
default n3_said_about_panel = ""

label natsuki_ch3:
    scene bg class_day
    with dissolve_scene_full
    play music t7
    "I read it in two nights. I'm not a manga person, or I wasn't, and I'm surprised how fast it goes. It's about a girl called Haruka, who bakes bread at dawn in the back of her aunt's shop, and what she does with the hours between the loaf and the first customer."
    "It's quiet and funny and unexpectedly sad, and on the last page I find myself sitting very still, with the book open on my knee, and my chest feeling full."
    "I bring it back on Monday. I've put a strip of paper in the page I liked best, and I've written on it, very small, in pencil. I'm not sure why. It feels more honest than saying it aloud."
    show natsuki 1c zorder 2 at t11
    "She's at her desk, early, on her own. She sees the book in my hand and sits up very straight, and doesn't say a word. She looks as though she's been waiting all weekend, and would sooner die than admit it."
    n 1c "Oh. You finished. Already."
    mc "I really liked it."
    n 1g "...Which part?"
    "She says it carelessly, looking at her desk. Her hand, on the page, is gripping the edge so tightly her knuckles are white."
    menu:
        "Tell her the part about the bread.":
            mc "The part where Haruka lets the dough rest. When she says, 'it needs time, not help.'"
            $ n3_said_about_panel = "bread"
            $ attend("natsuki", 2)
            n 1l "That's... that's the best part. That's the actual best part. Nobody ever says that one."
            "She says it very quietly. She looks, for a moment, like someone who's been handed back something she thought was lost."
        "Tell her it made you cry a bit.":
            mc "Honestly? It got me at the end. I may have teared up."
            $ n3_said_about_panel = "cry"
            $ attend("natsuki", 1)
            n 4w "It did NOT! You did NOT! It's a manga about bread!"
            n 1l "...Did it really?"
            mc "Really."
            "She presses her lips together, and her eyes go bright. She nods, once, tightly."
        "Say you preferred the first volume.":
            mc "I liked the first one a bit more, to be honest."
            $ n3_said_about_panel = "first"
            $ attend("natsuki", 1)
            n 4w "The FIRST one? Are you kidding? It's got the worst art!"
            n 1c "...Okay. Explain. Why the first one?"
            "She leans forward, glaring, thoroughly invested. It's the most animated I've seen her. We argue for ten minutes about pacing. I think it's possibly the best conversation I've had all term."

    "She takes the book from me, and opens it to the strip of paper, and reads what I wrote. I watch her face. She reads it once, and she reads it again, and she closes the book."
    n 1l "That's... fine. I mean. Fine. That's a good bookmark."
    "She doesn't look at me. She puts it carefully on the shelf, in its gap, and for a moment her fingers rest on the spine, as if she's saying goodbye."
    n 1c "I'll lend you the next one. If you want. Only if you want."
    "I tell her I'd like that, and she goes pink all the way to her ears, and turns away to fiddle with her bag."

    scene bg club_day
    with wipeleft_scene
    "Over the next two weeks, it becomes a kind of habit. A book goes into my bag on Monday, and comes back on Thursday, with a note tucked in. She doesn't write much. A line, a word, a tiny drawing of a face with its tongue sticking out."
    "I write back. I draw a cat in the corner, badly. She sends it back with a correction, in red pen: a better cat, with a proper tail."
    "It's silly. It's ridiculous. I'm looking forward to it more than I'd like to admit."
    scene bg corridor
    with dissolve_scene_full
    "It's a Friday when I find it. I'm reading on the bus, the fourth volume, with a pencilled note from her on the first page. I turn to a double-page spread of a bakery in the early morning, with the light coming in sideways through the window."
    "And I stop."
    "In the background of the panel, in the corner of the shop, behind the baker, there's a girl. She's drawn in the same fine ink as everything else. She's sitting on a stool with her knees drawn up, looking not at the baker, and not at the bread, but straight out of the page."
    "She has short pink hair, tied in two little side tails. She's holding a cupcake in both hands. She looks like she's waiting for someone to say something."
    "I've read this book before. I've read this page. There wasn't a girl on the stool. I'd swear it on my life."
    menu:
        "Show Natsuki.":
            mc "I'll ask her. Right now."
            $ noticed += 1
            $ aware += 1
            scene bg club_day
            with wipeleft_scene
            show natsuki 1c zorder 2 at t11
            "She's at her desk, with her pencil in her teeth, drawing something small. She looks up when I put the book down in front of her, open to the page. I watch her eyes find the girl on the stool."
            "She goes completely still. The pencil falls out of her mouth, and rolls across the desk, and drops off the edge."
            n 1g "That's not in the book."
            mc "I know."
            n 1l "I've read this one... I don't know. Fifty times. That's not... who drew that? I didn't draw that."
            "She's very pale. She puts her hand flat on the page, as if holding it down."
            n 1g "It looks like me."
            mc "It does."
            n 4w "It's not funny! Don't say it like it's funny! Is it a joke? Did you do it? Did Yuri do it?"
            mc "I didn't. I swear."
            "She searches my face for a long time. Then her shoulders drop, a fraction. She believes me, I think. It would be easier if she didn't."
        "Close the book, and say nothing.":
            $ ignored += 1
            "I close the book. I put it in my bag. I take it out again, and look, and the girl's still there, on her stool, looking at me."
            "I put it away. I tell myself I'll show her tomorrow. I don't."
            scene bg club_day
            with wipeleft_scene
            show natsuki 1c zorder 2 at t11
            "She asks me, on the Monday, if I finished it. I say I did. She asks what I thought, and I say it was good, and she waits for more, and I haven't got more."
            "I see her face close, a very little. I think she thinks I'm just being polite."
        "Draw something next to the girl, in pencil.":
            $ noticed += 1
            $ aware += 1
            $ attend("natsuki", 1)
            "I get out my pencil. I draw, next to the girl on the stool, a small, bad cat, sitting very straight. I add a speech bubble: 'Hi.'"
            "When I look back down, a minute later, the cat is still there. It's been inked in. Not by me. It's perfectly neat, and a little better than mine, with a tail."
            scene bg club_day
            with wipeleft_scene
            show natsuki 1c zorder 2 at t11
            "I show her, later. She stares at the cat, and doesn't say anything for a while. Then she says, very quietly, 'It's got a good tail.'"
    hide natsuki

    call persp_natsuki_ch3

    scene bg residential_day
    with dissolve_scene_full
    "That night I read the volume to the end, with the lamp on, and the window open. At the very last page, there's a line of dialogue I don't remember, in a balloon that doesn't point to anyone."
    "It says: 'There's still room on the shelf.'"
    "I turn off the lamp. I lie awake for a long time, listening for a sound I can't name."
    stop music fadeout 3.0
    return

label persp_natsuki_ch3:
    call persp_in("natsuki")
    scene bg natsuki_bedroom
    with Dissolve(0.5)
    play music t7
    "I always draw the background girl last. It's a habit. I don't know why I do it. She's never in the plan. She's never in the script. She just turns up, at the end of the day, on a stool in the corner, and looks out."
    "I've started to think she might be me. Not a character. Just a bit of me that I couldn't fit anywhere else, so she sits in the margin, and waits."
    if n3_said_about_panel == "bread":
        "He remembered the bit with the dough. The bit nobody ever mentions. He's the first. I want to say that I don't care, that it's just a manga, that anyone can look. But my chest's going like a drum, and I'm sitting on my bed with my knees pulled up, and I can't remember the last time I felt this seen."
    elif n3_said_about_panel == "cry":
        "He said it got to him. A manga about bread. I told him he was lying and he wasn't, and now I don't know where to put my hands. My chest's going like a drum."
    else:
        "He argued with me about the first volume for ten minutes, like it mattered. Nobody argues with me like it matters. I'm sitting on my bed with my knees pulled up, and my chest's going like a drum."
    "It's really annoying. I'd like it to stop. I'd like it to never stop."
    "I take out my pencil, and I add a tiny bubble beside her, and I write in it: 'Thanks.' And then I rub it out, because it's too much. And then I draw it again, smaller."
    call persp_back
    return
