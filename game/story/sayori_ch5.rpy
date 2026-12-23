# Sayori route, Chapter 5: The Walk Home, Again

default ch5_swings = ""

label sayori_ch5:
    scene bg residential_day
    with dissolve_scene_full
    play music t2
    "On Friday the afternoon goes by quickly, which is how I know something is wrong. When I look up from my desk, the light has already turned orange, and I can't remember the last four hours."
    "Sayori is waiting at the school gate. She's holding a bag of crisps she hasn't opened, and she's looking at the road the way you'd look at a page you've read before."
    show sayori 1a zorder 2 at t11
    s 1b "Walk home with me? The long way?"
    mc "Which long way?"
    s 4a "The one with the swings. I want to see if they're still there."
    "I haven't been to the swings in years. I'm not sure why that fact feels like something I should be embarrassed about."
    "We set off together, and for a few minutes it's nearly ordinary. She talks about nothing: a boy in her maths class with an enormous pencil case, a documentary about moths, the way the vending machine has started giving two cans for the price of one."
    "I nod and say the right things. Then, somewhere past the florist, I realise I know what she's going to say next."
    "Not in a spooky way. More like when a song comes on and your mouth already knows the next line."
    s 1b "And the funny thing is, it was the same girl both times. Isn't that weird?"
    "I'd been about to say 'same girl.' I close my mouth."
    "We pass the bus stop with the broken bench. There's a cat sitting on the wall beside it, a grey one with one white sock, and it turns its head to look at us at exactly the moment I look at it."
    "I've seen that cat before. I'm certain of it. The same grey, the same sock, the same slow blink. I try to remember where, and it slips away like a coin down a drain."
    s 1x "Do you ever feel like we've done this bit?"
    menu:
        "Say yes, honestly.":
            mc "Yeah. Right now. With the cat."
            $ noticed += 1
            $ attend("sayori", 1)
            s 1g "The grey one?"
            mc "With the white sock."
            s 1h "Oh. Oh, good. I thought it was only me. I thought I was making it up to be interesting."
            "She laughs, thin and relieved. Her fingers are tight on the strap of her bag."
        "Say it's just a cat.":
            mc "It's just a cat. Cats look at everything."
            $ ignored += 1
            s 1k "Yeah. Yeah, that's true."
            "She smiles. A little way down the road she glances back at the cat, and then quickly away, like she's been caught."
        "Ask what she remembers.":
            mc "What do you remember about it?"
            $ aware += 1
            s 1d "Not much. Mostly the colour of the sky. It was this colour. And somebody said it was Tuesday."
            mc "It's Friday."
            s 1l "Is it? Yes. Of course. I know that. I just, forget which one we're in."

    scene bg park_day
    with wipeleft_scene
    "The park is smaller than I remember, and quieter. The swings are still there, a pair of them, hanging in a row. The chains are rusted, and one seat is lower than the other."
    "There's a puddle under each swing, perfectly round. I can see the sky in both."
    show sayori 4a zorder 2 at t11
    "Sayori runs the last few steps, which she shouldn't, because the ground is wet. She skids, and I reach out, and she doesn't fall, but the crisps go everywhere."
    s 1l "That's rude. That's very rude of the ground."
    $ afr_alt("sayori", "casual", "hugknees")
    "She sits on the low swing and kicks off gently, her shoes dragging a tiny groove in the mud. I take the other one. It creaks under me with a sound I know in my teeth."
    $ afr_alt_clear("sayori")
    "We swing in silence for a while, a few feet apart, not quite in time."
    s 1x "Remember what you told me here? That you'd always push if I asked?"
    "We have had no such conversation. Not this week. Not that I know of."
    call flicker
    "The chain in my hands feels suddenly too cold. I look at her, at the swing, at the puddle under it, and I almost, almost see it: a smaller me, behind her, with both hands out."
    $ ch5_swings = ""
    menu:
        "Play along.":
            mc "Of course I remember."
            $ control += 1
            $ attend("sayori", 1)
            $ ch5_swings = "along"
            s 4a "I knew it stuck!"
            "I climb off and stand behind her, and she tips her head back to look at me upside down. I give her a push. She squeals, and for a moment she is nobody else's."
            "Now that I've said it, I can almost see the swings the way she does, big and green and slow."
        "Gently correct her.":
            mc "I don't think we had that conversation."
            $ ch5_swings = "correct"
            s 1k "No. You wouldn't have. You closed it before the end."
            s 1a "Closed your eyes, I mean. You always did that, at the top."
            "I did. I'd forgotten that I did. It's strange to have someone else keep your memories for you."
        "Ask how she knows that.":
            mc "Sayori, how do you know that?"
            $ aware += 1
            $ noticed += 1
            $ ch5_swings = "ask"
            call afr_meter_flash(0.9)
            s 1g "I remember you saying it. I remember your name going green while you thought about it."
            s 1d "That's a weird thing to remember, isn't it? A name changing colour."
            "I look at her hands on the chains. Beside them, for half a second, there's a small dark window hovering in the air, full of names and numbers. I don't read it. I don't want to."
            "Then it's gone, and the park is plain and grey again, and she's looking at me with enormous, apologetic eyes."
        "Say nothing.":
            $ ignored += 1
            $ ch5_swings = "silent"
            "I let it sit. She takes the silence and files it under yes."

    "We swing a little longer. The light is going fast now, thickening and turning copper. The park's lamps come on one by one, each a little late."
    show sayori 1x zorder 2 at t11
    s 1x "Can I tell you something that isn't funny?"
    mc "Of course."
    s 1g "I like it when you're here, and I don't like it when you're not. And I know that's not fair, and I know it isn't how it's meant to work."
    s 1h "But I started counting. Not out loud. Just, in my head. How many minutes today were mine, and how many were someone else's."
    "I don't know what to say. I know that she's telling me something true, and that I'm not sure I can carry it."
    s 1k "It's not a problem. I'm not asking you to do anything. I just wanted you to know where I keep the numbers."
    menu:
        "Tell her you'll try to be around more.":
            mc "I'll try to be around more. I mean it."
            $ attend("sayori", 2)
            $ control += 1
            s 4r "Okay. Okay! That's very kind. You don't have to, but, okay."
            "She looks as though she's been handed a lit candle, and she isn't sure where to put it down."
        "Tell her the numbers don't need to be fair.":
            mc "I don't think the numbers have to be fair. I don't think you have to keep them."
            $ attend("sayori", 1)
            $ aware += 1
            s 1g "I don't know how to not. They just keep themselves."
            s 1a "But thank you for saying it. I'll try to let them be a bit blurrier."
        "Tell her she can have all the minutes she needs.":
            mc "You can have as many as you need."
            $ control += 2
            $ attend("sayori", 2)
            s 1k "All of them?"
            mc "As many as you need."
            "Her mouth moves around the words, one at a time, tasting them. I get a hollow, falling feeling, as if I've said something whose weight I'll understand later."

    "She pushes the swing back with her toes, and the chain creaks."
    s 1g "Can I tell you why I count? It's not a nice story. It's just mine."
    mc "I want to hear it."
    s 1h "I don't remember my dad. He left the night I was born. Mum says he held me for less than a minute, and then he put his jacket on the back of a chair in the hospital room, and walked out, and didn't come back."
    s 1g "No calls. No cards. He didn't even take the jacket. Mum kept it for years. I used to look at coats on chairs when I was little. I thought maybe one of them was his."
    "She says it in her ordinary voice, the one she uses for bus times and what's for tea. It's the flatness that hurts."
    s 1h "Mum says he wasn't cruel. She says he was scared, and some people break when they're supposed to grow. She says it like she's being kind to him. I think she still loves him. I think that's the worst part."
    s 1g "And I used to think, if I was a bit brighter. A bit easier. Then the next person wouldn't go. Isn't that stupid? I was one day old."
    menu:
        "It wasn't you. It was never you.":
            mc "It wasn't you. You were one day old, Sayori. A baby can't make anyone leave."
            $ attend("sayori", 2)
            s 1g "I know. I know that. I know it in my head. It just doesn't go all the way down."
        "Say nothing. Sit with her.":
            $ attend("sayori", 2)
            "I stop my swing. I reach across the gap and put my hand over hers on the chain. She doesn't look at me. After a while she turns her palm over and holds on."
        "Tell her she doesn't have to be bright for anyone.":
            mc "You don't have to be bright for me. Or for anyone. I'd stay anyway."
            $ attend("sayori", 1)
            $ control += 1
            s 4r "...Okay. That's a big promise. I'm going to write it down somewhere."
            "She's smiling, and her eyes are bright and wet, and I can't tell whether I've helped."

    # The loop shows
    scene bg residential_day
    with wipeleft_scene
    play music t6
    "We leave the park by the same gate. The cat is on the wall, by the bus stop with the broken bench. It's the same cat, in the same position, with the same slow blink."
    "Sayori slows. So do I. We stand and look at it, shoulder to shoulder, like two people at a museum."
    s 1g "It's been there the whole time."
    mc "How long?"
    s 1h "Since before the swings. Since before this morning. I think it was there on Tuesday, and I don't think it moved."
    "The cat stands up. It stretches, front legs first, then the back. It jumps down off the wall, and as its paws touch the pavement it glitches. For a heartbeat it's two cats, overlapped, one a half-step behind the other."
    call flicker
    "Then it's one cat again, trotting off into the dusk, and the bench behind it is whole."
    "Sayori's hand has found my sleeve. She's not gripping it. She's just touching it, as if to prove I'm still there."
    s 1x "If I ask you something, will you answer honestly?"
    mc "I'll try."
    s 1d "Is this the first time we've walked home together? Today?"
    "The question lands very quietly. I think about it for a long time, and I'm honestly not sure how to answer."
    menu:
        "Say it's the first time.":
            mc "Yeah. Today. It's the first time."
            $ ignored += 1
            s 1k "Okay."
            s 1a "Okay. Good. That's what I wanted to hear."
            "She smiles. It's very kind, and very brave, and it has nothing at all behind it."
        "Say you don't know.":
            mc "I don't know. I really don't."
            $ noticed += 1
            $ attend("sayori", 1)
            s 1g "Neither do I."
            s 4r "That's so much better than someone saying they do."
            "She laughs, properly, a full-throated, unguarded sound, and a woman across the road looks round to see what's so funny."
        "Say we've done it a hundred times.":
            mc "We've done it a hundred times. Probably more."
            $ aware += 1
            s 1h "It feels like more."
            s 1x "Like I keep getting handed the same afternoon and told to enjoy it."

    scene bg sayori_house_out
    with wipeleft_scene
    "At the gate she turns and walks backwards, the way she does, one step, two, three. The gnome watches over her shoulder with its puddle of a hat."
    show sayori 1a zorder 2 at t11
    s 1b "See you tomorrow. Again."
    mc "Again?"
    s 4a "That's what we say now. It's a good joke. I made it up."
    "She goes inside. The latch clicks, and a second later, after I'm certain that I've heard it, it clicks again."
    stop music fadeout 3.0
    return
