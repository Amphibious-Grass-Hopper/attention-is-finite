# Ren'Py cheat sheet for this mod (for small local models)

Copy the patterns below. Do not invent names. If unsure, search the repo for a working example.

## Basic syntax
- 4 spaces per indent. No tabs.
- A block line ends with exactly ONE colon: `label x:`, `menu:`, `if a:`, `else:`. Never `::`.
- Dialogue: `s 1a "text"` (Sayori), `n 1c "text"`, `y 1u "text"`, `m 1a "text"`, `mc "text"`.
- Narration is just a quoted line: `"The rain keeps falling."`
- Every quote must be closed. Use `\"` for a quote inside dialogue.
- `[name]` inside text is a variable. For a literal square bracket, write `[[`.
- Every label ends with `return` or `jump`.

## Choices (the spoken line comes first)
```
menu:
    "Of course.":
        mc "Of course."
        $ attend("sayori", 1)
        s 4r "Yes. No take-backs."
    "Maybe later." if some_flag:
        mc "Maybe later."
```

## Scenes
```
scene bg club_day
with dissolve_scene_full
show sayori 1a zorder 2 at t11
"A lead-in line, so nobody appears from nowhere."
s 1b "Hi!"
hide sayori
```

## Calling and variables
```
call sayori_ch4
call expression "act3_" + route
$ noticed += 1
$ attend("natsuki", 2)
```
Never name a label parameter or variable `s`, `n`, `y`, `m` or `mc`. Those are the characters.

## Names that are known to work
- Backgrounds: club_day, class_day, corridor, residential_day, kitchen, bedroom, sayori_bedroom, house, notebook
- Transitions: dissolve_scene_full, wipeleft_scene, dissolve_cg
- Positions: t11 (one girl), t21 t22 (two), t31 t32 t33 (three), t41 t42 t43 t44 (four)
- Music: t2 t3 t6 t7 t8 t9
- Sayori: 1a 1b 1d 1g 1h 1k 1l 1x 4a 4p 4r
- Natsuki: 1c 1g 1l 4b 4w 5s
- Yuri: 1a 1u 2a 3a
- Monika: 1a 1b 1c 1d 1k 2a 2b

## Before you commit
1. `python tools/quickcheck.py` must say 0 problems.
2. Commit on `local-draft` with a message that starts `[local]`.
