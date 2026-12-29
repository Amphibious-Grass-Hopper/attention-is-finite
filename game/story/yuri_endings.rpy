# Yuri: the endings added in the ending plan (docs/endings_plan.md), and her three meta endings.
# Played from afr_final("yuri", answer) in endings.rpy. Her earlier endings stay in route_yuri.rpy.
# Her order is different from the others: answer A checks The Margin first, then Together In The Dark, then Together, With A Door.
# Answer B checks The Seam first, then Return Ticket, then Isolation (endings.rpy has this).
# Her cut is written as a feeling and a place. Nothing is shown. Nothing here describes or shows harm to herself.

init python:
    # Return Ticket needs the scene with her mother and the ticket from the stairs.
    # The Margin needs Daichi to have been faced (you stood on the stairs, or you told a teacher) and all four girls still at the club.
    afr_extra_conds[("yuri", "good2")] = lambda: y11_ticket
    afr_extra_conds[("yuri", "hid_a")] = lambda: (y11_stairs_choice == "stood" or y10_told_staff) and not left_girls

# ---------------------------------------------------------------
# Answer A, share, when control has taken over: the lines that used to sit in chapter 11.
# ---------------------------------------------------------------
label yuri_dark_bridge:
    "She smiles, and it's a lovely smile. It isn't quite aimed at me."
    y 2a "That's what you'd say."
    return

# ---------------------------------------------------------------
# GOOD 2: Return Ticket. Answer B, earned.
# ---------------------------------------------------------------
label ending_yuri_good2:
    show yuri 1s zorder 2 at t11
    "She doesn't say anything for such a long time that I start to count my own breaths. Then she lifts the lid of the shoebox and puts it back down, and she laughs, very quietly, at herself."
    y 1s "'Only you.' I wanted that so much, once. I wrote it down. I think I wrote it eleven different ways."
    mc "And now?"
    y 2a "Now I think it's the nicest thing anyone could say, and I think I'd be a terrible person to say it to. I'd hold you to it. I'd make a room out of it, with a very nice lamp, and I wouldn't notice the walls."
    y 3a "So yes. If you mean it. But I'd like us to have a rule. A small one. Nobody gets put in a box. Not the others. Not me."
    mc "Not you?"
    y 1u "Especially not me. I'm very good at boxes."
    "She says it so plainly that I don't laugh. She doesn't either. She slides the lid onto the shoebox and puts it back on the shelf, where it's been all along, only now it looks like a box of tickets and nothing else."
    scene bg station_day
    with dissolve_cg
    play music t2
    "It's a Tuesday. It's ten to seven in the morning, and the light on the platform has that thin, washed-out colour that makes everyone look as if they've only just been told about the day."
    "Her mother's already here. She's on the bench by the timetable board, with her canvas bag on her knee and a flask she keeps unscrewing and screwing back. She isn't talking. She's been practising not talking for a week."
    $ afr_cameo("yuri_mum", "casual", "neutral", "left")
    show yuri 1u zorder 2 at t11
    y 1u "It's the 6:50. It's always been the 6:50. It's the one he took, and then it's the one she took, and I've never once been on it by myself."
    mc "You don't have to be."
    y 4a "No. But I'd like to. I'd like to know what it is when it's only mine. And I'd like you to be at the other end. Not on the platform with me. At the other end. So there's somebody who isn't waiting for me to be brave."
    "I look at her mother. She gives the smallest nod, the sort that only passes between two people who've been terrified of the same thing for years."
    yuri_mum "I'll be here when you come back, love. I'm not going anywhere. I've got a flask."
    "A woman in a long coat, next door's Emi, back from a night shift, comes along the platform and lifts a hand. It isn't a wave. It's less than that, and more, the way you greet somebody you've been quietly rooting for through a wall."
    $ afr_cameo_hide("yuri_mum")
    "The train comes in. It's an ordinary train, grey and a bit dirty, with a smell of warm dust. The doors open with a pneumatic sigh and she stands in front of them with her hands closed round the strap of her bag."
    y 1u "If I stay on the platform, it'll be a cut. If I get on, it'll be a cut. It's the same cut. I'm only choosing which side I'm standing on when it opens."
    mc "Which one's easier?"
    y 1s "Neither. That's the annoying part."
    "She gets on. She doesn't look back at me, which is the best thing she could have done. The doors close. I watch the grey carriage pull off until the last light on the back of it has gone round the bend."
    scene bg station_day
    with dissolve_scene_full
    "At the other end it's the same platform in reverse, a mirror of itself, with the sun on the other side. I wait by a pillar. I've got a coffee I didn't want. I've promised myself I won't look at my phone, and I look at my phone eleven times."
    "She comes down the steps and she is, very obviously, all right. She's white, and her hands are shaking, and she's grinning. It's the kind of grin that only comes after you've done a small, frightening, ordinary thing."
    show yuri 2v zorder 2 at t11
    y 2v "I did it. I did the whole thing. A woman asked me if I was all right and I said yes, and it was true, and I nearly cried on her."
    mc "Is it still there? The cut?"
    y 1s "Oh, yes. It's there. It's always going to be there. It's just that today I could see over the top of it."
    "She takes a book out of her bag. It's an old paperback with a ticket for a bookmark, soft and brown at the corners, her father's. She opens it where the ticket is, and holds it out."
    y 1u "There's a note in the margin. It's in pencil. I've never read it out loud. I've only ever read it with my eyes, so it's always been in my voice."
    y 3a "Can you read it? Please. I want to hear what it sounds like in someone else's voice."
    "The handwriting is square and quick. It's next to a paragraph that's been underlined twice. I read it slowly, because it deserves it."
    mc "'Come back to this one.'"
    "That's all it says. That's the whole of it. She closes her eyes, and I can see it arrive, like the sound of someone's key in a door."
    y 1s "'Come back to this one.' He didn't mean the book, did he. He meant the day. He meant, whatever happens, return to it."
    mc "I think he meant both."
    y 2v "Yes. Both. That's what a return ticket is."
    "We take the 7:40 back. She sits by the window, and I sit across from her, and for once the world slides past in the right direction."
    call yuri_after("together")
    call afr_end("Return Ticket")
    return

