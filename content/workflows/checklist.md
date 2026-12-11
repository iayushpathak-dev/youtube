# Master Checklist (every YouTube task starts and ends here)

Created 2026-11-30 at the creator's request: "kuch bhi kaam hoga YouTube mein, aap hamesha checklist pe jaogi... phir chizein banaogi... test karogi... phir publish... ek din ke baad analyse karke checklist update karogi."

**Rule 0: one checklist (Ayush, 11 Dec 2026).** The Doc https://claude.ai/artifact/3aAHrA4hHYJADMfBJgKceC is the master checklist. This file is its exact copy, so a session on the laptop or in Antigravity reads the same rules.

- Any rule added, changed or removed goes into both on the same day, in the same session: the Doc first, then this file (commit and push). Work is not done until both match.
- Before any YouTube task, open the Doc. If this file differs, the Doc wins and this file is fixed first.
- If anything else (an older section, memory, chat, a branch) disagrees with the Doc's Playbook, the Playbook wins and the older line is fixed the same day.

## From 1 Jan 2027: one real video a week (Ayush, 11 Dec 2026, DEC-033)

Quality, not quantity. This replaces daily Shorts and the scripted story series from 1 Jan.

- **One video a week, about 5 minutes, at the best quality we can make.** Shorts are cut only from that week's video, never made separately.
- **Real work, not scripts.** Each video builds or does something real: a real project built with AI, a real AI tool made and used, or learning a real AI skill step by step. What is shown on screen really happened. Every video lives up to the channel name, AI Made Usable: the viewer ends it able to use AI for something real themselves.
- No scripted satire or invented AI replies (like the AI Bubble, Secret Santa, Toy Strike and Shopping War series).
- **Until 31 Dec:** everything already made is published, following the 30-day plan https://claude.ai/artifact/VEhjqBJnWNnPAZdTRLWBe2 (rescheduled 11 Dec: Christmas series out by 25 Dec, AI Bubble Part 2 and its Shorts 25-31 Dec). Nothing new is made for December.

