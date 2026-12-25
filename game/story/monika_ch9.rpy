# Monika route, Chapter 9: Forty-One

default m9_read_notebook = False
default m9_took_page = False

label monika_ch9:
    scene bg club_day
    with dissolve_scene_full
    play music t6
    call club_room_look(2, False)
    "The club is closed on Tuesday. There's a sign on the door, in her handwriting: 'Staff meeting. Back tomorrow.' She asked me to come anyway, and to knock three times."
    "She opens before I finish the third. She's been waiting behind it."
    show monika 1a zorder 2 at t11
    m 1a "Hello. Thank you for coming. I've been practising how to say this for most of the weekend, and I think I've got it, and I'd like to ask you to forgive me if it comes out wrong."
    "She sits at the long table, and I sit across from her. In front of her, squared to the edge, there's a notebook. It's thick, with a cracked green cover, and a rubber band round it that has been replaced many times."
    m 1a "This is the notebook. It's what the drawer was for. I think you're ready to see it. I think I'm ready to show you. Those aren't quite the same thing, so please be patient with me."
    "She slides it across. I put my hand on it. It feels warm, which is silly. She's been holding it."
    menu:
        "Open it.":
            $ m9_read_notebook = True
            $ attend("monika", 1)
            "I slip off the band, and open the cover."
        "Ask her to tell you what's in it first.":
            mc "Can you tell me before I read? I'd like to hear it from you."
            m 1d "...Yes. Yes, that would be better."
            m 1c "It's a record. Of attempts. Of every time I tried to make it work, and what happened. Forty of them. I'm sorry. I know that's a very large number."
            m 1a "You can read it, if you want. I'd like you to be able to read it."
            $ m9_read_notebook = True
            "I open the cover."
        "Push it back across the table.":
            mc "I don't think I should read this without you."
            m 1c "I'm right here."
            mc "I mean... I want it to be something you give me. Not something I find."
            "She stares at me for a long moment. Then she laughs, very quietly, and shakes her head."
            m 1b "You're the first one to say that. Do you know that? In all of them. The first."
            "She takes the notebook back, holds it to her chest for a second, then slides it across again, differently. A gift, this time, not a test."
            $ m9_read_notebook = True
            $ attend("monika", 2)

    "The pages are close-written, in tidy columns. There are headings, in blue. 'ATTEMPT 1.' 'ATTEMPT 2.' Each has the same boxes: what I tried, what happened, what it cost."
    "The early entries are short, and cheerful, and almost clinical. 'Tried the festival first. Everyone liked it. Reset.' By the middle, the handwriting has changed. The columns are wider, the margins fuller. There are underlinings. There are smudges that I think are tea."
    "Under 'what it cost', the entries get longer."
    "'Sayori: stopped sleeping by week three. I didn't see it until the end.' 'Natsuki: I told her I could fix her father. I couldn't. I shouldn't have said it.' 'Yuri: I kept her away from the thing she was afraid of, and the thing she was afraid of was me.'"
    "I read faster. I can't stop. It's like watching someone describe a very careful house fire."
    m 1c "You're allowed to put it down."
    mc "I don't want to."
    m 1d "I know. I haven't, either."
    "The last entry before the current one reads, in capitals she's gone over twice: 'ATTEMPT 40. HE ASKED IF I WAS TIRED. I SAID NO. WE BOTH KNEW.' Below that there's nothing. And then, on the following page, a heading, in a different pen: 'ATTEMPT 41.'"
    "Under 'what I tried', it says: 'Told the truth.' Under 'what happened', it's blank."
    "I look up. She's watching me, and she hasn't blinked."
    menu:
        "Ask what the truth is.":
            mc "What's the truth, Monika?"
            $ aware += 2
            m 1d "That there's a thing which counts. That it's slow, and patient, and it doesn't hate us, and it still ends the same way."
            m 1c "I don't know what it is. I just know that every time, the numbers move. Yours. Theirs. And when they move enough, it starts again."
            m 1d "I think it's you, the other you. Not this one. The one reading. I think they're the one that's counting."
            "She says it in a small, steady, dreadful voice, like someone reading out a verdict in the language of the court."
        "Say you're sorry.":
            mc "I'm sorry. I'm so sorry. I didn't know."
            $ attend("monika", 1)
            m 1c "Don't be. You didn't. That's the point. Nobody did, and I couldn't tell anyone, and every time I tried to, I just sounded like I was..."
            m 2b "...Like I was making it up."
        "Tell her you remember something.":
            mc "I think I remember. Not clearly. But the piano. The tune."
            $ aware += 1
            m 1d "...Yes."
            "She goes very white. She puts her hand flat over the notebook, as if it might blow away."
            m 1c "That's new. It's never done that before. It should be impossible. Please don't say it to anyone."

    "I turn to the final pages, because I can't help it. There are four of them, stuck together with a dab of glue. On the outside there's a note: 'Not yet.'"
    m 1a "That's the part I haven't decided on. I'd rather you didn't open it. I'd rather you didn't think I'm hiding it. It's... a plan. In case. For what to do if it doesn't work this time, either."
    "It's a perfectly calm voice. I realise that's what's wrong with it."
    menu:
        "Leave the pages stuck.":
            mc "I won't. Not unless you tell me to."
            $ attend("monika", 2)
            m 1c "...Thank you."
        "Ask her to tell you what the plan is.":
            mc "Tell me. I'd rather know."
            $ control += 1
            m 1a "It's nothing you need to worry about. It's all very tidy."
            "She says it brightly. The smile stays on after the sentence has ended."
        "Peel the pages apart.":
            $ m9_took_page = True
            $ control += 2
            "I get a nail under the glue before she can stop me. The first page comes away with a small, dry sound. It reads, in careful capitals: 'IF HE LEAVES, DO NOT LET THE OTHERS NOTICE.'"
            "She says my name. She doesn't say anything else. Her face has gone completely still, in a way I've never seen a face do."
            m 1c "...Well. That's one way to find out."

    "She closes the notebook. She puts the rubber band round it twice."
    m 1a "I should tell you one more thing. It isn't in the book. Only you can have it."
    m 1b "When you walked into the room on the first day, and you sat down in the chair by the whiteboard, I thought: 'It's you again.' And I was so happy I could hardly stand. And then I was so frightened I could hardly breathe."
    m 1a "I'd like to be brave about that. I'm trying to be brave about that. Give me a bit of time."
    hide monika
    scene bg corridor
    with wipeleft_scene
    "On the way out I pass the library door, and see Yuri, alone, bent over a book at the long table, with a mug going cold at her elbow. She doesn't look up. She's turned the page, though, and I realise, a second late, that she's been turning the same page for the last quarter of an hour."
    call persp_yuri_monika9
    return

