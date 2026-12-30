# Sayori route, Chapter 10: Festival Eve
# Three parts: the week before (door, school, club room, the poem), the eve itself, and the night.

default ch10_stance = ""
default ch10_stayed_late = False
default s10_mum_talk = ""
default s10_window = ""
default s10_poem_title = ""
default s10_poem_line = ""
default s10_argued = False

label sayori_ch10:
    $ afr_close_promises()
    call s10_door
    call s10_school
    call afr_left_passing("sayori")
    call s10_lunch
    call s10_bakery
    call s10_clubroom
    call afr_persp_other("sayori", "eve")
    call s10_poem
    call s10_rehearsal
    call s10_eve
    call s10_night
    return

# ---------------------------------------------------------------
# Wednesday morning. Her mother is at the door.
# ---------------------------------------------------------------
label s10_door:
    scene bg residential_day
    with dissolve_scene_full
    play music t2
    "Festival week starts on a Wednesday, and the street seems to know it. Somebody's strung paper stars along the fence at number twelve. A van has parked across half the pavement, unloading folding tables, and the driver is whistling the same four notes over and over."
    "I've barely locked my own door when I notice that Sayori's is open. She never leaves it open. She's afraid of draughts, and of the neighbour's cat, and of being the kind of person who leaves doors open."
    "It isn't Sayori in the doorway."
    $ afr_cameo("sayori_mum", "home", "neutral", "right")
    "Her mum is standing on the step in her cardigan, a tea towel over one shoulder, with a small tin held against her chest in both hands. The tin has strawberries on the lid. I know that tin. Sayori has had it in her bag since primary school."
    sayori_mum "Oh, good. I was hoping I'd catch you. I drove up last night. She doesn't know I'm here yet, she's still asleep. I thought I'd leave her a proper breakfast and a very small surprise."
    "She smiles, and it's Sayori's smile, the same pointed chin and the same tilt. Hers has had thirty more years of practice. I notice that her eyes are doing something her mouth isn't."
    $ cast_intro("sayori_mum", "Aiko")
    sayori_mum "You can call me Aiko, by the way. You're a bit too tall to be calling me 'Sayori's mum' now."
    mc "Okay. Aiko."
    sayori_mum "There. Isn't that better? Would you walk with me to the gate? I'd like to say something and I'd rather not say it in the house."
    "We stop by the little gate, with the gnome and its puddle of last week's rain. The street's still quiet. She turns the tin over in her hands, once, twice."
    sayori_mum "She's been writing again. Did you know? I found a notebook under her bed last night, when I went to turn the lamp off. It's full. I didn't read it. I want you to know I didn't read it."
    "She says it quickly, and then she lets out a breath, as though she's been holding the sentence in the car for three hours."
    sayori_mum "I only looked at the first page. It said, 'Things I'm doing right.' And there were forty-one of them. Then 'Things to fix before he notices,' and there were more."
    "I don't know where to look. I look at the gnome."
    sayori_mum "I'm not asking you to tell me anything. I'm not that sort of mother. I know she'd never forgive me if I made you choose between us."
    sayori_mum "I'll say this, though, because someone should have said it to me, years ago. When someone smiles like that all the time, the smile isn't the thing to watch. It's what she does when she thinks nobody's looking."
    "She's quiet for a moment. A cat crosses the road, slowly, deciding about us."
    sayori_mum "Her father held her for less than a minute. Did she ever tell you that? He put her back in the cot, and he said he was just getting some water."
    "She says it so lightly that it takes me a moment to understand it isn't an anecdote."
    sayori_mum "I told her about it once. When she was fourteen. I thought it was the honest thing, the grown-up thing. I wanted her to know it had nothing to do with her. And she said, 'I know, Mum,' and smiled, and went to tidy the kitchen. I've never been so frightened of a smile."
    "The tea towel has slipped off her shoulder. She doesn't notice."
    sayori_mum "She keeps her room so clean. Have you noticed? She makes the bed before she's slept in it. As if she'd like it to look like no one was ever there."
    menu:
        "Tell her you'll keep an eye on Sayori.":
            mc "I'll look after her. I promise."
            $ s10_mum_talk = "promise"
            $ attend("sayori", 1)
            sayori_mum "I know you will. I wish I didn't have to ask. I wish that was a thing nobody ever had to ask."
            "She presses the tin into my hands. It's warmer than I expected, as though it's been held for a long time."
        "Tell her Sayori has been happy lately.":
            mc "She's been so happy lately. Honestly. She's been brilliant."
            $ s10_mum_talk = "brush"
            $ control += 1
            sayori_mum "Yes. Yes, I'm sure she has."
            "She says it softly, and with great kindness, and I understand she's just let me off the hook. I'm not sure I deserve it."
        "Ask what she's afraid will happen.":
            mc "What are you afraid of? Really?"
            $ s10_mum_talk = "asked"
            $ aware += 1
            sayori_mum "That she'll be so busy making sure nobody leaves that she won't notice if she does."
            "It's a strange sentence. She seems to hear it as she says it, and she looks at me with the clear, sad surprise of somebody who's said more than she planned."
    "Behind us, an upstairs curtain moves. A hand. A smudge of pink hair against the glass."
    sayori_mum "Ah. She's up. I should look as though I've only just arrived."
    "She laughs, quietly, and wipes under one eye with the knuckle of her thumb. Then she's a mother in a cardigan, coming back up the path to a daughter she's about to be delighted to see."
    $ afr_cameo_hide("sayori_mum")
    if keepsakes["sayori"]:
        $ s10_kept = keepsakes["sayori"][0]
        "In my pocket, [s10_kept] shifts against my keys. I'd forgotten I was carrying it. It feels like something that's been waiting to be mentioned."
    "I stand at the gate with the tin in my hands, and I read the lid. It says STRAWBERRY SEASON in cracked gold letters. I can't tell what's in it, and I don't open it. Some things you wait to be asked for."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# School. The staff have noticed, in their own way.
