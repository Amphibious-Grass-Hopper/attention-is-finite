# Natsuki route, Chapter 9: What Went Missing

default n9_confronted = False
default n9_helped_search = False

label natsuki_ch9:
    scene bg club_day
    with dissolve_scene_full
    play music t7
    call club_room_look(2, False)
    "The week before the festival, things start leaving the shelf. It's never anything big. A bookmark. A tin. A volume with a taped corner, or a face drawn on a sticky note and left on the wood. They don't fall. They don't get borrowed. They're simply not there, and nobody remembers them being there."
    show natsuki 1c zorder 2 at t11
    "She comes in at lunchtime, and the first thing she does is count. She doesn't even take her coat off. She goes down the row with a finger, whispering the numbers, and I see her shoulders go stiffer at every step."
    n 1g "Thirty-nine."
    mc "Natsuki..."
    n 1c "It was forty-two on Monday."
    "She doesn't shout. That's what scares me. Her voice is very even, the voice of someone who's decided not to have a reaction until she's sure it's allowed."
    n 1c "It's fine. They're probably in my locker. I probably put them away. I'm always doing things like that."
    "She isn't looking at the shelf. She's looking at the whiteboard, very hard, as though it might contain an instruction."
    menu:
        "Tell her you noticed too.":
            mc "I noticed too. They're going. I don't think you're misplacing them."
            $ n9_confronted = True
            $ noticed += 1
            $ aware += 1
            $ attend("natsuki", 1)
            n 1g "...Don't. Don't say that. If you say that, then it's real."
            mc "It is real."
            "She turns to look at me. For a second I see the terror under the scowl, naked and young. Then she covers it, and nods, once."
        "Offer to help her search.":
            mc "Let's look for them. Lockers, bags, the cooking room. I'll help."
            $ n9_helped_search = True
            $ attend("natsuki", 2)
            n 1l "You don't have to."
            mc "I know. Come on."
            "We search for an hour. We open every locker she's got a key to. We turn out the bottom of her bag, and the art cupboard, and the lost property box. We find a single pink hairband, which she says isn't hers, and a lot of dust."
        "Tell her they'll turn up.":
            mc "They'll turn up. Things usually do."
            $ ignored += 1
            n 1c "...Yeah. Sure. They will."
            "She says it brightly. She picks up her bag, and goes to the window, and stands with her back to me, counting something I can't see."

    "At the end of the afternoon, the shelf's down to thirty-six. She's stopped counting out loud. She sits at her desk, very quietly, and takes out her notebook, and begins to write. Her pencil moves quickly, and then stops, and then moves again."
    "I look over her shoulder. I shouldn't. She's writing a list. It's in tiny, careful capitals, and it says, at the top, THINGS I STILL HAVE."
    "Under it: 'The tin. The cat pen. The blue one with the torn corner. The pink one. The one with the bread.' And then, at the bottom, in a different pen, written very small: 'Him?'"
    "There's a question mark. It's been gone over three times."
    menu:
        "Say nothing. Let her keep it private.":
            $ attend("natsuki", 1)
            "I step back, and look at the window, and give her the privacy she'd never ask for. I don't think she knows I saw."
        "Take her hand under the desk.":
            $ attend("natsuki", 3)
            $ control += 1
            "I slide my hand across the desk, below the line of vision, and put it over hers. She flinches, and looks at me. Her eyes are very bright."
            n 1l "Idiot. People can see."
            "She doesn't move her hand."
        "Quietly add yourself to the list.":
            $ attend("natsuki", 2)
            $ aware += 1
            "I take the pen from her fingers, gently, and I write, next to 'Him?', in my own handwriting: 'Yes.' She stares at the page for a very long time."
            n 1g "You can't just... you can't write on someone else's list."
            "She doesn't rub it out."

    call afr_meter_flash(0.9)
    "For a second I see it, over the shelf: four grey rows of numbers, and a fifth that's smaller, in the corner, going up by one, and down by one, in a loop. It isn't counting books. It's counting something else."

    call persp_monika_natsuki9

    scene bg corridor
    with dissolve_scene_full
    "I walk home alone, in the last of the light, and I pass the green door at the end of the canal street. There's a light on in the upstairs window. For a moment I think I see her, in the glass, with her hand pressed flat against the pane."
    "Then it's only a curtain, moving in the draught."
    "My phone buzzes. It's a picture of the shelf, taken from her bed, with the camera held at a strange angle. It's down to thirty-three. Under it she's typed: 'Don't tell me it's fine.'"
    "I don't. I type, 'It isn't. I'm still here.' The three dots appear, disappear, appear. Then: 'ok.'"
    stop music fadeout 3.0
    return

label persp_monika_natsuki9:
    call persp_in("monika")
    scene bg club_day
    with Dissolve(0.5)
    play music t9
    "I watched her count the shelf. She counted it the way you'd count a heartbeat. I know that counting. I know the exact tone."
    "It's me. It's my fault. Not the way she thinks. I can see the place where the loop thins, and I can see what it takes from the edges first. It always takes from the edges first."
    "The quiet ones, the late ones, the ones who've left a space. It's not cruel. It's just where the weight is lightest."
    "I could put the things back. I've done it before. I know where each of them goes. I stand in front of that shelf in the empty club room, with a jar in each hand, and I realise I'm not sure it would be kind."
    "If I put them back, she'll count again. She'll count the same loop for the same three weeks. I could give her the shelf, and take away the one thing that's actually changed."
    if n9_confronted:
        "He told her he'd noticed too. I watched the moment it became real for her. I couldn't take it back, and I couldn't make it smaller."
    elif n9_helped_search:
        "He offered to help her look. It was kind, and it was exactly the wrong thing, because there's nothing to find."
    else:
        "He stood there while she counted, and he didn't say a word. I don't know if that was kindness or if he just didn't know what to say."
    "I put the jar down, and I leave. It's a kind of mercy, I tell myself. I'm becoming good at telling myself things."
    call persp_back
    return
