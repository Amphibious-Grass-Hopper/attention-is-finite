# The train station: a short shared scene near the end of Act 1, and a platform scene in Yuri's route.
# Station staff are placeholders until they introduce themselves (see docs/cast.md).

label d4_station:
    scene bg station_day
    with wipeleft_scene
    play music t3
    "I'm not sure how I end up at the station. It isn't on the way home. I'd normally notice a thing like that, and I'm noticing it now, a little late, with the ticket gates already in front of me."
    $ afr_cameo("station_attendant", "uniform", "neutral", "left")
    "A woman in a navy station uniform is standing by the gate with a clipboard, and the patience of someone who has watched a great many people be slightly lost."
    station_attendant "You look like you've come for the board. Everybody stares at the board."
    "Above the gates the departures board has a row for every ten minutes. Every row says 4:12."
    menu:
        "Ask about the board.":
            mc "Why does every line say 4:12?"
            $ aware += 1
            $ afr_cameo("station_attendant", "uniform", "surprised", "left")
            station_attendant "Does it? ...Huh. It's been doing that since spring. I keep reporting it, and they keep telling me it's fine."
            "She says it so mildly that it takes me a second to feel how strange it is."
        "Say you're only passing through.":
            mc "I'm just passing through."
            $ afr_cameo("station_attendant", "uniform", "happy", "left")
            station_attendant "Everyone is. That's the whole job. I stand here while they do."
        "Don't say anything. Watch the clock.":
            "The clock over the gates says 4:12. The second hand ticks forward. I wait, and it ticks forward again, and the minute doesn't change."
            "I'm not sure I'm allowed to have noticed."
    $ afr_cameo("conductor", "uniform", "serious", "right")
    "A whistle goes somewhere beyond the platform, long and flat. A conductor in a white-gloved uniform steps out beside the empty tracks, and checks a watch he doesn't look at."
    conductor "Last call for the 4:12. Doors closing."
    station_attendant "That's the third last call this afternoon."
    $ afr_cameo("conductor", "uniform", "happy", "right")
    conductor "Mind the gap, young man."
    "He says it directly to me, kindly, as if there were a train, and a gap, and I was standing beside it."
    $ afr_cameo_hide("conductor")
    $ afr_cameo_hide("station_attendant")
    scene bg residential_day
    with wipeleft_scene
    "I take the long way home. The whistle follows me for three streets, and each time it's the same note."
    stop music fadeout 3.0
    return

