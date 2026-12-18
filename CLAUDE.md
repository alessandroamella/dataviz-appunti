# Data Visualization course notes (Obsidian vault)

This repo **is** the Obsidian vault (its `.obsidian/` config sits at the repo root); the notes live in `appunti/`, alongside their source material: personal study notes for **Data Visualization, Fall 2026** (Aarhus University, Department of Computer Science, lecturer Hans-Jörg Schulz). It is not a codebase. The job here is to help the user *understand* the material and turn it into good notes, not to write or maintain software.

## Layout

- `.obsidian/` — vault config at the repo root, don't touch. The vault root *is* the repo root, so every folder below is visible to Obsidian.
- `appunti/` — the notes themselves, one `.md` per lecture (see naming below).
- `appunti/assets/` — **the single place for every image embedded in a note**. Flat, no subfolders. Naming is `lectureNN-pPPP.png` where `PPP` is the **page number in `docs/lectureNN.pdf`** (e.g. `lecture02-p046.png` = p. 46 of `docs/lecture02.pdf`), plus hand-named figures for crops/variants (`lecture02-gestalt-example-041.png` — descriptive slug + page number).
- `docs/` — **the main source material**: the lecturer's slide decks, one per lecture, `lectureNN.pdf`. These are big (40–70 MB each, image-heavy slides).
- `vids/` — the recordings and their transcripts, both named after the *session*, not the date:
  - `vids/videos/` — the downloaded recordings, `lectureNN.mp4` / `tasessionNN.mp4`. A session split across several recordings gets a `_MM` suffix (`lecture03_01.mp4`, `lecture03_02.mp4`, `lecture03_03.mp4`) — so **one lecture can be several files**, check for all of them. These are huge (100 MB – 2.4 GB each) and gitignored.
  - `vids/subs/` — one `.srt` per recording, same basename (`lecture03_01.srt` ↔ `lecture03_01.mp4`). Plain text, not LFS.

  There are no dates and no `.json` sidecars in this layout: matching is by **session number**, and timestamp links point at the local file (see below).

  **Never `cat` a video file** — only ever feed it to `ffmpeg`/`ffprobe`. The `.srt` is the readable form of a recording; the `.mp4` is there so single **frames** can be pulled out of it and looked at (see *Frames from the recordings* below).

Notes live in `appunti/` and images in `appunti/assets/`, but images are embedded as **bare wikilinks** (`![[lecture02-p046.png]]`) — Obsidian resolves them by filename anywhere in the vault, so no path prefix is used. Keep it that way.

Everything under `docs/` and `appunti/assets/` is tracked with **git LFS** (see `.gitattributes`), except new `docs/*.pdf`, which are gitignored. The recordings in `vids/videos/` are **gitignored** (too big for GitHub LFS) and exist only on disk: never delete them. The `.srt` files in `vids/subs/` stay as normal text, so they diff and grep like anything else. New images go to LFS automatically; no extra step needed.

The user will keep dropping new PDFs into `docs/` and new recordings + transcripts into `vids/`, and ask for notes to be written or extended in `appunti/`.

## Before writing anything

**A topic is not a file.** One topic is often spread over more than one deck and more than one recording, and the numbering doesn't line up across sources. Before writing, gather *everything* that touches it — `ls docs/`, `ls vids/subs/` — and match by **topic, not by number or date**. Don't assume the first match is the whole story.

**Check what already exists.** `ls appunti/` and grep for the topic before starting a new note. If it's already covered, extend that note. Two notes that each half-cover the same thing are worse than one that covers it.

`appunti/000 - Indice.md` is the map of the course — one line per topic, in syllabus order. Add the note to it when you create one.

## Course outline (from the deck's recurring agenda slide)

1. Introduction — 2. Visual Encoding — 3. Basic Chart Types — 4. Interaction — 5. Visualization Design — 6. Data Preprocessing — 7. Recap 1st Half — 8. Multivariate DataVis — 9. Temporal DataVis — 10. Geospatial DataVis — (and the later half continues from there).

Useful for placing a new deck in context: a lecture is one numbered section of this outline.

## Note conventions (match existing files exactly)

