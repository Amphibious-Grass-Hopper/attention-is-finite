# Natsuki route, Chapter 8: The Bad Night

default n8_listened = 0
default n8_pushed = 0
default n8_said_np = False

label natsuki_ch8:
    scene bg residential_day
    with dissolve_scene_full
    play music t8
    "She isn't at school on Friday. Nobody says anything. Sayori looks at the empty desk and then away; Yuri's hand moves to her cup and stops. Monika marks something on her clipboard, very briefly, and doesn't look up."
    if nb_natsuki_adult:
        "I already told a teacher the things I was sure of. Standing here, that promise feels smaller than the empty desk."
    elif nb_natsuki_heard:
        "Kenji told me what the walls hear. I still haven't told anyone who could do more than listen, and the empty desk makes that feel like a choice."
    "I send three messages. The first says 'You okay?' The second says 'No pressure.' The third says nothing at all. It's a picture of a duck."
    "Nothing comes back. At four o'clock I go to the canal. I don't know why. I think I'm hoping I'll find her feeding the ducks."
    "She isn't there. But on the bench with the plaque, wrapped in a plastic bag, there's a battered paperback I recognise. It's Volume Two. There's a note tucked in, in red pen: 'DON'T LOOK FOR ME.'"
    "It's the kind of note you write when you want to be found."
    scene bg corridor
    with wipeleft_scene
    "I find her at the cooking room at half past six. The door's unlocked. The light's on in the kitchen, a single, yellow rectangle in the dusk, and the windows are fogged from the inside."
    scene bg cooking_room
    with wipeleft_scene
    show natsuki 1g zorder 2 at t11
    "She's sitting on the floor, with her back against the cupboards and her knees up. She's still in her school uniform. Her hair's come out of its ties. In front of her there's a cooling rack of cupcakes, every one of them perfect, and she isn't touching any."
    "She looks up when I come in. Her eyes are red. She looks at me as if I'm something she'd planned for, and has no plan for now."
    n 1g "I told you not to look."
    mc "I'm bad at following instructions."
    n 1l "...Yeah. I noticed."
    "I sit down on the floor, a little distance away, with my back against the opposite cupboards. The tiles are cold. There's a smell of warm sugar and old smoke, and underneath it a faint scorch."
    menu:
        "Offer her something to eat.":
            mc "Have you eaten today?"
            $ n8_listened += 1
            $ attend("natsuki", 1)
            n 1g "I've been baking. I don't need to..."
            mc "That's not what I asked."
            n 1l "...No. I haven't. I wasn't hungry."
            "I get up, and put the kettle on, and find two plates. I put a cupcake on each, and a mug of tea beside hers. She watches me do it. She doesn't say a word."
        "Ask what happened.":
            mc "What happened, Natsuki?"
            $ n8_pushed += 1
            n 1g "Nothing happened!"
            n 4w "Nothing! That's the point! Nothing ever happens, and everyone wants a reason!"
            "She's glaring, but her chin is wobbling. I can tell I've asked the one question she can't answer."
        "Sit with her. Say nothing.":
            $ n8_listened += 2
            $ attend("natsuki", 2)
            "I don't say anything. I stay where I am. After a while the kettle ticks, and the oven clicks, and a car goes by in the street outside. I wait, and the quiet gets thinner, and she starts to talk without being asked."

    n 1g "It's not a big deal. It's just that sometimes the house... gets loud. Not shouting. It's not like that. It's just... when he's had a day, it's like the air's different, and I can't be in it. So I come here."
    n 1l "Tonight I came here early. And then I thought, what if I just don't go back? And I didn't know where else I'd go. So I've been making cupcakes. It's pathetic."
    "She laughs, and the laugh turns into something else halfway. She presses the heel of her hand against her eyes, hard, as though she can push it back in."
    menu:
        "Say it's not pathetic. Listen.":
            mc "It's not pathetic. It's a really sensible thing to do. You found somewhere safe."
            $ n8_said_np = True
            $ n8_listened += 2
            $ attend("natsuki", 2)
            n 1g "...Safe."
            n 1l "I didn't think of it like that. I just thought it was somewhere to be."
            "She takes her hand away from her face. She looks at the cupcakes, as though seeing them for the first time."
        "Tell her it'll be fine. It's probably nothing.":
            mc "It'll be fine. He probably doesn't mean it."
            $ n8_pushed += 2
            n 1c "...Yeah. He probably doesn't."
            "It lands like a dropped plate. She says it politely, and wipes her face, and puts the shutters down. I hear them go, one by one. I've told her that what she feels is smaller than it is."
        "Tell her she can't keep doing this alone.":
            mc "I don't think you should have to deal with it alone. Is there anyone you trust? A teacher? A neighbour?"
            $ n8_listened += 1
            $ aware += 1
            n 1g "Not really."
            n 1l "...Maybe Ms. Hartley. The English one. She said once I could talk to her. I didn't. I thought she was just being nice."
            mc "Maybe she meant it."
            "She picks at the hem of her skirt. She doesn't say yes. She doesn't say no. She says, 'I'll think about it,' and I know she means it."

    "Somewhere around eight, she eats a cupcake. She does it slowly, with great care, and then another. The second one's a burnt one. She makes a face, and then she laughs, properly this time, with a bit of icing on her chin."
    n 4w "Don't look at me! I look disgusting!"
    mc "You look fine."
    n 5s "...Liar."
    "There's a sound outside. A footstep, and a door. Her whole body stiffens, and then, as the steps go by, relaxes. It's a passer-by. It's a stranger, going home."
    if n8_listened >= 4:
        "She pulls her knees in. Her head tilts, very slightly, against the cupboard. It's not a lean. It's the beginning of one. I stay exactly where I am."
        n 1l "You can go if you want. I'll be okay. I mean it."
        mc "I know you will. I'd like to stay anyway."
        "She doesn't answer. After a long while, she says, in a very small voice, 'Okay,' and I can tell it's the bravest word she's said all week."
    elif n8_pushed >= 2:
        "She tidies up, a bit too briskly. She packs the cupcakes into a tin, and washes her mug, and puts on her coat. She says she should get back. She says thanks. It's perfectly polite."
        "I want to say something, and every sentence I think of is either a lie or the wrong size."
    else:
        "She pulls herself up, finally, and starts to clear the plates. She's a little steadier. She still isn't looking at me, but she says, 'Thanks. For coming,' to the sink."

    call persp_natsuki_ch8
    scene bg cooking_room
    with dissolve_scene_full
    show natsuki 1c zorder 2 at t11
    "We lock up together. She tries the door twice, and a third time. Outside, the night is clear and very cold, with every star out."
    n 1c "I'm going to go home now. I'll... if anything. Can I message you?"
    menu:
        "Of course. Any time.":
            mc "Of course. Any hour. I mean it."
            $ attend("natsuki", 2)
            $ n8_listened += 1
            n 1l "Okay. Good. Don't make it weird."
        "Offer to walk her to the corner.":
            mc "Can I walk you to the corner?"
            $ attend("natsuki", 1)
            n 1g "...Yeah. Okay. Just the corner."
        "Say you'll talk to someone for her.":
            mc "I could talk to Ms. Hartley. If you want. Just so she knows."
            $ n8_pushed += 1
            n 4w "NO. Don't. I said I'd think about it. It's mine to do!"
            "She's right. It was a presumption. She stares at me, furious, and then her face falls, and she says, quietly, 'Sorry. I'll do it. Just give me time.'"

    scene bg residential_day
    with wipeleft_scene
    "I walk home under a sky so clear it hurts. When I get in, my phone buzzes on the table. It's a single picture of a cupcake, on a plate, with a tiny cat face, and under it two words: 'got home.'"
    "I look at it for a long time. I type back, 'Thank you for telling me.' I don't send a duck."
    stop music fadeout 3.0
    return

label persp_natsuki_ch8:
    call persp_in("natsuki")
    scene bg cooking_room
    with Dissolve(0.5)
    play music t7
    "The tiles are cold through my skirt. There's sugar on my sleeve. I can hear the oven ticking as it cools. These are the things I'm holding on to."
    "He's sitting across from me, and he isn't fixing anything. He's just there. He's holding a plate in both hands as if he's afraid to put it down."
    "I keep waiting for him to say the thing. The one people always say. 'It'll be fine.' 'Have you tried?' 'You should.' I've got my answer ready. I've had it ready for years."
    if n8_said_np:
        "He doesn't say it. He says, 'It's not pathetic.' And the answer I've been holding goes soft and runs out of my hands."
    elif n8_pushed > n8_listened:
        "He says the thing. Not the whole thing, but enough of it. He means well. I nod, and the answer I've been holding stays exactly where it is, in my hands, and I put it away again."
    else:
        "He doesn't say it. He doesn't say much of anything, and the answer I've been holding gets heavier, and then, slowly, it goes soft."
    "I don't know what to do with a person who does that. I think I'll have to keep him. I'm going to pretend that I didn't think that."
    call persp_back
    return
