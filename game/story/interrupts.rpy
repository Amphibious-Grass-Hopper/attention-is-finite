# Neglect interruptions: the more a girl has been neglected, the more she cuts in when the MC is
# talking to someone else, and the two of them turn on each other. Called from club_hub.
#
# Music: this file only NAMES DDLC's own tracks (audio.t7 = the argument theme, audio.t7g = its
# distorted version, defined by the template). No audio is stored in this repo. The tracks come
# from the player's own copy of DDLC (audio.rpa).
#
# Insults stay on character flaws and how each girl comes across. They never use a girl's family,
# her illness or her self-harm as a weapon.

default int_total = 0
default int_today = False
default int_choice = None
default int_wounds = 0
default int_used_open = []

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

# Rough lines: name-calling and profanity. Used sparingly, at higher intensity only.
define jl_rough = {
    ("natsuki", "sayori"): [
        "God, you're such a doormat. Say one thing you actually want, for once.",
        "Shut up. You're fake as hell and you know it.",
        "You're a clingy little leech, Sayori, and it's disgusting."],
    ("natsuki", "yuri"): [
        "You're such a bitch, you know that? How do you expect [player] to enjoy talking to you when you just sit there and judge?",
        "Freak. Take your creepy little stare somewhere else.",
        "Don't give me that wounded look, you pretentious freak."],
    ("natsuki", "monika"): [
        "You're a smug, controlling bitch, and everybody's too scared to say it.",
        "Go to hell, Monika.",
        "Nobody asked you, you perfect little fake."],
    ("sayori", "natsuki"): [
        "You're a nasty little brat, Natsuki, and I'm sick of pretending you're not.",
        "God, shut up. You're so fucking loud.",
        "Nobody likes you when you're like this, you bitter little thing."],
    ("sayori", "yuri"): [
        "You're a creepy, selfish snob, Yuri.",
        "Stop acting like you're the only one who feels things, you self-obsessed freak.",
        "You're such a fake. All that quiet is just you wanting attention."],
    ("sayori", "monika"): [
        "You're a cold, controlling liar.",
        "I hate you. I hate you so much, and you don't even care.",
        "You manipulative bitch."],
    ("yuri", "natsuki"): [
        "You're a spoiled, screaming brat, Natsuki.",
        "Shut up. Just shut up. You're pathetic.",
        "Go back to your stupid cartoons and stay out of this, you little bitch."],
    ("yuri", "sayori"): [
        "You're a leech, Sayori. A smiling, needy leech.",
        "God, stop crying at everyone. Nobody asked for your tears.",
        "You're such a fucking hypocrite."],
    ("yuri", "monika"): [
        "You manipulative bitch. I know exactly what you're doing.",
        "You're a liar, and you do it so well it's sickening.",
        "Get away from him. Get away, you cold, hollow thing."],
    ("monika", "natsuki"): [
        "You're a bratty little child, and I'm done being nice about it.",
        "Shut up, Natsuki. Nobody wants to hear it.",
        "You're a pathetic, shouting little nuisance."],
    ("monika", "sayori"): [
        "You're a clingy, useless pest.",
        "Stop clinging. It's embarrassing.",
        "You're exhausting, and you don't even know it."],
    ("monika", "yuri"): [
        "You're a creepy, obsessive freak, Yuri.",
        "Stay away from him, you pathetic little shadow.",
        "God, you're such a coward."]}

