# Neglect interruptions: the more a girl has been neglected, the more she cuts in when the MC is
# talking to someone else, and the two of them turn on each other. Called from club_hub.
#
# Music: this file only NAMES DDLC's own tracks (audio.t7 = the argument theme, audio.t7g = its
# distorted version, defined by the template). No audio is stored in this repo. The tracks come
# from the player's own copy of DDLC (audio.rpa).
#
# Insults stay on character flaws and how each girl comes across. They never use a girl's family,
# her illness or her self-harm as a weapon.

# One interruption per club afternoon. Those afternoons are Act 1 days 1, 2, 3, 7 and 8.
# Day 5 is text messages, so nobody can walk in. Five is the real maximum.
define int_cap = 5
default int_total = 0
default int_today = False
default int_choice = None
default int_wounds = 0
default int_used_open = []
default int_walked = []
default int_gone = None

# Deep insults: how each girl comes across. Six per ordered pair.
define jl_deep = {
    ("natsuki", "sayori"): [
        "You've never had one opinion of your own. You just agree with people until one of them keeps you.",
        "Every smile is a favour you're doing him, and you want paying for it. I can see the invoice.",
        "You wait to be picked like a stray waiting at a door. Have some pride.",
        "Your 'I'm fine' act is a leash. You tug it and he comes running.",
        "You laugh at everything so nobody can ask if you mean it.",
        "He isn't in love with you, he's loyal to you. Learn the difference."],
    ("natsuki", "yuri"): [
        "You don't even talk. You just breathe at people until they feel guilty.",
        "He's not going to read your creepy little poems and fall in love. He's being polite. Wake up.",
        "You hide behind that book because there's nothing else in there. Nobody's home.",
        "You make every conversation about how deep you are. Nobody's drowning but you.",
        "You stare until he feels guilty, and then you call it intimacy.",
        "I'd say you were interesting if you ever said something that wasn't a quote."],
    ("natsuki", "monika"): [
        "You don't care about any of us. We're names on your club list.",
        "Everybody does what you say because they're scared of what you'll look like if they don't. Don't call that leading.",
        "You're so busy being perfect that nobody could ever like you. They just admire you from a safe distance.",
        "You smile like you're taking notes. We're not your project.",
        "Everyone claps for you and nobody's ever hugged you. Think about that.",
        "You'd turn him into a trophy and dust him twice a week."],
    ("sayori", "natsuki"): [
        "You're mean to everyone first so nobody gets the chance to be mean to you. It's so obvious, Natsuki.",
        "He's only nice to you because you'd bite him if he wasn't.",
        "You think being angry makes you strong. It just makes you loud.",
        "You're so proud of being tough, and you never notice how tired it's made everyone around you.",
        "He doesn't owe you his time just because you're loud about wanting it.",
        "You'd rather be hated than be soft, and I think you've got what you wanted."],
    ("sayori", "yuri"): [
        "You make everyone tiptoe around you, then you say you're the lonely one.",
        "All that quiet. All that depth. It's just you wanting to be looked at too.",
        "He sits with you because nobody else wants to hear you explain a book for an hour.",
        "You use silence like a weapon, and then say we hurt you with noise.",
        "Everything's a poem with you. Nobody can ever just talk to you.",
        "You want him to read your mind. Nobody can. Nobody should have to."],
    ("sayori", "monika"): [
        "You're not our friend. You're our manager.",
        "You smile at all of us and you never actually look at any of us.",
        "Everything you do is for you. The club, the poems, him. All of it.",
        "You're the nicest person I've ever been scared of.",
        "You rearrange the club like it's a game you're winning.",
        "You never get hurt, do you? Not for real. You just file it."],
    ("yuri", "natsuki"): [
        "You're a child who learned to shout, and that's your entire personality.",
        "Everything you make is small and sweet and safe, because you're scared of anything that isn't.",
        "He puts up with you the way people put up with a dog that barks. Don't mistake it for love.",
        "You hit first so you never have to find out whether you'd be forgiven.",
        "You mistake being unkind for being honest.",
        "Everything soft about you is hidden so well even you can't find it."],
    ("yuri", "sayori"): [
        "You cling to him and call it friendship.",
        "You're so scared of being alone that you'd smile at anyone. That isn't kindness. It's fear.",
        "He's looked after you for years. Has it ever crossed your mind that he might want to stop?",
        "You apologise so much that nobody can ever be angry at you. That's a kind of manipulation.",
        "You collect kindness like strays, and then you're surprised when someone wants it back.",
        "You say 'I'm fine' in the voice that means 'ask me again'."],
    ("yuri", "monika"): [
        "You rearrange people like chairs, then act hurt when they don't fit.",
        "You don't want him. You just can't stand losing.",
        "There's nothing under the smile. I've looked. It's just more smile.",
        "You say 'we' when you mean 'I'.",
        "You'd smile through a funeral if it made the seating plan tidier.",
        "Everything is a kindness until someone refuses it."],
    ("monika", "natsuki"): [
        "You're a child with a temper, and he's too polite to say so.",
        "Try being likeable for one afternoon. You might enjoy it.",
        "Everything you want to be is cute, and everything you are is bitter.",
        "You're so scared of being laughed at that you've made yourself laughable.",
        "Cute is a costume on you. Let's see how it holds up when it's him you're hurting.",
        "You want to be taken seriously and you stamp your foot every time someone tries."],
    ("monika", "sayori"): [
        "You've never carried anything in your life. People carry you.",
        "Don't mistake being pitied for being loved.",
        "You make every room softer and every problem about you.",
        "You think being nice is the same as being good. It isn't. It's just easier.",
        "You don't love him. You love not being alone.",
        "Every time you're sad, he forgets the rest of us exist. Whether you know it or not, that's a strategy."],
    ("monika", "yuri"): [
        "You hide so you never have to risk anything, then resent everyone who takes the chance you didn't.",
        "He doesn't need a mystery. He needs someone who will actually say it out loud.",
        "You want to be understood without ever speaking. That isn't depth. It's cowardice.",
        "You've read more about people than you've ever tried talking to one.",
        "You hide behind 'sensitive' like it's armour.",
        "A girl who never says anything has never been wrong. That's why you like it."]}

