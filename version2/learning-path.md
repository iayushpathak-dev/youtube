# The AI Made Usable Learning Path (Version 2)

Creator's ask (2026-12-12, 00:01 IST): a separate learning path where people learn AI with comedy, so we bring people into AI and share real knowledge.

## Why a learning path (evidence)

- FACT: LinkedIn ranked "AI Engineer" the #1 fastest-growing US job title in both 2025 and 2026 (via Dataquest, https://www.dataquest.io/blog/ai-engineer-roadmap/ and Scrimba, https://scrimba.com/articles/how-to-become-an-ai-engineer-a-developers-roadmap-for-2026). Huge, global, US-heavy demand to learn this.
- FACT: roadmap writers keep warning that beginners learn in the wrong order, jumping from prompts straight to frameworks, MCP and agents (e.g. LinkedIn post, https://pk.linkedin.com/in/theabdul-rehman345). The common sane order across 2026 roadmaps: LLM basics, prompting and structured output, RAG and context engineering, tools and MCP, agents and workflows, production (evals, security, deploy) (towardsai, mygreatlearning 2027 roadmap, dev.to stack article).
- FACT: MCP is supported by every major framework; FastMCP (v3.1.0 as of Mar 2026) builds Python MCP servers with an `@mcp.tool()` decorator (https://dev.to/klement_gunndu/the-ai-engineering-stack-in-2026-what-to-learn-first-1nhj). Good for an on-screen 5 minute build.
- HYPOTHESIS: a numbered, funny path ("Season 2, Episode 3") gives binge value (session watch time) and a reason to subscribe ("don't miss the next level"). Most AI channels are random topic lists; a path is our difference.

## Shape

- Built as **Seasons**. Each Season = 5 weekly episodes (~5 min) + their Shorts. Each episode = one real build.
- Every episode ends with a "level up" line naming the next episode.
- One playlist per Season, plus a pinned "Start here" video.
- Every episode's code goes to a public GitHub repo (one folder per episode) linked in the description.
- **Breaking-news episodes** can jump the queue when something big lands (from `research/trends-2026-12.md`), labelled "Side Quest".

## Season 1: "AI is not magic, it's autocomplete with confidence" (use AI properly)

| Ep | Lesson | Comedy angle | Real build |
|---|---|---|---|
| 1.1 | How an LLM actually works: tokens, next-word prediction | AI as the friend who finishes your sentences wrong but confidently | Show token counts and the same prompt at different temperatures |
| 1.2 | Context window | The goldfish with a 200-page notebook | Overflow a context on purpose and watch it forget |
| 1.3 | Prompting that works + structured output (JSON) | Ordering at a restaurant: "something nice" vs exact order | Turn a vague prompt into a JSON-returning one used by a tiny app |
| 1.4 | Hallucinations and how to catch them | The confident uncle at a wedding | Build a quick fact-check step |
| 1.5 | Which model for what (big vs small vs local) | Hiring a surgeon to cut vegetables | Same task on 3 model sizes, cost and speed compared |

## Season 2: "Give AI hands" (tools and MCP)

| Ep | Lesson | Comedy angle | Real build |
|---|---|---|---|
| 2.1 | Tool calling | AI finally gets a phone and calls everyone | AI that checks real weather via one tool |
| 2.2 | MCP explained | The overworked restaurant waiter between AI and kitchen | Build an MCP server with FastMCP in 5 minutes |
| 2.3 | Connect MCP to your real stuff | Giving the waiter keys to your house (carefully) | MCP server that reads our channel stats folder |
| 2.4 | MCP security: tool poisoning | The smooth-talking scam caller | Sandbox demo of a poisoned tool description and how to spot it |
| 2.5 | What's new in MCP (stateless spec, Server Cards, Apps) | Dating profiles for servers | Write a Server Card for 2.2's server |

## Season 3: "Give AI a memory" (RAG and context engineering)

| Ep | Lesson | Comedy angle | Real build |
|---|---|---|---|
| 3.1 | RAG in plain words | Open-book exam vs memorising | Chat with your own PDFs |
| 3.2 | Embeddings and vector search | Dating app for sentences | Semantic search over our video scripts |
| 3.3 | Context engineering > prompt engineering | Prompt engineer fired by a filing cabinet | Messy prompt to a clean CLAUDE.md / Skill |
| 3.4 | Skills: AI learns a job from a text file | Training a new intern with one sticky note | Write one Skill and show before/after |
| 3.5 | Filesystem as memory | Agent's cupboard vs agent's messy room | Agent offloads big tool output to files and greps it |

## Season 4: "Make AI work alone" (agents and pipelines)

| Ep | Lesson | Comedy angle | Real build |
|---|---|---|---|
| 4.1 | What an agent really is (loop: think, act, check) | Intern who won't stop until done | Minimal agent loop from scratch |
| 4.2 | AI pipelines: trigger, steps, checks, output | The night-shift crew | Pipeline: trending topic, research, summary, file; scheduled |
| 4.3 | Folders vs agents | 5 agents arguing in Slack vs 1 intern with a good cupboard | Same task with a 5-agent setup vs numbered folders (ICM, arXiv 2603.16021) |
| 4.4 | Multi-agent: when it actually helps | Too many cooks, and when you need them | Split one task that truly needs parallel agents |
| 4.5 | Human approval and safety rails | The agent that almost emailed your boss | Add an approval step before risky actions |

## Season 5: "Ship it" (production)

| Ep | Lesson | Comedy angle | Real build |
|---|---|---|---|
| 5.1 | Evals: testing AI | Grading your AI like a strict teacher | Write 10 evals for an earlier build |
| 5.2 | Cost control | The AI bill horror story | Cut the cost of a pipeline by 80% (caching, smaller model) |
| 5.3 | Local models | Underdog vs champion | Free local model on a 6 GB GPU vs paid |
| 5.4 | Deploy an AI app | Moving out of mom's house (localhost) | Deploy one build publicly |
| 5.5 | Finale: build a real AI product start to finish | Season-finale montage | Combine everything into one usable tool |

## Rules

- Every episode follows `format/comedy-teaching-format.md`.
- Facts checked against official docs before recording; links in the episode file.
- Order can change with data, but Season 2 (MCP) is the planned launch because it is the hottest topic and the creator's first pick; Season 1 episodes can be slotted later as "Start here" prequels. (Recommendation, creator decides.)
