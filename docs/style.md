# Writing style rules (from playtest feedback, Dec 2026)

1. No girl appears out of nowhere. Every entrance gets a few lines of situation first
   (what she is doing, what the MC notices), then she speaks.
2. The MC thinks while others talk. His thoughts are warm but uncertain: "I think...", "maybe",
   "I can't tell if...". He rarely knows what is going on.
3. Narration carries facial expressions and body language: a look, a flush, a hand that stops.
   Each girl's reply is also tied to an expression line where it matters.
4. Sayori: warm, sleepy, a bit dreamy and self-deprecating. Cheerful but not childish. Few
   exclamation marks. Clumsy and loves sweets, with the tiredness underneath.
5. Natsuki: tsundere. Flustered, defensive, softens against her will. Never cocky or bossy
   from nowhere. Denies she wants help, then accepts it.
6. Yuri: shy, careful, trails off, intense about books; apologises for herself. Modern, hesitant
   speech, not posh or Victorian. Avoid "needn't", "may I tell you", "shall", "rather", "forgive me".
   Prefer "you don't have to", "can I tell you something", "I'll", "sorry".
7. Monika: warm and polished; steers conversations so gently the MC only notices later. She is
   never flat: small slips show feeling (a smile that lags, hands that tighten, a line said too early).
8. Between characters, move the camera with the room: a sound, a smell, a glance, a person
   crossing the floor.

## Dynamic rule (from the user's playtest)
Nothing may be rehearsed or scripted against what the player actually did.
- Reactions, perspectives and notes only mention things that happened in THIS playthrough (check `visited`,
  `d4_chosen`, route flags and the player's real poem picks before writing a line that refers to them).
- Poems and sentences are drawn at random from banks where every word belongs to a girl (see `poem_bank.rpy`).
- Affection numbers shown to the player come from `attention`, never typed in by hand.
- A question option ("Ask why...") is answered, then the original question is asked again without that option.
- Ask the player's name at the start. Never hard-code a name; use `[player]`.
