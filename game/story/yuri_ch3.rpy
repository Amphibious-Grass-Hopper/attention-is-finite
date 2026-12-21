# Yuri route, Chapter 3: Marginalia

default y3_wrote_back = False
default y3_note_choice = ""

label yuri_ch3:
    scene bg class_day
    with dissolve_scene_full
    play music t6
    "On Monday there's a book on my desk that I didn't put there. It's the one with the torn corner, the one Yuri bought me, and there's a slip of paper tucked into the first chapter, folded in half, with my name on the outside in tiny careful capitals."
    "I read it under the desk, during a maths lesson I'm not following. It says: 'I wrote some things in the margins. You don't have to read them. You don't have to write back. But I wanted to, in case.'"
    "In case of what, she doesn't say. I flip through the pages. Every few lines, in a neat grey pencil, there are words in the margin, tiny, curved, hesitant."
    "'This is where I cried.' 'I think this is a lie, but a kind one.' 'Do you ever feel like the author's looking at you?'"
    "And on page forty-one, next to a paragraph about a woman counting stairs: 'If you read this, then you're really here.'"
    "I look at it for a long time. Then I take out a pen."
    menu:
        "Write: I'm here. I'm reading this.":
            $ y3_note_choice = "here"
            $ attend("yuri", 2)
            "I write it in the margin next to hers, in pencil too, so it looks like it belongs. It looks like a pair of hands holding each other."
        "Write: This part scared me a bit.":
            $ y3_note_choice = "scared"
            $ attend("yuri", 1)
            $ aware += 1
            "I write it small, as if somebody's watching, and then feel foolish, because I'm in a classroom, and nobody is."
        "Write a joke about the author.":
            $ y3_note_choice = "joke"
            $ attend("yuri", 1)
            $ y3_wrote_back = True
            "I write a stupid joke about the author's choice of adjectives. It looks gloriously out of place beside her careful grey notes. I decide to leave it."
    $ y3_wrote_back = True

    scene bg club_day
    with wipeleft_scene
    play music t2
    "I bring it back the next day. I put it on her desk without saying a word, which is the only way I know she'd want it. She's not in the room yet. I don't wait."
    "When I come back at the end of the afternoon, the book's gone, and in my bag there's a new slip, folded the same way."
    "This one's longer. It says: 'You wrote back. I've read it eleven times. I think I'm doing something wrong with my face, because I can't stop smiling at a margin.'"
    "There's a second line, underneath, in a different pen: 'Is it all right if I keep going?'"
    menu:
        "Write back on the slip: Yes. Please.":
            mc "Yes. Please."
            $ attend("yuri", 2)
            "I tuck it into the book the next morning, with a second one, a little less tidy than hers."
        "Write back: Why do you want to know it's all right?":
            mc "Why do you ask if it's all right? You never have to."
            $ aware += 1
            $ attend("yuri", 1)
            "I tuck it into the book. I'm not sure it's a kind question. I'm not sure it's an unkind one either."
        "Don't answer. Wait and see what she does.":
            $ ignored += 1
            "I keep the slip, and I don't answer. I'm half proud and half ashamed of the experiment. I tell myself it's only a day."

    "That week turns into a quiet, wonderful ritual. The book moves between us twice a day, tucked in a bag, or a desk, or the pocket of a coat. Each time, there's more in the margins."
    "She tells me, in tiny curved letters, what she used to be afraid of, in the sixth grade. What she was looking at, when she was looking at nothing. What it was like to move house three times in four years."
    "I tell her about the dog I had when I was seven, and what it was like to be the new kid. I tell her about the first time I remember being homesick in my own house."
    "It's very easy. It's as if the page is a dimmer room, where you can say things you couldn't say with your face."

    scene bg corridor
    with dissolve_scene_full
    "On Friday I open the book, and I find a margin that isn't Yuri's, and isn't mine."
    "It's on page ninety. The handwriting is round and clean and perfectly even, a little too perfect, like a typeface. It reads: 'You have forty-one pages left. Choose how to spend them.'"
    "I stand there with my thumb on the page. The corridor behind me is full of people, and none of them are looking."
    menu:
        "Ask Yuri about it.":
            mc "I'll ask her. Straight away."
            $ noticed += 1
            $ aware += 1
            "I find her by the library door, and show her. Her face goes through three expressions I can't name, one after the other."
            show yuri 1u zorder 2 at t11
            y 1u "That's not mine."
            mc "It's not mine either."
            y 3a "Then... who?"
            "She turns the book over, and over again. Her hands are shaking, a fine tremor she's trying to hide in her cuffs."
            y 2a "I thought it was just me. The things in the margins. Sometimes I think I've written something I haven't. Do you think someone's reading along?"
            mc "Maybe."
            y 1u "I'd like to know who. I'd like to be able to say hello."
        "Cover it with your hand. Say nothing.":
            $ ignored += 1
            "I fold the book shut and put it in my bag. I don't show her. I tell myself I'm protecting her from something. I'm not sure it isn't myself I'm protecting."
            show yuri 1a zorder 2 at t11
            y 1a "Is everything okay? You look pale."
            mc "I'm fine."
            "She nods. She doesn't push. But I notice she glances at my bag as I walk away."
        "Write beneath it: Who are you?":
            $ noticed += 1
            $ aware += 2
            "I write it, in my own handwriting, in pencil, against page ninety."
            "When I look back, a minute later, the words have already been rubbed out, very cleanly, as though by a thumb. Only a faint shine on the paper shows where they were."
            "Beneath that, in the same round, even hand: 'Don't.'"
    hide yuri

    call persp_yuri_ch3

    scene bg residential_day
    with dissolve_scene_full
    "That night, at home, I read the book in bed with the lamp on. I read all the notes, one after the other, in order, and then I read the ones that aren't hers or mine."
    "There are three of them. I hadn't noticed the second two. They're so quiet that they look like part of the printing."
    "They say: 'She is trying so hard.' 'Be careful with her.' And, on the last page, very small: 'I can see you reading this.'"
    "I turn the lamp off, and I lie in the dark, listening to the ordinary house. After a while I switch it on again, because I realise that I'd rather be seen than not."
    stop music fadeout 3.0
    return

label persp_yuri_ch3:
    call persp_in("yuri")
    scene bg yuri_bedroom
    with Dissolve(0.5)
    play music t6
    "I wrote it in pencil, because pencil can be taken back. I'm good at taking things back. I'm much worse at leaving them."
    if y3_note_choice == "here":
        "He wrote beside it: 'I'm here. I'm reading this.' His handwriting's quick and lopsided, and it leans into the margin as though it wants to be closer. I've read that line eleven times."
    elif y3_note_choice == "scared":
        "He wrote beside it that a part had scared him a bit. In small writing, as if somebody might be watching. I've read that line eleven times. Nobody has ever admitted they were scared of a page with me."
    else:
        "He wrote beside it. A joke, a silly one, about the author's adjectives. It looks wonderfully out of place beside my careful grey pencil, and I've read it eleven times, and each time I'm surprised I'm smiling."
    "There's a thin place in my room, where the wall meets the ceiling. I've been looking at it since I was small. It's only a corner. But when I'm very happy, it looks as though it might open."
    "I don't know what's on the other side. I've started to think it's a reader. Someone who's been turning my pages for a long time, kindly, and has only just learned to speak."
    "I write 'hello' in the margin, very small, and then I rub it out, because I'm too shy. I leave the shine. I think they'll know."
    call persp_back
    return
