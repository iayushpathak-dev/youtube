# Characters (DEC-024)

Status: **LOCKED as a rule (2026-11-29), spec incomplete.**
Every video uses these characters. The creator said the characters already exist ("introduce our characater that we have"). Their names and designs were discussed outside this repo and must be written here before production.

## Rule
- Every Short and long video is animated and character-driven.
- First upload of the new format = a character intro Short.
- One ElevenLabs voice per character (DEC-025). Narrator/host voice: `pm90bpkUxKb7610rgiaR` (eleven_v4).
- Characters are original designs. No company logos or trademarked marks used as a character's face or body.

## Roster (to fill from the creator)
| Character | Role | Look (image path) | Personality | Voice ID |
|---|---|---|---|---|
| Usable | Host / narrator (channel mascot, arrow antenna like the logo) | `brand/assets/cast-v1.png` (left) | Hides traps in real code, cheeky game-show host | pm90bpkUxKb7610rgiaR |
| ChatGPT | Contestant (green bot, round antenna) | cast-v1.png | Confident, always adds a bonus tip | TBD (creator providing 2026-11-29) |
| Claude | Contestant (terracotta bot, two antennae) | cast-v1.png | Polite overthinker, double-checks | TBD |
| Gemini | Contestant (blue bot, lightning antenna) | cast-v1.png | Speedster, answers before you blink | TBD |

v1 designed by Claude on 2026-11-29 (the creator asked for the animated teaser the same evening: "woh teasure ko delete kr animation wala teasure dalenge"). Code: `production/characters/cast.py`. Personalities come from real week-1/2 behaviour (ChatGPT's bonus tips, Claude double-checking, Gemini fastest). Status: **PROPOSED** until the creator confirms the look and names.

## Production notes
- Render pipeline: `production/` (PIL/ffmpeg frame renderer, 1080x1920, 30 fps, 1.15x pacing, captions at y≈1400 safe zone, low music, SFX).
- ElevenLabs audio: Claude writes the lines; the creator generates/exports the mp3s (downloads from Claude's workspace are blocked) and attaches them.
