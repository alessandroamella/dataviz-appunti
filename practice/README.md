# Practice banks

`banks/LNN.yaml` holds the questions of one lecture. `python3 practice/build.py` checks every bank, crops the images and writes the page data to `practice/site/`. `index.html`, `trainer.js` and `draw.js` are the page. The artifact has nine files: those three plus the generated `lectures.json`, `images.json`, `answer-images.json`, `critiques.json`, `critique-images.json` and `draw-libs.js` (`data/` and `img/` are only intermediate). On a fresh clone run `python3 practice/figures.py` first.

Results are private to each viewer. `trainer.js` stores every row in the browser first, then moves it to `data/users/<id>` in the artifact's database, which nobody else can read. Viewers who may not write there (people outside the owner's Claude organization) keep their rows in the browser. The artifact must declare `db`, `user`, `sample`, `dictation` and `tts`; `sample` needs `images: true`, so that Claude can look at the chart when it grades a critique (without it, it grades from the key points). Claude calls count against the plan of whoever has the page open. The model is set in `ASK` in `trainer.js`.

## Format

Every bank has `title`, `note` (file name in `appunti/`) and `questions`. Each question has `t` (type), `topic` (2-3 words), `q` and `ref`.

| `t` | Fields | Answered by |
| --- | --- | --- |
| `mc` | `opts` (4, **the first one is right**, the page shuffles them), `why` | one click |
| `multi` | `right`, `wrong` (lists), `why` | several ticks |
| `term` | `a` (accepted spellings, best one first), `why` | typing the term, compared locally |
| `free` | `points` (3-5, what a complete answer contains), `model` (spoken answer) | free text, graded by Claude against `points` |
| `oral` | `points`, `model`, `follow` (list of `q` + `a`) | a spoken dialogue with follow-ups |

- `ref`: start of a heading in the note, without `#`. For a heading that occurs twice write `Parent > Child`. The page shows that section after the answer, and Claude gets it for grading.
- `img`: a file in `appunti/assets/`. Optional `crop: x y w h`, in percent. Look at the image first: it must not give the answer away (titles, captions, legends).
- `id` (optional): only for a question that replaces another one, e.g. `term4b` in the place of `term4`. Then old results don't count for the new question and the other ids stay the same.
- YAML: put the value in double quotes if it contains `: ` or ` #`, or starts with a quote or special character.

## Figures after the answer

`banks/answers.yaml` gives a question (by id) a figure that appears after the answer: `img`, `cap` and optional `crop`. `img` is a file in `appunti/assets/` or the name of a function in `figures.py`, which draws the comparisons that the slides don't have, usually the right choice next to the wrong ones. Figures with invented numbers say "Made-up data".

## Charts drawn by Claude

In "Ask Claude" the model can call `draw_chart` (in `trainer.js`). It writes JavaScript, and `draw.js` runs it in a Web Worker without network or access to the page, with d3 and Vega-Lite, and shows the SVG as an image. Errors and colliding labels go back to Claude, which corrects them. Python (Pyodide) is not possible, because the page may not fetch from other sites. `build.py` downloads the libraries in fixed versions into `draw-libs.js`; delete that file after changing a version.

## Writing rules

- Per lecture: about 20 questions, with 5 `free` and 1 `oral` (last). 3-6 questions with an image.
- Only facts that are in the note. Nothing the note marks as out of syllabus, uncertain or skipped in class. Skip logistics.
- Ask for understanding (why, when, what goes wrong, what instead). The test: if somebody can answer from memory without understanding, rewrite it. No names of datasets, authors, effects, laws or algorithms. `term` is only for words you need to talk about a chart (channel, expressiveness, overplotting) or for chart types, plus what the lecturer named as an exam question.
- Wrong options are plausible misconceptions, about as long as the right one and clearly wrong. No "all of the above".
- `why` says why the right one is right and what is wrong about the tempting one. 1-3 sentences.
- Plain, short English that a student could say at an oral exam. No em dashes, no "not X but Y" flourishes.
- Critiques of charts live in `critiques.yaml`: don't turn the "Vis critique" sections into questions.

## Critiques

`banks/critiques.yaml` holds one entry per chart. The student gets 7 minutes, speaks or types a whole critique, and the examiner asks up to three questions afterwards.

- `name` is shown next to the result, so it must not reveal a flaw. `note` and `ref` point to the solution; `start` cuts off everything before that text.
- `img` is the original chart. `hide: x y w h` (percent) paints over something that is not part of it. `fix` shows a better version after grading.
- `facts`, `killer` (the one error that sinks the chart), `flaws`, `fixes` and `good` become the key points, in this order. Alternatives go in one point with "or".
- `follow` has the examiner's likely questions with answers, `model` a spoken critique of about 160 words.
- `own` says so when the key points don't come from the lecturer.
