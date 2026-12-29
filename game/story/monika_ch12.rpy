# Monika route, Chapter 12: After
# One short epilogue per ending. Called from the ending labels in route_monika.rpy.

label monika_after(kind):
    call m12_prelude(kind)
    call m12_note(kind)
    if kind == "partner":
        scene bg club_day
        with dissolve_cg
        play music t2
        "On Monday the sheet on the corkboard has been taken down. In its place there's a smaller one, on lined paper, in pencil: 'Meeting at 3:30. Come if you like. Stay if you want. Leave if you need to.'"
        show monika 1a zorder 2 at t11
        "She's at the whiteboard. It's blank. She's not wiping it, or writing on it. She's just looking at it, with a cup of tea in her hand that someone else made."
        m 1b "I'm trying a thing. It's called not knowing what happens next."
        mc "How is it?"
        m 1a "Awful. I'd like to do it again tomorrow."
        $ afr_absent = afr_pick_absent("monika")
        $ afr_absent_name = afr_gname[afr_absent]
        if afr_absent == "sayori":
            show natsuki 1c zorder 2 at t21
            "Natsuki comes in with the biscuits. She sits. She doesn't look at the other chair."
            "Sayori's chair is by the door. She doesn't come in. Nobody moves it, and nobody says her name."
            hide natsuki
        elif afr_absent == "natsuki":
            show sayori 1a zorder 2 at t21
            "Sayori comes in with the biscuits. She puts them down and takes a seat, and she doesn't call into the corridor."
            "Natsuki's chair is by the cupboard. She doesn't come in. Nobody moves it, and nobody says her name."
            hide sayori
        else:
            show sayori 1a zorder 2 at t21
            show natsuki 1c zorder 2 at t22
            "The door opens, and Sayori and Natsuki come in, arguing about the biscuits. Nobody looks at the clock. Monika doesn't, either. I notice, because I've been watching her hands, and they've stopped counting."
            hide sayori
            hide natsuki
            "Yuri's chair is under the clock. She doesn't come in. Nobody moves it, and nobody says her name."
        "After, in the music corridor, she plays me the tune that turns aside. This time, she lets it turn. It goes somewhere I didn't expect, and she laughs, and says, 'Oh. So that's where it goes.'"
    elif kind == "bad":
        scene bg club_day
        with dissolve_cg
        "The next meeting is on the board in her handwriting. Two names. A time. No 'come if you like.'"
        show monika 1a zorder 2 at t11
        "She has made tea for four and poured two cups. The other two sit on the side, still full. She hasn't thrown them out. Throwing them out would be a decision, and she is trying, now, not to make one more."
        m 1c "I wrote the note. I said we were using the room for paperwork. It isn't a lie if I do some paperwork."
        mc "You could tell them to come."
        m 1d "If they come, I'll host. I'll be wonderful. And I'll watch your eyes to see who you greet first, and I will hate myself for watching, and I will do it anyway. That's the thing you rewarded. The watching. The fixing. The being ahead of the room."
        "She turns the ruler over in her hands. She doesn't pick up the pen."
        m 1a "I miss them. I need you to hear that I miss them and I still won't unlock the door, because unlocking it feels like asking you to leave. You let me become the person who would rather miss them."
        "We drink the two cups. The other two go cold. She washes all four, carefully, and puts them back in a row, and for a moment the row looks like a club. Then she turns the spare chairs to face the wall, so she doesn't have to see them waiting."
    elif kind == "partnership":
        scene bg residential_day
        with dissolve_cg
        play music t2
        show monika 1a zorder 2 at t11
        "We build it small, as she said. A Tuesday and a Friday. A rule that the whiteboard stays blank on weekends. A key that lives in a shared jar, not around a neck."
        m 1b "I'm going to be bad at this. I'd like you to tell me when."
        mc "I will."
        m 1a "That's the nicest thing anyone's ever promised me. Please don't let it go to my head."
        "She looks, for a moment, at something to my left. A bit above and behind. The place where, if there's anything watching, it would be. She nods, slightly, and I think it's thanks."
    elif kind == "honest":
        scene bg club_day
        with dissolve_cg
        play music t6
        show monika 1c zorder 2 at t11
        "We don't finish it. That's the whole agreement. She keeps a notebook, a new one, and in it she writes the date and the minutes and a single honest line."
        m 1c "Today's line: I don't know if I love you, or if I love being someone you can't look away from."
        mc "That's allowed."
        m 1a "Is it? Good. Tomorrow's will be different. Or it won't, and then we'll know something."
        "She closes the book, without the rubber band. She leaves it on the table, open to the day. I find, at the end of the week, that I've started doing the same."
    elif kind == "adjourned":
        scene black
        with dissolve_cg
        show monika 1c zorder 2 at t11
        "She holds the door. She waits until I'm through. She waits until I've gone down the corridor, and past the corner, and a little way beyond it. She is, I think, being very careful not to watch."
        "Behind me, the club room is quiet. Then there's a single, soft sound. It might be a chair. It might be a pen being put down, a bit crooked, on a table."
        "I stand there a long time, in a corridor with no more corridor in it. And then, because I can't not, I turn and look."
        "The door is open. The light is on. She's at the whiteboard, facing the room, and she's writing, very slowly, something I can't read. She doesn't look back. I think it's the kindest thing she's ever done."
    if kind in ("partner", "partnership", "honest"):
        call m12_week(kind)
    return

