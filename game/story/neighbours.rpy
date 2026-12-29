# Neighbour scenes. The four neighbours live around the girls' homes and see what the club never does.
# They keep a role name ("Neighbour") until they introduce themselves in the story (cast_intro).
#   Mrs. Ishida (elderly)   next to Sayori      label nb_elderly_sayori   (Sayori ch7)
#   Kenji (young man)       Natsuki's street    label nb_young_m_natsuki  (Natsuki ch7)
#   Emi (young woman)       next to Yuri        label nb_young_f_yuri     (Yuri ch7)
#   Mr. Watanabe (resident) Monika's road       label nb_resident_monika  (Monika ch7)
# nb_street is a random moment on the way home during Act 2 that reacts to who is being neglected.
# The names are invented placeholders and can be changed in the cast_intro lines.

default nb_sayori_told = False
default nb_natsuki_heard = False
default nb_natsuki_adult = False
default nb_yuri_neighbour = False
default nb_monika_resident = False
default nb_street_count = 0

define nb_watch = {
    "sayori": "That girl with the red bow was at the end of your road again last night. Just standing there, facing away from her own house. I nearly went out with a coat.",
    "natsuki": "The little one with the pink hair was at your gate this morning, glaring at your window like it owed her money. Then she left a paper bag on your step. Check your step.",
    "yuri": "The tall quiet one sat in the bus shelter across from you for an hour yesterday. She had a book open and she never turned the page.",
    "monika": "The one who looks like she runs everything was on your corner, checking her watch, as if you were late for something. She left when you didn't come out."}

define nb_watch_after = {
    "sayori": "She lives next door, so it should be unremarkable. It's the facing away that I can't stop turning over.",
    "natsuki": "I check the step on the way in. There's nothing there. I'm fairly sure I never told her which house was mine.",
    "yuri": "I don't think Yuri has ever been to this end of town. I look at the bus shelter on my way past, and the bench is empty, and slightly warm, or I imagine it is.",
    "monika": "I'm fairly sure I never told her where I live. I'm fairly sure she knew it anyway."}

label nb_elderly_sayori:
    $ afr_cameo("neighbour_elderly", "casual", "neutral", "right")
    "A window scrapes open in the house on Sayori's other side, and a face appears over the sill, small and creased and very bright-eyed. I'd have said nobody had looked out of that window in years."
    neighbour_elderly "You're the boy from next door. Don't look so startled. I've watched you cross that gap since you were this high."
    "She holds a hand flat at roughly the height of a dustbin."
    $ afr_cameo("neighbour_elderly", "casual", "wavehappy", "right")
    neighbour_elderly "Mrs. Ishida. I'd say pleased to meet you, but we both know I've been waving at you for years."
    $ cast_intro("neighbour_elderly", "Mrs. Ishida")
    mc "Sorry. I'm... sorry, I never knew your name."
    $ afr_cameo("neighbour_elderly", "casual", "neutral", "right")
    neighbour_elderly "Nobody ever does. It's the price of a quiet life. Now. Her mother rang me on Tuesday."
    $ afr_cameo("neighbour_elderly", "casual", "sad", "right")
    neighbour_elderly "She asked me to look at the curtains in the evening and tell her whether the lamp was on. It's been on all night, every night, for a week. I don't think that child is sleeping."
    "I hadn't known there was a whole street keeping watch on her, a net of small people, strung up in the dark. I'm not sure whether that makes me feel better or much worse."
    if neglect["sayori"] >= 2 or attention["sayori"] < max(attention.values()):
        neighbour_elderly "And you haven't been round much, have you? No. I'm not scolding. I'm only noticing. It's what old women are for."
        "It lands anyway. I look at my shoes."
    else:
        neighbour_elderly "I've seen you going in and out, though. So somebody's looking after her. Good. That matters more than people think."
    menu:
        "Ask what else she's seen.":
            mc "What else have you seen? Anything. Even if it's small."
            neighbour_elderly "She puts the bins out a week late, now. She used to sing, you know. In the mornings, through the wall, dreadfully off-key. I'd bang on the pipes and she'd laugh and sing louder."
            $ afr_cameo("neighbour_elderly", "casual", "sad", "right")
            neighbour_elderly "I haven't had to bang on the pipes in a month. I miss it more than I'd have guessed."
        "Thank her for watching out.":
            mc "Thank you. For keeping an eye out. I didn't know anyone was."
            $ afr_cameo("neighbour_elderly", "casual", "laughing", "right")
            neighbour_elderly "Someone should. It took her mother driving three hours to make me realise nobody was. That's on me as much as anyone."
            $ attend("sayori", 1)
        "Say you're going in now.":
            mc "I'm going in now. I'll stay as long as she needs."
            $ afr_cameo("neighbour_elderly", "casual", "wavehappy", "right")
            neighbour_elderly "Then take these. They're warm. She won't eat dinner, but I've never known that girl refuse a bun."
            "A paper bag arrives over the fence, held at the end of a thin arm. It's warm through the paper, and it smells of cinnamon and sugar."
            $ attend("sayori", 1)
    $ nb_sayori_told = True
    neighbour_elderly "Mind the third step. It's loose. It's been loose since the nineties."
    $ afr_cameo_hide("neighbour_elderly")
    "The window scrapes shut. In the glass, for a second, the lamp in Sayori's room is the only light on the whole street."
    return

