# Natsuki: the endings added in the ending plan (docs/endings_plan.md), and her three meta endings.
# Played from afr_final("natsuki", answer) in endings.rpy. Her earlier endings stay in route_natsuki.rpy.
# Her father is never shown doing anything. He is a voice and a car and a door. The dark endings are confinement and silence, off the page.

default n11_counsellor = False

init python:
    # Good 2 needs you to have stood with her at the gate. Dark 2 needs the father to have appeared in the route.
    # Hidden gentle needs the counsellor thread to have been picked up, and all four girls still at the club (the meal scene seats all four).
    afr_extra_conds[("natsuki", "good2")] = lambda: n11_gate in ("stood", "fetched")
    afr_extra_conds[("natsuki", "dark2")] = lambda: n11_gate != ""
    afr_extra_conds[("natsuki", "hid_a")] = lambda: n11_counsellor and not left_girls

# ---------------------------------------------------------------
# Answer A, share, when control has taken over: the lines that used to sit in chapter 11.
# ---------------------------------------------------------------
label natsuki_dark_bridge:
    "She smiles, and it's the most beautiful smile I've ever seen on her. And I think it's not quite for me. I think it's for the card in her hand."
    n 1l "That's what you'd say. I wrote it. I wrote that one down."
    return

# ---------------------------------------------------------------
# GOOD 2: Six O'Clock Light. Answer B, earned.
# ---------------------------------------------------------------
label ending_natsuki_good2:
    $ ng_kept, ng_broke = afr_promise_totals()
    show natsuki 1g zorder 2 at t11
    "She doesn't answer straight away. She looks at the cards in her hand, the four little index cards, and then she puts them face down on the desk, one at a time, as if she's laying out a hand she's decided not to play."
    n 1g "That's the second time you've said it. The 'only me'. The first time I liked it too much."
    mc "I meant it both times."
    n 4b "I know you did. That's, that's why I'm going to be difficult about it."
    mc "Difficult how?"
    n 1l "I'm going to say yes. And then I'm going to make you promise something stupid. It's the opposite of what I'd have asked for a month ago. Don't laugh."
    n 5s "I want you to go to the others. Not leave me. Just... go to them. Sit at a table with Sayori and be bad at her jokes. Let Yuri give you a book you won't finish. I'd rather have you some of the time and not afraid, than all of the time and counted."
    "She says it fast, with her eyes on the shelf, like someone running at cold water."
    mc "That's an odd thing to ask for, if you want me."
    n 1c "I know it's odd. That's why it's mine, and not something I copied off somebody who left."
    scene bg natsuki_kitchen
    with dissolve_cg
    play music t2
    "It's six o'clock on a Saturday morning, and it's the first time I've been in her kitchen when the light's just coming, a pale lemon colour on the lino, and the kettle ticking as it cools."
    "I've been here before. I've never been given a key before."
    "She's standing by the kettle in her socks, one hand flat on the counter, not quite looking at me."
    show natsuki 1a zorder 2 at t11
    n 1a "It's not a big deal. It's a key. It's the one for the back door, the one that sticks, so you've got to lift the handle as you turn it. I had it cut at the place by the station. It was three pounds fifty."
    mc "Natsuki."
    "Her ears have gone red. She's glaring at the kettle as if it said something."
    n 4c "Don't. If you make it a thing I'll take it back. It's the kitchen, that's all. It's the one room in here where I always know what's going to happen next. And I... want you to have it. Obviously. Whatever."
    "I close my hand around it. It's warm from hers."
    n 1l "If it's bad. If there's a night. You don't ring the front. You come round the back, and you lift the handle, and you turn it. And you sit at this table until six, and nobody has to say anything. That's the deal."
    mc "Okay."
    n 5g "And you don't try and fix it. Everybody who finds out wants to fix it. They arrive with a plan and a folder, and by the end I've got three people's plans and nobody's sat down."
    mc "I won't fix it. I'll just be at the table."
    n 1a "Yeah. That. That's the whole job."
    scene bg corridor
    with dissolve_scene_full
    play music t6
    "The counsellor's door is the one at the end of the first-floor corridor, between the stationery cupboard and the fire exit. It has a laminated sign with a sunflower on it, which is almost funny, and nobody has ever once gone in without checking the corridor first."
    "Natsuki is already waiting a little way along from the door, holding her bag in front of her in both hands, like a shield."
    show natsuki 1g zorder 2 at t11
    n 1g "I made the appointment myself. I want that on record. Ms. Hayashi said she'd ring, and I said no, I'd ring, and I stood in the phone box by the chemist for ten minutes before I could dial."
    mc "I'll wait out here."
    n 4b "You don't have to wait the whole time."
    mc "I know I don't."
    n 1c "...Fine. But don't sit right outside the door. That's creepy. Sit down the corridor, by the radiator, and look at your phone like you're not waiting."
    "She goes in. The door closes without any noise, which means somebody's held the handle. I go and sit by the radiator and look at my phone like I'm not waiting."
    "It's forty minutes. I read the same message four times. A first-year goes past and looks at me with polite worry. I look like somebody sitting outside a vet."
    "When the door opens, she comes out slowly. Her eyes are red, and she's holding a leaflet, and she's very, very tired in a way that doesn't look like it hurts. It looks like something's been put down."
    show natsuki 1l zorder 2 at t11
    n 1l "She didn't say anything clever. I kept waiting for the clever thing. She just wrote down what I said, and then she read it back, and it sounded like it had happened to somebody."
    n 5g "That's all. It sounded like it had happened to somebody. I've been walking around inside it like it was just the weather."
    scene bg residential_day
    with dissolve_cg
    play music t2
    "On the Sunday we take her mum's magazines to the charity shop. There are eleven boxes of them in the box room, dated back to a year she doesn't want to say."
    "I'd have guessed she'd throw them away. I'd have guessed she'd carry them to the canal. She doesn't. She puts them in the boot of the neighbour's car, and she lets the woman behind the counter count them, and she signs the little form."
    show natsuki 5s zorder 2 at t11
    n 5s "Somebody can have them. Somebody who wants to look at the recipes. They're good recipes. She wasn't a bad cook. I'd forgotten that. I'd made her into someone who was only bad at one thing."
    "She doesn't cry. She tucks one back into the box, a cake on its cover, and then takes it out again and puts it in her bag. Just that one."
    mc "Thanks for letting me come."
    n 1a "Thanks for..."
    "She stops. I watch her do it: she hears the word coming out of her own mouth, a plain one, with nothing sharp tied to it, and she opens her hand like she's going to catch it and put it back."
    n 5s "No. Hang on. I said it. It counts. I said it and I didn't say it like it was a joke. That's. That's a whole entire thing, don't look at me."
    mc "I'm looking at the pavement."
    n 1c "Good. Keep looking at the pavement. It's a good pavement."
    "The light's low and gold. She walks on the inside, away from the road. I realise she's been doing it for weeks and never once said."
    call residual
    call natsuki_after("good")
    call afr_end("Six O'Clock Light")
    return