# ---------------------------------------------------------------
label s10_school:
    scene bg corridor_festival
    with dissolve_scene_full
    play music t3
    "At school, the whole corridor has gone to paper. Lanterns, bunting, painted signs for stalls that haven't been built yet. Somebody has hung a banner that says WELCOME and somebody else has hung one beside it that says WELCOM, and nobody's decided which to take down."
    $ afr_cameo("english_teacher", "uniform", "neutral", "right")
    "Ms. Hayashi is on a stepladder at the end of the corridor, pinning up poems. She has a mouthful of drawing pins, and she waves at me with a pin-free hand, which is how I know she wants something."
    english_teacher "There you are. Could you hold the bottom of this? Thank you. Not that corner. The other one."
    "I hold the ladder. She pins. For a moment it's almost restful, the small business of straightening things."
    english_teacher "Sayori hasn't handed me her festival poem yet. Everyone else has. I don't mind, of course, I've never minded, but I noticed that she's the only one I haven't had to chase."
    "She frowns, and she takes a pin out of her mouth, and she looks at me over the top of the ladder with the expression teachers wear when they're pretending it isn't a question."
    english_teacher "Is she eating properly? Sleeping? I'm not prying. It's only that she brought me a plate of biscuits this morning with a note, and the note said, 'Sorry about everything,' and I wasn't aware there was anything."
    menu:
        "Say she's just nervous about the festival.":
            mc "She's nervous about the festival. That's all."
            $ attend("sayori", 0)
            english_teacher "Mm. Perhaps. It's a good kind of nervous, usually. Make sure it stays a good kind."
        "Say you'll talk to her.":
            mc "I'll talk to her. I'll find a good moment."
            $ attend("sayori", 1)
            english_teacher "Don't find a good moment. They don't exist. Just find a moment."
        "Admit you're worried too.":
            mc "I'm worried too. I don't know what to do about it."
            $ noticed += 1
            english_teacher "That's the first honest thing I've heard in this corridor all week. Thank you."
            "She climbs down the ladder and puts a hand, briefly, on my shoulder. It's the most contact a teacher has ever risked, and it's surprisingly steadying."
    $ afr_cameo_hide("english_teacher")
    $ s10_who = afr_most_neglected_except("sayori")
    $ s10_whoname = afr_gname[s10_who]
    "As I turn to go, I find I'm being watched. [s10_whoname] is at the far end of the corridor, perfectly still, a paper lantern swaying slowly above her head."
    if s10_who == "natsuki":
        show natsuki 1c zorder 2 at t11
        "Natsuki is leaning against a pillar with her arms folded and a lanyard around her neck, which says STALL HELPER in letters she's clearly coloured in herself. She looks away the second I see her, and then looks back, as if she's lost a staring contest with herself."
        n 1l "Don't. I know. I saw you with the ladder. And her. And everyone."
        n 5s "I'm only saying you don't have to be everywhere at once. It's not a rule. It's just a thing I noticed."
    elif s10_who == "yuri":
        show yuri 1a zorder 2 at t11
        "Yuri is standing with her back to the wall and a stack of programmes pressed against her chest. I don't know how long she's been standing there. The top programme has a fine crease where her thumb has been pressing."
        y 2a "Um, hello. I'm not following you. I was only... walking in the same direction."
        y 1u "That's a very bad excuse. I'm sorry. I think I just wanted to see whether you'd notice me, and then you did, and now I don't know what to do with my hands."
    elif s10_who == "monika":
        show monika 1a zorder 2 at t11
        "Monika is perfectly framed in the corridor's light, a clipboard held against her side. She doesn't wave. She lets me find her, and I realise she must have been standing there, composed and patient, for a while."
        m 1a "Don't mind me. I was checking the signage. Welcome, welcom. It's a shame, isn't it? One letter."
        "Her smile arrives a second after the sentence, as if it had to be fetched from somewhere."
        m 2b "I'd have liked it perfect. I'd have liked to make at least one thing perfect this week."
    else:
        show sayori 1a zorder 2 at t11
        "Sayori is leaning in the doorway of Ms. Hayashi's classroom, a rolled poster under one arm, grinning. It's a normal grin. I check it twice, and then I check that I'm checking."
        s 4a "You've got ladder-face. The very serious one. Come on, I'll buy you a juice."
    hide natsuki
    hide yuri
    hide monika
    hide sayori
    "I don't know what to say, so I say something small. It seems to be enough, for now."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# The club room, three days before the festival.
