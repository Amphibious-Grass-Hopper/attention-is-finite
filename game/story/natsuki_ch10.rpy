# Natsuki route, Chapter 10: Festival Eve

default n10_stance = ""
default n10_saw_cards = False

label natsuki_ch10:
    scene bg cooking_room
    with dissolve_scene_full
    play music t7
    "The night before the festival, every light in the cooking room is on. I can see it from the end of the corridor, a yellow square of warmth in a long dark building, with steam on the windows and the faint, deep smell of baking that seeps out under the door."
    "I knock. Nobody answers. I try the handle, and it opens."
    show natsuki 1c zorder 2 at t11
    "She's in the middle of the room, with her sleeves rolled to the elbow and flour to the wrists, surrounded by trays. There must be a hundred cupcakes. They're on every surface. They're on the windowsills. They're lined up along the floor in neat rows, each with a tiny, careful face."
    "She doesn't look up. She's piping a cat's whiskers with a steady, sure hand, and the tip of her tongue is between her teeth."
    n 1c "You're late. It's eleven. I've done sixty-two."
    mc "You've done a hundred and four."
    n 1g "...I've done sixty-two. I counted. It's sixty-two."
    "She puts the piping bag down very carefully. She looks at the trays, and her mouth tightens, and I watch her do the count in her head, and get a different answer, and not like it."
    n 1l "Well. It doesn't matter. They're all for tomorrow."
    "She picks up the bag again. Her hand's shaking. It's so fine a tremor that it only shows in the icing, a tiny wobble in each curved line."
    mc "Have you slept?"
    n 4w "That is NOT the question! The question is whether you're going to stand there like a lamp, or make yourself useful!"
    "She hands me an apron, with the same fierce impatience she'd use to throw a punch. I put it on. It's pink, with a frill. She watches me do it, and her mouth does something complicated, and she turns away fast."
    "We work for a long time. She teaches me to pipe a face. I make eleven bad ones, and she puts the worst on a plate and labels it 'HIS' in felt-tip. By midnight we've found a rhythm, and the room is warm, and it's very quiet except for the tick of the oven."
    n 1l "Can I tell you something? It's nothing."
    mc "Sure."
    n 1g "I made a list. A few weeks ago. I was angry, and I just wrote it, and I put it in my bag and forgot."
    n 1c "I found it today. I think I've been carrying it. I want to show you. But you can't say anything. If you say anything I'll throw this at you."
    "She holds up a piping bag, as a warning. Then she reaches into the front pocket of her apron and draws out four little cards. They're index cards, the kind you use for revision, each one with a name written in neat angry capitals, and a small drawing of a jar."
    $ n10_saw_cards = True
    "On the first it says 'SAYORI'. On the second, 'YURI'. On the third, 'MONIKA'. On the fourth, I read my own name, and underneath it, in smaller, shakier letters, 'SAVE 2.'"
    n 1g "It's what I do. At home. When something's good, I put it in a jar, so it doesn't get used up. So nobody can spill it, or take it, or... so it's there. I wrote cards, because I couldn't actually fit you in a jar."
    n 1l "I thought if I labelled everyone, I'd know where they were. I thought it would stop it. The counting."
    menu:
        "Tell her you're not a jar, but you're not going.":
            mc "I'm not a jar, Natsuki. But I'm not going anywhere."
            $ n10_stance = "share"
            $ attend("natsuki", 2)
            n 1g "...That's not an answer."
            mc "It's the only true one I've got."
            n 5s "...Fine. It'll do."
        "Ask her to tear them up.":
            mc "Will you tear them up? Not because they're wrong. Just so you don't have to carry them."
            $ n10_stance = "share"
            $ attend("natsuki", 1)
            $ aware += 1
            n 1g "...I can't. If I tear them up, I won't know where everyone is."
            "She slips them back in her pocket. She doesn't say no. She doesn't say yes. She says, 'Maybe later.' I think that's more than I deserved."
        "Say you'll let her keep them. If it helps.":
            mc "Keep them, if it helps. I don't mind being on a card."
            $ n10_stance = "keep"
            $ control += 2
            n 1l "...You mean that."
            "She looks at me with an odd, hungry relief, and I realise, with a small cold drop, that I may have said exactly what she wanted to hear, and not what was true."

    call afr_meter_flash(1.1)
    "The oven clicks. The lights dim, once, and come back. And there's a flat grey panel hanging in the steam over the trays, with rows of numbers, flickering, and a fifth row, much smaller than the rest, that keeps counting up."
    show natsuki 1g zorder 2 at t11
    "Natsuki sees it. She doesn't scream. She looks at it the way she looks at a recipe that's gone wrong: head on one side, and her mouth set. She puts down her piping bag."
    n 1g "That's not mine. That wasn't in the plan."
    n 4w "Hey. HEY. You. The big one. I know you're there. I'm sick of being counted!"
    "Her voice rings off the steel. She's pointing straight through the ceiling, at nothing, and her whole small body is trembling with fury and fear."
    n 1c "I've been very good. I've been so, so good. I made the shelf. I made the cakes. I left room. And you still keep... you keep taking them off. One at a time."
    call afr_crack("I am sorry. I did not mean to count you.")
    "The words hang in the air, in that flat wrong font, and they're gone before I can finish reading. Natsuki doesn't blink."
    n 1l "...That's not good enough. But thanks for saying it."
    hide natsuki

    "Her phone buzzes against the metal tray. She looks at the screen, and the colour leaves her face in one clean movement, like a tide going out."
    n 1l "It's Dad."
    "She takes it into the corner, and turns her back. I don't mean to hear. His voice carries anyway, because it's so quiet. That's what's wrong with it. It's very quiet and very even, the voice of someone who has never had to raise it."
    natsuki_dad "It's after midnight. Where are you."
    n 1l "School. It's the festival tomorrow, I told you, I said I'd... yes. Yes. I'm coming."
    natsuki_dad "Twenty minutes."
    "The call ends. She stands there with the phone against her chest for a long time, and when she turns round she's put her face back on, in the way people do, one piece at a time."
    n 1c "I have to go. Twenty minutes. It's fine. It's just that he worries."
    menu:
        "Say you can walk her home.":
            mc "I can walk you. It's on the way to nowhere, but I'll do it."
            n 1l "No. Please don't. If he sees someone... no. It's fine."
        "Tell her she doesn't have to pretend with you.":
            mc "You don't have to say it's fine. Not to me."
            $ attend("natsuki", 1)
            n 1l "I know. That's... I know. I can't talk about it right now. Not here."
        "Say nothing, and hold the door.":
            "I pick up her bag and hold it out. She takes it, and her fingers press against mine for half a second, hard, then let go."
    "A step in the corridor. Then a knock, light and rapid. The door opens, and Monika's there, in her coat, with her breath still visible, as if she's come in from far away."
    show monika 1a zorder 2 at t11
    m 2b "I saw the light. I thought someone ought to be here. It's very late."
    "She looks at the cupcakes, hundreds of them, and her face does something I haven't seen it do. For a moment she looks truly, helplessly moved."
    m 1b "Oh. Natsuki. These are lovely. Every single one."
    n 1c "Don't be nice to me. I'll cry. I've not got the time."
    m 2a "I'm not being nice. I'm being accurate."
    "It's very quiet. Natsuki's looking at the floor. Monika's looking at Natsuki, and at me, and at the small grey panel which is already fading. She doesn't say anything about it. She doesn't have to."
    m 1a "Come on. I'll see you to your door. It's twenty minutes, if we leave now."
    n 1l "...You don't have to."
    m 2a "I know."
    "They go out together. Monika holds the door, and doesn't look back at me, and I think that's a kindness. I think she knows more about that house than I do."
    hide monika

    scene bg residential_day
    with wipeleft_scene
    "I carry six trays home, in two boxes, on the last bus, with the windows steamed. I eat one on my doorstep at one o'clock in the morning. It's lemon. There's a little face on it, and it looks cross."
    "On the lid of the box, in tiny angry capitals, someone's written: 'THE SPARE IS IN THE FRIDGE. DON'T GET ANY IDEAS.' Underneath, smaller, with a wobble: 'Thanks for staying.'"
    stop music fadeout 3.0
    return