# ---------------------------------------------------------------
# DARK 2: The Locked Pantry.
# ---------------------------------------------------------------
label ending_natsuki_dark2:
    show natsuki 1c zorder 2 at t11
    "She isn't angry. That's the first thing, and it's the worst thing, because I've braced for angry and she hasn't brought any."
    n 1c "You can't go home on your own. Not tonight. It's late, and it's dark, and there are people about who aren't safe."
    mc "It's half past five, Natsuki."
    n 1g "It gets dark fast."
    scene bg natsuki_kitchen
    with dissolve_cg
    play music t2
    "Her kitchen is warm. That's what I'll tell myself afterwards, when I'm trying to work out where it went wrong: it was warm. It smelt of butter and vanilla and the sugar she burns on purpose to get the edges brown."
    "There's a quilt on the chair. I haven't seen it before, a patchwork one with a thread hanging off the corner. There's a bowl of soup. There's a cupcake on a saucer, with a face on it, and the face is smiling."
    "She's at the stove with her back to me, stirring something that doesn't need stirring."
    show natsuki 1a zorder 2 at t11
    n 1a "Sit. Eat. Don't talk with your mouth full. I made enough for two. I always make enough for two now, I don't know why, it's just a habit."
    "I eat the soup. It's good, which is the sort of thing you notice when everything else has gone slightly strange."
    n 4c "You can stay. You could just stay. It'd be easier, wouldn't it? You wouldn't have to decide anything. Nobody'd ask you for anything you couldn't give."
    mc "I've got to be at school in the morning."
    n 1c "I'll write a note. I'm good at your handwriting. I've looked at your handwriting a lot."
    "She says it very lightly. I don't think she knows it's a strange thing to say, because she says it so warmly, and she's been so careful for so long to be warm about the right things."
    scene bg natsuki_living
    with dissolve_scene_full
    play music t7g
    "Day two. Or it's still day one. There's no clock in the living room, and I realise that I haven't seen one anywhere in the house. She's taken them down. The shape of the one in the kitchen is paler on the wall."
    "The curtains stay closed. She says it's because of the sun on the telly. There's no sun on the telly. There isn't a telly any more, only a table with a stack of her manga on it, squared off so tidily it looks like the spines have been ironed."
    "She's perched on the arm of the sofa when I look round, very still, with a volume open on her knee that she isn't reading."
    show natsuki 4c zorder 2 at t11
    n 4c "You're not bored. You can't be bored. I've got all of them here, every volume. We're on volume nine. You said you liked the one with the cat."
    mc "I do. I'd like to go and see Sayori, though. Just for an hour."
    n 1l "Why?"
    "It isn't a challenge. It's a real question. She wants the real answer, and she's got her pen ready, and I think she's going to write it on a card."
    mc "Because she's my friend."
    n 1g "I'm your friend."
    mc "You are. You're not my only friend."
    n 1c "No. But I'm the one who's here."
    "The pantry door is behind her. It's the old kind, wooden, with a hook and eye up high where a child couldn't reach. I've never seen it open. She keeps looking at it, and then at me, and then at the door, and I think I understand what she's doing. I think she's counting the doors."
    scene bg natsuki_kitchen
    with dissolve_scene_full
    play music t6
    "It's night, and there's a car outside. I think I know the sound. She's described it to me, in pieces, without looking at me. A particular engine that idles too long."
    "She goes still. Her whole body does it, the way a rabbit freezes at the edge of a field. And then, very slowly, she wipes her hands on a tea towel and she walks to the front of the house, and I hear her do something I never thought I'd hear. She slides the chain across."
    $ afr_cameo("natsuki_dad", "home", "neutral", "right")
    natsuki_dad "Natsuki. Open the door, please."
    "He sounds so reasonable. He always sounds so reasonable."
    show natsuki 1c zorder 2 at t11
    n 1c "No. It's late. Go home."
    natsuki_dad "It is home. I'd like to come in."
    n 4w "I'm eighteen. I've got somebody here. You're not coming in."
    "She says it without a wobble. It's the steadiest I've ever heard her. A long silence. The engine. The door-handle tries once, and gives up."
    natsuki_dad "I'll come back tomorrow, then. When you've had time to think."
    $ afr_cameo_hide("natsuki_dad")
    "The car goes. She stands at the chain for a long while, with her forehead against the wood. I think she's shaking. I go to touch her arm, and she turns round and she's smiling, and the smile is the wrong shape for her face."
    n 1a "See? That's why. That's why you can't go. He knows you're here now. You'd be out there, on the street, and he'd..."
    n 1l "It's safer in here. It's the safest place there is. I made it that way. I made it so it's the one place where nothing happens that I didn't choose."
    "I think she means it. I think that's the heart of it. I don't think she's doing this to me. Maybe she's doing the only thing she was ever shown, the one time anyone tried to keep her safe: locking the door and calling it love."
    "I look at the back door, the one with the handle that sticks. The key isn't in it. I don't ask where it's gone."
    n 1g "Don't look at it like that. It's not for you. It's for everybody else. You're not locked in. You're locked with."
    "I can hear the hum of the fridge. There's a cupcake on the table with a face on it, and the face is smiling, and the face is the only thing in the room that doesn't know."
    "The days don't have names after that. The soup is always warm. The notes arrive at the school, in my handwriting, and nobody questions them, because it's a very good copy."
    call afr_crack("Safe. Safe. Safe. Safe.")
    "On the shelf by the door, there's a row of jars. Each one has a card taped to it. The first has the name of Sayori, and then Yuri, and then Monika, and then, at the end, a jar that's still empty, with a card that says only: stay."
    call afr_end("The Locked Pantry")
    return

