# Yuri route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_yuri.rpy.

label yuri_after(kind):
    if kind == "together":
        scene bg residential_day
        with dissolve_cg
        play music t2
        "On Monday, the library smells of dust and cut grass, because someone's left a window open. Yuri's in her usual seat, with a book she isn't reading."
        "The corner's still there. It's a faint pale line, easy to miss, like the seam of a well-made coat. Neither of us mentions it. But when I sit beside her, she moves her chair half an inch, so our shoulders are nearly touching, and I understand that's the answer."
        show natsuki 1c zorder 2 at t21
        show sayori 1a zorder 2 at t22
        "The door opens, and Natsuki barges in with a plate of cupcakes, followed by Sayori, who's carrying a thermos and trying to look as if she's not carrying it for Yuri."
        n 4b "Don't make it weird. I just made too many."
        s 4a "We brought tea! The smoky one. We think. Natsuki said it smells like a bonfire."
        "Yuri looks at them, and then at me, and her whole face changes. I've seen her smile in a hundred ways. This is the first I'd call easy."
        hide natsuki
        hide sayori
        "That night, in the margin of the book, I find a line in her tiny hand: 'I left the last page blank. I'm going to start filling it in tomorrow. Would you like to help?'"
        "I write 'yes'. The pencil doesn't go through the page this time. It just rests there, and the word looks right."
    elif kind == "dark":
        scene black
        with dissolve_cg
        "I don't remember leaving the library. I remember that the lamp was green, and that it was warm."
        "There's a small room, with a window and a desk and a chair. There's a pot of tea on the desk that never seems to go cold. There are books on the walls, and every one of them is a book I'd have liked."
        show yuri 1a zorder 2 at t11
        "Yuri's there, as she always is, reading in the other chair. She looks up every few minutes, to check I'm still there, and each time she smiles, as though it's a small surprise."
        y 1a "Are you comfortable? I can open the window. I can change the book."
        mc "I'm fine."
        "It's true. That's the strange part. I don't want for anything. I try to remember what I might have wanted, and I can think of a lot of names, but they've lost their faces, like words repeated too often."
        "In the corner of the ceiling, very faintly, a pale line runs from wall to wall. It hasn't moved. It doesn't need to."
        y 1u "You're not sad? I'd understand. I just want you to be sure. It's a very quiet life."
        "I tell her I'm not sad. It's easy. She's very kind. I stay."
    elif kind == "bad":
        scene black
        with dissolve_cg
        "The club room, in the dark. A single desk lamp. The chair across from me is empty, and the one beside me is empty, and the one beside that."
        show yuri 1a zorder 2 at t11
        "Yuri sits very close. She's wearing a cardigan I haven't seen before. She's holding the shoebox on her lap, and it's so full that the lid doesn't close."
        y 1a "I kept everything. I kept all of it. Look. Your tickets, your pens, the chair you sat in on the first day."
        "She sets the box down, and lifts out a single slip of paper, and holds it up to the light. I can't read it. It's covered in names, in her small neat writing, and each one has been crossed out, very gently, with a single line."
        y 2a "I didn't want them to hurt. I only wanted them somewhere safe. It's very quiet where they are."
        "I listen. She's right. There's no one in the hall, no footsteps, no laughter. Even the radiator has stopped ticking."
        y 1u "It's only us now. It's what you said you wanted."
        "I did say that. I remember saying it. I don't remember what I meant."
    elif kind == "held":
        scene bg club_day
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
        "Sayori's laughing at something Natsuki's said. Monika's sitting very straight, watching them, with a look I can't quite name. It looks like someone being given back something she thought she'd lost."
        "In the corner of the ceiling, the pale line is still there. But for once, nobody's looking at it."
    else:
        scene bg club_day
        with dissolve_cg
        "Afternoon, and the club room's loud. Natsuki's complaining about the length of the next assignment. Sayori's trying to balance a pencil on her nose. Someone's put the radio on, and it's playing a song none of us knows."
        show yuri 1a zorder 2 at t11
        "Yuri sits among them, a little apart, with her book on her knee. She's turned her chair to face the room. She isn't reading. She's listening."
        y 2a "What's the assignment about, again? I wasn't paying attention."
        n 1c "You never pay attention. It's about weather."
        y 3a "Oh. I like weather. It's the one thing that's different every time."
        "She smiles at the room, and the room, for a moment, smiles back."
    return
