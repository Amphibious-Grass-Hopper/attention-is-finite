# Yuri route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_yuri.rpy.

label yuri_after(kind):
    call y12_prelude(kind)
    call y12_note(kind)
    if kind == "together":
        scene bg residential_day
        with dissolve_cg
        play music t2
        "On Monday, the library smells of dust and cut grass, because someone's left a window open. Yuri's in her usual seat, with a book she isn't reading."
        "The corner's still there. It's a faint pale line, easy to miss, like the seam of a well-made coat. Neither of us mentions it. But when I sit beside her, she moves her chair half an inch, so our shoulders are nearly touching, and I think that's her answer."
        $ afr_absent = afr_pick_absent("yuri")
        $ afr_absent_name = afr_gname[afr_absent]
        if afr_absent == "natsuki":
            show sayori 1a zorder 2 at t11
            "The door swings open and Sayori comes in sideways, a thermos hugged to her chest and one sock slipping down, and she grins at the room like she's been practising it in the corridor."
            s 4a "I brought tea. I think it's the smoky one."
            "Natsuki's chair is by the door. She doesn't come in. Nobody moves it, and nobody says her name."
            "Yuri looks at Sayori, and then at me, and her whole face changes. I've seen her smile in a hundred ways. This is the first I'd call easy."
            hide sayori
        elif afr_absent == "sayori":
            show natsuki 1c zorder 2 at t11
            "Natsuki shoulders the door open with a plate of cupcakes in both hands, and puts it down on the table without looking at anyone. A flush is creeping up her neck."
            n 4b "Don't make it weird. I just made too many."
            "Sayori's chair is by the window. She doesn't come in. Nobody moves it, and nobody says her name."
            "Yuri looks at Natsuki, and then at me, and her whole face changes. I've seen her smile in a hundred ways. This is the first I'd call easy."
            hide natsuki
        else:
            show natsuki 1c zorder 2 at t21
            show sayori 1a zorder 2 at t22
            "The door opens, and Natsuki barges in with a plate of cupcakes, followed by Sayori, who's carrying a thermos and trying to look as if she's not carrying it for Yuri."
            n 4b "Don't make it weird. I just made too many."
            s 4a "We brought tea. The smoky one, we think. Natsuki said it smells like a bonfire."
            "Yuri looks at them, and then at me, and her whole face changes. I've seen her smile in a hundred ways. This is the first I'd call easy."
            hide natsuki
            hide sayori
            "Monika's chair is by the lamp. She doesn't come in. Nobody moves it, and nobody says her name."
        "That night, in the margin of the book, I find a line in her tiny hand: 'I left the last page blank. I'm going to start filling it in tomorrow. Would you like to help?'"
        "I write 'yes'. The pencil doesn't go through the page this time. It just rests there, and the word looks right."
    elif kind == "dark":
        scene bg library
        with dissolve_cg
        "The next day the lamp is on again. She has saved the seat. She has also saved the three seats she hopes I won't use, by putting books on them, gently, as if the books were sleeping."
        show yuri 1a zorder 2 at t11
        y 1a "I can move them. If you want. I put them there so the chairs would look taken, and then I wouldn't have to watch you not choose them."
        mc "You don't have to keep doing that."
        "She keeps her eyes on the spine of the book in her lap, and her voice goes smaller as she goes on."
        y 1u "I do, a little. You offered me a door and then you stayed so still that the door stopped being real. I filled the quiet, because quiet was where you used to decide I was the difficult one and try to fix me."
        "She takes one book off a chair. She holds it. She puts it back."
        y 2a "This is the part I'm not proud of. Not the books. It's that I'd rather be your only comfortable place than someone you could leave and come back to."
        "We read. She turns a page when I do, half a second after, so we stay together. I notice. She notices me notice. She doesn't stop."
    elif kind == "bad":
        scene bg library
        with dissolve_cg
        "She brings the shoebox again. The lid still doesn't close."
        show yuri 1u zorder 2 at t11
        y 1u "I tried to uncross one. My hand wouldn't. It isn't that I hate them. It's that you said nothing behind us, and I believed you, and I don't know how to stop, even now."
        "She reads me a line from the margin, one she wrote before any of this, about a reader who isn't in the room. She goes quiet when she finishes."
        y 1s "I made the room so small that the reader is always in it. That was supposed to be the happy version. I can't find the page I was saving for anyone else."
        "Outside, someone laughs in the corridor. She flinches, then looks ashamed of the flinch."
        y 4a "If they come in, I'll be nice. I'll pour tea. And the whole time I'll be waiting for you to look back at me, and that waiting is the thing that empties me out. You taught me the waiting was worth it. I wish you hadn't been so easy to believe."
    elif kind == "held":
        scene bg library
        with dissolve_cg
        "The library, late. The lamp is low. The line in the corner is a clear bright seam now, and it doesn't frighten me."
        show yuri 1a zorder 2 at t11
        "Yuri sits with her back to it, with her book on her knee. Every few pages she glances over her shoulder, as though checking on a friend in the next room."
        y 1a "I think it's all right to leave it open. I think it's what it's for."
        "She doesn't say goodbye. She says, 'Come back when you like,' and holds up the book so I can see the title, and I understand it's a promise, and an invitation, and a small private joke."
        "The light through the cut is soft and white, and it doesn't ask anything of either of us."
    elif kind == "cups":
        scene bg club_day
        with dissolve_cg
        "Tuesday. The club room. A tray on the table with five cups, and a tin of the smoky tea, and a plate of lopsided cupcakes that Natsuki's insisting aren't for anyone in particular."
        show yuri 1a zorder 2 at t11
        "Yuri pours. She counts the cups under her breath, and then counts again, and the second count comes out right."
        y 4a "Five. It's... there's always one more than I think. I like that."
        "Sayori's laughing at something Natsuki's said. Monika's sitting very straight, watching them, with a look I can't put a name to. Maybe it's someone being given back something she thought she'd lost."
        "In the corner of the ceiling, the pale line is still there. But for once, nobody's looking at it."
    else:
        scene bg club_day
        with dissolve_cg
        "Afternoon, and the club room's loud. Natsuki's complaining about the length of the next assignment. Sayori's trying to balance a pencil on her nose. Someone's put the radio on, and it's playing a song none of us knows."
        show yuri 1a zorder 2 at t11
        "Yuri sits among them, a little apart, with her book on her knee. She's turned her chair to face the room. She isn't reading. She's listening."
        y 2a "What's the assignment about, again? I wasn't paying attention."
        "Natsuki answers without lifting her head from her notebook, and the tips of her ears give her away."
        n 1c "You never pay attention. It's, ugh, weather. It's about weather. Don't look at me like that, I didn't pick it."
        y 3a "Oh. I like weather. It's the one thing that's different every time."
        "She smiles at the room, and the room, for a moment, smiles back."
    call y12_week(kind)
    return