label yuri_station:
    scene bg station_day
    with wipeleft_scene
    play music t8
    "Yuri texted before I'd even left the building. 'My mother's train gets in at 5:40. You don't have to come. I know it's a lot to ask. It's platform 2, if you do.' And a minute later: 'Sorry. I mean, I'd like it if you did.'"
    show yuri 1a zorder 2 at t11
    "She's already on platform 2 when I get there, hugging her bag to her chest, standing exactly on the yellow line as though she's afraid of being a centimetre out."
    y 1a "You came."
    mc "You said platform 2."
    y 2a "I did. I just didn't think... people actually do that."
    $ afr_cameo("station_attendant", "uniform", "neutral", "right")
    station_attendant "Platform 2's about six minutes late. Sorry. It's always about six minutes."
    $ afr_cameo_hide("station_attendant")
    "Yuri turns her phone over, face down, then face up again. I think she's trying to look calm, and I think she can tell I can tell."
    y 1u "She'll ask you questions. A lot of them. She's kind. She's just very, very good at questions."
    menu:
        "Tell her it'll be fine.":
            mc "It'll be fine. I'll just answer as honestly as I can."
            $ attend("yuri", 1)
            y 1a "...That's the right answer, I think. The honest one."
        "Offer to wait further away.":
            mc "I can wait over by the bench, if that's easier."
            $ attend("yuri", 1)
            y 3a "No! I mean, no. Please stay. It's... easier with someone."
        "Ask what her mother is like.":
            mc "What's she like?"
            $ attend("yuri", 1)
            y 2a "She reads three books at once and finishes none of them, and she says that's the only sensible way. She also hums when she's worried. I'll know she's worried from the platform."
            "She almost laughs, and covers her mouth, and then doesn't cover it again."
    "The sound arrives before the train does: a hum in the rails, then the long flat note of a whistle."
    $ afr_cameo("conductor", "uniform", "serious", "right")
    conductor "Stand clear of the yellow line. Stand clear."
    "The train slides in. The doors open on an empty carriage, and for a second the whole platform is very quiet. Yuri's hand finds the edge of my sleeve."
    y 3a "There. That's one. A thin place. Did you hear how everything stopped, just for a moment?"
    "I did. I don't say it. I just nod, and she lets out a breath as if I'd said it for her."
    $ afr_cameo_hide("conductor")
    $ afr_cameo("yuri_mum", "casual", "neutral", "left")
    "Then the second carriage door opens, and a woman steps off with a canvas bag of books, humming under her breath. Yuri goes soft and bright all at once, and takes two quick steps forward."
    yuri_mum "There you are."
    "She holds Yuri by both shoulders and looks at her for a long moment, checking something. Her thumb straightens a strand of hair. Then her gaze moves to me, and cools by exactly one degree."
    yuri_mum "And you are...?"
    mc "[player]. From the literature club."
    yuri_mum "Mm. Yuri's mentioned a few people from the literature club."
    "She says it politely. Behind the politeness there's a kind of closed door, the kind that's been pushed against before."
    yuri_mum "Some of them meant well. I've found that isn't quite the same thing."
    y 3a "Mum."
    "Yuri's face has gone pink to the ears. I think she's embarrassed, and I think she's also, just slightly, braced, as if she's heard this before from the other side."
    menu:
        "Say you understand why she'd be careful.":
            mc "That's fair. I'd be careful too."
            $ y6_mum_trust += 2
            $ afr_cameo("yuri_mum", "casual", "surprised", "left")
            yuri_mum "...Well. That's not what people usually say."
        "Tell her you're not going anywhere.":
            mc "I'm not going anywhere. I just wanted her to have someone waiting."
            $ y6_mum_trust += 1
            yuri_mum "That's a very large promise for a train platform."
            mc "I know. I meant it anyway."
        "Make a joke about how scary the questions are.":
            mc "Yuri warned me about the questions. I think I'm already losing."
            yuri_mum "Mm. We'll see."
            "She doesn't smile. It isn't unkind. It's just that she's keeping the real smile for later, and I haven't earned it yet."
    if y6_mum_trust >= 1:
        $ afr_cameo("yuri_mum", "casual", "happy", "left")
        "Something in her shoulders lets go, a very small amount, like a coat being unbuttoned one button."
        yuri_mum "She wouldn't have asked you to come, you know. She never asks. I raised a daughter who apologises to furniture."
        y 2a "That was one time."
        yuri_mum "It was a chair, and you said 'excuse me'."
        "Yuri laughs, a real one, before she can stop it. Her mother looks at the sound the way you'd look at the first flower of the year."
        yuri_mum "Thank you for waiting with her. I mean that."
        "She leans in and fixes Yuri's hairclip, which didn't need fixing, and Yuri leans into her hand for half a second without seeming to know she's done it."
        $ attend("yuri", 1)
    else:
        yuri_mum "Thank you for waiting with her. We should go. It's a long walk with these books."
        "She says it kindly enough. But she keeps one hand on Yuri's back the whole time, a little like a wall."
        y 1u "...I'm sorry. She's like that. She's seen people be unkind, and she doesn't forget it."
        mc "It's all right. It's the right way to be."
    "Yuri says goodbye at the barrier, and she looks back once. I don't think she means to."
    $ afr_cameo_hide("yuri_mum")
    hide yuri
    stop music fadeout 2.0
    return
