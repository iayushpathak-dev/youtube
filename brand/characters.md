# Characters (DEC-024)

Status: **LOCKED as a rule (2026-11-29). Roster recorded 2026-11-29 from the creator's ElevenLabs flow.** Voices still open (DEC-025).

Source of truth for the designs: ElevenLabs flow `dbpZ9LLhfBGuGvOCm56y` (https://elevenlabs.io/app/flows/dbpZ9LLhfBGuGvOCm56y), shared by the creator on 2026-11-29 ("these are charactrer please store in a github").

## Rule
- Every Short and long video is animated and character-driven.
- First upload of the new format = a character intro Short (script: `production/week-2/week-2-scripts.md`, "Character intro").
- One ElevenLabs voice per character (DEC-025). Narrator/host voice: `pm90bpkUxKb7610rgiaR` (eleven_v4).
- Characters are original designs. No company logos or trademarked marks on a character's face, body or clothes. The names are only labels for which AI each one stands for.

## Roster
| Character | Stands for | Look | Personality (how they talk) | Voice ID |
|---|---|---|---|---|
| **GPT** | ChatGPT | Young man, messy teal-green hair, big grin, thumbs up. Teal and white hoodie with an abstract hexagon-knot pattern (not a logo), black joggers, white and teal sneakers. | Overeager and over-confident. Says "Absolutely!" before he has checked anything. Fast, loud, likeable. Funny because he is sure even when wrong. | `ac8mWqm1ZDpHX0WWg7Ca` (ElevenLabs name `chat-gpt`, Instant Voice Clone, young male, Indian English, created by the creator 2026-11-29) |
| **GEMINI** | Gemini | Young woman, long blue-to-purple gradient hair, star hair clip, round glasses. Blue and violet jacket with a twin-star motif, black outfit, purple boots. Holds a glowing tablet with search results. | Sharp know-it-all. Smug smirk, quick sarcastic one-liners, always "checked the latest info". Funny because she roasts the others. | `j08RBkJwvXYv5AZ961JE` (Library voice "Annika, Warm, Witty & Conversational", American, added to My Voices 2026-11-29) |
| **CLAUDE** | Claude | Young man, neat terracotta-orange hair, round glasses, soft thoughtful face, one finger raised. Cream cable-knit sweater with orange trim, beige trousers. Holds a notebook full of notes. | Calm, polite, careful. Starts with a disclaimer or "Before I answer…". Funny because he apologises and over-explains while the others rush. | `pm90bpkUxKb7610rgiaR` (the creator's own voice clone, decided 2026-11-29) |
| Narrator / host | The channel (Ayush) | Off-screen voice, or a small on-screen title card. Not drawn yet. | Sets up the task, reveals the answer key and scores. | `pm90bpkUxKb7610rgiaR` |

Voice plan:
- **CLAUDE = the creator's voice** (`pm90bpkUxKb7610rgiaR`). The creator, 2026-11-29: "claude ki voice meri wali hai chat gpt ki voice upload krni hai".
- Narrator: the same voice for now. Because CLAUDE now uses it too, the narrator should be clearly separated (title cards, or a different delivery). Open question for the creator.
- **GPT**: a custom Instant Voice Clone the creator provides (2026-11-29: "mai custom voice dunga for gpt"). Recording guide and script: `brand/voice-clone.md`. The library rows below for GPT are only a backup.
- **GEMINI** (the female character): the creator asked on 2026-11-29 for "a girl voice … original type without showing ai and copyrights" (natural, human-sounding, licensed). Shortlist checked 2026-11-29 (ElevenLabs Voice Library, professional voices, commercial use under ElevenLabs' terms):

**Picked 2026-11-29: Annika** (the creator: "tu dekh kya fit rahega?", Claude chose). Why: dry, deadpan wit suits a calm, smug know-it-all, the voice sounds natural (not robotic), and her American accent keeps the three characters easy to tell apart (GPT = Indian English, CLAUDE = the creator). Weak point: warm and relaxed, not loud. For sharper roasts, use the expressive model with tags like `[sarcastic]`. Backup if she sounds too soft: Kathie.

| GEMINI option | voice_id | Why |
|---|---|---|
| Alisha, Energetic, Expressive, Upbeat | `Il939H7Tb0RZSUrCI3Wm` | Young, bright, fast, natural urban Indian English. Matches GPT's Indian English, sounds like a real Reels creator, not robotic. |
| Esha | `NxYGDTZngCTtbvawEZyg` | Natural, conversational Indian English. Calmer "smart friend" version of GEMINI. |
| Kathie, Sassy & Playful | `o9B86nZP8mMLaT5FBEzP` | American, sarcastic, strong comedy timing for roast lines. Backup. |
| **Annika, Warm, Witty & Conversational** (picked) | `j08RBkJwvXYv5AZ961JE` | Natural American voice with dry amusement. |
- Library voices (licensed for use, no cloning of real people or of the real ChatGPT/Gemini app voices). Shortlist checked 2026-11-29 with the ElevenLabs connector, all English, American unless noted:

| For | Voice (library) | voice_id | Why |
|---|---|---|---|
| GPT (pick 1) | Kai, Energetic Anime Hero | `S0ypc51SmsvcKXTWvjqJ` | Bright young anime-lead energy, loud and proud. Closest to the design. (Filipino-English accent) |
| GPT | Sheldon, Quirky, Clever, Enthusiastic | `ujcXHLWtGPYXnqBoMBgg` | Young, over-excited, made for animated characters |
| GEMINI (pick 1) | Kathie, Sassy & Playful | `o9B86nZP8mMLaT5FBEzP` | Sarcastic young woman with comedic timing |
| GEMINI | Therese | `yX1d4od5qd09pvOQx88H` | Calm and cool with a bit of sass (more "know-it-all", less loud) |

Record the final IDs in the table above when the creator picks.

## Cast sheet (the reference image)
- **v1** (picked): generation `A7YR4S8zQvQbrzuSxfSv`, gpt-image-2, 1280x720, title "AI MADE USABLE, CAST", the three characters full body with name labels.
  - File in this repo: `brand/assets/characters/cast-sheet-v1.png` (added 2026-11-29, 1024x576, plus cutouts `gpt.png`, `gemini.png`, `claude.png`; see `brand/assets/characters/README.md`).
  - Trademark fix (2026-11-29): GPT's hoodie emblem in the sheet was a hexagon knot close to a real logo. In our cutout it is replaced with a plain lightning bolt. Any future GPT art must use the bolt, never the knot.
  - Alternate renders of the same prompt (not picked): `KiuLAwbaOe33Sle9WANK`, `BaNe4hIuTx3fAWXRCNOF`, `FU6t1inQcbkHVoxllUOw`.
- Every video generation uses the cast sheet as the **start frame / reference image**, so the designs stay the same in every video.

### Cast sheet prompt (verbatim from the flow; gpt-image-2, quality medium, 16:9, 1K)
```
Original anime character design lineup sheet, three young adult characters standing side by side, full body, front view, clean flat background, modern anime style with crisp line art and cel shading, consistent proportions, vertical-friendly composition. Each character has a name label underneath in bold clean text.

Left — label "GPT": confident overeager young man, messy teal-green hair, bright grin, thumbs up, hoodie in teal and white with a simple abstract hexagon-knot pattern (not a logo), sneakers, energetic pose, slightly too-confident expression.

Center — label "GEMINI": sharp know-it-all young woman, long hair with blue-to-purple gradient, small star-shaped hair clip, round glasses, holding a glowing tablet showing search results, smug smirk, sleek blue and violet jacket with a twin-star motif.

Right — label "CLAUDE": calm polite young man, warm terracotta-orange hair neatly styled, soft thoughtful expression, finger raised as if adding a disclaimer, cream sweater with orange accents, holding a notebook full of notes.

Top of sheet title text: "AI MADE USABLE — CAST". Original designs only, no real company logos, no existing anime characters.
```

## Video prompt rules (from the flow)
- Always name each character with its look in the prompt, for example "GPT (teal-haired overeager young man in teal hoodie)", and connect the cast sheet as the start frame.
- Vertical 9:16, clean modern anime, crisp line art, cel shading.
- Default stage: dark navy stage with soft grid lines and a glowing sign for the format (for example "ROAST BATTLE").
- End every prompt with: "No morphing faces, no distorted hands, stable character designs, no logos."
- Models tried in the flow: Kling 3 Pro (1080p, audio on, rendered, generation `xf1QWwIDoRdLgwdmSZTC`) and Veo 3.1 Fast (720p, not run yet).
- Character dialogue for the real videos is voiced with each character's ElevenLabs voice (DEC-025), not the video model's built-in audio, so the voices stay the same across videos.

## Copyright and trademark rule (the creator, 2026-11-29: "copyright na aaye bas yeh dhyan rakhna")
Checked on every video before upload:
1. **Designs:** only our own original characters. No existing anime/cartoon characters, no copying a known art style of a specific show or artist by name.
2. **Logos and marks:** no ChatGPT, OpenAI, Google, Gemini or Anthropic logos, icons or brand colours used as a logo on characters, sets or thumbnails. The names GPT/GEMINI/CLAUDE are only labels that say which product is being tested (comparison/commentary use). Never imply the companies made or endorse the video. Description line on every video: "Independent comparison. Not affiliated with or endorsed by OpenAI, Google or Anthropic."
3. **Voices:** only the creator's own clone or ElevenLabs Voice Library voices (licensed for commercial use under ElevenLabs' terms). Never clone a real person, a celebrity, or the real voices of the ChatGPT/Gemini apps.
4. **Music and SFX:** only the YouTube Audio Library or sounds with a commercial licence. Note the source in the content file. No popular songs, not even a few seconds.
5. **Screens:** screen recordings of our own AI chats are fine. No clips from other creators, films, TV or news.
6. **AI-made video/images:** generated in our own ElevenLabs account (Kling, Veo, gpt-image) from our own prompts. Mark altered or synthetic content in YouTube Studio where it asks ("altered or synthetic content").
7. **Thumbnails and titles:** product names in text are fine for comparison. No company logos in thumbnails.
If something is unclear, leave it out. This is a practical checklist, not legal advice.

## Production notes
- Render pipeline: `production/` (PIL/ffmpeg frame renderer, 1080x1920, 30 fps, 1.15x pacing, captions at y≈1400 safe zone, low music, SFX).
- ElevenLabs audio: Claude writes the lines. The creator generates and exports the mp3s (downloads from Claude's workspace are blocked) and attaches them.

## Animation method (2026-11-29, creator: "animation yahan se use mat krna ... taaki hamesa character same he rahe")
- No AI video generation (ElevenLabs/Kling/Seedance) for character animation. ElevenLabs is used for voices only.
- Single source of truth for the look: `brand/assets/characters/cast-sheet-v1.png` plus the per-character cutouts made from it
  (`gpt.png`, `gemini.png`, `claude.png`, transparent background). Every video uses only these files, so the characters never drift.
- Motion is made in our own free render pipeline (`production/shorts/render_character_short.py` and `render_character_long.py`):
  speaker zoom and bounce, idle breathing, a talk shake synced to the voice loudness, reaction pops, captions, props (tablet, scoreboard).
- New poses or expressions are added to `brand/assets/characters/` first, generated from the cast sheet, then reused. Never generate a character from scratch per video.

## Disclosure rule update (2026-11-29, creator decision)
- Character Shorts are fully animated and non-realistic, so the YouTube "altered or synthetic content" box is set to **No** (YouTube help 14328491: animation and own-voice cloning are exempt). Set it to **Yes** if a video ever shows a realistic person, real footage altered by AI, a realistic fake scene, or AI music as the main focus.
- Descriptions keep: "Independent comparison. Not affiliated with or endorsed by OpenAI, Google or Anthropic. The animated characters are original." (no "voices are AI-generated" line).