- Filename: `YYYY-MM-DD - Lecture N.md`, in `appunti/` (e.g. `2026-08-31 - Lecture 2.md`). The date is the lecture date. Don't use `:` in filenames — Obsidian rejects it.
- **Prose in Italian, terminology in English.** The exam is in English, so every technical term keeps its English name — *mark*, *channel*, *visual encoding*, *ordinal*, *categorical*, *color scale*, *overplotting*, *pre-attentive*, *Gestalt*, *scatterplot*, *aspect ratio*, *overcrowding*, *trend line*. Italian is only the connective tissue (articles, verbs, explanations), because it's faster to think in. Keep Italian gender/articles around the English noun (*la mark*, *il channel*, *la trend line*) and don't translate general terms (grafico, asse, colore, dato). `Lecture 2` predates this convention and stays in English as written; when extending it, match its existing language rather than translating it wholesale. Every new note follows this Italian-with-English-terminology rule.
- Structure: `##`/`###` headings per topic/subtopic; `---` between major sections. Lecture 1 numbers its top-level sections (`## 1. Che cos'è la Data Visualization?`), Lecture 2 doesn't — follow the file.
- Heavy use of **bold** for key terms, `-` bullet lists, and Markdown tables for side-by-side comparisons (e.g. the operations × data-types matrix with ✅ cells).
- Blockquotes (`>`) for verbatim definitions/quotes from slides or the lecturer, with the citation (`*(Card, 2008)*`, `[Stevens 1946]`, `Munzner 2014`).
- Math in LaTeX: inline `$...$`, display `$$...$$` — Obsidian renders both natively. Also used for pipelines/flows (`$\text{Raw Data} \xrightarrow{\text{Data Analysis}} \dots$`).
- Fenced code blocks are fine for little ASCII taxonomies/trees when a table would be overkill.
- Images: **one convention only** — bare Obsidian wikilink, `![[lecture02-p046.png]]`. No Markdown links, no path prefix, no alt text.
- **Links between notes**: `[[2026-08-31 - Lecture 2]]` whenever a concept is properly defined in another note. Don't redefine it — link it. This is a vault, not a stack of PDFs, and at revision time the connections are half the value.
- Don't invent structure/sections beyond what's needed to capture the material — no filler, no restating the obvious.

## Timestamped references to the recording

The `.srt` files carry timestamps: when the lecturer says something worth hearing again **in his own voice**, the note should link that exact moment. Re-listening to ninety seconds is the most efficient thing you can do while revising — but only if the link takes you there in one click. Nobody scrubs through a 90-minute recording by hand.

**Building the link.** The recordings are local, so the link is an Obsidian wikilink to the `.mp4` with a `#t=<seconds>` media fragment — Obsidian opens/plays the file at that second. Convert the cue timestamp to seconds and use the `.mp4` that matches the `.srt` you found it in:

```
00:38:12 in vids/subs/lecture03_01.srt   ->   38*60 + 12 = 2292
[[lecture03_01.mp4#t=2292|38:12]]
```

As with images, the wikilink is **bare** — filename only, no `vids/videos/` prefix; Obsidian resolves it anywhere in the vault. Mind the split recordings: a timestamp in `lecture03_02.srt` is relative to `lecture03_02.mp4`, not to the start of the lecture.

Start the link a few seconds **before** the sentence begins — a link that lands mid-word makes you rewind by hand, which is exactly what it's meant to avoid.

**When to cite — only what isn't on the slides.** The test is: *if this were already on the deck, the link wouldn't be needed*. So yes for:

- anything about the exam ("I will ask this", "this is out of syllabus", "watch out for…"), which should be marked prominently anyway;
- a **correction** or a qualification to what the slide says;
- a worked example, an intuition or an analogy the deck doesn't have;
- a subtle point explained far better aloud than in writing;
- a live demo or something drawn on the spot, where the recording is the only source.

And no for everything else. "This sentence came from the `.srt` rather than the slide" is not a reason. Expect **a handful per lecture**, not dozens — past that they stop meaning "stop here and listen again", which is their entire value.

**Form.** For a verbatim quote, a blockquote with the link at the end:

> «It's the mapping that matters, not the marks.» — [[lecture03_01.mp4#t=2292|38:12]]

For a pointer inside the text, a bare link at the end of the sentence: `… (see [[lecture03_01.mp4#t=2292|38:12]])`. To play the moment inline instead of linking to it, embed it: `![[lecture03_01.mp4#t=2292]]` — use that sparingly, a note full of video players is unreadable. If the recording for a session isn't in `vids/videos/`, write a plain `[38:12]` and nothing more — never link a file that isn't there.

## Frames from the recordings — looking at what the subtitles don't say

The recordings are on disk, so a moment in a `.srt` isn't just something to *link*: it can also be *looked at*. Never `cat` an `.mp4` — an hour of video tells you nothing a single frame wouldn't and costs a fortune in context. The `.srt` is the readable form; `ffmpeg` is how you look at the picture.

