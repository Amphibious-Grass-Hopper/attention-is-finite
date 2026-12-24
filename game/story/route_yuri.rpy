# Yuri - "The Cut That Never Closes"

label act2_yuri:
    scene bg club_day
    with wipeleft_scene
    play music t6
    show yuri 1a zorder 2 at t11
    y "You picked the chair by the window. I hoped you would. I... kind of moved it there."
    y 3a "I've been reading the margins. Someone writes back now."
    "She shows me the last page. Under her small neat question, in no handwriting at all: YES, I SEE IT."
    y 2a "I want to talk about it properly. There's a reading room nobody uses."
    menu:
        "Go with her.":
            mc "Okay. I'll come with you."
            $ control += 2
            y 1s "Thank you. I'll shut the door so it stays ours."
        "Stay with the group.":
            mc "We can talk here."
            y 4a "Here. Where they can lean in. Of course."
            "She writes the rest of the conversation on paper and passes it under the desk."
        "Offer ten minutes, then come back.":
            mc "I can give you ten minutes. Then I'll come back."
            $ control += 1
            y 2v "Ten minutes. I'll try to make them big ones."
        "Ask what she really wants.":
            mc "What is it you really want, Yuri?"
            $ aware += 1
            y 3f "To be understood by one person completely."
            y 1u "And to know which person that is. You, or the one holding you."

    call flicker
    y 1a "There. Did you see? The room skipped."
    y 2v "I don't think it happens to the others. I think it's ours."
    menu:
        "Agree that it means something.":
            $ control += 1
            $ aware += 1
            mc "It's something only we can see."
            y 1s "Yes. Say 'only' again."
        "Call it a bug.":
            $ ignored += 1
            mc "It's probably just a glitch."
            y 4a "Just."
            y 2v "A wound is also just a place where something went wrong."
        "Ask her to explain.":
            mc "Can you explain what you mean?"
            $ aware += 1
            $ noticed += 1
            y 3a "There is a side of this that is made, and a side that watches it being made."
            y "The skip is where they rub against each other."
        "Pull away.":
            "I move my chair back. The line of cold moves with it, between us."
            y 1a "Ah. You can widen it, too."

    call side_visit

    scene bg club_day
    with wipeleft_scene
    play music t6
    show yuri 1a zorder 2 at t11
    y "While you were out, it grew. It does that when you look at someone else."
    y 2a "Can I show you something I wouldn't show anyone?"
    call afr_poem("yuri", "Threshold", "Come closer.\nNot to me.\nTo the place where I end\nand your side begins.\n\nPut your eye there.\nTell me what colour the room is\nwhere you are sitting.\n\nIf you will not,\ntell me that you could.")
    show yuri 1a zorder 2 at t11
    menu:
        "Lean in.":
            "I lean in, closer than I meant to."
            $ control += 2
            $ aware += 1
            y 3f "You didn't even hesitate. I'm going to be thinking about that for a really long time."
        "Say what you can't offer.":
            $ aware += 1
            mc "I'll read anything you write. I won't stop talking to the others."
            y 2v "A limit. How strange. It hurts, and it also gives me something to lean on."
        "Step back.":
            $ ignored += 1
            mc "Let's keep it to the book for today."
            y 4a "The book. Yes."
            "The poem stays on the desk. By home time there is a second verse I refuse to read."

    y 1a "One more. If it were a choice between the room and me, which would you keep lit?"
    menu:
        "You.":
            mc "You."
            $ control += 2
            "Behind her, one of the lanterns goes out, and then the wall it hung on."
        "Both.":
            mc "Both."
            y 1u "Greedy. I didn't expect that from you."
        "I wouldn't let it be a choice.":
            mc "I wouldn't let it be a choice."
            $ aware += 1
            y 3a "Then you believe the one outside has more say than it does. I'd like to believe that."
    return

label act3_yuri:
    scene black
    with dissolve_scene_full
    "Act 3: Fracture"
    call yuri_ch10
    call yuri_ch11
    return

label ending_yuri_together:
    mc "Beside you. And we both know where the door is."
    show yuri 2v zorder 2 at t11
    y "A door. You keep giving me things that open."
    scene bg residential_day
    with dissolve_cg
    play music t2
    show yuri 1a zorder 2 at t11
    "We walk home along the seam of the evening. She lends me the book again."
    y "I've left the last page blank. For whatever you say when you're not certain."
    y 1s "I find I can wait, if I know the waiting ends sometimes."
    call residual
    call yuri_after("together")
    call afr_end("Together, With A Door")
    return

