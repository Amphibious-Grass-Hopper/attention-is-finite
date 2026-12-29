# Natsuki route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_natsuki.rpy.

label natsuki_after(kind):
    call n12_prelude(kind)
    call n12_note(kind)
    if kind == "good":
        scene bg residential_day
        with dissolve_cg
        play music t2
        "On Monday, there's a gap on the shelf, at the end of the row. It's about the width of a paperback. Nobody fills it. Natsuki stands in front of it for a moment, then nods, as if confirming something, and goes to her desk."
        show natsuki 1c zorder 2 at t11
        "She's quieter, today. Not sad, I think. Just quieter, like a house after a party. She keeps looking at the clock. At lunch, she stands up very suddenly, and picks up her bag, and says, in a rush, 'I'm going to see Ms. Hartley. About the thing. Don't come. I'm just telling you.'"
        mc "Okay. I'll be here."
        n 1l "...I know you will."
        "She goes. I sit, and I don't count anything. She comes back forty minutes later with red eyes, and a leaflet she shoves into her bag, and a small, shaky, astonished smile."
        n 5s "She didn't say it was nothing. She said it wasn't. And that I... that it was right to say it. I don't know what happens next. She said we'd work it out. We. Whatever that means."
        "I don't think it's a happy ending. Maybe it's something sturdier. She sits down. She takes out a tin. She puts a cupcake on my desk, with a tiny face, and says, 'It's not an apology. It's just... it's for being here.'"
        "I eat it. It's strawberry in the middle."
        $ afr_absent = afr_pick_absent("natsuki")
        $ afr_absent_name = afr_gname[afr_absent]
        "On the way out I pass the club room. [afr_absent_name]'s chair is still out from Friday. She isn't in it. Nobody has moved it."
    elif kind == "bad":
        scene bg club_day
        with dissolve_cg
        "Monday, and the shelf is still perfect. I think that's the problem."
        show natsuki 1c zorder 2 at t11
        "She has remade the cupcake. The old one would have been fine. I think she redid it because fine isn't held in place."
        n 1c "Don't say it's too much. I already know. I did it again anyway."
        mc "You could take the labels off."
        "She doesn't look up. Her thumb keeps worrying the edge of the lid."
        n 1l "If I take them off, things move. Things that move... leave. You'd leave. I worked that out ages ago."
        "She sits. She doesn't eat. There are three other cupcakes in the tin, iced and cooling, and no one to give them to. She made them before she remembered."
        n 5s "I was going to walk them down the corridor. I got as far as the door. Then I thought, if they take one, they'll take the chair, and I only just got the chair to stay."
        "She pushes the tin toward me, then pulls it back an inch, then hates herself for the inch."
        n 1g "Eat yours. Leave the rest. I'll throw them out when you're not looking, so it doesn't count as wasting them on nobody."
        "I eat mine. It's strawberry. I think it tastes like an apology she won't let herself call an apology. Maybe she learned that needing people was how she got crowded out, and decided the cure was a room with one name in it. I can't tell."
    elif kind == "shelf":
        scene bg club_day
        with dissolve_cg
        "The club room, after school. The light's gold. The shelf by the window has a few more books on it than it did last week, and a small blue tin in the middle, and a handwritten label: 'SHARED.'"
        show natsuki 1a zorder 2 at t11
        "Natsuki's at the window, with her chin on her arms, looking out. She's kept the shelf. She's kept it nice. She's kept it hers. But there's a gap on the left, the width of a hand, and I notice she hasn't labelled it."
        n 1c "I left that for the next thing. I'm not saying it's for you. It's just there."
        "I put my bag on the floor beneath it. She doesn't say anything. But she pulls the chair out beside her with her foot, the way she did on the first day, and doesn't look round."
    elif kind == "labelled":
        scene black
        with dissolve_cg
        "There's a small, tidy label in the corner of the screen, a flat white rectangle with a single word on it. It's my name. It sits there, neat and calm, like a tag on a jar."
        "Someone has come up beside me in the dark. I didn't hear her arrive."
        show natsuki 1a zorder 2 at t11
        "Natsuki looks at it with a quiet, satisfied smile, the smile of someone finishing a long puzzle. She hasn't blinked. She's been very careful with the edges."
        n 1a "There. Now you can't get lost."
        "The quit button's a faint grey, set into the frame. I look at it, and I don't press it. I'm not sure I'm allowed. I'm not sure I want to."
        n 1l "I'll look after you. I'm good at this. It's the one thing I'm good at."
    else:
        scene bg club_day
        with dissolve_cg
        "Saturday. The cooking room. The oven's warm, and there are two aprons on the hook, one pink with a frill, one blue with a stain that won't come out."
        show natsuki 1a zorder 2 at t11
        "Natsuki's holding a spoon like a conductor's baton. She's explaining the right way to fold a batter, with total authority, and I'm doing it wrong on purpose, because I like the way she corrects me."
        n 4b "No! Not like that! You're knocking all the air out! Honestly. You're hopeless."
        mc "Show me again."
        n 1l "...Fine. But you've got to listen this time."
        "She's pink to the ears, and she's looking very hard at the bowl."
        "She stands behind me, and puts her hand over mine on the spatula, and shows me. The batter folds in a long slow ribbon. We both watch it settle."
        "There's no panel in the corner. No numbers. Just two of us, and the warm room, and a tray of tiny cat faces, waiting to be made."
    call n12_week(kind)
    return