# Wounds: rare, cruel lines that go for a girl's backstory. At most 3 per playthrough, each
# followed by the target visibly breaking and the MC refusing to believe it. Each is (line, MC thought).
define jl_wound = {
    ("natsuki", "yuri"): ("All you ever do is cut yourself when things get too intense, and then you wonder why nobody can stand being near you.",
        "It isn't for attention. I've watched her hide it for months, in long sleeves and careful hands. Natsuki knows that. That's what makes it a knife."),
    ("monika", "yuri"): ("You cut yourself because you're too scared to say what you want out loud. I've seen the sleeves, Yuri. We all have.",
        "It isn't cowardice. It's the loudest thing she's never said, and Monika has always known how to find the quiet parts of people."),
    ("natsuki", "sayori"): ("Everything's about you being fragile. Do you even hear yourself?",
        "I want to say it isn't true. But the worst cruel things are always built out of something real."),
    ("natsuki", "monika"): ("Your parents can't even stand being in a room with you, and you wonder why.",
        "Her parents bought her a piano so they wouldn't have to sit in the same room. Natsuki doesn't know that. She's guessed it, and she's right."),
    ("sayori", "natsuki"): ("You bake for people because nobody at home ever stayed to eat anything you made.",
        "Sayori doesn't know about the house with the green door. She's guessed. Her guess is worse than anything I could have told her."),
    ("sayori", "yuri"): ("Everyone's so careful with you. Ever wonder if they're just scared you'll fall apart?",
        "That's the thing Yuri is most afraid of. Sayori has no idea how well she's aimed."),
    ("sayori", "monika"): ("Your mum and dad bought you a piano because it's cheaper than a daughter.",
        "Sayori has never said anything this cruel in her life. I don't think she's even sure she said it."),
    ("yuri", "natsuki"): ("You bake so you don't have to be at home. We all know. It isn't charming.",
        "She says it quietly, and that's what makes it worse. Quiet, in Yuri, is always carefully chosen."),
    ("yuri", "sayori"): ("You were born abandoned, so you cling to everyone. It isn't love, it's reflex.",
        "Sayori's father left before she could speak. I never told Yuri. I never told anyone but her."),
    ("yuri", "monika"): ("Your parents never held you, so you hold everyone else too tight. We all feel it.",
        "I think that's the truest thing anyone's said all afternoon, and I think that's why it hurts so much."),
    ("monika", "natsuki"): ("Your mother left, and you've spent every year since making sure nobody gets close enough to do it again. It's working perfectly.",
        "It's perfectly aimed, and it's exactly what Natsuki trusted me with, on a canal path, in the dusk."),
    ("monika", "sayori"): ("Your father left before you could say a word, and you've been smiling at the door ever since, hoping someone comes back.",
        "Sayori's smile doesn't move. That's how I know it's gone in all the way.")}

define int_wound_react = {
    "yuri": "Yuri doesn't answer. Her hand goes to her sleeve and stays there, gripping it, and her breath has gone shallow and careful.",
    "natsuki": "Natsuki's mouth opens and closes. For a second, in the white of her face, she looks about eight years old. Then the scowl slams back down, too fast, like a door.",
    "sayori": "Sayori laughs, one bright little note, and it's the worst sound I've heard in this room. Her eyes are very wet and her smile hasn't moved.",
    "monika": "Monika's smile doesn't move at all. That's how I know. A real smile would have flinched."}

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

# Harder losses, used after the nastier fights (intensity 5 and up).
define int_lost_hard = {
    "sayori": [
        "Of course. Of course you did. I knew it, I did. I'm just so tired of knowing.",
        "Don't worry about me. Nobody ever has to. That's the thing about me."],
    "natsuki": [
        "You're such an idiot. You know that? An idiot. Don't talk to me.",
        "Forget it. Forget the poem, forget everything. I'm done."],
    "yuri": [
        "I knew it. I'm sorry, I did. I knew it before I stood up. That's what makes it so stupid.",
        "It's fine. I'm going to need a minute. Or a week. It's fine."],
    "monika": [
        "Mm. I see. Then I'll have to try harder next time, won't I? And I will.",
        "I'll remember this moment. I want you to know I will."]}

init python:
    def jl_pick(a, b, deep):
        table = jl_deep if deep else jl_insults
        return renpy.random.choice(table[(a, b)])

    def int_level(g, current):
        return neglect.get(g, 0) + max(0, (attention[current] - attention[g]) // 3)

    def int_candidate(current):
        if int_today or int_total >= 6:
            return None
        best, best_lv = None, 1
        for g in girls:
            if g == current or g in visited:
                continue
            lv = int_level(g, current)
            if lv > best_lv:
                best, best_lv = g, lv
        if best is None:
            return None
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
    if int_lv >= 5 and int_wounds < 3 and renpy.random.random() < 0.4:
        $ int_wounds += 1
        $ int_ws = renpy.random.choice([who, cur])
        $ int_wt = cur if int_ws == who else who
        call flicker
        $ jl_say(int_ws, jl_wound[(int_ws, int_wt)][0], True)
        $ jl_narrate("Nobody moves. The music, the room and the clock all seem to stop together.")
        $ jl_narrate(int_wound_react[int_wt])
        $ jl_narrate(jl_wound[(int_ws, int_wt)][1])
    $ jl_narrate("Then they both turn, at the same moment, and look at me.")
    $ jl_say(who, renpy.random.choice(int_pitch[who]))
    $ jl_say(cur, renpy.random.choice(int_pitch[cur]))
    $ jl_say(who, "So? Who's better for him? Be honest.")
    $ jl_say(cur, "Say it. Which of us?", int_lv >= 6)
    menu:
        "Go with [int_wn].":
            mc "I'm sorry. I think I'd like to spend this time with [int_wn]."
            $ jl_say(who, renpy.random.choice(int_won[who]))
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
