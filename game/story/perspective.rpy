# Perspective switches: a title card, then a short scene from inside one girl's head.
# The card art lives in mod_assets/perspective/.

image persp_mc = "mod_assets/perspective/mc.png"
image persp_sayori = "mod_assets/perspective/sayori.png"
image persp_natsuki = "mod_assets/perspective/natsuki.png"
image persp_yuri = "mod_assets/perspective/yuri.png"
image persp_monika = "mod_assets/perspective/monika.png"

# The cards are shown smaller than the screen so they stay sharp. Change persp_zoom to resize them
# (1.0 fills the screen, 0.67 is two thirds, 0.33 is one third).
define persp_zoom = 0.67
transform persp_small:
    align (0.5, 0.5)
    zoom persp_zoom

screen persp_caption(txt):
    zorder 150
    text txt xalign 0.5 yalign 0.06 size 28 color "#ffffff" outlines [(2, "#000000", 0, 0)]

# Before we cut to someone else's head, the player gets a reason, taken from what is really happening.
label persp_leadin(who):
    if who not in girls:
        return
    $ pl_name = who.capitalize()
    $ pl_top = max(attention.values())
    if attention[who] >= pl_top and attention[who] > 0:
        "[pl_name] hasn't left my head all day. I keep wondering what she's thinking right now."
    elif neglect[who] >= 2:
        "I realise I've barely spoken to [pl_name] lately. I wonder what that looks like from where she's standing."
    elif attention[who] == 0:
        "I don't think I've really spoken to [pl_name] properly yet. I wonder what the day looked like to her."
    else:
        "My thoughts keep drifting to [pl_name], and how today must have looked from her side."
    "For a moment, I can almost see it."
    return

label persp_in(who):
    call persp_leadin(who)
    stop music fadeout 1.5
    scene black
    with Dissolve(0.8)
    $ renpy.show("persp_" + who, at_list=[persp_small])
    with Dissolve(1.0)
    $ renpy.pause(2.6, hard=True)
    scene black
    with Dissolve(0.8)
    $ pi_cap = who.capitalize() + ", a little later"
    show screen persp_caption(pi_cap)
    return

label persp_back:
    hide screen persp_caption
    scene black
    with Dissolve(0.6)
    show persp_mc at persp_small
    with Dissolve(1.0)
    $ renpy.pause(2.0, hard=True)
    scene black
    with Dissolve(0.8)
    return

# ---------------------------------------------------------------
# Monika - after Day 1
# ---------------------------------------------------------------
label persp_monika_day1:
    call persp_in("monika")
    scene bg club_day
    with dissolve_scene_full
    play music t9
    "The room empties the way it always does. Natsuki goes first, in a hurry. Sayori follows, humming. Yuri is last, pretending she needs one more minute with her tea."
    "Then it's quiet, and I let my face stop smiling. It's so tiring, sometimes, how well it works."
    "I straighten the chairs I don't need to straighten. I wipe a board nobody wrote on. These are the small, ordinary jobs that keep my hands from shaking."
    "I remember the last time. That's the part nobody else can do. The cupcakes, the dates, a girl's sleeve caught in a door. I remember it all, and every one of them is looking at me like it's a Tuesday."
    "It is a Tuesday. It was a Tuesday before, too."
    if walked_home:
        "He walked Sayori home. I watched them go from the window, her head tilted toward him, his bag bumping her elbow. I told myself that was fine. A lot of things are fine, if you say it slowly."
    else:
        "He told Sayori no. I watched her smile stay on her face a second too long, and I felt something hot and ugly in my chest that I'm not proud of. I'd have been glad for her to be happy. I'm not sure that's true, and I hate that I'm not sure."
    "There's a number in the corner of everything lately, the way there's a smudge on a lens you can't clean. It isn't really a number. It's closer to a weight."
    $ a_s = attention["sayori"]
    $ a_n = attention["natsuki"]
    $ a_y = attention["yuri"]
    $ a_m = attention["monika"]
    "Sayori, [a_s]. Natsuki, [a_n]. Yuri, [a_y]. Me, [a_m]."
    "Mine is the only one I can't stand to read twice."
    if "monika" in visited:
        "He came over to me, today. Of everyone he could have gone to, he sat down by the whiteboard and let me talk. I know exactly how long he stayed, and I'm holding onto it like a handrail on a staircase I don't trust."
    elif len(visited) > 0:
        $ vname = visited[0].capitalize()
        "He didn't come over to me today. He went to [vname] first, and I told myself that was what free time was for. I wrote his name on my clipboard, and then I rubbed it out, and wrote it again."
    else:
        "He didn't go to anyone. He just stood there, with his tea, and I couldn't tell whether that was kindness or a refusal to choose."
    "I can't be too gentle with them, or they'll notice. I can't be too firm, or they'll notice. If I do this carefully, nobody has to get hurt this time."
    "I put the chairs back in a circle of five, because that's what it should be, and I stand in the middle of it until my breathing slows."
    "Somewhere behind the walls, something clears its throat. I pretend I didn't hear."
    call persp_back
    return