label persp_yuri_monika9:
    call persp_in("yuri")
    scene bg club_day
    with Dissolve(0.5)
    play music t9
    "I didn't mean to listen. I want that to be said, if anything is ever said. I was going to the library, and the door of the club was ajar, and I heard her laugh, a very small one, as if at something she hadn't expected."
    "It's a strange thing to realise that someone is more frightened than you are. It makes the whole world move a degree to one side."
    "Monika has always seemed to me like a beautifully made clock. I admired the movement. I hadn't thought about the weight."
    "I don't think she'd want me to know. I don't think I'd want to be known, if I were her. And yet I sat in the library with the same page for a quarter of an hour, and all I wanted was to go in and put a hand on her shoulder, and not say anything at all."
    if m9_took_page:
        "Then there was a small dry sound, like a page being peeled, and her voice went quiet in a way I recognise. It's the sound of someone deciding not to cry in front of someone."
        "I know the difference between a door left ajar and a door left ajar on purpose. I don't know which this was. I stood there much too long to be innocent."
    else:
        "Then there was the soft sound of a rubber band, and a long, careful quiet, and I realised I was holding my breath along with someone I couldn't see."
    "I think I'd have liked to be a friend to her. I think I still might. I'm not sure whether it's allowed."
    "I turn the page. I read it. I don't take in a single word."
    call persp_back
    return
