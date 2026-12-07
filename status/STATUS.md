# Project status

**Channel:** AI Made Usable (@aimadeusable), renamed from ShippedWithAI on 2026-11-21 (DEC-017).

**Last updated:** 2026-11-21 · **Phase:** 2, **Launch week production**: The AI Showdown (DEC-019). Long-form SWAI-L001 (~8–9 min, game show, jokes) on Tue 2026-11-24 19:30 IST + 7 Shorts cut from it (S001 Sun 11-22 → S010 Sat 11-28). Scripted, awaiting the creator's review + recording (test **Sunday**).

## Update 2026-11-29 evening
- **Characters recorded** (DEC-024): GPT, GEMINI, CLAUDE + narrator, from the creator's ElevenLabs flow `dbpZ9LLhfBGuGvOCm56y`. Spec, prompts and prompt rules: `brand/characters.md`.
- **Week 2 character scripts**: Character intro Short, Roast Battle Short, R1 character lines (`production/week-2/week-2-scripts.md`, top section).
- **Voices set**: CLAUDE = creator, GPT = `ac8mWqm1ZDpHX0WWg7Ca`, GEMINI = Annika `j08RBkJwvXYv5AZ961JE` (`brand/characters.md`).
- Next: creator adds `brand/assets/characters/cast-sheet-v1.png` (download from the flow). Approve DEC-026 (intro first, week shifts a day). Decide the narrator voice.

## Update 2026-11-29 (this supersedes older "pending" items below where they conflict)
- Week 1 published (teaser 11-23, R1–R5 11-24..11-27, long video premiered Sat 11-28). Week-1 data and learnings: `learning/lessons.md` LES-008, `production/week-2/learning-log.md`.
- Week 2 kit, scripts, planted-bug files, recording brief: `production/week-2/`. R1 test run done 11-29 (10/10/10 tie, `production/week-2/scores.md`).
- **New rule DEC-024: animated character videos only, characters introduced first.** R1 motion-graphics Short uploaded as a **private draft only (not scheduled)**, to be remade with characters.
- DEC-025: one voice per character; waiting for 2 more ElevenLabs voice IDs.
- **Blockers:** ~~character spec~~ (recorded); ~~cast sheet PNG~~ (added 29 Nov); ~~voice IDs~~ (set); Chrome extension disconnects often (Studio tasks), Windsor data lags 1–2 days.
- Pending on the channel (needs Chrome): pin R3 + final-scores comments, link Shorts to long video, fix R5 pinned comment time.

## Channel state (FACT, Windsor.ai, 2026-11-21)
0 subscribers · 0 public videos · 0 views · About description empty. Brand v2 files ready in `brand/assets/` (v1 archived). Not yet uploaded.

## Done
- 2026-11-19 · Tooling declared (yt-dlp, Remotion, HyperFrames) and channel profile written.
- 2026-11-21 · Logo + banner v1 (DEC-005). Initial AI-coding search scan. Draft 3-month revenue plan (DEC-007).
- 2026-11-21 · Windsor.ai YouTube connector linked by the creator. Baseline analytics recorded.
- 2026-11-21 · Project knowledge system initialised (DEC-004). PR #1 merged into the default branch `claude/gifted-gates-6r6omc`.
- 2026-11-21 · **Phase 1 research completed:** `reports/research/2026-11-21-phase-1-research-report.md`.
  - 34-channel competitor deep dive + 24 segment searches (`research/competitors/`).
  - Market landscape across all areas with sources (`research/market/ai-landscape.md`).
  - Segments validated and prioritised (`research/audience/`).
  - Opportunities OPP-006..015 (`research/opportunities.md`).
  - Packaging patterns (`strategy/seo-packaging.md`).
  - Banner v2 proposal (`brand/assets/proposals/banner-v2.png`).
  - Monetization v2 proposal (`strategy/proposals/2026-11-21-monetization-v2.md`).
  - Decisions DEC-011..016 proposed. Lessons LES-004..006.
