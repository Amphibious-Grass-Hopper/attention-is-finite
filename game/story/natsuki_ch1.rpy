# Natsuki route, Chapter 1: The Chair Beside Her

default natsuki_done = []

label natsuki_ch1:
    scene bg club_day
    with dissolve_scene_full
    play music t7
    "For a moment, the whole room is holding its breath, and Natsuki's chair is the only thing that moves. It scrapes a few inches towards me, loudly, as though it's embarrassed by what it's about to do."
    show natsuki 1c zorder 2 at t11
    "She's standing behind it with her hands gripping the backrest, and her face has gone a very specific shade of pink. It isn't a blush, she'd say. It's the heat. The radiator's on."
    n 1c "Don't look at me like that. It's just a chair. It's the one nearest the shelf. That's all it is."
    "I haven't said anything. I'm not sure what face I'm making. I think it might be a smile, and I try to rearrange it into something neutral, and I'm fairly certain I fail."
    mc "I didn't say anything."
    n 4w "You were going to! I could tell! You had that look!"
    "She sits down. She sits down hard, and the chair creaks, and she folds her arms and stares at the whiteboard as if it's said something rude."
    "A long, stiff silence. I can hear her breathing. I wonder if she regrets scooting the chair, or if it's only that she can't tell me she doesn't."
    n 1l "...You can put your bag there. If you want. It's not like I made room."
    "There's a space beside her desk, about the width of a bag, that is suspiciously clear. I put my bag in it, and she doesn't look, and her ears go redder."

    $ natsuki_done = []
    jump .menu_loop

label .menu_loop:
    if len(natsuki_done) >= 2:
        jump .after
    "She's tapping a pencil against her notebook. She isn't looking at me, but I think there's a list somewhere in her head. I think she's been writing it for days."
    n 1c "Right. So. There are a few things we could do. I'm not saying we should. I'm just saying there are things."
    n 4b "And if you think I planned any of them, I didn't. They just sort of came to me."
    menu:
        "Try a cupcake from the tin she keeps hidden." if "cupcake" not in natsuki_done:
            mc "What about the tin you keep in your bag? Can I try one?"
            $ natsuki_done.append("cupcake")
            jump .cupcake
        "Ask to borrow a manga volume." if "manga" not in natsuki_done:
            mc "Can I borrow a manga? One you really like."
            $ natsuki_done.append("manga")
            jump .manga
        "Look at the shelf with her." if "shelf" not in natsuki_done:
            mc "Can you show me your shelf? The one by the window."
            $ natsuki_done.append("shelf")
            jump .shelf
        "Walk to the corner shop together." if "walk" not in natsuki_done:
            mc "Want to walk to the corner shop? I'm starving."
            $ natsuki_done.append("walk")
            jump .walk

label .cupcake:
    $ attend("natsuki", 1)
    "She goes very still. Then, with the air of someone defusing a bomb, she reaches into her bag and takes out a small tin. It's blue, with a faded picture of a cat, and it's clearly been opened a lot."
    n 1c "These are rejects. Obviously. I'm only getting rid of them so they don't go to waste."
    "She lifts the lid. Inside there are four cupcakes, each in its own paper case, each with a tiny, perfect icing face. They don't look like rejects. They look like they were made by someone who was very, very careful."
    mc "They look amazing."
    n 4w "They do NOT. The icing's too thick on that one, and that one's slightly lopsided, and..."
    "She stops. I've bitten into one. It's soft and vanilla-sweet, with a small surprise of strawberry in the middle."
    n 1l "Well? Say something. Don't just chew."
    mc "It's really good. Honestly."
    n 5s "...Oh. Well. Obviously. I mean. Of course it is."
    "She turns away, quickly, and fiddles with the tin lid, and I can see her trying not to smile and losing."
    jump .menu_loop

