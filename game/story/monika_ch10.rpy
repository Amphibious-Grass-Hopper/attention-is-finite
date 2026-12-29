# Monika route, Chapter 10: Festival Eve
# The day before the festival: her house, the school, the clubroom, a first draft, a rehearsal, the original eve
# scene (kept as m10_eve) and a night seen from her side.

default m10_door = ""
default m10_stayed_late = False
default m10_piano = ""
default m10_staff = ""
default m10_poem_reply = ""
default m10_argued = False
default m10_poem_line = ""

label monika_ch10:
    $ afr_close_promises()
    call m10_house
    call m10_voicemail
    call m10_school
    call m10_left_passing
    call m10_lunch
    call m10_hayashi
    call m10_clubroom
    call m10_persp_other
    call m10_poem
    call m10_rehearsal
    call m10_eve
    call m10_night
    return

# ---------------------------------------------------------------
# Morning: the house nobody opens from the outside.
# ---------------------------------------------------------------
label m10_house:
    scene bg monika_house
    with dissolve_scene_full
    play music t3
    "She asks me to come early, and she asks it the way she asks everything: lightly, with an exit built in. 'There are banner boards to carry. They're at mine. If it's inconvenient, say so.' I say it's not inconvenient. I'm at her gate at ten to seven."
    "It's a big white house with a gate that opens before I touch it. There's a camera over the post, and a long drive, and a lawn so even it looks painted. I don't think I've ever stood outside a place that so clearly expects to be admired and not visited."
    show monika 1a zorder 2 at t11
    m 1a "You came. Come in, quickly, before the gate decides you're a delivery."
    "She's in her uniform, with her hair already perfect. She's holding the front door with her foot and a stack of cardboard in her arms. Behind her I can see a hallway the size of the whole ground floor of my house."
    hide monika
    scene bg monika_living
    with dissolve_scene_full
    "Everything inside is very good and very quiet. There are paintings that were bought to match the sofa, and a rug I'm too scared to stand on, and a grand piano by the window with its lid down and a vase of white lilies on top."
    "On the hall table there's a gift. It's a flat box, wrapped in cream paper with a gold ribbon, with a card tucked under the bow. I can read the card from here. 'So sorry about the weekend. All our love, M & D.'"
    show monika 1a zorder 2 at t11
    m 1b "Ignore that. That's from Friday. They had to go to Zurich. There's a pile of those upstairs. I haven't opened most of them."
    "She says it brightly, like a fact about the weather. She says it the way you'd say it if you'd said it so many times it had worn smooth."
    mc "You don't open them?"
    m 1a "I do, eventually. It feels rude to do it straight away. It feels like admitting I was waiting."
    hide monika
    scene bg monika_kitchen
    with dissolve_scene_full
    "In the kitchen there's a breakfast laid out for one. A boiled egg in a china cup, a folded napkin, toast in a silver rack, a pot of tea under a cosy. It's perfect. It's all the way across a table that could seat twelve."
    "She takes the cosy off the teapot, and then looks at me, and then goes quietly to a cupboard and takes down a second cup. I think it's the first time all morning she hasn't checked the clock before she moved."
    show monika 1a zorder 2 at t11
    m 1b "We keep a housekeeper on weekdays, but she's at her sister's today. It's only me. I'm very good at it. Eating alone. I've had lots of practice."
    "It's a joke. She waits for me to laugh at it, and I do, a second too late, and she lets me off."
    if nb_monika_resident:
        "I think of the bus shelter, and a straight-backed man with a newspaper he wasn't reading. 'Cars go in. Cars go out.' I look at the second cup, and I don't say anything about him."
    menu:
        "Ask about the piano.":
            mc "Is that yours? The piano?"
            $ m10_piano = "asked"
            $ attend("monika", 1)
            m 1a "Yes. I've had lessons since I was five. It's the thing I'm best at that nobody has ever asked me to do for them."
            m 1b "Would you like to hear it? I only know one piece all the way through, and I'm still not sure I do."
        "Say the house is beautiful.":
            mc "It's a beautiful house."
            $ m10_piano = "polite"
            m 1a "It is. Everyone says so. It's very good at being looked at."
            "She says it neutrally, and then she hears herself say it, and her smile does something small and apologetic. She changes the subject so smoothly I almost don't notice the join."
        "Say nothing, and drink the tea.":
            $ m10_piano = "quiet"
            $ noticed += 1
            "I take the cup. The tea's too hot and I drink it anyway. She watches me do it, and something in her shoulders comes down by about an inch."
            m 1b "Thank you. For not saying anything. You're the only person who's ever sat in this kitchen and not told me it's lovely."
    hide monika
    if m10_piano != "polite":
        scene bg monika_living
        with dissolve_scene_full
        "She lifts the lid of the piano as if it might be asleep. The lilies shake. She sits, and she doesn't look at me, and she puts her hands on the keys the way you'd put your hands on a table you've decided to trust."
        "It's a slow piece. It's the kind of tune that turns, in the middle, away from where you thought it was going. She plays it very quietly, with her whole back straight, and she's really good. It's the sort of good that comes from a hundred thousand hours with no audience at all."
        "At the sixty-first bar, she stops."
        "She doesn't lift her hands. She just stops, with her fingers on the keys, in the middle of a phrase, as if somebody had said her name."
        show monika 1c zorder 2 at t11
        m 1c "That's always where it is. I've never got past it."
        mc "Why?"
        m 1d "My mother used to stand in that doorway. At the beginning, when I was little. She'd listen to the start and then her phone would go, and she'd mouth 'sorry, darling, carry on' and walk out. It was always about here. Bar sixty-one."
        m 1c "I know it's a stupid reason. But I'm told the body remembers, and mine has decided that this is the bit where you stop, because that's where the audience goes."
        menu:
            "\"Play it again. I'm not going anywhere.\"":
                mc "Play it again. I'll stay in the doorway. I'm not going to take a call."
                $ m10_piano = "finished"
                $ attend("monika", 2)
                "She looks at me for a long time. Then she turns back, and plays it again from the top."
                "At bar sixty-one her hands tremble. I don't move. I don't breathe, I think. She goes through it, and a note goes wrong, and she doesn't stop for it, and the tune turns the corner and carries on, and comes down, and ends."
                "It ends on a chord that's quieter than I expected, and nicer. She sits very still with her hands in her lap."
                m 1c "Oh. That's... that's how it finishes. I didn't know. I thought it would be bigger."
                "She starts laughing, a bit wetly, with her hand over her mouth, and I realise I'm smiling so hard my face hurts."
            "\"You don't have to finish it for me.\"":
                mc "You don't have to. Not for me. Not until you want to."
                $ m10_piano = "unfinished"
                $ noticed += 1
                m 1a "That's the kindest thing anyone's said about that piece. And I think I'd like to finish it for me. I just don't know when."
                "She closes the lid, gently. She puts the vase back dead centre. She does it exactly, twice, as though the vase mattered, and I think it's the way she's decided to be fine."
            "Say nothing. Sit beside her.":
                $ m10_piano = "beside"
                $ attend("monika", 1)
                "I sit on the end of the stool. She makes room without looking, shifting her whole body half an inch left, and we sit there with the lid up and the silence between us doing what music would have done."
                m 1b "That's allowed, you know. Nobody's ever sat on this stool. It's very hard."
        hide monika
    scene bg monika_house
    with dissolve_scene_full
    "We carry the banner boards to the gate. There are eleven, and they're heavier than they look. The gate opens when she's still ten feet away, and shuts again behind us with a very expensive click."
    "At the end of the drive she turns, and looks back at the house for exactly as long as it takes to count the windows. It's a small habit. I think she'd be embarrassed if I said I'd noticed."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# School: the principal, who sees a trophy.