- 2026-11-21 · **Brand identity v2 final** (DEC-005/006 approved by the creator): new logo, banner, watermark, About text + keywords. Awaiting upload.

## Pending approvals (see `status/decisions.md`). Phase 2 is blocked on the first five.
| ID | Topic | Claude's recommendation |
|---|---|---|
| DEC-010 | Content pillars + weights | Build 35 / Automate 30 / Discover 25 / Ship 10 |
| DEC-011 | Segment priority | Primary PRO, BEG, BIZ |
| DEC-016 | Launch formats | Masterclass / Clearly Explained + build / honest experiment / monthly course. No daily news. |
| DEC-012 | Shorts cadence (would change DEC-002) | 3–4/week for 8 weeks, then review |
| DEC-015 | Monetization v2 (supersedes DEC-007) | Approve the direction |
| DEC-014 | Research access (API key, hosts, Studio export) | Approve |
| DEC-009 | Weekly research/analytics session | Start when publishing starts |

## Pending tasks
| # | Task | Owner | Blocked by |
|---|---|---|---|
| T1 | ✅ Week 1 calendar + scripts (L001, S001–S007) | Claude | done 2026-11-21 |
| T7 | Approve/edit the week-1 scripts | Creator | — |
| T8 | **Sunday 11-22:** record the AI Showdown test (protocol in SWAI-L001) + voice for S001 (clone or phone) | Creator | T7 |
| T9 | Edit L001 + Shorts, graphics, captions, thumbnail B (with the creator's photo) | Claude | T8 (recordings), T4 |
| T10 | Upload + schedule each video in Studio | Creator | T9 |
| T2 | In YouTube Studio: change the display name to **AI Made Usable** (handle @aimadeusable ✅ done), upload logo/banner/watermark, paste About + keywords (`brand/channel-profile.md`) | Creator | — (approved 2026-11-21) |
| T3 | Voice clone: ElevenLabs connector ✅ connected (Starter). The creator creates the **Instant Voice Clone** once on elevenlabs.io from the 2-min sample (`brand/voice-clone.md`). Claude then generates the Shorts voiceovers via the connector | Creator → Claude | creator's clone |
| T4 | `npm install` Remotion/HyperFrames when production starts | Claude | Phase 2 |
| T5 | Decide the daily/regular Shorts publish time | Creator | DEC-012 |
| T6 | Next competitor pass: comments/hooks, Hindi channels, thumbnails at scale | Claude | DEC-014 (API key) for comments |

## Blockers / missing access (detail: `status/integrations.md`)
- YouTube per-video data (comments, likes, transcripts) blocked by the bot check → DEC-014.
- Google Trends, Reddit and Hacker News blocked by the network policy → DEC-014.
- No impressions/CTR/returning viewers via the connector → weekly Studio export.
- No TTS/voice clone → DEC-013/008.
- Upload/scheduling is manual (the creator).

## Branch
The working branch is `claude/adoring-pasteur-aywagg`. The repo's default branch is `claude/gifted-gates-6r6omc` (no `main`). PR #1 merged. Phase 1 work is on the working branch. Merging needs a new PR when the creator asks.

## 2026-11-29 17:40 IST: teaser production
- FACT: 7 teaser voice lines generated in ElevenLabs flow dbpZ9LLhfBGuGvOCm56y (eleven_v4, 2 takes each, ~776 credits). Take 1 of each pinned as audio nodes "Teaser L1..L7" (total 26.4s).
- FACT: ElevenLabs plan = Starter, ~9.8k of 40k credits left (account_get_usage, 2026-11-29). Seedance 2.5 lip-sync shot estimate: 6s 720p = 16,806 credits, 6s 480p = 7,814 credits. A full 7-shot animated teaser does not fit the plan.
- Video nodes "Teaser S1 GEMINI -1000" (720p) and "(cheap test)" (480p) are wired (cast sheet as reference image + L1 audio), NOT run.
- ~~BLOCKER~~ resolved 17:40–17:50 IST: no upgrade (creator), still + motion render; files downloaded and stored (see below).
- 2026-11-29 17:40 IST, creator: "nhi abhi nhi upgrade krna bro chala lega tu 9.8k se is week". No ElevenLabs upgrade. Week 2 budget plan: ElevenLabs for voice only, 1 take per line, no video generations; video = local still + motion render. Estimate: Shorts lines ~1.5k credits, long video narration ~5.5k (≈1 credit/char/take, observed today), ~2.5k buffer. Credits reset ~22 Dec.
- 2026-11-29 17:50 IST: cast sheet + 7 teaser MP3s downloaded (Chrome, creator's ElevenLabs account) and staged. Cast sheet and 3 transparent cutouts committed to `brand/assets/characters/` (GPT hoodie logo-like emblem replaced with a lightning bolt). Backup in Drive: Week 2 - Coding Showdown → `3 - Characters (cast sheet + cutouts)` and `4 - Teaser 29 Nov (character voices)` (MP3s live in Drive, not git). ElevenLabs balance after voices: 8,855 credits.
- Next: render the 25s teaser with `render_short.py` (character mode), show the creator, then upload only after approval.
- 2026-11-29 18:05 IST: teaser draft 1 rendered: `out/W2-TEASER-29NOV/W2-TEASER-29NOV.mp4` (24.5s, 1080x1920, 9.5 MB). New free renderer `production/shorts/render_character_short.py` + spec `production/week-2/teaser/teaser-29nov.json`. New theme "Sticker Stage" (fonts in `brand/fonts/`, OFL). Characters upscaled 4x (EDSR). Sent to the creator for review. NOT uploaded/scheduled (needs approval).
- Drive upload of the MP4 failed: connector limit ~3 MB per file. The creator saves it from chat to Drive `2 - Final edits` after approval.
- 2026-11-29 18:10 IST, creator on draft 1: "mazza nhi aara ... anime character bolna chaheye ... introduce karao ... hooks peh dhyan doh ... bahut basic". v2 made: intro format (GEMINI introduces herself, GPT and CLAUDE with PLAYER 1/2/3 cards + stat bars), lip-sync mouths (3 shapes from the voice loudness) + blinks drawn on the 4x art (`brand/assets/characters/face-rig.json`), hook header "3 AIs · 5 CODING TRAPS · 1 WINNER". Output `out/W2-TEASER-29NOV-v2/W2-TEASER-29NOV-v2.mp4` (26.7s). Spec `production/week-2/teaser/teaser-29nov-v2.json`. GPT chest panel at 4x redrawn (clean bolt, aglets).
- BLOCKER (FACT, 18:10 IST): ElevenLabs account tier changed from `starter` to `payg` between 17:40 and 18:10 (account_get_usage). New TTS with the instant clones (GPT `ac8mWqm1ZDpHX0WWg7Ca`, CLAUDE `pm90bpkUxKb7610rgiaR`) now fails: "Instantly cloned voices are not available on your current plan". Annika (library voice, GEMINI) still works. v2 reuses existing GPT/CLAUDE takes. The creator must check the ElevenLabs subscription. Claude only clicked "Remind Me Later" on an upgrade popup.
- 2026-11-29 18:22 IST creator: v2 "theek hai for start", asked if it will work. 18:23: wants a separate narrator voice, characters speak only in their turn. Teaser v4 made (`production/week-2/teaser/teaser-29nov-v4.json`, `out/W2-TEASER-29NOV-v4/`, 24.95 s): narrator hook first, PLAYER 1/2/3 intros, CTA. Narrator = Tyler (library voice, DEC-027 PROPOSED). Analysis: `reports/research/2026-11-29-character-format-analysis.md`. Round reorder proposed (DEC-028). ElevenLabs credits used today after 17:40: ~800.
- 2026-11-29 ~18:52 IST: **SWAI-S011 published** (creator approval 18:47 "Ok upload kro…"): https://youtube.com/shorts/voaWqqi-bw4. Title, description with disclaimer, AI-use = Yes, English subtitles, related video = SWAI-L001, pinned comment. Studio snapshot same time: 8 subscribers, 997 views / 28 days.
- Next: pull 24 h data (Studio viewed-vs-swiped is creator-only). Round 1 Short for 30 Nov needs DEC-027/028 answers + ElevenLabs plan fix for GPT/CLAUDE voices.
- 2026-11-29 ~19:50 IST: R4 test run in Chrome on ChatGPT / Claude (incognito) / Gemini: 10/10/10 tie, verified with Jest (scores.md). Round-1 Short SWAI-S012 rendered (31.2 s) with real screenshots + terminal hook. PROPOSED for Mon 30 Nov ~18:30 IST, waiting for creator approval.
- 2026-11-29 ~20:08 IST: SWAI-S012 (Round 1, -₹1000 bug, v2) **scheduled** for Mon 30 Nov 19:00 IST: https://youtube.com/shorts/Znl7ItOR29g (creator approval 20:03). Subtitles + related video set. Pinned comment will be posted by a scheduled task at 19:03 IST (comments need the video to be public). Teaser SWAI-S011 at 20:08: 144 views, 3 comments.
- 2026-11-29 20:11 IST: creator shared an ElevenLabs **credit note** ₹10,280.16 (DCXWMIRD-0002-CN-01, for invoice DCXWMIRD-0002, memo "Subscription cancellation due to unpaid invoices"). FACT: ₹8,712 × 1.18 GST = ₹10,280.16, which matches Pro monthly ($99 ≈ ₹8,712) + GST (HYPOTHESIS that the invoice was a Pro upgrade). An unpaid invoice → subscription cancelled → account on Pay as you go (subscription page, 20:12) → instant clones blocked. A credit note cancels the invoice, it is not a charge. Claude only clicked "Remind Me Later" on the Creator upsell popup this session. Creator to check bank/card for any debit; cheapest plan with Instant Voice Cloning = Starter (subscription page 20:12: ₹528/mo monthly, ₹440/mo annual).
- 2026-11-29 ~20:18 IST: Drive "Week 2 - Coding Showdown" synced: `2 - Final edits` (backup copies ~3 MB of SWAI-S011 and SWAI-S012, smaller than the uploaded files because the Drive connector takes ~3.1 MB max), `3 - Characters` (+ gpt/gemini/claude@4x.png), `4 - Teaser 29 Nov` (+ v2 GEMINI lines, v4 narrator lines), new `5 - Round 1 minus 1000 bug (30 Nov)` (7 voice lines, 3 answer screenshots, scores.md). Full-quality masters stay in `out/` (not in git).
- 2026-11-29 20:26 IST: creator bought Starter again. FACT (account_get_usage 20:27): tier starter, 39,075 credits, 2 voice slots used. Clone test OK: CLAUDE (pm90) "A negative price means you pay the customer. I'd fix that first." and GPT (ac8m) "Both bugs! And a free interview tip. You're welcome!" both generated (flow dbpZ9…, generations Yc2JOK4uq0GUVkic04Er, 2Pzc4gwolyU3C88WWQqH). Blocker on GPT/CLAUDE voices cleared. Support email about the cancelled earlier payment drafted for the creator to send.

## 2026-11-30 10:30 IST: Master Checklist
- Creator rule: every YouTube task starts and ends on `content/workflows/checklist.md` (mirror: https://claude.ai/artifact/3aAHrA4hHYJADMfBJgKceC). Day-1 analysis after each video updates it.
- New lessons LES-016..019 (teaser 487 views in ~16 h; duplicate teaser made private; off-time upload; YPP 2027 thresholds + inauthentic-content policy).
- Open gap: renderer speed is 1.08x, creator wants ~1.15x. Fix before the next render.
- Next: tomorrow's Short (1 Dec) built against the checklist; real tests run by Claude in Chrome.

## 2026-12-01 ~18:00 IST: AI team set up
- Creator asked for a CEO + 5-agent team. Added `.claude/agents/` (idea-scout, scriptwriter, video-creator, analyst, shipper) and `content/workflows/team.md` (daily loop, 3 approval gates). Main session = CEO.
- Merged `origin/research` (S013/S014, week-3) into this branch so agents read the latest state.
- FACT (Windsor cached, read ~18:00 IST 1 Dec): S014 Banned A IM3chmGYl_k is **public**, 72 views, 1 like, 1 comment. S013 Banned T: 1,285 views, 12 likes, 9 comments.
- 2026-12-01: **Artifacts → repo sync.** The Master Checklist Doc (3aAHrA4hHYJADMfBJgKceC) held work missing from the repo: Research & Data §11–16 (PROMPT PANIC analysis, AI Game Night plan, game checklist, format tests, Letter O plan) → `reports/research/2026-11-30-research-and-data.md`; Learnings-log rows → LES-020..025; extra rules (viewer shout-out, first hour, after publishing) → `content/workflows/checklist.md`; Channel Decisions board D-001..006 (19 Nov) → `status/decisions.md` as history.
- OPEN (from the Doc §15/16): Round 1 −₹1000 Short is scheduled for 2 Dec; its description says "Round 2 tomorrow at 6:30 PM IST". Fix before it goes live, or move it. Also check 2 Dec vs the Letter O plan (one upload per day).
- 2026-12-01 ~19:00 IST, Ayush: "2 dec wali delete krde" (Round 1 −₹1000 Short). Not done by Claude: Windsor has no delete action, and `update_video_details` (privacy → private) refused both 2QAzmwu5TkU and Znl7ItOR29g ("does not exist or is not on the connected channel"; Windsor only acts on videos its read returns, i.e. not scheduled/private ones). Chrome/Studio not available. Ayush deletes it in Studio. FACT (list_actions 1 Dec): Windsor YouTube now offers `upload_video` (public URL, ≤100 MB, publish_at) and `update_video_details`; check this for the Shipper agent.
- 2026-12-01 ~19:30 IST: research for 2 Dec Short: `research/competitors/snapshots/2026-12-01-ai-game-shorts-scan.md`, OPP-G1..G4 in `research/opportunities.md`. Recommended: Revenge Round (AI picks another AI's banned letter), ≤25 s. Waiting for creator approval + real tests (needs Chrome on ChatGPT/Gemini/Claude).

## 2026-12-01 ~20:30 IST: merged `claude/adoring-pasteur-aywagg` (work from 23 Nov to 1 Dec in another session)
That session worked from an older state and did not see week 2. What it adds:
- **Tools:** `production/shorts/render_short.py` gained Whisper word-level voice sync (`production/shorts/words.py`, faster-whisper base.en; needs huggingface hosts, allowed 23 Nov), a landscape (1920x1080) long-form mode, and a music bed + auto SFX mix (`brand/audio/`: `bed-gameshow.mp3` + ding/buzzer/whoosh/drumroll/scratch, all ElevenLabs generations). Details: `brand/voice-clone.md` "Music and sound effects".
- **Research:** `research/competitors/snapshots/2026-11-23-new-fast-growing-ai-channels.md` (InRecord, AI by Alex, Theo; lesson: new AI channels grew on long-form, story titles, beginner AI agents).
- **Analytics:** `analytics/channel-log.md` 2026-12-01 table (Windsor through ~29 Nov): Shorts 49–63% avg viewed, long video L001 25 views / 18.7% avg viewed.
- **Decisions:** its DEC-023 (long-form on Saturday) and DEC-024 (Shorts from Mon 23 Nov) are now **DEC-030 / DEC-031** (number clash).
- **Killed:** its 1 Dec "5-second AI check" Short (motion graphics, no characters) breaks DEC-024 (animated characters only) and reused the ID S011, so it is now **SWAI-S015, KILLED**, not for upload.
- Control Center: the old artifact link was gone on 1 Dec; it was republished by that session at https://claude.ai/artifact/2PuMsygpQf9PwQvSaWUREh. Check which link the creator uses (the checklist mirror is a separate artifact).

## 2026-12-06 14:24 IST: Follow-up versions after Ep 2 Grinch Short (`E3qJadUeoDY`)
- Created full scripts, ElevenLabs voice-line cue sheets, `render_character_short.py` JSON specs, and upload packages for the 3 follow-up Shorts planned in `production/week-dec-1/ep02-03-grinch/script-ep03-long.md`:
  - `production/week-dec-1/ep04-grinch-puppy/` (`W3-EP4-GRINCH-PUPPY`): Round 2 Mia's puppy + snow plans side-by-side.
  - `production/week-dec-1/ep05-grinch-blame/` (`W3-EP5-GRINCH-BLAME`): Gemini's blame flip onto ChatGPT + Day 20 Christmas Eve twist.
  - `production/week-dec-1/ep06-grinch-reveal/` (`W3-EP6-GRINCH-REVEAL`): Vote-out, last words, secret file reveal, and final coal board.
- Expanded Ep 3 Long into a full scene-by-scene spoken script + 26-line voice cue sheet (`production/week-dec-1/ep02-03-grinch/script-ep03-long-full.md`) and upload package (`production/week-dec-1/ep02-03-grinch/package-ep03.md`).
- **Pending to render/publish:** Generate ElevenLabs MP3s for each cue sheet (no ElevenLabs plugin/account connected on this machine), and run `render_character_short.py` in an environment with Python 3, OpenCV, Pillow, and `ffmpeg` (not installed on this Windows workstation; `node` v24.18.0 is present).

## 2026-12-06 15:10 IST: ElevenLabs voices generated for Ep 4, Ep 5, Ep 6 Shorts
- Generated and downloaded all 19 voice MP3s (1 take per line) from the creator's signed-in ElevenLabs Starter account (`Shipped's Workspace`):
  - `ep04-grinch-puppy/audio/`: 7 MP3s (`p1`, `p2`, `p3`, `c1`, `c2`, `g1`, `m1`), 396 credits used.
  - `ep05-grinch-blame/audio/`: 6 MP3s (`m1`, `m2`, `p1`, `p2`, `c1`, `g1`), 455 credits used.
  - `ep06-grinch-reveal/audio/`: 6 MP3s (`g1`, `m1`, `m2`, `c1`, `p1`, `p2`), 443 credits used.
- FACT (ElevenLabs subscription page 15:09 IST): **11,068 / 39,075** credits used (**28,007 remaining**).
- **Rendered MP4s (15:25 IST, Windows Python 3.12 + Gyan.FFmpeg 9.1):**
  - `out/W3-EP4-GRINCH-PUPPY/W3-EP4-GRINCH-PUPPY.mp4` (**27.3 s**, 13.87 MB master; `-upload.mp4` 2.88 MB)
  - `out/W3-EP5-GRINCH-BLAME/W3-EP5-GRINCH-BLAME.mp4` (**31.43 s**, 17.26 MB master; `-upload.mp4` 3.34 MB)
  - `out/W3-EP6-GRINCH-REVEAL/W3-EP6-GRINCH-REVEAL.mp4` (**29.87 s**, 16.02 MB master; `-upload.mp4` 3.14 MB)
  - Updated `production/shorts/render_character_short.py` with cross-platform Windows FFmpeg and font fallbacks.
- **Rendered Ep 3 Long MP4 (16:19 IST):**
  - Generated 27 ElevenLabs MP3s into `production/week-dec-1/ep02-03-grinch/audio-long/` (**24,125 / 39,075** credits remaining).
  - Built `1920x1080` landscape renderer `production/shorts/render_character_long.py` + spec `production/week-dec-1/ep02-03-grinch/grinch-ep03-long.json`.
  - Rendered `out/W3-EP3-GRINCH-LONG/W3-EP3-GRINCH-LONG.mp4` (**247.74 s**, `1920x1080`, 7,433 frames) + `out/W3-EP3-GRINCH-LONG/W3-EP3-GRINCH-LONG.srt`.
- **Next:** Creator watches/approves Ep 3 Long + Ep 4, Ep 5, Ep 6 MP4s for Studio upload/scheduling (18:30 IST).

## 2026-12-06 22:58 IST: "Santa's $9.99 Shopping War" series produced in USD (5 English Shorts + 1 Long Video)
- Converted all scripts, JSON specs, ElevenLabs voice lines, receipt cards (`receipt_card`), thumbnails, End Screen, and upload packages from `₹999` to **`$9.99`** USD (`$2.50`, `$3.00`, `$4.50`, etc.).
- Generated all 78 English ElevenLabs voice MP3s (40 Shorts + 38 Long) + regenerated 19 `$9.99` USD lines in `production/week-dec-2-shopping-war/`; **18,157 / 39,075** credits remaining.
- Rendered and verified all 6 `$9.99` videos + synced `.srt` subtitles + thumbnails + upload packages:
  - `SW-EP1-GIFT`: `34.13 s`, master `19.19 MB`, upload `3.21 MB` (`out/SW-EP1-GIFT/`)
  - `SW-EP2-PARTY`: `34.60 s`, master `18.07 MB`, upload `3.24 MB` (`out/SW-EP2-PARTY/`)
  - `SW-EP3-OUTFIT`: `34.67 s`, master `18.98 MB`, upload `3.21 MB` (`out/SW-EP3-OUTFIT/`)
  - `SW-EP4-STRANGER`: `32.63 s`, master `18.89 MB`, upload `3.17 MB` (`out/SW-EP4-STRANGER/`)
  - `SW-EP5-FINALE`: `30.10 s`, master `18.56 MB`, upload `3.18 MB` (`out/SW-EP5-FINALE/`)
  - `SW-LONG-SHOPPING-WAR`: `214.63 s` (`3:35`, `1920x1080`, `90.65 MB`, includes 15 s animated End Screen at `3:20–3:35`), `.srt`, `1280x720` thumbnail (`out/SW-LONG-SHOPPING-WAR/`).

## 2026-12-07 00:03 IST: "The Toy Factory Strike" series produced (5 English US-style Shorts + 1 Long Video)
- Fixed hashable `hl` list key in `render_character_short.py` and `render_character_long.py` (`tuple(hl_val)`).
- Generated all 66 unique ElevenLabs English voice MP3s (35 Shorts + 31 Long) in `production/week-dec-3-toy-strike/`; **12,003 / 39,075** credits remaining.
- Rendered and verified all 6 videos + synced `.srt` subtitles + thumbnails + both `package.md` & `<ID>.md` inside every `out/` folder:
  - `TS-EP1-STRIKE`: `29.83 s`, master `15.37 MB`, upload `3.17 MB` (`out/TS-EP1-STRIKE/`)
  - `TS-EP2-REINDEER`: `29.67 s`, master `15.25 MB`, upload `3.14 MB` (`out/TS-EP2-REINDEER/`)
  - `TS-EP3-BEARD`: `28.43 s`, master `15.16 MB`, upload `3.23 MB` (`out/TS-EP3-BEARD/`)
  - `TS-EP4-RAISE`: `25.73 s`, master `14.93 MB`, upload `2.99 MB` (`out/TS-EP4-RAISE/`)
  - `TS-EP5-SECRET-FILE`: `25.17 s`, master `15.21 MB`, upload `2.83 MB` (`out/TS-EP5-SECRET-FILE/`)
  - `TS-LONG-TOY-STRIKE`: `266.10 s` (`4:26`, `1920x1080`, `115.68 MB`, includes 15 s animated End Screen at `4:11–4:26` teasing Kevin McCallister trial), `.srt`, `1280x720` thumbnail (`out/TS-LONG-TOY-STRIKE/`).

## 2026-12-07 06:52 IST: Reddit & Instagram promo packs built for all 16 videos
- Generated video-wise `reddit/` (`post.md`, `reddit-1-hook.png`..`reddit-5-verdict.png`, plus `1920x1080` single-image `reddit-all-in-one.png` comparison poster) and `instagram/` (`post.md` + 5 `1080x1350` 4:5 Carousel JPGs) inside both `production/` and every video folder across `out/done/`, `out/shopping/`, and `out/after-shopping/`.


