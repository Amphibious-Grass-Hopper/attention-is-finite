# Natsuki route, Chapter 2: Test Batch

default n2_helped_whisk = False
default n2_ate_burnt = False

label natsuki_ch2:
    scene bg corridor
    with dissolve_scene_full
    play music t7
    "The cooking room is at the far end of the ground floor, past the art studio, and it's only open on Saturdays. Natsuki has the key. I don't ask how. I suspect that if I asked, she'd say she found it."
    "She's waiting outside the door when I arrive, with a canvas bag over each shoulder and a determined expression. She looks like someone about to go into battle with a bag of flour."
    show natsuki 1c zorder 2 at t11
    n 1c "You're late. It's four minutes. I counted."
    mc "Sorry. I got lost. I didn't know the way."
    n 1l "It's... fine. It's not hard to find. I should have said. I should have made a map."
    "She says it with such stiff honesty that I almost laugh. She turns away and shoves the key in the lock, with more force than the lock needs."

    scene bg cooking_room
    with wipeleft_scene
    "The room smells of old spice and floor polish, and a faint ghost of toast. It's all steel counters and hanging pans, with a row of tall windows that let in a pale square of sunlight. It's the first time I've seen her in a space that's entirely hers."
    "She unpacks the bags in a swift, practised way, every item landing in its place. Flour, sugar, eggs, a small glass bottle of vanilla, a bag of strawberries so red they look painted."
    show natsuki 1c zorder 2 at t11
    n 1c "I'm doing a test batch. For the festival. I need to know the icing will hold up when it's warm."
    n 4b "You can watch. Don't touch anything. Especially the scales."
    "I stand where she tells me to stand. She ties her hair back, rolls up her sleeves, and does something to the oven that makes it roar. She's quick and neat and sure, and she hums under her breath. I don't think she knows she's doing it."
    menu:
        "Ask if you can help.":
            mc "Can I do something? Even if it's just stirring."
            $ n2_helped_whisk = True
            $ attend("natsuki", 2)
            n 4w "No! You'll ruin it!"
            "A pause. She looks at the bowl, and at me, and at the bowl again. I watch the argument go on behind her eyes."
            n 1l "...You can whisk. The eggs. But if you do it wrong, I'm taking it back."
            "She hands me a whisk and stands very close, watching my wrist like a hawk. I can feel her tension from here. I whisk, and she corrects me, once, softly, with two fingers on my sleeve."
        "Stay where you are. Watch.":
            mc "I'll stay out of the way. I like watching."
            $ attend("natsuki", 1)
            n 1g "...You like watching me bake."
            mc "Yeah. You're really good at it."
            n 5s "That's... I mean. Obviously. I've done it a lot."
            "She turns back to the bowl, but her shoulders are higher than they were, and a little pink creeps up the back of her neck."
        "Ask why she bakes.":
            mc "What got you into baking?"
            $ aware += 1
            n 1g "It's quiet. When you've got a recipe, there's only one right answer, and if you do it properly, it comes out. It's the one thing that always works."
            n 1l "At home I just... nothing's ever quite where I left it. This is mine. This part's mine."
            "She says it quickly, to the eggs. I don't say anything. I understand, from the way she's holding the bowl, that she hasn't planned to tell me, and that it would be a very bad idea to point that out."

    scene cg_natsuki_baking
    show natsuki 1c zorder 2 at t11
    with dissolve_cg
    "The first batch goes in at ten past eleven. She sets the timer, and stands in front of the oven, watching it, as if she can influence the rising by force of will. The light through the windows falls on the counter in long gold bars."
    call natsuki_sleeve_beat
    "For a few minutes, neither of us speaks. There's the low tick of the oven, and a bird somewhere outside. I realise I've been holding my breath."
    "I look at her, in profile. There's a smudge of flour across her cheekbone. She hasn't noticed. Her face, with nobody watching it, is soft and absorbed and not at all the face she shows the club."
    scene bg cooking_room
    with dissolve_scene_full
    show natsuki 1c zorder 2 at t11
    "The timer goes. She opens the oven, and a wave of heat and vanilla rolls out, and the tray comes out, and she looks at it, and her face falls."
    "They're brown. They're not burnt, exactly, but they're a darker colour than they ought to be, and two of them have collapsed in the middle like tiny craters."
    n 4w "No. No, no, NO. It was the oven! It runs hot! I told them it ran hot!"
    "She slams the tray on the counter. A little cloud of flour lifts and settles. She presses her lips together, hard, and I see her eyes shine, and she turns away so I can't see."
    menu:
        "Eat one of the dark ones.":
            mc "They look fine to me."
            $ n2_ate_burnt = True
            $ attend("natsuki", 2)
            n 1g "They're not fine. They're burnt. Don't."
            "I take one anyway, and bite into it. It's slightly bitter at the edge, and soft and sweet in the middle. It's honestly good. It's a different good from the others, a darker one."
            mc "It tastes like caramel. It's really good."
            n 1l "...You're only saying that."
            mc "I'm eating it, aren't I?"
            "She stares at me. Then she makes a small, helpless noise, halfway between a laugh and a sob, and wipes her eyes on the back of her hand."
        "Tell her it's okay. Try again.":
            mc "It's okay. We'll do another batch. There's plenty of time."
            $ attend("natsuki", 1)
            n 1c "...Yeah. Okay. You're right. There's time. It's only a test."
            "She says it as though trying it out. Her voice is a little rough. She picks up the tray, and slides it in the bin with great ceremony, and I can tell she's going to make it better."
        "Say it's just cupcakes.":
            mc "It's just cupcakes, Natsuki. It's not a big deal."
            $ ignored += 1
            n 1g "...Right. Just cupcakes."
            "She says it in a flat little voice, and she turns back to the counter. I realise too late that for her they were never just cupcakes. I've made it smaller than it was."

    "The second batch comes out perfect. They're pale gold and perfectly domed, and she lets them cool on the rack with enormous patience, and then does the icing with a steady, scientific hand, piping tiny cat faces onto each one."
    "There are twelve in the tray. I count them twice while she isn't looking. The second time, there are thirteen."
    "I look at the thirteenth. It's sitting at the end of the row, with a slightly smudged face, as if it was made in a hurry by someone else. I'm sure it wasn't there a minute ago."
    n 1c "What? You've gone weird. What are you looking at?"
    menu:
        "Point out the extra one.":
            mc "Natsuki. There's one too many."
            $ noticed += 1
            $ aware += 1
            n 1g "...There's twelve. I did twelve. I always do twelve."
            "She counts them, her lips moving. She stops at thirteen. She says nothing. Her hand creeps to her mouth."
            n 1l "I didn't make that one."
        "Say nothing. Eat the extra one quietly.":
            $ ignored += 1
            "I pick up the thirteenth while she's turned away, and put it in my pocket. If it's a mistake, I'd rather it was mine."
            "She doesn't see. At the end she counts them, and says, 'Twelve,' and looks relieved. I think I might have done the right thing."
        "Ask if she often miscounts.":
            mc "Do you ever lose count? When you bake?"
            $ attend("natsuki", 1)
            n 1c "Never. I count everything. It's how you know it's right."
            n 1g "...Why? Is it wrong?"

    scene bg residential_day
    with wipeleft_scene
    "I carry the box home, and I eat the extra one on the doorstep, in the dusk, with the lights coming on in the other houses. It tastes of strawberry, and something faintly salty. I think that may be flour. I think it may not."
    "On the lid of the box, in a neat, tiny, slightly angry hand, someone has written: 'THIS ONE IS FOR YOU. DON'T TELL ANYONE.'"
    "It isn't Natsuki's handwriting."
    stop music fadeout 3.0
    return
