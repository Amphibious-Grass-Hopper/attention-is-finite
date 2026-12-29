# Shared endings. Three of them, one at each switch you are allowed to make.
# They are not the festival ending of whoever you finished on. The scene contains
# the girls you actually moved between, plus the one the choice would have gone to.
# Each one turns the day first, so the route changes its last chapter instead of stopping.

label ending_shared_same:
    $ afr_cast = afr_path_girls(afr_shared_with)
    $ afr_cast_line = afr_names(afr_cast)
    scene bg club_day
    with dissolve_scene_full
    play music t9
    "I don't go to her. I don't stay where I am, either. The choice was going to be the rest of the week, and I put it down."
    "The club was about to become one person's afternoon. It doesn't. The bell goes, and the corridor fills, and then it empties, and we're all still in the doorway, with nowhere we've agreed to be."
    "So the story changes here. There isn't a festival at the end of this one. There is the walk home, taken once, by [afr_cast_line], and then the day is finished."
    scene bg residential_day
    with wipeleft_scene
    "We walk the long way. Nobody names it as a decision. The houses get familiar and then unfamiliar again, which is what happens when two routes use the same pavement."
    call shared_voices
    "At the corner they stop, not because anyone said to. The week does not continue past this corner. I can feel the rest of it, unplayed, and it does not pull."
    if "sayori" in afr_cast:
        show sayori 1a zorder 2 at t11
        "Sayori's trailing a finger along the wall as she walks, not really looking at anything, and she gives me a small, sleepy smile."
        s 1a "Same time isn't the same as choosing. I think I can live with same time."
        hide sayori
    if "natsuki" in afr_cast:
        show natsuki 1c zorder 2 at t11
        "Natsuki has her hands jammed in her blazer pockets and she's looking at everything except me. Her ears are pink."
        n 1c "It was just a walk, okay? Don't make it a thing. ...And don't give a speech."
        hide natsuki
    if "yuri" in afr_cast:
        show yuri 1a zorder 2 at t11
        "Yuri hugs her book a little tighter, and glances at each of us in turn, as if she's counting and doesn't want to be caught at it."
        y 1a "I thought one of us would have to be left on the step. Nobody was. I... didn't expect that."
        hide yuri
    if "monika" in afr_cast:
        show monika 1b zorder 2 at t11
        "Monika reaches for her clipboard, finds she isn't carrying it, and laughs at her own hand."
        m 1b "I had a Thursday planned. ...Well. It can stay unplanned. That's new for me."
        hide monika
    "The light goes out of the street in the ordinary way. Not a reset. Just evening."
    call afr_end("The Same Afternoon")
    return

label ending_shared_chair:
    $ afr_cast = afr_path_girls(afr_shared_with)
    $ afr_cast_line = afr_names(afr_cast)
    scene bg club_day
    with dissolve_scene_full
    play music t10
    "I was going to switch again. That's the shape this day arrived in. Then I look at the chair I left, and it is still pulled out, and maybe the leaving didn't finish just because I called it finished."
    "The route was about to change its girl. It changes its subject instead. The rest of the week is not about who I pick. It is about the fact that someone was dropped, and is still in the room when the next person arrives."
    scene bg club_day
    with dissolve
    "By the time the door opens, the club has stopped pretending this is a normal afternoon. [afr_cast_line]. One chair too many, and nobody stacks it."
    call shared_voices
    if "sayori" in afr_cast:
        show sayori 1g zorder 2 at t11
        "Sayori is sitting beside the pulled-out chair with her knees drawn up, and she tugs her sleeve over her hand before she looks at me."
        s 1g "I kept the chair out. I know that's embarrassing. I didn't know how to put it back without it meaning something."
        hide sayori
    if "natsuki" in afr_cast:
        show natsuki 4w zorder 2 at t11
        "Natsuki is in the doorway with her arms folded tight, and her voice comes out higher than she meant it to."
        n 4w "You don't get to just leave like that and then have a clean next chapter! Sit down. A-all of you. I'm not doing this in a doorway."
        hide natsuki
    if "yuri" in afr_cast:
        show yuri 1u zorder 2 at t11
        "Yuri sets a chipped cup on the table with both hands, very gently, and then can't seem to decide what to do with them."
        y 1u "I brought the cup I was going to throw out. It felt worse to throw it away than to bring it back. Sorry. That's... a weird thing to say."
        hide yuri
    if "monika" in afr_cast:
        show monika 1d zorder 2 at t11
        "Monika's smile arrives late, and slips a little at one corner. She straightens a pen that was already straight."
        m 1d "I can adjourn a meeting. I don't think I can adjourn a person. I tried. It didn't take."
        hide monika
    "Nobody walks anyone home. That's the ending. The chairs stay where they were put, and the day closes on the mess instead of on a choice."
    call afr_end("The Chair You Left")
    return

