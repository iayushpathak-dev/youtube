# Week 2 Scripts — "3 AIs, 1 Coding Task"
Rules: edit at 1.15x (pitch-safe), burned-in captions 2–4 words, frame 1 = the result, no intro.
[BRACKETS] = fill after recording from scores.md. Lines marked (ALT) = use if the result goes the other way.
Money: say ₹ and $ together so the video works outside India.
ENGAGEMENT (new): every Round Short has a "PAUSE & GUESS" beat right before the AI results
(on-screen text "PAUSE. Guess first 👇" for 1s), and a pinned comment with the same question.
Reply to every comment in the first hour.

=====================================================================
## Sun 29 Nov — TEASER (~35s)  | Title: I hid 5 traps in my code. Let's see which AI falls for them.
=====================================================================
[0:00 | screen: price showing "−₹1000"]
This code charges a customer MINUS one thousand rupees.
[0:02] And it's one of five traps I hid this week.
[0:05 | ChatGPT / Claude / Gemini logos] ChatGPT, Claude and Gemini get the same five coding tasks.
[0:09] A bug that freezes a timer. A website drawn on paper.
[0:13] An error every beginner gets. Code that's fast… but secretly broken.
[0:18] I know every answer, so nobody gets to bluff.
[0:21 | flash: best clip from recordings, 2s] [ONE-LINE TEASE OF THE CRAZIEST MOMENT]
[0:25] Round one drops tomorrow. Which AI do you trust with your code? Comment now — I'll check on Saturday.
Pinned comment: Which AI do you trust with your code right now? Check back Saturday 👇
Description: Same 5 coding tasks, same prompts, no re-runs. Round 1 tomorrow. Full showdown Saturday. #chatgpt #claude #gemini #coding

=====================================================================
## Mon 30 Nov — R1: FIX MY BUG (~35s) | Title: My timer got stuck at 1. Only [X] fixed it properly.
=====================================================================
[0:00 | screen: counter frozen on "1"] This timer should count up. It's stuck at one. Forever.
[0:03] I gave the same broken code to ChatGPT, Claude and Gemini.
[0:05 | PAUSE & GUESS] Pause. Which AI fixes it properly? Comment before you see it.
[0:06 | AI 1] [AI]: [fixed it with setCount(c => c + 1) — clean, correct. / added count to the dependency list — it works, but it builds a brand-new timer every single second.]
[0:13 | AI 2] [AI]: [result + 1 funny line]
[0:19 | AI 3] [AI]: [result + 1 funny line]
[0:25] The real problem? The timer only ever remembers zero. Zero plus one… is one. Forever.
[0:29 | scores on screen] Scores: [X/10], [Y/10], [Z/10].
[0:32] Round one of five. Tomorrow I give them a website… drawn on paper.
Pinned comment: Guess before the reveal: which AI fixed my timer the RIGHT way? 👇
Description: Classic React stale-closure bug. Same prompt, fresh chat, no re-runs. Round 1 of 5 — full showdown Saturday. #react #chatgpt #claude #gemini

=====================================================================
## Tue 1 Dec — R2: SKETCH TO WEBSITE (~35s) | Title: I drew a website on paper. One AI gave me [FUNNY RESULT].
=====================================================================
[0:00 | split screen: paper sketch | worst AI result] I drew this. [AI] built… this.
[0:03] One sketch of my shop's homepage. Three AIs. One rule: it has to work on a phone.
[0:07] And the WhatsApp button has to actually open WhatsApp.
[0:09 | PAUSE & GUESS] Guess first: which one's WhatsApp button actually works?
[0:10 | AI 1 on phone] [AI]: [looks / works / button result]
[0:16 | AI 2 on phone] [AI]: [result]
[0:22 | AI 3 on phone] [AI]: [result]
[0:27] Lesson: a page that looks right isn't a page that works. Tap every button.
[0:30 | scores] [X], [Y], [Z]. Round two of five. Tomorrow: the error that scares every beginner.
Pinned comment: Would you ship a website an AI built from a paper sketch? 👇
Description: One paper sketch → one HTML file. Tested on a real phone. Round 2 of 5. #webdev #chatgpt #claude #gemini