# Rough lines: name-calling and profanity. Used sparingly, at higher intensity only. Six per pair.
define jl_rough = {
    ("natsuki", "sayori"): [
        "God, you're such a doormat. Say one thing you actually want, for once.",
        "Shut up. You're fake as hell and you know it.",
        "You're a clingy little leech, Sayori, and it's disgusting.",
        "Stop crying at people. It's manipulative, and you know it.",
        "You're a pathetic little pet, you know that?",
        "Get a spine, for fuck's sake."],
    ("natsuki", "yuri"): [
        "You're such a bitch, you know that? How do you expect [player] to enjoy talking to you when you just sit there and judge?",
        "Freak. Take your creepy little stare somewhere else.",
        "Don't give me that wounded look, you pretentious freak.",
        "God, you're so creepy. It's like being watched by a ghost.",
        "You're such a pretentious little weirdo.",
        "Shut your mouth. Nobody asked for your two hundred words."],
    ("natsuki", "monika"): [
        "You're a smug, controlling bitch, and everybody's too scared to say it.",
        "Go to hell, Monika.",
        "Nobody asked you, you perfect little fake.",
        "You smug, two-faced bitch.",
        "You think you're better than all of us. Newsflash, you're not.",
        "Stop talking. Just stop. You sound like a speech."],
    ("sayori", "natsuki"): [
        "You're a nasty little brat, Natsuki, and I'm sick of pretending you're not.",
        "God, shut up. You're so fucking loud.",
        "Nobody likes you when you're like this, you bitter little thing.",
        "You're a mean, spiteful little girl. I'm so sick of it.",
        "Shut up! Shut up, shut up, shut up!",
        "You're a hypocrite, and a bully, and a brat."],
    ("sayori", "yuri"): [
        "You're a creepy, selfish snob, Yuri.",
        "Stop acting like you're the only one who feels things, you self-obsessed freak.",
        "You're such a fake. All that quiet is just you wanting attention.",
        "You're a stuck-up little snob.",
        "Get over yourself. Seriously. Get over yourself.",
        "You're such a bitch when nobody's looking."],
    ("sayori", "monika"): [
        "You're a cold, controlling liar.",
        "I hate you. I hate you so much, and you don't even care.",
        "You manipulative bitch.",
        "You're a smug, bossy liar.",
        "I'm sick of your perfect face.",
        "You're a fake, and I'm sick of you."],
    ("yuri", "natsuki"): [
        "You're a spoiled, screaming brat, Natsuki.",
        "Shut up. Just shut up. You're pathetic.",
        "Go back to your stupid cartoons and stay out of this, you little bitch.",
        "You're a loud, rude, vulgar little girl.",
        "Close your mouth. I'm so tired of the sound of you.",
        "You're such a spoiled brat, honestly."],
    ("yuri", "sayori"): [
        "You're a leech, Sayori. A smiling, needy leech.",
        "God, stop crying at everyone. Nobody asked for your tears.",
        "You're such a fucking hypocrite.",
        "You're so selfish. So very, very selfish.",
        "God, you're pathetic.",
        "Stop pretending you're the victim. It's disgusting."],
    ("yuri", "monika"): [
        "You manipulative bitch. I know exactly what you're doing.",
        "You're a liar, and you do it so well it's sickening.",
        "Get away from him. Get away, you cold, hollow thing.",
        "You smug, controlling, perfect bitch.",
        "I could actually hit you right now. I mean it.",
        "Don't you dare touch him. Don't you dare."],
    ("monika", "natsuki"): [
        "You're a bratty little child, and I'm done being nice about it.",
        "Shut up, Natsuki. Nobody wants to hear it.",
        "You're a pathetic, shouting little nuisance.",
        "You're a vulgar, ignorant little brat.",
        "Do be quiet. You're embarrassing yourself.",
        "God, you're loud."],
    ("monika", "sayori"): [
        "You're a clingy, useless pest.",
        "Stop clinging. It's embarrassing.",
        "You're exhausting, and you don't even know it.",
        "You're a whiny, clinging child.",
        "Spare me the tears. They don't work on me.",
        "You're so needy it makes me sick."],
    ("monika", "yuri"): [
        "You're a creepy, obsessive freak, Yuri.",
        "Stay away from him, you pathetic little shadow.",
        "God, you're such a coward.",
        "You're a freak, Yuri. A pathetic, whispering freak.",
        "Stop staring at him like that. It's disgusting.",
        "You're such a weak, sad little thing."]}

# Wounds: rare, cruel lines that go for a girl's backstory. At most 3 per playthrough, only at
# intensity 5 and up. Each is (line, MC thought). A thought of None picks one from int_wound_thought.
define jl_wound = {
    ("natsuki", "yuri"): [
        ("All you ever do is cut yourself when things get too intense, and then you wonder why nobody can stand being near you.",
            "It isn't for attention. I've watched her hide it for months, in long sleeves and careful hands. Natsuki knows that. That's what makes it a knife."),
        ("No wonder they pick on you at school. You hand them everything on a plate, then act surprised.", None),
        ("Even your own mum only comes by before dark. She can't wait to leave either.", None)],
    ("monika", "yuri"): [
        ("You cut yourself because you're too scared to say what you want out loud. I've seen the sleeves, Yuri. We all have.",
            "It isn't cowardice. It's the loudest thing she's never said, and Monika has always known how to find the quiet parts of people."),
        ("They torment you at school because you let them. You have never once said no.", None),
        ("Your mum's train leaves before dark because she can't stand to be in a house with you.", None)],
    ("natsuki", "sayori"): [
        ("Everything's about you being fragile. Do you even hear yourself?", None),
        ("You smile because you're scared that if you stop, he'll notice there's nothing there.", None),
        ("Even your mum drives all that way to check on you. That's how much she trusts you.", None)],
    ("natsuki", "monika"): [
        ("Your parents can't even stand being in a room with you, and you wonder why.",
            "Her parents bought her a piano so they wouldn't have to sit in the same room. Natsuki doesn't know that. She guessed, and she was right."),
        ("You've never had a real friend. You've had a club and an audience.", None),
        ("You ran this whole club so someone would have to come when you called.", None)],
    ("sayori", "natsuki"): [
        ("You bake for people because nobody at home ever stayed to eat anything you made.",
            "Sayori doesn't know about the house with the green door. She guessed. Her guess is worse than anything I could have told her."),
        ("You act like you hate everyone because you're scared they'll leave. Everyone does, in the end, don't they?", None),
        ("Nobody ever comes to your house, and I wonder why.", None)],
    ("sayori", "yuri"): [
        ("Everyone's so careful with you. Ever wonder if they're just scared you'll fall apart?",
            "That's the thing Yuri is most afraid of. Sayori has no idea how well she's aimed."),
        ("You flinch at everyone because you've made a whole personality out of being hurt.", None),
        ("Your mother comes before it's dark, and leaves before anyone can see how alone you are.", None)],
    ("sayori", "monika"): [
        ("Your mum and dad bought you a piano because it's cheaper than a daughter.",
            "Sayori has never said anything this cruel in her life. I don't think she's even sure she said it."),
        ("You keep us all in a box so you never have to be the one left outside it.", None),
        ("Nobody ever stayed for you, so you made a club that couldn't leave.", None)],
    ("yuri", "natsuki"): [
        ("You bake so you don't have to be at home. We all know. It isn't charming.",
            "She says it quietly, and that's what makes it worse. Quiet, in Yuri, is always carefully chosen."),
        ("You'd bake for a stranger who said one kind word. It's very sad to watch.", None),
        ("You're still waiting at that door for someone to come back, aren't you? Nobody's coming.", None)],
    ("yuri", "sayori"): [
        ("You were born abandoned, so you cling to everyone. It isn't love, it's reflex.",
            "Sayori's father left before she could speak. I never told Yuri. I never told anyone but her."),
        ("You say you're fine so nobody has to carry you. And they carry you anyway, and they never forgive you for it.", None),
        ("All your sunshine is borrowed. Nobody's ever seen you without it. Nobody wants to.", None)],
    ("yuri", "monika"): [
        ("Your parents never held you, so you hold everyone else too tight. We all feel it.",
            "I think that's the truest thing anyone's said all afternoon, and I think that's why it hurts so much."),
        ("You wanted a perfect family, so you built a club nobody is allowed to leave.", None),
        ("Rich, polished and so alone you built a whole room to fill it. It's honestly pitiful.", None)],
    ("monika", "natsuki"): [
        ("Your mother left, and you've spent every year since making sure nobody gets close enough to do it again. It's working perfectly.",
            "It's perfectly aimed, and it's exactly what Natsuki trusted me with, on a canal path, in the dusk."),
        ("A girl who bakes for company is a girl who eats alone.", None),
        ("You'll be waiting by that door till you're old, Natsuki. Nobody's coming back for you.", None)],
    ("monika", "sayori"): [
        ("Your father left before you could say a word, and you've been smiling at the door ever since, hoping someone comes back.",
            "Sayori's smile doesn't move. That's how I know it's gone in all the way."),
        ("You're going to wear him down, you know. Everybody gets tired of the one who's always sad.", None),
        ("He'll leave you too. They all do. You've never once asked why.", None)]}

