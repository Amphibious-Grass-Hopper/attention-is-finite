# Sayori route, Chapter 3: Rainy Day Rules

default s3_reply = ""

label sayori_ch3:
    scene bg residential_day
    with dissolve_scene_full
    play music t6
    "It starts to rain before we've reached the gate, one fat drop and then a hundred, and then it's the whole sky coming down at once."
    "I've got an umbrella, which is lucky, and it's a small one, which is less lucky. We're pressed shoulder to shoulder by the time we reach the corner."
    show sayori 1a zorder 2 at t11
    "Sayori doesn't have one. She's got her bag held over her head, and her fringe has gone flat and dark with water. She looks like a wet kitten that's decided to be brave about it."
    s 1l "I forgot. It said rain, and I forgot."
    mc "Take this. I'll hold it."
    s 1b "We'll both be soaked."
    mc "Then we'll both be soaked."
    "She smiles at that, a bit crookedly, and we walk on with the umbrella tilted between us, a small dry roof for two. My left shoulder is getting wet. I don't say so."
    "After a while she stops humming. It takes me a few streets to notice, because the rain's so loud, but when I listen I realise there's nothing under it at all."
    s 1x "Do you mind if we go to mine? Mum said I could have people over. She said it this morning."
    "I hadn't known she'd said that. I'm not sure when she could have, since we've been together most of the day."
    "I hadn't known her mum was visiting, either. She doesn't live here any more. For a year Sayori has had her own front door, the house next to mine, and her mum's phone calls arrive at dinner time like a second doorbell."
    mc "Sure. If it's okay."
    s 1a "It's okay. It's raining. There's a rule about that."
    mc "There's a rule?"
    s 4a "Rainy day rules. I'll tell you when we're inside."

    scene bg sayori_house_out
    with wipeleft_scene
    "Her front garden looks smaller in the rain, the flowerbeds sagging and the little gnome by the gate holding a puddle in its hat."
    "She finds her key on the fourth try. The door opens before she can use it."
    show sayori 4r zorder 2 at t11
    "Her mum is standing in the hallway in a cardigan and a faded apron, with a mug in her hand. She has the same pointed chin as Sayori, and the same way of tilting her head. I can see where it comes from."
    $ afr_cameo("sayori_mum", "home", "neutral", "right")
    "She looks tired, though. It's a small, practical tiredness, the kind that settles in the corners of the eyes and doesn't leave. She's driven up with a suitcase and a boot full of food, which she only does when something in Sayori's voice on the phone sounds wrong."
    s 1k "Mum, this is [player]. You know [player]."
    "She smiles at me, a real one, a bit startled. She tells me she's known me since I was knee-high, and that I've grown, and that I should come in and get dry, and that there are towels on the radiator."
    "She doesn't ask why we look the way we do. She looks at Sayori for a second longer than at me, a quick, careful look, as if checking something off a list."
    "Then she says there's soup, and goes to put it on."
    $ afr_cameo_hide("sayori_mum")
    "I know that look. I think I've worn it too."

    scene bg sayori_room
    with wipeleft_scene
    play music t2
    "Sayori's room is smaller than I remember, and fuller. Posters cover half the walls, slightly crooked, as though she hung them up while jumping."
    "There are tins on the shelves, and stuffed things on the bed, and on the desk, a jar of what I think are biscuit crumbs. A shoebox on the windowsill is labelled in marker: FOR EMERGENCIES."
    mc "What's in the box?"
    show sayori 1a zorder 2 at t11
    s 1b "Emergency sweets. There's a hierarchy."
    mc "A hierarchy of emergencies?"
    s 4a "Level one is a regular bad day. Level five is, um. You'd need a second box."
    "She laughs, but it comes out a little too quickly. She busies herself with finding me a hoodie, throwing a spare pillow at my head, and pretending not to see me look at the window."
    "From here I can see my own house, right across the gap, as small and as plain as a picture in a book. My bedroom light is off."
    "I've looked at this view a hundred times and never from this side. I realise I'm trying to work out what she sees when she looks back."
    s 1x "I used to wave at you when you weren't looking. I'd do it for ages."
    mc "I never saw."
    s 1a "That's why I did it."
    "She sits on the edge of her bed, wrapped in a towel, with her feet tucked underneath her. The rain moves down the glass in long, slow tracks."

    s 1b "Okay. Rainy day rules."
    s 1a "Number one. No big decisions. Anything you decide on a rainy day gets a second look when it's sunny."
    s 1b "Number two. Biscuits count as lunch. It's not cheating, it's the rules."
    s 1x "Number three..."
    "She stops. Her fingers have found a thread on the towel, and she picks at it, twisting it round and round."
    s 1k "Number three is, you're allowed to be boring."
    mc "Boring?"
    s 1h "You don't have to be fun. You don't have to be nice, or brave, or anything. You can just be a person who's sitting there."
    "Her voice has gone quiet, and a little scratchy, like the end of a record. I get the feeling these rules weren't written for me."
    "I wait. I don't know whether to ask, or whether asking would be like pressing on a bruise."
    s 1g "Some mornings, when I wake up, my smile isn't there. Like it's gone missing. Like it's a set of keys, and I have to go and look for it."
    s 1h "I always find it. It's usually somewhere in the house. But some days I have to look for a long time, and by the time I find it, I'm already really tired."
    $ afr_alt("sayori", "home", "tired")
    "She says it so evenly. It sounds like she's reading from a note she wrote for herself, and the words have a worn-in feeling, the way a phrase does when you've said it to the ceiling a lot."
    $ afr_alt_clear("sayori")
    s 1x "I don't want you to worry. It's not like that. It's just that I thought, if I told you, then you'd know where to look. If I ever lost it for good."
    "My throat has gone tight. I want to say the right thing. I'm desperately aware that I don't know what it is."
    menu:
        "Sit with her and say nothing.":
            $ s3_reply = "sit"
            "I move closer on the bed, until our shoulders touch, and I don't say anything at all. The rain does the talking."
            $ attend("sayori", 2)
            "After a while she leans, just slightly, and her head comes to rest against my arm. She's very light. She's trembling a little."
            s 1k "...That's number four."
            mc "What is?"
            s 1a "This. Not having to say anything. It's the best one."
        "Ask what she needs right now.":
            $ s3_reply = "ask"
            mc "What do you need, right now? I'll do it."
            $ attend("sayori", 2)
            $ control += 1
            s 1g "I don't... nobody's asked me that. Not like that."
            s 1h "Could you stay for the soup? And not leave straight after?"
            mc "I can stay as long as you want."
            s 1k "Okay. That's... okay. That's good. That's very good."
        "Tell her it's going to be okay.":
            $ s3_reply = "okay"
            mc "It's going to be okay."
            s 1k "Yeah."
            s 1a "I know. That's what everyone says."
            $ afr_alt("sayori", "casual", "smilecrack")
            "She smiles, and it's perfectly shaped, and it doesn't reach anywhere. I've said what people say. I'm not sure it was what she needed."
            $ afr_alt_clear("sayori")
            $ ignored += 1
        "Ask if she's told anyone.":
            $ s3_reply = "told"
            mc "Does your mum know? Or Monika?"
            $ attend("sayori", 1)
            s 1g "Mum knows some. She watches. She does that thing with her face, you saw."
            s 1a "Monika knows a bit. She's good at knowing."
            s 1h "I haven't told anyone the keys one, though. That one's new. That one's just yours."
            "It's an odd gift to be given. I hold it carefully, like something that might spill."

    "After a minute she sits up straighter, wipes her eyes with the heel of her hand, and finds her smile on the first try. I wonder if it's the real one, and I decide it doesn't matter."
    s 4a "Okay! That's enough of that. I don't want to turn into a puddle. We have a rule about puddles."
    mc "Is that rule number five?"
    s 1b "It will be."
    "She takes the notebook from the desk, finds a pen, and writes something at the bottom of a page, a little crossly, as if arguing with it. She turns it round so I can read."
    "It says: 4. Tell [player] when the keys go missing. And underneath, in smaller handwriting: (even the small days.)"
    mc "Is that a promise?"
    s 1a "It's a rule. Rules are better. Promises break."
    "Downstairs, a pan clatters. Her mum calls up that the soup is ready, and I realise we've been sitting here long enough for the window to go grey."
    stop music fadeout 3.0

    scene bg sayori_kitchen
    with wipeleft_scene
    "The soup is tomato, with torn pieces of bread floating in it. Her mum puts three bowls on the table, then gets a fourth out, then puts it back, a little embarrassed."
    $ afr_cameo("sayori_mum", "home", "happy", "right")
    "Nobody mentions it. It's not worth mentioning."
    "Sayori eats slowly and steadily, like someone remembering how. When her mum asks her something, she answers in full sentences, and I watch her mum's shoulders come down, one inch, and then another."
    $ afr_cameo_hide("sayori_mum")
    "I stay until the rain stops, which is later than I meant to. When I leave, the garden shines, and the gnome has tipped its hat out."
    "My umbrella is still leaning in her hallway. I think about going back for it, and then I decide to leave it. It feels like a way of coming back."
    call persp_sayori_ch3
    return

