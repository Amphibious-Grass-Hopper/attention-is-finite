# Natsuki route, Chapter 5: The Crowded Shelf

default n5_helped_count = False
default n5_moved_things = False

label natsuki_ch5:
    scene bg club_day
    with dissolve_scene_full
    play music t7
    call club_room_look(2, False)
    "It's the shelf I notice first. I've been in this room a hundred times, and I've never seen it looking like that. It's been filled."
    "Natsuki's manga are still there, on the left, in their rows of pinks and blues. But the right half has been taken over. There's a jar of sweets, with a handwritten label. A small tin of tea. A stack of folders, squared up and labelled. A bright plastic hairclip, shaped like a bow."
    "They're not hers. Every one of them belongs to someone else. They've crept in a bit at a time, as people do, and nobody's said anything, and now there's no gap left."
    show natsuki 1c zorder 2 at t11
    "She's standing in front of it with her arms folded. She's not saying anything. She's looking at the space where her spare gap used to be, and her face is very still."
    n 1c "Somebody moved my stuff."
    mc "Maybe it just built up."
    n 4w "It didn't BUILD UP! Things don't just build up! Things get put! Someone put them there!"
    "She picks up the jar of sweets, and puts it down again. Then the tin of tea. She sets them each an inch to the right, and looks at the result, and moves them back."
    n 1l "I left a space. At the end. I always leave one. And now it's gone, and I don't even know who... it's stupid. It's only a shelf."
    menu:
        "Help her move things.":
            mc "Let's sort it out. I'll hold, you decide."
            $ n5_moved_things = True
            $ attend("natsuki", 2)
            n 1g "...You'd do that?"
            "She doesn't say thank you. She hands me the jar, and then the tin, one at a time, and tells me where to put them. We reorganise the whole right-hand side. It takes half an hour. She doesn't speak, except to give orders. I think it might be the nicest half-hour I've spent."
        "Tell her it's only a shelf.":
            mc "It's only a shelf. They'll move it all next week."
            $ ignored += 1
            n 1g "...Yeah. It's just a shelf."
            "She says it flatly. She turns away, and picks up her bag, and I see her glance back at it, once, with a look I wish I hadn't earned."
        "Ask why she always leaves a space.":
            mc "Why do you always leave a gap?"
            $ aware += 1
            $ attend("natsuki", 1)
            n 1g "It's... a thing I do. So there's room. For when somebody comes. If there's no room, then they don't."
            n 1l "That's dumb. Forget I said it."

    "She's counting. I've noticed it before, but not like this. Under her breath, with a finger touching each book as it goes by, she's running along the rows. 'Forty-one. Forty-two...'"
    mc "What are you counting?"
    n 1c "Nothing. Just... checking."
    "She stops at the end. She frowns. She starts again."
    n 1g "Forty-two. There were forty-three. There were forty-three on Friday."
    "She's not looking at me. She's looking at the right-hand side of the shelf, where the new things are. She's pale, and her hand, resting on the shelf, is shaking very slightly."
    call afr_meter_flash(1.1)
    show natsuki 1g zorder 2 at t11
    "I see it. For a second, it's laid over the shelf like a transparent sheet: four rows of numbers, in a flat grey font, flickering at the corners. One of them is moving. It goes down by one as I watch."
    "On the shelf, in the middle of the left-hand row, there's a gap that wasn't there before. It's exactly the width of a paperback."
    n 4w "Stop it. Stop it. It's not funny, it's not... stop!"
    "She isn't shouting at me. She's shouting at the room. I can hear it in her voice, thin and furious, and so frightened it's almost brave."
    menu:
        "Hold her hand.":
            mc "Natsuki. Look at me."
            $ attend("natsuki", 2)
            $ n5_helped_count = True
            n 1g "No. Don't. I'm fine. I'm just..."
            "I put my hand over hers, on the shelf. She goes absolutely still. I feel her pulse, quick and light, under my thumb. Slowly, her fingers curl round mine, and hold on."
            n 1l "Don't tell anyone I did that."
        "Count with her.":
            mc "Okay. Let's count again. Together."
            $ n5_helped_count = True
            $ attend("natsuki", 2)
            $ aware += 1
            "We go along the shelf, spine by spine. 'Forty,' I say, and she says 'forty-one,' and we get to forty-two. The gap's still there. But there's less of it, somehow, with two of us looking."
            n 1c "It's still wrong. But... it's wrong in a way I can count."
        "Say nothing. Let the flash pass.":
            $ ignored += 1
            "I stand beside her, and say nothing, and watch the numbers fade, one row at a time. It's the coward's way, and it's very quiet. I feel her look at me, and I don't meet her eyes."

    "Behind us, the door opens. Sayori's voice, bright and breathless: 'Is everyone okay? It's gone so cold in here!' And Monika's, just behind: 'Did something happen?'"
    "Natsuki steps away from the shelf, and straightens her sleeves, and puts on her scowl as if she's pulling on a coat. By the time they've come in, she's the Natsuki everyone knows."
    show natsuki 1c zorder 2 at t11
    n 1c "Nothing. We were organising. Stop standing in the doorway."
    "She flashes me one look as she turns. It isn't a thank-you, exactly. It's closer to a warning, or a plea, or both. It says: don't say anything. It says: please remember."
    "I nod, very slightly. She looks away. The shelf's behind her, and the gap in the left-hand row, and none of the others see it. Only the two of us."

    scene bg residential_day
    with wipeleft_scene
    show natsuki 1c zorder 2 at t11
    "She walks as far as the gate with me and then pretends she was going that way anyway."
    if n5_helped_count and n5_moved_things:
        n 1l "You didn't laugh. And you moved the jar. That's two things. Don't collect them."
        mc "I wasn't going to."
        n 5s "...Good. People who collect things start charging."
    elif n5_helped_count:
        n 1g "If you tell anyone about the hand, I'll deny the hand. I'll deny the shelf. I'll deny the whole afternoon."
        mc "There's nothing to tell."
        "She looks at me like she's checking the size of the lie, and then she decides it's the right size."
    elif n5_moved_things:
        n 1c "The gap's still there. I checked before we left. Don't make it a speech."
        mc "I won't."
        n 1l "Okay. Then... thanks. For the holding. Shut up."
    else:
        n 1c "You can go. I'm fine. Shelves don't actually matter."
        "She says it to the pavement. Her bag is on the wrong shoulder. She doesn't fix it until she's sure I'm not going to."
    "At the corner she stops. She doesn't wave. She lifts the bag strap with one finger, which is as close as she gets."
    hide natsuki

    stop music fadeout 3.0
    return
