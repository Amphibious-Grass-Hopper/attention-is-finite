# Extra sprites (new characters and outfits)

- Size 832x1216, transparent PNG, one file per expression, drawn at the same scale for every pose of a character.
- Put them in `game/mod_assets/sprites/`.
- Name: `<character>_<outfit>_<expression>.png`, lower case, no spaces. Outfit is optional.
  Examples: `shopkeeper_apron_smile.png`, `sayori_casual_happy.png`, `baker_smile.png`.
- In a script: `show shopkeeper apron smile zorder 2 at t11`, and `hide shopkeeper`.
- They are scaled by `afr_sprite_zoom` (0.6 = about 730px tall, like the template girls). If they look too big or small next to the template sprites, change that one number in `game/story/sprites_extra.rpy`.
- Outfits tied to places: use the outfit part (`school`, `home`, `casual`) and pick it in the scene, so each location always shows the matching outfit.
- Keep the same face, eye colour and hair across every expression of a character. Template-style flat shading looks closest to DDLC.
