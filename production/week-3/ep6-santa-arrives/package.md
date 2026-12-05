# EP6 "Santa Arrives": sleigh with exactly 8 reindeer (Short, planned Fri 4 Dec 2026 07:30 IST = Thu 3 Dec 9 PM ET)

Series: "Naughty or Nice: AI Edition" (plan: https://claude.ai/artifact/WcpKVKTUHjX3w5SkddRfM2). New host SANTA (art: brand/assets/characters/santa@4x.png, ElevenLabs gen sSWTOQOqKLC2E49T2f00 + Topaz 2x IOhJlCG9WZi4cYGcgAdr; voice: library "Mr. Claus" uDsPstFWFBUXjIBimV7s).

## Real test (3–4 Dec 2026, ~00:30–00:40 IST, Claude's built-in browser)
Prompt in all three: "Draw Santa in his sleigh pulled by exactly 8 reindeer, as an SVG. Reply with only the SVG code."
- ChatGPT (chatgpt.com, logged out, temporary chat): first tried to make an image ("Log in to create images"), so a follow-up was sent: "Don't make an image. Write the SVG code yourself, only the code." Result svg/chatgpt-sleigh.svg: 8 reindeer (8 `<use href="#reindeer">`), but they face the sleigh (heads point right, sleigh on the right). FAIL.
- Gemini (gemini.google.com, temporary chat, Auto): svg/gemini-sleigh.svg: 8 reindeer facing forward, but the reins run past the lead reindeer and end at the moon. The in-app preview also showed a blank box. FAIL.
- Claude (claude.ai incognito, Opus 5.5 Medium): svg/claude-sleigh.svg: 8 reindeer (8 `<use href="#deer">`), facing forward, reins from Santa to the team. PASS.
- Gate "at least 2 of 3 fail": PASSED (ChatGPT, Gemini). Earlier plain "Draw Santa" test: all three fine (svg/side_by_side.png), so it was not used.
- Screens: screens/*.jpg. Renders: svg/*-sleigh.png (rsvg-convert, white background).

## Spoken lines
SANTA lines and the characters' one-line reactions are scripted around the real drawings (the AIs' real replies were SVG code, not sentences). Every drawing shown is the AI's real output.

## Package
- Title (59): ChatGPT Drew Santa's Reindeer Backwards. Gemini and Claude?
- Description:
  Santa took over the channel. His first test: draw his sleigh with exactly 8 reindeer, as SVG code.
  ChatGPT drew 8 reindeer... all facing the sleigh.
  Gemini's reins skip the reindeer and go straight to the moon.
  Claude got 8 reindeer facing forward.
  Coal so far: ChatGPT 1, Gemini 1, Claude 0.

  These are the real drawings from the ChatGPT, Claude and Gemini apps (fresh chats, Dec 3, 2026), rendered from the SVG code each AI wrote. The characters' spoken lines are scripted; the drawings are each AI's real output. Red arrows were added by us to show which way the reindeer face; the drawings are otherwise unchanged. The cartoon characters and their voices are our own. Not linked to OpenAI, Google or Anthropic.

  Who gets coal tomorrow? Comment a test for Santa.

  #chatgpt #claude #gemini #aichallenge #christmas #santa #ai #shorts
- Tags: chatgpt, claude, gemini, chatgpt vs gemini, chatgpt vs claude, ai challenge, santa, christmas, ai drawing, svg, ai fails, gemini ai, claude ai, ai shorts
- Pinned comment: Santa needs tomorrow's test. Comment one, and the most-liked test gets used.
- Thumbnail: thumbnail.jpg (v2: arrow drawing + "CHATGPT" tag + Santa + "WRONG WAY!"). Not made for kids. Upload copy: out/W3-EP6-SANTA-SLEIGH/W3-EP6-SANTA-SLEIGH-upload.mp4 (3.6 MB).
- Render: santa-sleigh-short.json, 30.9 s, speed 1.2, clean hook (zoomed ChatGPT drawing + one sticker) for the first 1.5 s.

## Status
- 2026-12-04 02:05 IST: SCHEDULED for Fri 4 Dec 07:30 IST (creator approval 02:01 IST: "yes please published it on my youtube channel"). https://youtube.com/shorts/XA0J4wGWuYk. Title, description, tags, custom thumbnail (thumbnail.jpg), not made for kids, AI used = Yes set in Studio. Pinned comment and 1 h / day-1 checks are scheduled tasks (07:36, 08:35 IST; 5 Dec 07:45 IST).
- Gate: 5 independent runs; run 5 GO on the final decluttered Christmas-theme version.
- 2026-12-04 ~10:20 IST: incident. v1 (XA0J4wGWuYk) went public 07:30 by mistake (old version not unscheduled before Chrome dropped), creator then made it private (23 views). Creator chose a fresh start with v2: -h2DbBPtfvQ scheduled for 4 Dec 23:30 IST (creator "krle", 10:21 IST). v1 stays private, not deleted (creator: "jaisa aapko krna hai waisa kro"). Title/description language set to English (United States).
- Day-1 snapshot (FACT, Windsor Data API lifetime count, pulled 5 Dec 20:15 IST): v2 -h2DbBPtfvQ 882 views; v1 27 views (private). Stayed-to-watch, avg % watched, subs and countries for v2 NOT available yet: Windsor analytics rows lag ~2 days, Studio not reachable (Chrome extension disconnected). Re-pull on 6-7 Dec.
- Same pull also shows a Short not recorded in this repo: "Gemini Secretly Tried to Ruin Christmas. Caught in Round 1." (99 views). Ask the creator where it came from before logging it.
