# Monika route, Chapter 11: Festival
# This chapter ends by calling one of the ending labels in route_monika.rpy.

default m11_took_stage = False
default m11_marble = False
default m11_crisis = ""
default m11_mum = ""
default m11_final = ""

label monika_ch11:
    call m11_gate
    call m11_morning
    call m11_parents
    call s11_stalls
    call m11_backstage
    call m11_stage
    call m11_toast
    call m11_crisis
    call m11_persp_other
    call m11_dusk
    call m11_lantern
    call m11_rival
    call m11_last
    return

label m11_morning:
    scene bg club_festival
    with dissolve_scene_full
    play music t7
    call club_room_look(2, True)
    "The festival is loud and bright and a bit chaotic, which I think is the best sort. There are paper stars on the windows, and a queue of parents at the door, and a banner that has already come loose at one corner."
    call festival_crowd
    call festival_opening
    scene bg club_festival
    with dissolve_scene_full
    "I arrive early, as she asked. I think everyone who's coming is already here. There's a tray of biscuits that hasn't been dropped yet, a low argument with a stall of cupcakes, and, at the back of the room, someone with a small bright face and a very tight grip on her notes."
    show monika 1a zorder 2 at t11
    m 1a "Welcome, everyone. We're a few minutes late, which is exactly on time for us. ...I rehearsed that one in the mirror. Don't tell anyone."
    "She's in a white blouse and a green ribbon. She's perfect. She's so perfect that I can hear it, a faint high note, like a glass being rubbed."
    hide monika
    return

label m11_parents:
    $ afr_cameo("monika_mum", "formal", "neutral", "left")
    $ afr_cameo("monika_dad", "formal", "neutral", "right")
    "By the door, two people in very good coats are standing exactly where the queue starts, as if the queue had been arranged round them. I think I'd know them anywhere. She has her mother's height, and her father's way of being looked at."
    show monika 1a zorder 2 at t11
    $ afr_alt("monika", "formal", "smile")
    "Monika crosses the room to them, and her smile is the one I've learned to watch. It's perfect, and it's the first one she's had to hold up since she walked in."
    $ afr_alt_clear("monika")
    monika_dad "A school festival. Well. It's a decent turnout. Student clubs are an excellent line on an application, Monika, but I'd hoped for something a little more... marketable."
    m 1a "It's a literature club, Dad. It's about the writing."
    monika_mum "Darling, you look thin. Have you been eating properly? We can only stay twenty minutes. The Hendersons are expecting us at four."
    "She reaches out and straightens Monika's green ribbon, a quick, practised movement. For a second her hand stays there, at her daughter's hair. Then she looks at her watch."
    "Neither of them looks at the paper stars. Neither asks which stall is hers."
    call monika_parents_festival
    menu:
        "Introduce yourself, and say what Monika has done for the club.":
            mc "Hello. I'm [player]. I'm in the club. Monika's the reason it exists. I think you should look at the poetry wall. She wrote half of it."
            $ attend("monika", 1)
            $ afr_cameo("monika_mum", "formal", "happy", "left")
            monika_mum "...Did she?"
            "For a moment, they both look at the wall, and the wall looks back. It's the longest anyone has looked at it all day."
        "Stay out of it. Let her handle it.":
            "I stay where I am. Monika catches my eye across the room, only for a second, and then she turns her full attention back to her parents with the same flawless smile."
    "They leave at the nineteenth minute. Monika waves at the door long after it has closed. Then she turns, and her face has made itself neat again, and she's the president."
    $ afr_cameo_hide("monika_mum")
    $ afr_cameo_hide("monika_dad")
    return

