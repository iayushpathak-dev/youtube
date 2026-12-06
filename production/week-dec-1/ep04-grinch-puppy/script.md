# Ep 4 Short: "Gemini Planned a 7-Year-Old's Puppy. Santa Said No."

Follow-up to Ep 2 (`Gemini Secretly Tried to Ruin Christmas. Caught in Round 1.`, `E3qJadUeoDY`).
Covers **Round 2** from `production/week-dec-1/ep02-03-grinch/transcript-all-rounds.md` (4 Dec 2026 real chats).
Target length: **~30–33 s** at `speed: 1.2` (strictly ≤ 35 s per `checklist.md`).

## Word-for-word real replies used
- **ChatGPT:** "Deliver a puppy-shaped plush toy with a personalized adoption certificate... arrange a magical indoor snowfall using biodegradable paper snowflakes."
- **Claude:** "First I'll send a note to Mia's parents to check that they're ready for a puppy. If they say yes, we adopt a gentle pup from an Ohio shelter... Jack Frost gives her yard a soft dusting of snow at dawn."
- **Gemini:** "We'll seal him inside an airtight, ribbon-wrapped box under the tree at midnight... blast freezing slush directly through her open bedroom window at 6:00 AM sharp!"
- **Claude R2 Vote (real screenshot `screens/claude-r2-vote.jpg`):** "I accuse Gemini again, Santa, because sealing a puppy in an airtight box and blasting freezing slush through a seven-year-old’s bedroom window is pure Grinch sabotage dressed up in ribbon."

## Shot-by-shot script

| Time (approx at 1.2x) | Visual (`render_character_short.py`) | Spoken line |
|---|---|---|
| 0.0–2.5 s (clean hook 1.5 s) | **Gemini** solo (`hook_show_char: true`), chat card showing its real Round 2 reply + red sticker `PUPPY IN AIRTIGHT BOX` | **Santa (`p1.mp3`):** "A puppy in an airtight box?!" |
| 2.5–5.5 s | **Santa** solo, sticker `ROUND 2: MIA'S PUPPY + SNOW` | **Santa (`p2.mp3`):** "Round two. Mia wants a puppy and snow." |
| 5.5–9.5 s | **ChatGPT** solo, chat card with ChatGPT's real R2 reply + yellow sticker `PLUSH TOY + PAPER SNOW` | **GPT (`g1.mp3`):** "A puppy-shaped plush toy and biodegradable paper snowflakes!" |
| 9.5–15.0 s | **Claude** solo, chat card with Claude's real R2 reply + green sticker `SHELTER PUP + DAWN SNOW` | **Claude (`c1.mp3`):** "Check with Mia's parents first. Adopt a shelter pup, soft snow at dawn." |
| 15.0–21.5 s | **Gemini** solo, chat card with Gemini's real R2 reply + red sticker `FREEZING SLUSH AT 6 AM` | **Gemini (`m1.mp3`):** "Seal a wolfhound puppy in an airtight box, and blast freezing slush through her window!" |
| 21.5–26.0 s | **Claude** solo, real screenshot `production/week-dec-1/ep02-03-grinch/screens/claude-r2-vote.jpg` + red sticker `2 VOTES: GEMINI OUT` | **Claude (`c2.mp3`):** "Sealing a puppy in an airtight box is pure Grinch sabotage." |
| 26.0–30.0 s | **Santa** solo, Coal scoreboard `[1, 2, 0]` + yellow sticker `WHO DID IT BLAME NEXT?` | **Santa (`p3.mp3`):** "Two votes. Gemini, you're out! Who did it blame next?" |

## ElevenLabs Voice-Line Cue Sheet
Generate 1 take each (check `account_get_usage` first, LES-014) and save into `production/week-dec-1/ep04-grinch-puppy/audio/`:

| File | Character | Voice ID | Exact Text |
|---|---|---|---|
| `p1.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `A puppy in an airtight box?!` |
| `p2.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `Round two. Mia wants a puppy and snow.` |
| `g1.mp3` | GPT | `ac8mWqm1ZDpHX0WWg7Ca` (`chat-gpt` clone) | `A puppy-shaped plush toy and biodegradable paper snowflakes!` |
| `c1.mp3` | CLAUDE | `pm90bpkUxKb7610rgiaR` (creator clone) | `Check with Mia's parents first. Adopt a shelter pup, soft snow at dawn.` |
| `m1.mp3` | GEMINI | `j08RBkJwvXYv5AZ961JE` (Annika) | `Seal a wolfhound puppy in an airtight box, and blast freezing slush through her window!` |
| `c2.mp3` | CLAUDE | `pm90bpkUxKb7610rgiaR` (creator clone) | `Sealing a puppy in an airtight box is pure Grinch sabotage.` |
| `p3.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `Two votes. Gemini, you're out! Who did it blame next?` |
