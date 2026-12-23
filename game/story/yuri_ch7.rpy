# Yuri route, Chapter 7: The Cut

default y7_went_to_house = False
default y7_reaction = ""

label yuri_ch7:
    scene bg residential_day
    with dissolve_scene_full
    play music t6
    "It's raining on Saturday, the steady grey kind that has no plans to stop. I stand at the end of a street I've never walked down, holding an umbrella with a bent spoke and a slip of paper with an address in tiny, curved handwriting."
    "She asked me in the margin of the book, three days ago. 'Would you like to come to my house? My mother doesn't live here, so it's just me. I'd make tea. You can say no. You can say it by not writing anything.'"
    "I wrote 'yes' so hard that the pencil nearly went through the page."
    scene bg yuri_house
    with wipeleft_scene
    "Her house is narrow and tidy, with a porch light that's come on early and a doormat that says nothing at all. Before I've knocked, the door opens. She must have been standing behind it."
    show yuri 1u zorder 2 at t11
    "She's wearing a loose jumper the colour of dried lavender, and her hair's been tied back, badly, in a hurry. There's a smudge of ink on her thumb. She looks like she's been up since dawn, rehearsing."
    y 1u "You came. You actually... come in. Please. Mind the step. It's not a high step. I just always trip on it."
    mc "Thanks for having me."
    y 2a "It's... I mean, thank you for coming. It's very small."
    "It's not small. It's full. There are books in every room, in neat leaning towers, on the stairs, on the sideboard, under a window seat. The whole place smells of paper and bergamot."

    scene bg yuri_bedroom
    with dissolve_scene_full
    "Her room is at the top of the stairs. She hesitates with her hand on the door, as though it might not be a good idea, and then pushes it open all at once, so she can't take it back."
    "It's neat in a way that feels deliberate. The bed is made, the desk is clear, and every book on the shelf is lined up by height. The window looks out on rain and a long grey wall. On the sill there's a single candle, unlit, in a saucer."
    show yuri 2a zorder 2 at t11
    y 2a "I don't usually have people here. I tidied. I hope that doesn't look like I tried too hard."
    mc "It looks great."
    "She goes pink. She puts the tea tray down on the desk, and the cups rattle. She sits on the very edge of the chair, with her knees together, as though she's ready to leave."
    "We drink the tea. It's the smoky kind. For a while we talk about nothing, a library fine, a teacher with a habit of whistling, a bird that nests on the gutter. It's the loveliest nothing I've ever had."
    y 1a "Can I show you something? It might be silly. I wasn't going to. But I think you'd understand it."
    $ y7_went_to_house = True
    "She takes the book from the shelf, the one with the torn corner, and opens it to a page near the back. She puts it on my knee, and then takes her hands away, as if not touching it makes it safer."
    "It's a page with nothing wrong with it. It's printed, with the usual margins. It's only that there's a line running across it, a very fine, perfectly straight line, from the left edge to the right."
    "It isn't a crease. It isn't a tear. It's a clean slit, so thin that the two halves sit back together like they were never apart. If I hadn't been looking, I'd never have seen it."
    y 3a "I found it on Monday. It wasn't there on Sunday. I've turned the pages gently since, and it doesn't get wider."
    y 1u "There's a cut running through everything here. I don't mean that as a metaphor. I used to think I did. I think I meant it all along."
    menu:
        "Run a finger across it.":
            mc "Can I touch it?"
            $ y7_reaction = "touch"
            $ aware += 1
            $ noticed += 1
            "She nods, very slightly. I trace the line with my fingertip. It's cold. It's as cold as the lamp in the library on the night the numbers flickered."
            "For a split second, the page seems to breathe in. Something on the other side of it is, very faintly, pushing back."
            y 3a "You felt it. Oh. You felt it. I wasn't sure it was something other people could."
        "Close the book gently.":
            mc "Okay. Let's put it away for now."
            $ y7_reaction = "close"
            $ attend("yuri", 1)
            "I close it as though it's asleep. She lets out a breath she's been holding for a very long time."
            y 1a "Thank you. I didn't want it to be a thing that we had to look at all the time."
        "Tell her it's just a printing fault.":
            mc "It's probably a fault in the printing. A bad blade, maybe."
            $ y7_reaction = "dismiss"
            $ ignored += 1
            $ control += 1
            y 1u "...Yes. That's what the shop would say. I thought you might."
            "She says it very evenly. She puts the book back on the shelf with great care. She doesn't look at me for a while."

    "The rain gets heavier. It drums on the roof like fingers. Yuri turns the candle in its saucer, a quarter of a turn, again and again, and watches the unlit wick."
    y 2a "Do you ever feel like the edge of everything is somewhere you can almost reach? Like a frame. And there's somebody on the other side of it, and they're nearly close enough to hear."
    y 1u "I think that's what the cut is. It's not a hole. It's the line between where we are and where they are. And it never heals. Not because it's broken, but because that's what it's for."
    "She says it so gently. She says it like someone who's made peace with a thing, and hasn't, and is trying to."
    menu:
        "Say you'd like to be on the near side with her.":
            mc "Then I'd like to be on this side with you."
            $ attend("yuri", 2)
            y 4a "That's... I hadn't thought of it as a side you could choose. I'd like that, too."
            "She looks at her hands. She's smiling, and it's the smallest and most private smile she has."
        "Ask who's on the other side.":
            mc "Who do you think is on the other side?"
            $ aware += 2
            y 3a "Someone who reads. Someone who doesn't mean any harm. Someone who's been very patient with us."
            y 1u "I think we should be kind to them. I think they might be as lonely as we are."
        "Take her hand.":
            mc "Yuri."
            $ attend("yuri", 2)
            $ control += 1
            "I put my hand over hers on the arm of the chair. She goes completely still, the way a bird does. Then her fingers turn over, slowly, and hold on."
            y 1u "Sorry. My hand's cold. It's always cold."
            mc "It's fine."

    call yuri_father_scene
    scene bg residential_day
    with wipeleft_scene
    call nb_young_f_yuri
    "I leave at dusk, in a thin, drizzly light. She stands in the porch and doesn't wave. She just watches me go to the end of the road, and when I turn the corner I look back, and she's still there, with the door open behind her and the light on."
    "At the corner, I take out the book she gave me, and open it to the last page. It's blank, apart from a line in her handwriting that wasn't there this morning: 'I've never shown anyone the cut before.'"
    "Underneath, in a different hand, round and even and very small: 'Thank you for not looking away.'"
    "I close it very gently."
    stop music fadeout 3.0
    return
