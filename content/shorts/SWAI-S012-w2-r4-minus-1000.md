---
id: SWAI-S012
format: short
topic: "Week 2 Round 1 (task R4): hidden bugs, the -₹1000 price. Character format."
segments: [DEV, SWE, STU]
pillar: "Discover (DEC-010 proposed)"
objective: reach
hypothesis: "Frame 1 = terminal showing -1000 with a 2-line caption keeps more viewers than SWAI-S011's heavy opening (LES-012)."
title: "My code charges MINUS ₹1000. Did ChatGPT, Claude or Gemini catch it?"
hook: "My code charges a customer minus one thousand rupees."
production_status: PACKAGED
approval_status: PROPOSED
publish_date: "2026-11-30"
video_url: ""
experiments: []
created: 2026-11-29
updated: 2026-11-29
---

## Research / test
- Real test run 2026-11-29 ~19:45 IST, same prompt, fresh chats, default models: results in `production/week-2/scores.md` (R4 section). 10/10/10 tie. Jest checks in `production/week-2/r4-results/tests/`.
- Screenshots used on screen (no sidebars): `production/week-2/r4-results/*.jpg`.

## Production
- Spec `production/week-2/r4-short/r4-30nov.json`, renderer `production/shorts/render_character_short.py`, audio `production/week-2/r4-short/audio/`.
- Voices: narrator Tyler (DEC-027), GEMINI Annika (new line "I was being thorough."), GPT reused line "Easy! I'll win all five. Absolutely!" (creator choice: reuse old GPT/CLAUDE lines while clones are blocked).
- Output: `out/W2-R4-30NOV/W2-R4-30NOV.mp4` (31.2 s, CRF16), upload copy `upload.mp4` (3.5 MB, 2-pass), subtitles `W2-R4-30NOV.en.srt`.

## Packaging (proposed)
- Title: My code charges MINUS ₹1000. Did ChatGPT, Claude or Gemini catch it?
- Description: Same prompt, three AIs, one try each. Two planted bugs: exactly ₹1000 gets no discount, and quantity -2 gives a negative price. I ran every AI's tests with Jest. Result: 10/10/10. Independent comparison. Not affiliated with or endorsed by OpenAI, Google or Anthropic. The animated characters are original. #chatgpt #claude #gemini #javascript #coding #shorts
- Pinned comment: "Be honest: do you read AI-written tests, or just check they pass?"
- AI use: No (animated, see brand/characters.md). Not made for kids. Related video: SWAI-L001. Subtitles: SRT.
- Slot: Mon 30 Nov ~18:30 IST (needs creator approval).

## Performance
- _After publish._