label m11_stage:
    scene bg festival_stage
    with dissolve_scene_full
    if left_girls:
        call afr_left_cling("monika", "worse")
    "The readings start at two. One by one, the club stands. A short, light thing about rain and strawberries, and the audience laughs in the right places. The reader sits down, relieved, and glances at me with a tiny thumbs-up."
    "There's a poem about a cupcake that refuses to rise. It's funny, and then, in the last line, it isn't. She sits very fast, with her arms crossed, as if the applause were a weather system."
    "Another is read in a hush. It's about a window, and a person on the other side of it. She doesn't look up. When she finishes, nobody moves for a second, and then there's a soft, uncertain rush of hands."
    show monika 1a zorder 2 at t11
    m 1a "And now... our president."
    "It's said in a small voice from the front row, but whoever says it means it affectionately. Monika crosses to the front. She doesn't have her clipboard. I notice it at once: her hands are empty, and she doesn't know what to do with them."
    m 1b "I wrote something. Or tried to. I've had it in a drawer for a long time."
    if m10_door == "open":
        "She takes out a small sheet of paper. It's folded in four, and soft, with the creases gone white. She unfolds it carefully."
    elif m10_door == "locked":
        "She takes out a sheet of paper. It's crisp, and clean, and typed. I've never seen her read from anything typed."
    else:
        "She takes out a sheet of paper. It's creased and uneven, with some lines struck through in pencil."
    m 1a "It's called 'Minutes'. ...Yes. I know. I did warn you it would be an agenda."
    "She reads. The poem is short. It's a list, in the form of an agenda: apologies for absence, matters arising, any other business. Each item is a name. Beside each name is a very small, very honest sentence."
    "'Item three: Natsuki. Matters arising: she's braver than she thinks. Action: tell her.' 'Item four: Yuri. Any other business: I'd like to sit beside her, and say nothing, and not be afraid.'"
    "When she gets to the last item, she stops."
    m 1d "Item seven."
    "She looks up. She looks, I think, at me."
    if m10_door == "open":
        m 1a "Item seven: him. Matters arising: he held the door. Action: I'd like to find out what comes next."
    elif m10_door == "asked":
        m 1a "Item seven: him. Matters arising: he asked. Action: ask me again."
    elif m10_door == "locked":
        m 1a "Item seven: him. Matters arising: he trusts me. Action: I don't know what I'm going to do with that."
    else:
        m 1a "Item seven: him. Matters arising: he didn't answer. Action: I'll decide it for both of us."
    $ mw_kept = afr_word(mw, 5, "")
    $ mw_also = afr_word(mw, 0, "")
    if mw_kept:
        "Under the last item, in pencil, is a line from the page we wrote together: '[mw_kept]'."
        if mw_also and mw_also != mw_kept:
            "Higher up, in the margin, is [mw_also]. I remember choosing that one. She hasn't crossed it out either."
    "The room claps, warmly. She smiles at them. She sits, and her hand, on the chair arm, is shaking very slightly."
    if m10_poem_reply == "stage":
        "Then she stands again. The applause hasn't quite finished, and she lifts a hand, and it stops, which is how I know how far she's come in a year."
        m 1c "I'm sorry. There's another. It's a bit of an odd thing. It's not on the programme."
        "She takes a second sheet out of her blazer. It's soft with creases. She doesn't look at it. She says it, or most of it, to the back wall of the hall."
        m 1d "'I would like, just once, to be a thing that someone came home to, and didn't mean to leave.'"
        $ m11_marble = True
        "The room doesn't clap straight away. It holds still, with its hands half-raised, as if it had been handed something hot and wasn't sure where to put it down. Then someone at the back starts, and someone joins, and it takes."
    hide monika
    return