# ---------------------------------------------------------------
label s10_clubroom:
    scene bg club_day
    with dissolve_scene_full
    play music t3
    call club_room_look(3, True)
    "Festival preparations have taken over the club room in the usual way: slowly, and then all at once. Someone has pushed the desks against the walls. There's a roll of crepe paper on the floor like a fallen snake and a box of paper stars that nobody has yet had the nerve to hang."
    show sayori 1a zorder 2 at t11
    "Sayori is kneeling in the middle of it all with a pair of scissors, cutting stars out of yellow card. She has cut forty or fifty. They're perfect. Every point is sharp, and none of them has a pencil line showing."
    s 1a "Oh, you're early. Good. You can be quality control. Hold this one up to the light and tell me honestly if it looks like a star."
    "I take it. It looks exactly like a star, to the degree that I can't tell her anything. She watches my face anyway, very closely, as if the star has a verdict hidden in it."
    menu:
        "\"It's the best star I've ever seen.\"":
            mc "It's the best star I've ever seen. Seriously."
            $ attend("sayori", 1)
            s 4a "You're only saying that. But keep going, I like it."
            "She says it as a joke, and then she goes quiet and looks at the scissors, and I realise the joke had a second layer she didn't plan."
        "\"You don't have to make them all perfect.\"":
            mc "You know you don't have to make them all perfect, right?"
            $ noticed += 1
            s 1l "I know. I know. It's just... if there's one that isn't, someone will find it. And then they'll know I was cutting them. They'll know I was trying."
            s 1a "Which is silly. I know it's silly. Pass me the glue."
        "Cut one yourself, badly, on purpose.":
            "I take the scissors from the pile, and cut a star so crooked it looks like it's been in a fight. I hold it up between two fingers, ceremonially."
            s 4r "That is the worst star in the history of stars."
            mc "It's got character."
            $ attend("sayori", 1)
            $ control -= 0
            s 4a "It does. It looks like it's had a hard week. Hang it by the window, it's allowed to stay."
            "She takes it from me in both hands and carries it to the window as though it were an injured bird. I watch her tape it up, front and centre, between two perfect ones. She keeps glancing back at it."
    $ s10_who = afr_most_neglected_except("sayori")
    if neglect[s10_who] >= 2 and renpy.random.random() < 0.7:
        "A door bangs at the far end of the room."
        hide sayori
        call neglect_interrupt("sayori", s10_who)
        $ s10_argued = True
        scene bg club_day
        with dissolve_scene_full
        show sayori 1a zorder 2 at t11
        "When the room has settled, the stars on the floor are scattered, and Sayori is on her knees collecting them one at a time. I kneel to help. She doesn't look up."
        s 1l "I'm fine. It's only that they were all in rows. I'd made them all so neat."
        "She puts her hand over mine on the last star, very briefly. Then she says, in the smallest voice she owns, \"Don't leave right now. Please. Just till I've finished cutting.\""
        $ attend("sayori", 1)
    else:
        "For a while we simply work. It's one of the nicest silences I've ever been in, the scrape of scissors and the faint adhesive smell of crepe paper. I could stay in it all week."
    hide sayori
    return