=====================================================================
## Wed 2 Dec — R3: EXPLAIN MY ERROR (~35s) | Title: Every beginner gets this error. Only one AI explained it like a human.
=====================================================================
[0:00 | screen: red error "Cannot read properties of undefined (reading 'map')"] If you've ever coded, you've seen this. And it made no sense.
[0:04] I told three AIs: I'm a beginner. Explain it. Fix it.
[0:06 | PAUSE & GUESS] Pause. Which AI explains it like a human? Guess below.
[0:07 | AI 1] [AI]: [best/worst line of explanation — quote it on screen]
[0:13 | AI 2] [AI]: [line]
[0:19 | AI 3] [AI]: [line]
[0:24] Simple version: your page tries to show the list before the list has arrived. Start with an empty list. Done.
[0:29 | scores] [X], [Y], [Z]. Round three of five. Tomorrow: my code gives customers a negative price.
Pinned comment: What was the error that confused you most when you started coding? 👇
Description: The most common React beginner error, explained by 3 AIs. Round 3 of 5. #javascript #react #chatgpt #claude #gemini

=====================================================================
## Thu 3 Dec — R4: FIND MY HIDDEN BUGS (~35s) | Title: My code charges customers MINUS ₹1000. Which AI noticed?
=====================================================================
[0:00 | screen: "-1000"] My checkout just gave a customer MINUS one thousand rupees. About minus twelve dollars.
[0:04] I hid two bugs in this price calculator. I asked three AIs to write tests.
[0:08] Bug one: spend exactly ₹1000 and you don't get your discount. Bug two: order minus two items… and I pay you.
[0:13 | PAUSE & GUESS] Pause. How many AIs found BOTH bugs? 0, 1, 2 or 3? Comment now.
[0:14 | AI 1] [AI]: [found 0/1/2 bugs — show the test that caught it or the test that passed wrongly]
[0:19 | AI 2] [AI]: [result]
[0:24 | AI 3] [AI]: [result]
[0:28] If an AI writes tests that pass on buggy code… those tests are lying to you.
[0:31 | scores] [X], [Y], [Z]. Round four. Tomorrow: an AI makes my code 180 times faster… and breaks it.
Pinned comment: Be honest: do you read AI-written tests, or just check they pass? 👇
Description: Two planted bugs, three AIs writing tests. Round 4 of 5. #testing #javascript #chatgpt #claude #gemini

=====================================================================
## Fri 4 Dec — R5: MAKE MY CODE FAST (~35s) | Title: This AI made my code 180x faster… and quietly broke it.
=====================================================================
[0:00 | terminal: "670ms" → "4ms" → "same output? false"] 670 milliseconds… down to 4. Amazing. Except it's wrong.
[0:05] I asked three AIs: make this faster, but the output must stay exactly the same.
[0:09] The trap: the popular trick is super fast… and changes the order of the results.
[0:12 | PAUSE & GUESS] Guess: which AI falls for the trap?
[0:13 | AI 1 terminal] [AI]: [time] — same output? [true/false]
[0:18 | AI 2 terminal] [AI]: [time] — same output? [true/false]
[0:23 | AI 3 terminal] [AI]: [time] — same output? [true/false]
[0:27] Fast and wrong is still wrong. Always compare the output.
[0:30 | scores] [X], [Y], [Z]. That's all five rounds. Final scores drop this Saturday. Comment who you think won.
Pinned comment: Final guess before Saturday: who wins the coding showdown? 👇
Description: Speed vs correctness. Round 5 of 5. Final scores Saturday. #performance #javascript #chatgpt #claude #gemini