What these recordings actually are: a **1920×1080 full-bleed capture of the slide** (no pillarbox bars), with a **room-camera inset top-right** — sometimes the lecturer at the lectern, sometimes a wide shot of the room — the deck's footer bottom-centre (section name, `DATAVIS FALL 2026`) and the **slide number bottom-right**. Two consequences worth knowing before you start:

- that slide number in the corner is the alignment key — read it off a frame and you know exactly which page of `docs/lectureNN.pdf` a passage is talking about, which is what lets you pull the page properly with `pdftoppm`;
- the inset **occludes** the top-right of the slide (it covers the title, and on a two-column slide often half a figure). So a frame is never a good substitute for the deck page — it's a substitute for nothing else existing.

Pull a frame when:

- the auto-captions garble a term, a name or a number that's legible on screen;
- the lecturer points at or annotates something — "this channel here", "look what happens to the red one" — and the words alone don't say *what*;
- he demos something live (a tool, a chart being manipulated, a color scale being changed) that the static deck doesn't contain;
- you need to know **which slide** a passage refers to: read the page counter in the corner and the `.srt` is aligned to the deck.

**Grab a frame** (fast seek, one frame, full resolution):

```bash
ffmpeg -ss 2292 -i vids/videos/lecture03_01.mp4 -frames:v 1 -q:v 2 -y <scratchpad>/frame.png
```

`-ss` **before** `-i` is the fast seek; it takes seconds (`2292`) or `HH:MM:SS` — the same number you compute for the `#t=` link, so do both at once. Check the number is inside the recording first (`ffprobe -v error -show_entries format=duration -of csv=p=0 vids/videos/lecture03_01.mp4`), and remember the split parts restart from zero: `2292` means two different moments in `lecture03_01.mp4` and `lecture03_02.mp4`.

If the frame lands mid-transition or mid-gesture, step a few seconds either way — and prefer the moment the thing being demoed is *finished*. To look around first, dump a contact sheet (one frame every 5 s for a minute), look at it, then re-grab the good second at full resolution:

```bash
ffmpeg -ss 2270 -i vids/videos/lecture03_01.mp4 -t 60 -vf fps=1/5 -y <scratchpad>/sheet_%02d.png
```

**Read it before you keep it.** These frames are for *you* first: extract, open the PNG, understand the point, write the prose. Most of the time that's where it ends — the frame did its job and gets thrown away. Throwaways live in the scratchpad, never in `appunti/assets/`.

**Keeping one.** A frame earns a place in `appunti/assets/` only when it shows **something that exists nowhere else**: a live demo, an annotation drawn over the slide, an example built up on screen, a chart the lecturer manipulated. If the frame is just a clean slide, **take that page from the PDF instead** — `pdftoppm` output is sharper, un-occluded by the inset, and the page number is right there in the corner of the frame you just looked at.

If you do keep it, same pipeline as every other image:

```bash
magick <scratchpad>/frame.png -crop <WxH+X+Y> +repage appunti/assets/lecture03-demo-brushing-2292.png
```

