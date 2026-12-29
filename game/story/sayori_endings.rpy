# Sayori: the endings added in the ending plan (docs/endings_plan.md), and her three meta endings.
# Played from afr_final("sayori", answer) in endings.rpy. Her earlier endings stay in route_sayori.rpy.
# Nothing here shows or describes harm to herself. Her low days are shown as heaviness and as the habit of laughing first.

# ---------------------------------------------------------------
# Answer A, share, when control has taken over: the lines that used to sit in chapter 11.
# ---------------------------------------------------------------
label sayori_dark_bridge:
    "She smiles, and it's the right smile. Somehow, I know it's not for what I said."
    s 4a "That's what he'd say."
    "She's talking about someone else. She isn't talking to me."
    return

# ---------------------------------------------------------------
# GOOD 2: The Window Across. Answer B, earned.
# ---------------------------------------------------------------
label ending_sayori_good2:
    $ g2_kept, g2_broke = afr_promise_totals()
    show sayori 1g zorder 2 at t11
    "She doesn't smile straight away. I think that's how I can tell she's listening, and not just receiving something."
    s 1g "Is that what you want? Or is it what you think I need?"
    "She asks it plainly. It isn't the bright voice. It's the low one, the one she keeps under the bow, and I've only heard it a handful of times."
    mc "Both, probably. I can't tell them apart yet. I'd like to find out with you, not instead of you."
    s 1h "Not instead of me."
    "She turns the words over like a coin, checking both sides."
    s 1x "Okay. Then I'm going to say yes. And I'm going to say something else after it, and you have to let me finish."
    mc "I'll let you finish."
    s 1l "It isn't none of them. It's only not today. I don't want it to be a rule where somebody gets rubbed out. I want it to be a Tuesday where today it's you, and on the other Tuesdays it's whoever it is."
    "She says it carefully, as if she's reading it off the inside of her own hand. She's been practising. I'm fairly sure she practised it in the bath."
    s 4a "Not none. Just not today. Is that allowed?"
    mc "I think that's the only version I could keep."
    "She laughs, and it isn't late. It lands exactly where the joke was."
    scene bg sayori_kitchen
    with dissolve_cg
    play music t2
    "Her kitchen smells of toast and of the wet-coat smell a house gets after rain. Aiko is at the table with her glasses pushed up into her hair, doing a crossword and not doing it very hard."
    $ afr_cameo("sayori_mum", "home", "neutral", "right")
    show sayori 1l zorder 2 at t11
    s 1l "Mum. Can I tell you something? I don't think I can do it with a smile on, so I'm sorry about my face."
    sayori_mum "You have always been allowed your face."
    "Sayori sits down. She doesn't take a biscuit. I've never seen her sit at that table without taking a biscuit."
    s 1h "I haven't been okay for a long time. I've been really, really good at it."
    "Aiko puts the pen down. She does it slowly, the way you put down something that might go off."
    sayori_mum "I know, love. I've been waiting for you to say it first. I didn't know how to ask without you laughing at me."
    s 1k "I would have, though. I'd have laughed."
    sayori_mum "That's all right. I'd have waited till you'd finished."
    "She doesn't cry, not then. She reaches over and straightens Sayori's bow, which was perfectly straight, because she needs to touch something."
    sayori_mum "There's a doctor. Dr Okada, on the corner, with the plant in the window. I rang on Thursday, in case. You don't have to go. I only wanted it written in the diary so it was there if you wanted it."
    s 1g "...Can he come? Not into the room. To the car park."
    "She isn't looking at me. She's asking the table."
    mc "I'll sit in the car park. I'll bring something to read."
    sayori_mum "He can bring a biscuit. I'll pack him one. He doesn't get to bring nothing."
    if g2_kept > 0 and g2_broke == 0:
        "I think of the promises. A handful of small ones, made on days when she needed one more reason to open the door. I kept every one. I didn't do it to be good. I did it because it was the only thing I could think of that was the same size as what she'd given me."
    $ afr_cameo_hide("sayori_mum")
    hide sayori
    scene bg sayori_room
    with dissolve_cg
    "Evening. Her bedroom window and mine face each other across the gap, and for the first time since the loop began, both are open at once."
    "The air coming across is damp and green, and it smells of her mum's washing. Somewhere below, a tap runs and stops."
    show sayori 1a zorder 2 at t11
    s 1a "Rule. One worry each, out loud, then snacks. You first."
    mc "That the Tuesday won't move."
    s 1x "Mine's that it will. I think we've got opposite worries. Isn't that useful?"
    "She leans out and holds up a biscuit between two fingers. She throws it. I miss it completely, and it goes into the hedge."
    s 4a "That was a very good throw. I don't want to hear anything about the catch."
    "We're both laughing. It's the right laugh. There's a late bit in the middle where she remembers to, and then she stops having to remember."
    "The others are in their own lit windows in their own streets. I haven't forgotten them. I'll see them tomorrow, in the proper way, in the proper amount."
    s 1h "Hey. Look at the date, in the shop window. Can you see it from there?"
    "I can. The numbers are small and orange, and they hold still. We both watch them until we're sure."
    "It's Tuesday. It's the last Tuesday. After it, with a small, ordinary click like a catch settling, it is Wednesday."
    call afr_end("The Window Across")
    return

