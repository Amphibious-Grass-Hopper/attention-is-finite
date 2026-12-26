# Sayori route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_sayori.rpy.

label sayori_after(kind):
    call s12_prelude(kind)
    call s12_note(kind)
    if kind == "good":
        scene bg residential_day
        with dissolve_cg
        play music t2
        "It's the Tuesday after the festival. Or it's another Tuesday. We've stopped checking."
        "The club's fuller than it was. The missing desks are back, a bit crooked. Somebody's put a plant on the windowsill, and nobody will admit to it."
        $ afr_absent = afr_pick_absent("sayori")
        $ afr_absent_name = afr_gname[afr_absent]
        if afr_absent == "natsuki":
            show yuri 1a zorder 2 at t11
            "Yuri has a cup of tea in each hand, and she holds one out to me without a word."
            y 2a "I made too much. I mean, it's yours if you want it."
            "Natsuki's chair is by the window. Her manga is on the shelf, the old one. She doesn't come in. Nobody moves the chair, and nobody says her name."
            hide yuri
        elif afr_absent == "yuri":
            show natsuki 1c zorder 2 at t11
            "Natsuki has a new manga on the shelf. It's blue. She's pretending it's the old one. She sits, and she doesn't look at the other chair."
            "Yuri's chair is by the window. Her cup is on the desk, empty. She doesn't come in. Nobody moves the chair, and nobody says her name."
            hide natsuki
        else:
            show natsuki 1c zorder 2 at t21
            show yuri 1a zorder 2 at t22
            "Natsuki has a new manga on the shelf. It's blue. She's pretending it's the old one. Yuri has a cup of tea in each hand, and she holds one out to me without a word."
            y 2a "I made too much. I mean, it's yours if you want it."
            n 4b "She always makes too much. It's a whole thing."
            "They're arguing about the right amount of sugar, and their sentences have their ends. It's the loveliest noise I've ever heard."
            hide natsuki
            hide yuri
            "Monika's chair is at the head of the table, pushed in. She doesn't come in. Nobody moves it, and nobody says her name."
        show sayori 1a zorder 2 at t11
        "Sayori comes in last. She's late, with her shoelaces undone and a bag of biscuits clutched to her chest. Her smile arrives a little behind her, the way a person's shadow does on a bright day."
        s 1a "Sorry! I woke up and it was all grey. I wasn't going to come. And then I thought, no, they'll have biscuits."
        mc "We didn't have biscuits."
        s 4a "Now you do!"
        "She's laughing, and the laugh is real, and a little cracked at the edges, and I wouldn't change it."
        "That evening she texts me a picture of a cloud, and no words. This time I know what it means. I text back a picture of my own."
        "Behind the club room door, for a moment, I think I hear a pen stop moving. It doesn't scratch out anything."
    elif kind == "bad":
        scene bg club_day
        with dissolve_cg
        "The next morning the club room is spotless, and it doesn't feel like a victory."
        "Two chairs are out. The other two are stacked, neatly, by the cupboard. On the cupboard is a bag of sweets with a note in round writing: 'If you come back. I'm not in.'"
        show sayori 1a zorder 2 at t11
        "Sayori is already there. The bow is straight. She has been sitting with her hands folded, practising a face that doesn't ask for anything."
        s 1a "Morning. I saved you the good chair."
        mc "Where is everyone?"
        "She looks at the stacked chairs. For a second I think she'll say their names. Her mouth opens. What comes out is smaller."
        s 1k "I put them where they won't have to watch me need you. I thought that was generous. It was just me being frightened of a full room."
        s 1l "You let me. That's the bit I can't tidy. You said just me, or you said the sharing thing in the voice that means you've already decided I'll take the whole hour. I can't tell those apart anymore."
        "She tries the smile. It gets halfway and she lets it drop, and the dropping is the most honest thing she's done all week."
        s 1x "I don't want to be good at this. Being good at it is how I lost them."
        "We sit. The tea is for two. She made four cups out of habit, and two of them go cold on the windowsill, and neither of us throws them away."
    elif kind == "next":
        scene bg club_day
        with dissolve_cg
        "The club room's dark. The screen is on, and the cursor blinks in an empty box."
        "On the whiteboard, in green marker, there's a single word and a line underneath it. NEXT."
        show sayori 1k zorder 2 at t11
        s 1k "I thought about what you said. About coming back."
        s 1a "I don't need it to be forever. I only need it to be the next one. Every time you come back, it's the next one. That's all right."
        "She waves at the screen, and it's a small, ordinary wave, like someone seeing a friend off at a station."
        s 4a "See you tomorrow. Or whenever you're ready. I'll keep the seat."
    elif kind == "looking":
        scene bg residential_day
        with dissolve_cg
        "It's a normal afternoon. The sun is warm on the pavement and the sky's the blue of a poster."
        show sayori 1a zorder 2 at t11
        "Sayori walks beside me, kicking a stone. She tells me about the strange dream she had, where all the numbers were birds, and flew away. She's smiling, and it's on time, and I watch every second of it."
        s 1a "I'm going to have today properly. While you're looking."
        "I don't look away. I'm not sure I could. She takes my hand halfway down the road and swings it, once, and lets go."
        "At the corner she stops, and she turns, and she looks straight out of the world."
        s 1x "Thank you for looking."
    else:
        scene bg sayori_room
        with dissolve_cg
        "It's a quiet morning. There's no alarm. The light comes through the curtains in a plain stripe on the floor."
        show sayori 1l zorder 2 at t11
        "Sayori is awake, but she hasn't got up. She's lying on her side with the duvet to her chin, watching a patch of dust go round in the sun. She isn't smiling. She doesn't have to."
        s 1l "It's all right if I stay here a bit?"
        "I sit down on the floor beside the bed, and I lean my back against it. I don't say anything. It's the best thing I know how to do."
        s 1a "Thank you. I don't have to be good at this one."
        "After a while the light moves. Neither of us does."
    call s12_week(kind)
    return