> Note 2026-12-11: the sections below are older than the Doc and are being brought in line with it. Until that is done, read the Doc's Playbook first.
Evidence for every rule lives in `learning/lessons.md` (LES-###). A rule without evidence is marked HYPOTHESIS.

## 1. Workflow (no step skipped)

1. **Open this checklist first.** Read it plus the newest lessons before any idea, script, voice or edit.
2. **Make** against section 2.
3. **Test**: watch the full render and run the gate in section 3. One unticked box = back to editing.
4. **Publish/schedule** at 18:30 IST per section 4 (the creator has given Claude full channel access).
5. **+1 hour**: public, processed, captions, views moving.
6. **+24 hours (day-1 analysis)**: views, engaged views ÷ views, avg % viewed, subs, shares. Compare with the last 3 videos, the best video, and trending videos in our niche. Analytics lags 1–2 days: use the public view count on day 1, re-check analytics on day 3.
7. **Update**: add a LES-### to `learning/lessons.md`, then turn it into a rule here (and in the mirror).

Weekly (Saturday, before making next week): review the week, research trending AI-comparison Shorts, update rules.

## 2. Before making

**Idea**
- [ ] A real problem viewers face, with a right answer they can check.
- [ ] Different from the last 3 videos (task, setting, ending), so the channel never looks templated (LES-019).
- [ ] Harder or trap task, so the result is not a tie (LES-009).
- [ ] Results are real: Claude runs the prompt in ChatGPT, Gemini and Claude itself and uses the real answers (LES-009). Never show the creator's chat sidebar.
- [ ] Any model/version claim (e.g. "GPT-6.2") verified with a primary source (LES-005).

**Title**
- [ ] Brand names + fight/catch framing + the task word (LES-008).
- [ ] A concrete number or amount ("MINUS ₹1000") (LES-016).
- [ ] Simple English, under 60 characters.

**Hook (first 1.5–2 s)**
- [ ] Frame 1 = a character reacting to the broken result. No intro, no setup, no joke opening (LES-008, LES-015).
- [ ] One big visual, max 1–2 caption lines, motion from frame 1 (LES-012).
- [ ] No long narrator sentence at the start (LES-012).

**Script**
- [ ] 25–35 s. Never over 35 s (week-1 data; supersedes the 45–60 s in `shorts.md` for character Shorts).
- [ ] Characters introduced in their own words inside the action.
- [ ] GPT, GEMINI and CLAUDE each speak at least once in their own scene (LES-015). Narrator only for hook, scores, CTA (DEC-027, LES-011).
- [ ] No dead air (0.10 s between lines).
- [ ] Ending loops or asks one question for comments; one share-trigger line.

**Look and sound**
- [ ] Characters from `brand/assets/characters/` (locked look), visibly talking: mouth + blinks + their own moment (LES-010).
- [ ] **All English audio/voices generated locally for free (DEC-032):** use `.venv\Scripts\python.exe tools/chatterbox_gen.py --lang en` cloning `brand/audio/chatterbox-refs/{papa,gpt,claude,gemini}.wav` (approved for English; samples in `brand/audio/chatterbox-samples/`). Do **not** spend paid ElevenLabs credits, and do **not** use `ChatterboxMultilingualTTS` for Hindi production (rejected as unnatural; use a native Indian TTS for Hindi). Keep character voice assignments per `brand/characters.md` and `brand/voice-clone.md`.
- [ ] Fonts/sizes per `brand/visual-guidelines.md`; stickers, no emojis.
- [ ] Speed ~1.15x (creator, from week 2). **Gap: renderer is at 1.08x** in `shorts.md` — fix before the next render.
- [ ] Music/SFX original (synthesized), nothing copyrighted.

## 3. Before publishing (quality gate)

- [ ] Frame 1 shows the mistake/result and is clear with sound muted.
- [ ] ≤ 35 s.
- [ ] All three characters speak; mouths match lines.
- [ ] No gap, freeze or silence.
- [ ] Every answer shown is the AI's real answer; the winner is correct.
- [ ] Captions on and match the audio.
- [ ] Title, description, pinned comment in simple, clear language.
- [ ] Speed, fonts, layout, stickers per spec.
- [ ] Nothing copyrighted.
- [ ] Upload copy ≤ 3.7 MB for browser upload; CRF16 master kept in `out/` (LES-014).
- [ ] Assets backed up to the week's Drive folder; content item file updated in `content/`.

## 4. Publishing and after

- [ ] One Short per day, public at 18:30 IST. Never several uploads within a few hours (LES-018).
- [ ] Never make a published video private, never delete it, never post a second version of the same idea (LES-017).
- [ ] Long video: processing finished before publish time.
- [ ] Comment replies start with @handle, plain casual words (LES-013).
- [ ] +1 h and +24 h checks (section 1). Write the result into the item's *Performance* section.

## Change log
| Date | Change | Why |
|---|---|---|
| 2026-11-30 | Created from LES-005..019 and the creator's rules | Creator asked for one checklist that every task follows |
| 2026-12-08 | Updated Look and sound voice step to local `tools/chatterbox_gen.py` (English + Indian Hindi) | Switched off paid ElevenLabs credits to free local CUDA Chatterbox (DEC-032) |
| 2026-12-11 | Rule 0: the Doc is the master, this file is its copy, every change goes into both the same day | The two checklists had drifted apart (Ayush, 11 Dec) |
| 2026-12-11 | From 1 Jan: one ~5 min real video a week, Shorts only from it; until 31 Dec publish everything made (DEC-033) | Ayush: quality, not quantity; real projects and AI tools, not scripted stories |

## AI Game Shorts (main format from 30 Nov 2026)
Mirror of the Master Checklist doc section; evidence in reports/research/2026-11-30-research-and-data.md and production/week-3/.
1. Test before making: same rules + questions in ChatGPT, Claude, Gemini (temporary/incognito chat, default model, one question at a time); save transcripts word for word before leaving the page; check replies by script; at least 2 of 3 AIs must fail, else change rule/questions and retest; never publish a tie.
2. Make: frame 1 = funniest fail in the chat card + rule sticker; only real replies, banned letter in red; characters voice only their own real replies; lives scoreboard at start and end; 25-32 s, speed 1.2; end "Which letter should I ban next?".
3. Package: title "I Banned the Letter X. [what the funniest AI did]." (<60 chars, no emoji); description story + real-replies disclosure + comment question; hashtags #chatgpt #claude #gemini #aichallenge #chatgptfunny #chatgptvsgemini #ai #shorts; ~14 tags; custom thumbnail; not made for kids; upload copy <3.7 MB; pinned comment right after public; captions burned in + auto-captions on; Ayush shares in 5-10 WhatsApp groups in the first hour.
Theme + banter (Ayush 30 Nov): use the "game" theme (spec "theme": "game", "banned": "X"); the winner (usually Claude) gets 2-3 real replies plus 1-2 short written reactions that also avoid the banned letter; written reactions never go inside chat cards, the description says chat cards are real replies.
Do not: Hindi-only or emoji-only games; letters PROMPT PANIC used (I, C, E, A) without a new twist; any day/time CTA that does not match the real schedule.
Next: Tue 1 Dec "I Banned the Letter O" (backup N), plan in the research book section 16.

## First-hour log (Shorts, +1 h checks)
| Date (IST) | Video | Check | Numbers (FACT, source) | Note |
|---|---|---|---|---|
| 2026-12-01 16:36 | S014 Banned A (IM3chmGYl_k), scheduled 16:30 | +6 min | Still **private**: Windsor 11:04 UTC privacy_status=private, 6 views (owner), 0 likes, 0 comments; youtube.com watch page "Video unavailable" | Schedule may still be 18:30 or failed; Ayush notified. Pinned comment NOT posted: Windsor has no top-level comment/pin action, built-in browser is signed in to @ayushpathak3500 (no channel access, Studio 403), Chrome extension offline. Re-check set for 18:40 IST. |
| 2026-12-01 16:36 | S013 Banned T (A_S5etJ3H1A), comparison baseline | ~22 h | 1,258 views, 11 likes, 9 comments (Windsor lifetime counters); earlier: 1.0K views, 52.6% stayed, 9 likes at 5 h (Studio) | "Stayed to watch" is not in Windsor; needs Studio. |
| 2026-12-01 18:44 | S014 Banned A (IM3chmGYl_k), went public **17:00 IST** (11:30:01 UTC, not 16:30) | +1 h 44 min | 411 views, 4 likes, 3 comments (Windsor 13:13 UTC + watch page 411 views). Comments: channel CTA comment posted 17:07 IST by @aimadeusable (Ayush, with @nihalmakwana19 shout-out); 1 viewer comment (@Here.crazysee, praise for the animation) already has 1 reply. | vs Banned T: T had 1.0K views / 9 likes at 5 h; A is at 411 / 4 at 1.7 h. HYPOTHESIS: on a similar pace, recheck at +24 h. Stayed-to-watch needs Studio (not in Windsor). Pin status not verifiable from here. |

## Synced from the Doc mirror (2026-12-01)
These rules were added in the Doc on 30 Nov and were missing here. Evidence: LES-020..025.

**AI Game Shorts, extra Make rules**
- [ ] If a viewer asked for this letter: "REQUESTED BY @name" on screen in the first 3 s and in the description.
- [ ] Before the ending question, one line "Tomorrow I ban the letter X." only if that video is really planned for tomorrow.
- [ ] Target from the 30 Nov baseline: stayed to watch ≥ 52.6%, average watched ≥ 75%. Below that, the hook goes back to editing.

**First hour after publishing**
- [ ] Reply to every comment within the first hour; heart letter suggestions. Show the reply text to Ayush first.
- [ ] Ayush shares in 5–10 WhatsApp groups (30 Nov: WhatsApp gave only 0.4% of views).
- [ ] At 1 h and 5 h: views, stayed to watch, likes, subs. Compare with Banned T (1.0K views, 52.6% stayed, 9 likes at 5 h).

**After publishing**
- [ ] +2 h: Studio > Engagement > "Stayed to watch". Target ≥ 50%; under 45% = stronger frame 1 next time.
- [ ] +2 h: views curve still rising? Flat = write down what differed from Banned T.
- [ ] Day 1: average % watched and the exact second the retention graph drops; fix that moment in the next video.
- [ ] Every Short's Related video = the newest long video.
- [ ] Next long video uses the same game with the characters (e.g. 5 banned letters, 5 rounds).
- [ ] Keep it a series: next letter from the most-liked comment, and the video says so ("You picked X").

**Also**: check the news for a fresh angle (new model/update) for the hook; a character says the hook line in the first 2 s.