# ---------------------------------------------------------------
# Her festival poem. She has been holding it back from Ms. Hayashi.
# ---------------------------------------------------------------
label s10_poem:
    scene bg club_day
    with dissolve
    show sayori 1b zorder 2 at t11
    "The others have gone for the afternoon. The stars are up. She's standing under the one I made, holding a folded sheet of notebook paper against her chest with both hands, the way her mum held the tin."
    s 1b "Okay. So. I have a thing. It's the festival poem. I haven't given it to Ms. Hayashi. I haven't given it to anyone. I was going to read it on stage, and I was going to be fine, and then I wrote it, and now I'm not fine."
    s 1l "Would you read it first? Not out loud. Just... read it. And then tell me if I'm allowed to."
    "She holds out the paper, and her hand is shaking in a small, precise way, like a compass needle. I take it."
    $ s10_poem_title = "Strawberry Season"
    call afr_poem("sayori", "Strawberry Season", "My mum keeps a tin of the good biscuits\nwhere the cat can't reach.\nI keep a tin of the good days\nwhere I can't.\n\nThere is a door that is never quite shut.\nThere's a boy who can see it from his window.\nHe doesn't say anything.\nHe only waves,\nand the wave is a small light in the glass.\n\nSome people leave a little at a time.\nSome people leave all at once,\nhalf a minute after you're born.\nI have been trying very hard,\nfor seventeen years,\nto be a room that nobody wants to leave.\n\nIt is strawberry season.\nEverything is red and everything is sweet\nand nothing lasts a week.")
    "I read it twice. The second time, I read it slowly, and I find that I'm holding my breath at the line about the boy and the window, as though the paper might hear."
    $ s10_poem_line = "a room that nobody wants to leave"
    "She is watching me with her whole face. She doesn't smile. It's the first time in days that I've seen her not smile, and it's like seeing a house with the lights off."
    menu:
        "\"Read it on stage. All of it.\"":
            mc "Read it on stage. All of it. Even the part about the room."
            $ attend("sayori", 2)
            $ aware += 0
            s 1l "Even the part about my dad?"
            mc "Especially that part. I think that's the part people will remember."
            s 1b "Oh. Okay. That's... okay. I wasn't sure it was allowed."
            "She laughs, thinly, and a tear lands on the sleeve of her cardigan. She looks at it, then at me, like she's just noticed it has a mind of its own."
            $ s10_window = "stage"
        "\"The boy at the window. Is that me?\"":
            mc "The boy at the window. Is that me?"
            $ attend("sayori", 1)
            s 4r "Maybe. It might be. It might also be a different boy who waves a lot. I'm very mysterious."
            s 1l "It's you. It's always been you. I didn't want you to know I knew you could see my light on."
            "She says it brightly, and then she presses both palms against her cheeks, as though she could push the colour back in."
            $ s10_window = "me"
        "\"Maybe keep the last part back. For you.\"":
            mc "Maybe keep the part about the room back. For yourself, I mean."
            $ control += 1
            s 1a "You think? Oh. Yeah, you're probably right. It's a bit much. Everyone'll be eating by then."
            "She smiles, and it's a very good smile, and I think I've just made a mistake, though I can't tell what it was."
            $ s10_window = "private"
    hide sayori
    stop music fadeout 2.0
    return