# ---------------------------------------------------------------
# Sayori - after Day 2
# ---------------------------------------------------------------
label persp_sayori_day2:
    call persp_in("sayori")
    scene bg sayori_room
    with dissolve_scene_full
    play music t2
    "The sky is heavy again. It does that sometimes, like someone's put a damp blanket over the whole town and forgotten to take it off."
    "I'm lying on top of my covers with my shoes still on, which is something I'd tell someone off for."
    "I've got the biscuit tin on my stomach, and I'm eating the plain ones first so the good ones last. It's a stupid system, but it feels like having a plan."
    "My smile has been up all day, and now that it's down my face aches, like it's been holding a door open."
    "I wrote my poem so fast today. My hand just kept going, and it got to the end before I did. I don't remember choosing any of the words."
    "Is that weird? It's probably weird. I'm probably making it a bigger thing than it is. That's what I do. I make a thing out of nothing, and then I make a thing about making a thing."
    if "sayori" in visited:
        "He read it, though. He read all the way to the last line, and he didn't laugh, and he didn't look worried. He just looked like someone who was there."
        "I want so badly to be good for him. I want to be the sunny one who's easy to be around. I'd hate for him to look at me and see how tired I am, and then have to carry it."
    elif len(visited) > 0:
        $ vname = visited[0].capitalize()
        "He read [vname]'s, first. I watched them from across the room, and I pretended to be very busy with my biscuit, and I did the thing where you smile at nothing so nobody asks."
        "It's fine. It's fine. I'd have picked her too. She has the kind of poems you want to pick."
    else:
        "Nobody read it. I held it all afternoon, and by the end it had gone soft in my hand. I told myself I'd show it to him tomorrow. I'm good at tomorrow."
    "I draw on the back of my hand with a pen, the way I did when I was little. Four little people in a row, holding hands."
    "I count them. Five."
    "I count again. Four. I laugh at myself, a short little breath, because there's no one here to hear it."
    "Out the window I can see his light. It's been on for a while. I wonder if he's thinking about tomorrow. I wonder if I'm in it."
    "I don't really want anything big. I just want a place at the table that doesn't wobble."
    "I eat one more biscuit. It's a good one. It doesn't taste like anything, and I eat it anyway."
    call persp_back
    return

