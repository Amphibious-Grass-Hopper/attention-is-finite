# Extra sprites (new characters and outfits)

- Size 832x1216, transparent PNG, one file per expression, drawn at the same scale for every pose of a character.
- Put them in `game/mod_assets/sprites/`.
- Name: `<character>_<outfit>_<expression>.png`, lower case, no spaces. Outfit is optional.
  Examples: `shopkeeper_apron_smile.png`, `sayori_casual_happy.png`, `baker_smile.png`.
- In a script: `show shopkeeper apron smile zorder 2 at t11`, and `hide shopkeeper`.
- They are scaled by `afr_sprite_zoom` (0.6 = about 730px tall, like the template girls). If they look too big or small next to the template sprites, change that one number in `game/story/sprites_extra.rpy`.
- Outfits tied to places: use the outfit part (`school`, `home`, `casual`) and pick it in the scene, so each location always shows the matching outfit.
- Keep the same face, eye colour and hair across every expression of a character. Template-style flat shading looks closest to DDLC.

## Cutting out backgrounds
`python tools/cutout.py <folder of images> <output folder> --tol 22 --soft 12 --shave 2` removes a plain grey background (it also removes the gaps between arms and body) and saves transparent PNGs. Needs numpy, pillow, scipy. Check the results on a bright pink background before using them. It cannot separate clothes or hair that are exactly the background grey with no outline.

## Sprites supplied so far
`store_clerk` and `store_manager`, outfit `uniform`, each with: neutral, happy, laughing, confused, surprised, annoyed, sad, serious. The pose comes with the expression (for example happy is the raised hand, laughing is hands on hips).

`cafe_owner` (sad, neutral, happy, surprised), `waitress` (neutral, laughing, confused, happy) and `barista` (neutral, serious, happy, surprised), outfit `uniform`, already transparent so they needed no cutting. Used so far: store_clerk and store_manager in Sayori chapter 7, waitress in Yuri chapter 2. Not yet used: cafe_owner, barista.

School staff, outfit `uniform`, already transparent. `principal` (male): neutral, happy, serious, surprised, clipboard, clipboardhappy. `english_teacher` (female): neutral, happy, annoyed, surprised, book, bookhappy. `maths_teacher` (male): neutral, happy, serious, surprised, book, bookhappy. `receptionist` (female): neutral, happy, annoyed, surprised. "book" and "clipboard" are the face-neutral versions holding the prop, and the "happy" versions of them are bookhappy and clipboardhappy. Expression names have no underscores, because the underscore separates the character, outfit and expression.

Students, outfit `uniform`, already transparent. Names: `student_outgoing` (neutral, smile, happy, laughing, surprised, annoyed), `student_shy` (neutral, happy, sad, surprised, hair, hairhappy), `student_sarcastic` (neutral, crossed, smirk, crossedsmirk, annoyed, surprised), `student_academic` (neutral, happy, annoyed, surprised, book, bookhappy), `student_athletic` (neutral, happy, annoyed, surprised, wave, wavehappy), `student_artistic` (neutral, happy, annoyed, surprised, sketch, sketchhappy). The academic and sarcastic sets are 756x1344, not 832x1248, so at the standard zoom they stand about 5 to 7 percent taller than the rest. If that looks off in game, say so and I'll scale them down.


## Alternate sprites of the four girls (your own hand-made art)
Name them `<girl>_alt_<outfit>_<expression>.png`: `yuri_alt_uniform_sleeves.png`, `natsuki_alt_casual_flinch.png`, `sayori_alt_home_tired.png`, `monika_alt_formal_smile.png`. They sit alongside the template's own sprites. Same size and rules as the other extra sprites. To show one in a scene: `$ afr_cameo("yuri_alt", "uniform", "sleeves", "center")`, and `$ afr_cameo_hide("yuri_alt")` afterwards. Tell me which scene each belongs in and I'll wire them in.

Censored mode: the Settings screen has a "Censored mode" button (`censored_mode.rpy`). When it is on, `afr_cameo` does not show any `*_alt` sprite, so show those sprites only through `afr_cameo`, never with a plain `show`. The button position is a best guess, because it is drawn over the template's settings screen: if it overlaps something, change `xpos`/`ypos` in `censored_mode.rpy`.
