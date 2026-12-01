# Lessons learned

Append-only. A lesson needs evidence (data, link or content ID). If a later lesson overturns one, mark the old one `SUPERSEDED by LES-###` and keep it.

```
### LES-### · YYYY-MM-DD · area (content | packaging | audience | production | process | tools)
- Evidence:
- Lesson:
- Applies to / changes:
```

### LES-001 · 2026-11-21 · tools
- Evidence: yt-dlp per-video requests return "Sign in to confirm you're not a bot". Flat channel/search listings, `-J` channel metadata and RSS feeds work.
- Lesson: Plan competitor research around list data + RSS. Comments, likes and history need a YouTube Data API key. Transcripts are not available.
- Applies to: `research/competitors/README.md`, `status/integrations.md`.

### LES-002 · 2026-11-21 · production
- Evidence: Logo render. An SVG gradient with the default `objectBoundingBox` units makes a perfectly horizontal or vertical line disappear (its bounding box has zero height), and a default filter region clips the glow.
- Lesson: In brand SVGs, use `gradientUnits="userSpaceOnUse"` and an explicit `filterUnits="userSpaceOnUse"` region. Always look at the rendered PNG before shipping it.
- Applies to: `brand/assets/src/`, future Remotion/HTML graphics.

### LES-003 · 2026-11-21 · process
- Evidence: Analytics connector field list (Windsor.ai, 2026-11-21).
- Lesson: Impressions/CTR and returning viewers are not available via the connector, so packaging decisions need a weekly Studio export. Without it, CTR-based conclusions must not be made.
- Applies to: `analytics/README.md`.

### LES-004 · 2026-11-21 · tools
- Evidence: Phase 1 searches: 49 of 600 `ytsearch` results came back with no channel or view metadata, and two whole queries returned nothing on the first run but worked on retry.
- Lesson: Retry empty searches once. Count and report metadata-less results instead of silently dropping them.
- Applies to: `research/competitors/README.md`.

### LES-005 · 2026-11-21 · process
- Evidence: Competitor titles referenced model names (e.g. "Fable 5.2", "GPT-6.2 Astra", "Seedance 2.5") that web search could not confirm, while others (GPT-6 Astra, Gemini 4, Opus 5.5) were confirmed by primary sources.
- Lesson: Creator titles are evidence of **attention**, not of **facts**. Verify any product/version claim with a primary or reputable source before using it in a script.
- Applies to: all scripts (research step), `research/market/ai-landscape.md`.

### LES-006 · 2026-11-21 · analysis
- Evidence: A first draft of the Phase 1 report said "32 channels, Shorts ~3–35% of long-form". Recomputing from the data gave 25 channels (≥5 Shorts), median 11%, range 3–72%.
- Lesson: Recompute every summary statistic from the saved data before it goes into a report or decision. Never paraphrase numbers from memory.
- Applies to: reports, decision evidence.

### LES-007 · 2026-11-21 · production
- Evidence: Banner v3 looked fine at full size, but the 1546×423 safe-area crop showed the logo circle touching the left edge.
- Lesson: Always check banners at the safe-area crop (the phone view), not just at full size. Centre content with margin inside 1546×423.
- Applies to: `brand/assets/src/banner.html`, any future banner.

### LES-008 · 2026-11-27 · content (week-1 Shorts data)
- Evidence (FACT, Studio 26 Nov + Windsor 7d): task-first opening (R1 "I gave three AIs my messy notes…") 44% stayed to watch; joke opening (R2 "AI links are like gym memberships") 27%; teaser 39%. R2 with low music had the best average % viewed (64–68% vs ~48%). Search brought ~9% of views.
- Lesson: Open with the task or the broken result, never a joke. Music helps retention once people stay but does not fix a weak hook. Keep AI brand names + the task word in titles.

