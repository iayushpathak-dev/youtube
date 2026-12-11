# Creator voice clone (Shorts narration)

Decision: DEC-008 + DEC-013 (b). The creator asked on 2026-11-21: "so lets set up a ai voice tool jo meri voice use krega".

## Setup
| Item | Value |
|---|---|
| Provider | **ElevenLabs**: Instant Voice Cloning, API, commercial licence |
| Plan | Starter (≈ US$6/month, ~30k credits, cloning + commercial rights per third-party guides, Nov 2026). **Verify the price at elevenlabs.io/pricing before paying.** |
| API host | `api.elevenlabs.io`, header `xi-api-key` |
| Key storage | Environment network secret (saved via the secure form). **Never in this repo.** |
| Voice name | `AI Made Usable - Creator` (voice_id recorded below once created) |
| Model | Multilingual v2 (handles the Indian-English accent of the sample). Re-evaluate after the first listening test. |
| voice_id | **`pm90bpkUxKb7610rgiaR`**, name in ElevenLabs: `ai-made-usable-voice-sample` (created by the creator 2026-11-21) |

## Rules
- Clone **only the creator's own voice**, with the creator's consent (given 2026-11-21).
- **YouTube disclosure:** a cloned own voice counts as altered/synthetic content, so tick **"Altered content = Yes"** at upload for every Short narrated by the clone. Per YouTube, this doesn't limit reach or monetization. [YouTube Help](https://support.google.com/youtube/answer/14328491)
- ~~Long-form stays in the creator's real voice (DEC-003).~~ **Changed by DEC-020 (2026-11-21): all narration, long-form included, uses the clone. Faceless channel.**
- Every clone-narrated Short must carry original insight or a real demo (inauthentic-content policy, Jul 2026).
- The creator listens to every generated voiceover before it is published.

## Recording the sample (creator)
- 1.5–3 minutes total. Quiet room (soft furnishings, no fan/AC noise), phone 20–30 cm from the mouth, the same distance throughout.
- Speak naturally, at your normal Shorts energy. Don't "perform". Pauses are fine.
- Export as the original voice memo file (m4a/wav/mp3). Don't apply filters.
- Read the script below in one take (re-read a line if you stumble, Claude trims it).

### Sample script (≈2 minutes)
> Hi, I'm the voice behind AI Made Usable. Every week I test AI tools on real work, so you can see what actually helps and what doesn't.
>
> Today's question is simple: which AI should you use for which job? ChatGPT, Claude, Gemini. They all sound confident. But confidence isn't the same as being right, so I built a test they can't bluff.
>
> Here's the idea. I made a spreadsheet for a small shop and hid three problems inside it. Weekend sales are sixty-six percent higher. One region dropped by half. And one product keeps coming back as returns. A good AI should find all three. A bad one will invent numbers.
>
> Quick tip before we start. If your AI emails sound robotic, give it four things: who's reading, what you want, the facts, and the tone. Reader, goal, facts, tone. That's it.
>
> Now, agents. A chatbot answers you. An agent does the work. It plans the steps, uses tools, checks the result, and repeats until the job is done. Sounds amazing, right? It is, until it makes a mistake, which is why the best agents ask before doing anything important.
>
> And one more thing. Never trust a link just because an AI gave it to you. Open it. Find the exact claim. Check the date. Five seconds, every time.
>
> Okay, that's enough from me. Is this exciting? Honestly, yes. Is it perfect? Not even close. Let's find out what actually works. Discover, build, automate, ship. See you on Tuesday.

## Log
- 2026-11-21 · Setup started. The secure API-key form was **declined** by the creator. Until a key is added (environment settings → network secrets, host `api.elevenlabs.io`, header `xi-api-key`), use **manual mode**: the creator clones their voice in the ElevenLabs website, pastes Claude's script, downloads the MP3 and sends it to Claude for editing.