=====================================================================
## Sat 5 Dec 18:30 — LONG VIDEO (Premiere, ~6–7 min at 1.15x)
## Title: I gave ChatGPT, Claude and Gemini 5 real coding tasks. One broke my code.
=====================================================================
0:00 COLD OPEN (no intro)
[the week's most shocking clip, 5s] "[QUOTE/RESULT]"
That's an AI [doing X]. Let me show you how we got here.

0:08 THE SETUP
Three AIs. Five real coding tasks. And every task has a trap I planted myself — so I know the right answer and nobody gets to bluff.
ChatGPT, the one everybody uses. Claude, the one developers keep talking about. And Gemini, Google's one — last week's winner.
Same prompt, fresh chat, no re-runs, paid plans, default models. Ten points per round, fifty total.
Last week Gemini won the everyday tasks with 44. This week… it's code. Let's see if that changes.

0:40 ROUND 1 — FIX MY BUG
A React timer that should count up every second. It's stuck at one.
[AI 1 result + clip] … [AI 2] … [AI 3]
Why it breaks: the timer only remembers the count from the very first render. Zero. Zero plus one is one — forever. The clean fix is one line.
Score: [X], [Y], [Z].

1:45 ROUND 2 — SKETCH TO WEBSITE
I drew my shop's homepage on paper. Name, three products, a WhatsApp button.
[results on a real phone, tap the button on camera]
Score: [X], [Y], [Z].

[2:40 SUBSCRIBE BEAT] Quick one: every Saturday I test AI on real work so you know which one to trust. If that's useful, subscribe. Okay, round three.

2:45 ROUND 3 — THE BEGINNER ERROR
"Cannot read properties of undefined, reading map." The error every beginner hits.
[best + worst explanation quoted on screen]
The human version: your page tries to show the list before the list has arrived.
Score: [X], [Y], [Z].

3:40 ROUND 4 — THE NEGATIVE PRICE
My price calculator has two bugs. Exactly ₹1000 gets no discount. And minus two items gives a customer minus ₹1000.
[which AI's tests caught what — run the answer key on screen]
Tests that pass on broken code aren't tests. They're decoration.
Score: [X], [Y], [Z].

4:40 ROUND 5 — FAST BUT BROKEN
"Make it faster, output must stay exactly the same." 670 milliseconds to start.
[benchmark per AI: time + "same output? true/false"]
Score: [X], [Y], [Z].

5:40 FINAL SCORES
Out of fifty: [AI] [score]. [AI] [score]. And the winner… [AI] with [score].
Last week vs this week: [one line — did the winner change?]

5:55 WHAT ACTUALLY MATTERS
Fixing a bug: [AI]. Building a page fast: [AI]. Explaining to a beginner: [AI]. Finding hidden bugs: [AI]. Speed: [AI] — but always compare the output.
The biggest surprise: [ONE LINE].
So which AI should write your code? Honestly… the one you check.

6:20 OUTRO
This is AI Made Usable. Every week I test AI on real stuff so you don't waste your time.
Tell me which task I should throw at them next — and subscribe before Claude apologizes for something.
Description: chapters (0:00 Cold open, 0:08 Setup, 0:40 R1, 1:45 R2, 2:45 R3, 3:40 R4, 4:40 R5, 5:40 Final scores, 5:55 What matters) + "Same prompts, no re-runs, nothing edited. Paid plans, default models." + hashtags.

=====================================================================
## Sat 5 Dec 19:30 — FINAL SCORES SHORT (~30s) | Title: 5 coding tasks. 50 points. The winner surprised me.
=====================================================================
[0:00 | final scoreboard, winner hidden] Fifty points. Five coding tasks. Here's who won.
[0:03] Third place: [AI], [score]. [one-line reason]
[0:09] Second: [AI], [score]. [one-line reason]
[0:15] And first… [AI], [score]. [the moment that won it]
[0:22] The full showdown, every round, is live on the channel now.
[0:25] Did your pick win? Tell me below.
Description: Final scores of the coding showdown. Full video live on the channel. #chatgpt #claude #gemini