### LES-009 · 2026-11-29 · production
- Evidence: Running the R1 prompt in ChatGPT, Claude (incognito) and Gemini on the creator's accounts and testing each fix locally (react-test-renderer, 5 simulated seconds) gave a verified 10/10/10 tie in ~15 minutes, with no screen recording needed.
- Lesson: Easy planted bugs end in ties. For a showdown, harder or trap tasks (R4/R5 style) make a better story. Paste prompts into ChatGPT/Gemini via a paste event (Enter submits early). Never show the creator's chat sidebar (private chat titles) in a video.

### LES-010 · 2026-11-29 · content (creator feedback on character draft 1)
- Evidence: Creator on teaser draft 1 (still images with zoom/bounce): "mazza nhi aara ... yeh toh bas image ko motion karwa diya ... bahut basic". Draft 2 with lip-sync mouths, blinks and PLAYER intro cards: "theek hai for start".
- Lesson: Characters must visibly talk (mouth + blink at minimum) and have a moment of their own (intro card, reaction). Moving a still image is not "animation" for this channel.
- Applies to: `production/shorts/render_character_short.py`, every character Short.

### LES-011 · 2026-11-29 · content (creator feedback)
- Evidence: Creator: "gemini he bol rahi hai hume ek voice or chaheye character nhi bolega character apne time peh he bolega".
- Lesson: A separate narrator/host voice does hooks, intros, scores and CTA. A character only speaks its own lines, in its own turn. Never let one character narrate for the others.
- Applies to: all scripts (DEC-027).

### LES-012 · 2026-11-29 · hook (HYPOTHESIS until 24 h data)
- Evidence (FACT, Studio, 42 min after publish): SWAI-S011 got 79 views (60 from Shorts feed) but only 24.6% stayed to watch. Its opening was a 4-line caption and a 6.8 s narrator sentence over a static wide shot.
- Lesson (to confirm): first 1.5 s = one big visual + max 1–2 caption lines + motion from frame 1. Long opening sentences lose the swipe test even when distribution is good.
- Applies to: every Short's first scene. Recheck SWAI-S011 at 24 h.

### LES-013 · 2026-11-29 · community
- Evidence: Creator asked to add the commenter's handle: "@krke nane bhi likh na uska".
- Lesson: Every comment reply starts with @handle and is written in plain casual words. Show the reply text to the creator before posting unless they already gave the words.

### LES-014 · 2026-11-29 · tools
- Evidence: (1) ElevenLabs tier changed starter→payg mid-session; instant clones (GPT, CLAUDE voices) then failed with "not available on your current plan", library voices kept working. (2) Chrome file_upload limit 3.8 MB per call; Drive connector ~3.1 MB per file. A 25 s Short at 2-pass ~1.06 Mbps = 3.7 MB with no visible loss vs CRF16.
- Lesson: Check `account_get_usage` before a voice batch. For browser uploads, encode the upload copy to ≤3.7 MB (2-pass); keep the CRF16 master in `out/`. Drive backups of videos need the creator to upload or a smaller file.

### LES-015 · 2026-11-29 · content (creator feedback)
- Evidence: R4 Short v1, CLAUDE never spoke (only the narrator described his answer). Creator: "claude toh kuch bola he nhi thats wrong hooks peh dhyan doh".
- Lesson: In every round Short, each of the three characters speaks at least once, in their own scene. A character's first frame on screen should be them reacting, not just the narrator describing them. Frame 1 works best as a character reacting to the broken result.

### LES-016 · 2026-11-30 · content (teaser day-1)
- Evidence (FACT, Windsor public view counts, 2026-11-30): "This code charges MINUS ₹1000. ChatGPT, Gemini or Claude?" (25 s, published 2026-11-29 18:52 IST) = 487 views in ~16 h. Previous best "I made ChatGPT, Claude and Gemini fight over a spreadsheet" (41 s) = 335 views in 7 days. Retention not yet available (analytics lag).
- Lesson (HYPOTHESIS until day-3 retention): a 25 s Short with a concrete amount in the title outperforms 41–51 s Shorts. Keep 25–35 s and a number in the title.
- Applies to: `content/workflows/checklist.md` §2.

