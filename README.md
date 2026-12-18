# Data Visualization — course notes

Personal study notes for **Data Visualization** (Fall 2026), Aarhus University, Department of Computer Science — lecturer *Hans-Jörg Schulz*.

This repository **is** an [Obsidian](https://obsidian.md) vault: open the repo root as a vault and everything resolves. It is not a codebase — the notes and their source material are the content.

## Layout

| Path | What's in it |
| --- | --- |
| `appunti/` | The notes, one Markdown file per lecture: `YYYY-MM-DD - Lecture N.md` (lecture date). |
| `appunti/assets/` | Every image embedded in a note. Flat, no subfolders. |
| `docs/` | The lecturer's slide decks, `lectureNN.pdf` (40–70 MB each, image-heavy). |
| `vids/videos/` | The lecture recordings, `lectureNN.mp4` / `tasessionNN.mp4` (a session split over several recordings gets a `_MM` suffix: `lecture03_01.mp4`). |
| `vids/subs/` | One `.srt` transcript per recording, same basename — `lecture03_01.srt` ↔ `lecture03_01.mp4`. |
| `.obsidian/` | Vault config. |

Recordings and transcripts are named after the **session**, not the date, so they're matched to a note by lecture number. One lecture can be several files — check for every `_MM` part.

### Linking a moment in a recording

A note links a spot in the lecture with an Obsidian media fragment on the bare filename: `[[lecture03_01.mp4#t=2292|38:12]]` opens the recording at 38:12 (`38*60 + 12 = 2292`). Timestamps are relative to their own part, not to the start of the lecture.

A frame worth keeping — a live demo, something drawn on the whiteboard — is extracted to `appunti/assets/` and embedded like any other image:

```sh
ffmpeg -ss 2292 -i vids/videos/lecture03_01.mp4 -frames:v 1 -q:v 2 \
  appunti/assets/lecture03-demo-brushing-2292.png
```

### Image naming

`lectureNN-pPPP.png`, where `PPP` is the page number in `docs/lectureNN.pdf` — `lecture02-p046.png` is p. 46 of `docs/lecture02.pdf`. Crops and hand-made figures get a descriptive slug plus the page number: `lecture02-gestalt-example-041.png`.

Images are embedded as **bare wikilinks** — `![[lecture02-p046.png]]` — with no path prefix; Obsidian resolves them by filename anywhere in the vault.

### Git LFS

`docs/**` and `appunti/assets/**` are tracked with [Git LFS](https://git-lfs.com) (see `.gitattributes`). Install it before cloning:

```sh
git lfs install
git clone <repo-url>
```

New files dropped into those folders go to LFS automatically, except `docs/*.pdf`, which is gitignored. The recordings in `vids/videos/` are gitignored too (too big for GitHub LFS): they live only on disk, re-download them from Panopto. The `.srt` files in `vids/subs/` are plain text and stay out of LFS.

## Course outline

1. Introduction — 2. Visual Encoding — 3. Basic Chart Types — 4. Interaction — 5. Visualization Design — 6. Data Preprocessing — 7. Recap 1st Half — 8. Multivariate DataVis — 9. Temporal DataVis — 10. Geospatial DataVis — (continues in the second half).

Each lecture is one numbered section of this outline.

## Note conventions

- **Language follows the file.** Lecture 1 is in Italian, Lecture 2 in English; new notes default to English. Technical terminology stays in English either way (*mark*, *channel*, *visual encoding*, *ordinal*, *pre-attentive*, *Gestalt*, …) — the exam is in English.
- `##` / `###` headings per topic, `---` between major sections. Bold for key terms, bullet lists, Markdown tables for side-by-side comparisons.
- Blockquotes for verbatim slide/lecturer definitions, with the citation (*(Card, 2008)*, `[Stevens 1946]`, `Munzner 2014`).
- Math in LaTeX: inline `$...$`, display `$$...$$`.
- No `:` in filenames — Obsidian rejects it.

## Turning a deck into notes

```sh
# 1. read the slide text (extraction is clean on these decks)
pdftotext -f 1 -l 40 docs/lecture03.pdf -

# 2. render the pages worth an image, keeping the page numbering
pdftoppm -png -r 150 -f 12 -l 12 docs/lecture03.pdf appunti/assets/lecture03-p

# 3. trim the whitespace border
mogrify -trim +repage appunti/assets/lecture03-p012.png
```

Then grep the matching `vids/subs/*.srt` for what the lecturer said but didn't put on a slide, and write the note in `appunti/`.

Only save images that carry something the text can't — diagrams, example charts, color scales, illusions, Gestalt figures. Pure bullet-text slides get transcribed, not screenshotted.

See `CLAUDE.md` for the full working guidelines.
