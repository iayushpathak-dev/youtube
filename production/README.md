# Production tools

- `shorts/render_character_short.py SPEC.json`: renders a character Short (1080x1920) from a JSON spec. Output: `out/<ID>/` (git-ignored).
- `shorts/render_character_long.py SPEC.json`: renders a character long video (1920x1080) with an end screen and `.srt`.
- Voices: `tools/chatterbox_gen.py` (free local Chatterbox, English). Specs live next to each episode in `production/week-*/`.
- No AI video generation for character animation.

Removed 11 Dec 2026 (old motion-graphics pipeline, replaced by the character renderers): `render_short.py`, `words.py`, `shoot.js` and the `SWAI-*.json` specs. They are still in git history.
