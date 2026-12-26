# Act 3 plan (all four routes)

Goal: each route's Act 3 (chapters 10 to 12) reaches 15,000 to 25,000 words and uses the systems built in Acts 1 and 2.

## Shape of every route's Act 3
- **Ch 10, the week before:** a home scene with a parent or neighbour (lore), a school scene with staff noticing, a club room scene (`club_room_look`, maybe `neglect_interrupt`), the route girl's own poem, the stage rehearsal, then the original Festival Eve scene, then a night scene with the route girl.
- **Ch 11, the festival:** morning (crowd, opening, a parent), two stalls out of four, the readings, a crisis where the loop surfaces, dusk, then the last hour and the ending choice.
- **Ch 12:** a prelude that shows what the week left behind, then the epilogue for the ending reached.

## Systems Act 3 must call back to
- Shared poems: `gp_seen`, `gp_last`, `afr_gp_index()`.
- Neglect and arguments: `neglect`, `neglect_interrupt`, `int_*`.
- Neighbours and staff: Aiko, Mrs. Ishida, Ms. Hayashi, Mr. Aoki.
- Switches: `left_girls`, `left_state`.
- Promises and keepsakes: `afr_close_promises()` at Act 3 start, `afr_promise_state(g)`, `afr_promise_totals()`, `keepsakes[g]`.
- Club room: `club_room_look(3, False)` in chapter 10, `club_room_look(3, True)` for festival scenes.

## Order and status
1. Sayori: written (about 11,500 prose words in ch10 to 12; room to grow toward 15,000).
2. Natsuki: written (about 9,000 prose words in ch10 to 12, plus the shared stall scenes). Yuri: written (about 10,000 prose words in ch10 to 12, plus the shared stall scenes). Monika: written and lengthened (about 14,200 prose words in ch10 to 12, plus the shared stall scenes). Each keeps its existing chapter labels and ending logic.
3. Dec 26: Sayori, Natsuki and Yuri lengthened with their own extras files and the shared `act3_shared_extra.rpy` (see HANDOFF.md). Static counts including the shared stall hour: all four routes are past 15,000 words, but a single playthrough sees less than the static count.
4. Endings and special endings are written after all four routes (user's order).

## Rules
- Self-harm stays non-graphic and is never a shock beat; no line tells anyone to harm themselves.
- Girl voices follow `docs/style.md`; teachers are Mr/Ms plus surname only.