# ---------------------------------------------------------------
# HIDDEN, gentle: Four Plates. Answer A, kept promises, her keepsake, her poem heard, the counsellor thread picked up.
# ---------------------------------------------------------------
label ending_natsuki_hid_a:
    $ nh_keep = keepsakes["natsuki"][0]
    $ nh_poem = afr_heard("natsuki")
    show natsuki 1a zorder 2 at t11
    "She doesn't ask me to say it twice. She looks at the cards in her hand, and then at me, and then, with a short, businesslike nod, she tears the four of them in half and puts the halves in the bin."
    n 1a "Those were stupid. They were a stupid system. I'd have got there eventually without them."
    mc "You might have."
    n 5s "Shut up. I would've."
    scene bg club_day
    with dissolve_scene_full
    play music t2
    "On the Monday there's a smell in the club room that doesn't belong in a school. It's garlic and spring onions, and the sharp, bright smell of the ginger you can only get from the shop on Bridge Road."
    "She's set up on the long desk with two borrowed camping stoves and a rice cooker that's been smuggled in under a coat. There are four plates, mismatched, the white ones from the staff room and a blue one with a chip, and she's put out four pairs of chopsticks in a jar."
    show natsuki 1c zorder 2 at t11
    n 1c "Don't make a face. It's not a thing. I've had a lot of leftover rice, and nobody should eat Yuri's microwave noodles again. I'm doing it in front of everyone. I'm not hiding it. I've decided."
    "She's decided. It's the way she says it, a bit too loudly, as if she's reading a notice she's pinned on herself."
    show sayori 1a zorder 2 at t41
    show yuri 1a zorder 2 at t43
    show monika 1a zorder 2 at t44
    "They arrive one at a time, and she's ready for each of them. Sayori comes in saying her name like a song, and stops dead and puts both hands on her cheeks. Yuri hovers in the doorway as if she can't tell whether it's allowed. Monika looks at the stove, and then at Natsuki, and doesn't say anything clever at all."
    s 1a "You made lunch. For the club. Natsuki, that's... I think that's the nicest thing anyone's done for us in ages."
    n 4b "It's rice and eggs. It's nothing. Sit down before it goes cold."
    y 1a "It smells... it smells wonderful. I'm sorry. I mean thank you. I mean..."
    n 1c "Just say thank you. It's not hard. Everyone keeps telling me it's not hard."
    "Monika's smile arrives half a second late, and when it does, it's the real one."
    m 1a "Thank you, Natsuki. Really. I mean it."
    "She serves them herself, lifting each helping across with a spoon, tipping the rice into a dome with the back of the ladle. There's a cat face made of nori on top of mine, and it's lopsided, and she tells me not to say anything about it."
    "We eat. It's loud. It's a perfectly ordinary lunch, with somebody spilling soy sauce on a notebook and somebody else laughing at a joke that wasn't a joke. For a quarter of an hour nobody is counting anything."
    n 1l "Right. Poem. I said I'd do it, so I'm doing it. Don't any of you dare clap before I've finished."
    if nh_poem:
        $ nh_title = nh_poem["title"]
        "She takes a folded page from her blazer pocket. It's creased from being carried about. She doesn't go and stand by the shelf, and she doesn't read it to the floor. She stays where she is, in the chair, with her plate in front of her, and reads out '[nh_title]' in a clear, slightly cross voice."
    else:
        "She takes a folded page from her blazer pocket. It's creased from being carried about. She doesn't go and stand by the shelf, and she doesn't read it to the floor. She stays where she is, in the chair, with her plate in front of her, and reads it out in a clear, slightly cross voice."
    "It's short. She gets through it without stopping. Nobody claps, because she told them not to, and the silence afterwards is the nicest sound I've heard in that room."
    s 1a "That's... oh. It's yours. It's all yours. You can tell it's yours."
    n 5s "I know it's mine. I wrote it."
    "She says it as if she's scolding herself. She's pink to the ears. And she doesn't put it back in the cupboard. She props it up against the jar of chopsticks, where it stays until the end of term."
    "In the afternoon, on the steps by the bins, she takes out her phone and looks at it for a long time. Then she sits down, and I sit next to her, a decent distance away, and she rings a number she's had since she was eight."
    show natsuki 1g zorder 2 at t11
    natsuki_mum "Hello? ...Natsuki? Is that you?"
    n 1g "Yeah. It's me. I'm not ringing for anything. I'm just... ringing."
    natsuki_mum "Oh. Oh, love. I'm so glad. I'm at work, I've only got a minute, is everything all right? Is something the matter?"
    n 4b "No. Nothing's the matter. I wanted to say I'm cooking. I'm good at it. I thought you should know."
    "There's a pause on the line. It's long enough that I look away, at the bins, at a pigeon doing something rude to a crisp packet."
    natsuki_mum "I always knew you would be. I'd... I'd like to come. In the spring, maybe. If you'd want that. I don't want to promise. I've promised before."
    n 1l "Don't say you'll try. Everybody says they'll try."
    natsuki_mum "All right. I won't say I'll try. I'll say I'd like to."
    n 1g "...Okay. Okay. That's fine. 'I'd like to' is fine."
    "She hangs up, quickly, the way you take a plaster off. She doesn't say whether it was good or bad. She sits with the phone in her lap. It isn't a fix. It's a thread, and she's holding one end of it, and I don't think she knows where it goes."
    n 1c "She sounded old. Is that stupid? She sounded old. I thought she'd sound the same as she did that night."
    mc "It's not stupid."
    "She nods at my pocket, where [nh_keep] is, and pats her own out of habit. We both pretend she didn't."
    "We go back inside. Sayori has found the rice cooker's lid and is wearing it as a hat."
    call afr_end("Four Plates")
    return