# ---------------------------------------------------------------
# DARK 2: Everything I Know. Answer A (after control) or B, with the others cold or the fourth wall thin.
# ---------------------------------------------------------------
label ending_sayori_dark2:
    $ e_s = attention["sayori"]
    $ e_n = attention["natsuki"]
    $ e_y = attention["yuri"]
    $ e_m = attention["monika"]
    show sayori 1a zorder 2 at t11
    "Sayori hears me out with her hands folded in front of her, and waits until I've finished."
    s 1a "Okay."
    "It arrives on time. That's what's wrong with it. Every other smile of hers has been a half-second behind, and this one is dead on the beat."
    s "I knew you'd say that. Don't look like that, it isn't a bad thing. It's only that I always know. I've got really good at knowing."
    scene bg sayori_house_out
    with dissolve_cg
    play music t2
    "We walk home. She talks the whole way, lightly, about nothing, and I notice she never once looks at where she's putting her feet. She knows where the kerb is."
    "My phone buzzes before I've reached the gate. I haven't thought of her yet. I think it, then, in the half-second after."
    "The message says: You were about to look at my window. Go on."
    "Her window is lit. I look. She's standing in it, and she lifts a hand, and she's smiling, and she must have run."
    scene bg sayori_room
    with dissolve_cg
    "That night I wake at three, and her window is lit. I wake at five, and it's lit. I stand at mine in the grey, and she's there, sitting upright with her hands in her lap, facing me."
    "She isn't doing anything. That's what I can't get past. She isn't reading or writing or crying. She's attending."
    call flicker
    "The next day she brings me a notebook. It's the pink one, with the strawberry on the cover. It has columns, in her round, careful handwriting, ruled with a ruler."
    show sayori 1g zorder 2 at t11
    s 1g "I don't want you to feel watched. I want you to feel looked after. They're not the same thing, I know. But I've only got the one pair of eyes, and I wanted to use them on you."
    s 1h "I counted. Not to be mean. It's just that if I don't count, I don't know where I stand."
    "She turns it round so I can read it. Four names. A number under each, in minutes."
    call afr_meter_flash(1.0)
    "Natsuki, [e_n]. Yuri, [e_y]. Monika, [e_m]."
    "Her own column is last. She hasn't written a number there. She's drawn a very small, very neat box."
    s 1k "Yours is the biggest one, of course. You gave yourself to me. I just wanted you to see what I could see. How much there was, and how nobody else had very much of it."
    call afr_crack("I counted you.")
    play music t7
    "The next morning, I step out of my front door and I don't need to cross the gap."
    "There isn't a gap. There's the front door of her house, six inches from mine, the paint the same green. The hedge, where the biscuit went in, has grown across the space like a wall that's decided to be a corridor."
    "Her mum opens the door before I've knocked."
    $ afr_cameo("sayori_mum", "home", "happy", "right")
    sayori_mum "She's been waiting for you. She's so glad you're home."
    "Aiko is smiling. It's a warm smile, with all the right lines in it, and none of it reaches the part of her face that makes a smile mean anything. Her hands are folded. They've been folded for some time."
    sayori_mum "Isn't it nice, when everything's where it should be?"
    $ afr_cameo_hide("sayori_mum")
    scene bg club_day
    with dissolve_scene_full
    play music t7g
    "School isn't the same either. I go to the club room, because I can't think what else to do with my feet."
    "There's one chair. There was, once, a ring of them. I can see the pale circles on the floor where the others stood, and the scuffs where somebody dragged them out, carefully, one at a time, so as not to scratch the boards."
    "The register is on the desk. I open it. It has one name in it, written over and over down the whole length of the page, in a hand I'd know anywhere, with a little heart over the i."
    show sayori 4a zorder 2 at t11
    s 4a "I tidied. I'm sorry it took so long. I wasn't sure you'd want me to."
    mc "Where are they?"
    s 1a "Somewhere they can't be counted."
    "She says it as sweetly as she says everything. She waits, hands behind her back, for me to be pleased."
    s 1g "I don't mind that you're frightened. It's very natural. I was frightened, too, for ages, and then I did something about it, and now I'm not."
    "The room dims by one level. The clock above the door stops, then goes backwards to the hour, and is quiet."
    s 1x "It's Tuesday. It'll always be Tuesday, now. That's the nicest part. Nothing can be lost on a day that doesn't end."
    call afr_end("Everything I Know")
    return