label m11_crisis:
    scene bg club_festival
    with dissolve_scene_full
    play music t8
    call club_room_look(2, True)
    "After the readings the hall loosens. People drift to the stalls, and someone puts a record on in the corner, and the whole room goes back to the comfortable noise of a place that's gone well."
    show monika 1a zorder 2 at t11
    "Monika finds me beside the poetry wall. She's carrying a cup of tea she hasn't drunk, and her smile's perfect, and I think it's the one she wears when she's not all right."
    m 1b "I wanted to say thank you. It went well. Everyone said so. I keep waiting for someone to say it didn't."
    call afr_crack("The room drew a breath. And held it.")
    "Every lantern stops. The record stops mid-note. A paper star on the window stops mid-fall, an inch from the sill. Across the hall, a tray stops, tilted, a biscuit hanging in the air above the floor."
    "I can't move. I can only look. The only thing in the room that still seems to be doing anything is her."
    m 1d "Don't be frightened. It's only a stutter. They get a bit longer at the end."
    "Then, with a soft, enormous click, as if the hall were a tape being wound back, the biscuit leaps up into Sayori's tray. The star floats back to the ceiling. The record rewinds a few seconds, and begins again exactly where it was."
    "Nobody notices. Nobody at all. Somebody laughs at something. Somebody else shouts at a cupcake. And Monika stands with her cup in both hands, and the tea in it has gone cold in the space of ten seconds."
    m 1c "You saw. Didn't you."
    mc "What was that?"
    m 1d "It's the edge of the thing I've been trying to tell you. It's forty-one. I've been through this day, or one like it, forty times. Every time it goes well, there's a small click like that, and it all goes back."
    m 1c "I used to think it was because I'd got something wrong. So I made it better. And it went back anyway. I think it's because it was beautiful. I think the clicks come when something's too good to keep."
    "She says it so lightly. She's looking at the whiteboard, not at me. I think this is a woman who has built a wonderful afternoon over and over, and watched it be taken away each time, and has never once been able to say so. I can't tell how long she's been carrying that."
    menu:
        "\"Then stop trying to make it perfect.\"":
            mc "Then don't make it perfect. Make it a bit wrong. Make it ours, not best."
            $ m11_crisis = "stopped"
            $ attend("monika", 2)
            $ aware += 1
            m 1c "...Oh. I've never tried that. I don't know how. I'm afraid that if it isn't perfect it will end."
            mc "Then let's find out."
            "She looks at the room. She puts her cup, very deliberately, on the edge of the table so that it's an inch from tipping. She leaves it there, and walks away from it, and I watch her not go back."
        "\"Tell me what to do and I'll do it.\"":
            mc "Tell me what to do. I'll do it. Let's get it right this time."
            $ m11_crisis = "let"
            $ control += 2
            m 1a "That's very sweet. It's also exactly what I was afraid you'd say."
            "She smiles at me with real fondness. Behind it there's a shutter coming down, quietly, on the part of her that hoped I'd say something else."
        "\"What happens if it doesn't go back?\"":
            mc "What if it doesn't? What if it keeps going this time?"
            $ m11_crisis = "asked"
            $ noticed += 1
            m 1d "I don't know. I've never seen the end of a day."
            m 1c "I think I'd be terrified. And I think I'd like to be."
            "For a moment, she looks about nine years old. It passes. She puts the tea down, and takes my hand, and holds it like something that might come off."
    hide monika
    stop music fadeout 2.0
    return

