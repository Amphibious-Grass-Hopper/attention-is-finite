# Sayori route, Chapter 11: Festival
# This chapter ends by calling one of the ending labels in route_sayori.rpy.

default ch11_watched_all = False

label sayori_ch11:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t7
    "Festival morning. The corridor is full of paper bunting and the smell of frying, and it's so loud that it takes me a while to notice what the noise is made of."
    "It's footsteps, and laughter, and a hundred conversations at once. None of it has any words in it. If I listen for a word, it slides away, like a fish."
    call festival_crowd
    call festival_opening
    "I make it to the club room, through the crowd, and it's like walking into a held breath."
    scene bg club_festival
    with dissolve_scene_full
    show natsuki 1c zorder 2 at t21
    show yuri 1a zorder 2 at t22
    if ch10_stance == "share":
        "Natsuki and Yuri are both here. They're back, I think. Natsuki's pushing the cupcake table about two inches to the left, and complaining about it, and her sentences have their ends again. Yuri's reading aloud under her breath, and I can hear every word."
        n 4b "You're late. Not that it matters. Obviously."
        y 1u "I saved you a seat. It's near the front. If you want it."
        "It's such a small thing. I want to cry, a bit, and I don't know why."
    elif ch10_stance == "own":
        "Natsuki's here, but she's grey at the edges, like a photograph left in a window. She's laying out cupcakes in a perfect line, and doesn't look up when I say hello. Yuri's at the other end of the room, with her book closed on her knee, looking at nothing."
        n 1c "Oh. Hi."
        "It's what she says, and it's all she says. Her mouth moves a little after, as though there's more, but nothing comes."
    else:
        "Natsuki and Yuri are both here, though they're quiet, tangled up in their own thoughts. Natsuki gives me a tight little nod. Yuri's holding a cup of tea, and it's the blue one, and I try not to stare."
        n 1l "...Don't make a thing of it."
        y 2a "Of what? Oh. Yes. Sorry. I found it. It was in my bag."
    hide natsuki
    hide yuri

    show monika 1a zorder 2 at t11
    "Monika's standing on a little stage of stacked crates, with a clipboard and a roll of tape. She gives the room a smile that must be the best one she owns. It's warm and bright and the lights make her hair glow."
    m 1b "Welcome, everyone. I'm so glad you came. We've got poems, we've got cupcakes, and we've got a lot of heart."
    "She doesn't look at me. She runs the whole thing, name by name, calm and funny, and a few times I see her glance at the little crack of dark above the door, and then away again."
    hide monika

    "Natsuki reads first. It's a short poem about a cupcake that won't rise, and what it takes for somebody to say 'I tried'. It's very funny. Halfway through it stops being funny, and she doesn't seem to notice."
    "Yuri reads second. She's shaking so badly that the paper rattles, and then the first line comes out, steady and low, and everyone in the room leans in. It's about a door left open in the dark, and what comes through."
    "When she finishes, nobody claps for a full three seconds. Then it comes, all at once, loud and surprised, and she goes the colour of a tomato and hides behind her book."
    $ ch11_watched_all = True

    show sayori 1a zorder 2 at t11
    "Then it's Sayori's turn. She's wearing the pink ribbon, with her hair brushed, and the smile. She walks up to the front the way she does everything, a little too fast, and nearly trips over the crate."
    s 4a "Hi! Okay. I wrote this one last night. It's not very good, so please be nice."
    $ heavy = getattr(renpy.store, "sp_heavy", 0)
    $ light = getattr(renpy.store, "sp_light", 0)
    if heavy > light:
        call afr_poem("sayori", "Weather", "I have been the sunny one\nso long I forgot it was a job.\n\nThere are days I am all rain\nand I tidy the rain away.\n\nThere is someone who sits\non the floor with me anyway.\nHe does not count.\n\nI count for both of us,\nand it never comes out right.\n\nWhat if I stopped?\nWhat if the numbers just\nran out of paper?")
    else:
        call afr_poem("sayori", "Weather", "I have been the sunny one\nso long I forgot it was a job.\n\nThere are days I am all sky\nand days I am only small.\n\nThere is someone who stays\nwhatever the weather does.\nHe does not count.\n\nI count for both of us,\nand it never comes out right.\n\nWhat if I stopped?\nWhat if the numbers just\nran out of paper?")
    $ sw_kept = afr_word(sw, 5, "")
    $ sw_also = afr_word(sw, 0, "")
    if sw_kept:
        "She doesn't read the line I gave her. I asked her to remember [sw_kept], and I think she kept it anyway."
        if sw_also and sw_also != sw_kept:
            "I also asked her to remember [sw_also]. She didn't read that one either."
    else:
        "I don't recognise the lines. She wrote this one without me."
    show sayori 1h zorder 2 at t11
    "I look up from the paper. The whole room's gone still. I can hear a clock. I don't remember there being a clock in the room."
    s 1h "That's it. Thank you for listening."
    "There's a pause, and then the applause starts, and it's genuine, and warm, and I clap until my hands sting. Across the room I see Natsuki wipe her eye with the heel of her hand, furiously, as though it's the hand's fault."
    "When it dies down, Sayori's still standing there, looking down at me. She isn't smiling now. For the first time in a week, her face is her own."
    hide sayori

    scene bg club_festival
    with wipeleft_scene
    play music t9
    "Later, when the room's emptied, the paper lanterns are still lit and the floor's covered in confetti. Everyone else has drifted off to the field. I find Sayori sitting on a desk by the window, swinging her feet, with her ribbon in her lap."
    show sayori 1l zorder 2 at t11
    "She doesn't turn round. She's looking out at the field, where a hundred small figures are moving in the sun. The light through the window is so bright that it makes her look as though she's printed on it."
    s 1l "I counted the whole room. Just now, during Yuri's poem. Do you know what it came out as?"
    mc "What?"
    s 1d "Everyone. Every single person was getting exactly the right amount. And it didn't feel good. It felt like nobody was actually there."
    "She laughs, once, small and cracked."
    s 1h "That's the problem with fair. There's no room left for the actual people."
    "She slides off the desk and stands in front of me, close enough that I can see the faint freckle by her ear and the loose thread on the cuff of her sleeve. She looks very tired, and very brave."
    s 1g "I think I've worked it out. I think I know what I'm supposed to ask you. It's the only question left."
    s 1x "If you only had one more hour, who would you spend it on?"
    "It's the end of the loop. I can feel that, the way you feel a step in the dark. The whole room's holding itself still, waiting for what I'll say, and above it, behind it, there's something else listening."
    menu:
        "Stay with her. But keep room for the others.":
            mc "I'd spend it with you. And I'd spend the one after with Natsuki, and the one after that with Yuri, and Monika after that. I want to learn how to share."
            if control >= 6:
                "She smiles, and it's the right smile. Somehow, I know it's not for what I said."
                s 4a "That's what he'd say."
                "She's talking about someone else. She isn't talking to me."
                call ending_sayori_bad
            else:
                call ending_sayori_good
        "Give her the whole club. Just the two of you.":
            mc "You. Just you. For the whole hour. I don't want anyone else."
            $ control += 2
            call ending_sayori_bad
        "Answer her as yourself, not as [player]." if aware >= aware_true:
            call ending_sayori_true
    return