label s10_eve:
    scene bg club_festival
    with dissolve_scene_full
    play music t8
    call club_room_look(2, True)
    "The night before the festival, the club room looks the way a stage looks from the wings. Every banner is up. Every desk has a little card on it. The poems are laid out in a row, in order, ready to be read."
    "There are fewer desks than there were in September. Nobody's mentioned it. When I count them, I get four, and then I get three, and then I stop counting because it's making my hands cold."
    show natsuki 1c zorder 2 at t21
    show yuri 1a zorder 2 at t22
    if "natsuki" in left_girls:
        "Natsuki is at the cupcake table, and she is not being kind about it."
        n 1g "Don't tell me it looks lovely. You've had him all week. The ribbon can wait."
        y 1u "I was talking about the ribbon."
        n 4w "You weren't."
        "When they leave, they don't leave together. Natsuki doesn't say goodnight. She looks at me once, hates that she did, and goes."
    elif "yuri" in left_girls:
        "Yuri is behind the cupcake table, and she is not looking at the ribbon."
        y 2v "Please don't stand so near the place he stands. I can see you doing it."
        n 1c "I'm tying a ribbon. Get a grip."
        y 1u "I have a grip. That's the problem."
        "When they leave, Yuri doesn't say goodnight either. She looks at the place I was standing, not at me, and then she goes."
    else:
        "Natsuki is tying the last ribbon on the cupcake table. She's doing it carefully, with her tongue between her teeth, and then she steps back, and looks at it, and frowns because she can't tell if it's right. Yuri hovers behind her with a book held against her chest."
        y 2a "It looks lovely. Really. I think it's... it's good."
        n 1l "You always say that."
        y 1u "Because it's always true. Sorry."
        "They're both talking more quietly than I've ever heard them. It's as though the room's turned down their volume, a notch at a time. Natsuki's sentences are shorter. Yuri's trail off before the end."
        "When they say goodnight, they say it together, and neither of them quite finishes the word."
    hide natsuki
    hide yuri
    "I look at the door where they've gone out, and I could swear that the doorway is a little less deep than it was."

    show sayori 1a zorder 2 at t11
    "Sayori is on her own at the far end of the room, with the last box of decorations. She's got a roll of tape stuck to her sleeve and she hasn't noticed. She's humming."
    "I should leave. It's late and the festival's tomorrow. I stay."
    $ ch10_stayed_late = True
    s 4a "You're still here. I thought you'd gone. I was going to do the lanterns, but I keep forgetting where the string goes."
    mc "I can help."
    s 1k "I know. That's why I didn't ask. I was going to do it alone and have it be a surprise."
    "She's grinning, and she's exhausted, and I think both are real. I can see the shadows under her eyes, and the tape on her sleeve, and a fine tremor in her hands as she holds out the string."
    "We hang the lanterns together. She stands on the chair, and I hold it, and she hands me down the paper ones one by one. They glow a soft pink in the dusk."
    s 1a "Do you ever feel like someone's reading over your shoulder?"
    mc "What do you mean?"
    s 1x "Like... the room's a page. And somebody turns it when we aren't paying attention."
    "She says it lightly, tying a knot. It's the sort of thing she's always said, odd and sweet and sideways. It's only that this time, she glances up at the ceiling when she says it. Not at the lights. At whatever's above them."
    menu:
        "Say you feel it too.":
            mc "Yeah. I think I do. Sometimes."
            $ aware += 1
            $ attend("sayori", 1)
            s 4a "I knew it. Oh, that's such a relief."
            "She laughs and nearly falls off the chair. I catch her elbow. For a second we're both steadying each other, and she looks as light as a paper lantern."
        "Tell her it's just nerves. It's the festival.":
            mc "It's the festival. Everyone feels watched the night before."
            $ control += 1
            s 1l "Right. Yes. That's a good explanation."
            "She says it like she's taking a pill. It goes down, and it doesn't help."
        "Ask her who she thinks is reading.":
            mc "Who do you think is reading?"
            $ aware += 1
            $ noticed += 1
            s 1d "I don't know. Someone kind. Someone who... keeps turning back to the same page."
            "She doesn't look at me when she says it. She looks at me again, at last, and I think, a beat too late, that she meant someone else."

    "The last lantern goes up, and the whole room goes soft and pink. Then the door opens without a knock."
    show monika 1a zorder 2 at t33
    show sayori 1a zorder 2 at t31
    "It's Monika. She's carrying her jacket over one arm and she's not smiling. Not in the usual way. There's something very careful about her face, like a person carrying a full cup across a room."
    m 2b "I thought you'd still be here."
    "She doesn't say which of us she means. She walks into the lanterns' light, and I see that her hands are not quite steady either."
    m 1c "Sayori. I need you to give them back."
    s 1a "Give what back?"
    m 2a "You know. The shelf. The cup. Natsuki's blue book."
    "Sayori's smile doesn't move. Her eyes drift, very slowly, from Monika to me, and back."
    s 4r "I haven't taken anything. I only tidied."
    m 1c "It's not tidying. I know what it is. I know because I've done it before. A long time ago. I did it much worse."
    "It's very quiet. I'm not sure Monika meant to say that. Her hand has gone to her sleeve and is twisting the cuff."
    s 1x "Then you know it works. You know there's only one of him."
    m 2b "I know there's one of him. I also know there's a lot of people in this room who aren't him."
    "The words land strangely. Sayori frowns. Then she turns to me, with that wide bright smile, and says, in a voice like a bell, 'Tell her. Tell her it's fair.'"
    menu:
        "Take Monika's side. Say it isn't fair.":
            mc "It isn't fair. Monika's right. They're disappearing."
            $ ch10_stance = "share"
            $ attend("monika", 1)
            $ aware += 1
            s 1h "Oh."
            "Just that. A very small word. The lanterns dim, one at a time, from the corner furthest away."
        "Take Sayori's side. Say it's fine, it's only tidying.":
            mc "It's fine. She just tidied. It's fine."
            $ ch10_stance = "own"
            $ control += 2
            $ attend("sayori", 2)
            s 4a "See? He says it's fine."
            m 1c "He didn't say it. You did. You said it with his mouth."
            "I don't know what she means, but my stomach turns over like I've missed a stair."
        "Say you won't pick between them. Say you want everyone.":
            mc "I don't want to pick. I want all of you. Everyone."
            $ ch10_stance = "away"
            $ aware += 1
            s 1l "That's not an answer."
            m 2a "No. But it's an honest one."
            "Nobody says anything. For a second, the three of us stand under the lanterns, each looking at a different part of the room."

    call afr_meter_flash(1.0)
    "The lights flicker. A thin grey rectangle slides down from the top of the air, flickering and crooked, with rows of numbers scrawled across it in a font that's wrong for the world. Nobody turns it on. It's just there."
    show screen afr_meter(attention, True)
    "Sayori sees it first. She stares at it, and her face does something complicated. She doesn't look frightened. She looks like someone who's been shown their own handwriting."
    s 1g "There. You see? It's real. I wasn't making it up."
    m 2b "I see it."
    "Monika's voice is steady. Her knuckles are white. She says, very quietly, to the empty air above the lights, 'I'm sorry. I'm sorry. I did try.'"
    "I don't think she's talking to me. I don't think she's talking to either of us."
    hide screen afr_meter
    call afr_crack("There are four of them. There is only one of you. Choose.")
    show sayori 1x zorder 2 at t11
    "It's gone as soon as it's said. Monika is already looking at the floor. Sayori's smile is back, perfectly set."
    s 1a "Festival's tomorrow. We should get some sleep."
    "She says it brightly, and as though she's closing a book. Monika nods. I nod. We both go through the motions."

    scene bg residential_day
    with wipeleft_scene
    "Walking home, I realise I haven't heard a single car. The streetlights hum. The air tastes of cold metal and strawberries."
    "At my gate, Sayori's standing under her own porch light, with her hand raised. She's not waving. She's waiting."
    "She calls across the gap between our houses. Her voice is very clear, and small."
    s 1h "Whatever happens tomorrow, thank you for the biscuits. And the floor. And staying."
    mc "Sayori..."
    s 1a "Sleep well."
    "She goes in. The porch light stays on until I do."
    stop music fadeout 3.0
    return