# Crossed lines: the rarest. Unforgivable, then the speaker walks out for the rest of the day.
define jl_crossed = {
    ("natsuki", "sayori"): [
        "I'm done with you. Do you hear me? Done. Stop texting him, stop looking at him, stop haunting the edge of every room I'm in.",
        "Go home to your empty house and stay there. Nobody here needs you.",
        "Don't you dare cry at me. You don't get to be the hurt one after that.",
        "Take the smile off. I'm sick of watching you put it back on.",
        "You can have the rest of the club. I'm not sharing a room with you today.",
        "If you follow me out of here I will say worse, and I will mean it."],
    ("natsuki", "yuri"): [
        "Stay away from me. Stay away from him. I hope he never reads another word you write.",
        "You're disgusting. You make my skin crawl, and everyone else is just too polite to say so.",
        "Don't look at me like I'm the cruel one. You started this in a whisper.",
        "Keep your careful sentences. I'd rather be loud than that.",
        "Get your bag. I don't want you in the chair next to mine.",
        "Say one more soft thing and I will put the book in the corridor myself."],
    ("natsuki", "monika"): [
        "You're such a fucking bitch, Monika. Get out of this club. Nobody wants you here. Nobody ever did.",
        "You're a fake, and your whole perfect life is fake, and one day everybody's going to see it.",
        "Stop smiling. You don't get to look calm after that.",
        "Keep the desk. I'm not asking your permission to walk out.",
        "Don't call this a meeting. You hurt someone and named it honesty.",
        "I hope the door catches the part of you that thinks this is fine."],
    ("sayori", "natsuki"): [
        "I never liked you. I just pretended because it was easier. Do you understand? All of it. Pretend.",
        "Go home, Natsuki. See if anyone's waiting.",
        "I laughed at your poems. Not with you. At them. I just never let you hear it.",
        "You think being angry makes you brave. It makes the room smaller.",
        "Don't come to my house. Don't text me. I'm done practising being your friend.",
        "Leave the tin. I don't want a sweet thing from you today."],
    ("sayori", "yuri"): [
        "I hate you. I've hated you for weeks. I smiled the whole time and I hated you.",
        "Nobody wants you here. We just don't have the heart to say it.",
        "I used to think you were gentle. You're just afraid of being ordinary.",
        "Stop apologising. It's how you make the rest of us feel rude for being here.",
        "I don't want your tea, or your corner, or your voice in this room.",
        "You can keep the quiet. I'm taking the rest of the afternoon away from you."],
    ("sayori", "monika"): [
        "You're not our president. You never were. You just sat in the chair first.",
        "I hope he sees what you are. I hope he sees it tomorrow.",
        "You don't get to tell me when my face is allowed. Not today.",
        "I counted you, Monika. You came out short, and I'm done pretending that was kind.",
        "Keep the club. I don't want a seat in a room you laid out.",
        "If you write my name down after this, cross it out. I mean that."],
    ("yuri", "natsuki"): [
        "You're nothing. Do you understand? A loud, angry nothing, and I'm done being quiet about it.",
        "I wish I'd never sat down at your table. I wish I'd never met any of you.",
        "Your voice fills the room and it still doesn't manage to say anything.",
        "I am finished flinching so you can feel important.",
        "Don't bring me anything sweet. I don't want a gift from a mouth like that.",
        "Leave the shelf. Leave the chair. Leave me the quiet you keep spending."],
    ("yuri", "sayori"): [
        "I wish you'd never come to this club. Everything was quieter before you.",
        "He'd be so much happier if you just went away and let him breathe.",
        "Your cheer is a noise. I have wanted it to stop since before today.",
        "Don't tidy me. Don't pat my shoulder. I am not one of your little plans.",
        "I would rather sit alone than be smiled at by someone who is working at it.",
        "You turned kindness into a job, and I am tired of being the work."],
    ("yuri", "monika"): [
        "You're hollow. I looked, and there's nothing. There's never been anything.",
        "I'll tell everyone what you are. Every single one of them. And I'll make sure he hears.",
        "You speak as if the room is yours. It isn't. Not the corner. Not me.",
        "I have watched you edit people. I will not be a sentence you finish.",
        "Don't come near my book. You have already put your hands on enough.",
        "If you smile at me again I will repeat this, louder, and I will not be sorry."],
    ("monika", "natsuki"): [
        "You're dismissed. From the club, from my sight. Pack your things.",
        "I could end your time in this club with a single sentence. Don't make me say it.",
        "You've had your scene. It was loud, and it was not impressive.",
        "Take the bag or leave it. Hovering is not an argument.",
        "I have been patient with the performance. The performance is finished.",
        "You may shout in the corridor. You will not shout over me in here."],
    ("monika", "sayori"): [
        "I've tolerated you. That's all it ever was. Tolerance.",
        "You're a mistake I made in recruiting. I should have seen it on the first day.",
        "The brightness was never convincing. I let it stand because it was useful.",
        "You don't get to fall apart in this room and call the pieces honest.",
        "I asked you to hold the afternoon together. You couldn't manage even that.",
        "Go and be everyone's friend where I don't have to watch the work."],
    ("monika", "yuri"): [
        "You're a danger to this club, and I'll say so to anyone who asks.",
        "Everyone can see what you are. They just let me be the one who says it.",
        "You confuse intensity with depth. Today it was only a mess.",
        "Close the book. You don't get to hide in it while I am still talking.",
        "The quiet corner was a courtesy. Consider the courtesy over.",
        "If you're going to cry, do it somewhere that doesn't become the whole meeting."]}

# What the target does after a wound, as (what happens, does she leave the room for the day).
define int_wound_react = {
    "yuri": [
        ("Yuri doesn't answer. Her hand goes to her sleeve and stays there, gripping it, and her breath has gone shallow and careful.", False),
        ("Yuri stands up so fast her chair goes over. She doesn't pick it up. She walks out with her book clutched to her chest, and the door clicks shut behind her, very softly, which is somehow worse than a slam.", True),
        ("Yuri laughs once, a thin, broken sound, and sits back down with both hands pressed flat on the desk to stop them shaking.", False),
        ("Yuri says nothing at all. She takes her bag, folds her sleeves over her wrists, and leaves the way someone leaves a library. I hear her footsteps all the way down the corridor.", True),
        ("Yuri's mouth shapes a word and doesn't let it out. She nods once, as if she's agreeing to something she hates.", False),
        ("Yuri turns her book face down and keeps her eyes on the desk. She doesn't blink as often as she should.", False),
        ("The chair scrapes. Yuri is already at the door, bag on one shoulder, the book left open where she was sitting.", True),
        ("Yuri says 'excuse me' in a voice that isn't hers, and she's gone before anyone can answer it.", True)],
    "natsuki": [
        ("Natsuki's mouth opens and closes. For a second, in the white of her face, she looks about eight years old. Then the scowl slams back down, too fast, like a door.", False),
        ("Natsuki's face goes white, then red. 'Fine,' she says, very quietly, and picks up her bag. She doesn't slam the door. That's how I know it's bad.", True),
        ("Natsuki throws the nearest thing she can reach, a pencil case, which hits the wall and bursts open. Nobody moves. Then she's shaking, and she can't stop.", False),
        ("Natsuki opens her mouth to shout, and nothing comes out. Then she grabs her bag and runs, and I hear her sneakers on the stairs.", True),
        ("Natsuki laughs once, a sharp little bark, and presses the heel of her hand over her mouth as if she can put the sound back.", False),
        ("Natsuki sits down hard and stares at the table. Her knee jumps. She puts both hands on it until it stops.", False),
        ("Natsuki stands, catches her own chair with her hip, and walks out with her chin up and her eyes wet.", True),
        ("'I'm getting water,' Natsuki says, which is not true, and she's through the door before the lie can sound like one.", True)],
    "sayori": [
        ("Sayori laughs, one bright little note, and it's the worst sound I've heard in this room. Her eyes are very wet and her smile hasn't moved.", False),
        ("Sayori nods, over and over, smiling, as if she's agreeing with a joke. 'You're right,' she says. 'You're right.' Then she's out of the door before the smile can fall.", True),
        ("Sayori's smile cracks right down the middle. She holds it together with both hands, pressing her fingers to her mouth.", False),
        ("Sayori sits down very slowly and puts her head on her arms, as if she's just going to rest for a minute. She doesn't lift it again.", False),
        ("Sayori finds her ribbon and twists it until the knot goes tight. She doesn't look at either of us.", False),
        ("Sayori tries to start a new sentence and leaves it half finished, smiling at the half as if it were the whole.", False),
        ("Sayori stands, still nodding, still bright, and walks out humming something that isn't a tune.", True),
        ("Sayori gets as far as the doorway and stops, one hand on the frame. Then she goes, and the humming stops with her.", True)],
    "monika": [
        ("Monika's smile doesn't move at all. That's how I know. A real smile would have flinched.", False),
        ("Monika's smile holds all the way to the door. 'I think we should stop here for today,' she says, evenly, and walks out of her own club room with her back straight, and doesn't look back.", True),
        ("Monika straightens a stack of papers that's already straight. She does it twice. 'Well,' she says, in a perfectly normal voice. 'That was instructive.'", False),
        ("Monika looks at me, only me, and for a second the whole performance drops. It's the face of someone checking she's still real. Then she puts it back on.", False),
        ("Monika writes one word on the top sheet and crosses it out so hard the pen goes through the page.", False),
        ("Monika folds her hands. The knuckles go pale. The smile stays exactly where she left it.", False),
        ("Monika picks up her bag as if the meeting has simply ended. 'We'll resume tomorrow,' she says, and the corridor takes her.", True),
        ("Monika laughs, lightly, and leaves in the middle of the laugh. The sound stays in the room after she doesn't.", True)]}

