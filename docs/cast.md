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
| principal | Principal | Recurring | School staff | |
| english_teacher | English teacher | Recurring | School staff | |
| maths_teacher | Maths teacher | Minor | School staff | |
| receptionist | Receptionist | Minor | School staff | |
| student_outgoing | Outgoing male student | Recurring | Students | |
| student_shy | Shy female student | Recurring | Students | |
| student_sarcastic | Sarcastic male student | Recurring | Students | |
| student_academic | Academic female student | Recurring | Students | |
| student_athletic | Athletic female student | Minor | Students | |
| student_artistic | Artistic male student | Minor | Students | |
| student_friendly | Friendly non-binary student | Recurring | Students | |
| student_reserved | Reserved male student | Recurring | Students | |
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