label persp_sayori_ch3:
    call persp_in("sayori")
    scene bg sayori_room
    with dissolve_scene_full
    play music t2
    "He's gone. The room feels different when he leaves, the way a house does when a clock stops. Quieter, and a bit too big."
    "I've got the notebook in my lap, with the new rule written at the bottom, rubbed over a bit where I went over the letters twice."
    "Four. Tell him when the keys go missing. I wrote it so I couldn't take it back."
    "It was really easy, saying it. That's what scares me. It was so easy, and I still don't know what comes next."
    if s3_reply == "sit":
        "He didn't say anything. He sat there, and the rain did the talking, and I leaned on his arm as if I'd done it before. I haven't. I wanted to see what it would be like."
    elif s3_reply == "ask":
        "He asked what I needed, and I said soup, and I didn't know I was going to say soup. Nobody has asked me that in a way that left room for an answer."
    elif s3_reply == "okay":
        "He said it would be okay. Everyone does. I smiled at it. He looked as if he knew it was the wrong thing, and I almost made it fine for him, and then I was too tired to. That's a new feeling."
    elif s3_reply == "told":
        "He asked if I'd told anyone, and I told him the keys were only his. I don't know why that was easier than the rest. Maybe because it was small."
    "Mum knocks twice, the way she does, and puts her head round the door. She doesn't say anything about the soup, or the crying, or how I was in the hall before they came in."
    "She just says he's a good boy, and then she says, quietly, that she's glad I've got somebody. She says it like she's been worrying about that for a while."
    "I tell her I've got lots of somebodies. I don't tell her I've got room for one."
    "She leaves the door open a crack, so the hall light spills in. It's a thing she's done since I was small. I pretend not to notice, and I'm grateful for it."
    "Across the gap, his light comes on. He's home. He's standing at the window, and I think for a second he's looking at me, and I want to wave."
    "I don't. I tuck my knees up and watch him instead, the way you'd watch a lighthouse."
    "I think it'd be easy to ask for too much. I could want it all, every afternoon, every minute. And I don't know if there's enough of him to go round."
    "The thought isn't loud, or cruel. It's small and it sits behind my ribs and it wants a biscuit."
    "I reach for the emergency box on the windowsill and find that the top level is full of the good ones, the strawberry ones, and I don't remember putting them there."
    "I eat one. It's sweet. It's perfectly sweet. I let that be enough."
    "On the other side of the gap, his light flickers. Once. Then it's the same again, as if nothing had happened."
    "I count the flickers anyway. It's a habit. I make it three."
    call persp_back
    return