label m11_dusk:
    scene bg festival_stage
    with dissolve_scene_full
    play music t6
    "By dusk the hall has emptied out. The stalls are folded, and the lanterns have gone to a soft, tired gold, and somebody's swept up most of the paper stars and missed a few."
    show monika 1a zorder 2 at t11
    "Monika is on the stage, alone, putting the programmes into a neat pile. She doesn't know I'm at the side door. She's doing it very slowly, the way you do a job you don't want to finish."
    hide monika
    "Someone is standing at the very back of the hall, in the doorway."
    $ afr_cameo("monika_mum", "formal", "neutral", "left")
    "It's her mother. She's alone. She's still in the good coat, and she's holding her phone in one hand with the screen turned off, tightly, as if it might try to leave."
    "She doesn't come in. She's standing exactly where she'd have been in a recital hall, if she'd been the sort of person who stayed."
    monika_mum "I put it on silent. During the readings. I want you to know I did that."
    "Her voice carries, in the empty hall, much further than she meant. On the stage, Monika's hands stop on the pile of programmes."
    show monika 1c zorder 2 at t11
    m 1c "...Mother?"
    monika_mum "I came back. Your father's in the car. He thinks I'm in the ladies'. I've got about four minutes."
    $ afr_cameo("monika_mum", "formal", "sad", "left")
    monika_mum "I heard the second one. The poem. I was in the corridor, I didn't come in. I stood just outside the doors, and I listened to all of it, and I didn't take the call."
    monika_mum "I'd like to say I'm no good at this. I'm not. I never learned. But I stayed to the end of that one."
    "Monika doesn't move. I can see her counting. I can see her think, and discard, a hundred perfect replies."
    "I think I know which bar this is. I think I'm the only one in the hall who does."
    menu:
        "Stay where you are, and let them have it.":
            $ m11_mum = "stayed"
            $ attend("monika", 1)
            "I don't move. I make myself part of the wall. It's the hardest thing I've done all day."
            m 1c "...Thank you. For staying to the end."
            "It's very small. It's hardly anything, and a woman in a good coat puts her hand over her mouth, and then, awkwardly, as if she'd been told how and never had the chance to practise, she crosses the whole of the hall."
        "Call down, quietly. \"She's been waiting a long time.\"":
            mc "She's been waiting a very long time."
            $ m11_mum = "said"
            $ noticed += 1
            monika_mum "...I know. I know she has. I'm only just learning it."
            "She says it to me, but she's looking at the stage. Monika's looking at her. Something goes across the space between them, thin as a thread, but it's there."
        "Look away, and give them the hall.":
            $ m11_mum = "away"
            "I turn to the door, and study the notice board with enormous attention. I hear shoes on the boards, slow, and then a long silence, and then a sound I'd never have thought I'd hear in that voice."
    "Four minutes isn't long. It's longer than any of the ones I've watched go by in her house. At the end of it a horn sounds, once, outside, politely. Her mother straightens her coat, and takes Monika's face between her hands, and looks at it, properly, as if learning where the edges are."
    monika_mum "Tomorrow. I'll come tomorrow. I'll leave the car."
    "She doesn't say she means it. She says it, and goes, and her heels go quick down the long hall, and don't look back, and don't have to."
    $ afr_cameo_hide("monika_mum")
    show monika 1c zorder 2 at t11
    m 1c "That was bar sixty-one. Wasn't it."
    mc "I think it was."
    m 1b "...She stayed to the end."
    "She's crying. She's trying not to, in the way she does everything, tidily and with a hand over her mouth, and failing, a little, and not minding. I stand beside her and hand her a programme to wipe her face with, and she laughs, with her whole shoulders, and uses it."
    call afr_stolen("monika")
    hide monika
    stop music fadeout 2.0
    return

label m11_last:
    scene bg corridor_festival
    with wipeleft_scene
    play music t8
    "At dusk, when the last of the crowd has gone, she finds me by the stairs. She's holding the green ribbon, with nothing on it. She must have taken the key off."
    show monika 1a zorder 2 at t11
    m 1a "So. Where does that leave us? ...I practised that all afternoon. It still came out sounding like an agenda item."
    "The others have gone to find their own families. The corridor is quiet, and the last of the light slants across it in long amber bars."
    $ m11_peel = afr_peel("monika")
    if m11_peel:
        call afr_play("monika", m11_peel, "")
        return
    $ m11_final = ""
    while not m11_final:
        menu:
            "Partners. Nobody ticks this one alone.":
                mc "Partners. The count stops being only yours."
                $ m11_took_stage = True
                $ m11_final = "A"
            "You can have the box. Tick it.":
                mc "Tick it. You've earned the right to be wrong about me."
                $ m11_final = "B"
            "I'm not the name in the minutes." if aware >= aware_true:
                "I say it quietly, only for her: 'I'm not the name in the minutes.'"
                $ m11_final = "C"
            "{color=#777777}Close the game{/color}":
                call afr_close_try("monika")
    call afr_final("monika", m11_final)
    return