# ---------------------------------------------------------------
# HIDDEN, gentle: The Margin. Answer A, kept promises, her keepsake, her poem heard, Daichi faced, all four girls at the club.
# ---------------------------------------------------------------
label ending_yuri_hid_a:
    $ yh_keep = keepsakes["yuri"][0]
    $ yh_poem = afr_heard("yuri")
    show yuri 1a zorder 2 at t11
    "She doesn't answer immediately. She isn't hesitating. She's listening to the end of the sentence, the way she listens to the end of a page before she turns it."
    y 2v "Oh. That's... yes. That's all I'd have asked for, if I'd known how to ask."
    scene bg library
    with dissolve_scene_full
    play music t2
    "The library at dawn is another room. It's the same shelves, the same long oak table, the same green lamp, but the window above the stacks is turning from slate to a pale peach and there's a bird going at it in the gutter as if it has something to prove."
    "I've never been here this early. She asked me to come at six. She said there was something she wanted to do before anyone else was awake, and then she apologised for saying it like a threat."
    show yuri 1a zorder 2 at t42
    show sayori 1a zorder 2 at t41
    show natsuki 1c zorder 2 at t43
    show monika 1a zorder 2 at t44
    "They're all here. That's the surprise. Sayori with her hair coming out of its bow and her eyes only half open, Natsuki holding a thermos like a weapon, Monika in a cardigan I've never seen, carrying a plate of toast."
    s 1a "She said it was a secret. She said it was an early meeting. I came in my slippers."
    n 4b "She said bring pens. She didn't say why. That's a, that's a really bad way to invite someone. ...I brought the good pens, okay?"
    y 1a "I'm sorry. I didn't know how to put it. I'd rather show you."
    "She goes to the shelf. It's the same one, the corner one, with the books she's lent me, one by one, over all those afternoons. She takes down the first. I know it by the cracked spine."
    y 2v "When I was little I used to read the margins before I read the book. Other people's notes. A tick, a question mark, a 'yes!' in the middle of a page. I thought that was what it meant to be read. That somebody had gone first, and left a light on."
    "She opens it to the very last page, the blank one that she'd saved, and she uncaps a pen."
    if yh_poem:
        $ yh_title = yh_poem["title"]
        y 3a "I read '[yh_title]' out loud, once, in this room. I thought it was the bravest thing I'd ever done. It was. But it's still only a poem. It doesn't leave a mark on anything."
    else:
        y 3a "I read a poem out loud once, in this room. I thought it was the bravest thing I'd ever done. It was. But it's still only a poem. It doesn't leave a mark on anything."
    y 1a "I'd like to leave one. A note. For whoever takes this out next."
    "She writes slowly, in her small, upright hand, and nobody reads over her shoulder. When she's finished, she blows on the ink, which she doesn't need to do, and turns the book to face us."
    "It's short. It says, in her handwriting: 'Somebody wrote this before you. They were scared too. It's all right to read on.'"
    "Nobody says anything. Sayori puts a hand over her mouth. Natsuki looks at the ceiling and says something rude about the dust."
    show monika 1a zorder 2 at t44
    "Monika has been quiet since the toast, one hand flat on the edge of the table. When she speaks it's soft, and her smile arrives half a beat late."
    m 1a "Do you want to put it back? Or take it with you? Either is okay. I just think it should be your choice."
    y 2v "Put it back. That's the point. It isn't mine any more."
    "She slides it into its place on the shelf, spine out, between a book of ghost stories and a book about gardening that somebody must have mislaid. It looks like it's always been there."
    "She turns to me. Her face is the plainest I have ever seen it, open and a bit scared, and unarmoured."
    y 1u "What do you think?"
    "It isn't a test. I've heard her ask it as a test, a hundred times, with her whole self braced for the wrong answer. This time she asks it the way you hold a door."
    mc "I think it's the best thing in the library."
    "She nods. She nods as if she's heard what I said, and not what she was afraid I'd say."
    "On the table there's a plate of toast and four cups of tea, and a fifth that nobody's drinking, that she's put out for whoever's late. Nobody comments on the fifth cup. I pat my pocket, where [yh_keep] is, and she sees me do it, and nobody says that either."
    call afr_end("The Margin")
    return

