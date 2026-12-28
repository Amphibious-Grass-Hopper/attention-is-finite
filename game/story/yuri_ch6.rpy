# Yuri route, Chapter 6: Equal Shares

default y6_agreed_to_share = False
default y6_mum_trust = 0

label yuri_ch6:
    scene bg club_day
    with dissolve_scene_full
    play music t8
    call club_room_look(2, False)
    "Friday brings a smell of poster paint and the first real nerves about the festival. Banners lie flat across three desks. Somebody's put the radio on very low, and it keeps drifting off station."
    show natsuki 1c zorder 2 at t21
    "Natsuki is at the far table, sorting coloured card into piles, and glaring at each pile as if it's personally offended her. She catches me looking, and her scowl wobbles, and she says, 'What? I'm busy,' to nobody."
    hide natsuki

    show monika 1a zorder 2 at t11
    "A hand touches my elbow, light and warm. Monika's there, with her clipboard held against her chest, and a smile as smooth as a pebble."
    m 1a "Have you got a second? I promise it's quick."
    "She steers me into the window bay, the way she did with Sayori, and I see the clipboard's turned face-down against her chest. I can't see what's written on it. I get the strong impression she'd prefer I couldn't."
    m 2a "You and Yuri have been getting along so well. It's lovely to see. She's come out of her shell so much."
    mc "She's been really kind to me."
    m 1b "I'm sure. I just wonder... have you thought about how the others see it?"
    "She says it so gently that for a second I don't understand what she's asking. Then I do. It's the way a teacher says, 'And what do you think this tells us?' when she already knows."
    m 1c "I'm not saying stop. I'd never. I'm only asking whether you'd consider spreading your time around a bit. Just for a few days. Equal shares."
    menu:
        "Agree. You'll try.":
            mc "Okay. I'll try to be fairer."
            $ y6_agreed_to_share = True
            $ attend("monika", 1)
            m 1k "Thank you. That means a lot. You always make things easier."
            "She means it. And somehow, I feel as though I've handed her something I'll want back."
        "Say Yuri needs the attention.":
            mc "I think Yuri needs it, though. She doesn't ask for much."
            $ attend("yuri", 1)
            $ control += 1
            m 2b "I know. That's exactly why I'm worried. People who don't ask are the ones who disappear first."
            "It's a kind thing to say. It sounds like a warning. I can't tell which."
        "Ask why she's keeping count.":
            mc "Why are you keeping count, Monika?"
            $ aware += 1
            $ noticed += 1
            "For half a second, her smile stops moving. It doesn't fall. It just stops, like a clock with its battery taken out."
            m 1a "I'm the president. I look after everyone. That's all."
            "She says it lightly, and a heartbeat too late."
    hide monika

    scene bg corridor
    with wipeleft_scene
    "I'm not sure how Yuri finds out. I think she just knows. She has the same careful face on, when I find her outside the library afterwards, that she wears when she's reading something unbearably sad and doesn't want it to show."
    show yuri 1u zorder 2 at t11
    y 1u "I heard you talking. Not on purpose. The window was open."
    mc "Yuri..."
    y 2a "No, it's fine. It's actually... she's right. I've been taking up a lot of your time."
    "She says it perfectly steadily. She's smiling, even. It's the smile she uses when she's decided not to be hurt."
    y 1a "I'll spend a few days in the library. That way you can... be with everyone. And I'll still be here. If you want."
    "It's the most generous, reasonable, awful thing I've ever heard. She's already turned half away, to make it easy to let her go."
    menu:
        "Tell her you don't want her to withdraw.":
            mc "Don't. Please don't. I don't want a few days in the library. I want the window seat."
            $ attend("yuri", 3)
            $ y6_agreed_to_share = False
            y 4a "Oh. I... Okay. I'm not going anywhere, then."
            "Her whole body relaxes by about an inch. It's the smallest thing, and it's like watching someone put down a bag."
        "Let her go, and say you'll come find her.":
            mc "Okay. But I'll come find you. Properly. Soon."
            $ attend("yuri", 1)
            y 1a "I'd like that. I'll leave the lamp on."
            "She goes. I stay where I am a little too long, listening to her footsteps get quieter, and quieter, and then not there."
        "Say nothing, and let her walk away.":
            $ ignored += 1
            $ control += 1
            "I let her go. I tell myself it's the fair thing. I tell myself a lot of things, and none of them are warm."

    hide yuri
    call side_visit(True)

    # A pull from Natsuki
    scene bg class_day
    with wipeleft_scene
    "When I get back to the club room, it's nearly empty. The paint's dry, and the banners are rolled. There's only Natsuki, standing at the whiteboard with her back to me, rubbing out the day's notes with the flat of her hand."
    show natsuki 1c zorder 2 at t11
    "She hears me come in, and her shoulders tighten. She doesn't turn."
    n 1c "She's the quiet one, isn't she. You always go to the quiet ones."
    mc "What do you mean?"
    n 4b "Nothing! It's nothing. Forget it. It's just... some of us are loud, and you still don't look."
    "She says it in a rush, her ears turning red, and then she's gathering her bag and her jacket, very fast, so I can't answer."
    n 1l "I made too many cupcakes. They're in the fridge. Take some. I don't care. Or don't."
    "She's gone before I can say anything. The door swings once, and settles."
    hide natsuki
    call switch_offer("natsuki")
    if switch_pending or afr_ended:
        return

    call yuri_station
    scene bg residential_day
    with wipeleft_scene
    "I walk home with a paper bag of cupcakes, each in its own little paper case, each with a tiny cat face piped on in pink icing. I put one on my windowsill that night, next to the lamp."
    "It's still there in the morning. I don't eat it. I don't quite know why."
    "I dream, or I think I dream, that the icing cat has opened its eyes. When I actually wake up, the cupcake is the same, and the lamp is still on, and my hand is on the book I was reading before I sat down."
    "I didn't mean to leave the lamp. I turn it off. The room goes thin and ordinary, and I miss the thinness of the other kind."
    stop music fadeout 3.0
    return
