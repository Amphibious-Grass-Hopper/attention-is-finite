# Extra cast and sprite tiers

Tag = the name used in scripts and sprite file names (for example `sayori_mum_home_smile.png`).
Sprites sit alongside the template's and load automatically from `game/mod_assets/sprites/`.

## Tiers (how many sprites each character gets)
| Tier | Meaning | Expressions | Poses |
|---|---|---|---|
| Main | Central to the story, frequent, real development | 8 | 6 |
| Recurring | Several scenes, meaningful interactions | 6 | 3 |
| Minor | Small speaking role, a handful of scenes | 4 | 2 |
| Background | Makes the world feel populated | 2 | 1 |

Suggested expression names, so every set is easy to wire in:
- Background (2): neutral, happy
- Minor (4): neutral, happy, surprised, serious
- Recurring (6): neutral, happy, laughing, surprised, serious, sad
- Main (8): neutral, happy, laughing, confused, surprised, annoyed, sad, serious
A pose comes with its expression (for example happy is the raised hand), so a set only needs one image per expression. Sets already made keep their names. Scripts use whichever expressions exist.

## Cast
| Tag | Role | Tier | Where | Sprites |
|---|---|---|---|---|
| store_clerk | Convenience store employee | Minor | Convenience store | done (8) |
| store_manager | Store manager | Minor | Convenience store | done (8) |
| barista | Barista | Recurring | Cafe | done (4) |
| cafe_owner | Cafe owner | Recurring | Cafe | done (4) |
| waitress | Cafe waitress | Recurring | Cafe | done (4) |
| conductor | Train conductor | Minor | Train station | done (5: neutral, clipboard, serious, happy, surprised) |
| station_attendant | Station attendant (female) | Minor | Train station | done (6: sad, clipboard, surprised, neutral, happy, laughing) |
| principal | Principal | Recurring | School staff | done (6: neutral, happy, serious, surprised, clipboard, clipboardhappy) |
| english_teacher | English teacher | Recurring | School staff | done (6: neutral, happy, annoyed, surprised, book, bookhappy) |
| maths_teacher | Maths teacher | Minor | School staff | done (6: neutral, happy, serious, surprised, book, bookhappy) |
| receptionist | Receptionist | Minor | School staff | done (4: neutral, happy, annoyed, surprised) |
| student_outgoing | Outgoing male student | Recurring | Students | done (6: neutral, smile, happy, laughing, surprised, annoyed). Introduces himself as Daichi on Day 2 |
| student_shy | Shy female student | Recurring | Students | done (6: neutral, happy, sad, surprised, hair, hairhappy). Mio, Day 2 |
| student_sarcastic | Sarcastic male student | Recurring | Students | done (6: neutral, crossed, smirk, crossedsmirk, annoyed, surprised). Hiro, Day 2 |
| student_academic | Academic female student | Recurring | Students | done (6: neutral, happy, annoyed, surprised, book, bookhappy). Rina, festival |
| student_athletic | Athletic female student | Minor | Students | done (6: neutral, happy, annoyed, surprised, wave, wavehappy). Aya, festival |
| student_artistic | Artistic male student | Minor | Students | done (6: neutral, happy, annoyed, surprised, sketch, sketchhappy). Sora, festival |
| student_friendly | Friendly non-binary student | Recurring | Students | SKIPPED by the user to keep the game simple. Do not write scenes for them |
| student_reserved | Reserved male student | Recurring | Students | SKIPPED by the user to keep the game simple. Do not write scenes for them |
| neighbour_young_m | Young male neighbour | Recurring | Neighbours | |
| neighbour_young_f | Young female neighbour | Recurring | Neighbours | |
| neighbour_elderly | Elderly female neighbour | Minor | Neighbours | |
| resident | Male resident | Minor | Neighbours | |
| monika_mum / monika_dad | Monika's parents | Minor | Parents | |
| sayori_mum / sayori_dad | Sayori's parents | Minor | Parents | |
| natsuki_mum / natsuki_dad | Natsuki's parents | Minor | Parents | |
| yuri_mum / yuri_dad | Yuri's parents | Minor | Parents | |

Characters show under their role name (for example "Store clerk") until they introduce themselves. When a character says their name in the story, write `$ cast_intro("store_clerk", "Haruka")` and every later line shows that name.

## Where the finished sets are used so far
store_clerk and store_manager: Sayori chapter 7. waitress, cafe_owner and barista: Yuri chapter 2. conductor and station_attendant: the shared station scene and Yuri chapter 6. yuri_mum: the station scene and Yuri chapter 6. sayori_mum: Sayori chapters 3 and 8. monika_mum and monika_dad: Monika chapter 11. natsuki_dad speaks in Natsuki chapter 10. neighbour_elderly, neighbour_young_m, neighbour_young_f and resident: `neighbours.rpy`. principal: Monika chapter 6 and the festival opening. english_teacher: the class exercises and the festival opening. maths_teacher: Sayori chapter 8 and a lesson nudge. receptionist: the festival opening. The six students: Day 2 lunch, the festival crowd, and Daichi, Mio and Hiro on Act 2 chapters 3, 5 and 7. sayori_dad, natsuki_mum and yuri_dad are defined and are not used in a scene. Natsuki's mother has no sprites, by the lore. student_friendly and student_reserved stay unused on purpose.