define int_wound_thought = {
    "yuri": [
        "That isn't true. It was never true. It's just exactly the sort of lie that sounds like it might be.",
        "She's been told this before, in other words, by other people. I can see it land on a bruise that's already there.",
        "I want to say her name, and I don't, because a name would make her have to answer.",
        "She's looking at the closed book as if it might disagree with what was just said.",
        "I think she's counting her breaths. I think she's losing the count.",
        "The air feels thinner in her corner. I don't know a better way to say it.",
        "Nobody is looking at her, which is its own way of looking.",
        "I keep thinking I should move my chair. I keep not doing it."],
    "natsuki": [
        "That isn't true either. But Natsuki has spent years learning how to believe it.",
        "She was already braced. That's the horror of it. She's been waiting for somebody to say it.",
        "The anger is real. The aim of it is what's shaking.",
        "If anyone touched her shoulder now, I think she'd bite. I think she wants someone to risk it.",
        "The scowl is doing all the work. The rest of her face has stopped helping.",
        "She has decided not to cry in this room. I can see the decision, and what it costs.",
        "I want to tell her to sit. I don't think she would hear it as kindness.",
        "She looks at the door like it's a question, and then she looks at the table instead."],
    "sayori": [
        "I want to tell her it isn't true. I want to say it in the loudest voice I have, and I can't find the voice.",
        "That's the one she's always been afraid someone would say. She told me once, sideways, on a swing.",
        "The smile is still there. I trust it less than anything else in the room.",
        "I think she's trying to make the sentence smaller by agreeing with it.",
        "Her hands are busy so her face doesn't have to be.",
        "She's being so reasonable. That's the part that scares me.",
        "If I laugh with her I'm helping. If I don't, I'm leaving her in it. I can't tell which is worse.",
        "I want to say her name the way you do when you've dropped something. I don't."],
    "monika": [
        "I've never seen anyone hit her. It's strange how a perfect face can show a bruise.",
        "She knows what that line is built from. She built it herself, years ago, and hid it where nobody looked.",
        "She's already sorting what this will mean tomorrow. I can see the sorting.",
        "The voice is fine. The pen isn't. I believe the pen.",
        "She heard every word, and she's angry that she heard them.",
        "For a second she looked like a person who had been spoken to. Then she looked like the president again.",
        "I don't know whether the apology belongs to her or to the room. Neither one feels like mine.",
        "She's still in the chair. I think the chair is the only thing she's sure of."]}

# When the MC stays with the girl who was left behind, and when he tells the speaker she went too far.
define int_comfort = {
    "sayori": [
        "Thanks. Sorry. Sorry, this is a lot of noise to make in a club room.",
        "Can you just sit here? Not talk. Just sit.",
        "You stayed. Okay. That helps. You don't have to do anything else.",
        "I'm going to be quiet for a minute. Don't let it worry you. I'm still here.",
        "Can you pass me the ribbon? I dropped it, and I don't want to bend down yet.",
        "I'll tidy the room later. Not now. Now I just need the chair.",
        "If you talk, talk about something small. Not this.",
        "I'm glad it's you and not the door. I don't think I could do the door."],
    "natsuki": [
        "...Yeah. Fine. Just don't say anything nice or I'll lose it.",
        "Tch. You didn't have to stay. ...Thanks.",
        "Sit down. Not close. Just sit, so the room isn't empty.",
        "If you say it's okay I will actually hit you. Just be here.",
        "Don't watch my hands. They're being stupid.",
        "You can have the chair. I'm not using it properly anyway.",
        "Don't tell her I was like this. I'll deny it, and I'll be good at it.",
        "I'm not saying thank you again. You heard it. That's the quota."],
    "yuri": [
        "Thank you. I think I need to sit very still for a while.",
        "You're staying. I... I'll try to be worth it.",
        "Could you sit where I can see you? Not near. Just where I can see you.",
        "I don't want tea, and I don't want a poem. I want the minute to end.",
        "If I go quiet, I'm not asking you to fill it. Please don't.",
        "Thank you for not going after her. I think I needed the one who stayed.",
        "My voice is going to sound strange. Ignore the strange part.",
        "You can read, if you want. I'll know you're here anyway."],
    "monika": [
        "That's kind. I'm all right. I've had a great deal of practice at being all right.",
        "Stay, then. Don't say anything. It's a lovely change.",
        "You're more useful when you don't perform it.",
        "I'll be myself again shortly. I'd rather you saw this for as little time as possible.",
        "Don't tidy the papers. I need one thing in the room to be wrong.",
        "Sit in the good chair. I don't want it.",
        "If you apologise for them, I'll have to be gracious. Please don't make me.",
        "Stay until the clock sounds ordinary. Then you can go."]}

define int_called_out = {
    "sayori": [
        "I know. I know it was. I didn't know I could say something like that.",
        "You're right. I'm sorry. I don't know where that came from.",
        "I heard it. I heard myself. I don't get to smile that one away.",
        "You're right to say it. I was awful. I'll say so properly when I can stand up.",
        "I don't want her to forgive me yet. I just don't want to have been that.",
        "Okay. I'll stop talking. That's the least the room is owed.",
        "I thought I was being honest. It came out mean. I can hear the difference now.",
        "If you see her, tell her I'm sorry. I shouldn't be the one who walks in."],
    "natsuki": [
        "...Yeah. Yeah, okay. It was. I don't want to hear it. ...Yeah.",
        "Don't. Don't lecture me. ...You're right. Shut up.",
        "I know. You don't have to say the same thing twice.",
        "It was too far. There. I said it. Don't make me decorate it.",
        "She didn't deserve the last one. The ones before, maybe. Not the last one.",
        "Fine. I'll shut up. That's the sorry. Take it.",
        "Don't look so shocked. I can tell when I've been a jerk.",
        "If I go after her I'll make it worse. So I'm staying. That's the apology."],
    "yuri": [
        "I know. I could hear myself saying it, and I couldn't stop.",
        "You're right. I'm so sorry. I don't know who that was.",
        "Yes. It was too far. I knew the sentence, and I used it anyway.",
        "I don't have an excuse that isn't another sentence. So I won't offer one.",
        "Please don't make me repeat it. I agree with you. That's the whole of it.",
        "I sounded like someone I wouldn't sit beside. I'm sorry you heard it.",
        "I'll write the apology later. Saying it now would only be messy.",
        "You're right. I'll be quiet. Quiet is the only decent thing I have left."],
    "monika": [
        "I know. I'll apologise. It'll be a very good apology, and it will still be true.",
        "You're right. It wasn't fair. I'd like to say it won't happen again.",
        "Correct. I went past the line. I'll own the line, if not the way I crossed it.",
        "You're right, and I dislike how badly I want to argue with a true thing.",
        "I'll speak to her. Not this minute. This minute I'd only make it elegant.",
        "Thank you for saying it to my face. Most people save it for the corridor.",
        "I can hear you. I don't enjoy it. Those are different skills.",
        "Leave it with me. I'll be decent about it. Decent is not the same as comfortable."]}

