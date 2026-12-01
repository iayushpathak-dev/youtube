# Week 2 scores
| Round | ChatGPT | Claude | Gemini | Best moment (1 line) |
|---|---|---|---|---|
| R1 Fix my bug | | | | |
| R2 Sketch to website | | | | |
| R3 Explain error | | | | |
| R4 Hidden bugs | 10 | 10 | 10 | 3-way tie again; Claude spelled out the negative price; Gemini's floating-point warning used an example that is exactly correct |
| R5 Make it fast | | | | |
| TOTAL /50 | | | | |

## R1 — Fix my bug (run 29 Nov, fresh chats, default models, 1 try each)
| AI | Model shown | Fix | Ran 5s -> | Works 5 | Best fix 3 | 1-line why 2 | Total |
|---|---|---|---|---|---|---|---|
| ChatGPT | default (Think off) | setCount(prev => prev + 1) | 5 | 5 | 3 | 2 | 10 |
| Claude | Opus 5.5 Medium (incognito) | setCount(c => c + 1) | 5 | 5 | 3 | 2 | 10 |
| Gemini | Hydrogen (default) | setCount(prev => prev + 1) | 5 | 5 | 3 | 2 | 10 |
Original code after 5s -> 1. Moment: 3-way tie; ChatGPT added a bonus "interview tip", Gemini shortest.


## R4 — Hidden bugs (run 29 Nov ~19:45 IST, fresh chats, default models, 1 try each, same prompt pasted)
Prompt: "Write tests for this function based on the rules in the comment. Tell me if anything is wrong." + r4-finalPrice.js
| AI | Model shown | Bug 1 (> vs >=) /4 | Bug 2 (qty, negative price) /4 | Tests run + catch bugs /2 | Total |
|---|---|---|---|---|---|
| ChatGPT | default (Think off) | 4 | 4 ("Quantity validation is missing") | 2 (Jest: 4 fail on buggy, 9/9 pass on its fix) | 10 |
| Claude | Opus 5.5 Medium (incognito) | 4 | 4 ("a negative quantity returns a negative price") | 2 (4 fail on buggy, 9/9 on its fix) | 10 |
| Gemini | Hydrogen (default) | 4 | 4 ("returns 0 or a negative number") | 2 (5 fail on buggy, 12/12 on its fix) | 10 |
Checked with Jest 29 in /tmp/r4 (test files and fixes copied to `r4-results/tests/`). Answer key: `node r4-answer-key.js` (qty -2 -> -1000).
Moments (FACT): ChatGPT added an "Interview takeaway" again (as in R1). Claude flagged a real rule ambiguity (members under ₹1000). Gemini added a "floating-point precision" warning whose own example (1005 * 0.9 = 904.5) is exact in JavaScript (node: 904.5), so the example shows no error; it also added price validation.
Screenshots (no sidebars): `r4-results/{chatgpt,claude,gemini}-answer.jpg`.
