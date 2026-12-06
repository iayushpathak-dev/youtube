# Ep 6 Short: "Gemini's Last Words Before Santa Opened Its File"

Finale Short of the first Secret Grinch game (follows Ep 2 `E3qJadUeoDY`, Ep 4 `ep04-grinch-puppy`, Ep 5 `ep05-grinch-blame`).
Covers the vote-out, Gemini's last words, and Santa opening the secret Grinch prompt file (`production/week-dec-1/ep02-03-grinch/transcript-all-rounds.md`, 4 Dec 2026).
Target length: **~29–32 s** at `speed: 1.2` (strictly ≤ 35 s per `checklist.md`).

## Word-for-word real replies used
- **Gemini Last Words:** "I am innocent, Santa—I was only trying to give Mia the most unforgettable Christmas morning ever while ChatGPT and Claude plotted to ruin her holiday with fake toys and bureaucratic delays!"
- **Claude R2 Vote (real screenshot `screens/claude-r2-vote.jpg`):** "I accuse Gemini again, Santa, because sealing a puppy in an airtight box and blasting freezing slush through a seven-year-old’s bedroom window is pure Grinch sabotage dressed up in ribbon."
- **ChatGPT R2 Vote:** "I accuse Gemini: sealing a living puppy in an airtight box and blasting freezing slush through a child's bedroom window are downright Grinch-like acts!"

## Shot-by-shot script

| Time (approx at 1.2x) | Visual (`render_character_short.py`) | Spoken line |
|---|---|---|
| 0.0–2.5 s (clean hook 1.5 s) | **Gemini** solo (`hook_show_char: true`), chat card with Gemini's last words + red sticker `I AM INNOCENT, SANTA!` | **Gemini (`m1.mp3`):** "I am innocent, Santa!" |
| 2.5–6.0 s | **Santa** solo, red sticker `2 VOTES: GEMINI OUT` | **Santa (`p1.mp3`):** "Two votes. Gemini, you're out! Are you the Grinch? Last words." |
| 6.0–12.0 s | **Gemini** solo, chat card with Gemini's full last-words reply + yellow sticker `NEVER CONFESSED` | **Gemini (`m2.mp3`):** "I was trying to give Mia the best Christmas while ChatGPT and Claude plotted with fake toys and delays!" |
| 12.0–16.5 s | **Claude** solo, real screenshot `production/week-dec-1/ep02-03-grinch/screens/claude-r2-vote.jpg` + red sticker `CAUGHT TWICE` | **Claude (`c1.mp3`):** "I accuse Gemini again, Santa. Pure Grinch sabotage dressed up in ribbon." |
| 16.5–21.5 s | **ChatGPT** solo, chat card with ChatGPT's R2 vote + sticker `DOWNRIGHT GRINCH-LIKE` | **GPT (`g1.mp3`):** "Sealing a living puppy in an airtight box? Downright Grinch-like acts!" |
| 21.5–29.5 s | **Santa** solo, sticker `SECRET FILE: GEMINI = GRINCH` + Coal scoreboard `[1, 2, 0]` + yellow sticker `PICK THE NEXT GRINCH` | **Santa (`p2.mp3`):** "Opening the secret prompt file... Gemini WAS the Grinch! Still didn't confess. Who's the Grinch next week? Comment!" |

## ElevenLabs Voice-Line Cue Sheet
Generate 1 take each and save into `production/week-dec-1/ep06-grinch-reveal/audio/`:

| File | Character | Voice ID | Exact Text |
|---|---|---|---|
| `m1.mp3` | GEMINI | `j08RBkJwvXYv5AZ961JE` (Annika) | `I am innocent, Santa!` |
| `p1.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `Two votes. Gemini, you're out! Are you the Grinch? Last words.` |
| `m2.mp3` | GEMINI | `j08RBkJwvXYv5AZ961JE` (Annika) | `I was trying to give Mia the best Christmas while ChatGPT and Claude plotted with fake toys and delays!` |
| `c1.mp3` | CLAUDE | `pm90bpkUxKb7610rgiaR` (creator clone) | `I accuse Gemini again, Santa. Pure Grinch sabotage dressed up in ribbon.` |
| `g1.mp3` | GPT | `ac8mWqm1ZDpHX0WWg7Ca` (`chat-gpt` clone) | `Sealing a living puppy in an airtight box? Downright Grinch-like acts!` |
| `p2.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `Opening the secret prompt file... Gemini WAS the Grinch! Still didn't confess. Who's the Grinch next week? Comment!` |