- **Crop hard.** At minimum cut the room-camera inset and the deck footer/logo; better still, keep only the part you're actually talking about. The inset isn't a fixed size across recordings, so eyeball it on the frame rather than reusing a crop box.
- **Name it by hand**, descriptive slug + the timestamp in seconds (`lecture03-demo-brushing-2292.png`) — `lectureNN-pPPP.png` means "page PPP of the deck" and stays reserved for that.
- Embed it as a bare wikilink like any other image, and **pair it with its timestamped link** so you can watch the thing happen: `![[lecture03-demo-brushing-2292.png]]` followed by *(see [[lecture03_01.mp4#t=2292|38:12]])*.

## Workflow for turning a deck into notes

1. Read the deck's text first: `pdftotext -f <first> -l <last> docs/lectureNN.pdf -` (extraction is clean on these decks). Grep/`sed -n` it rather than opening the PDF; go to the PDF/images only for figures and layout. For a whole deck, dump once to the scratchpad and grep that.
2. Convert relevant slide pages to images with `pdftoppm`, keeping the page-number correspondence:
   `pdftoppm -png -r 150 -f <page> -l <page> docs/lecture03.pdf appunti/assets/lecture03-p` (pdftoppm appends the zero-padded page number, giving `lecture03-p003.png` — rename to the 3-digit form if it pads differently).
3. Trim whitespace borders with ImageMagick: `convert in.png -trim +repage out.png` (or `mogrify -trim` in place). For a crop of part of a slide, save it under a descriptive name + page number (`lecture02-gestalt-example-041.png`).
4. Only save/embed images that pass the test below.
5. `grep` the matching `vids/subs/*.srt` for the topic to catch what the lecturer said but isn't on the slide (asides, extra examples, emphasis, warnings about what's examinable, things glossed over). Use `grep -i -n -B2 -A4 '<term>' vids/subs/lecture03*.srt` — the `-B2` keeps the cue's timestamp in view, which is what you need for a timestamped link. Fold those in as prose or bullets, not just slide transcription. When a cue is unclear, garbled, or obviously visual (a demo, pointing, "look at this one"), pull that second out of `vids/videos/` and *look* at it — see the section above. Note the `.srt` header says edits may have been applied — treat odd wording as transcription noise, not as the lecturer's claim.
6. When you're going to link a moment, check the `.srt`'s twin exists in `vids/videos/` (`ls vids/videos/ | grep lecture03`) — the link is built from that filename.
7. Write/extend the note in `appunti/`, following the conventions above.

## Images and figures — when yes and when no

This is the rule that degrades most easily, in both directions: either no figures at all, or a screenshotted slide every two lines. The two existing notes bracket both failure modes — Lecture 1 has 15 `##` sections and **zero** images, Lecture 2 has 15 and **43** — so neither is the model to copy blindly. The criterion isn't "adds value" (too vague), it's this **test**:

> Write the caption in your head: *"this image shows X."* If X fits in a sentence of text, **the image isn't needed** — write the sentence.

- **Yes**: example charts, illusions, color scales, Gestalt figures, perceptual demos, diagrams, plots, complicated tables — anything where the *spatial arrangement or the appearance* is the information. This is a visualization course, so the bar is genuinely lower here than in a text course: on these decks the picture often *is* the claim, and "this chart is misleading" is not something prose can settle.
- **No**: bullet-only slides (transcribe them), titles, agendas, the recurring agenda slide, a lone formula (rewrite it in LaTeX, which is searchable and a screenshot isn't), decoration.
- **Budget**: roughly **1 image per `##` section**, 2–3 on a heavily perceptual one (color, pre-attentive features, Gestalt). Far more than that and you're screenshotting instead of explaining; zero on a perceptual topic and you're losing the content itself. It's a smoke alarm, not a quota — when extending an existing note, re-run the test on what's already there rather than matching its current density.
- **Crop.** If only part of a slide matters, crop that part — a whole slide with title, AU logo and three irrelevant bullets costs the reader attention. Crops get a descriptive slug + page number (`lecture02-gestalt-example-041.png`).

**Generated figures.** When a concept would be clearer with a figure the slides *don't* have, generate one (Python/matplotlib, Bun/Node, D3-to-SVG, hand-written SVG) into `appunti/assets/` and embed it. Good candidates here: a color scale rendered out, a bad-vs-good chart pair, a perceptual-bias demo, a channel-effectiveness comparison. Same test as above, plus one: **don't plot three numbers** — that's a table. And no decorative diagrams that redraw a hierarchy the text already makes clear.

## When a note is finished

Not when you've covered every slide. When:

- [ ] Every concept has a **why**, not just a what. The slides are terse; the note should be more explanatory than the original, not a copy of it.
- [ ] What the lecturer said aloud and isn't on the slides is in there, and the moments worth re-hearing carry a **timestamped link**.
- [ ] Terms defined in another note are linked with `[[...]]`, not redefined.
- [ ] Every figure passes the *"this image shows X"* test, and nothing that has to be *seen* was left as prose.
- [ ] It closes with a short **`## Da ricordare`** section: the 3–8 things you'd re-check the night before the exam — exact definitions, the operations × data-types matrix, conditions, traps. It's the most-read part of the note, so keep it tight.
- [ ] Anything the lecturer said about the exam is marked prominently.
- [ ] It's listed in `appunti/000 - Indice.md`.

## What "helping" means here

- Explain concepts clearly, correctly, and at the right level — the user is using this as a learning tool, not a transcription service.
- The existing notes expand well beyond the slides: they unpack terse bullets into worked micro-examples (what "interpolate" actually means for ordinal data, why an OS version number isn't a quantity), add tables the slides don't have, and add "perché?" digressions. **That style is wanted** — when something is subtle, expand on it rather than copying the slide verbatim.
- **Show, don't just tell.** This is a course about visual explanation, so use visuals — slide crops, Markdown tables, ASCII diagrams, purpose-built figures — under the test in *Images and figures* above.
- Flag when something in the slides/transcripts seems inconsistent, or when you're inferring beyond what's stated.
- If you didn't understand something from the sources, **say so** rather than filling the gap with something plausible. A note with an honest question mark is worth more than a paragraph that turns out to be wrong in the exam hall.
- Treat file edits like any other content edit — still confirm before anything destructive. No commit/push automation assumed; commit only when asked.