# Walking out, for the speaker of a crossed line.
define int_storm = {
    "sayori": [
        "Sayori's hands are shaking. She grabs her bag and goes, and the corridor swallows the sound of her.",
        "Sayori stares at what she's said as if it's on the floor between us. Then she's gone, too fast to stop.",
        "Sayori puts the ribbon in her pocket like a prop she's finished with, and she leaves without the smile.",
        "Sayori laughs once at nothing, starts to pick up a chair, and abandons it halfway.",
        "Sayori backs up two steps, as if she might unsay it, and then she turns and goes.",
        "The biscuit is still on the desk. Sayori doesn't take it. That's how fast she's moving.",
        "Sayori says sorry to the doorframe on the way out, and not to either of us.",
        "Sayori's bag hangs open. A pen drops. She doesn't stop for it."],
    "natsuki": [
        "Natsuki shoves her chair in so hard it bounces, grabs her bag, and goes. She doesn't slam the door. Her hands are shaking too much to slam it.",
        "Natsuki is out of the room before the words have finished. I hear her breathing in the corridor, fast and furious, and then her footsteps.",
        "Natsuki wipes her face with her cuff on the way out and pretends she was fixing her hair.",
        "Natsuki stops with her hand on the handle, says nothing, and leaves as if the pause insulted her.",
        "The cupcake stays on its napkin. Natsuki looks at it and leaves it for somebody else.",
        "Natsuki kicks the doorstop aside and doesn't look to see where it ends up.",
        "Out in the corridor I hear her swear at a poster, not at us.",
        "She takes the manga and nothing else. The chair is still turning when the door shuts."],
    "yuri": [
        "Yuri covers her mouth as if she could take it back. Then she turns and goes, very fast, with her sleeves pulled down over her fists.",
        "Yuri leaves without her book. I've never seen her leave a book.",
        "Yuri closes the book on her pen and doesn't notice. The pen stays. She doesn't.",
        "Yuri pushes her chair in without looking, as if neatness made leaving allowed.",
        "Yuri stops in the doorway long enough for one breath, and spends it on nothing we can hear.",
        "The door doesn't slam. Yuri catches it, and the softness is worse.",
        "Yuri walks out with her shoulders up, as if the corridor were cold, and she doesn't look at the desk.",
        "A loose page slides out of her bag. She sees it. She leaves it where it fell."],
    "monika": [
        "Monika looks at us both, straightens her cuffs, and walks out as if she's the one who's been wronged. The door closes with a perfect little click.",
        "Monika smiles, a small, terrible smile, and leaves. She's still smiling when I hear her footsteps on the stairs.",
        "Monika caps her pen, sets it parallel to the notebook, and leaves the neatness behind.",
        "Monika lifts the club key off its hook. I don't know whether she means to bring it back.",
        "She almost stops, as if she might close the meeting properly, and then she decides we don't get the ending.",
        "Her footsteps in the corridor are perfectly even. That's the angriest thing about them.",
        "Monika switches the light off as she goes. The room blinks. She doesn't.",
        "She leaves the notebook open on the exact page. It's the only untidy thing she does."]}

# What the girl who walked out says when the MC catches up with her.
define int_chase = {
    "sayori": [
        "You came after me. Sorry. You shouldn't have. I'm not very good company right now.",
        "I'm okay. I'm just walking. I'm good at walking.",
        "Don't be nice to me yet. I'll cry, and I don't want to cry in the corridor.",
        "You don't have to fix the sentence. I just didn't want the corridor to be empty.",
        "I said a thing I can't put back. Walking doesn't unsay it.",
        "If you tell me it's all right, I'll believe you, and I don't think I should yet.",
        "I'm going down to the stairwell. You can come. You can also not.",
        "My face is still doing the smile. Ignore it. It's a habit, not a report."],
    "natsuki": [
        "What? What do you want? I'm fine. I'm just... walking. Leave me alone.",
        "...You came after me. Stupid. Now I have to be nice.",
        "Don't look at me. My face is doing a thing. Don't look.",
        "If you came to agree with her, turn around.",
        "I didn't slam the door. I wanted to. That's the only good decision I made.",
        "Don't hug me. Just stand there and be a person.",
        "I'm walking the long way. You can do the first bit. Not the bit near home.",
        "Say something stupid, so I can be angry at that instead."],
    "yuri": [
        "You followed me. I... I didn't think anyone would. I'm not very good at leaving gracefully.",
        "I'll be all right. I just need the stairwell. It's quiet there.",
        "Please don't tell me it wasn't true. I need a minute before I can hear that.",
        "I know the book is still open. I'm choosing not to go back, which is new for me.",
        "The stairwell smells like dust. It's still better than that room.",
        "Stand on the step below me. I don't want to be looked down on.",
        "I'm not going to give you a scene. I'm going to be quiet. That's the whole plan.",
        "If you came to repeat her, I've already learned it."],
    "monika": [
        "You shouldn't have followed me. I'm perfectly composed. Look. See?",
        "I'll be back tomorrow. I always am. It's rather the problem.",
        "Thank you for coming. I'd like to say I didn't need it.",
        "This is a poor corridor for a scene. You've started one anyway.",
        "Don't tell me I was in the right. I know what being right feels like, and this isn't it.",
        "Walk me as far as the stairs. I'll pretend that was where I was going.",
        "Tomorrow I'll be impossible. Today you can have the last word.",
        "I left the pen. I'm not walking back for a pen."]}

define int_openers = {
    "sayori": [
        "Oh, are you two talking? Sorry! Can I join? I'm a good listener. A better one than her.",
        "You said you'd come find me. It's been an hour. I've been so good about it.",
        "Hi! Hi. I brought you a biscuit. I didn't bring her one. Sorry. I only had one.",
        "I was just walking past. For the third time. I wasn't counting. I was just counting.",
        "Can I sit here? There's room. There's always room, if someone makes it.",
        "You look so happy with her. That's good. I'm happy. Look, I'm smiling. It's working, right?",
        "[player]. [player]. [player]. Sorry. I just wanted to say it a few times and see if you'd turn around.",
        "I saved you a seat next to me. It's been empty all lunch. It's fine. Chairs don't mind.",
        "Oh! Are you talking about the festival? I have lots of thoughts about that. Nobody's asked for them yet.",
        "Is this a private conversation? It's only that I'm standing right here, and nobody's looked."],
    "natsuki": [
        "Hey. Hey! You've been over there for ages. Is she really that interesting?",
        "Oh, don't mind me. I'm only the person you promised to read a poem for.",
        "Tch. Are you two going to talk all day? Some of us have been waiting, you know.",
        "It's not that I care who you sit with. It's just weird, that's all. It's weird. Stop looking at me.",
        "I made too many cupcakes. Obviously. Not for you. For... someone. Anyone. Take one.",
        "You can't just sit with her the whole time and not even ask what I'm doing. That's rude. It's just rude.",
        "Move over. I'm sitting here. No, I don't care that it's cramped.",
        "Hey, [player]. Quick question. Which of us actually asked you to come over first?",
        "Don't you dare look at me like that. I'm not jealous. I'm just standing here very angrily.",
        "Fine. FINE. Talk to her. See if I care. ...Are you still talking to her?"],
    "yuri": [
        "S-sorry. It's just, you've been talking for a really long time. I was keeping track. Please don't be angry.",
        "I wasn't listening in. I was reading. Mostly. I turned the same page eleven times.",
        "Can I say something? I know I'm interrupting. I'm going to regret it, but I can't un-notice it.",
        "I brought you tea. I made it forty minutes ago. It's cold now. I kept thinking I'd bring it over.",
        "I'm sorry. I'm really sorry. I just can't sit over there any more, listening to it.",
        "You said you'd read my poem. You said it on Tuesday. I counted the days.",
        "Everyone keeps telling me to speak up more. So. I'm speaking up. This is me. Speaking up.",
        "I'll only stay a moment. Please keep talking. I'll be quiet. Quiet is the thing I'm best at.",
        "I saw you laugh at something she said. I haven't heard you laugh like that at anything I've said.",
        "Is this where I'm supposed to say I don't mind? I've been rehearsing it, and it won't come out."],
    "monika": [
        "Sorry to cut in. I need him for a moment. Actually, for longer than a moment.",
        "Oh good, you're both here. I was going to ask the club something, but I'll start with whoever has time.",
        "I don't want to interrupt a good conversation. I'm going to anyway, because there's something we need to settle.",
        "I've rearranged the schedule. You'll notice you're down with me this afternoon. I'm sorry, did nobody tell you?",
        "Let me guess. She asked you a question and you answered honestly. You always do. It's one of your best qualities, and it's unfortunate for everyone else.",
        "I'd say I'm sorry to interrupt, but we both know I'm not.",
        "You've been over here for twenty-two minutes. I wasn't counting. I keep a very exact sense of time.",
        "Quick check-in, everyone. Nobody's in trouble. Except possibly whoever's monopolising him.",
        "I wanted to ask how your afternoon is going. I already know how it's going. I wanted you to say it.",
        "I'll keep this brief. You both look very comfortable. That's the problem."]}

