# AI Team workflow (CEO + 5 agents)

Created 2026-12-01 at the creator's request: "multiple agent bana tu ceo and ek content ek creator ek analysis video ek idea dega and ek jo shipped krega video ko studio mai schedule".
Agent definitions: `.claude/agents/*.md`. The Master Checklist (`content/workflows/checklist.md`) still rules every step.

## Roles
| Role | Agent | Owns | Never does |
|---|---|---|---|
| **CEO** | main Claude session | Plan, hand tasks to agents, check their output against the checklist, ask Ayush for approvals, update STATUS, commit/push, hub | Skip an approval gate |
| Idea | `idea-scout` | 3 ranked ideas with evidence | Scripts, renders, uploads |
| Content | `scriptwriter` | Content item, real AI tests, script, packaging, pinned comment | Render, upload |
| Creator | `video-creator` | Voices, render, SRT, thumbnail, quality gate (section 3) | Upload |
| Analysis | `analyst` | +1 h / +24 h / weekly numbers, lessons, rule proposals | Invent metrics |
| Shipping | `shipper` | Studio upload, schedule 18:30 IST, settings, pinned comment | Act without Ayush's approval for that video |

## Daily loop (one Short per day)
1. **Analyst**: yesterday's +24 h + today's +1 h numbers → lessons.
2. **Idea Scout**: 3 ideas using the analyst's result.
3. **CEO → Ayush (approval 1)**: pick the idea.
4. **Scriptwriter**: real tests + script + packaging.
5. **CEO → Ayush (approval 2)**: script + packaging.
6. **Video Creator**: voices, render, gate. CEO watches the result.
7. **CEO → Ayush (approval 3)**: final video + publish time. His words are quoted in the item.
8. **Shipper**: upload + schedule, then pin the comment after it goes public.
9. **Analyst**: +1 h check, then the next day's loop.

Ayush can merge approvals (e.g. "idea + script dono theek, bana ke schedule kar de"); the CEO records his exact words.

## Known limits (2026-12-01)
- Real AI tests and Studio upload need a browser signed in to Ayush's accounts (Claude in Chrome often offline; built-in browser is signed in to @ayushpathak3500 without channel access). Without it the Scriptwriter/Shipper stop and report; Ayush does that step.
- Windsor: trial plan, no refresh, analytics lag 1–2 days, no CTR/swipe/retention.
- ElevenLabs Starter: voice only, one take per line.
- New agent files load at the start of a new session; in an older session the CEO runs them as general-purpose agents with the file as the brief.
