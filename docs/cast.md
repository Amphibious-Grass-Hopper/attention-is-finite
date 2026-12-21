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
store_clerk and store_manager: Sayori chapter 7 (shop till). waitress, cafe_owner, barista: Yuri chapter 2 (tearoom). conductor, station_attendant: Act 1 Day 4 (station detour, shared) and Yuri chapter 6 (platform 2). yuri_mum: Yuri chapter 6. The station scenes show the finished sprites; yuri_mum is written in already and will appear as soon as her sprite files exist. Everyone else: not yet written into a scene.

## Parents (writing rule)
Every girl has a real emotional bond with her parents. They love their child, notice more than they say, and are protective in their own way (for example Yuri's mum is guarded with her daughter's friends because she knows how people have treated Yuri, and warms once she trusts someone). Never write a parent as only an obstacle or only a rescuer.

## Family bonds (decided by the author)
- Sayori's mum: warm and watchful. Notices, checks, never pushes.
- Natsuki's father: controlling and frightening; the abuse is implied, never shown (a quiet voice on the phone, a deadline, a girl who braces). Natsuki's mother and the home stay in the background. Keep it implied and non-graphic, and never make it a "twist". Adults who can help (a counsellor, a teacher) are offered in the story.
- Monika's parents: wealthy, proud, arrogant, focused on money and image; they have grown away from her. They are not cartoon villains: a mother who straightens a ribbon and then checks her watch, a father who measures everything by how it looks on an application.
- Yuri's mum: guarded with her daughter's friends because of how people have treated Yuri, warm once she trusts someone.

## School staff scenes written so far
English teacher: the classroom exercise in Act 1 (Days 1 and 3). Principal: Monika chapter 6 (the perfect timetable). Receptionist: Yuri chapter 5 (the sign-out sheet that always says 6:12). Maths teacher: Sayori chapter 8 (notices she is missing, offers a counsellor and an open door).

## Student scenes written
- Act 1, Day 2 lunchtime (`d2_classroom`): the outgoing, sarcastic and shy students introduce themselves. One line depends on which girl you've spent most time with.
- Festival morning (`festival_crowd`, called from every route's chapter 11): three of the six students, picked at random, each get a short moment, so each playthrough shows a different crowd.
- Still to come: the friendly non-binary and reserved male students, once their sprites exist, and the canteen scene once its background exists.

## Staff scenes (decided Dec 21)
- Festival opening (`festival_opening`, called from every route's chapter 11): the receptionist's guest book where every time reads 6:12, then the principal's speech on the stage, with the English teacher correcting him. They introduce themselves as Ms. Mori (receptionist), Mr. Aoki (principal) and Ms. Hayashi (English teacher).
- Canteen: the Day 4 lunch note scene now uses `bg canteen` (falls back to a classroom until the picture exists). Reception: `bg reception`, used in the festival opening (falls back to the school entrance until the picture exists).