# ---------------------------------------------------------------
# The Monday after, before the epilogue proper.
# ---------------------------------------------------------------
label y12_prelude(kind):
    scene bg residential_day
    with dissolve_scene_full
    play music t2
    $ y12_kept, y12_broke = afr_promise_totals()
    "On Monday morning, I walk to school by her road, which isn't on my way. The houses are all asleep, or pretending. A blackbird is going through a long tuneless song on a telephone wire, and nobody's told it the festival's over."
    $ afr_cameo("neighbour_young_f", "casual", "wave", "right")
    "Emi's at her gate in her hospital lanyard, with a thermos under her arm, just coming off a night shift. She's grey with tiredness, and she waves anyway, the long, slow wave of a person who's decided that waving is a kind of duty."
    neighbour_young_f "She's got somebody in the kitchen. A woman, in a grey cardigan, making an enormous amount of toast. I saw through the window. I nearly cried into my flask."
    neighbour_young_f "I've lived next door for three years, you know. I've never once seen a light on in that kitchen after six."
    if kind == "bad" or kind == "dark":
        "She says it brightly, and then she looks at me for a moment too long, and her smile steadies into something wiser."
        neighbour_young_f "Look after her. Whatever happens. I don't mean the big things. I mean the small ones: a knock, a text, a sandwich. It's the small ones that tell a person whether she's allowed to take up room."
    else:
        neighbour_young_f "I took a casserole round on Saturday night. I wasn't sure whether to knock. I left it on the step. This morning the dish was on the step, washed, with a note in it. It said, 'Thank you for noticing.' In tiny handwriting. I've got it on my fridge."
    $ afr_cameo_hide("neighbour_young_f")
    if y11_daichi_end == "caught":
        "At school, the corridor has a different weather. Nobody's laughing at the end of it. There are three empty chairs in the debate-society corner, and a poster with a name taped over."
        $ afr_cameo("english_teacher", "uniform", "neutral", "left")
        english_teacher "I can't tell you what's happening. It's not mine to tell. But I can tell you that it's being handled, and by people whose job it is, and that Yuri's name is not in any column of the paperwork except the one that says 'witness'."
        english_teacher "And I'd like you to know that the notebook is very good evidence. You wrote like someone who was frightened and decided to be accurate anyway. That's rare."
        $ afr_cameo_hide("english_teacher")
    else:
        "At school, the corridor is the same as ever, and that's the worst of it. A group of students are laughing at the end of it, and I can't tell what at."
    if y12_kept > y12_broke:
        "On the bench outside the library there's a flask of tea with my name on a sticky label, in a tiny slanting hand, and underneath: 'You kept most of what you said. I didn't think anyone would. Thank you.'"
    elif y12_broke > y12_kept:
        "On the bench outside the library there's a flask of tea with my name on a sticky label, in a tiny slanting hand, and underneath: 'You didn't always manage. I know. I'm learning that doesn't mean not trying.'"
    else:
        "On the bench outside the library there's a flask of tea with my name on a sticky label, in a tiny slanting hand, and underneath: 'Half and half. That's more than most.'"
    if keepsakes["yuri"]:
        $ y12_keep = keepsakes["yuri"][0]
        "In my pocket, [y12_keep] is exactly where it's always been. I take it out and look at it in the light. I put it back."
    "The library door is ajar. The green lamp's on. Somebody has put a cup on the desk at the far end, and a second one, beside it, and a third, which has been pushed a little way away, as though in case."
    stop music fadeout 2.0
    return