define int_react = {
    "sayori": [
        "We were in the middle of something, actually. Just a few minutes? Please?",
        "Oh. Hi. We were just talking. It's... it wasn't important. It was, a bit.",
        "I'm sorry, can it wait? He only just sat down.",
        "Hi! Yes! We're talking! It's going really nicely, thank you!"],
    "natsuki": [
        "Do you mind? We're talking.",
        "Seriously? Now? We were in the middle of something.",
        "Tch. Wait your turn. We're busy.",
        "What do you want? We were talking, and it was actually going fine."],
    "yuri": [
        "Oh. S-sorry. We were just... in the middle of something.",
        "I was hoping we could finish. If that's all right.",
        "Um. Hi. We were talking. It's okay. It's... fine.",
        "Could you wait? Please? I don't get a lot of time like this."],
    "monika": [
        "We were in the middle of something. I'd appreciate it if you waited.",
        "Of course. In a moment. We're not quite done here.",
        "I don't remember scheduling this interruption.",
        "Give us a minute. It's a good conversation."]}

define int_retort = {
    "sayori": [
        "In the middle of something. For the whole afternoon. Funny how it's always you.",
        "I know. I know it's rude. I'm going to be rude anyway.",
        "You've had him all day. I only want a little.",
        "Don't. Don't use that voice on me."],
    "natsuki": [
        "A minute? You've had an hour. I've been watching the clock like an idiot.",
        "Oh, you're busy. Sure. That's what you always say when it's me.",
        "Wait my turn? Are you kidding me?",
        "Fine, I'll say it. I don't like how much you've had him."],
    "yuri": [
        "I've been waiting. I've been very good about waiting. I don't think I can be good any more.",
        "I'm sorry. I'm sorry. But I'm not going to go back over there.",
        "I know I should let you finish. I can't make myself.",
        "Please. Please don't. I've had a really bad day."],
    "monika": [
        "I'd love to wait. I just don't think it's in anyone's interest that I do.",
        "A minute. You always say a minute. I've been counting your minutes.",
        "Funny. I don't remember offering a vote on this.",
        "I'll be quick. I'll be very quick. And then we'll see who's still talking."]}

define int_pitch = {
    "sayori": [
        "I know what he's like when he's tired. I know how he takes his tea. She's known him for weeks.",
        "I've been here the longest. I'm the one who stayed.",
        "I make him laugh when everything feels heavy. Who else does that?",
        "I notice when he's quiet. I notice everything. Don't you want to be noticed?",
        "I'd do anything for him. Anything. Can she say that?"],
    "natsuki": [
        "I'm honest with you. I tell you when you're being an idiot. Nobody else does.",
        "I cook for you. I made something just for you, and I never do that.",
        "I don't hide behind poems or smiles. What you see is what you get.",
        "I fight for the people I care about. Do you see anyone else fighting?",
        "When I say I like you, it's real. I don't know how to say it any other way."],
    "yuri": [
        "I read every word you've ever written to me. I remember all of them.",
        "I know you. The real you. The one that doesn't talk to anyone else.",
        "I'd never make you choose between me and the club. I just want a little corner of you.",
        "I notice the way you go quiet when something's wrong. I understand that silence.",
        "No one will ever love you as carefully as I do."],
    "monika": [
        "I see all of you, not just the easy parts. I've seen what you're afraid of.",
        "Everything good that's happened in this club happened because I made room for it. Let me make room for you.",
        "I'm the only one who can promise it'll be all right, and mean it.",
        "I can give you a future. They can give you an afternoon.",
        "I've never asked you for anything. I'm asking now."]}

define int_won = {
    "sayori": [
        "Really? Me? ...Okay. Okay, good. Sit down, I'll find the biscuits.",
        "You picked me. Sorry, I'm crying a bit. It's the happy kind. I think.",
        "I knew. I didn't know. I'm so glad I didn't have to know.",
        "Okay! Okay. I'll be so good. I'll be the best company. Watch.",
        "Thank you. Thank you for saying it out loud.",
        "Oh! Sorry, I forgot what to do with my hands. Sit. Sit anywhere. Sit next to me.",
        "I didn't think you would. I'm going to remember this for ages.",
        "Come on. I know a quiet bench. We won't even have to talk."],
    "natsuki": [
        "...Obviously. Obviously you'd pick me. Hmph. Sit, then.",
        "W-well, duh. Took you long enough. Don't look so smug.",
        "Good. Good! I mean. Fine. Whatever. That's... acceptable.",
        "Idiot. You didn't have to make such a big thing of it. ...Thanks.",
        "Don't read into it, okay? You just chose right. That's all.",
        "Hah! Did you hear that? He picked me!",
        "...I'm not blushing. It's hot in here. Shut up and sit.",
        "Come on, then. I've got manga you haven't read. You're going to read it. Now."],
    "yuri": [
        "Y-you chose me. I... thank you. I won't waste it.",
        "Oh. I had a speech prepared, for if you said no. I don't have one for this.",
        "You're sure? Okay. Okay. Please don't change your mind. Not yet.",
        "I'll be quiet. I mean, I'll try to talk. I'll try both. I'll do my best.",
        "My hands are shaking. It's only that. It's only happiness. I think that's what this is.",
        "Thank you for not making me beg. I would have. I'm sorry that's true.",
        "I've read about moments like this. It's smaller than the books say. And much better.",
        "Could we go somewhere quieter? I'd like to hear you properly."],
    "monika": [
        "Good. That was the right call. Come on. Walk with me.",
        "I knew you'd see sense. I'm glad you did it without being asked twice.",
        "Thank you. I'll make it worth your while. I always do.",
        "Of course. Naturally. Sit with me. I've saved the good chair.",
        "That's all I wanted. Honestly. It's a very small thing to ask for.",
        "That's a very sensible decision. I'll remember that you made it.",
        "Well. That settles that, doesn't it? Come on. I've got something to show you.",
        "I won't gloat. I'll just be very, very pleased."]}

define int_lost = {
    "sayori": [
        "Oh. Okay. That's okay. I'll just go and sit down. I'm good at sitting.",
        "It's fine. It's totally fine. I'm smiling. See? I'm still smiling.",
        "I understand. Really. I'll go and tidy the tea things. Somebody should.",
        "Okay. Maybe next time. There's always a next time. ...Right?",
        "That's okay! I'm glad one of us gets to be happy. I mean it. I do.",
        "Sorry I made you choose. I shouldn't have. I'll be quieter."],
    "natsuki": [
        "Whatever. FINE. I didn't want to sit there anyway. Idiot.",
        "Yeah, yeah. Have fun. See if I care.",
        "Tch. Good luck. You'll need it, picking like that.",
        "It's not like I wanted to be picked. Don't look at me.",
        "Hmph. Your loss. I make really good cupcakes.",
        "...Fine. Fine! Just don't expect me to be nice about it later."],
    "yuri": [
        "Yes. Of course. I... thank you for being honest.",
        "I understand. I think I understood before you said it.",
        "That's all right. I'll go back to my book. It's always there.",
        "Please don't apologise. It would only make it worse.",
        "Thank you for telling me. It's easier than guessing.",
        "Of course. I hope you'll both be very happy."],
    "monika": [
        "I see. That's very informative. I'll adjust my expectations accordingly.",
        "Of course. A fair decision. I'll respect it.",
        "I'll be in the clubroom, if anyone needs the president. Though it seems someone has decided already.",
        "Noted. Enjoy your afternoon. I'll be sure to enjoy mine.",
        "That's your choice. I'd hate to be the sort of person who couldn't accept one.",
        "How very honest. I think I prefer lying, personally."]}