label nb_young_m_natsuki:
    "I'm still looking at the door when footsteps come up behind me, unhurried, with the rustle of a carrier bag. A young man stops at the kerb a few doors up. He looks at me the way you look at a stray that might be lost."
    $ afr_cameo("neighbour_young_m", "casual", "neutral", "right")
    neighbour_young_m "You've been standing there a while. I'm not having a go. I live at number twelve. You're a friend of hers? The girl at the green door?"
    mc "Natsuki. Yeah."
    $ afr_cameo("neighbour_young_m", "casual", "scratch", "right")
    neighbour_young_m "Kenji. Look, I... I don't know how to say this without sounding like I'm in her business. The walls in these houses are thin. I hear things."
    $ cast_intro("neighbour_young_m", "Kenji")
    "He says it to the pavement, not to me. His carrier bag swings against his knee."
    $ afr_cameo("neighbour_young_m", "casual", "neutral", "right")
    neighbour_young_m "Not every night. A man's voice, shouting, mostly. Furniture. Once, something breaking, and then it goes quiet, in a way that's worse than the noise."
    "My stomach turns over, slowly, like something finding out what it already knew."
    neighbour_young_m "And the morning after, I hear her in the yard. She doesn't cry. She just stands out there, as if she's practising being fine."
    "I don't say anything. I don't think I can. Behind him, the street lamp flickers on, orange, and a moth goes straight into it."
    $ afr_cameo("neighbour_young_m", "casual", "surprised", "right")
    neighbour_young_m "I rang someone once. I said it was a noise complaint, because I didn't know what else to call it. A woman came round and spoke to him on the doorstep, and left. It was worse the week after. I haven't rung again. I feel sick about it."
    menu:
        "Ask what he thinks you should do.":
            mc "What do you think I should do? I honestly don't know what the right move is."
            $ afr_cameo("neighbour_young_m", "casual", "neutral", "right")
            neighbour_young_m "Don't confront him. Don't go knocking. Make sure she knows there's someone she can go to, a teacher, a counsellor, a helpline. And make sure it isn't only you. No single person should be the whole rope."
        "Say you'll talk to a teacher.":
            mc "I'll talk to someone at school. A teacher who'd actually know what to do."
            $ afr_cameo("neighbour_young_m", "casual", "happy", "right")
            neighbour_young_m "Good. Please. Tell them what you've seen, not what you've guessed. And tell them I'd say the same, if they want to ask me."
            $ nb_natsuki_adult = True
        "Ask whether he's seen her get hurt.":
            mc "Have you actually seen her hurt? Properly. Not just heard."
            $ afr_cameo("neighbour_young_m", "casual", "scratch", "right")
            neighbour_young_m "Sleeves, in July. Her hand held very carefully, once. That's all I'll say, because the rest is a guess, and I'd rather not guess about her."
    $ nb_natsuki_heard = True
    $ afr_cameo("neighbour_young_m", "casual", "neutral", "right")
    neighbour_young_m "She hasn't got many people. Don't be one of the ones who gets scared off. That's the only thing I really wanted to say."
    $ afr_cameo_hide("neighbour_young_m")
    "He goes up the road with his shopping, and lets himself into number twelve. I stay where I am a little longer. Two doors down, a light goes out."
    return

