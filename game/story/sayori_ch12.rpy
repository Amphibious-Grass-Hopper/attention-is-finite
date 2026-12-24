# Sayori route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_sayori.rpy.

label sayori_after(kind):
    if kind == "good":
        scene bg residential_day
        with dissolve_cg
        play music t2
        "It's the Tuesday after the festival. Or it's another Tuesday. We've stopped checking."
        "The club's fuller than it was. The missing desks are back, a bit crooked. Somebody's put a plant on the windowsill, and nobody will admit to it."
        show natsuki 1c zorder 2 at t21
        show yuri 1a zorder 2 at t22
        "Natsuki has a new manga on the shelf. It's blue. She's pretending it's the old one. Yuri has a cup of tea in each hand, and she holds one out to me without a word."
        y 2a "I made too much. I mean, it's yours if you want it."
        n 4b "She always makes too much. It's a whole thing."
        "They're arguing about the right amount of sugar, and their sentences have their ends. It's the loveliest noise I've ever heard."
        hide natsuki
        hide yuri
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
    return