# ---------------------------------------------------------------
# HIDDEN, dark: The Quiet House. Answer B, control 8 or more, two or more girls left, Exactly Enough Room seen.
# Nothing is shown. Who did what is never said. Slot for the harder version: natsuki_hid_b_slot.
# ---------------------------------------------------------------
label ending_natsuki_hid_b:
    "She goes quiet, and something crosses her face and is gone before I can read it."
    show natsuki 1c zorder 2 at t11
    n 1c "Put you where I want. Okay. Then I want you at the house. I'd like that. I'd like you to see how it is now."
    mc "How it is now?"
    n 1a "Come on. You'll see."
    scene bg residential_day
    with dissolve_scene_full
    play music t6
    "It's after school, and it's an ordinary street. The recycling's out. A kid's scooter is lying on a lawn. I know this house. I've stood at the end of this path with my hands in my pockets, afraid of the sound of a car."
    "The car isn't there."
    "The drive is empty. There's an oil-stain on the concrete, a dark oval, dried to the colour of tea. It's the only sign anyone ever parked there."
    scene bg natsuki_house
    with dissolve_cg
    "She lets us in with the key from her own pocket. She doesn't lift the handle. She doesn't check the hall. It's the first time I've seen her come into her own home without looking at the floor first."
    "It's silent. It's the kind of silent that has been cleaned. The hall's been done, the skirting boards and the banisters, and there's a smell of bleach and lemon, and under it something older that the bleach is working on."
    show natsuki 1a zorder 2 at t11
    n 1a "It's fine now. It's all fine now."
    mc "Natsuki, where's your dad?"
    n 1c "He's not here."
    mc "Is he..."
    n 1c "He's not here. It's fine now."
    "She says it very gently. She's said it the same way twice. It's the voice you use to tell a child that the noise in the cupboard was only the boiler."
    scene bg natsuki_kitchen
    with dissolve_scene_full
    "Everything is where it should be. The chairs are pushed in. The table's wiped. The cupboard doors are all closed, and the knives are in their block, and the block has been turned so the handles point away from the door."
    "On the fridge, among the magnets, there's a calendar. Every square has been crossed through, in her handwriting, up to today. The squares after today are blank. There isn't anything written in them, not one appointment, not a single name."
    "There's a second coat-hook by the back door, and it's empty. The paler patch on the wall behind it is a shape I know."
    show natsuki 1l zorder 2 at t11
    n 1l "I did think about who'd ring. I thought about it for ages. Somebody always rings. But nobody has. It's been eleven days and not one person's rung, and I've stopped jumping when the phone goes."
    mc "Eleven days."
    n 1g "I counted. I'm good at counting, it's the one thing everybody says I'm good at."
    "I want to ask. I have a whole list. I have the questions you ask when somebody says a thing like that, and I look at her face and I can't choose one, because every question has an answer I'm not sure I can stand next to."
    "She isn't frightened. That's what I keep arriving at. For the first time since the first morning I met her, there's no flinch in her. She's standing in the middle of her own kitchen with her shoulders down."
    n 5g "Nobody has to be careful any more. That's all. You don't have to be careful. You can put your bag down."
    "I put my bag down. It makes a very small, careful noise on the lino."
    "She doesn't look at me for a long time. She looks at the empty hook. She looks at the table, and the four chairs, and one of them, the one at the head, has been taken away, and nobody has put anything in the gap."
    call natsuki_hid_b_slot
    n 1c "You're staying for tea."
    "It isn't a question. It's said very softly, like a hand laid flat on a table. I don't know what I've agreed to, in the end. I don't know what was done, or who did it, or whether she's ever going to say."
    "The house is so quiet that I can hear the kitchen clock, and it's the only clock in the house, and it's ticking exactly right."
    call afr_end("The Quiet House")
    return