label nb_young_f_yuri:
    "The gate next door clicks as I come down the path. A woman in a long cardigan is bringing in a basket of washing from the line, and she stops when she sees me, one sheet half folded over her arm."
    $ afr_cameo("neighbour_young_f", "casual", "wave", "right")
    neighbour_young_f "Oh! Hi. You're not one of the usual ones. Are you a friend of Yuri's?"
    mc "I think so. I hope so."
    $ afr_cameo("neighbour_young_f", "casual", "wavehappy", "right")
    neighbour_young_f "That's the best answer I've heard all week. I'm Emi. I'm next door. I work nights at the hospital, so I'm always either asleep or standing in this garden in a state."
    $ cast_intro("neighbour_young_f", "Emi")
    $ afr_cameo("neighbour_young_f", "casual", "neutral", "right")
    neighbour_young_f "Her mum asked me to keep an eye out. Yuri doesn't know, so please don't say. She'd hate being watched. She hates it more than anything."
    "I think of the thin place, the seam, the silence that feels observed. Of course she'd hate it. She already thinks everyone is."
    $ afr_cameo("neighbour_young_f", "casual", "sad", "right")
    neighbour_young_f "I've left food. I've asked her round for tea. She says thank you four times and takes nothing. I think she's scared that if she accepts one thing, she'll owe me everything."
    if daichi_seen:
        $ afr_cameo("neighbour_young_f", "casual", "neutral", "right")
        neighbour_young_f "And there've been boys at her gate. Twice. One of them had a lovely smile and he was extremely polite to me. I didn't like it at all."
        "I don't think I have to ask which one. The smile is enough."
    else:
        $ afr_cameo("neighbour_young_f", "casual", "neutral", "right")
        neighbour_young_f "And some kids from your school stand across the road sometimes. They don't do anything. They just stand there, and she doesn't come out until they've gone."
    menu:
        "Ask her to keep inviting Yuri.":
            mc "Please keep asking. Even if she says no. I think it matters that someone keeps asking."
            $ afr_cameo("neighbour_young_f", "casual", "wavehappy", "right")
            neighbour_young_f "Oh, I will. I'm stubborn. It's a nurse thing. You get used to people saying no to you."
        "Say you'll tell Yuri she's been asked about.":
            mc "I don't like keeping it from her. She'll know somehow, and then she'll trust us less."
            neighbour_young_f "Hm. You might be right. Give it time, though? Let her get used to me waving first. I'll tell her myself when she's ready."
        "Ask about Yuri's mum.":
            mc "Does her mum come often? Yuri says Sundays."
            $ afr_cameo("neighbour_young_f", "casual", "sad", "right")
            neighbour_young_f "Most Sundays. Always on the train, always gone before dark. She stands at that gate for a good minute before she goes, as if she's hoping the door will open by itself."
    $ nb_yuri_neighbour = True
    $ afr_cameo("neighbour_young_f", "casual", "happy", "right")
    neighbour_young_f "Anyway. Thank you for not looking away from her. People do. Mind how you go."
    $ afr_cameo_hide("neighbour_young_f")
    "She goes back to her washing. I look back once. In the upstairs window there's a pale shape, and I can't tell whether it's Yuri or the curtain."
    return