# ---------------------------------------------------------------
# A few days after the festival, before the epilogue proper.
# ---------------------------------------------------------------
label n12_prelude(kind):
    scene bg city_street_day
    with dissolve_scene_full
    play music t2
    $ n12_kept, n12_broke = afr_promise_totals()
    "On Monday the bunting's gone from the school gate, and there are still tiny bits of confetti in the cracks of the pavement, like the last stubborn evidence of a party."
    $ afr_cameo("neighbour_young_m", "casual", "neutral", "right")
    "Kenji's waiting at the bus stop with his flask and his bicycle, as if it were the most natural place in the world. He raises a hand when he sees me, and then lets it fall, awkwardly, as though he wasn't sure he was allowed."
    neighbour_young_m "I'm not asking for details. It's not my place. I just wanted to say, the green door was open this morning. Wide open. First time I've seen that."
    if kind == "bad":
        neighbour_young_m "And then it was shut again by nine. I don't know what that means. I thought you should know I noticed."
        "He says it kindly, and it's worse than if he'd shouted. I thank him. It comes out as a croak."
    elif n11_opened_door:
        neighbour_young_m "There was a car on Friday. A woman in a grey coat, with a folder. She was there an hour. It's the first time anyone official has come in through that gate and come out again looking like they meant it."
        "He grins, quick and a bit shy, and looks away at the road."
    else:
        neighbour_young_m "It was quiet, mostly. A kind of quiet I don't like. I'll keep listening. I wanted you to know I'm still doing it."
    $ afr_cameo_hide("neighbour_young_m")
    "On the bus, nobody speaks. A woman opposite me is carrying a sponge cake in a clear plastic box, on her knees, with both hands. I watch it all the way to the school gate."
    if n10_staff == "told" or n11_opened_door:
        "In the corridor, outside the room with the long frosted window, Natsuki's sitting on the bench with a paper cup, being very still. She sees me and her whole face goes through three expressions in a second, and ends up somewhere flat and fierce and shy."
        show natsuki 1c zorder 2 at t11
        n 1c "It's Monday. I've got the... I've got the kettle thing. At ten past nine. I'm early. Don't say anything."
        if n12_kept > n12_broke:
            n 5s "You did what you said. About the cupcakes, and the walks, and... all of it. I didn't write it on the card. I didn't have to. I just remembered."
        elif n12_broke > n12_kept:
            n 1g "You didn't always show up. I know. I counted. But you showed up on the day it mattered, and I stopped counting after that. I think that's allowed."
        else:
            n 1g "You didn't do everything. You did enough. I used to think those were the same thing."
        "The door opens. A quiet woman with a cardigan and reading glasses says her name, not loudly. Natsuki stands, and puts the paper cup in the bin, and straightens her blazer."
        n 1l "Wait here. Don't go. Or go, and come back. Just... be around."
        mc "I'll be around."
        "She goes in. The door closes without a sound. I sit on the bench and listen to nothing, for fifty minutes, and it's the best listening I've ever done."
        hide natsuki
    elif kind == "bad":
        "The corridor's quiet. Natsuki isn't at her usual place. There's a cupcake on my desk when I get to class, in a napkin, with a very small, perfect face piped on it. There's no note."
    else:
        "The corridor's quiet, and Natsuki's already gone in, and I haven't the courage to go after her. I sit on the bench instead, and take out the napkin from my pocket, and unfold it, and put it back."
    if keepsakes["natsuki"]:
        $ n12_keep = keepsakes["natsuki"][0]
        "I turn [n12_keep] over in my pocket. It's a small, stubborn weight, and I find I'm holding it the way you'd hold a hand."
    stop music fadeout 2.0
    return
