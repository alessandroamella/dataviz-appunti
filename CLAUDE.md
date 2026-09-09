# Data Visualization course notes (Obsidian vault)

This repo **is** the Obsidian vault (its `.obsidian/` config sits at the repo root); the notes live in `appunti/`, alongside their source material: personal study notes for **Data Visualization, Fall 2026** (Aarhus University, Department of Computer Science, lecturer Hans-Jörg Schulz). It is not a codebase. The job here is to help the user *understand* the material and turn it into good notes, not to write or maintain software.

## Layout

- `.obsidian/` — vault config at the repo root, don't touch. The vault root *is* the repo root, so every folder below is visible to Obsidian.
- `appunti/` — the notes themselves, one `.md` per lecture (see naming below).
- `appunti/assets/` — **the single place for every image embedded in a note**. Flat, no subfolders. Naming is `lectureNN-pPPP.png` where `PPP` is the **page number in `docs/lectureNN.pdf`** (e.g. `lecture02-p046.png` = p. 46 of `docs/lecture02.pdf`), plus hand-named figures for crops/variants (`lecture02-gestalt-example-041.png` — descriptive slug + page number).
- `docs/` — **the main source material**: the lecturer's slide decks, one per lecture, `lectureNN.pdf`. These are big (40–70 MB each, image-heavy slides).
- `subtitles/` — auto-generated Panopto transcripts of the lectures, `YYYY-MM-DD - lectureN.srt`. The date in the subtitle filename is the *recording* date and does **not** always match the date in the note filename — match by lecture number, not by date.

Notes live in `appunti/` and images in `appunti/assets/`, but images are embedded as **bare wikilinks** (`![[lecture02-p046.png]]`) — Obsidian resolves them by filename anywhere in the vault, so no path prefix is used. Keep it that way.

Everything under `docs/` and `appunti/assets/` is tracked with **git LFS** (see `.gitattributes`) — the decks and every embedded image. Drop new PDFs/PNGs in those folders and they go to LFS automatically; no extra step needed.

The user will keep dropping new PDFs into `docs/` and new `.srt` files into `subtitles/`, and ask for notes to be written or extended in `appunti/`.

## Course outline (from the deck's recurring agenda slide)

1. Introduction — 2. Visual Encoding — 3. Basic Chart Types — 4. Interaction — 5. Visualization Design — 6. Data Preprocessing — 7. Recap 1st Half — 8. Multivariate DataVis — 9. Temporal DataVis — 10. Geospatial DataVis — (and the later half continues from there).

Useful for placing a new deck in context: a lecture is one numbered section of this outline.

## Note conventions (match existing files exactly)

- Filename: `YYYY-MM-DD - Lecture N.md`, in `appunti/` (e.g. `2026-08-31 - Lecture 2.md`). The date is the lecture date. Don't use `:` in filenames — Obsidian rejects it.
- **Language: follow the note you're in.** The existing notes differ — `Lecture 1` is written in Italian, `Lecture 2` in English. When extending a note, match its language; when starting a new note, ask or default to English (the most recent note's language). Either way **technical terminology stays in English** (*mark*, *channel*, *visual encoding*, *ordinal*, *categorical*, *color scale*, *overplotting*, *pre-attentive*, *Gestalt*) — the exam is in English.
- Structure: `##`/`###` headings per topic/subtopic; `---` between major sections. Lecture 1 numbers its top-level sections (`## 1. Che cos'è la Data Visualization?`), Lecture 2 doesn't — follow the file.
- Heavy use of **bold** for key terms, `-` bullet lists, and Markdown tables for side-by-side comparisons (e.g. the operations × data-types matrix with ✅ cells).
- Blockquotes (`>`) for verbatim definitions/quotes from slides or the lecturer, with the citation (`*(Card, 2008)*`, `[Stevens 1946]`, `Munzner 2014`).
- Math in LaTeX: inline `$...$`, display `$$...$$` — Obsidian renders both natively. Also used for pipelines/flows (`$\text{Raw Data} \xrightarrow{\text{Data Analysis}} \dots$`).
- Fenced code blocks are fine for little ASCII taxonomies/trees when a table would be overkill.
- Images: **one convention only** — bare Obsidian wikilink, `![[lecture02-p046.png]]`. No Markdown links, no path prefix, no alt text.
- Don't invent structure/sections beyond what's needed to capture the material — no filler, no restating the obvious.

## Workflow for turning a deck into notes

1. Read the deck's text first: `pdftotext -f <first> -l <last> docs/lectureNN.pdf -` (extraction is clean on these decks). Grep/`sed -n` it rather than opening the PDF; go to the PDF/images only for figures and layout. For a whole deck, dump once to the scratchpad and grep that.
2. Convert relevant slide pages to images with `pdftoppm`, keeping the page-number correspondence:
   `pdftoppm -png -r 150 -f <page> -l <page> docs/lecture03.pdf appunti/assets/lecture03-p` (pdftoppm appends the zero-padded page number, giving `lecture03-p003.png` — rename to the 3-digit form if it pads differently).
3. Trim whitespace borders with ImageMagick: `convert in.png -trim +repage out.png` (or `mogrify -trim` in place). For a crop of part of a slide, save it under a descriptive name + page number (`lecture02-gestalt-example-041.png`).
4. Only save/embed images that add real value (diagrams, chart examples, tables, formulas, anything perceptual that *has* to be seen) — don't screenshot pure bullet-text slides that are easily transcribed. This is a visualization course, so the bar for "worth an image" is genuinely lower here than in a text course: the slides' example charts, illusions, color scales and Gestalt figures *are* the content.
5. `grep` the matching `subtitles/*.srt` for the topic to catch what the lecturer said but isn't on the slide (asides, extra examples, emphasis, warnings about what's examinable, things glossed over). Fold those in as prose or bullets, not just slide transcription. Note the `.srt` header says edits may have been applied — treat odd wording as transcription noise, not as the lecturer's claim.
6. Write/extend the note in `appunti/`, following the conventions above.

## What "helping" means here

- Explain concepts clearly, correctly, and at the right level — the user is using this as a learning tool, not a transcription service.
- The existing notes expand well beyond the slides: they unpack terse bullets into worked micro-examples (what "interpolate" actually means for ordinal data, why an OS version number isn't a quantity), add tables the slides don't have, and add "perché?" digressions. **That style is wanted** — when something is subtle, expand on it rather than copying the slide verbatim.
- **Show, don't just tell.** This is a course about visual explanation, so use visuals: slide crops, Markdown tables, ASCII diagrams, and — when a concept would be clearer with a purpose-built figure that the slides don't provide — generate one (Python/matplotlib, Bun/Node, D3-to-SVG, whatever) into `appunti/assets/` and embed it. Good candidates: a color scale rendered out, a bad-vs-good chart pair, a perceptual-bias demo.
- Flag when something in the slides/subtitles seems inconsistent, or when you're inferring beyond what's stated.
- Treat file edits like any other content edit — still confirm before anything destructive. No commit/push automation assumed; commit only when asked.
