# Monika route, Chapter 7: The Piano Room

default m7_sat_beside = False
default m7_asked_who = False

label monika_ch7:
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "Saturday, and the school is nearly empty. She asked me to come in, without saying why. 'I want to show you something,' she wrote, 'and I'd rather do it when nobody's listening.'"
    "I find her at the end of the music corridor, outside a door I'd never noticed. It's smaller than the others. The paint on it is a pale, tired green, and there's a sign taped to it, in her handwriting: 'Please be quiet. Someone is thinking.'"
    show monika 1a zorder 2 at t11
    m 1a "You came. Good. I wasn't sure."
    "She's wearing the same uniform as always, but her hair is down. I've never seen it down. It changes the shape of her face, and for a second she looks about twelve, and very nervous."
    mc "What is this place?"
    m 1b "A piano room. I found it in the first week. The key's in the office, behind the register. Nobody else asks for it."
    "She opens the door. It sticks, then gives. Inside, there's a dust sheet over something large, and a window with the blind half down, so the light comes in as long yellow stripes."
    scene bg piano_room
    with dissolve_scene_full
    "She pulls the sheet off with a small flourish, and dust goes up like a startled bird. The piano underneath is old and black and very well kept. There's a pencil on the music stand, and a pile of loose pages, held down by a paperweight shaped like a green glass leaf."
    show monika 1a zorder 2 at t11
    m 1a "I come here when I can't hear myself think. Which is, lately, quite a lot."
    menu:
        "Ask her to play something.":
            mc "Would you play something? Anything you like."
            m 1b "Anything. That's a dangerous word."
            m 1a "All right. But you have to promise not to say it's good unless you mean it."
            mc "I promise."
        "Sit beside her on the bench.":
            $ m7_sat_beside = True
            $ attend("monika", 1)
            "I sit next to her. The bench is narrow, and our shoulders touch. She goes very still, the way a deer does, and then, slowly, lets herself lean the tiniest amount."
            m 1a "Oh. That's... Hello."
            mc "Hello."
            m 1b "Sorry. I'll play. I just wanted to enjoy that for a second."
        "Look through the loose pages instead.":
            mc "What's all this?"
            m 2a "Nothing. Drafts. They're not for reading yet."
            "She says it lightly, and her hand has already moved, flat, over the pages, covering them. It's a polite, firm, quick gesture. She's practised it."
            m 1a "Let me play. It's easier than explaining."

    "She plays."
    "It isn't what I expect. I expected something showy: a piece from a recital, polished and bright and exact. This isn't. It's slow, and a bit uneven, and it keeps nearly arriving somewhere and then turning aside."
    "There's a tune in it that I almost know. I keep leaning toward it the way you lean toward someone saying your name in another room."
    "Halfway through, she stops. Her hands stay on the keys."
    m 1d "That's the bit I can never get right."
    mc "It sounded right to me."
    m 1c "It's not the notes. It's that I can't remember who wrote it."
    menu:
        "Ask who wrote it.":
            mc "Who did?"
            $ m7_asked_who = True
            $ aware += 1
            m 1d "I did. In a version where I wrote it down."
            "She says it simply, and I watch her realise how it sounds. She laughs, quickly, and rubs her eyes with the heel of her hand."
            m 1b "Ignore that. It's a slip of the tongue. Sometimes the words come out in the wrong order."
            "It doesn't sound like that. It sounds like a word she's never said aloud, being carefully put back."
        "Tell her it doesn't matter who wrote it.":
            mc "Does it matter? It's good. It's yours now."
            $ attend("monika", 1)
            m 1a "...Mine."
            m 1b "That's a nice thing to be told. I'm going to remember that, whatever else I forget."
        "Ask her to play it again.":
            mc "Can you play it again? From the start?"
            m 1a "You really want to hear it twice?"
            mc "I really do."
            "She does. The second time it's nearly right, and the place where it turns aside is a little less sad."

    m 2b "You must think I'm strange."
    mc "I don't. I think you're tired."
    "It's out before I can think. She stares at me, with her hands very still, and then, slowly, her face crumples a tiny amount at the corners, like a page being smoothed over."
    m 1d "Everyone tells me I'm wonderful. It's so odd. It's the loneliest thing anyone could say."
    "She doesn't cry. She sits there with her eyes shining and her mouth tidy, and I can see her holding it, like you'd hold a full cup, with your whole attention, so as not to spill."
    call monika_family_scene
    menu:
        "Take her hand.":
            "I put my hand over hers on the keys. They're cold. She lets them stay under mine, and doesn't look, and her breathing, which had been very careful, slips."
            $ attend("monika", 2)
            $ control += 1
            m 1c "Thank you. I know I shouldn't. It's just that nobody else has ever noticed that the room is cold."
        "Say nothing, and wait with her.":
            "I don't say anything. I sit while the stripes of light move a little across the lid. After a long time she lets out a breath, and her shoulders come down by an inch."
            $ attend("monika", 1)
            m 1a "That's the best thing anyone has done for me in a very long time. Nothing. You did nothing, and it was perfect."
        "Tell her she doesn't have to hold it all.":
            mc "You don't have to hold all of it. Not with me."
            $ control += 1
            m 1c "...I know you mean that. I do."
            m 1d "But if I put it down, someone has to pick it up. And I don't know who that would be."

    scene bg corridor
    with wipeleft_scene
    "She locks up behind us. The key, small and silver on its green ribbon, goes around her neck, under her collar, where she thinks I can't see it."
    show monika 1a zorder 2 at t11
    m 1a "This is the one place that isn't on the sheet. I'd like it to stay that way. Is that all right?"
    "I nod. She smiles, and it's a real one, small and uneven, with a slight overbite I've never noticed, and I realise this is the first time I've seen her smile without arranging it first."
    m 1b "Thank you. Go home. Eat something. Sleep. I'll see you Monday, and I'll be perfectly fine."
    hide monika
    scene bg residential_day
    with dissolve_scene_full
    call nb_resident_monika
    "On the bus I hum it. I can't help it. The tune that turns aside. I get as far as the place she can't get right, and then I realise I know how it goes."
    "I don't know how I know. I try to stop, and the bus goes round a bend, and I'm humming it again."
    stop music fadeout 3.0
    return