# ---------------------------------------------------------------
label m10_school:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t3
    "The corridor is a riot of bunting and ladders. Someone's put a sign on the wall that says WET PAINT and someone else has already touched it."
    $ afr_cameo("principal", "uniform", "neutral", "right")
    "Mr. Aoki is standing at the foot of the stairs, hands behind his back, beaming at the decorations like a man inspecting a parade. He catches my eye and beckons, in a friendly way, and I go before I've decided to."
    principal "Ah! One of Monika's lot. I wanted to say, we're all so very pleased with what she's done with this club. Most students, you'd have to chase them for a form. With her, I've never had to ask for anything twice."
    principal "Never a problem. Never a worry. A model pupil. If I had a hundred like her, I'd retire tomorrow."
    "He says it with real warmth. I don't think he's lying, and I don't think he's looking. He's describing the plaque, not the person."
    menu:
        "Say she's tired. \"I think she's doing too much.\"":
            mc "She's doing a lot, sir. I think she doesn't ask for help even when she needs it."
            $ m10_staff = "told"
            $ noticed += 1
            "He blinks. For a moment the smile stays on, but it's stopped being the whole of his face."
            principal "...Is she? Well. That's, ah. Yes. I suppose that's the thing with the ones who never ask."
            principal "Thank you. I'll make a point of... speaking to her. Properly. Not about the festival."
            "I almost believe it. It's a small, practical sentence, and it lands in me like a coin in a well. I hear it go down, and I hope it finds water."
        "Say she's very good at it.":
            mc "She's the best. She makes it look easy."
            $ m10_staff = "praised"
            $ control += 1
            principal "That's just it. Effortless! That's what we like to see."
            "He claps me on the shoulder, and goes back to the bunting. I stand there with the word still in my mouth. 'Effortless.' I think of the second teacup, and the joke she waited for me to laugh at."
        "Say nothing, and ask where the signs go.":
            $ m10_staff = "deflected"
            "I ask about the signs. He points them out with great cheer. I take them, and he's already looking up at the rafters, and I realise I've just done exactly what everybody does to her."
    $ afr_cameo_hide("principal")
    $ m10_who = afr_most_neglected_except("monika")
    $ m10_whoname = afr_gname[m10_who]
    "On my way upstairs I notice [m10_whoname] at the top of the flight, holding the rail as if she's been left there."
    if m10_who == "sayori":
        show sayori 1a zorder 2 at t11
        "Sayori's got a streamer wound round her wrist and she's trying to tie it into a bow without anyone seeing. She sees me looking, and her whole face switches on, a half-second late."
        s 1a "Oh! Hi. I wasn't hiding. I was being decorative."
        s 1l "...Are you busy? You look busy. It's okay if you are."
    elif m10_who == "natsuki":
        show natsuki 1c zorder 2 at t11
        "Natsuki's wedged herself between a stack of chairs and the wall, glaring at a flyer she's clearly read eleven times."
        n 1c "Don't look at me like that. I'm checking the spelling. It's got 'liturature' on it. It's an actual crime."
        n 1g "...You were with her all morning, weren't you. Whatever. I wasn't asking."
    elif m10_who == "yuri":
        show yuri 1a zorder 2 at t11
        "Yuri's standing very straight against the wall with a lanyard in both hands, reading its small print as if it were a poem."
        y 1u "Oh. Hi. Um. I'm sorry, I'm in the way. I'm always... I picked the quiet bit of the stairs."
        y 1a "You don't have to stop. I only wanted to say hello."
    else:
        show monika 1a zorder 2 at t11
        "Monika is halfway up the stairs, clipboard against her chest, checking the bunting like a pilot checking dials."
        m 1b "There you are. I only wanted to make sure nobody had cornered you with the principal's speech about me."
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    "I can't stay. The next person calls me before I've had the chance to say anything useful."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# The club room: the last jobs on the list.
# ---------------------------------------------------------------
label m10_clubroom:
    scene bg club_festival
    with dissolve_scene_full
    play music t3
    call club_room_look(3, True)
    "By lunch the club room has turned into a logistics hub. There's a whiteboard with four colours of marker and a grid, and the grid has a column for every hour of tomorrow. I look for my name and find it in all four colours."
    show monika 1a zorder 2 at t11
    "Monika is at the front, tapping the board with a marker she's already dropped twice. She looks up, and the smile is working perfectly, and it's still the smile I met the first day."
    m 1a "Right! Final checks. Biscuits, cupcakes, the poetry wall, all with a name against them. And you..."
    "She stops. She looks at the grid. She's put my name in every box."
    m 1c "...Oh. I see I've given you everything. That wasn't fair of me. I wasn't thinking."
    menu:
        "\"I'll do all of it. I like being on your list.\"":
            mc "It's fine. I'll do it all. I like being on your list."
            $ attend("monika", 2)
            $ control += 1
            m 1a "That's very generous. It's also a little bit what I was afraid of."
            "She rubs out half the boxes, carefully, with the side of her hand, and writes in someone else's name. It's the first time I've seen her shorten her own plan on purpose."
        "\"Give me half. Give the rest to someone else.\"":
            mc "Give me half. Someone else can take the rest. It'll be better if more of us are in it."
            $ attend("monika", 1)
            $ noticed += 1
            "Her smile arrives half a beat late, as if it had to be fetched from somewhere."
            m 1b "Sensible. Yes. Of course it is. I'll... redistribute."
            "She does, and the board looks messier and happier. I watch her look at it and not fix it."
        "\"Why did you put me in every box?\"":
            mc "Why my name in every box?"
            $ aware += 1
            m 1d "Because the grid has to be full. And because it's easier to plan around someone who's going to say yes."
            m 1c "I'm not proud of that. It's rather the whole problem, isn't it."
    $ m10_who2 = afr_most_neglected_except("monika")
    if neglect[m10_who2] >= 2 and renpy.random.random() < 0.7:
        "Someone shoves the door open without knocking."
        hide monika
        call neglect_interrupt("monika", m10_who2)
        $ m10_argued = True
        scene bg club_festival
        with dissolve_scene_full
        call club_room_look(1, True)
        show monika 1a zorder 2 at t11
        "When it's over, the whiteboard has a long smear across the middle of it, where somebody's sleeve caught it. Monika looks at it for a while."
        m 1c "Meetings run over. It's in the minutes. It's always in the minutes."
        "She takes the cloth, and wipes the board clean from the top. It takes a long time. She doesn't ask me to help, and I don't think she'd have let me."
        $ attend("monika", 1)
    else:
        "For an hour we run through the grid, box by box. She delegates like a conductor, and the whole room hums. At the end she steps back, and looks at the whole thing, and says, to nobody in particular, 'I think that might actually work.'"
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Her festival poem: the first draft.
# ---------------------------------------------------------------
label m10_poem:
    scene bg club_day
    with dissolve
    play music t9
    "Later, the room empties in stages. First the smell of baking goes, then the laughter in the corridor, then the last footsteps. By four, it's the two of us and the long gold light on the whiteboard."
    show monika 1a zorder 2 at t11
    "She takes a folded page out of her blazer. It's been folded and unfolded so often the creases have gone soft and white, like cloth."
    m 1a "It's a first draft. For tomorrow. I wasn't going to show it to anyone, and then I thought: I've shown you the piano. I may as well show you the rest of the furniture."
    call afr_poem("monika", "Marble", "There is a house with a lawn so even\nit looks like it was painted on.\nThere is a gate that opens before you knock.\nThere is a table for twelve.\n\nI am good at the table.\nI am good at the gate.\nI have a very good voice for\n'please, don't trouble yourself.'\n\nOnce I played a piece to the end of a room\nand the room was full of coats.\n\nI would like, just once,\nto be a thing that someone\ncame home to\nand didn't mean to leave.")
    "I read it twice. The second time I read it standing, because I don't know where to put my hands."
    $ m10_poem_line = "a thing that someone came home to"
    m 1b "Well? You're allowed to be honest. I'd rather you were honest than kind. I've had a lifetime of kind."
    menu:
        "\"The coats. Is that your parents?\"":
            mc "'A room full of coats.' Is that them?"
            $ m10_poem_reply = "coats"
            $ attend("monika", 1)
            m 1c "...Yes. At the first recital. They came, and sat in the front row, and the whole time there was a man behind them who'd come to speak to my father, and he did, for eleven minutes, through all of Chopin."
            m 1d "I can still see the backs of their heads. I played to the backs of their heads. Isn't that funny."
            "She doesn't laugh. She doesn't ask me to."
        "\"Read it on stage tomorrow. Exactly as it is.\"":
            mc "Read this one tomorrow. Don't change a word."
            $ m10_poem_reply = "stage"
            $ attend("monika", 2)
            m 1d "Even 'someone came home to'? That's rather exposed."
            mc "Especially that."
            m 1a "I have an agenda poem. Typed, tidy, every line accounted for. I was going to read that."
            m 1c "...Let me think about it. It's a very ugly thing to be seen."
        "\"It's the last line. It's not a request, is it?\"":
            mc "That last line. It's not a request. It's an apology in advance."
            $ m10_poem_reply = "apology"
            $ aware += 1
            m 1c "Oh. You read it properly. Nobody does that."
            m 1d "I think I've been apologising for wanting things since I was five. I wrote it as a wish, and I think you're right, it's a note saying I know I'm too much."
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Thursday: the dress rehearsal.
# ---------------------------------------------------------------
label m10_rehearsal:
    scene bg festival_stage
    with dissolve_scene_full
    play music t3
    "The hall is dim and empty, with the stage lights on half power and a hundred empty chairs. It smells of floor polish and new paper."
    "She runs the whole rehearsal like a clock. Each reader gets timed, and Monika says 'lovely, perhaps a breath before the last line.' She writes a note on the next one, and when the reader goes to bristle at it, she says 'no, it's perfect, I'm only noting where the laugh is.'"
    if left_girls:
        $ m10_left_name = afr_gname[left_girls[0]]
        "Someone's missing from the list. Monika's pencil hovers over the line where [m10_left_name]'s name should be, and moves on, and doesn't cross it out."
    "Every cue lands. Every mic works. Every programme is the right way up. I can't find a single thing to say is wrong, and that's what's wrong."
    show monika 1a zorder 2 at t11
    "Her smile comes up a half-beat after her voice does."
    m 1a "That's... all of it. Perfect. Thank you, everyone. Home early. Sleep. Please actually sleep."
    "She's standing at the lectern with her pencil. She looks, I think, like a person at the very end of a long, careful speech who's just run out of things to say that aren't about herself."
    call afr_crack("There is no one in the hall.")
    "The clock above the doors says 4:12. I look at it again, and it says 4:12."
    m 1d "Did you notice that? The clock. It was doing that earlier."
    mc "What happened?"
    m 1a "Nothing. It's an old clock. It sticks."
    "She says it so fast that I'm fairly sure it isn't true. I let her have it. I think it's the first time I've let her lie to me, on purpose, because I could see what it cost to say."
    hide monika
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# The original Festival Eve scene, kept as it was.
# ---------------------------------------------------------------
label m10_eve:
    scene bg club_festival
    with dissolve_scene_full
    play music t8
    call club_room_look(2, True)
    "The night before the festival, the club room looks like a stage set. Paper lanterns on a string. A banner that says WELCOME in four colours. A table of snacks arranged by height. Everything is exactly where the sheet says it should be."
    "There's nobody here but her."
    show monika 1a zorder 2 at t11
    m 1a "Oh. You came. I told everyone to go home early. They went. I think they were glad."
    "She's up on a stepladder, hanging the last lantern, with a pin between her teeth. She takes it out, and smiles at me over her shoulder, and for a second I can see exactly how many hours she's been here."
    m 1b "I'm nearly finished. Do you mind holding the ladder? It's a bit wobbly. It's always been a bit wobbly."
    "I hold it. It isn't wobbly. I think she's asked so that she has a reason to come down slowly."
    mc "Where are the others?"
    m 1a "Home. Safe. Sleeping, I hope. I made sure everyone had a lift or a plan, and the ones who wanted to be alone, I didn't stop."
    "It's an odd answer. I think it's the answer of someone who has counted them out of the building, one by one, and checked the door."
    scene black
    with dissolve_scene_full
    "She turns the big light off. The lanterns come on, soft and low, a ring of small gold moons. It's very beautiful. I wonder, for a moment, whether she made it this beautiful so I wouldn't look at the door."
    scene bg club_day
    with dissolve_scene_full
    show monika 1a zorder 2 at t11
    m 1a "Can I ask you something? You can say no. ...You can really say no."
    mc "Go on."
    m 1d "There's a key to this room. It's on a green ribbon. It's in my pocket. I could lock the door tonight, and keep it locked. I could make it so that nobody else comes. Nobody would get hurt, because nobody would be here to be hurt."
    m 1c "It's a terrible idea. I know it is. I've had it in my head for weeks, very politely, like a guest who won't leave."
    m 1a "What I'd like to know is whether you want me to."
    menu:
        "Ask her to leave it unlocked.":
            mc "Please leave it unlocked."
            $ m10_door = "open"
            $ attend("monika", 2)
            "She puts her hand on the pocket. She keeps it there for so long that her hand starts to shake."
            m 1c "...All right."
            "She takes the key out. It's small and silver on its faded green ribbon. She holds it out, palm up, and I take it. It's warm. I put it in my own pocket, and she watches it go in, and breathes out."
            m 1b "Oh. That's so much lighter than I expected."
        "Ask what she wants, and not what's easiest.":
            mc "What do you want? Not what's easy."
            $ m10_door = "asked"
            $ aware += 1
            $ attend("monika", 1)
            m 1d "I want you to ask me that again tomorrow."
            m 1c "I want to find out whether I'd say the same thing twice."
            "She half-laughs. It cracks in the middle. She doesn't hand me the key, and she doesn't take it out of her pocket either. It sits between us, an unanswered thing."
        "Tell her to do whatever she thinks is best.":
            mc "You know best. Whatever you decide is fine."
            $ m10_door = "locked"
            $ control += 2
            m 1a "...Thank you for trusting me."
            "She says it very gently. Then she goes to the door. She doesn't lock it. She only touches the lock, and rests her fingers there, and turns back to me with an expression I can't read."
            m 1d "You see how easy that was? How easy you made it? I'd like you to think about that tonight."
        "Say nothing.":
            $ m10_door = "silent"
            $ control += 1
            "I don't answer. I can't find the words. She waits, and the silence stretches, and I watch her read it, and make of it what she needs."
            m 1a "I see. Thank you for being honest."
            "She isn't upset. She says it so lightly that I think she's already decided something, in the privacy of her head, and is tidying up after the decision."

    "We sit for a while on the club room floor, with our backs against the table leg, because I can't think of anywhere else I'd rather be. The lanterns make slow shadows on the ceiling."
    menu:
        "Stay with her until she's sleepy.":
            $ m10_stayed_late = True
            $ attend("monika", 2)
            "She talks. About small things. A teacher who hums when he's marking. The best brand of pencil. A cat she once saw sitting in the rain, completely calm, and how she'd envied it. Eventually her head slides, a quarter-inch at a time, to my shoulder."
            "She's asleep before the lanterns go out. I don't move. The clock says 3:41, then 3:42, and I let it."
        "Walk her home.":
            $ attend("monika", 1)
            "We walk through streets that are cold and silver. At her door, she turns and says, 'Thank you for this. It's the best Festival Eve I've had.' I say it's the first. She smiles, very small, and says, 'Is it?'"
        "Go home and let her rest.":
            $ ignored += 1
            "I say goodnight at the door. She says it back. She doesn't ask me to stay, and I don't offer, and the quiet between us is full and careful, and sits there like a shared secret."
    hide monika

    if aware >= aware_true:
        scene bg club_day
        with dissolve_scene_full
        call afr_meter_flash(1.5)
        "For a moment, the lanterns don't move. All of them, at once, hold still, as if someone were looking very hard."
        "I see a broken window hover at the edge of the room. There are four rows of numbers in it, and one of them is blinking. I look at it, and it turns away."
        show monika 1d zorder 2 at t11
        m 1d "Did you see that?"
        mc "I think so."
        m 1c "Then you're ready. Come early tomorrow."
        hide monika
    stop music fadeout 3.0
    return

