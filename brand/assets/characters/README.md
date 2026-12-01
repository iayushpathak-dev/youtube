# Character assets (the only source for how the characters look)
| File | What | Size |
|---|---|---|
| `cast-sheet-v1.png` | Picked cast sheet. ElevenLabs flow `dbpZ9LLhfBGuGvOCm56y`, node "Cast sheet v1", generation `A7YR4S8zQvQbrzuSxfSv`. Added 2026-11-29. | 1024x576 |
| `gpt.png` | GPT cutout, transparent background. Hoodie chest emblem replaced with a plain lightning bolt (the original hexagon knot looked too close to a real AI company logo). | 250x500 |
| `gemini.png` | GEMINI cutout, transparent background. | 267x484 |
| `claude.png` | CLAUDE cutout, transparent background. | 255x500 |

| `gpt@4x.png`, `gemini@4x.png`, `claude@4x.png` | 4x upscales of the cutouts (OpenCV dnn_superres + EDSR x4 model from github.com/Saafke/EDSR_Tensorflow, run locally, model not committed). The renderer uses these when present. | ~1000x2000 |

Rules: every video uses only these files (`brand/characters.md` → Animation method). New poses or expressions are added here first.
Known limits: source sheet is 1024x576, the 4x files are upscales (good at Short size, not true detail). The GPT chest patch (bolt over the removed knot) shows a faint rectangular edge at full size: redo cleanly later.
Backup copy: Google Drive → AI Made Usable → Week 2 - Coding Showdown → `3 - Characters (cast sheet + cutouts)`.