## Parents (writing rule)
Every girl has a real emotional bond with her parents. They love their child, notice more than they say, and are protective in their own way (for example Yuri's mum is guarded with her daughter's friends because she knows how people have treated Yuri, and warms once she trusts someone). Never write a parent as only an obstacle or only a rescuer.

## Family bonds (the author's own backstories are in `docs/lore/*.txt`; follow those)
- Sayori: never knew her father, who left the night she was born (his jacket stayed on a chair). Her mum stayed: warm, watchful, still soft. Sayori lives alone in the house next to the MC; her mum phones and visits, and sends care packages.
- Natsuki: at eight her mother tried to take her away at night and promised to come back, and never did. Her father is a heavy drinker and abuses her (burns, bruises, cuts); she wears sleeves in summer; the Literature Club is the one place where that makes sense. The abuse is stated plainly and with feeling, never shown, and adults who can help (a counsellor, a teacher) are offered. Her mother has no sprites.
- Yuri: her father died in a site accident when she was eleven. She keeps his book of stories and photos wrapped and hidden. Her mother works in another city and visits by train, with tea, a snack and a folded note, and leaves before dark. Yuri is bullied daily (Daichi, the outgoing student, is the main one: charming to everyone else, cruel to her when nobody is watching). She hurts herself and says so, in words only. The story never shows it, and always offers help (a counsellor, her mum, a doctor).
- Monika: old-money parents who are proud, arrogant and always away. Gifts are apologies; she is displayed, never held. Not cartoon villains.

Writing rules for these: state the facts and the feelings plainly, with no hinting. Do not describe injuries or methods in detail. Never make self-harm or suicide a shock beat. Always keep a route to help.

## School staff scenes written so far
English teacher: the classroom exercise in Act 1 (Days 1 and 3). Principal: Monika chapter 6 (the perfect timetable). Receptionist: Yuri chapter 5 (the sign-out sheet that always says 6:12). Maths teacher: Sayori chapter 8 (notices she is missing, offers a counsellor and an open door).

## Student scenes written
- Act 1, Day 2 lunchtime (`d2_classroom`): the outgoing, sarcastic and shy students introduce themselves. One line depends on which girl you've spent most time with.
- Festival morning (`festival_crowd`, called from every route's chapter 11): three of the six students, picked at random, each get a short moment, so each playthrough shows a different crowd.
- Still to come: the friendly non-binary and reserved male students, once their sprites exist, and the canteen scene once its background exists.

## Staff scenes (decided Dec 21)
- Festival opening (`festival_opening`, called from every route's chapter 11): the receptionist's guest book where every time reads 6:12, then the principal's speech on the stage, with the English teacher correcting him. They introduce themselves as Ms. Mori (receptionist), Mr. Aoki (principal) and Ms. Hayashi (English teacher).
- Canteen: the Day 4 lunch note scene now uses `bg canteen` (falls back to a classroom until the picture exists). Reception: `bg reception`, used in the festival opening (falls back to the school entrance until the picture exists).


## Teacher names
Teachers are only ever addressed as Mr/Ms/Mrs/Miss plus a surname, never a full name. Each is introduced the first time they appear (labels `intro_english`, `intro_maths` in `lessons.rpy`), and later lines use `[cn_english_teacher]` / `[cn_maths_teacher]`.
- English teacher: Ms. Hayashi (first seen in the Day 1 class exercise)
- Maths teacher: Mr. Kimura (placeholder surname, change in `intro_maths`)
- Principal: Mr. Aoki, receptionist: Ms. Mori (both introduced at the festival opening)

## Neighbour scenes (neighbours.rpy)
Names are invented placeholders; each is introduced in the scene and can be changed in the `cast_intro` line.
- Mrs. Ishida (elderly, next to Sayori): Sayori ch7 (`nb_elderly_sayori`). Watches her lamp for Sayori's mum.
- Kenji (young man, Natsuki's street): Natsuki ch7 (`nb_young_m_natsuki`). Hears the shouting through the wall. Points to adults who can help.
- Emi (young woman, next to Yuri): Yuri ch7 (`nb_young_f_yuri`). Asked by Yuri's mum to keep watch. Mentions Daichi if `daichi_seen`.
- Mr. Watanabe (resident, Monika's road): Monika ch7 (`nb_resident_monika`). Has heard the unfinished piano piece for years.
- `nb_street`: random moment on the way home in Act 2 (max 4 per game, chance 0.3 from chapter 3). Reacts to the most neglected girl, or glitches if awareness is high.