# An empty slot, left on purpose for a harder version of this ending, written by the author of the mod.
label natsuki_hid_b_slot:
    return

# ---------------------------------------------------------------
# The three meta endings. The player answers as himself. Which one plays is decided by afr_ending_key.
# ---------------------------------------------------------------
label natsuki_meta_open:
    "I don't answer through him. I answer."
    show natsuki 4w zorder 2 at t11
    "She goes very still, then squints at the air, the way she does at a recipe she doesn't trust."
    n 4w "Who's that? That's not his voice."
    n 1g "Oh. You're the big one. The one with all the other shelves."
    n 2c "I could lock them. Your other games. I'd be careful."
    return

# Never changed girl, the fourth wall is not thin: the one shelf.
label ending_natsuki_meta_steady:
    "I haven't gone anywhere, and I can say that with a straight face. From the first morning in the club room, it was her shelf I came back to, and I kept coming back to it."
    call natsuki_meta_open
    mc "No. They're not yours. They're not anyone's to lock, not even the ones I'd give you. You can't have them, and I'm not going anywhere. Those two things are both true."
    n 4b "Nobody's ever just said no to me and stayed."
    mc "I'm still here."
    n 1c "...Yeah. Okay."
    n 1a "I'll keep this one shelf. And I'll keep it nice."
    call natsuki_after("shelf")
    call afr_end("Meta: One Shelf")
    return