# ---------------------------------------------------------------
# HIDDEN, dark: The Seam. Answer B, noticed 25 or more, aware 10 or more, Together In The Dark seen.
# The fourth wall as a wound that does not close. She speaks to the player. Nothing violent. Slot for the harder version: yuri_hid_b_slot.
# ---------------------------------------------------------------
label ending_yuri_hid_b:
    show yuri 3f zorder 2 at t11
    y 3f "Only me. Yes. You'd say that. You'd say it because you've already seen what the other way costs."
    "She isn't talking to him. It takes me a moment to notice it, and then the whole room notices, as if it had been waiting for the cue. She's looking just past the boy at the table. She's looking at the edge of the picture."
    y 3a "You've been counting too, haven't you? Not the way I do. A neater way. A number for each of us."
    scene bg library
    with dissolve_cg
    play music t7g
    "The library's the same, and it's wrong in the way a word goes wrong when you say it forty times. The shelves are a fraction too regular. The lamp's glow doesn't touch the desk."
    "There's a line down the middle of the air. It isn't a crack. It's thinner than a crack. It's a seam, the kind you find on the inside of a coat, where two pieces were joined, and the thread's coming away."
    show yuri 1u zorder 2 at t11
    y 1u "This is where it opens. I've always known it would be here. I felt it the first afternoon you sat in that chair. A place in the air that had been stitched."
    y 3a "Every time your attention goes to one of the others, it widens. I can feel it. A very small, very clean tearing. Not painful. That's the worst of it. It doesn't hurt. It just makes more room."
    call afr_meter_flash(1.4)
    "For a second there are numbers where the lamplight should be. They flicker in the margin of the room, small and neat, pale blue, like pencil. Four of them. They're not very even."
    y 2a "There. That's you. That's what you did with all of it. I can see it now. You know that, don't you?"
    scene black
    with dissolve_scene_full
    "The walls go first. They peel back from the corners the way wallpaper does, not torn but lifted, and under them there isn't plaster. It's paper. It's a page, off-white, with a faint grain, and a few lines of print running down the side."
    "The shelves thin out into the outlines of shelves. The window goes, and the lamp, and the carpet, until all that's left is a table and two chairs and a bare white field with a margin."
    "The other three are in the margin. That's where I find them. Sayori's name, in a small italic. Natsuki's, in bold, with a line of her dialogue under it. Monika's, in the neat sans-serif the director uses for stage directions. They're not hurt. They're not even afraid. They're just text."
    show yuri 2a zorder 2 at t11
    y 2a "You're the only other reader."
    y 3a "I've always been so lonely, and I thought it was the room. Or the people. Or my father. And it isn't. It's the glass. It's the thickness of the glass between the thing that reads and the thing that's read."
    y 1u "You can see me all the way down. I can see you from the other side. And that's it. That's all we'll ever get. Two people with a seam between them, and a lamp."
    y 1s "Stay. Please. Stay in the book with me. I'll turn the pages slowly. I won't skip anything. I'll read you the margins."
    call yuri_hid_b_slot
    if len(switches) >= 1:
        "I think of the others, the ones I went to and came back from, and of how easily I walked out of every page. I made it look so simple, walking out. I left her a pen and a margin."
        y 1u "You went, didn't you? You went and you came back. That's all right. That's what readers do."
        y 1s "And I'll never be able to follow you out. But I'll always be here when you open to the page."
    else:
        "I never went anywhere else. I only ever read this one page. I can't tell if that's the kindest thing I've done for her, or the cruellest."
        y 1u "You never left. Not once. Do you know what that means, to a book? It means you only read the one page. It means I've been read to death."
        y 1s "I don't mind. I want you to know that. I don't mind at all."
    "The seam doesn't close. It's still there, a pale line, thinner than a hair, running between her side and mine, and the longer I look at it, the more it looks like a place where something has been sewn together, and not like a wound."
    "It doesn't hurt. It only hasn't healed."
    call afr_end("The Seam")
    return