# ---------------------------------------------------------------
# A few days after the festival, before the epilogue proper.
# What the week left behind: Aiko, the neighbour, the promises, the little things kept.
# ---------------------------------------------------------------
label s12_prelude(kind):
    scene bg residential_day
    with dissolve_scene_full
    play music t2
    $ s12_kept, s12_broke = afr_promise_totals()
    "The street looks different on the first morning after. The paper stars are gone from the fence at number twelve, and in their place there's a small, sun-faded flyer for a lost cat. It's been there so long that the cat has, by now, presumably made other arrangements."
    $ afr_cameo("neighbour_elderly", "casual", "neutral", "right")
    "Mrs. Ishida's out in her front garden with a watering can and her slippers on the wrong feet. She straightens up as I pass, one hand on the small of her back, and gives me the kind of look that's spent seventy years reading faces."
    neighbour_elderly "You're the boy from across the gap. The one with the window."
    mc "Yes. Hello, Mrs. Ishida."
    neighbour_elderly "I saw her mother carry a suitcase out of that house on Sunday. Very slowly. Like a woman carrying a thing she's decided not to put down."
    if kind == "bad":
        neighbour_elderly "I saw you come home on Saturday night, too. Walking like a boy who's won something and doesn't like what it was."
        "She says it without any malice, only a sort of mild, observing sorrow. She turns back to the roses."
        neighbour_elderly "People think the loud ones are the ones who need looking after. It's always the ones who tidy. Remember that. It'll be useful to you."
    elif kind == "good":
        neighbour_elderly "And a light on across the way at three in the morning, and a pair of voices, and a good deal of quiet laughing. I don't mind. It's what windows are for."
        "She pours a thin stream of water over the nasturtiums, and smiles at them, not me."
    else:
        neighbour_elderly "There's been a good deal of noise from that house this week. The kind that stops, suddenly, when someone's listening. I don't pry. I only note."
    $ afr_cameo_hide("neighbour_elderly")
    "She goes back to her plants. I carry on up the path with the odd, giddy sense of having been read like a book by a stranger who's reached the last chapter."
    $ afr_cameo("sayori_mum", "home", "neutral", "right")
    "Aiko's car is still in the drive. She's loading the boot with a bag of laundry and a box of what looks like every biscuit tin Sayori has ever owned. She sees me and straightens, and the effort it takes her to look unconcerned is plain."
    sayori_mum "I'm only taking the old ones. She said I could. I'm going to fill them with new ones and bring them back before she's noticed."
    if kind == "good" or kind == "next":
        sayori_mum "She laughed at breakfast. Properly. With her mouth open. I'd forgotten the noise it makes. It sounds a bit like a gate."
        "She says it with her hand over her chest. Her eyes shine and she doesn't wipe them. I think she's stopped trying to pretend, around me."
        if s12_kept > s12_broke:
            sayori_mum "She told me about the promises. Not all of them. She said you kept most of yours. She said it as though it was the most ordinary thing in the world, which it ought to be, and isn't."
        elif s12_broke > s12_kept:
            sayori_mum "She told me you didn't always make it. She wasn't angry. She said you tried, and that trying was a thing she hadn't had very much of, and she'd learned to tell the difference."
        else:
            sayori_mum "She says you made a few promises and kept about half. She says that's more than anyone's done in years. She said it very seriously, and then asked if I'd brought the good biscuits."
    elif kind == "bad":
        sayori_mum "She's very quiet. She made me tea this morning and she wouldn't let me carry it. She was so polite. She hasn't been this polite since she was fourteen."
        "Her hand is shaking on the car door. It's a small movement, but it's all through her, like cold coming up through a floor."
        sayori_mum "I'm not blaming you. I need you to hear that. I'm only telling you what I see, because there's nobody else to tell."
        "I want to say something. Anything. What comes out is \"I'm sorry,\" and it's much too small, and she nods as though it were enough."
    else:
        sayori_mum "She's been out on the step each evening, looking at the sky. She says she's watching for something. She says she'll know it when she sees it."
        "Aiko puts the last tin into the boot and shuts it, and stands with her palm flat against the lid."
    $ afr_cameo_hide("sayori_mum")
    if keepsakes["sayori"]:
        $ s12_keep = keepsakes["sayori"][0]
        "Back in my room I empty my pockets onto the desk. There's [s12_keep], the bus ticket, a pen that doesn't work. I line them up, which is a thing I never used to do. I'm not sure when I started."
    "From the window, the gap between the houses is only a narrow strip of grass and a drainpipe. It has never looked narrower."
    "Her light is on. It's the middle of the day, and it's on. I stand and watch it for a while, and then I put my shoes back on and go downstairs."
    stop music fadeout 2.0
    return