label ending_shared_room:
    $ afr_cast = afr_path_girls(afr_shared_with)
    $ afr_cast_line = afr_names(afr_cast)
    scene bg club_day
    with dissolve_scene_full
    play music t8
    "This would have been the third time I changed the story to fit one girl. I don't. I think the pull is real, and I let it be real without following it out of the room."
    "What changes is the meeting. It was supposed to end by picking someone. It doesn't end. [afr_cast_line] are all still able to stand here, and for once that is the whole of the plot."
    "There isn't a later chapter where this gets sorted. The sorted version was the one where I left. This is the unsorted one, and it is finished."
    scene bg club_day
    with dissolve
    "The sun moves off the whiteboard. Someone should lock up. Nobody does, for a long time."
    call shared_voices
    if "sayori" in afr_cast:
        show sayori 1a zorder 2 at t11
        "Sayori has her cheek propped on her hand, and she's smiling at the window rather than at any of us, drowsy and a little bit surprised."
        s 1a "I don't need it to be only me if it gets to be me at all. Is that allowed? It feels allowed, today."
        hide sayori
    if "natsuki" in afr_cast:
        show natsuki 1l zorder 2 at t11
        "Natsuki drops into a chair with a huff, then pulls her manga up in front of her face, though she isn't reading it."
        n 1l "If you tell anyone this was a nice moment, I'll... I'll say it never happened. But I'm not leaving. Okay?"
        hide natsuki
    if "yuri" in afr_cast:
        show yuri 2a zorder 2 at t11
        "Yuri looks around the room slowly, at each of us, and something in her shoulders lets go."
        y 2a "I wanted it to be true that a room can hold more than one person. Without it being a lie, I mean. I think it might be."
        hide yuri
    if "monika" in afr_cast:
        show monika 1a zorder 2 at t11
        "Monika picks up her pen, looks at it, and puts it down again with a small, surprised laugh."
        m 1a "No minutes. If I write this down I'll turn it into a decision, and it wasn't one. We just... stayed."
        hide monika
    "When the caretaker's keys finally sound in the corridor, they go together as far as the gate, and then each the way she actually lives. Nothing is reset. The club just closes, full."
    call afr_end("Still In The Room")
    return

label shared_voices:
    if "sayori" in afr_cast and "natsuki" in afr_cast:
        "Sayori starts a sentence about snacks and Natsuki finishes it, wrongly, on purpose, and neither of them corrects it."
    if "yuri" in afr_cast and "monika" in afr_cast:
        "Yuri has a book she doesn't open. Monika has a pen she doesn't use. Both of them notice, and neither of them makes it a point."
    if "sayori" in afr_cast and "yuri" in afr_cast and "natsuki" not in afr_cast:
        "Sayori sits close enough that their sleeves touch. Yuri doesn't move away, which for her is a paragraph."
    if "natsuki" in afr_cast and "monika" in afr_cast and "sayori" not in afr_cast:
        "Natsuki takes the chair Monika would have assigned her, then shifts it an inch, so it was her idea."
    if len(afr_cast) >= 3:
        "Three people make a different silence from two. It isn't awkward. It's the sound of a plan that didn't get to happen."
    return
