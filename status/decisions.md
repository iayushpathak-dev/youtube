# Decision register

Statuses: **PROPOSED** (awaiting the creator) → **APPROVED** / **REJECTED** → **IMPLEMENTED**.
A recommendation is never an approval. An approval is recorded with its date and the creator's words or a reference to them.
Never delete entries. Mark superseded ones with `SUPERSEDED by DEC-###`.

---

### DEC-001: Brand positioning and audience
- **Date:** 2026-11-21
- **Description:** Positioning "Discover. Build. Automate. Ship." Vision: a global YouTube brand that helps everyone understand, explore, use and build with AI. The audience is broad (students → advanced AI users), not developers only. AI stays the central theme.
- **Evidence:** Creator's project initialization brief (2026-11-21).
- **Recommendation:** n/a (creator-directed).
- **Status:** APPROVED → IMPLEMENTED in `brand/identity.md`, `CLAUDE.md`.
- **Approval record:** The creator set this in the initialization brief, 2026-11-21.
- **Note:** This supersedes the developer-only positioning in the original About text (`brand/channel-profile.md`). See DEC-006.

### DEC-002: Initial publishing cadence
- **Date:** 2026-11-21
- **Description:** One Short every day (45–60 s) and one long-form video every Tuesday. The Tuesday 7:30 pm IST slot is carried over from `brand/channel-profile.md`. The daily Shorts time is not yet set.
- **Evidence:** Creator's brief, which calls these "initial operating assumptions, not permanent rules".
- **Status:** APPROVED (as an initial assumption).
- **Approval record:** Initialization brief, 2026-11-21.
- **Note:** This supersedes the "3 Shorts per week" cadence in `strategy/proposals/2026-11-21-3-month-revenue-plan.md`, which was never approved.

### DEC-003: Narration (SUPERSEDED by DEC-020 for long-form)
- **Date:** 2026-11-21
- **Description:** Shorts use AI-assisted narration. Long-form uses the creator's own voice.
- **Status:** APPROVED. Implementation is blocked: no text-to-speech service is available (see DEC-008).
- **Approval record:** Initialization brief, 2026-11-21.

### DEC-004: The repository is the permanent knowledge system
- **Date:** 2026-11-21
- **Description:** Use the knowledge architecture in `INDEX.md` and the operating rules in `CLAUDE.md`. Existing files were moved (with git history kept):
  `channel/profile.md` → `brand/channel-profile.md`, `channel/branding/` → `brand/assets/`,
  `channel/research/competitors-2026-11.md` → `research/competitors/snapshots/2026-11-21-search-scan.md`,
  `channel/plan-3-months.md` → `strategy/proposals/2026-11-21-3-month-revenue-plan.md`.
- **Status:** APPROVED → IMPLEMENTED.
- **Approval record:** Initialization brief, 2026-11-21 ("choose a clean, logical directory structure").

### DEC-005: Visual identity v1 (logo and banner)
- **Date:** 2026-11-21
- **Description:** A dark terminal-style mark (`>_` prompt plus a "ship" arrow) on #0A0E14 with a mint/teal gradient. The banner reads "ShippedWithAI · Real apps, built with AI, shipped to production" with the chips Claude Code / Cursor / Next.js / React.
- **Evidence:** Created 2026-11-21 (`brand/assets/`). It has not been confirmed whether it was uploaded to the channel.
- **Recommendation:** Keep the logo. **Revise the banner before upload**: its tagline and chips are developer-only, which conflicts with DEC-001. Proposed banner text: "Discover. Build. Automate. Ship." plus "AI for everyone, from first prompt to shipped product" and "New video every Tuesday · Shorts daily".
- **Status:** PROPOSED.
- **Approval record:** none.
- **Update 2026-11-21 (Phase 1):** Banner v2 rendered as a proposal: `brand/assets/proposals/banner-v2.png` ("AI for everyone, explained by an engineer who ships." + chips Discover / Build / Automate / Ship + "New video every Tuesday"). It leaves out "Shorts daily" until DEC-012 is decided. Logo unchanged. Evidence for the "engineer" framing: AUD-002. Still PROPOSED. Report §8.