# ---------------------------------------------------------------
# The night before, from her side.
# ---------------------------------------------------------------
label m10_night:
    call persp_in("monika")
    scene bg monika_bedroom
    with Dissolve(0.5)
    play music t9
    "The house is very quiet at night. It's a different quiet from the daytime one. In the day it's the quiet of a place nobody has come to yet. At night it's the quiet of a place everyone has already left."
    "I sit on the floor of my room with my back to the bed and a shoebox of gift cards on my knees. Seventy-one of them. I know the number because I counted, which is a thing I do. I've made a column for each. 'Sorry about the recital.' 'Sorry about the weekend.' 'Sorry I couldn't make it.'"
    "He held the door. I keep thinking that. A boy held a door for me and I nearly cried in front of a stage ladder."
    if m10_piano == "finished":
        "I played it to the end. The piece. In front of him, on that hateful bench. It went wrong at bar sixty-seven and I didn't stop and I want to write that down somewhere, in ink, so it's real."
    elif m10_piano == "unfinished":
        "I told him I'd finish it for myself, and I meant it, and I'm still sitting on the floor not doing it. That's the whole thing about me. I mean it, and then I tidy."
    elif m10_piano == "beside":
        "He sat on the stool. Nobody has ever sat on the stool. I'm not sure what to do with a thing that simple having happened."
    else:
        "He said it was a beautiful house, and I heard myself say it was good at being looked at, and he didn't argue. I've been turning that over for fourteen hours. I've never said that out loud to anyone."
    "It's forty-one. I'd like it written down that I know it's forty-one. I've been through this morning a lot of times, and every time I make it better, and every time there's an edge I can't find the end of, and it goes round again. There's a card in this box that says 'sorry about the weekend' that I have read, I think, thirty times."
    "I ought to be asleep. If I sleep, it might be gone when I wake. The festival, the lanterns, him, the whole of it, wiped, like a board. I've learned to be afraid of the nights before the good days most of all."
    "So I do what I always do. I make a list. 'Matters arising.' I write 'Item seven' at the top of the page, and then I sit with the pen for a very long time, not writing anything."
    if m10_poem_reply == "stage":
        "He said to read it exactly as it is. The honest one. 'A thing that someone came home to.' I've typed the tidy one and I've pinned it to my corkboard and I'm looking at both."
    elif m10_poem_reply == "coats":
        "He asked about the coats. Nobody has ever asked about the coats."
    else:
        "He said it was an apology in advance. It was, and I've been unable to take that back all evening."
    "Downstairs, a door opens and closes. It's the housekeeper, or it's no one. I don't go down. I never go down. I'm so used to knowing who's in the house that I've forgotten that is a skill."
    "Tomorrow will be exactly as good as I can make it, and I'm so tired of that sentence I could be sick."
    "I take the pen. At last, I write one line under 'Item seven.' It says, in my best handwriting, a thing I'd never say aloud: 'Please come back.'"
    "I look at it. I don't cross it out."
    call persp_back
    call afr_meter_flash(1.5)
    stop music fadeout 3.0
    return

