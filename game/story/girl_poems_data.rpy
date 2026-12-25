# Each girl's own poems. A poem is picked at random from her pool (never the same one twice until all are seen).
# Everything said about it is written for that exact poem and quotes lines that are really in it. The init block at
# the bottom stops the game from starting if a quoted line is not in its poem, so a reaction can never be about words
# that are not there. Replies are written as "expression: line". In MC thoughts, <q1> becomes the quoted line.

default gp_events = 0
default gp_seen = []
default gp_last = None
default gp_q1 = ""
default gp_mc_text = ""

define afr_gpoems = {
    "sayori": [
        {
            "id": "s_biscuit",
            "keep": "the good biscuit, wrapped in a napkin",
            "title": "Biscuit Tin",
            "text": "I keep the good biscuit\nat the bottom of the tin.\n\nNot for later.\nFor whoever looks.\n\nIt turns out you only find the bottom\nif the top is empty.\n\nI'm very good at emptying the top.",
            "q1": "I keep the good biscuit",
            "q2": "I'm very good at emptying the top.",
            "lead": "Sayori fishes a folded page out of her bag, checks it's the right one, and then checks again, which makes me suspect it is.",
            "mc": "I read it twice. '<q1>' It sounds like a joke until the last line, and then I'm not sure it was ever meant as one.",
            "say": [
                "1k: It's mostly about biscuits. ...Mostly.",
                "1a: Did the bottom of the tin make sense? I wasn't sure it did."
            ],
            "line": [
                "1x: Oh. That one. Yeah.",
                "1k: I always give people the good one and then pretend I wasn't saving it for them. It's easier if it looks like an accident."
            ],
            "light": [
                "4a: Hehe. Thanks. I'll keep the tin, then.",
                "1k: I like it when a poem is sweet on top. It gives people somewhere safe to start."
            ],
            "ask": [
                "1k: It's about saving the best bit for somebody else, and not noticing the top has gone empty.",
                "1a: I'm fine at the top part. It's a very full top. Really."
            ],
        },
        {
            "id": "s_raincheck",
            "keep": "a hand-drawn rain check, torn from her notebook",
            "title": "Rain Check",
            "text": "It rained on the day we said we'd go out,\nso we stayed in and that was nicer.\n\nI wrote 'rain check' on my hand\nso I'd remember to be sad later.\n\nLater is a very big place.\nI keep putting things in it.",
            "q1": "I wrote 'rain check' on my hand",
            "q2": "I keep putting things in it.",
            "lead": "Sayori slides a page across the table with two fingers, like it's hot, then pulls it back an inch, then lets go.",
            "mc": "<q1>. I read that line three times. It's the kind of idea that sounds cute for exactly one second.",
            "say": [
                "1l: I do that, actually. Write it on my hand. Mostly the ink goes before the sad does."
            ],
            "line": [
                "1g: ...Oh. You noticed that one.",
                "1k: It's a bit of a silly trick. I put the feeling off until later so I can have the afternoon. It works until later turns up."
            ],
            "light": [
                "4r: Thank you! I thought it was a bit too small to count.",
                "1k: Small things are the only ones I trust to hold weight."
            ],
            "ask": [
                "1k: It's about putting things off. Sad things, mostly. Into later.",
                "1a: Later's very big. There's loads of room. It's just getting a bit full, that's all."
            ],
        },
        {
            "id": "s_seat",
            "keep": "a small paper sign that says RESERVED in felt-tip",
            "title": "The Good Seat",
            "text": "I save you the seat by the window,\nthe one where the sun gets in first.\n\nIf you don't come, that's okay.\nThe seat doesn't mind.\n\nI mind a little.\nI'll tell the seat I don't.",
            "q1": "I save you the seat by the window,",
            "q2": "I mind a little.",
            "lead": "Sayori hands me the poem with a very straight face, which is how I know she's nervous. She is bad at straight faces.",
            "mc": "'<q1>' It's lovely, and I realise she's done this in real life, every day this week, and I've sat in that seat twice.",
            "say": [
                "4a: It's a thank-you, sort of. A thank-you and a... please sit there."
            ],
            "line": [
                "1k: Yeah. That's the true bit. I do save you a seat. Even on days you don't know you're being saved one.",
                "1a: It's not a big deal. It's a seat. A big deal made of a seat."
            ],
            "light": [
                "4a: Aww. Hehe. I'll put 'thank you' as the title next time.",
                "1l: Don't tell the seat I said it was a thank-you."
            ],
            "ask": [
                "1k: It's about the seat by the window. It's the best seat in the room, and I like it when you're in it.",
                "1x: And the part about minding. That's just me being silly. Let's not make it a thing."
            ],
        },
        {
            "id": "s_tiles",
            "keep": "a drawing of forty-two ceiling tiles, one of them smiling",
            "title": "Quiet Day",
            "text": "On quiet days I count the ceiling tiles.\nThere are forty-one.\nThe forty-second is me, I think,\nstuck up there pretending to be one.\n\nIt isn't sad up here.\nIt's very, very tidy.",
            "q1": "On quiet days I count the ceiling tiles.",
            "q2": "It isn't sad up here.",
            "lead": "Sayori reads this one to herself first, lips moving, and then holds it out like she's handing in a test she isn't sure she passed.",
            "mc": "'<q1>' I look up before I can stop myself. I'm almost embarrassed by how long I look.",
            "say": [
                "1x: It's a bit of a quiet one. Sorry. I'm allowed to have those, right?"
            ],
            "line": [
                "1k: You counted too, didn't you? Forty-one. I counted, so now it's official.",
                "1x: I do that on the days I don't want to talk. It keeps my brain busy so my face can rest."
            ],
            "light": [
                "1a: Thanks. I wasn't sure it was a poem. It felt more like a sigh with line breaks.",
                "4a: Hehe. Sigh with line breaks. I'm keeping that."
            ],
            "ask": [
                "1x: It's about being very still so nobody worries. Ceiling tiles are good at it.",
                "1k: It isn't actually sad, though. That line's true. I just don't know the word for what it is instead."
            ],
        },
    ],
    "natsuki": [
        {
            "id": "n_rules",
            "keep": "a cupcake in a paper case, the one that was not for me",
            "title": "Cupcake Rules",
            "text": "Rule one: don't peek.\nRule two: don't peek.\nRule three: it's not for you.\n\n(It's a little bit for you.)\n\nThe frosting goes on last\nbecause the part you show\nshould be the part you're sure of.",
            "q1": "Rule three: it's not for you.",
            "q2": "should be the part you're sure of.",
            "lead": "Natsuki doesn't hand me the page. She puts it face-down on the desk, flicks it towards me, and looks out of the window like she's waiting for exam results.",
            "mc": "'<q1>' I read it with a straight face, and then the bracket under it, which makes the straight face harder.",
            "say": [
                "5s: It's about cupcakes. Obviously. Don't make it about anything else."
            ],
            "line": [
                "1l: ...Yeah, that rule's a lie. Obviously it's for you. I made six.",
                "5s: Don't tell anyone I put the bracket in. That was the part I almost deleted."
            ],
            "light": [
                "4b: Of course it's good. I wrote it.",
                "1c: ...Thanks, though. Seriously. Shut up."
            ],
            "ask": [
                "1c: It's about baking. And hiding which ones are for who. It's a baking poem!",
                "5s: The frosting bit... you put the confident thing on top so nobody sees the middle. That's baking. That's not a metaphor."
            ],
        },
        {
            "id": "n_corners",
            "keep": "a manga page with one corner folded down",
            "title": "Folded Corners",
            "text": "I never fold the corner of a manga.\nThat's what bookmarks are for.\n\nBut I fold the corner of the page\nwhere the person finally says it.\n\nNobody has ever noticed.\nThat's fine.\nIt's a very small folded corner.",
            "q1": "But I fold the corner of the page",
            "q2": "Nobody has ever noticed.",
            "lead": "Natsuki is flipping a pen between her fingers when I sit down, a bit too fast, and she drops it. She picks it up with great dignity.",
            "mc": "'<q1>' I read that and think of the manga on her shelf, the one with the spine cracked in exactly one place.",
            "say": [
                "1c: It's... fine. It's just about manga. Reading habits."
            ],
            "line": [
                "5s: Yeah. That's what I do. I fold the page where somebody finally says what they mean.",
                "1l: ...Not that I'd show anyone. It's embarrassing. It's like a diary with extra steps."
            ],
            "light": [
                "1c: It's good. Because I wrote it.",
                "4b: ...Thanks. That's two people now who've noticed. Wait, forget I said two."
            ],
            "ask": [
                "1c: It's about the one page in a book that's your page. Everyone has one. Don't make it weird.",
                "5s: And the part about nobody noticing. Obviously I don't mind. I'm just saying it's quiet. It's a quiet thing."
            ],
        },
        {
            "id": "n_hands",
            "keep": "a cupcake liner, folded very small and still warm",
            "title": "Warm Hands",
            "text": "My hands are always cold\nuntil there's an oven.\n\nThe kitchen at six in the morning\nis the only room I've ever had\nthat didn't need me to be quiet.\n\nSo I make too much.\nIt's the only way to stay.",
            "q1": "is the only room I've ever had",
            "q2": "So I make too much.",
            "lead": "Natsuki gives me this one without any fuss at all. That's what worries me. She just holds it out and looks at the desk.",
            "mc": "'<q1>' I read it and she doesn't say anything, and neither do I, because there's no joke in this one and she knows it.",
            "say": [
                "1l: ...It's just a kitchen poem."
            ],
            "line": [
                "5s: Yeah. It's the early morning thing. Nobody's up. I don't have to be careful.",
                "1l: Don't make a face. I didn't write it so you'd feel sorry for me. I wrote it because it's true."
            ],
            "light": [
                "1c: Thanks. I mean it. Don't tell anyone it's not about cupcakes.",
                "4b: It's meant to be a nice poem. The oven thing is nice."
            ],
            "ask": [
                "5s: It's about the one place it's quiet in a good way. The oven's on, it's warm, nobody needs anything.",
                "1l: I make too much so there's a reason to stay in there. That's all. It's not complicated."
            ],
        },
        {
            "id": "n_pens",
            "keep": "the good pink pen",
            "title": "Pink Pens",
            "text": "I've got eleven pink pens.\nOne of them works.\n\nI keep the dead ones anyway\nbecause throwing them out\nwould mean admitting\nthey were ever mine.\n\nThe good one is for you.\nDon't lose it.",
            "q1": "I've got eleven pink pens.",
            "q2": "The good one is for you.",
            "lead": "Natsuki pushes a page at me and a pink pen along with it, as if the second were evidence for the first.",
            "mc": "'<q1>' I look at the pen she's slid over. It's pink. Of course it's pink, and I'm not sure it works.",
            "say": [
                "4b: Try it. It works. That's the one. Do not lose it."
            ],
            "line": [
                "5s: Eleven. I counted. They don't all work. That's the point of the poem.",
                "1c: It works, by the way. The one in your hand. I checked it eleven times."
            ],
            "light": [
                "1l: Good. Because that's the nicest thing I've written. Don't let it go to your head. ...Please.",
                "4b: Thanks. Keep the pen."
            ],
            "ask": [
                "1c: It's about keeping dead things because getting rid of them feels like admitting something.",
                "5s: And the last line is the good pen. For you. It's not a metaphor. Take the pen."
            ],
        },
    ],
    "yuri": [
        {
            "id": "y_margin",
            "keep": "a pencil bookmark that says: yes, but why?",
            "title": "Margin",
            "text": "There's a note in the margin\nin pencil, very faint.\nIt says: yes, but why?\n\nI've been answering it for years.\nI don't know whose it is.\n\nI think it might be mine.\nI think I wrote it\nbefore I knew I'd need it.",
            "q1": "It says: yes, but why?",
            "q2": "I think it might be mine.",
            "lead": "Yuri sets the page down so gently it doesn't make a sound, then covers her mouth with the back of her hand as though that might take back having written it.",
            "mc": "'<q1>' I read the line and then the one after it, and the page feels cold in a way I can't blame on the room.",
            "say": [
                "2a: Um. It's about... a book I was re-reading. I think."
            ],
            "line": [
                "1u: That's the line I wasn't sure about. It sounds like somebody arguing with me from a long way off.",
                "2a: I don't mean the book. I mean me. I'm not explaining this well. Sorry."
            ],
            "light": [
                "1a: Thank you. I'd have been fine if you just said 'okay'. But thank you.",
                "2a: It means a lot. It really does. Sorry about the mess of the second half."
            ],
            "ask": [
                "1u: It's about finding your own handwriting somewhere you didn't expect. And not knowing how to be that person's friend.",
                "2v: I know that's strange. It's just how it felt."
            ],
        },
        {
            "id": "y_tea",
            "keep": "a single teabag in a tiny paper envelope",
            "title": "Slow Tea",
            "text": "The tea went cold while I was\nlistening to you say my name.\n\nI didn't drink it.\nI didn't want to move\nand have the moment\nturn into a cup.\n\nIt's still on the shelf.\nIt's still cold.\nI'm still listening.",
            "q1": "listening to you say my name.",
            "q2": "It's still on the shelf.",
            "lead": "Yuri holds her poem against her chest for a moment before giving it to me, the way you might hold a small animal you're not sure is going to stay.",
            "mc": "'<q1>' I read that and it's very warm, and I can't tell if it's about me, and I think the only honest thing is not to guess.",
            "say": [
                "1u: It's about... a cup of tea. I made it, and I forgot it. It happens."
            ],
            "line": [
                "2a: That line is the only one I didn't rewrite. It came out in one go.",
                "1u: Please don't ask me who said the name. I'd have to answer."
            ],
            "light": [
                "1a: Thank you. That's nice to hear. I'll try to write that one again some day, but better.",
                "2a: Sorry, I... I'm glad you liked it."
            ],
            "ask": [
                "1u: It's about a moment I didn't want to end. So I didn't move. And the tea paid for it.",
                "1a: I'd tell you who said the name. But I think you know I'm not that brave yet."
            ],
        },
        {
            "id": "y_spine",
            "keep": "a bookmark cut from the cover of a well-loved paperback",
            "title": "Spine",
            "text": "I break the spine of a book\nonly when I love it.\n\nIt looks like damage.\nIt's the opposite.\nIt means I opened it all the way.\n\nPeople are not books.\nI keep forgetting that.\nI keep opening them all the way.",
            "q1": "It means I opened it all the way.",
            "q2": "People are not books.",
            "lead": "Yuri is turning the pages of a paperback without reading them when I sit down, and she tucks it under her sleeve as if I'd caught her at something.",
            "mc": "'<q1>' I look at the cracked spines on the shelf behind her and wonder how many of them she loved.",
            "say": [
                "2a: It's, um. About books. Mostly. It's a bit dramatic, I know."
            ],
            "line": [
                "1u: That's the line I'm proudest of. It's the opposite of what it looks like. A broken spine is a kind of honesty.",
                "2a: It's a bad habit with people. I open them all the way, and they don't always like it."
            ],
            "light": [
                "1a: Thank you. I wasn't sure about the second half. It gets a bit honest.",
                "2a: Sorry. That was too much. But thank you."
            ],
            "ask": [
                "1u: It's about how I read. All the way, all at once. And how that's a terrible way to meet someone.",
                "2v: I'm trying to learn to read people one page at a time. It's slower. It's also safer."
            ],
        },
        {
            "id": "y_candle",
            "keep": "the stub of a candle, wrapped in a handkerchief",
            "title": "Candle Rule",
            "text": "I light the candle after dark\nso the room knows I'm there.\n\nIt doesn't help me see.\nIt isn't meant to.\n\nIt's so that if someone came in\nthey'd find a lit place\nand not a girl sitting in the dark\nwaiting to be found.",
            "q1": "I light the candle after dark",
            "q2": "waiting to be found.",
            "lead": "Yuri slides her page across with two fingers and then folds her hands in her lap, as though they might do something without her.",
            "mc": "'<q1>' I read it and think about the smell of her candle on her sleeves, and I don't want to say that out loud.",
            "say": [
                "1a: It's a candle poem. I like candles. It's mostly that."
            ],
            "line": [
                "1u: It's the first line I wrote. I light it so the room knows I'm there. That's all it is.",
                "2a: I don't expect anybody to come. I think I just like the idea of leaving a light on."
            ],
            "light": [
                "1a: Thank you. I'm glad it read as a light and not as a plea.",
                "2a: It's a little of both. But thank you for choosing the light."
            ],
            "ask": [
                "1u: It's about not wanting to be found in the dark. And also not wanting to hide. I haven't decided which.",
                "2a: I think that's the real subject. I haven't decided."
            ],
        },
    ],
    "monika": [
        {
            "id": "m_door",
            "keep": "a key to the clubroom door, tied with green ribbon",
            "title": "Open Door",
            "text": "I leave the door open\nso no one has to knock.\n\nThat way, if you come in,\nit looks like you decided.\n\nIt's a very good door.\nI have thought about it\nmore than I've thought about anything.",
            "q1": "I leave the door open",
            "q2": "it looks like you decided.",
            "lead": "Monika hands me her poem with a small, warm smile, and the smile is perfect, and I notice that it's the only thing about her that is.",
            "mc": "'<q1>' It sounds generous. The second verse makes it sound like a floor plan.",
            "say": [
                "1a: It's a little exercise. Hospitality as a form. What do you think?"
            ],
            "line": [
                "1a: Yes, I wanted that to be generous. An open door, no pressure. It's what the club is meant to be.",
                "2b: The 'looks like you decided' line is the clever part. It's also the part I'd like you to forget. A little."
            ],
            "light": [
                "1k: Thank you. That's what I was hoping for. Warm, but with structure.",
                "1a: I'll tell the door you liked it."
            ],
            "ask": [
                "1a: It's about making a space easy to enter. And then, perhaps, a little bit about steering who enters.",
                "2b: I'm joking. Mostly. I'm very good at doors."
            ],
        },
        {
            "id": "m_mirror",
            "keep": "a folded copy of a speech, with notes in the margin",
            "title": "Rehearsal",
            "text": "I practise the sentence in the mirror\nbefore I say it to you.\n\nIt always comes out better in the mirror.\nThe mirror doesn't look away.\n\nI'm getting very good\nat sounding like I mean it.\nI do mean it.\nI just wish it sounded less rehearsed.",
            "q1": "I practise the sentence in the mirror",
            "q2": "I do mean it.",
            "lead": "Monika waits until I've found a seat before giving it to me, and she doesn't look at me while I read. She looks at the whiteboard as if something's written on it.",
            "mc": "'<q1>' I read it and feel like I've been let in on the rehearsal, which is not the same as being let in.",
            "say": [
                "1a: It's about public speaking. A president has to practise, you know."
            ],
            "line": [
                "2b: That's the line that came first. It's true. Every sentence worth saying has been said to a mirror at least once.",
                "1a: And I do mean the part about meaning it. I want that on the record."
            ],
            "light": [
                "1k: Thank you. That's kind. Though I suspect you're being polite, which I also appreciate.",
                "1a: I'll take polite over rehearsed. For now."
            ],
            "ask": [
                "1a: It's about wanting to be sincere, and being scared sincerity won't survive being said out loud.",
                "2b: The mirror never flinches. You do. That's the difference, and it's the difference that matters."
            ],
        },
        {
            "id": "m_slate",
            "keep": "a whiteboard marker, nearly dry",
            "title": "Clean Slate",
            "text": "A whiteboard is a promise\nthat anything can be fixed.\n\nI wipe it every evening.\nI like the sound it makes.\n\nThere are some things\nthat leave a shadow,\neven when you wipe.\nI've learned to read the shadows.",
            "q1": "A whiteboard is a promise",
            "q2": "I've learned to read the shadows.",
            "lead": "Monika has the page ready before I sit, flat on the desk, aligned with the edge. She nudges it a centimetre to the left, then back.",
            "mc": "'<q1>' I glance at the whiteboard on the wall, which is spotless, and I'm suddenly not sure it ever was.",
            "say": [
                "1a: It's a small one. A meditation on stationery."
            ],
            "line": [
                "2b: A promise that anything can be fixed. I wish I believed that all the time. I believe it on whiteboards.",
                "1a: The shadows are the part I'd like you to reread. That's the part that's true."
            ],
            "light": [
                "1k: Thank you. I'll wipe the board tonight in your honour.",
                "1a: I'm glad it works. I wasn't certain the shadow part landed."
            ],
            "ask": [
                "1a: It's about erasing, and what remains. A clean surface still remembers being written on.",
                "2b: Some things don't fully come off. I've started to find that comforting. Most days."
            ],
        },
        {
            "id": "m_keys",
            "keep": "a small brass key with no label",
            "title": "The Keys",
            "text": "I have a key to every room in this school.\nNobody remembers giving me them.\n\nI'm responsible.\nThat's the word they use.\n\nIt means: if something goes wrong,\nit was me.\nIt means: if something goes right,\nit was always going to.\n\nI would like to hand one back.\nI wouldn't know which.",
            "q1": "I have a key to every room in this school.",
            "q2": "I would like to hand one back.",
            "lead": "Monika turns the page face-up with a little flourish. Then, quietly, almost to herself, she says, 'This one's honest, so don't be too kind about it.'",
            "mc": "'<q1>' I read it and look at the ring of keys on her belt, which I've never really looked at before, and which is heavier than it seems.",
            "say": [
                "1a: It's about the presidency. Responsibility. I think everyone feels like this sometimes. Don't they?"
            ],
            "line": [
                "2b: That's the opening line, and it's true in the least interesting way. I do have the keys. It's the rest of it that's heavy.",
                "1a: Thank you for picking that one. It's easier to talk about the keys than the 'handing one back' part."
            ],
            "light": [
                "1k: Thank you. 'Don't be too kind' was a test, and you passed it, in the nicest possible way.",
                "1a: I'm glad it read as honest. I wasn't certain."
            ],
            "ask": [
                "1a: It's about holding the keys to everything, and not knowing which door you'd give up.",
                "2b: I'd hand back the one nobody else wants. Which is, I suspect, the one I've been in the longest."
            ],
        },
    ],
}