label ending_yuri_dark:
    show yuri 1s zorder 2 at t11
    y "Beside you. That's a kind sentence. I think you meant it to have a door in it."
    "She smiles, and the smile is for the sentence, not for me. I recognise it. It's the face she wears when someone has said the line she wrote down and then threw away."
    y 1u "I've heard that one before. Not from you. From the version of you that wants me calm. A door, so it looks like I could leave. I won't use it. You know I won't. That's why it's safe to offer."
    scene bg library
    with dissolve_cg
    play music t2
    show yuri 1a zorder 2 at t11
    "She doesn't lock anything. She just stops mentioning the festival. The noise outside gets thinner because she stops turning her head toward it, and I stop too, because every time I did she checked my face to see if I wanted to go."
    y 2a "I used to think being seen would be the frightening part. It wasn't. The frightening part was how quickly I started arranging the room so you would keep seeing only me."
    y 1s "If the others are in the light, you'll be polite, and I'll count the minutes until you're polite to me again. I can't bear the counting. So I made the light smaller. I called it a corner. It was a corner. Now it's the whole library, and I did that with wanting."
    "She pours tea. Her hand is steady. Steadiness is the thing she practised so I wouldn't have to look after her, and looking after her was the thing I did instead of trusting her, and she learned the shape of it."
    y 3a "Are you comfortable?"
    mc "I think so."
    y 1u "That's what I was afraid you'd say. Comfortable is how you stay when leaving would be unkind. I don't know how to be loved by someone who is only being kind."
    "She looks at the door. She could name them. I watch her decide not to, because their names would make the room wider, and a wider room is where I might stand somewhere that isn't next to her."
    y 1s "Stay. I'll be very quiet. I'll be the sort of person who doesn't ask for more than a chair. I just... I already asked for all of them. I don't know where to put that down."
    "I stay. The tea doesn't go cold. I wish it would. A cold cup would mean time had moved, and time moving might have let someone else walk in."
    call yuri_after("dark")
    call afr_end("Together In The Dark")
    return

label ending_yuri_bad:
    show yuri 3f zorder 2 at t11
    y "Nothing behind us. I'll... I'll try to make that true. You asked."
    "She doesn't sound triumphant. She sounds like someone who has been handed a knife and told it was a favour."
    scene bg library
    with dissolve_cg
    play music t2
    show yuri 1u zorder 2 at t11
    "She takes the shoebox off the shelf. It is too full. Tickets, a pen, a chair number written on a scrap, and under those, three names in her small hand, each crossed once. Not scratched out. Crossed, the way you close a book you still mean to remember."
    y 1u "I didn't want them hurt. I wanted them somewhere they couldn't stand between us. You said nothing behind. I didn't know how else to do 'nothing.'"
    mc "I didn't mean erase them."
    y 2a "I know what you meant. You meant the feeling. Feelings don't stay feelings when someone like me is listening. I make them into a room."
    "She sets a name down, Sayori's, and her finger stays on it."
    y 4a "She brought me tea when I couldn't look at anyone. I crossed her out because you were looking at her for a second and I felt the whole week tip. That's not love. That's the part of me that thinks love is a locked margin."
    y 1s "And you kept choosing the locked one. The quiet one. The one where I didn't have to share the page. So I got better at locking. I'm very good at it now. I wish I had been worse."
    "The festival is still going, somewhere past the glass. She doesn't close the curtain. She just sits with her back to it, and the box on her knees, and waits to see if I will ask her to open a name again."
    "I don't. That is how we got here. Not a single cruel afternoon. A lot of afternoons where only-you was the easier kindness."
    call yuri_after("bad")
    call afr_end("Isolation")
    return

label ending_yuri_true:
    "I put my eye to it, from my side."
    show yuri 2v zorder 2 at t11
    y "There you are."
    y 1a "I thought you'd look bigger. You look tired."
    y 3a "You are the only one who sees the whole of the cut. It is how we meet. It is why we can't."
    menu:
        "I accept it, as it is.":
            mc "I accept it, as it is."
            y 1s "Then neither of us will call it healing."
            y "Come back when you like. It will be open."
            call yuri_after("held")
            call afr_end("Meta: Held Open")
        "Only if the others stay in your life.":
            mc "Only if the others stay in your life."
            y 4a "You bargain for them, even now."
            y 1u "...Okay. Tea on Tuesdays. I'll count five cups."
            call yuri_after("cups")
            call afr_end("Meta: Five Cups")
        "I can't be that for you.":
            mc "I can't be that for you."
            y 2v "Thank you for saying it to my face. You were the first to find it."
            "She turns her chair back to the room, and asks Natsuki about her manga."
            call yuri_after("turned")
            call afr_end("Meta: Turned Toward The Room")
    return
