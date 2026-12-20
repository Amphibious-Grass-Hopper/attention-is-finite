# Natsuki route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_natsuki.rpy.

label natsuki_after(kind):
    if kind == "good":
        scene bg residential_day
        with dissolve_cg
        play music t2
        "On Monday, there's a gap on the shelf, at the end of the row. It's about the width of a paperback. Nobody fills it. Natsuki stands in front of it for a moment, then nods, as if confirming something, and goes to her desk."
        show natsuki 1c zorder 2 at t11
        "She's quieter, today. Not sad. Just quieter, like a house after a party. She keeps looking at the clock. At lunch, she stands up very suddenly, and picks up her bag, and says, in a rush, 'I'm going to see Ms. Hartley. About the thing. Don't come. I'm just telling you.'"
        mc "Okay. I'll be here."
        n 1l "...I know you will."
        "She goes. I sit, and I don't count anything. She comes back forty minutes later with red eyes, and a leaflet she shoves into her bag, and a small, shaky, astonished smile."
        n 5s "She didn't say it was nothing. She said it wasn't, and that I'd done the right thing to say. I don't know what happens next. But she said we'd work it out."
        "It isn't a happy ending. It's something better, or at least something truer. She sits down. She takes out a tin. She puts a cupcake on my desk, with a tiny face, and says, 'It's not an apology. It's just... it's for being here.'"
        "I eat it. It's strawberry in the middle."
    elif kind == "bad":
        scene black
        with dissolve_cg
        "The club room's very bright, and very neat. There's a shelf on the far wall, and everything on it has a label. A tin. A jar. A cup. A small card with a name."
        show natsuki 1a zorder 2 at t11
        "Natsuki's standing by it, with her hands folded, and the smile she wears when she's sure. She doesn't look sad. She doesn't look angry. She looks like someone who has finally got the shelf right."
        n 1a "It's much better, isn't it? Everything in its place. Nothing to spill."
        "I look at the shelf. I look at the cards. On the one nearest me, in tiny neat capitals, there's a word that I know is mine, and under it, a single line: 'KEEP.'"
        mc "Where is everyone?"
        n 4c "Who?"
        "She asks it lightly. I open my mouth, and I know there's a list. I can feel the shapes of it, like the dents in a pillow. But I can't read it."
        n 1a "Don't worry about it. It's tidy now. There's exactly enough room."
        "On the wall behind her, the clock has stopped at five past three. Neither of us seems to mind."
    elif kind == "shelf":
        scene bg club_day
        with dissolve_cg
        "The club room, after school. The light's gold. The shelf by the window has a few more books on it than it did last week, and a small blue tin in the middle, and a handwritten label: 'SHARED.'"
        show natsuki 1a zorder 2 at t11
        "Natsuki's at the window, with her chin on her arms, looking out. She's kept the shelf. She's kept it nice. She's kept it hers. But there's a gap on the left, the width of a hand, and I notice she hasn't labelled it."
        n 1c "I left that for the next thing. I'm not saying it's for you. It's just there."
        "I put my bag on the floor beneath it. She doesn't say anything. But she pulls the chair out beside her with her foot, the way she did on the first day, and doesn't look round."
    elif kind == "labelled":
        scene black
        with dissolve_cg
        "There's a small, tidy label in the corner of the screen, a flat white rectangle with a single word on it. It's my name. It sits there, neat and calm, like a tag on a jar."
        show natsuki 1a zorder 2 at t11
        "Natsuki looks at it with a quiet, satisfied smile, the smile of someone finishing a long puzzle. She hasn't blinked. She's been very careful with the edges."
        n 1a "There. Now you can't get lost."
        "The quit button's a faint grey, set into the frame. I look at it, and I don't press it. I'm not sure I'm allowed. I'm not sure I want to."
        n 1l "I'll look after you. I'm good at this. It's the one thing I'm good at."
    else:
        scene bg club_day
        with dissolve_cg
        "Saturday. The cooking room. The oven's warm, and there are two aprons on the hook, one pink with a frill, one blue with a stain that won't come out."
        show natsuki 1a zorder 2 at t11
        "Natsuki's holding a spoon like a conductor's baton. She's explaining the right way to fold a batter, with total authority, and I'm doing it wrong on purpose, because I like the way she corrects me."
        n 4b "No! Not like that! You're knocking all the air out! Honestly. You're hopeless."
        mc "Show me again."
        n 1l "...Fine. But you've got to listen this time."
        "She stands behind me, and puts her hand over mine on the spatula, and shows me. The batter folds in a long slow ribbon. We both watch it settle."
        "There's no panel in the corner. No numbers. Just two of us, and the warm room, and a tray of tiny cat faces, waiting to be made."
    return