# ---------------------------------------------------------------
# Natsuki - after Day 3
# ---------------------------------------------------------------
label persp_natsuki_day3:
    call persp_in("natsuki")
    scene bg natsuki_kitchen
    with dissolve_scene_full
    play music t8
    "Home is quiet in the way that means don't make it louder. I take my shoes off by the door and line them up properly, because it's easier to have them neat than to explain them."
    "Dad's shoes are already there. I don't look at them for long."
    "The fridge doesn't have much in it. That's fine, because I'm not here for the fridge. I get down the tin, the one I hide behind the flour, and I start measuring things out in the dark."
    "Baking is the one thing I'm good at where nobody can tell me I'm doing it wrong. Butter, sugar, flour. Precise. If you follow the steps, it turns out."
    if "natsuki" in visited:
        "I can't stop thinking about today. About how he reached the top shelf for me and I yelled at him. Why did I yell at him? He wasn't even doing anything wrong."
        "It's just... nobody does that. Nobody notices I can't reach and just does it, no joke, no sigh. I didn't know what to do with my face."
    else:
        "I can't stop thinking about today. I was on that stool for ages, stretching for the top shelf, and nobody came. I told myself that was what I wanted. I'm very good at telling myself that."
    if "yuri" in visited:
        "And then Yuri got him for the cups, and I stood there pretending I was busy. Like I'd wanted her to. Like I wasn't counting."
    elif "sayori" in visited:
        "And then Sayori got him, and I heard her laughing from across the room, the way she does, so easily. I stood there pretending I was busy. Like I wasn't counting."
    elif "monika" in visited:
        "And then Monika got him, and they were talking quietly at the board in a way that looked like a decision. I stood there pretending I was busy. Like I wasn't counting."
    "It's not like I care who he spends time with. I don't. He's just a guy in the club who happens to be nice, and who happens to ask before touching my stuff. That's all."
    "I put the tray in the oven. I set the timer. I stand there with my arms crossed, listening to the house, and my chest feels strangely tight."
    "I measured the shelf at the club once. There's only so much room up there, and it keeps filling up with things I don't remember putting there."
    "If I put the good ones too far back, nobody sees them. If I put them out front, they get picked. I don't know which is worse."
    "The oven clicks. Somewhere upstairs a door shuts, and I flinch, and then I'm angry that I flinched."
    "I'll make one extra. I'll make one extra, and I'll draw its face really carefully, so there's no way I forget."
    call persp_back
    return

# ---------------------------------------------------------------
# Yuri - after Day 4
# ---------------------------------------------------------------
label persp_yuri_day4:
    call persp_in("yuri")
    scene bg yuri_bedroom
    with dissolve_scene_full
    play music t6
    "The candle is nearly down to the wick, and I've forgotten to light the lamp. I like reading by one small flame. It makes the rest of the room leave me alone."
    "I'm holding the book he borrowed. It's back now, and the margins have changed. Someone has written in them. It isn't me, though it's my pen, and it's in my handwriting, almost."
    "I should be scared. Part of me is, a little. But the other part leans toward the page like a plant toward a window, because what it says is so gentle."
    "Is that strange? Probably. I've always had a strange sort of heart. It gets attached to things that don't quite exist, like a house in a story, or a person in a margin."
    if d4_chosen == "yuri":
        "Today he held the ladder for me. His hands were steady, and he didn't make a joke, and he didn't leave when I got nervous. He just stayed."
        "I rehearsed three different sentences to say to him afterwards, and I used none of them. I said 'you can let go now' and then I wanted him not to."
    else:
        $ cname = d4_chosen.capitalize()
        "Today he went to [cname]. I held the ladder myself, with one foot against its leg, and I told it quietly that it was fine. It wasn't wobbling. I was."
        "I rehearsed three different things to say to him, and then there was nobody to say them to. They're still in my pocket, folded very small."
    "Then somebody laughed across the room, and I felt it. That thin cold place, right between my shoulder blades, opening."
    "I'm not saying it hurt. It's more like a paper cut: so small you doubt it, and then you can't stop noticing it."
    "I think the seam is real. I think the whole afternoon has a seam in it, and someone is on the other side, pressing a thumb against it, to see if it gives."
    "I'd like to say something to them, whoever they are. I'd like to say: I know you're there. I'd like to say: please be kind."
    "I write it in the margin with my left hand, and I make it small. It looks like a line from a poem. Nobody would guess it was a message."
    "The candle gutters. In the dark, the page seems to breathe once, and I hold very still, so as not to frighten it."
    call persp_back
    return