label .manga:
    $ attend("natsuki", 1)
    "I've gone and asked the wrong question. I know it as soon as the words are out. She gets the look of someone who's been handed something fragile, and told to be careful with it, and not told why."
    n 1c "I don't lend them. It's a rule. People bend the spines."
    mc "I wouldn't bend it."
    n 1g "You say that now."
    "She glares at me for a full five seconds. Then she gets up, crosses to the shelf, and runs a finger along the spines, and pulls one out. It's a paperback with a soft, rubbed cover, and a corner that's been mended with tape."
    n 1l "This one. It's... it's about a girl who bakes. It's not even a good one. It's just my favourite. Don't tell anyone."
    "She holds it out with both hands, like a plate she's afraid to drop. When I take it, her fingers brush mine, and she snatches her hand back and wipes it on her skirt."
    n 4w "Don't get any ideas! I just don't want it to stay on the shelf and be lonely!"
    jump .menu_loop

label .shelf:
    $ attend("natsuki", 2)
    "The shelf by the window is hers. I've known it for weeks, without anybody saying it. It's the only bit of the club room with any colour, a crowded row of spines in pinks and blues and a hundred shades of orange."
    "She stands in front of it, and she doesn't say anything for a while. She seems to be deciding how much of it to show."
    n 1c "It's not tidy. I know it's not. Monika says it should be alphabetical, but that's stupid, because then I'd never find the one I want."
    "She runs her finger across the top, and each spine seems to settle, as if she's counting them."
    n 1g "There's room. At the end. I left a bit, in case I got a new one. It's... I always leave a space."
    mc "Why?"
    n 1l "So there's somewhere for the next thing to go. It's stupid. Forget it."
    "She doesn't say what she means. I think it's the most honest thing she's said all week. I leave it exactly where it is."
    jump .menu_loop

label .walk:
    $ attend("natsuki", 1)
    scene bg corridor
    with wipeleft_scene
    "The corner shop is three streets away, and she makes a point of walking half a step ahead of me the whole way, with her hands in her pockets and her chin up."
    show natsuki 1c zorder 2 at t11
    n 1c "I'm only going because I need a pen. It's not because you asked."
    "At the shop, she buys a pen, and a small bag of strawberry sweets, and she hesitates at the counter, and then buys a second bag. She doesn't say who it's for. She holds it out to me the second we're outside, without looking."
    n 4w "It was two for one. Don't read into it."
    "I'm fairly sure it wasn't two for one. I take the bag, and say thank you, and she nods stiffly and starts walking again, very fast. She's biting her lip. She's trying not to grin."
    scene bg club_day
    with wipeleft_scene
    show natsuki 1c zorder 2 at t11
    "Back in the club room, she drops into her seat as though she's never left it, and pulls out her notebook, and becomes extremely interested in a blank page."
    jump .menu_loop

label .after:
    scene bg club_day
    with dissolve_scene_full
    play music t7
    show natsuki 1c zorder 2 at t11
    "By the time the bell goes, she's scribbled a list of things in the back of her notebook, and rubbed most of it out. I can see the ghost of it. It says 'tomorrow' and 'bring more' and a word that's been crossed out so hard that the paper's torn."
    n 1c "So. Same time tomorrow. I'm not asking. I'm just saying that if you happen to be here, it'd be fine."
    menu:
        "Say you'll be there.":
            mc "I'll be here."
            $ attend("natsuki", 1)
            n 5s "...Good. I mean, it's fine. Whatever."
            "She grabs her bag and goes, fast, and I catch the very corner of a smile before the door swings shut."
        "Ask if she's okay.":
            mc "Are you okay? You seem... a bit wound up."
            $ aware += 1
            n 1g "I'm always wound up. It's called being awake."
            n 1l "I'm fine. I just don't... I'm not used to someone staying. That's all."
            "She doesn't wait for me to answer. I watch her go, and I think about how much she told me in that one sentence."
        "Tease her gently.":
            mc "You planned all that, didn't you."
            $ attend("natsuki", 1)
            n 4w "I did NOT! Shut up! I just... remembered!"
            "She flees, bright red, and I hear her trip on the threshold, and then say something very rude, and then, a second later, laugh."

    scene bg residential_day
    with wipeleft_scene
    "On the way home, I realise I've got her manga in my bag. I take it out at the corner and look at the cover. On the back, in a faint pencil, there's a small handwritten line I almost miss: 'Please be careful with this one.'"
    "Underneath it, in the same hand, a bit smaller: 'And with me.'"
    "I put it back in my bag, very gently. I walk the rest of the way as if it might spill."
    stop music fadeout 3.0
    return
