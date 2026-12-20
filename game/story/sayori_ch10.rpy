# Sayori route, Chapter 10: Festival Eve

default ch10_stance = ""
default ch10_stayed_late = False

label sayori_ch10:
    scene bg club_festival
    with dissolve_scene_full
    play music t8
    "The night before the festival, the club room looks the way a stage looks from the wings. Every banner is up. Every desk has a little card on it. The poems are laid out in a row, in order, ready to be read."
    "There are fewer desks than there were in September. Nobody's mentioned it. When I count them, I get four, and then I get three, and then I stop counting because it's making my hands cold."
    show natsuki 1c zorder 2 at t21
    show yuri 1a zorder 2 at t22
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
    s 4a "You're still here! I thought you'd gone. I was going to do the lanterns, but I keep forgetting where the string goes."
    mc "I can help."
    s 1k "I know. That's why I didn't ask. I was going to do it alone and have it be a surprise."
    "She's grinning, and she's exhausted, and both are real. I can see the shadows under her eyes, and the tape on her sleeve, and a fine tremor in her hands as she holds out the string."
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
            s 4a "I knew it! Oh, that's such a relief."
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
            "She doesn't look at me when she says it. She looks at me again, at last, and I realise, a beat too late, that she meant someone else."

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
    s 4r "I haven't taken anything! I only tidied!"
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
    "Sayori sees it first. She stares at it, and her face does something complicated. She isn't frightened. She looks like someone who's been shown their own handwriting."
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
    s 1a "Sleep well!"
    "She goes in. The porch light stays on until I do."
    stop music fadeout 3.0
    return