label nb_resident_monika:
    "The bus shelter at the end of the road is the only thing on it that isn't white, or gated, or both. I sit on the bench and let my legs stop shaking."
    $ afr_cameo("resident", "casual", "neutral", "right")
    "A man is sitting at the other end of it with a folded newspaper he's clearly not reading. He's about sixty, with the straight-backed look of someone who's lived somewhere long enough to feel responsible for it."
    resident "You came out of the white house at the top. Don't worry. I'm not about to tell you off. I've never seen anybody come out of that house who wasn't staff."
    mc "I'm... a friend of Monika's. From school."
    $ afr_cameo("resident", "casual", "serious", "right")
    resident "Watanabe. Number thirty-one. I've lived on this road nineteen years, and I've never once seen that front door opened from the outside."
    $ cast_intro("resident", "Mr. Watanabe")
    $ afr_cameo("resident", "casual", "neutral", "right")
    resident "Cars go in. Cars go out. Her parents, I assume. I wouldn't know them in the street. They've never waved."
    $ afr_cameo("resident", "casual", "pocket", "right")
    resident "But the piano. In the evenings, with the window open, you can hear it all the way down here. The same piece, every night, and it's never finished. She always stops on the same bar and starts again. I've started humming that bar on my walk. I don't think I've ever heard how it ends."
    "I look at him for a long moment. The tune that turns aside. I think I know which bar he means."
    menu:
        "Ask if he's ever spoken to her.":
            mc "Have you ever talked to her? Even once?"
            $ afr_cameo("resident", "casual", "sad", "right")
            resident "I waved, once. Years ago. She waved back, very correctly, like she was practising that too. I've felt rotten about it since. A child shouldn't wave like it's a skill."
        "Ask what he'd say to her.":
            mc "If you could say something to her, what would it be?"
            $ afr_cameo("resident", "casual", "smile", "right")
            resident "That I'd like to hear the end. That the road would like to hear the end. I don't think she knows anyone's listening, and I don't think she'd believe it if I said so."
        "Just listen.":
            "I don't say anything. Somewhere behind us, up the hill, a window is open, and it's very quiet, and for a moment I wait for the first note."
    $ nb_monika_resident = True
    $ afr_cameo("resident", "casual", "neutral", "right")
    resident "Here's your bus. Go home. Tell her, if you're any good at that sort of thing, that the road noticed."
    $ afr_cameo_hide("resident")
    return

label nb_street:
    python:
        nb_street_count += 1
        nb_worst = afr_most_neglected()
        nb_wl = neglect.get(nb_worst, 0)
    scene bg residential_day
    with dissolve_scene_full
    if nb_wl >= 3:
        $ afr_cameo("neighbour_elderly", "casual", "neutral", "right")
        "On the way past, a voice from the front garden stops me. A small woman with a watering can is peering at me over a hedge, and she seems to know me."
        neighbour_elderly "[nb_watch[nb_worst]]"
        "I laugh, because I don't know what else to do. She doesn't."
        $ afr_cameo_hide("neighbour_elderly")
        "[nb_watch_after[nb_worst]]"
        $ neglect[nb_worst] = max(0, neglect[nb_worst] - 1)
    elif aware >= 2:
        "A man is leaning on his gate at the corner with a folded newspaper, and he lifts it an inch as I pass, the way you'd tip a hat."
        $ afr_cameo("resident", "casual", "smile", "right")
        resident "Lovely morning for it."
        "He says it with a nod and a lift of his newspaper, and I say it is, and I walk on. Two steps later I realise I've heard it before, in the same voice, at the same angle, down to the cough at the end."
        call flicker
        $ afr_cameo("resident", "casual", "smile", "right")
        resident "Lovely morning for it."
        $ afr_cameo_hide("resident")
        "When I look back he's smiling at nothing, with the newspaper held up exactly as before. I don't turn around again."
        $ noticed += 1
    else:
        "Someone is crouched by a bike at the kerb with oil up to his wrists, and he glances up as my shadow falls across the chain."
        $ afr_cameo("neighbour_young_m", "casual", "happy", "right")
        neighbour_young_m "Hey. You're the one who always looks like he's about to be late. Good luck with it."
        "I nod and say thanks, and he grins and goes back to oiling his bike chain. It's an ordinary street, and it's an ordinary morning, and for about ten seconds I let myself believe in it."
        $ afr_cameo_hide("neighbour_young_m")
    return
