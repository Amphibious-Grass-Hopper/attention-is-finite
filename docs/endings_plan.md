# Affection Is Finite: complete ending plan (draft 2, for review)

Status: PLAN ONLY. Nothing here is built yet except the endings marked EXISTS. Agree or tweak it and I build it one route at a time.
Written Dec 26. Every number in this file is a placeholder to tune after you playtest.

## 1. Decisions already made (from you)

1. A hidden ending may require having seen another ending first. Accepted.
2. "Close the game" really quits the program, and it can only be taken once every other ending has been reached.
3. The true ending needs one meta ending from each of the four girls (four playthroughs).
4. The main menu gets an Endings gallery. Every ending has a title in it, except the 8 hidden endings and the Close-the-game ending, which show as ???. Every other ending has a very ambiguous hint under its title.
5. Yuri's two existing dark endings are enough.
6. (Mine) The four gentle hidden endings are reachable in a first playthrough by deliberate play. The four dark hidden endings need you to have seen that girl's main dark ending first.
7. The "Close the game" option is shown greyed out in the last question from the start, so players know it exists. It only becomes selectable once every other ending has been seen. Its gallery entry stays ???.
8. (Mine) The two renamed endings keep their new names: Natsuki's "Exactly Enough Room" and Monika's "Tick The Box". They are ambiguous enough not to spoil what happens.
9. (Mine) "Ledger Closed" plays automatically at the end of the playthrough where it first unlocks, and can be replayed afterwards from a "Final Day" button in the gallery.
10. (Grok review, accepted) Natsuki's metas: One Shelf is Steady, Labelled is Crossed, Both Keys is Quiet.
11. (Grok review, accepted) The meta checks run in this order: Crossed, then Quiet, then Steady. Before, Steady was tested first, so Quiet could never happen.
12. (Grok review, accepted) "Only her" gets a real good path on all four routes, and the +2 to `control` is applied only when the result is a dark ending.
13. (Grok review, accepted) The gentle hidden endings test "you heard at least one of her poems" instead of a count of 6, plus her keepsake.
14. (Grok review, accepted) Monika's Attempt Forty-Two uses `neglect["monika"]` of 4 or more. The rival clause is dropped.
15. (Grok review, accepted) Dark 2 on answer A only happens when `control` is under 6, because Dark 1 is tested first. The "Get it" lines for Everything I Know, The Locked Pantry and Attempt Forty-Two say so.
16. (Grok review, accepted) Yuri's hidden endings are tested before her darks: The Margin before Together In The Dark, The Seam before Isolation.
17. (Grok review, accepted) The gentle hidden endings use the same promise test as Good 2: at least one promise to her kept and none broken. The poem and the keepsake are the deliberate part. Two kept promises to one girl is not something a player can aim at.
18. (Grok review, accepted) The meta scenes are no longer menus. They must not play an old menu line as if the player had picked it.

## 2. The count

Per girl, 9 endings: 2 good, 2 dark, 3 meta, 2 hidden. Four girls: 36.
Game-wide: Collapse (two outcomes, so two entries), Half and Half (mixed), No Club Left, Ledger Closed (true), You Left (close the game). That is 6 entries.
Total: 42 endings. Of the 36 route endings, 21 exist and 15 are new. Of the 6 game-wide entries, 3 exist (Collapse x2, Half and Half) and 3 are new. So 18 new endings to write in all, plus re-wiring the 12 meta endings.

## 3. How an ending is chosen

The last question in chapter 11 stays as it is. Its three answers set the family:
- A. Share ("stay with her but keep room for the others").
- B. Only her ("give her the whole club").
- C. Answer as yourself (needs `aware` of 6 or more, as now).

