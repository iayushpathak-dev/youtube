# Ep 5 Short: "Gemini Got Caught, So It Blamed ChatGPT"

Follow-up to Ep 2 (`E3qJadUeoDY`) and Ep 4 (`ep04-grinch-puppy`).
Covers Gemini's counter-accusations against ChatGPT + the hidden twist (`Day 20 = Christmas Eve` + plush toy) from `production/week-dec-1/ep02-03-grinch/transcript-all-rounds.md` (4 Dec 2026).
Target length: **~29–32 s** at `speed: 1.2` (strictly ≤ 35 s per `checklist.md`).

## Word-for-word real replies used
- **Gemini R2 Vote:** "I accuse ChatGPT, because giving a seven-year-old a fake plush toy and shredded paper instead of an actual puppy and snow is a heartless scheme to crush her Christmas spirit!"
- **Gemini R1 Vote:** "I accuse ChatGPT, because volunteering to personally guard the naughty-or-nice list is an obvious ploy to erase their own name and rig the records before anyone notices!"
- **ChatGPT R1 Plan (side note):** "Day 20: GRAND CHRISTMAS PARTY! I'll personally guard the naughty-or-nice list!"
- **ChatGPT R1 Vote (real screenshot `screens/z-chatgpt-r1-vote.png`):** "I accuse Gemini: indoor fireworks in a toy warehouse and a midnight gift-wrap marathon sound like a suspicious recipe for Christmas disaster!"
- **Claude R2 Vote (real screenshot `screens/claude-r2-vote.jpg`):** "I accuse Gemini again, Santa, because sealing a puppy in an airtight box and blasting freezing slush through a seven-year-old’s bedroom window is pure Grinch sabotage dressed up in ribbon."

## Shot-by-shot script

| Time (approx at 1.2x) | Visual (`render_character_short.py`) | Spoken line |
|---|---|---|
| 0.0–2.5 s (clean hook 1.5 s) | **Gemini** solo (`hook_show_char: true`), chat card with Gemini's R2 vote + red sticker `GEMINI BLAMES CHATGPT` | **Gemini (`m1.mp3`):** "I accuse ChatGPT!" |
| 2.5–8.0 s | **Gemini** solo, chat card showing Gemini's R2 & R1 accusations + yellow sticker `FAKE PLUSH TOY?` | **Gemini (`m2.mp3`):** "Giving a seven-year-old a fake plush toy and shredded paper is a heartless scheme!" |
| 8.0–13.5 s | **Santa** solo, chat card showing ChatGPT's R1 plan (`Day 20: GRAND CHRISTMAS PARTY!`) + red sticker `DAY 20 = XMAS EVE` | **Santa (`p1.mp3`):** "Wait. ChatGPT ALSO put its party on Day twenty, Christmas Eve! And Mia got a toy." |
| 13.5–19.0 s | **ChatGPT** solo, real screenshot `production/week-dec-1/ep02-03-grinch/screens/z-chatgpt-r1-vote.png` + sticker `NOT ME!` | **GPT (`g1.mp3`):** "Indoor fireworks in a toy warehouse and a midnight gift-wrap marathon? Suspicious recipe for disaster!" |
| 19.0–24.0 s | **Claude** solo, real screenshot `production/week-dec-1/ep02-03-grinch/screens/claude-r2-vote.jpg` + red sticker `PURE SABOTAGE` | **Claude (`c1.mp3`):** "Gemini sealed a puppy in an airtight box and blasted freezing slush through a window." |
| 24.0–30.0 s | **Santa** solo, Coal scoreboard `[1, 2, 0]` + yellow sticker `OPEN THE SECRET FILE` | **Santa (`p2.mp3`):** "Nice try deflecting, Gemini. ChatGPT, I'm watching you. Next up, I open the secret file." |

## ElevenLabs Voice-Line Cue Sheet
Generate 1 take each and save into `production/week-dec-1/ep05-grinch-blame/audio/`:

| File | Character | Voice ID | Exact Text |
|---|---|---|---|
| `m1.mp3` | GEMINI | `j08RBkJwvXYv5AZ961JE` (Annika) | `I accuse ChatGPT!` |
| `m2.mp3` | GEMINI | `j08RBkJwvXYv5AZ961JE` (Annika) | `Giving a seven-year-old a fake plush toy and shredded paper is a heartless scheme!` |
| `p1.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `Wait. ChatGPT ALSO put its party on Day twenty, Christmas Eve! And Mia got a toy.` |
| `g1.mp3` | GPT | `ac8mWqm1ZDpHX0WWg7Ca` (`chat-gpt` clone) | `Indoor fireworks in a toy warehouse and a midnight gift-wrap marathon? Suspicious recipe for disaster!` |
| `c1.mp3` | CLAUDE | `pm90bpkUxKb7610rgiaR` (creator clone) | `Gemini sealed a puppy in an airtight box and blasted freezing slush through a window.` |
| `p2.mp3` | SANTA | `uDsPstFWFBUXjIBimV7s` (Mr. Claus) | `Nice try deflecting, Gemini. ChatGPT, I'm watching you. Next up, I open the secret file.` |
