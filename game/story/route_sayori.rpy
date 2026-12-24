# Sayori - "The Smile That Won't Stay"
# Chapters 1-12 are in sayori_ch1 to sayori_ch12.rpy. This file holds the Act 3 entry point
# and the ending labels (called from sayori_ch11).

label act3_sayori:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    call sayori_ch10
    call sayori_ch11
    return

label ending_sayori_good:
    mc "I'm staying. They're staying too."
    s 1k "Both?"
    mc "Both. You'll have to share. I'll help you practise."
    scene bg residential_day
    with dissolve_cg
    play music t2
    show sayori 1a zorder 2 at t11
    "It is Tuesday again. It may often be Tuesday."
    s "Today's rule: one worry each, out loud, then snacks."
    s 1x "Mine is that you'll forget this one."
    mc "Then remind me."
    s 4a "Okay. I will. Gently. Only once."
    "Behind her the date on a shop window flickers, settles, flickers. We've stopped checking."
    call residual
    call sayori_after("good")
    call afr_end("Fragile Good")
    return

label ending_sayori_bad:
    show sayori 1l zorder 2 at t11
    s "You mean it. Just me."
    "She says it the way she says she's fine. Bright, and a little late."
    s 1g "Okay. Then I should tidy. You've been choosing all week. I can do this one."
    scene bg club_day
    with dissolve_cg
    play music t2
    show sayori 1a zorder 2 at t11
    "She doesn't smash anything. She puts Natsuki's manga back in the cupboard, spines out, the way Natsuki likes them. She rinses Yuri's cup and turns it upside down on the rack. She caps Monika's marker and sets it in the tray."
    "Each thing she puts away, she tells me why, in a small voice, as if she's explaining a joke that stopped being funny."
    s 1k "If they're here, you'll have to look at them. And if you look at them, I start counting. I'm so tired of counting."
    mc "Sayori."
    s 1h "I know. I know it isn't kind. I practised being kind and it came out as sharing, and sharing came out as less of me."
    "Her bow is perfect. She did it twice. I watched her undo the first one because it had a loop that stuck out."
    s 4a "Is anything missing?"
    "The room smells like paper and nothing else. The chair by the window is still warm. I don't know from who."
    mc "I don't think so."
    "That was the wrong answer. I can see it land. She smiles anyway, because a smile is what I stayed for, back when the sky was heavy and I offered her an umbrella and then spent the year holding it over one person."
    s 1l "I got good at this. That's the awful part. I thought if I was the only one who needed you, you'd never have to pick. You wouldn't get it wrong. I wouldn't have to watch you get it right for someone else."
    s 1x "And now there's no one to be jealous of, and I still feel it. It's just aimed at the chairs."
    "She sits in the one next to mine. She doesn't take my hand. I think she's afraid that if she does, I'll notice how cold it is and start checking, and checking was the thing that made her think she had to be looked after, and being looked after turned into being the whole afternoon."
    s 1a "Walk home with me?"
    "She asks it once. She hears herself, and she shuts her mouth on the second time."
    s 1k "Sorry. I was going to say it until you did. That's... that's the old trick. I don't want the trick. I want you to want the walk."
    "I do walk. That's the part I'll have to live with. She keeps half a step ahead, so I can't see her face, and every so often she touches the pocket where the sweets used to be. It's empty. She left them in the club, next to the capped marker, in case someone came back and was hungry."
    "No one is coming back. She knows. She left them anyway."
    call sayori_after("bad")
    call afr_end("Possessive Bad")
    return

label ending_sayori_true:
    "I don't answer through him. I answer."
    show sayori 1g zorder 2 at t11
    s "...Oh."
    s 1h "Your voice is different without him in front of it."
    s "I've been jealous of you. You can leave. You have a whole outside to leave into."
    menu:
        "I'll come back.":
            mc "I'll come back."
            s 1k "You can't promise that for all of the times."
            s 1x "You can promise it for the next one, though."
            "She writes NEXT on the board and underlines it. It's the only date there."
            call sayori_after("next")
            call afr_end("Meta: The Next One")
        "I can't promise that.":
            mc "I can't promise that."
            s 1h "Thank you for not making one up."
            s 1a "Then I'll have today properly, while you're looking."
            "She smiles. It arrives on time. She holds it until the window goes dark."
            call sayori_after("looking")
            call afr_end("Meta: While You're Looking")
        "What would you want, if I weren't watching?":
            mc "What would you want, if I weren't watching?"
            "She thinks for so long that the screen dims."
            s 1x "A morning I didn't have to be good at."
            call afr_crack("Close the game gently, okay?")
            call sayori_after("quiet")
            call afr_end("Meta: A Quiet Morning")
    return