# ---------------------------------------------------------------
# HIDDEN GENTLE: An Ordinary Morning. Answer A, and the week was kind.
# ---------------------------------------------------------------
label ending_sayori_hid_a:
    $ ho_keep = keepsakes["sayori"][0]
    $ ho_poem = afr_heard("sayori")
    show sayori 1a zorder 2 at t11
    "She doesn't say anything for a moment. She looks at me, and then at the ceiling, and then, very slightly, she lets her shoulders down."
    s 1a "Oh. Is that all? We just... do that?"
    mc "I think so. I think that's all it is."
    s 4a "I thought it'd be harder. I'd got ready for harder."
    scene bg residential_day
    with dissolve_cg
    play music t2
    "It's a Tuesday. I don't mean it's the Tuesday. I mean it's an ordinary one, with a thin sun and a dustbin lorry two streets away, and nobody has had to be clever about anything."
    "Her front door is open. Aiko is on the step in her dressing gown, with a mug, doing nothing in particular at the weather."
    $ afr_cameo("sayori_mum", "home", "happy", "right")
    sayori_mum "Morning, you two. Don't run. You've got ten minutes, and the bus is always late on a Tuesday."
    "Sayori hugs her. It's a quick, absent-minded hug, the sort you give someone you'll see again at teatime."
    $ afr_cameo_hide("sayori_mum")
    "On the way, she doesn't count anything. I notice because I'm waiting for it: the lampposts, the cracks, the minutes. She walks straight past a magpie and doesn't salute it."
    scene bg club_day
    with dissolve_scene_full
    "The club room's full. It isn't any particular fullness. It's the sort you get when the people have simply come, and sat where they usually sit."
    show sayori 1a zorder 2 at t41
    show natsuki 1c zorder 2 at t42
    show yuri 1a zorder 2 at t43
    show monika 1a zorder 2 at t44
    "Natsuki is perched on the windowsill with her arms folded, pretending she hasn't been watching the door. Yuri has a book open on her knee and hasn't turned the page."
    n 1c "You're late. You're always late. It's like you do it to see me annoyed."
    y 1a "You're not late. You're exactly on time. Natsuki was just early."
    m 1a "Tea's in the pot. Nobody's allowed to be clever before the second cup."
    s 4a "I'll get the biscuits. I put them somewhere safe. I'll remember where in a minute."
    "None of them looks at me as if I'd done something. That's the lovely, strange part. I came in the way you come into a room you belong in."
    if ho_poem:
        $ ho_title = ho_poem["title"]
        "On the corkboard, between the festival rota and a flyer for a bake sale, somebody has pinned a page. It's Sayori's: [ho_title]. Nobody has made a fuss. It's just up, with a drawing pin, like a thing that deserves to be."
    "I'm still carrying [ho_keep] in my coat pocket. I take it out to look at it. Sayori sees, and doesn't say a word, and goes pink to the tips of her ears."
    s 1x "You kept it."
    mc "I'd have been a bit offended not to."
    "That's all. We drink the tea. Natsuki steals the last biscuit. Yuri reads a line aloud and is argued with, gently. Monika writes something in the register and, for once, doesn't look as if she's checking it against anything."
    "On the way home, a boy I've never seen holds the door of the corner shop for me and nods as though we've met. We haven't. I let him. I let it be a thing I don't know the answer to, and it's a good, warm, ordinary thing to leave alone."
    "That's the whole day. It's the best one I've had."
    call afr_end("An Ordinary Morning")
    return