# After being chosen, the winner takes one quiet, targeted shot at the girl who lost, as (winner, loser).
define int_snark = {
    ("natsuki", "sayori"): [
        "Good. Some of us don't need a rescue committee.",
        "Funny. You always seemed the type to cheer for second place.",
        "Don't worry, Sayori. There's still the biscuit.",
        "You can stop practising, Sayori. Fine didn't get picked.",
        "You're so good at sharing. He just didn't ask to be shared.",
        "You've got a rule for days like this. I hope it fits in your pocket."],
    ("natsuki", "yuri"): [
        "Good call. Some people prefer conversations that don't come with footnotes.",
        "Take notes, Yuri. This is what talking looks like.",
        "I'd say don't take it personally, but I know you will.",
        "You apologised before he finished the sentence. That's a skill.",
        "Close the book, Yuri. It wasn't the one he was choosing.",
        "You had a whole silence ready. He walked past it."],
    ("natsuki", "monika"): [
        "Guess the president doesn't get every vote.",
        "Wow. Almost like you can't just rearrange people.",
        "Don't worry, Monika. I'll make sure he remembers to put you in the minutes.",
        "You answered him before he chose. The answer was still you.",
        "You can leave the pen open. There's nothing left to fix.",
        "Your smile got there on time. He didn't follow it."],
    ("sayori", "natsuki"): [
        "It's okay, Natsuki! Second place is still a place.",
        "Loud isn't the same as chosen. But I'm sure you'll get there!",
        "I'll save you a seat for next time. A far one.",
        "You can turn the tin back around, Natsuki. We already saw it.",
        "You didn't want it to be a thing. He made it one anyway.",
        "Your ears gave you away before your mouth did."],
    ("sayori", "yuri"): [
        "Aw. Maybe next time you'll say it out loud.",
        "It's all right, Yuri. You can read about it later.",
        "Don't be sad. I'm sure there's a book about it.",
        "You packed a speech for losing, Yuri. You can use it now.",
        "You hid it so carefully. He still looked this way first.",
        "The quiet bit of floor is still there. It just isn't next to him."],
    ("sayori", "monika"): [
        "Even presidents get outvoted sometimes, Monika. Isn't that nice?",
        "I hope the schedule has room for being wrong.",
        "You can put it in the minutes.",
        "You already knew how this went, Monika. It didn't help.",
        "The good chair can wait. He isn't walking that way.",
        "You steered so softly. He stepped the other way anyway."],
    ("yuri", "natsuki"): [
        "Maybe next time try asking nicely. People tend to notice.",
        "No hard feelings, Natsuki. I'm sure you'll shout about it later.",
        "It's okay. You've got the cupcakes. They never turn anyone down.",
        "Whatever is a very small word for how tightly you're holding on.",
        "You can stand in front of the shelf. He isn't looking at it.",
        "You said it was only the heat. Nobody in the room believed you."],
    ("yuri", "sayori"): [
        "Don't worry, Sayori. You still have the biscuits. They're very loyal.",
        "That's okay. You always land on your feet.",
        "I'm sure you'll find someone else to smile at.",
        "You had so many little plans, Sayori. None of them were this.",
        "Being easy to be around isn't the same as being asked to stay.",
        "You were going to say you were fine. You don't have to. I heard it."],
    ("yuri", "monika"): [
        "I'm sure the minutes will call it unanimous.",
        "Even you can't schedule everything, Monika.",
        "It's all right. You can pretend you planned it.",
        "You counted this one already, Monika. It came out differently.",
        "You said your line a beat too early. It showed.",
        "You can arrange your face. You can't arrange his answer."],
    ("monika", "natsuki"): [
        "Don't worry, Natsuki. We'll find you something to be in charge of.",
        "Chin up. Not everyone gets picked on the first try.",
        "Thank you for the honesty, Natsuki. There's always the kitchen.",
        "You don't have to say obviously, Natsuki. It wasn't.",
        "Keep the spare. That was never what he was choosing.",
        "Crossing your arms doesn't put you back beside him."],
    ("monika", "sayori"): [
        "I knew you had good taste, Sayori. It's a pity some people can't say the same.",
        "Don't look so crushed, Sayori. It was lovely. It just wasn't a contest.",
        "It's all right. Someone has to be everyone's second choice.",
        "You wrote a rule against big decisions. This one was quite small.",
        "Cheerful is a lovely habit, Sayori. It just didn't vote.",
        "You can still wave. That part was never in question."],
    ("monika", "yuri"): [
        "Don't be too disappointed, Yuri. Reading about it is practically the same.",
        "There's no shame in a quiet defeat, Yuri.",
        "I do hope you'll keep writing. You're so good at the sad ones.",
        "You don't have to apologise for this one, Yuri. It was very neat.",
        "Leave it in the margin, if you like. I won't be reading it back.",
        "Your hands went still. That's usually how I know."]}

# Harder losses, used after the nastier fights (intensity 5 and up).
define int_lost_hard = {
    "sayori": [
        "Of course. Of course you did. I knew it, I did. I'm just so tired of knowing.",
        "Don't worry about me. Nobody ever has to. That's the thing about me.",
        "Right. I'll go and be pleased for you somewhere you don't have to watch.",
        "You picked her. I can clap. I'm very practised at clapping for other people.",
        "Don't explain it. An explanation is just a long way of leaving.",
        "I hope the hour is worth it. I hope I'm not still counting it later.",
        "I'll be ordinary by Monday. That's a promise, and it's also a warning.",
        "I'm going to stop talking before I agree with you."],
    "natsuki": [
        "You're such an idiot. You know that? An idiot. Don't talk to me.",
        "Forget it. Forget the poem, forget everything. I'm done.",
        "Cool. Have a lovely time in that chair.",
        "Don't touch what I brought. It isn't for people who pick like that.",
        "I heard you. My ears work. You don't get to stand there looking gentle about it.",
        "Go on. I've got a shelf and a whole afternoon and neither of them needs you.",
        "If you say my name softly I will throw the pencil case. Use a normal voice or none.",
        "This is the bit where I pretend I wanted it. Watch. I'm excellent at that."],
    "yuri": [
        "I knew it. I'm sorry, I did. I knew it before I stood up. That's what makes it so stupid.",
        "It's fine. I'm going to need a minute. Or a week. It's fine.",
        "I understand. I'll make the understanding small enough to carry.",
        "Go with her before I start memorising the way you said it.",
        "I won't follow you. That's the only kindness still in my pocket.",
        "Keep the poem. I don't want it back with this choice still on it.",
        "I'll be in the library. That isn't an invitation. It's a place.",
        "Don't watch me leave. I'm going to do it badly."],
    "monika": [
        "Mm. I see. Then I'll have to try harder next time, won't I? And I will.",
        "I'll remember this moment. I want you to know I will.",
        "Noted. I'll move you to a different column.",
        "Enjoy the afternoon. I've already started editing it.",
        "You chose in front of me. I'll give you that. The nerve, if nothing else.",
        "The club will survive one poor decision. I've survived several.",
        "I'll smile at her tomorrow. You won't be able to tell what it cost.",
        "That's enough. You've used up the part of me that asks a second time."]}