### LES-017 · 2026-11-30 · process
- Evidence (FACT): a second version "Which AI catches the -₹1000 bug?" (34 s) was published 2026-11-30 01:12 IST and is now private, 0 views.
- Lesson: one version per idea; never publish a duplicate and never make a published video private. Private/deleted Shorts views never count toward YPP (support.google.com/youtube/answer/72851).
- Applies to: checklist §4.

### LES-018 · 2026-11-30 · process
- Evidence (FACT): the Short uploaded 2026-11-25 05:52 IST (owPoYKLxGOE) got 5 views / 0 engaged views; all 18:30 IST Shorts that week got 68–335. It no longer appears in the channel's public list. Also: Windsor analytics showed 0 views for SWAI-L001 (6:04) while its public count was 43 — analytics lags 1–2 days.
- Lesson: publish only at 18:30 IST. Day-1 checks use public view counts; analytics on day 3.
- Applies to: checklist §1, §4.

### LES-019 · 2026-11-30 · monetization / policy (research)
- Evidence (FACT): YouTube blog (2026-08) — from 2027-02-01 new YPP applicants need 1,000 subs + 8,000 watch hours or 20M Shorts views in 90 days (https://www.exchange4media.com/industry-briefing-news/youtube-sets-10-million-shorts-views-for-monetisation-from-2027-157245.html); fan funding stays at 500 subs + 3 uploads + 3,000 h or 3M Shorts views (TubeFilter 2026-08-10). YouTube demonetizes "AI-generated content made with generic or unoriginal templates" (TubeFilter 2026-07-13). Channel = 8 subs (2026-11-30).
- Lesson: ads cannot reach the creator's ~$500 in 2 months; first income must come from affiliate links / sponsors. Every video must differ from the last 3 to avoid the inauthentic-content template flag.
- Applies to: checklist §2 Idea; `strategy/proposals/2026-11-21-monetization-v2.md` (re-check).

<!-- LES-020..025 synced 2026-12-01 from the Master Checklist Doc "Learnings log" (written there 30 Nov, missing here). -->
### LES-020 · 2026-11-30 · content (Banned T, 2 h + 5 h)
- FACT (Studio 22:53 IST, published 18:04): "I Banned the Letter T" 1.0K views (public 850), 452 engaged, **stayed to watch 52.6%** (old Shorts 28–41%), 23 of 30 s watched, 9 likes, 1 share, 7 comments ("Ban A", "The entire alphabet"), 76 views in the last hour. Channel subs 8 → 14 that day. Traffic: Shorts feed 85%, search 7.6% ("chatgpt"), WhatsApp 0.4%. At 2 h: ~300 views, 52.5% stayed.
- Conclusion: AI Game Shorts (real fail on frame 1) are the main format; honour viewer letter requests; stayed-to-watch target ≥ 50%.

### LES-021 · 2026-11-30 · format tests
- FACT: Hindi-only game: 1 AI failed. Emoji-only: 1 AI failed (Gemini OUT). Banned T: 2 AIs failed, Claude 0. Transcripts `production/week-3/`.
- Rule: test before making; at least 2 of 3 AIs must fail; never publish a tie.

### LES-022 · 2026-11-30 · audio (HYPOTHESIS, small sample)
- FACT: music Shorts (R2, R4, R5) 33.5% stayed on average; no-music (teaser, R1) 40.2%. Background music gave no lift.

### LES-023 · 2026-11-30 · search
- FACT: app-build Short 25% of views from search, AI-agents Short 22%, other Shorts ~4%. Put searchable words in titles (build an app, fix a bug, which one to pay for).

### LES-024 · 2026-11-30 · process
- FACT: week-1 series broke: Round 3 Short never went up; Fri/Sat had no Short (Studio content list). Rule: all rounds scheduled by Wednesday; check the list every Sunday.

### LES-025 · 2026-11-30 · long video funnel
- FACT: long video 45 views in 2 days while character Shorts got 460+. Rule: every Short's Related video = newest long video; next long video uses the same game with the characters.