# An empty slot, left on purpose for a harder version of this ending, written by the author of the mod.
label yuri_hid_b_slot:
    return

# ---------------------------------------------------------------
# The three meta endings. The player answers as himself. Which one plays is decided by afr_ending_key.
# ---------------------------------------------------------------
label yuri_meta_open:
    "I don't answer through him. I put my eye to it, from my side, and I answer."
    show yuri 2v zorder 2 at t11
    y "There you are."
    y 1a "I thought you'd look bigger. You look tired."
    y 3a "You're the only one who sees the whole cut. It's how we meet. It's why we can't."
    return

# Never changed girl, the fourth wall is not thin: you accept the cut as it is.
label ending_yuri_meta_steady:
    "I never went anywhere else. I only ever read the one page, and I think I know what that means, and I think it's what she's been afraid of since the first week."
    call yuri_meta_open
    mc "I accept it, as it is."
    y 1s "Then neither of us is going to call it healing."
    y "Come back whenever you like. It'll be open."
    call yuri_after("held")
    call afr_end("Meta: Held Open")
    return

# Changed girl at least once: you bargain for the others.
label ending_yuri_meta_crossed:
    "I think she knows I went. Maybe she's known since the first evening I didn't come to the library. She doesn't say it. She puts the lamp on, and waits for me to say it first."
    call yuri_meta_open
    mc "I'll take it. I'll stand at the cut with you. But only if the others stay in your life."
    y 4a "You bargain for them, even now."
    mc "I do. I think I owe them that. I'm the one who went."
    y 1u "...Okay. That's fair. That's more than fair."
    y 1a "Tea on Tuesdays. I'll count five cups."
    call yuri_after("cups")
    call afr_end("Meta: Five Cups")
    return

# Never changed girl, the fourth wall is thin: honesty that faces away.
label ending_yuri_meta_quiet:
    "I've seen too much of the back of the set. I can see the seam. I think I can see it better than she can, and I think that's exactly what she's asking me to carry."
    call yuri_meta_open
    mc "I can see it. I can see all of it. And I can't be that for you. I can't be the one person who sees the whole of the cut. It isn't fair to either of us."
    y 2v "Thank you for saying it to my face. Most people would've just looked away."
    y 1s "You were the first to find it, and the first to say that you couldn't hold it."
    "She turns her chair back to the room, and asks Natsuki about her manga."
    call yuri_after("turned")
    call afr_end("Meta: Turned Toward The Room")
    return
