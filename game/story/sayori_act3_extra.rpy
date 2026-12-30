# Sayori route, Act 3: the longer scenes. Called from sayori_ch10, sayori_ch11 and sayori_ch12.
# Shared pieces (lunch beats, the girl you left, perspective, toast, the girl who stops you) are in act3_shared_extra.rpy.
# Her low days are shown as heaviness and the habit of laughing first. Nothing about harm is shown or said.

default s10_bakery = ""
default s11_gate_pact = ""
default s11_photo = ""

# ---------------------------------------------------------------
# Chapter 10: lunch on the steps by the music room.
# ---------------------------------------------------------------
label s10_lunch:
    scene bg courtyard_day
    with dissolve_scene_full
    play music t3
    $ s10_present = afr_present_girls("sayori")
    "Sayori has laid out lunch on the steps outside the music room, which is the one place in the school where the sun lands properly. There's a tartan blanket, and a biscuit tin with a bow on it, and a hand-drawn sign that says 'PICNIC (INDOORS-ISH)'."
    "She's put out one more cup than there are people. I count twice. She sees me counting, and laughs, and says, 'Spare. In case.' She says it too fast to be a joke."
    $ s10_li = 0
    while s10_li < len(s10_present):
        $ s10_lg = s10_present[s10_li]
        call afr_lunch_girl(s10_lg)
        $ s10_li += 1
    if left_girls:
        $ s10_left_n = afr_gname[left_girls[-1]]
        "[s10_left_n] comes anyway. She doesn't sit on the blanket. She sits on the step below, and when a biscuit is held out to her she says she isn't hungry."
        "She is short with me as well. She won't look at me while I'm looking at her."
        "The spare cup is already by my knee. When I pick it up she says, 'That was spare. Don't make it into something. I didn't pour it for you.'"
        "She poured it. It's the one I always take. Her hand is still on the step where the cup was."
    show sayori 1a zorder 2 at t11
    s 1a "Okay. Everyone's had a biscuit. That's the main thing. Nobody's allowed to go hungry on my watch. It's a rule. I made it up, but it's still a rule."
    s 1k "I just like it. Having people. I like the sound of it. The clinking. It's like when Mum has the neighbours round, and the house goes all warm and busy, and there's no space for it to be quiet."
    "She says the last part lightly, looking at the tin. Then she lifts the lid, and takes out one biscuit from right at the bottom, and puts it in my hand without comment."
    hide sayori
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 10: the bakery on the corner.
# ---------------------------------------------------------------
label s10_bakery:
    scene bg city_street_day
    with dissolve_scene_full
    play music t3
    "In the free hour she takes me to the bakery two streets away, the one with the striped awning and the bell on a coiled spring. It smells of burnt sugar and hot dough. She stops outside and breathes in with her whole chest, like somebody coming up from under water."
    show sayori 1a zorder 2 at t11
    s 1a "I come here every Thursday. Mum gives me the money for a loaf, and I always buy a loaf and one extra thing, and I never tell her about the extra thing. It's a secret. It's the best secret I've got."
    "She goes in, and the woman behind the counter says 'The usual?' and Sayori says 'The usual!' as brightly as if it were a password. The woman wraps a cream bun in tissue and slides it across, and on the very edge of the paper she's drawn a tiny strawberry in pen."
    s 1k "I used to think the strawberry was for me. Now I think she just does it to everybody. That's fine. It's still nice. A thing can be for everyone and still be for you."
    "Outside, on the kerb, she tears the bun in half and gives me the bigger piece before I can say no. She doesn't eat her half. She looks at it, and turns it over."
    s 1l "Can I ask you something weird? Would you mind? You don't have to answer. It's something I've never asked anybody."
    mc "Go on."
    s 1l "Do you think a person can miss somebody they've never met? Like, properly miss them. Not pretend."
    menu:
        "\"Yes. I think it's the loneliest kind.\"":
            mc "Yes. I think it might be the loneliest kind."
            $ s10_bakery = "yes"
            $ attend("sayori", 2)
            s 1x "...Thank you. For not saying 'don't be silly'. I've been told it's silly. I've told myself."
            "She eats her half of the bun, finally, in four small bites, and licks the cream off her thumb, and looks about ten years younger and fifty years older at the same time."
        "\"Who are you missing?\"":
            mc "Who are you missing?"
            $ s10_bakery = "who"
            $ noticed += 1
            s 1l "I don't know. That's the thing. There's just a shape. A coat on a peg, that was never mine. A chair that nobody sits in. It's like a word on the tip of your tongue that you've had your whole life."
            s 1k "Mum says he wasn't a bad man. He wasn't a good one either. He was just a man who didn't stay. But a shape doesn't know that. A shape just keeps being a shape."
        "Say nothing. Hold her half of the bun while she wipes her eyes.":
            $ s10_bakery = "held"
            "I take the half bun from her hand. She wipes her face with the heel of her palm, fast, like someone brushing off crumbs, and gives a little laugh that has nothing in it."
            s 1a "Oops. Hay fever. In April. Isn't that funny."
            "I don't say anything. She looks at me for a long moment, and the laugh drops out of her face, and what's under it is smaller, and truer, and thanks me."
    "At the corner of the street she takes a breath, and the light comes back on in her face, the whole bright rig of it, and she says, 'Right! Back to the club! Monika'll have a spreadsheet by now.' It's so seamless that I almost don't see the join."
    hide sayori
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the walk to school, with her mum waving from the window.
# ---------------------------------------------------------------
label s11_gate_morning:
    scene bg residential_day
    with dissolve_scene_full
    play music t3
    "At half past six I'm on her path. I don't know why. I just find that I'm there, outside the house next to mine, and the downstairs light's on, and a shape moves behind the net curtain, and then the door opens before I've knocked."
    $ afr_cameo("sayori_mum", "home", "happy", "right")
    sayori_mum "Well. That's two of you up at dawn. She's been up since five, packing biscuits. I've told her she's going to be too tired to read. She's told me she'll be fine."
    sayori_mum "Have a piece of toast. I'm not asking."
    $ afr_cameo_hide("sayori_mum")
    show sayori 1a zorder 2 at t11
    "Sayori comes down the stairs with a tin in each hand and a third balanced on her head, which is a thing she'd have been very proud of at nine. She's put on her cardigan inside out. The seams are all showing."
    s 1a "Morning! We're early! We're so early it's practically yesterday!"
    s 1k "Will you walk with me? Not for any reason. It's just, when we were little we always walked. Mum would stand at the window and wave till we turned the corner. I thought, it's a good day for it."
    "She says it without any weight at all. I can hear the weight she's put down to say it."
    menu:
        "\"Of course. I'll carry a tin.\"":
            mc "Of course. Give me a tin."
            $ s11_gate_pact = "tin"
            $ attend("sayori", 2)
            s 1a "Oh. Thanks. You're my favourite tin-carrier. I mean it's a very small field."
            "We walk. She hums. At the corner we both turn, and her mother's at the window, and she waves, with the tea towel, in long slow arcs, until the hedge hides her. Sayori waves back with her whole arm, and doesn't stop till we're round."
        "\"Do you want to talk about the reading?\"":
            mc "Do you want to talk about your poem?"
            $ s11_gate_pact = "poem"
            $ noticed += 1
            s 1l "I'd rather talk about biscuits. But. Yes. A bit. Is it all right if it's bad? I wrote it so that nobody would have to read between the lines. It's all very much on the lines."
            mc "That's what makes it good."
            s 1a "Huh. Okay. I'll hold on to that. I'll put it with the toast."
        "Say nothing. Take her inside-out cardigan by the cuff and gently turn it round.":
            $ s11_gate_pact = "cardigan"
            $ attend("sayori", 1)
            "I stop her on the pavement. She holds still, mouth open, as I turn the sleeve right way round, and then the other. It takes a moment. When I'm done she looks down at herself, and starts to laugh, a real laugh, all the way to the ends of her fingers."
            s 1a "How long's that been like that? Mum's going to be so smug."
    "The streets are empty and bright, and every window we pass has someone's breakfast in it. There's a smell of toast and wet pavement. I think, for a while, that nothing at all could go wrong in a day that begins like this."
    hide sayori
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the music room, before the readings.
# ---------------------------------------------------------------
label s11_backstage:
    scene bg class_day
    with dissolve_scene_full
    play music t3
    "At half past one she isn't at her stall. Somebody's put a tray of biscuits down on the table with a note on it that says 'back in 5', in her rounded handwriting, with a smiley face, and underneath, a second note in a smaller hand: 'Not 5.'"
    "I find her in the music room, which has been left unlocked, with the lights off and the curtains half drawn. She's sitting at the old school piano with the lid down, her chin on it, and her poem under her hand."
    show sayori 1l zorder 2 at t11
    s 1l "Hi. I'm having a tiny moment. It's very tiny. It's mostly just that I can't make my face go."
    mc "Go?"
    s 1k "Like. On. I do it all day without thinking. I put it on in the morning, like a coat. And I went to put it on a minute ago, in the corridor, and it wouldn't. Sometimes it doesn't. I just wanted to wait for it in here."
    "She says it so evenly that it's a moment before I see what she's told me. Sayori, who is never not smiling, who's never in the whole of my knowledge of her been caught without it, is sitting at a piano in the dark, waiting for her own face to come back."
    if s10_mum_talk == "asked":
        s 1x "Mum said I could tell you. She said if I ever couldn't make it go, I should say, and not apologise. So. I can't, today. And I'm not apologising."
    elif s10_mum_talk == "promise":
        s 1x "You promised Mum you'd keep an eye. She told me. I'm not cross. I'm telling you so you'll know what you promised: it's this. It's a piano in the dark. It's the weather. It passes."
    else:
        s 1x "I'm not sad, exactly. It's more that I'm heavy. Like the whole day's got a coat on, and the coat's wet."
    menu:
        "Sit beside her on the piano stool. Don't try to fix it.":
            $ attend("sayori", 2)
            "I sit. The stool's too narrow for two and we're pressed together at the shoulder, and I feel the breath go in and out of her. I don't tell her it'll be fine. I don't ask what's wrong. I just stay, and in the quiet, at last, I feel something in her settle, like a snow globe that's finally been put down."
            s 1x "...Thank you. That's what Mum does. She sits. I didn't think anyone else knew."
        "\"You don't have to go out there. We'll find a way.\"":
            mc "You don't have to read. We can say it's the flu."
            $ noticed += 1
            s 1l "I know. I know I don't. It's why I can. It's the 'don't have to' that does it. If I had to, I'd never get up."
            "She laughs, softly. It's not the bright one. It's slower, a bit crooked, and I like it more."
        "Hold out the biscuit tin she left, and eat one with her.":
            $ attend("sayori", 1)
            "I fetch the tin from the corridor. We eat one each, side by side, on the piano stool, without speaking. It's a very small thing. It's the exact size of the thing she needed."
    "After a while she lifts her head. She presses her cheeks with both hands, hard, and then lets them go, and I see the smile come back in stages, the way a room gets its lamps lit. It's not quite the usual one. It's a bit more tired, and a bit more honest."
    s 1a "Okay. Okay. Right. Coat's on. Let's go and be a person."
    hide sayori
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the toast.
# ---------------------------------------------------------------
label s11_toast:
    scene bg club_festival
    with dissolve_scene_full
    play music t3
    call club_room_look(2, True)
    $ s11_tp = afr_present_girls("sayori")
    $ x_cold = ""
    "By three, the club room is full of crumbs and cardigans and the glow of a whole day's worth of lanterns. Sayori's laid the biscuit tin on the table with the lid off, and every one of the paper cups is filled with a different shade of squash."
    show sayori 1a zorder 2 at t22
    s 1a "Okay! Okay! Quiet! I'm making a speech! It's mostly a list! It's going to be short!"
    $ s11_ti = 0
    while s11_ti < len(s11_tp):
        $ s11_tg = s11_tp[s11_ti]
        call afr_toast_girl(s11_tg)
        $ s11_ti += 1
    show sayori 1a zorder 2 at t22
    s 1k "I'm last. I'm always last. To the people who stayed past six."
    s 1x "To a window across a gap. To a house with the light on. To a blanket tin that's never been empty, not once, not even when I wanted it to be."
    if left_girls:
        $ s11_lg = afr_gname[left_girls[0]]
        s 1l "And to [s11_lg]. Who I hope is warm. Who I hope is eating."
        "She says it simply, and doesn't look at anyone. A paper cup crackles in somebody's hand."
    "We raise the cups. They make a soft, silly paper noise."
    call afr_toast_cold
    hide sayori
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 11: the photograph at the gate.
# ---------------------------------------------------------------
label s11_photo:
    scene bg school_entrance_night
    with dissolve_scene_full
    play music t6
    "By the time the stalls are being packed up, it's dusk, and her mother's at the gate with a camera on a strap. It's a proper camera, a heavy old one with a leather case. She's holding it the way you hold something that's earned its keep."
    $ afr_cameo("sayori_mum", "home", "happy", "right")
    sayori_mum "Stand by the lanterns, the two of you. Don't look at me like that. I'm not asking, I'm informing. I've got one photo left on the roll and I've been saving it."
    show sayori 1l zorder 2 at t11
    "Sayori goes very quiet. She's looking at the camera, and then at the gap on the wall where the gate meets the fence."
    s 1l "She's got a whole album. Of me. From a baby. There's not a single photo in it where there's a second grown-up. She's very careful about the edges. She crops them. When there was one, she cropped him out."
    s 1k "I've always wondered what she'd have put in the gap."
    sayori_mum "It's all right, love. I'll shoot it from the left. I'll leave the right side empty. It's yours. You can fill it in with a pencil."
    menu:
        "Stand beside her, close enough that our shoulders touch.":
            $ s11_photo = "close"
            $ attend("sayori", 2)
            "I stand where she tells me. Sayori leans, just a little, until she's resting on me, with her cheek against my shoulder. The camera clicks, a heavy mechanical sound, like a door closing softly in a house you've been living in all your life."
            s 1a "That's it. That's the photo. There's a person in the right side now. It doesn't need a pencil."
        "Let her stand in the middle, and step to the side.":
            $ s11_photo = "side"
            $ noticed += 1
            "I step back, and left, almost out of the frame. Sayori stands, perfectly straight, in the lantern light, with her mother's old camera on her. She looks at the lens for a long time. Then she looks at me, and smiles, and it's a real one."
            sayori_mum "Perfect. That's the best I've ever taken."
        "Pull her mother into the picture.":
            $ s11_photo = "mum"
            mc "Can you ask someone to take it? You should be in it. Both of you."
            $ attend("sayori", 1)
            sayori_mum "Oh, I don't... I'm not very... Well. All right. Hold this."
            "A passing dad in a woolly hat takes the camera, grumbling. Aiko stands on one side of Sayori, and I stand on the other, and the click is slightly late. In the photograph, later, Sayori's eyes are closed and her mouth is open, laughing, in the middle of a sentence."
    $ afr_cameo_hide("sayori_mum")
    hide sayori
    call afr_meter_flash(0.8)
    "For a moment, the whole street holds still. The lanterns stop swaying. Nobody blinks. Then the shutter finishes its slow, tired click, and everything goes on."
    stop music fadeout 2.0
    return

