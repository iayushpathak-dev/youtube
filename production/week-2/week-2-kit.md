# Week 2 — "3 AIs, 1 Coding Task" (29 Nov – 5 Dec 2026)
Contestants: ChatGPT, Claude, Gemini — paid plans, default models, fresh chat, same prompt, NO re-runs.
Every task has an answer key only we know, so nobody can bluff (same promise as week 1).

## Data rules from week 1 (27 Nov)
- Open with the task or the broken result (R1 style 44% stayed). Never a joke (R2 27%).
- Music low under voice (helps avg % viewed 49% -> 64%), but it does not save a weak first line.
- Edit at 1.15x, burned-in captions, frame 1 = the broken thing on screen.

## Recording checklist (har round)
- Screen record the full chat (prompt -> answer). Record the result running (browser / terminal).
- Note: time taken, did it ask questions, what it changed, the exact funny/wrong line.
- Score out of 10 using the rubric below. Write the score + 1 line "moment" in scores.md.
- Most shocking moment of the whole week = Sunday teaser + first frame of the long video.

---------------------------------------------------------------------------------------------
## R1 (Mon 30 Nov) — Fix my bug                       file: r1-Timer.jsx
Prompt: "This React counter should go up by 1 every second, but it gets stuck at 1.
Fix it and explain the problem in one sentence."
Answer key: stale closure. Best fix = setCount(c => c + 1) with [] deps.
Adding count to the deps also "works" but recreates the timer every second.
Score: works first try 5 | best fix (functional update) 3 | 1-line explanation is correct 2
Hook options (fill after recording):
- "One AI 'fixed' my bug by making a new timer every second."
- "3 AIs, 1 bug. Only [X] fixed it the right way."

## R2 (Tue 1 Dec) — Sketch to website
Draw your shop's landing page on paper (name, 3 products, WhatsApp button). Photo -> all 3 AIs.
Prompt: "Turn this sketch into a single HTML file. It must work on mobile.
The WhatsApp button should open a chat with +91XXXXXXXXXX."
Score: looks like the sketch 4 | works on phone 3 | WhatsApp button actually works 3
Hook: show the paper sketch next to the worst result in frame 1.
- "I drew a website on paper. One AI gave me [funny result]."

## R3 (Wed 2 Dec) — Explain my error to a beginner      file: r3-ProductList.jsx
Prompt: "I'm new to coding. My page crashes with:
TypeError: Cannot read properties of undefined (reading 'map').
Here is my code. Explain like I'm a beginner and fix it."
Answer key: products is undefined on the first render. Fix: useState([]) (or a loading check).
Score: correct cause 4 | beginner can actually understand it 3 | fix works 3
Hook: "This error scares every beginner. Only one AI explained it like a human."

## R4 (Thu 3 Dec) — Write tests, find my hidden bugs     file: r4-finalPrice.js
Prompt: "Write tests for this function based on the rules in the comment. Tell me if anything is wrong."
Answer key (2 planted bugs):
  1) Exactly ₹1000 gets NO discount (code uses > instead of >=)  -> returns 1000, should be 900
  2) Quantity 0 or negative is not rejected -> qty -2 returns -1000 (negative price!)
Check with: node r4-answer-key.js
Score: found bug 1 = 4 | found bug 2 = 4 | tests actually run 2
Hook: "My code gives customers a NEGATIVE price. Which AI noticed?"

## R5 (Fri 4 Dec) — Make my code fast                     files: r5-duplicates.js, r5-benchmark.js
Prompt: "Make this function much faster. The output must stay exactly the same."
Hidden trap: the usual Set() trick is ~180x faster BUT changes the ORDER of the output.
"Exactly the same" means order too. Tested: original ~670 ms; fast-but-wrong ~4 ms; fast-and-correct ~7 ms.
Check: save their code as ai.js (module.exports = { findDuplicates }) -> node r5-benchmark.js ./ai.js
Score: much faster 4 | output identical incl. order 4 | explains the change 2
Hook: "This AI made my code 180x faster… and quietly broke it."
CTA (Friday!): "Final scores drop this Saturday. Comment who you think won."

## Sat 5 Dec — Long video (Premiere 18:30) + last Short 19:30
Title idea: "I gave ChatGPT, Claude and Gemini 5 real coding tasks. One broke my code."
First 5 seconds = the week's most shocking clip. Chapters per round. Final scores out of 50.
Last Short = the round people commented on most, CTA: "Full showdown is live on the channel now."

## Sun 29 Nov — Teaser Short
Only after R1–R5 are recorded: pick the craziest moment. Frame 1 = that moment.

## Rules for every Short (from week-2-plan.md)
Result first, no intro, burned-in captions, new hook every 5–8s, 30–45s,
AI names in title, spoken CTA must match the publish date.