# ---------------------------------------------------------------
# HIDDEN DARK: Nobody Left To Be Jealous Of. Answer B, control high, others gone, Possessive Bad seen.
# ---------------------------------------------------------------
label ending_sayori_hid_b:
    show sayori 1a zorder 2 at t11
    "Sayori goes very still beside me, the way she does when she's afraid of spilling something."
    s 1a "Just us."
    "She says it as if she's trying out the shape of a new word. She doesn't ask me to repeat it."
    s 4a "I'd wondered whether you would. I didn't let myself hope. Hoping's a very loud thing to do, in a small room."
    scene bg club_day
    with dissolve_cg
    play music t2
    "It's the club room. It's the same, and it's wrong the way a photo is wrong when it's been printed from the wrong negative."
    "There are two chairs. They're the only chairs. They face each other across a desk with nothing on it, and the shelves along the wall are bare and dusted, and there isn't a mark on the wall where a poster has been."
    "I say Natsuki's name. It doesn't come out as a word. It comes out as a breath with a shape in it, and then the shape goes."
    "I try Yuri. I try Monika. The air in my mouth just stops, politely, like a door someone's holding."
    s 1a "Don't strain yourself. It doesn't hurt, it's just that there isn't anything there."
    mc "Sayori. Where are they?"
    s 1g "Who?"
    call flicker
    "She asks it kindly, honestly, with her head on one side. There isn't a flicker of effort in it. She means it."
    "I look at her. I look at the smile, which hasn't been late once since I came in. It hasn't been late since she stopped needing to count."
    call sayori_hid_b_slot
    s 1a "Isn't it quiet? I didn't have to count anything. I woke up and there was only one number, and it was the same as yesterday."
    s 4a "I'm not jealous of anyone. Do you know how long it's been since I wasn't? It's like taking off a coat I didn't know was wet."
    "She sits down in her chair. After a moment, because I can't think of what else a body does, I sit in mine."
    "There's a folded cupcake wrapper in my pocket. I take it out. It's been folded so many times it's the size of a coin. I don't know whose it was. I know it was somebody's."
    "I know there was a cup of tea, once, that I didn't pour, and that it was still hot."
    "I put the wrapper back. I don't say anything. She is so happy."
    s 1a "It's Tuesday, you know. It's going to keep being Tuesday. That's all right, isn't it? We don't need any other days."
    mc "No."
    "I say it because her face is waiting for it. And the awful thing is that in her eyes, in that moment, it's true, and I can feel it settle in me like warm water."
    call afr_end("Nobody Left To Be Jealous Of")
    return

# A place for a harder version of what became of the others. It is empty on purpose:
# the user writes it. Whatever is put here plays between "Who?" and "Isn't it quiet?".
label sayori_hid_b_slot:
    return

# ---------------------------------------------------------------
# META: three endings, chosen by what you did (plan section 3). There is no menu. He answers as himself.
# ---------------------------------------------------------------
label sayori_meta_open:
    "I don't answer through him. I answer."
    show sayori 1g zorder 2 at t11
    s "...Oh."
    s 1h "Your voice is different without him in front of it."
    s "I've been jealous of you. You can leave. You have a whole outside to leave into."
    return

# Never changed girl: the next one.
label ending_sayori_meta_steady:
    "I haven't gone anywhere. That's the one thing I can say with a straight face. From the first Tuesday, it was her chair I came back to."
    call sayori_meta_open
    "I know what I'm going to say. It's the only kind of promise I've ever been able to keep, and I've been keeping it a day at a time."
    mc "I'll come back."
    s 1k "You can't promise that for all of the times."
    s 1x "You can promise it for the next one, though."
    "She writes NEXT on the board and underlines it. It's the only date there."
    call sayori_after("next")
    call afr_end("Meta: The Next One")
    return

# Changed girl at least once: she knows you went away.
label ending_sayori_meta_crossed:
    "She looks at me for a long moment, the way you look at a door you've watched someone else walk through."
    "She knows. She doesn't say it, not at first. She knows I went, and she knows that I came here afterwards, and that those aren't the same as never having gone."
    call sayori_meta_open
    "I can't give her the clean version. There isn't one. I went. The honest answer has to have that in it, or it's a different answer to a different boy."
    mc "I can't promise that."
    s 1h "Thank you for not making one up."
    s 1a "Then I'll have today properly, while you're looking."
    "She smiles. It arrives on time. She holds it until the window goes dark."
    call sayori_after("looking")
    call afr_end("Meta: While You're Looking")
    return

# The fourth wall is thin: she asks what she'd want if you weren't watching.
label ending_sayori_meta_quiet:
    "The room hums. It isn't a sound. It's the thinness of the walls, the feeling that if I leaned on one I'd find something behind it, and that the something is leaning back."
    call sayori_meta_open
    "I've noticed too much, for too long, to make a promise. I ask the other thing, the thing nobody has ever asked her, in any of the Tuesdays."
    mc "What would you want, if I weren't watching?"
    "She thinks for so long that the screen dims."
    s 1x "A morning I didn't have to be good at."
    call afr_crack("Close the game gently, okay?")
    call sayori_after("quiet")
    call afr_end("Meta: A Quiet Morning")
    return