# ---------------------------------------------------------------
# Chapter 12: the note on the harder ending, and the Wednesday after on the kinder ones.
# ---------------------------------------------------------------
label s12_note(kind):
    if kind != "bad":
        return
    scene bg sayori_room
    with dissolve_scene_full
    play music t9
    "The window across the gap is closed, and the curtain's drawn. On the sill, facing my house, there's a small tin with the lid taped down. On the tape, in rounded handwriting: 'Good biscuit at the bottom. Don't open till you're ready.'"
    "I stand at my window with the tin in my hands. It weighs almost nothing. I think of the spare cup on the step, and the strawberry on the tissue, and the girl at the piano in the dark waiting for her face."
    "I don't open it. I put it on the shelf above my bed, where I can see it from the pillow. It isn't a decision. It's more like leaving a light on."
    stop music fadeout 2.0
    return

label s12_week(kind):
    if kind == "bad":
        return
    scene bg courtyard_day
    with dissolve_scene_full
    play music t2
    $ s12w_present = afr_present_girls("sayori")
    "On Wednesday the steps outside the music room are warm, and the blanket's out again, and the biscuit tin has a new bow on it. She's drawn a tiny sun on the lid."
    show sayori 1a zorder 2 at t11
    if s11_photo == "close":
        s 1a "Mum got the roll developed. She cried in the chemist's. A woman asked if she was all right and she said 'it's a very good photo' and the woman looked at it and said 'it is'."
    elif s11_photo == "side":
        s 1a "Mum's put the photo on the fridge. She's put a little magnet in the shape of a strawberry on the corner. She says it's the first thing she sees when she comes down. She says it fills the kitchen."
    else:
        s 1a "Mum's put the one where I'm laughing on the stairs. She says I look like I'm about to say something good. I told her I was going to say 'cheese'. It's not true. I don't know what I was going to say."
    if kind == "good" or kind == "next":
        s 1k "I told her. About the coat. About the days when I can't make my face go. She didn't say anything. She just put the kettle on. And then she said, 'I know.' She's known the whole time. It was like finding out someone's been holding the other end of a rope."
    s 1x "It isn't gone. I don't think it ever goes. But it's got somebody sitting next to it now. It's easier to carry when there's two."
    hide sayori
    if "natsuki" in s12w_present:
        show natsuki 1c zorder 2 at t11
        n 1c "I brought something. It's got strawberries in. I know it's a cliché. It's only a cupcake. Don't make a thing of it."
        hide natsuki
    if "yuri" in s12w_present:
        show yuri 1a zorder 2 at t11
        y 1a "I brought a poem. It's not about anything. It's about a biscuit tin. I hope that's all right. I've never written about a biscuit tin."
        hide yuri
    if "monika" in s12w_present:
        show monika 1b zorder 2 at t11
        m 1b "I took the liberty of scheduling nothing at all for Friday. It's the first free afternoon I've given myself. I thought it might be nice if it had people in it."
        hide monika
    show sayori 1a zorder 2 at t11
    "She hands round the biscuits, one at a time, with exactly the same care she'd use for a baby bird. When she gets to me, she takes one out from the very bottom of the tin. It's still warm."
    s 1a "That's the good one. It's for whoever looks. I think I'd like it to be you."
    hide sayori
    stop music fadeout 2.0
    return