## Free / low-cost options (researched 2026-11-21, at the creator's request "free for one month")
| Option | Cost | Clones own voice? | Commercial (YouTube) use? | Notes |
|---|---|---|---|---|
| ElevenLabs Starter, first-month offer | **US$1 first month**, then ~US$6 | Yes (Instant) | Yes | Offer seen on the pricing page 2026-11-09/10. The end date is unclear (reported until 11-16, another source has no end date). **Check checkout.** Cancel before renewal if not kept. [Stork](https://www.stork.ai/blog/elevenlabs-promo-code-2026), [DevOpsCube](https://devopscube.com/elevenlabs-discount/) |
| Chatterbox (Resemble AI, open source) | **Free** | Yes (short reference clip) | Yes, **MIT licence** | Runs in this cloud container (CPU, slower), so no account or key is needed. Needs approval to allow `huggingface.co` (model download) + install the Python package. [Resemble](https://www.resemble.ai/best-open-source-ai-voice-cloning-tools/), [findskill](https://findskill.ai/blog/best-open-source-tts-2026/) |
| F5-TTS / XTTS v2 (open source) | Free | Yes | **No**: model weights are non-commercial (CC-BY-NC / CPML) | Not usable for a monetized channel. [codesota](https://codesota.com/guides/tts-models) |
| Hosted free tiers (various) | Free | Sometimes | **Usually no** (personal use only) and low character caps | [Fish Audio guide](https://fish.audio/blog/is-free-voice-cloning-really-free-2026-guide/), [scriptbyai](https://www.scriptbyai.com/best-free-ai-voice-cloning/) |
- 2026-11-21 · **ElevenLabs connector connected** (claude.ai connector, OAuth, no API key needed). Verified: plan **starter**, status active, 40,000 characters/month, 0/10 voice slots used. The connector can **generate speech** (`creative_generate_speech`) with any voice in the account and list voices. It **cannot create an Instant Voice Clone from a recording** (it only has "design a voice from a description"). So: the creator makes the clone once on elevenlabs.io (Voices → Add voice → Instant Voice Clone → upload sample), then Claude finds it with `creative_list_voices` and generates every Shorts voiceover through the connector.
- Budget: a 45–60 s Short ≈ 600–750 characters per take, and the connector defaults to 2 takes ≈ 1,500 characters. A week of 7 Shorts ≈ 10,000 of the 40,000 monthly characters.
- 2026-11-21 · Re-checked the connector's full node list: "voice-creation" = **Voice Design from a text description** (eleven_ttv_v3), not cloning from audio. Voice Changer, Isolator and TTS exist. **There is no Instant Voice Clone tool**, so even if the creator sends the recording to Claude, Claude cannot create the clone through the connector. The creator uploads the sample on elevenlabs.io once (or adds an API key, which was declined earlier).
- 2026-11-21 · **Clone created** by the creator (voice_id `pm90bpkUxKb7610rgiaR`). First use: SWAI-S001 voiceover, model eleven_v4, 2 takes (591 credits each; 40.6 s and 41.2 s). Audio check (ffmpeg): no clipping (peak −1.6/−1.2 dBFS), no silences > 0.7 s, LRA 3.0/3.7. Final mix normalised to ≈ −16 LUFS. Network: `elevenlabsusercontent.com` added to the environment's allowed hosts (approved 2026-11-21) to download generations.

---

# Character voice: GPT (custom clone, 2026-11-29)
The creator, 2026-11-29: "mai custom voice dunga for gpt". GEMINI's voice is decided later. CLAUDE uses the creator's clone above.

## Rules (same as above, plus the copyright checklist in `brand/characters.md`)
- The voice must be the creator's own or a person who has agreed to have their voice cloned for this channel. Never a celebrity, a YouTuber, or the real ChatGPT app voice.
- In ElevenLabs: Voices → Create voice → Instant Voice Clone → name `GPT` → the rights checkbox is ticked by the creator.
- Record the voice_id in `brand/characters.md` (GPT row) as soon as it exists.

## How to record (for whoever voices GPT)
- 1.5 to 3 minutes total, one file. Quiet room, no fan/AC, phone 20 to 30 cm from the mouth, same distance throughout.
- **Act the character the whole time.** The clone copies the energy of the sample. GPT is young, fast, loud, over-confident and happy. Smile while talking. A bit faster than normal speech.
- Keep it clean: no music, no effects, no filters, no other voices. Export the original file (m4a/wav/mp3).
- If someone else records it, they should be a different-sounding voice from the creator (CLAUDE already uses the creator's voice), so viewers can tell the characters apart.

### GPT sample script (≈2 minutes, read with a big grin)
> Hi! I'm GPT! And yes, I already know the answer. I don't know the question yet, but trust me, I know the answer.
>
> Okay, okay, let's go! Today's task is easy. Super easy. Fix a bug? Done. Build a website? Done. Write a song about a broken timer? Already done, twice!
>
> Absolutely! I love this. Give me the hardest problem you've got. Spreadsheets, code, emails, recipes, I do everything. Fast. Really fast. Like, faster than you can finish this sentence.
>
> Wait. Wait, wait, wait. What do you mean it's wrong? It can't be wrong. I was so sure! ...Oh. Oh no. Okay, fine, small mistake. Tiny. Nobody saw that, right?
>
> Gemini says I'm too confident. Claude says I should double-check. Double-check? Ha! Checking is for people who aren't me.
>
> Alright, here's a bonus tip nobody asked for! When your code doesn't work, turn it off and on again. When it still doesn't work, blame the internet. Works every time. Probably.
>
> Let's do this! Round one! Three, two, one, go! Yes! Yes! I'm winning! ...Am I winning? Someone tell me I'm winning!
>
> Thanks for watching! Smash that subscribe button, and remember: I'm always right. Except when I'm not. Which is never. Mostly.

## Music and sound effects (added 2026-11-24, creator: "music add kr as per the content and flow")
- Generated with the ElevenLabs connector (our own generations, no third-party tracks, so no Content ID risk). Files in `brand/audio/`:
  - `bed-gameshow.mp3`: 60 s instrumental bed, eleven_music_v2_5, 1 generation (900 credits). Whisper found no vocals.
  - `sfx/ding.mp3`, `buzzer.mp3`, `whoosh.mp3`, `drumroll.mp3`, `scratch.mp3`: eleven_text_to_sound_v3 (~17 credits each; the first of 4 variations used).
- Mixing (old `render_short.py`, removed 11 Dec 2026; spec `"music"`): bed looped at volume 0.22 (0.18 for long-form), ducked under the voice (sidechain compression), 1.2 s fade-out, loudnorm −14 LUFS. Auto SFX: whoosh on title/round cards, ding on score boards, ding (≥8/10) or buzzer (≤7/10) when a clip's score is said, drumroll on the final score. Per-scene override: `"sfx"` + `"sfx_at"`. No two ding/whoosh hits within 1.5 s.
- Applied to: S006, S008, S009, S003, S010, L001. **S001 and S002 have no music** (already uploaded): use them as the no-music comparison (HYPOTHESIS: music raises average % viewed; compare after 7 days).

---

## Local Free TTS Pipeline: Chatterbox-Turbo (added 2026-12-08, creator approved for English: "english audio thik hai")
- **Status by language (2026-12-08 creator review):**
  - **English (`ChatterboxTurboTTS`):** **APPROVED** for production. Clones all 4 existing character voices cleanly at $0.
  - **Hindi (`ChatterboxMultilingualTTS`):** **REJECTED** by creator ("hindi wali nhi sahi hai bhai koi bhi hindi natural nhi lagri hai"). Do **not** produce Hindi videos with `ChatterboxMultilingualTTS`; for any Hindi channel, evaluate native Indian-trained models (`AI4Bharat Indic-Parler-TTS`, `IndicF5`, or `Sarvam AI Bulbul`) first.
- **Why switched:** ElevenLabs Starter credits (`39,075`) ran down to `28`. Local `Chatterbox-Turbo` (`ResembleAI/chatterbox-turbo`, MIT licence) is **100% free, unlimited, offline, and commercial-YouTube safe**, and clones all 4 existing character voices (`Papa`, `GPT`, `Claude`, `Gemini`).
- **Environment:** Isolated venv `d:\practise\my-youtube\.venv` (git-ignored) with Python `3.12`, PyTorch `2.6.0+cu124` + `torchaudio`, and `chatterbox-tts==0.1.7` running on **NVIDIA GeForce RTX 3050 6GB Laptop GPU** (`~3.8–6.3s` per line).
- **Local Model Cache:** `d:\practise\my-youtube\.venv\hf_cache` (runs offline via `ChatterboxTurboTTS.from_local(...)`).
- **Script & Reference Clips:**
  - Generator CLI: `tools/chatterbox_gen.py` (automatically falls back to `perth.DummyWatermarker` if `PerthImplicitWatermarker` is `None` on Windows, and encodes 192 kbps MP3s via `soundfile` + `ffmpeg`).
  - Character references (`10–15 s` 24 kHz mono WAVs built from prior ElevenLabs generations) in `brand/audio/chatterbox-refs/`:
    - `papa.wav` (`14.91s`) — alias `p` / `papa`
    - `gpt.wav` (`11.68s`) — alias `g` / `gpt`
    - `claude.wav` (`10.92s`) — alias `c` / `claude`
    - `gemini.wav` (`12.05s`) — alias `m` / `gemini` (English)
    - `gemini_hi.wav` — natural Indian Hindi female reference (auto-selected when `--lang hi` + `gemini`; `gemini_in_alt.wav` younger bright alternate)

### How to generate voices for any video (Step-by-step)
1. **Single test line (English via Turbo / Indian Hindi via Multilingual):**
   ```powershell
   # English
   & "d:\practise\my-youtube\.venv\Scripts\python.exe" "d:\practise\my-youtube\tools\chatterbox_gen.py" --lang en --char papa --text "Your dialogue line here." --out "d:\practise\my-youtube\production\...\audio\p1.mp3"

   # Indian Hindi (always use Devanagari script so Hindi sounds natural Indian, not American)
   & "d:\practise\my-youtube\.venv\Scripts\python.exe" "d:\practise\my-youtube\tools\chatterbox_gen.py" --lang hi --char gpt --text "अरे पापा, टेंशन मत लो, कोई बबल नहीं." --out "d:\practise\my-youtube\production\...\audio\g1_hi.mp3"
   ```
2. **Full episode batch (recommended — loads model onto GPU once):**
   Create a JSON array (`[{"char": "papa", "lang": "en", "text": "...", "out": "...\\p1.mp3"}, ...]` or `"lang": "hi"`, optional `"cfg_weight": 0.22` for `papa`/`gemini` in Hindi to keep pronunciation clean Indian Hindi) and run:
   ```powershell
   & "d:\practise\my-youtube\.venv\Scripts\python.exe" "d:\practise\my-youtube\tools\chatterbox_gen.py" --batch-json "path\to\lines_batch.json"
   ```
   - **Hindi quality tip:** Write script lines in **Devanagari Hindi** (phonetically spell English words like `एआई`, `सौ बिलियन डॉलर`, `गूगल`), end sentences with `.` rather than `!`, and keep `cfg_weight` around `0.22–0.32`, `temperature ~0.65`, `repetition_penalty ~1.6` (these are the built-in `--lang hi` defaults in `chatterbox_gen.py`).
3. **Saved EN + HI Voice Samples:** Both English and Indian Hindi reference outputs for all 4 characters are saved permanently in `brand/audio/chatterbox-samples/` (`combined_4_voices_en.mp3`, `combined_4_voices_hi.mp3`, and individual `test_*.mp3` files).
4. **Render video as usual:**
   Run the episode render script (`production/shorts/render_character_short.py` or `render_character_long.py`). Loudness normalisation (`-14 LUFS`) and `faster-whisper` word-sync work identically on Chatterbox MP3s.
5. **YouTube disclosure rule stays unchanged:** Tick **"Altered content = Yes"** at upload since character voices remain synthetic/cloned.