# ---------------------------------------------------------------
# The Monday after: her road, the principal, and the cups.
# ---------------------------------------------------------------
label m12_prelude(kind):
    scene bg residential_day
    with dissolve_scene_full
    play music t2
    $ m12_kept, m12_broke = afr_promise_totals()
    "On Monday I walk to school by her road, which isn't on my way. The houses are white, and gated, and asleep. A single magpie is doing a long, pleased inventory of a lawn."
    if nb_monika_resident:
        $ afr_cameo("resident", "casual", "smile", "right")
        "A man in a gardening jacket straightens up from the next gate along, secateurs in one hand. I think it's the man from the bus shelter, minus the newspaper."
        resident "Morning. Number thirty-one. You're the one from the bus shelter."
        if m11_mum in ("stayed", "said", "away"):
            resident "I heard it on Saturday night. The piano. With the window open. It went on past where it always stops, and I stood in my own garden in my slippers and listened to the end of a tune I've been hearing the first sixty bars of for nineteen years."
            $ afr_cameo("resident", "casual", "sad", "right")
            resident "I nearly went round to tell her. I didn't. It didn't seem like mine to say. But somebody ought to."
        else:
            resident "I didn't hear the piano this weekend. First time in a year. I hope that's good news. I'm choosing to think it's good news."
        $ afr_cameo_hide("resident")
    else:
        "From somewhere behind a very high hedge, a piano is playing. It's the same tune, but it goes on, now, past a place where I'd have said it ought to stop."
    if kind == "bad":
        "I walk past her gate, and it doesn't open for me. I wait a moment. I think I'd have liked it to."
    else:
        "As I pass her gate, it opens before I get there. For a moment I think it's for me. Then I see it's a delivery van, and I laugh, and she'd have laughed too."
    scene bg corridor_festival
    with dissolve_scene_full
    if m10_staff == "told":
        $ afr_cameo("principal", "uniform", "neutral", "right")
        "Mr. Aoki is waiting by the notice board, hands behind his back, and for once he isn't looking at the bunting. He's looking at me, and he seems nervous about it."
        principal "A word, if you've got a moment. I took your advice. I had Monika in on Friday and didn't mention the festival once. I asked her how she was, and she said she was fine, and then she cried for twenty minutes in my office."
        principal "I'm a little embarrassed to say that I've been writing 'excellent' on her reports for three years, and I couldn't tell you what colour her eyes are. I'm learning. Slowly. But I'm learning."
        $ afr_cameo_hide("principal")
    elif m10_staff == "praised":
        $ afr_cameo("principal", "uniform", "neutral", "right")
        "Mr. Aoki is rocking on his heels by the notice board, glowing, with a folder under his arm. He doesn't wait for me to reach him."
        principal "The festival was a triumph. A triumph! Monika is a credit to the school."
        $ afr_cameo_hide("principal")
        "He says it to the notice board, where a pinned flyer says 'Hartley Prize: Applications Open.' I read it twice. I think about a hand on a shoulder, placed, like a hand on a trophy."
    else:
        "The principal's door is open as I pass. He's on the phone, saying something about 'the girl who runs the literature club', and 'frankly, a remarkable asset.' I keep walking."
    if m12_kept > m12_broke:
        "On the club room table, there's a mug with my name on it, in her neat, firm writing, and tucked under it a folded index card: 'You kept most of what you said. It matters more than you'd think. M.'"
    elif m12_broke > m12_kept:
        "On the club room table, there's a mug with my name on it, in her neat, firm writing, and tucked under it a folded index card: 'You didn't always manage it. I know. I'm not keeping score any more. (I am. I'm trying not to.) M.'"
    else:
        "On the club room table, there's a mug with my name on it, in her neat, firm writing, and tucked under it a folded index card: 'Half and half. I'll take it. M.'"
    if keepsakes["monika"]:
        $ m12_keep = keepsakes["monika"][0]
        "In my pocket, [m12_keep] sits where I left it. I take it out. It's the size of a small, ordinary thing, and it feels like a house key. I put it back."
    "The club room door is open. There's a plate of Natsuki's cupcakes, and a vase with a single lily in it, and on the whiteboard, in all four colours, in a hand I've never seen on that board before, somebody's written: 'Meeting at three. No agenda.'"
    stop music fadeout 2.0
    return