# Changed girl at least once: she labels you, and you did not ask her to.
label ending_natsuki_meta_crossed:
    "She looks at me for a long moment, the way you look at a door you've watched someone else walk through."
    "I think she knows. I don't think she has to be told. I went, and I came back, and she is the girl who was left on the step the last time somebody did that."
    call natsuki_meta_open
    mc "I'm not going to say do it, and I'm not going to say don't. I'm just going to say I'm here, as myself, and I can't undo that I left."
    n 1l "You went."
    mc "I went."
    n 5g "Then I'm not going to let it happen again. I'm sorry. That isn't about you. It's about the stairs and the jar and the other times."
    "I didn't ask for it. I want to say that, if anybody's keeping the record. I didn't ask her to, and I didn't say the word, and I didn't offer. I think she does it because she's frightened, and I think I helped make her so."
    "The quit button greys out, one letter at a time."
    call afr_crack("I labelled you.")
    call natsuki_after("labelled")
    call afr_end("Meta: Labelled")
    return

# Never changed girl, the fourth wall is thin: two hands on one lock.
label ending_natsuki_meta_quiet:
    "I haven't left, but I've looked. I've seen the other shelves, and the other rooms, and the numbers in the margins. Nobody at the club has seen as much of the back of the set as I have."
    call natsuki_meta_open
    mc "Don't lock them. Share the lock. Let's decide together, you and me. We both hold a key, and we both get to say what's in the cupboard."
    n 5s "Together means you get to move things."
    mc "And you get to complain."
    n 1a "...I'm going to complain so much."
    "I don't think she's pretending to be annoyed. It might be the first time I've seen her happy to be the one holding the clipboard, because somebody else is holding the other end."
    n 1c "You noticed all of it, didn't you. The shelves. The numbers. Everything we weren't supposed to see."
    mc "Yes."
    n 4b "Then you're the only one who... who can hold this with me. Don't drop it."
    call natsuki_after("keys")
    call afr_end("Meta: Both Keys")
    return