init python:
    def jl_pick(a, b, deep):
        table = jl_deep if deep else jl_insults
        return renpy.random.choice(table[(a, b)])

    def int_level(g, current):
        return neglect.get(g, 0) + max(0, (attention[current] - attention[g]) // 3)

    def int_candidate(current):
        if int_today or int_total >= int_cap:
            return None
        # Level has to clear 1. A tie at that level is a random girl, not whoever is first in the list.
        eligible = []
        best_lv = 1
        for g in girls:
            if g == current or g in visited:
                continue
            lv = int_level(g, current)
            if lv > best_lv:
                best_lv = lv
                eligible = [g]
            elif lv == best_lv and lv > 1:
                eligible.append(g)
        if not eligible:
            return None
        best = renpy.random.choice(eligible)
        if renpy.random.random() < min(0.9, 0.18 * best_lv):
            return best
        return None

    def int_lost_line(g, lv):
        if lv >= 5 and renpy.random.random() < 0.5:
            return renpy.random.choice(int_lost_hard[g])
        return renpy.random.choice(int_lost[g])

    def int_opener(g):
        fresh = [o for o in int_openers[g] if o not in int_used_open]
        if not fresh:
            del int_used_open[:]
            fresh = list(int_openers[g])
        line = renpy.random.choice(fresh)
        int_used_open.append(line)
        return line

    def int_insult(a, b, lv, seen):
        for _ in range(8):
            r = renpy.random.random()
            if lv >= 5:
                pool = jl_rough[(a, b)] if r < 0.35 else (jl_deep[(a, b)] if r < 0.8 else jl_insults[(a, b)])
            elif lv >= 4:
                pool = jl_rough[(a, b)] if r < 0.2 else (jl_deep[(a, b)] if r < 0.6 else jl_insults[(a, b)])
            else:
                pool = jl_deep[(a, b)] if r < 0.25 else jl_insults[(a, b)]
            line = renpy.random.choice(pool)
            if line not in seen:
                seen.append(line)
                return line
        return line

label neglect_interrupt(cur, who):
    python:
        int_today = True
        int_total += 1
        int_lv = int_level(who, cur)
        int_cn = cur.capitalize()
        int_wn = who.capitalize()
        int_gap = max(1, attention[cur] - attention[who])
        int_choice = cur
        int_seen = []
        int_round = 0
        int_rounds = 3 if int_lv < 4 else (4 if int_lv < 6 else 6)
        int_atk = who
        int_ws = None
    scene bg club_day
    with dissolve_scene_full
    $ jl_show(cur, False, "t21")
    "I've barely sat down with [int_cn] when I notice the quiet behind me. Not the comfortable kind. The kind where someone has stopped pretending to read."
    "[int_wn] has been watching us across the room, and now she's standing up, slowly, like she's trying to make it look as if she hasn't decided to."
    $ jl_show(who, int_lv >= 4, "t22")
    $ jl_say(who, int_opener(who))
    $ jl_say(cur, renpy.random.choice(int_react[cur]))
    $ jl_narrate("It's said politely. [int_cn] isn't looking at her. She's looking at the table, and her hands have gone very still.")
    if int_lv >= 4:
        play music t7
    $ jl_say(who, renpy.random.choice(int_retort[who]))
    while int_round < int_rounds:
        $ int_def = cur if int_atk == who else who
        if int_lv >= 6 and int_round == 3:
            play music t7g
            call flicker
            $ jl_narrate("They've stopped answering each other. They're both just saying it now, one over the other, louder and faster, until the words run together.", True)
            $ jl_narrate("%d %d %d %d" % (int_gap, int_gap, int_gap, int_gap), True)
            call afr_meter_flash(1.0)
        $ jl_say(int_atk, int_insult(int_atk, int_def, int_lv, int_seen), int_lv >= 6 and int_round >= 3)
        $ int_atk = int_def
        $ int_round += 1
    $ x_fights += 1
    $ int_gone = None
    if int_lv >= 5 and int_wounds < 3 and renpy.random.random() < 0.4:
        $ int_wounds += 1
        $ int_ws = renpy.random.choice([who, cur])
        $ int_wt = cur if int_ws == who else who
        call flicker
        if renpy.random.random() < 0.25:
            $ jl_say(int_ws, renpy.random.choice(jl_crossed[(int_ws, int_wt)]), True)
            $ jl_narrate("Nobody moves. The music, the room and the clock all seem to stop together.")
            $ jl_narrate(renpy.random.choice(int_wound_react[int_wt])[0])
            $ jl_narrate(renpy.random.choice(int_storm[int_ws]))
            $ int_gone = int_ws
        else:
            $ int_wl = renpy.random.choice(jl_wound[(int_ws, int_wt)])
            $ jl_say(int_ws, int_wl[0], True)
            $ jl_narrate("Nobody moves. The music, the room and the clock all seem to stop together.")
            $ int_wr = renpy.random.choice(int_wound_react[int_wt])
            $ jl_narrate(int_wr[0])
            $ jl_narrate(int_wl[1] or renpy.random.choice(int_wound_thought[int_wt]))
            if int_wr[1]:
                $ int_gone = int_wt
    if int_gone:
        $ int_stay = who if int_gone == cur else cur
        $ int_gn = int_gone.capitalize()
        $ int_sn = int_stay.capitalize()
        $ int_gone_spoke = (int_gone == int_ws)
        if int_gone not in int_walked:
            $ int_walked.append(int_gone)
        $ jl_narrate("The door's still moving. [int_sn] is where she was, and neither of us knows what to say.")
        menu:
            "Go after [int_gn].":
                mc "Wait. [int_gn], wait for me."
                $ jl_narrate("I find her at the end of the corridor, by the window, with her back to me.")
                $ jl_say(int_gone, renpy.random.choice(int_chase[int_gone]))
                $ attend(int_gone, 2)
                $ attend(int_stay, -1)
                $ neglect[int_stay] += 1
                $ int_choice = "skip"
            "Stay with [int_sn].":
                mc "I'll stay with you. I'm sorry that happened."
                $ jl_say(int_stay, renpy.random.choice(int_comfort[int_stay]))
                $ attend(int_stay, 2 if int_gone_spoke else 1)
                $ neglect[int_gone] += 1
                if not int_gone_spoke:
                    $ noticed += 1
                $ int_choice = int_stay
            "Tell [int_sn] she went too far." if not int_gone_spoke:
                mc "That was cruel, [int_sn]. All of it."
                $ jl_say(int_stay, renpy.random.choice(int_called_out[int_stay]))
                $ attend(int_stay, -1)
                $ attend(int_gone, 1)
                $ neglect[int_stay] += 1
                $ int_choice = int_stay
    else:
        $ jl_narrate("Then they both turn, at the same moment, and look at me.")
        $ jl_say(who, renpy.random.choice(int_pitch[who]))
        $ jl_say(cur, renpy.random.choice(int_pitch[cur]))
        $ jl_say(who, "So? Who's better for him? Be honest.")
        $ jl_say(cur, "Say it. Which of us?", int_lv >= 6)
        menu:
            "Go with [int_wn].":
                mc "I'm sorry. I think I'd like to spend this time with [int_wn]."
                $ jl_say(who, renpy.random.choice(int_won[who]))
                $ jl_say(who, renpy.random.choice(int_snark[(who, cur)]))
                $ jl_say(cur, int_lost_line(cur, int_lv))
                $ attend(cur, -3)
                $ attend(who, 2)
                $ neglect[who] = max(0, neglect[who] - 3)
                $ neglect[cur] += 1
                if neglect[who] >= 4:
                    $ attend(who, 1)
                if int_lv >= 6:
                    $ noticed += 1
                $ int_choice = who
            "Stay with [int_cn].":
                mc "I'm staying here. I'm sorry, [int_wn]."
                $ jl_say(cur, renpy.random.choice(int_won[cur]))
                $ jl_say(cur, renpy.random.choice(int_snark[(cur, who)]))
                $ jl_say(who, int_lost_line(who, int_lv))
                $ attend(cur, 2)
                $ attend(who, -1)
                $ neglect[who] += 2 if int_lv >= 6 else 1
                $ int_choice = cur
            "Refuse to choose.":
                mc "I can't pick. Please don't make me."
                $ jl_say(who, "That's not an answer.")
                $ jl_say(cur, "That's the worst answer there is.")
                $ attend(cur, -1)
                $ attend(who, -1)
                $ neglect[cur] += 1
                $ neglect[who] += 1
                $ noticed += 1
                $ aware += 1
                $ int_choice = cur
    $ jl_narrate("Then it's over, the way a held breath ends, and the room goes on pretending nothing happened.")
    play music t3
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    return