Hidden stats then pick the version. State used (all tracked now unless marked NEW):
- `control`, `aware`, `noticed`, `ignored`
- `neglect[g]`, `attention[g]`, `left_girls`, `switches` (whether you changed girl)
- promises (`afr_promise_state(girl)`: kept, broken, mixed, none), `keepsakes`, `gp_seen` (girl poems heard)
- `x_cold`, `x_rival_pick` (values: went, refused, asked; never a girl's name), and the route variables (gate, counsellor, ticket, piano, parcel and so on)
- NEW `persistent.afr_endings`: every ending id ever seen, which the gallery, the hidden endings, the true ending and Close-the-game all use
- NEW `x_fights`: how many nasty arguments you let play out

"Cold" below means `neglect` of 4 or more.

Important change to answer B ("only her"). Today on Sayori, Natsuki and Yuri, B adds 2 to `control` and then always calls the bad ending, so the number never decides anything. On Monika, "you're in charge" adds nothing and also always calls the bad ending. New rule, all four routes: B has a real good path (GOOD 2) and a real dark path. The +2 is added only when the result is a dark ending. Where a check below says `control` of 8 or more for answer B, it means `control` plus 2, so `control` of 6 or more before the answer.

Ranges I measured in 12 random playthroughs (a human will differ): `control` 0 to 6, `aware` 5 to 15, `noticed` 15 to 30, promises kept 0 to 2, broken 0 to 1, `neglect` 0 to 3, girls left 0 or 1. Thresholds are placeholders until you play.

### Order of checks (first match wins; same for every girl unless her entry says otherwise)

Answer A (share):
1. HIDDEN gentle, if its conditions hold.
2. DARK 1, if `control` is 6 or more (the existing rule).
3. DARK 2, if two or more other girls are cold, or two or more girls have left.
4. GOOD 1.

Answer B (only her):
1. HIDDEN dark, if its conditions hold (including having seen her DARK 1).
2. GOOD 2, if you earned it: at least one promise to her kept and none broken, `control` under 5, no cold girl.
3. DARK 2, if `noticed` is 25 or more; otherwise DARK 1.

Answer C (as yourself), same three rules for every girl, checked in this order:
1. META Crossed: you changed girl at least once, so you came to her from someone else.
2. Otherwise META Quiet: `aware` is 12 or more or `noticed` is 25 or more.
3. Otherwise META Steady: you never changed girl and the fourth wall is not thin.
(An earlier draft tested Steady first, which meant Quiet could never be reached.) The three meta endings are no longer a menu. The old lines the player used to pick are not played as if he had picked them: he answers as himself, and each scene is written so what he says fits why he got it. Natsuki's Labelled is the case to watch: he never asks her to "do it". She labels him because he already left once. Each meta ending keeps its existing text and gains one new opening paragraph that shows why you got it. Which existing meta ending is Steady, Crossed or Quiet is listed per girl.

Yuri's order differs, because her two dark endings already exist (so she has no separate Dark 2 rule) and her hidden endings must come before them:
- Answer A: THE MARGIN if its conditions hold; otherwise TOGETHER IN THE DARK if `control` is 6 or more (or her closed stance with `control` of 4 or more); otherwise TOGETHER, WITH A DOOR.
- Answer B: THE SEAM if its conditions hold (including having seen Together In The Dark); otherwise RETURN TICKET if she earned it; otherwise ISOLATION.
(Without this order a careful player with `control` of 6 could never reach The Margin, and The Seam could never come before Isolation.)

## 4. The Endings gallery

- New button on the main menu, "Endings", next to Load.
- Every entry shows its title, with these exceptions: the 8 hidden endings and "You Left" show as ??? and no hint.
- Seen endings are marked and show their real title (so a hidden ending reveals its name once you've reached it).
- Every other unseen ending shows its title plus a very ambiguous hint line (listed in section 5 and 6).
- Entries are grouped by girl, then game-wide. A counter shows "x of 42".
- Titles marked "renamed" are display names only; the file labels stay the same.

## 5. All 36 route endings

Format: Title (family). EXISTS or NEW. Gallery hint. How to get it. What happens.

### SAYORI (warm, tired, counts things, her mum Aiko is next door, the windows face across a gap)

1. **Fragile Good** (Good 1). EXISTS.
   Hint: "Some things hold if you don't squeeze them."
   Get it: answer A, `control` under 6, no hidden or dark 2 conditions.
   What happens: you say you'll share, and the others are in the picture. A Tuesday that may keep being Tuesday. Her rule: one worry each, out loud, then snacks. Her smile arrives a little late, and she knows.

2. **The Window Across** (Good 2). NEW.
   Hint: "Two lights, one gap."
   Get it: answer B, at least one promise to her kept and none broken, `control` under 5, nobody cold.
   What happens: you choose only her, and it is healthy. She tells her mum the thing she has been hiding. The two bedroom windows across the gap stay open at the same time. The others aren't gone, just not here today, and she says so on purpose ("not none, just not today"). Ends on the sound of two windows.

3. **Possessive Bad** (Dark 1). EXISTS.
   Hint: "Tidy is not the same as safe."
   Get it: answer A with `control` of 6 or more, or answer B and `noticed` under 25.
   What happens: she tidies the club. Natsuki's manga back in the cupboard, Yuri's cup upside down on the rack, Monika's marker capped. Each thing put away with a reason. She says she is so tired of counting. She asks you to walk home with her, once, and hears herself.

4. **Everything I Know** (Dark 2). NEW.
   Hint: "Someone was keeping count."
   Get it: answer A with `control` under 6 (Dark 1 is tested first) and two girls cold or left, or answer B with `noticed` of 25 or more.
   What happens: she has watched the whole time. Her messages arrive the second after you think of her. The window across the gap is lit at every hour. She reads you the meter: how many minutes you gave each girl, exactly. The gap between the houses narrows until your hallway opens into hers. Her mum smiles and the smile is wrong. The others have been "tidied": their chairs gone, their names gone from the register. Implied only, nothing shown.

5. **Meta: The Next One** (Meta, Steady). EXISTS.
   Hint: "Stay where you began."
   Get it: answer C, you never changed girl, and the fourth wall is not thin (`aware` under 12 and `noticed` under 25).
   What happens: you answer her as yourself and promise to come back. She writes NEXT on the board, the only date there.

6. **Meta: While You're Looking** (Meta, Crossed). EXISTS.
   Hint: "It matters that you went away."
   Get it: answer C and you changed girl at least once.
   What happens: you can't promise that you'll come back. She thanks you for not making one up and has today properly while you're looking. New opening: she knows you went and came to her.

7. **Meta: A Quiet Morning** (Meta, Quiet). EXISTS.
   Hint: "The screen is thinner than it looks."
   Get it: answer C, you never changed girl, and `aware` of 12 or more or `noticed` of 25 or more.
   What happens: you ask what she'd want if you weren't watching. She thinks until the screen dims: "a morning I didn't have to be good at". She asks you to close the game gently.

8. **An Ordinary Morning** (Hidden, gentle). NEW.
   Gallery: ??? (title and hint hidden).
   Get it: answer A, at least one promise to her kept and none broken, her keepsake, you heard at least one of her poems, `left_girls` empty, nobody cold.
   What happens: nothing goes wrong. A Tuesday in colour. Aiko at the door, a walk, biscuits, all four girls in the room in ordinary ways. She doesn't count anything. One thing the game never explained is allowed to stay unexplained.

9. **Nobody Left To Be Jealous Of** (Hidden, dark). NEW.
   Gallery: ???.
   Get it: answer B, `control` of 8 or more (after the +2), two or more girls left, and you have seen Possessive Bad.
   What happens: the club has only two chairs. Natsuki, Yuri and Monika are not hurt on the page: they were never here. Nobody remembers them, and the club's shelves hold only her handwriting. She is so happy. You alone notice a spare teacup and a folded cupcake wrapper in your pocket and can't say whose. HARDER-VERSION SLOT for you (section 8).

### NATSUKI (guarded, sharp, soft underneath, the kitchen at 6am, a calm and frightening father, her mum left when she was eight)

10. **Uneasy Domestic** (Good 1). EXISTS.
    Hint: "A spare, in case of somebody."
    Get it: answer A, `control` under 6, and not (her "keep" stance with `control` of 4 or more).
    What happens: you walk because you chose to, not because you were put there. She carries the tin of cupcakes with both arms and lets you walk on the outside. "Text when you get home. Or don't. No, do."

11. **Six O'Clock Light** (Good 2). NEW.
    Hint: "The safest room is a kitchen."
    Get it: answer B, at least one promise to her kept and none broken, `control` under 5, nobody cold, you went to the gate with her.
    What happens: she gives you a key to the kitchen, the one safe room. A counsellor appointment she asked for herself, and you wait outside. Her mum's old magazines are donated, not thrown away. Her first uncomplicated "thanks", and she tries to take it back.

12. **Exactly Enough Room** (Dark 1; renamed from "Control"). EXISTS.
    Hint: "Everything labelled, nothing lost."
    Get it: answer A with `control` of 6 or more (or "keep" stance with 4 or more), or answer B and `noticed` under 25.
    What happens: the others aren't thrown out, just not in the room. Their things are, labelled: Sayori's sweets, Yuri's bookmark, Monika's marker. She wants you to say she won. You sit in the left-hand chair she pointed at and neither of you peels your name off the label.

13. **The Locked Pantry** (Dark 2). NEW.
    Hint: "Safe is a door that stays shut."
    Get it: answer A with `control` under 6 (Dark 1 is tested first) and two girls cold or left, or answer B with `noticed` of 25 or more; and her father has appeared in the route.
    What happens: she decides the only safe place is the kitchen and that you belong in it. Warm at first (food, a quilt, "stay"), then the doors stay shut. She isn't cruel: she reproduces the only safety she was ever given. Her father's voice is heard once at the door, and she answers it as the adult. Confinement only, nothing violent from her.

14. **Meta: One Shelf** (Meta, Steady). EXISTS.
    Hint: "Some things aren't hers to keep."
    Get it: answer C, you never changed girl, and the fourth wall is not thin (`aware` under 12 and `noticed` under 25).
    What happens: you tell her your other games aren't hers to lock. She's never been told no by someone who stayed. She keeps one shelf and keeps it nice.

15. **Meta: Labelled** (Meta, Crossed). EXISTS.
    Hint: "The glass has a name on it."
    Get it: answer C and you changed girl at least once.
    What happens: you answer her as yourself. You never ask her to do anything. She labels you anyway, because you already left once and she is not going to let it happen again. The quit button greys out one letter at a time, and the last line is "I labelled you." He doesn't ask for it.

16. **Meta: Both Keys** (Meta, Quiet). EXISTS.
    Hint: "Two hands on one lock."
    Get it: answer C, you never changed girl, and `aware` of 12 or more or `noticed` of 25 or more.
    What happens: you offer to decide it together. "Together means you get to move things." She promises to complain so much. New opening: the player who noticed the other shelves is the one who holds the lock with her.

17. **Four Plates** (Hidden, gentle). NEW.
    Gallery: ???.
    Get it: answer A, at least one promise to her kept and none broken, her keepsake, you heard at least one of her poems, nobody cold, `left_girls` empty (all four are at the meal), you picked up the counsellor thread (`n11_counsellor`).
    What happens: she cooks a meal for all four at the club and doesn't hide it. Her poem is read aloud, not kept in the cupboard. A short phone call with her mum is a real, unresolved scene, not a fix.

18. **The Quiet House** (Hidden, dark). NEW.
    Gallery: ???.
    Get it: answer B, `control` of 8 or more, two or more girls left, and you have seen Exactly Enough Room.
    What happens: her house is silent when you arrive. Her father isn't there and nobody explains it. Everything is tidy and she says "it's fine now". The only danger in her life has been removed and who removed it is never said. She doesn't look at you for a long time. HARDER-VERSION SLOT for you.

### YURI (shy, intense about books, the library, "the cut", her mum Haruka, the ticket, Daichi, Emi next door)

19. **Together, With A Door** (Good 1). EXISTS.
    Hint: "Leave the way out in view."
    Get it: answer A, `control` under 6, and not her closed stance with `control` of 4 or more.
    What happens: "Beside you, and we both know where the door is." She lends you the book again. The last page is left blank for whatever you say when you're not certain.

20. **Return Ticket** (Good 2). NEW.
    Hint: "A platform, a time, a train."
    Get it: answer B, at least one promise to her kept and none broken, `control` under 5, nobody cold, you took her mother's ticket scene.
    What happens: the Tuesday 6:50 train. She travels alone for the first time and you wait at the other end. Emi from next door waves. Her mum is on the platform. The "cut" is described as still there and survivable. She asks you to read the margin note out loud.

21. **Together In The Dark** (Dark 1). EXISTS.
    Hint: "Comfortable is how you stay."
    Get it: answer A with `control` of 6 or more, or her closed stance with `control` of 4 or more.
    What happens: she stops mentioning the festival. She doesn't lock anything. "Are you comfortable?" is the question she is afraid you'll answer yes to. The tea never goes cold, because a cold cup would mean time had moved.

22. **Isolation** (Dark 2). EXISTS.
    Hint: "A box with names crossed out."
    Get it: answer B, not earned.
    What happens: the shoebox of tickets, and three names crossed out in her small hand. "I didn't want them hurt. I wanted them somewhere they couldn't stand between us." She sits with her back to the festival and the box on her knees. Not one cruel afternoon, a lot of afternoons where only-you was the easier kindness.

23. **Meta: Held Open** (Meta, Steady). EXISTS.
    Hint: "Some wounds are a doorway."
    Get it: answer C, you never changed girl, and the fourth wall is not thin (`aware` under 12 and `noticed` under 25).
    What happens: you accept the cut as it is. Neither of you calls it healing. "Come back when you like. It will be open."

24. **Meta: Five Cups** (Meta, Crossed). EXISTS.
    Hint: "A table with room for everyone."
    Get it: answer C and you changed girl at least once.
    What happens: you only accept if the others stay in her life. She says you bargain for them even now, then: "Tea on Tuesdays. I'll count five cups."

25. **Meta: Turned Toward The Room** (Meta, Quiet). EXISTS.
    Hint: "Honesty can face away."
    Get it: answer C, you never changed girl, and `aware` of 12 or more or `noticed` of 25 or more.
    What happens: "I can't be that for you." She thanks you for saying it to her face and turns her chair back to the room.

26. **The Margin** (Hidden, gentle). NEW.
    Gallery: ???.
    Get it: answer A, at least one promise to her kept and none broken, her keepsake, you heard at least one of her poems, nobody cold, Daichi resolved well.
    What happens: the library at dawn, green lamp, all four girls. She writes her own note in a book for the next reader. She asks "what do you think?" and means it as an invitation, not a test.

27. **The Seam** (Hidden, dark). NEW.
    Gallery: ???.
    Get it: answer B, `noticed` of 25 or more, `aware` of 10 or more, and you have seen Together In The Dark.
    What happens: the cut opens. The library's walls peel back to bare pages, the other girls become printed text in the margins, and she speaks to the player: "you're the only other reader." She asks you to stay in the book with her. The last line depends on whether you ever changed girl. No violence; the fourth wall as a wound that cannot close.

### MONIKA (polished, warm, remembers the resets, attempt forty-one, the piano stops at bar sixty-one, absent rich parents)

28. **Attempted Healthy** (Good 1). EXISTS.
    Hint: "Partners, with a veto."
    Get it: answer A, `control` under 6.
    What happens: "Partners. Which means I get a veto." "On the president." "On the eraser."

29. **Bar Sixty-One** (Good 2). NEW.
    Hint: "Play the part you always skip."
    Get it: answer B, at least one promise to her kept and none broken, `control` under 5, nobody cold, you took her side at the piano and parcel scenes.
    What happens: she plays the whole piece, past bar sixty-one, for the first time and gets it wrong in front of you on purpose. She stops being president for an hour. She asks you to close the notebook of attempts. Her mother's phone call is short and ordinary.

30. **Tick The Box** (Dark 1; renamed from "Control"). EXISTS.
    Hint: "Every day gets a tick."
    Get it: answer A with `control` of 6 or more, or answer B and `noticed` under 25.
    What happens: she rules a line through three names with a ruler, slowly, so it's straight. She'll write them a note that sounds like her. "How was your day?" is the same question as yesterday, and she ticks the box beside it.

31. **Attempt Forty-Two** (Dark 2). NEW.
    Hint: "Today, but with one line changed."
    Get it: answer A with `control` under 6 (Dark 1 is tested first) and two girls cold or left, or answer B with `noticed` of 25 or more; and in both cases `aware` of 10 or more and `neglect["monika"]` of 4 or more.
    What happens: she resets quietly, and you notice only because the date skips. Each reset is more careful: small edits so you stay and no one else gets a turn. She apologises sincerely every time and does it again. It ends on the same afternoon you began on, with one line changed. Control disguised as kindness.

32. **Meta: Partnership** (Meta, Steady). EXISTS.
    Hint: "Small enough to keep."
    Get it: answer C, you never changed girl, and the fourth wall is not thin (`aware` under 12 and `noticed` under 25).
    What happens: you want it to last. She says to build it small enough to keep and not pretend you're always here.

33. **Meta: Honest Minutes** (Meta, Crossed). EXISTS.
    Hint: "Unfinished on purpose."
    Get it: answer C and you changed girl at least once.
    What happens: you want the truth. She doesn't know if she loves you or loves being the one you can't look away from, and asks you to let that be unfinished. New opening: she knows you came to her from someone else.

34. **Meta: Adjourned** (Meta, Quiet). EXISTS.
    Hint: "Someone holds the door."
    Get it: answer C, you never changed girl, and `aware` of 12 or more or `noticed` of 25 or more.
    What happens: you want to be able to leave. She opens the door herself and holds it. "Meeting adjourned. Thank you for coming."

35. **A Vote Of Thanks** (Hidden, gentle). NEW.
    Gallery: ???.
    Get it: answer A, at least one promise to her kept and none broken, her keepsake, you heard at least one of her poems, nobody cold.
    What happens: she hands the presidency to someone else in front of everyone, with a vote. The meter is shown on screen one last time and she lets it close. The club carries on without a rule-maker.

36. **The Last Reset** (Hidden, dark). NEW.
    Gallery: ???.
    Get it: answer B, `control` of 8 or more, `aware` of 12 or more, and you have seen Tick The Box.
    What happens: she stops trying to be fair. The other three are replaced, one by one, with copies that agree with her. The room is perfect and everyone smiles in unison. You can see it is wrong and she can see you can. Nobody is hurt on the page. HARDER-VERSION SLOT for you.

## 6. The 6 game-wide endings

37. **Collapse: Named Again**. EXISTS.
    Hint: "Say each name as if it mattered."
    Get it: `ignored` reaches `collapse_threshold` (10) and you choose "Say their names, one by one."
    What happens: festival morning, all four speak the same sentence and look through you. You say their names. Monika takes the longest to come apart from the others and is crying when she does.

38. **Collapse: One Girl**. EXISTS.
    Hint: "Be the favourite of all of them."
    Get it: same collapse, and you choose "Keep not noticing."
    What happens: you ask what's for snacks. Something with all their voices tells you it's lovely that you asked: "We are all your favourite now."

39. **Half and Half** (mixed). EXISTS.
    Hint: "Five chairs, no one to pull one out."
    Get it: you changed girl at least twice and two or more girls have affection of 10 or more.
    What happens: everyone is kind about it. You say you don't know how to choose and the girls leave one at a time. Monika mouths the date twice. You sit among five chairs with nobody to pull one out for.

40. **No Club Left** (girls turn on each other). NEW.
    Hint: "Everything they said, said at once."
    Get it: `x_fights` of 3 or more (arguments played out in full) and two or more girls cold at the start of Act 3. It replaces the route's Act 3 festival, like Collapse.
    What happens: the festival morning is a stage and everyone is on it. The girls stop talking to you and talk to each other, using the real insults and wounds from the interruptions, all of them said again at once. One walks out for good (the loudest one). You are alone in a half-decorated room. HARDER-VERSION SLOT for you (how the fight ends).

41. **Ledger Closed** (true ending). NEW.
    Hint: "Four mornings, one table."
    Get it: `persistent.afr_endings` holds a meta ending from each of the four girls. It plays automatically at the end of the playthrough where that becomes true, and afterwards from a "Final Day" button in the gallery.
    What happens: Monika addresses the player. All four girls are in the room, outside their routes. The meter appears as a real screen with real totals from every playthrough. The girls decide together what to do with the player's attention: stop counting. The last choice is whether to leave the club door open for the next player. No glitch, no horror; the clean ending the game has been working toward.

42. **You Left** (Close the game). NEW.
    Gallery: ???.
    Get it: the option "Close the game" is shown greyed out in the last question, in any route, from the start. It becomes selectable only once every other ending (the 41 above) has been seen. Choosing it ends the session and quits the program.
    What happens: the girls react to being left mid-sentence; who speaks first depends on who you were with, and the most neglected one says what she thinks. On next launch, before the main menu, the interrupted scene plays and one girl says "you came back". It happens once per save.

## 7. What needs building besides the prose

- `endings.rpy`: the selector (one function that returns an ending id from the state), the +2 `control` fix, `persistent.afr_endings` and `afr_end` recording each id.
- `x_fights` counter in the interruption system.
- The Endings gallery screen, its button on the main menu, and the hint table.
- The "Final Day" button, and the "Close the game" unlock check and quit.
- Re-gating the 12 meta endings (little new prose: one new paragraph each).

## 8. Content limits and your slots

I write everything above at full length and won't shorten the emotional parts. Dark endings are psychological horror, with violence implied and off the page. I won't write suicide, self-harm (including as a shock beat) or sexual content, and all characters are 18 or over.

You said you will write the harsher versions. The marked slots are: Sayori 9 (Nobody Left To Be Jealous Of), Natsuki 18 (The Quiet House), Monika 36 (The Last Reset) and No Club Left. Each slot is a labelled place in the code with a short bridge, so your version drops in without touching the rest.

## 9. Build order

1. Shared machinery and the gallery.
2. Sayori's 4 new endings and her re-gated metas.
3. Natsuki, then Yuri, then Monika, the same way.
4. The three game-wide endings.
After each step: syntax check, lint, a test that forces every ending on that route, a zip marked NEEDS PUSHING and a short non-spoiler summary. About 5,000 to 6,000 new words per route.

## 10. Questions that remain

None. The meta mappings are settled:
- Sayori: The Next One is Steady, While You're Looking is Crossed, A Quiet Morning is Quiet.
- Natsuki: One Shelf is Steady, Labelled is Crossed, Both Keys is Quiet.
- Yuri: Held Open is Steady, Five Cups is Crossed, Turned Toward The Room is Quiet.
- Monika: Partnership is Steady, Honest Minutes is Crossed, Adjourned is Quiet.
Checked in the order Crossed, Quiet, Steady.