### DEC-006: Channel About description rewrite
- **Date:** 2026-11-21
- **Description:** The current draft About text (in `brand/channel-profile.md`) speaks only to developers ("I'm a senior frontend developer… React and Next.js"). It needs rewriting for the DEC-001 positioning. The channel's About is currently empty (FACT, Windsor.ai, 2026-11-21).
- **Recommendation:** Claude drafts a new About text and keywords once the research phase defines the content pillars, and the creator approves before it goes live.
- **Status:** PROPOSED.
- **Update 2026-11-21 (Phase 1):** Draft About text + keywords in the Phase 1 report §8. Still PROPOSED.

### DEC-007: 3-month revenue plan
- **Date:** 2026-11-21
- **Description:** Earlier proposal (`strategy/proposals/2026-11-21-3-month-revenue-plan.md`): use YouTube as the funnel, with digital products, freelance builds, affiliates and later sponsors.
- **Evidence:** Web search 2026-11-21. YPP ad revenue needs 1,000 subs + 4,000 watch hours (12 mo) or 10M Shorts views (90 d). Multiple outlets report that from **2027-02-01** new applicants need 8,000 watch hours or 20M Shorts views. Sources: [YouTube Help](https://support.google.com/youtube/answer/72851), [Tubefilter 2026-08-10](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/amp/), [vidIQ](https://vidiq.com/blog/post/monetize-youtube-guide/). One source disagrees ([Analytics Insight](https://www.analyticsinsight.net/apps/youtube-partner-program-eligibility-requirements)), so verify in Studio → Earn.
- **Recommendation:** Re-evaluate after the research phase. The plan was written for a developer-only audience.
- **Status:** PROPOSED (needs revision).
- **Update 2026-11-21 (Phase 1):** Revised as DEC-015 (`strategy/proposals/2026-11-21-monetization-v2.md`). Recommend marking DEC-007 SUPERSEDED by DEC-015 if DEC-015 is approved.

### DEC-008: Text-to-speech service for Shorts narration
- **Date:** 2026-11-21
- **Description:** DEC-003 requires AI narration, and no TTS is available in the environment. `api.elevenlabs.io` is blocked by the network policy (2026-11-21).
- **Recommendation:** Pick one TTS provider after a voice test (candidates: ElevenLabs, OpenAI TTS, Google Cloud TTS). Then allow that single host and add its API key as an environment secret.
- **Status:** PROPOSED. Needs the creator's choice of provider, an account and a key.
- **Update 2026-11-21 (Phase 1):** See DEC-013. Policy research shows that a cloned **own** voice requires an AI disclosure, generic TTS does not inherently require one, and mass-produced repetitive AI content is not monetizable (Jul 2026 "inauthentic content" update). The provider choice depends on DEC-013.

### DEC-009: Recurring weekly research and analytics session
- **Date:** 2026-11-21
- **Description:** A scheduled weekly session (suggested: Wednesday) that pulls channel analytics, scans competitors, writes `reports/weekly/YYYY-Www.md` and updates the knowledge files.
- **Recommendation:** Start it once publishing begins, so there is data to analyse.
- **Status:** PROPOSED.

### DEC-010: Draft content pillars
- **Date:** 2026-11-21
- **Description:** Four pillars mapped to the positioning. **Discover** (AI news, tools and models explained), **Build** (making real things with AI, from no-code to code), **Automate** (AI workflows and agents for work and business), **Ship** (taking it live: launching, earning, real results).
- **Evidence:** Derived from DEC-001 only. Not yet backed by research.
- **Recommendation:** Validate or revise in the research phase before approval.
- **Status:** PROPOSED.
- **Update 2026-11-21 (Phase 1):** Research supports the four pillars with re-scoped definitions and weights: **Build 35%, Automate 30%, Discover 25% (explainers and decision guides, not a daily news race), Ship 10%**. Evidence and definitions: Phase 1 report §5. Still PROPOSED.

### DEC-011: Segment priority
- **Date:** 2026-11-21
- **Description:** Primary: working professionals (PRO), beginners (BEG) and entrepreneurs/business owners (BIZ/STARTUP), served with "build and automate with AI, explained by an engineer". Secondary: developers/engineers (DEV/SWE, credibility anchor), freelancers (FRE, anti-hype), advanced users (ADV, deep long-form). Tertiary: students (STU), creators (CRE). Avoid: the daily AI-news race (ENT).
- **Evidence:** `research/audience/segments.md`, AUD-001..003, `research/competitors/channels.md`. Phase 1 report §4.
- **Status:** PROPOSED.

### DEC-012: Shorts cadence and Shorts ↔ long-form relationship (proposes changing DEC-002)
- **Date:** 2026-11-21
- **Description:** Option A (keep DEC-002): 7 Shorts/week. **Option B (recommended):** 3–4 Shorts/week for the first 8 weeks, then decide from our own data (H-SHORT-1). In both options Shorts are mostly **standalone one-idea tips/demos** that point to a related long-form, plus 1–2 cut-downs per long-form.
- **Evidence:** In 25 competitor channels with ≥5 recent Shorts, the median Short gets 11% (range 3–72%) of the median long-form views. 23 of 25 are below 34%. AIR (18K channels) suggests Shorts at 25–40% of uploads in education/business niches. Metricool links ~5 Shorts/month with +46% views. Neither study is peer-reviewed. The inauthentic-content policy penalises repetitive mass production. Phase 1 report §6.
- **Status:** PROPOSED. Changing the schedule requires the creator's approval.

### DEC-013: Shorts narration approach
- **Date:** 2026-11-21
- **Description:** Options: (a) generic AI TTS voice, (b) a clone of the creator's own voice (consistent brand voice; requires the YouTube AI disclosure per policy), (c) the creator records Shorts too (~2 min/Short). **Recommendation: (b) with disclosure, or (c)**, because one recognisable voice across formats builds trust. Every Short must carry original insight or a real demo, never templated mass output.
- **Evidence:** `research/market/ai-landscape.md` → Platform & monetization (disclosure, inauthentic content). India industry comment on faceless AI voice-over content (opinion). Phase 1 report §6.
- **Status:** PROPOSED. Changes how DEC-003 is implemented, not the decision itself.

### DEC-014: Research access: YouTube Data API key + network hosts
- **Date:** 2026-11-21
- **Description:** (1) A free YouTube Data API v3 key as an environment secret (comments, exact stats, date history). (2) Allow `trends.google.com`, `www.reddit.com`, `hn.algolia.com`. (3) A weekly YouTube Studio CSV export by the creator once publishing starts (impressions/CTR/returning viewers).
- **Evidence:** Phase 1 couldn't read any comments or transcripts (bot check), and 49 of 600 search results lacked metadata. `status/integrations.md`.
- **Status:** PROPOSED.

### DEC-015: Monetization strategy v2
- **Date:** 2026-11-21
- **Description:** Services first (AI builds/automation for founders and small businesses), a free lead magnet + email list in month 1, the first paid kit in month 2–3, affiliates only for tools used on camera, sponsorships and memberships later, and no optimisation for YPP in the first 90 days. `strategy/proposals/2026-11-21-monetization-v2.md`.
- **Evidence:** YPP thresholds and reported Feb-2027 increase. Audience needs (AUD-002/003). Phase 1 report §9.
- **Status:** PROPOSED. Supersedes DEC-007 if approved.

### DEC-016: Content formats for launch
- **Date:** 2026-11-21
- **Description:** Long-form formats: (1) "Learn 80% of X" tool masterclass for non-developers, (2) "Clearly Explained + build one" (concept + a working example), (3) honest experiment/test ("I let AI do X — an engineer's verdict"), (4) a monthly full course. Shorts: one-tip demos, "which AI for which job", myth-vs-reality. **Not:** daily news reaction, hype money promises.
- **Evidence:** Phase 1 report §5–7, `strategy/seo-packaging.md`.
- **Status:** PROPOSED.

### DEC-005 / DEC-006 resolution: brand identity v2 + About text
- **Date:** 2026-11-21
- **Description:** New logo (ship arrow + AI sparks), banner v3 ("AI for everyone, explained by an engineer who ships." · Discover/Build/Automate/Ship · New video every Tuesday), watermark, final About description (596 chars) + keywords. v1 archived in `brand/assets/archive/v1/`. `brand/assets/proposals/banner-v2.png` is kept as the intermediate proposal.
- **Approval record:** The creator, 2026-11-21: "so now you need to write description and create logo and banner for this" (following the Phase 1 report).
- **Status:** DEC-005 and DEC-006 → **APPROVED → IMPLEMENTED** in the repo (`brand/channel-profile.md`, `brand/assets/`). **Going live is pending the creator's upload in YouTube Studio.** Claude verifies the About via Windsor.ai after the upload.
- **Update 2026-11-21:** The creator supplied their own About text ("finalize this …"). Claude made light edits only: removed Markdown `**` (YouTube doesn't render it), reduced the repeated "explore", and changed "honest experiences" to "honest takes". Final text in `brand/channel-profile.md`. Note: "Shorts daily" matches DEC-002. If DEC-012 Option B is approved, update this line.

### DEC-017: Channel name change
- **Date:** 2026-11-21
- **Description:** The creator wants to rename because "ShippedWithAI" is crowded. Evidence: `research/competitors/snapshots/2026-11-21-channel-name-check.md`. No exact-name channel was found, but @shippedwithai is taken, two near-identical small channels exist, and "shipped with AI" search overlaps with AI dropshipping.
- **Options (handle free as of 2026-11-21, no similar channel names found):** "AI Made Usable" (@aimadeusable) · "Real AI Work" (@realaiwork) · "AI First Lab" (@aifirstlab) · "Ship This AI" (@shipthisai) · or keep ShippedWithAI.
- **Recommendation:** **AI Made Usable**. It states the promise ("Just useful AI") for every segment, is distinct in search, and doesn't overlap with dropshipping. The tagline "Discover. Build. Automate. Ship." and the logo mark still fit.
- **Impact if changed:** banner text, About first lines, repo docs, CLAUDE.md identity, handle. The logo mark and watermark are unaffected. Renaming is cheapest now (0 videos).
- **Status:** PROPOSED. A major brand change needs the creator's explicit choice.
- **Approval record:** The creator, 2026-11-21: "aimadeusable and AI Made Usable". → **APPROVED → IMPLEMENTED** in the repo (banner re-rendered, About, keywords, CLAUDE.md, identity, profile, handoff). The positioning/tagline, logo and watermark are unchanged. **Pending:** the creator changes the name + handle in YouTube Studio. Handle verified claimed 2026-11-21 (youtube.com/@aimadeusable → our channel ID). The public display name still showed "ShippedWithAI" at that check.

### DEC-018: Start production of week 1 (launch)
- **Date:** 2026-11-21
- **Description:** The creator asked to start: a long-form for Tuesday 2026-11-24 plus multiple Shorts. Claude created SWAI-L001 (ChatGPT vs Claude vs Gemini, 5 verifiable tasks) and SWAI-S001..S007 (daily per DEC-002) using its recommended defaults for the still-PROPOSED DEC-010/011/016. The Shorts voice for week 1 is the creator's own recording (DEC-013 option c) because no TTS exists.
- **Approval record:** The creator, 2026-11-21: "so lets create a video that we published on tuesday but we create shorts multiple so that we start". This approves **starting production**. It does not approve the individual scripts (each item is approval_status PROPOSED) or DEC-010/011/012/013/016 as permanent strategy.
- **Status:** APPROVED → IN PROGRESS.

### DEC-008 / DEC-013 resolution: creator voice clone via ElevenLabs
- **Date:** 2026-11-21
- **Description:** Shorts narration = an ElevenLabs Instant Voice Clone of the creator's own voice (DEC-013 option b), with the YouTube "altered content" disclosure on every clone-narrated Short. Long-form stays in the real voice. Details and rules: `brand/voice-clone.md`.
- **Evidence:** Starter ≈ $6/mo with cloning + commercial licence (third-party guides, Nov 2026. Verify on elevenlabs.io). Disclosure rule from YouTube Help (14328491). Alternatives considered: Murf AI (Indian-accent stock voices), Resemble, CAMB.AI.
- **Approval record:** The creator, 2026-11-21: "so lets set up a ai voice tool jo meri voice use krega". This approves the tool and the cloning of their own voice. **The paid plan is the creator's purchase.**
- **Status:** APPROVED → IN PROGRESS (waiting for the account, API key via secure form, and voice sample).

### DEC-019: First video format, length and tone
- **Date:** 2026-11-21
- **Description:** SWAI-L001 becomes **"The AI Showdown"**: a game-show format, ~8–9 min (not 15–25), casual tone with AI jokes, and the same verifiable test. All 7 launch-week Shorts are cut from it (S001 teaser, S002/S003/S006/S008/S009 one round each, S010 cheat sheet). The off-topic drafts S004/S005/S007 are KILLED (IDs retired, ideas kept as OPP-007/016/017).
- **Evidence:** `research/competitors/snapshots/2026-11-21-l001-format-research.md`. Humour-led "I tested AI" videos 5–10M. Successful direct comparisons 7–13 min (Parker Prompts 211K at 8:51).
- **Approval record:** The creator, 2026-11-21: "first video kya hogi uski research kr… us video ke 7 shorts bana dena or 1 long video jyada long nhi boring nhi hona chaheye interesting and Mazza aana chaheye… casual jokes… AI based jokes".
- **Status:** APPROVED (direction) → IMPLEMENTED in the scripts. The scripts themselves still await the creator's review (approval_status PROPOSED).
- **Humour rules (brand voice):** jokes target what happened on screen or our own struggles, never claims about companies or people. No fake fails. Keep the learning point in every round.

### DEC-020: Faceless channel, all narration in the creator's voice clone (changes DEC-003)
- **Date:** 2026-11-21
- **Description:** No face on camera in any video. **All narration, long-form included, uses the creator's ElevenLabs voice clone.** Claude produces every video (graphics, edit, captions, SFX, voice generation via the connector). The creator only (1) creates the voice clone once, (2) screen-records the AI apps for tests (no face, no mic), and (3) uploads in YouTube Studio.
- **Supersedes:** DEC-003 ("long-form in the creator's own voice") and the face-cam/REACT notes in SWAI-L001 v2.
- **Policy notes:** YouTube "altered content" disclosure = **Yes** on every clone-narrated video (own-voice clone). Inauthentic-content risk is mitigated by original tests, original scripts and real screen recordings. Never templated mass output.
- **Approval record:** The creator, 2026-11-21: "Video tu banayega na Kyu ki face wace wala kuch nhi hai bas voice aayegi Woh bhi ai tool meri voice mai krega".
- **Status:** APPROVED → IMPLEMENTING.

### DEC-021: Shorts-only launch week; first long-form moves to Tue 2026-12-01; keep a two-week buffer
- **Date:** 2026-11-23
- **Approval record:** The creator: "kalse shorts dalenge next tuesday we upload long video and next tuesday ke liye bhi content decide kr is week sirf shorts dalenge… after this tuesday we have next 2 tuesday content videos and shorts".
- **Status:** APPROVED → calendar updated (`strategy/calendar.md`).

### DEC-022: Topic for SWAI-L002 (Tue 2026-12-08)
- **Recommendation:** "Build your first useful AI agent, no code (an engineer's honest test)" (OPP-007). Evidence: Jeff Su "AI Agents, Clearly Explained" 5.79M, Metics "Build Your First AI Agent (No Coding)" 877K. It fits the Automate pillar and is the natural next step after the showdown. Alternative: OPP-008 "Learn 80% of Claude Code for non-developers".
- **Status:** PROPOSED.

### DEC-023: Week 2 = "3 AIs, 1 Coding Task" showdown; edit rules from week-1 data
- **Date:** 2026-11-25 → 2026-11-27
- **Description:** Week 2 (teaser Sun 11-29, R1–R5 Mon 11-30 → Fri 12-04, long video Sat 12-05) is a coding showdown with planted, verifiable bugs (`production/week-2/week-2-kit.md`). Edit rules: 1.15x speed, burned-in captions, low music under the voice, frame 1 = the broken result, CTA matches the publish date. Week 1 stays unedited as the baseline.
- **Approval record:** The creator: "Hume 15% fast chalani hogi video" · "krle jo bhi suitable ho" · "tu khud he choose krle".
- **Status:** APPROVED → IN PROGRESS.

### DEC-024: Every video from now on uses animated characters (introduce the characters first)
- **Date:** 2026-11-29
- **Description:** From now on the channel uploads only animated videos built around the channel's own characters. The characters must be introduced to viewers first (an intro Short) before the rounds. The R1 Short that was rendered without characters (motion graphics only) is **not scheduled**. It sits in Studio as a private draft and will be remade with the characters.
- **Approval record:** The creator, 2026-11-29: "from now we only updload animation video first we need to introduce our characater that we have … from now everything with animation character got it?"
- **Open:** The character designs and names were discussed outside this repo and are **not recorded here yet**. They need to be added to `brand/characters.md` before production.
- **Update 2026-11-29:** The creator shared the ElevenLabs flow `dbpZ9LLhfBGuGvOCm56y` ("these are charactrer please store in a github and all those are saved in a week 2 script"). Roster recorded in `brand/characters.md`: GPT, GEMINI, CLAUDE (+ narrator). Character intro, Roast Battle and R1 character lines added to `production/week-2/week-2-scripts.md`. Cast sheet PNG still to be added to `brand/assets/characters/` (ElevenLabs downloads are blocked from Claude's workspace).
- **Status:** APPROVED → spec recorded. Remaining blockers: cast sheet file, character voice IDs (DEC-025).

### DEC-025: One voice per character
- **Date:** 2026-11-29
- **Description:** Each character gets its own ElevenLabs voice. The current narrator voice (pm90bpkUxKb7610rgiaR) stays. The creator is adding 2 more voices. ElevenLabs downloads can't be done from Claude's workspace, so the creator generates/exports the lines Claude writes and attaches the mp3s.
- **Approval record:** The creator, 2026-11-29: "i provide you 2 more voice so that every character have its own voice for upcoming videos".
- **Update 2026-11-29:** Voices set. CLAUDE = creator clone `pm90bpkUxKb7610rgiaR`. GPT = custom clone `ac8mWqm1ZDpHX0WWg7Ca` (created by the creator). GEMINI = library voice Annika `j08RBkJwvXYv5AZ961JE` (creator asked Claude to choose: "tu dekh kya fit rahega?"). Open: narrator voice (same as CLAUDE right now).
- **Status:** APPROVED → IMPLEMENTED (narrator still open).

### DEC-026: Character intro goes out before Round 1 (week 2 shifts by one day)
- **Date:** 2026-11-29
- **Description:** DEC-024 says the characters are introduced first. Claude proposes publishing the Character intro Short first (next 18:30 IST slot), then R1 the day after, and moving the rest of week 2 back by one day. The Roast Battle Short can take a 13:30 Visual Battle slot.
- **Status:** PROPOSED. Changing the publishing schedule needs the creator's approval.

### DEC-027 · 2026-11-29 · APPROVED · Narrator / host voice
- Approved 2026-11-29 19:39 IST (creator picked "Haan, Tyler fix").
- Creator (18:23 IST): "gemini he bol rahi hai hume ek voice or chaheye character nhi bolega character apne time peh he bolega".
- Proposal: narrator = ElevenLabs library voice "Tyler – Arena Announcer & Event Host" `GyIXYY876myKNtA1j8NI` (not a clone, works on the current plan). Narrator does hooks, PLAYER intros, scores and CTA; characters speak only their own lines. Used in teaser v4.
- Needs: creator OK on the voice.

### DEC-028 · 2026-11-29 · PARTLY APPROVED · Week-2 round order
- 2026-11-29 19:39 IST creator picked "R4: -₹1000 bug" for Mon 30 Nov. Rest of the order still open.
- GPT/CLAUDE voices while clones are blocked: creator picked "Sirf purani lines" (reuse existing takes, narrator says the rest).
- Proposal: lead with the strongest stories: Mon R4 (−₹1000), Tue R5 (fast but broken), Wed R2, Thu R3, Fri R1 (tie). Evidence: LES-008, LES-009, `reports/research/2026-11-29-character-format-analysis.md`.
- Needs: creator approval (schedule/content order change).


### DEC-029 · 2026-12-01 · APPROVED (delegated) · Retention + audience plan "AI Game Night"
- Creator, 2026-12-01 ~19:45 IST: "Aap smjdaar ho khud he and ab toh lagatar 2 video acha perform kar Rahi hai now you decide kaise peoples ko roke and audience banayen". Read as: Claude decides the format, ideas and retention/audience tactics. Still needs the creator: publishing each video (quick yes on the final render), paid tools, brand changes.
- Plan: `strategy/content-strategy.md` § "AI Game Night (DEC-029)". Evidence: LES-020, `research/competitors/snapshots/2026-12-01-ai-game-shorts-scan.md`.

## Channel Decisions board (artifact, 2026-11-19) — synced 2026-12-01
Board: https://claude.ai/artifact/JKCtrJWFDbs5cKa7QYgd1W (db collection `decisions`). Answered by the creator on 2026-11-19, before this register existed. Kept as history; later DECs supersede where noted.
| ID | Question | Creator's answer (2026-11-19) | Status now |
|---|---|---|---|
| D-001 | First 4 videos | b UI system, a Claude Code full tutorial, c same Figma design to 3 tools, d AI PR code review. Note: "Start the session in a new chat. use token guard wherever required... keep using work tree and new sessions. Enable remote control" | Superseded by DEC-019/024 (AI showdown, animated characters, game Shorts) |
| D-002 | Main video length | a: 15–25 min + one 40–60 min course per month | Superseded: long videos now 3–4 min game episodes (Research & Data §13) |
| D-003 | Transcripts/heatmaps | b: Remote Control from creator's computer. Note: "Use browser pane where required" | Still the access path for blocked YouTube pages |
| D-004 | Channel name | a: Shipped with AI | Superseded by DEC-017 (AI Made Usable) |
| D-005 | Editing split | a: creator records raw, agents rough-cut, creator polishes | Superseded by DEC-020/024 (faceless, Claude produces) |
| D-006 | Weekly publish time | a: Tuesday 7:30 pm IST | Superseded: daily 18:30 IST (checklist §4) |

> Renumbered on 2026-12-01 when merging `claude/adoring-pasteur-aywagg`: these two were recorded there as DEC-023/DEC-024 on 2026-11-23, the same numbers another session used for different decisions. The creator's approvals and words are unchanged.

### DEC-030 (was DEC-023 on the pasteur branch): Long-form publishing day moves from Tuesday to Saturday
- **Status:** APPROVED (2026-11-23) → IMPLEMENTED in docs the same day
- **Creator's words (2026-11-23):** "ek shorts ko edit krna hai tuesday ki jagah saturday bolna hai usmai har sat hum video dalenge lambi wali jo pehle tuesday humne kaha tha and all are update krde memory mai github"
- **Change:** one long-form video every **Saturday** 19:30 IST (replaces Tuesday from DEC-002/DEC-021). Shorts stay daily.
- **Interpretation (Claude, to confirm):** S001 posts Tue 24 Nov and says "Saturday", so SWAI-L001 publishes **Sat 28 Nov** (was Tue 1 Dec). SWAI-L002 moves to Sat 5 Dec. If the creator meant Sat 5 Dec for L001, only the calendar rows change.
- **Implemented:** CLAUDE.md §2, brand/identity.md, strategy/calendar.md, S001 + S002 re-voiced and re-rendered ("Saturday"), S006 says "this Saturday".

### DEC-031 (was DEC-024 on the pasteur branch): Shorts start Mon 23 Nov; remaining videos one per day
- **Status:** APPROVED (2026-11-23) → IMPLEMENTED in `strategy/calendar.md`
- **Creator's words (2026-11-23):** "save krdo kal ek video banayega tu parsu dusri narsu tesri mai bolunga bachi hui video bana tu banana suru krdena" (in reply to Claude's proposed order: S001 today, S002 Tue … S009 Fri, L001 + S003 Sat, S010 Sun).
- **Plan:** Claude makes one remaining video per day (L001 → S003 → S010), starting when the creator says "bachi hui video bana".

### DEC-032 · 2026-12-08 · APPROVED & IMPLEMENTED · Free local TTS via Chatterbox-Turbo (replaces paid ElevenLabs credits)
- **Status:** APPROVED → IMPLEMENTED (`tools/chatterbox_gen.py`, `brand/audio/chatterbox-refs/`, `brand/voice-clone.md`).
- **Creator's words (2026-12-08):** "koi or tool hh jo free ho?" → "krde" → "toh bhai isko note bhi daal deh youtube wale mai ki ab voice free mai create hogi".
- **Change:** All new **English** character voiceovers (`Papa`, `GPT`, `Claude`, `Gemini`) are generated locally and offline at zero cost using `ChatterboxTurboTTS` (`ResembleAI/chatterbox-turbo`, MIT licence, commercial YouTube safe) on the local NVIDIA RTX 3050 6GB GPU inside `d:\practise\my-youtube\.venv`. Reference clips (`10.9–14.9 s` WAVs) cloned from our existing ElevenLabs takes live in `brand/audio/chatterbox-refs/`.
- **Language status (2026-12-08):** **English APPROVED** ("english audio thik hai"). **Chatterbox Hindi REJECTED** ("koi bhi hindi natural nhi lagri hai") — for Hindi videos, evaluate native Indian-trained models (`AI4Bharat Indic-Parler-TTS`, `IndicF5`, or `Sarvam AI Bulbul`) before producing.
- **Note:** Existing SFX and background music bed in `brand/audio/` remain untouched and reusable without credits. YouTube "Altered content = Yes" disclosure still applies on upload.


## DEC-033: From 1 Jan 2027, one real ~5 min video a week (APPROVED 2026-12-11)
- **Creator's words (11 Dec 2026, 10:27-10:29 IST):** "1jan se content quality video quality aayegi 1 week mai bas 1 video 5 min Baaki usi se shorts quality chaheye muje quantity nhi ... Jitna yeh content bane hai sabko upload kro khtm krdo 31 dec tak sabko" / "we need to implement things in real world Aisa build projects then build Ai tools learning and so on not like scripted things" / "Channel ka name jaise content aimadeusable".
- **Decision:** until 31 Dec publish every video already made (plan sheet rescheduled 11 Dec). From 1 Jan: one ~5 min video a week of real work (real projects, real AI tools, real learning), Shorts only cut from it. Scripted satire series stop.
- **Supersedes:** daily Shorts (DEC-002), Saturday long video (DEC-030) from 1 Jan 2027.
- **Evidence:** 11 Dec comparison of all 21 published videos (Windsor): real-reply formats (banned-letter game avg 1,396 views, 65% viewed; single AI drama 1,240) beat the scripted and story series; Shorts brought ~0 subscribers, long videos 4 subs from 88 views.


## DEC-034: Version 2 direction: serious AI topics taught with comedy, as a learning path (APPROVED 2026-12-12)
- **Creator's words (12 Dec 2026, 00:00-00:01 IST):** "serious content mai comedy leke aayenge, na ki humne ChatGPT se bola... MCP server ke saath comedy karke logo ko sikhana, uske baad AI ka kaise pipelines banana wo sikhana, folder structure kyu zyada acche hai as compare to agent, ye sab cheezein funny language mai logo ko sikhayenge... latest cheezein kya chal rahi hai usko research karke us par video banana" / "ek alag se learning path jisme log comedy ke saath cheezein seekhein, AI pe logo ko leke aayein".
- **Decision:** from 1 Jan 2027 (DEC-033 cadence) the channel teaches real AI engineering (MCP, pipelines, folders vs agents, latest tools) in a comedy style, organised as a Season-based learning path. "I asked ChatGPT X" prompt-test content stops.
- **Home:** `version2/` (README, learning path, format, research, backlog).
- **PROPOSED, awaiting the creator:** (a) launch with Season 2 Ep 2.2 "MCP explained" on the first January slot; (b) whether GPT / GEMINI / CLAUDE characters stay as comedic sidekicks in V2 (DEC-024 is for V1); (c) teaching voice: creator's own or a character voice.