# ---------------------------------------------------------------
# The night before. Window to window, across the gap.
# ---------------------------------------------------------------
label s10_night:
    scene bg bedroom
    with dissolve_scene_full
    play music t6
    "I don't sleep. At half past midnight I give up pretending, and I go and sit on the sill with the window open a hand's width, the way I used to when we were small and the gap between the houses was the most exciting distance in the world."
    "Her light is on. It's always on, I realise, on the nights that matter. She's never once told me to stop noticing."
    "The curtain moves. Then the window opens, all the way, and a pink-haired silhouette leans out with a blanket round her shoulders like a cape."
    s 1a "You're awake. I knew you'd be. I could feel you being awake, it's like a tiny hum."
    mc "I thought you'd be asleep."
    s 1l "I tried. I lay there and counted ceiling tiles. There are sixty-three. Did you know that? I'd never counted before. It's an odd number. I didn't like it."
    "Her voice carries across the gap, soft and clear, the way sound does at night. Down in the garden a fox goes through the hedge and neither of us says a word until it's gone."
    if s10_mum_talk == "promise":
        "I think about the gate, and the tin, and I think about what I promised. It sits in my chest like a swallowed pebble."
    elif s10_mum_talk == "asked":
        "I think about what her mother said at the gate, about someone so busy making sure nobody leaves that she doesn't notice if she does. It's a strange thing to hold up against a girl in a blanket."
    else:
        "I think about her mum's tea towel, slipping off her shoulder, and the small clear eyes she had when she let me off the hook."
    s 1b "Mum came, did you see? She turned up on Wednesday with the biscuit tin, which is hilarious, because I'd already used all the biscuits. I gave her a plate of... crackers. She said they were lovely. They were not lovely."
    mc "She seems like she loves you a lot."
    s 1l "She does. She really, really does. It's the worst. I mean it's the best. It's the... both."
    "There's a pause. She pulls the blanket tighter and leans her chin on the sill."
    s 1b "Can I tell you a story? It's an old one. It's about my dad. You can say no."
    menu:
        "\"Tell me.\"":
            mc "Tell me. I've got all night."
            $ attend("sayori", 1)
            $ s10_told = True
        "\"Only if you want to.\"":
            mc "Only if you want to. There's no rush."
            $ attend("sayori", 1)
            $ s10_told = True
            s 1a "I do. I think. I think I do."
        "\"You don't have to.\"":
            mc "You really don't have to. Not tonight."
            $ s10_told = False
            s 1l "No, it's okay. I think it'd be worse not to. Does that make sense?"
            "It doesn't, entirely. I nod anyway, because she can't see me nod in the dark, and she says thank you as if I'd said yes."
    s 1b "He left when I was thirty seconds old. Or a minute. Mum's never sure. She says he held me, and that he looked at me, and that he said, 'She's very small.' And then he said he was going to get some water."
    "She says it very evenly, as if she's reading it from the back of a box. Across the gap, I can see her hands, flat on the windowsill, pressed so hard that the knuckles have gone pale."
    s 1l "I used to think that was my fault. Not in a big, dramatic way. Just... a little quiet way. Like, if I'd been a bit less small, or a bit less loud, or I'd smiled sooner. Babies don't smile until they're six weeks. I've looked it up. I know I couldn't have. But part of me still thinks that if I'd been a better baby..."
    "I don't speak. I don't think there's anything I could say that wouldn't be too small."
    s 1b "So I got very good at being a good baby. And then a good girl, and then a good friend. And I got so good at it that people started staying. They did. They always stayed. And I thought, oh. That's how it works. You just have to be so good that they can't leave."
    s 1a "And then I met you. And you just... stayed. You didn't even have to be good at anything. You sat on the wall and ate my lunch. And I thought, what if it was never about being good?"
    "Her voice cracks on the last word, very slightly, like a plate with a hairline fracture."
    s 1l "But I still count them, you know. The people who stay. I can't stop. Every time you walk me home, I think: that's one more. It's like a bank balance. I know it's silly."
    menu:
        "\"It's not silly. But I'm not a number.\"":
            mc "It's not silly. But I'm not a number, Sayori. I'm not a tally on a wall."
            $ attend("sayori", 1)
            $ noticed += 1
            s 1b "No. No, you're not. You're, like, a hundred things at once."
            s 4a "Name three."
            mc "I'm... a bad cook. And a worse singer. And... someone who's staying."
            "She laughs, properly. It's a short, wet, astonished laugh, and it echoes a little off the house opposite."
            $ s10_night_reply = "number"
        "\"I'll stay. You don't have to count.\"":
            mc "I'll stay. You don't have to count."
            $ attend("sayori", 2)
            $ control += 1
            s 1l "Don't. Don't promise that. I'll keep it. I'll keep it forever."
            s 1b "I'm sorry. That's the wrong thing to say, isn't it? You say it and I make it so heavy."
            "She presses the blanket against her mouth. I don't know whether I've given her something or only made the debt bigger."
            $ s10_night_reply = "stay"
        "Say nothing. Just keep your window open.":
            "I don't say anything. I reach out, as far as I can, and open the window to its full extent, and hold the sash there with one hand, so she'll know I'm not going anywhere."
            $ attend("sayori", 1)
            s 1b "...Okay. Yeah. That's the best answer."
            "We sit like that for what feels like a very long time. The window frame digs into my wrist, and I don't move it."
            $ s10_night_reply = "silence"
    if keepsakes["sayori"]:
        $ s10_keep = keepsakes["sayori"][0]
        s 1a "Oh. Did you keep [s10_keep]? I saw it fall out of your jacket pocket on Tuesday. I wasn't going to say."
        "I pat my pocket. It's there. I don't know why that makes my eyes sting."
    "Somewhere a church clock begins to strike, softly, and neither of us counts the chimes."
    s 4a "Tomorrow's going to be good. I can feel it. Somewhere around my toes."
    "She says it with so much warmth that for a moment I believe her. Then the window glass between us flickers."
    call afr_meter_flash(1.2)
    "A thin horizontal line of static crawls down the pane, and when it passes, her face is there again, still smiling. But for half a second the smile has stopped being hers. I think it was only the shape of a smile, held up by something behind it."
    call afr_crack("She will not say it herself. You must.")
    "I blink and it's gone. She's waving, with the corner of the blanket, like a flag at the end of a very long day."
    s 1a "Night. See you at the festival."
    hide sayori
    "The light across the gap stays on. I watch it for as long as I can, and then I watch the ceiling, and I count the tiles. There are sixty-one. I don't like that either."
    stop music fadeout 3.0
    return

# ---------------------------------------------------------------
# Thursday: the dress rehearsal on the festival stage.
# ---------------------------------------------------------------
label s10_rehearsal:
    scene bg festival_stage
    with dissolve_scene_full
    play music t3

    $ s10_present = [g for g in girls if g not in left_girls]
    "The festival stage is a few pallets and a borrowed carpet, with a microphone stand that leans like a drunk. Ms. Hayashi's in the front row with a stopwatch and a cup of something she keeps pretending is tea."
    $ afr_cameo("english_teacher", "uniform", "neutral", "left")
    english_teacher "Three minutes each. If I hear the word 'journey', I will ring this bell. We'll go in the order on the programme, because I'm not a monster. Natsuki?"
    $ afr_cameo_hide("english_teacher")
    if "natsuki" in s10_present:
        show natsuki 1c zorder 2 at t11
        "Natsuki marches onto the carpet as though it's personally offended her. She reads her cupcake poem in a flat, furious voice, and gets to the end without once looking up. In the front row Ms. Hayashi writes something on a card and underlines it twice."
        n 1l "Don't. I know it's shaky. I'll fix it."
        mc "I thought it was good."
        n 4b "Of course you did. You were... you were the only one listening. That's a bias."
        "But she stands a fraction straighter as she goes down the steps."
        hide natsuki
    else:
        "Natsuki's name is called. She doesn't get up. She's in the second row with her arms folded, and she looks at Sayori as if the name had been said to annoy her."
    if "yuri" in s10_present:
        show yuri 1a zorder 2 at t11
        "Yuri holds the microphone with both hands, as though it might fly away. It takes her two attempts to start. When she does, her voice comes out low and clear, and the back of the room, which has been murmuring, goes quiet by degrees."
        "It's about a door in an old house, and a person on the stairs who never comes down. I think it's about her father. I'm fairly certain no one else in the room does."
        y 1u "Was it all right? I... I think I rushed the last line."
        mc "You didn't rush it. You slowed it down."
        y 2a "Oh. That's... what I meant, actually."
        hide yuri
    else:
        "Yuri's name is called. She stays in her seat, book closed, and she is looking at me, not at the carpet."
    if "monika" in s10_present:
        show monika 1a zorder 2 at t11
        "Monika runs the whole rehearsal from the wings, with the clipboard on her arm. She cues each speaker with a nod and a hand signal, and she never misses one. When it's her turn, she reads for exactly three minutes, down to the second, and her voice never wobbles."
        m 1b "Perfect timing, thank you. I'd like to do it again, if nobody minds. I think the second verse could land harder."
        "She does it again. It is, if anything, better. I clap, and so does Ms. Hayashi, and Monika receives it with a nod that's slightly too well-judged."
        hide monika
    else:
        "Monika doesn't take the clipboard. She stands at the side of the stage with empty hands, and she watches me, and she does not help."
    if left_girls:
        call afr_left_cling("sayori")
    show sayori 1a zorder 2 at t11
    "Sayori goes last. She walks up with a folded sheet of paper in her hand. It's the same paper. She unfolds it, looks at it for a long time, and refolds it."
    s 1a "Actually, I'd like to do the real one tomorrow. I'm going to... keep this one a surprise. Even from myself."
    english_teacher "A courageous choice. Don't be late."
    "She grins, and she gives the whole stage a small salute, and I think I see what I'm looking at. She hasn't decided whether to read it."
    if s10_window == "stage":
        "I know, because last night I told her to read it. I hope I wasn't wrong."
    elif s10_window == "me":
        "I know, because last night she told me the boy at the window was me. I hope I didn't just give her something she can't bear to say aloud."
    else:
        "I know, because last night I told her to keep it back. I'm no longer certain that was a kindness."
    if neglect["sayori"] >= 3:
        "As the rehearsal breaks up, a second teacher passes me in the wings, the quiet one with the lanyard. She says in my ear, \"She hasn't taken her eyes off you in an hour, you know. Might want to say something before she wears a hole in your jumper.\""
        "I turn. Sayori's standing at the foot of the steps, perfectly still, watching me. When our eyes meet she waves, and the wave goes on too long."
    hide sayori
    stop music fadeout 2.0
    return
