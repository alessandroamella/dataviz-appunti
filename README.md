# Data Visualization — course notes

Personal study notes for **Data Visualization** (Fall 2026), Aarhus University, Department of Computer Science — lecturer *Hans-Jörg Schulz*.

This repository **is** an [Obsidian](https://obsidian.md) vault: open the repo root as a vault and everything resolves. It is not a codebase — the notes and their source material are the content.

## Layout

| Path | What's in it |
| --- | --- |
| `appunti/` | The notes, one Markdown file per lecture: `YYYY-MM-DD - Lecture N.md` (lecture date). |
| `appunti/assets/` | Every image embedded in a note. Flat, no subfolders. |
| `docs/` | The lecturer's slide decks, `lectureNN.pdf` (40–70 MB each, image-heavy). |
| `subtitles/` | Auto-generated Panopto transcripts, `YYYY-MM-DD - lectureN.srt`. |
| `.obsidian/` | Vault config. |

The date in a `.srt` filename is the *recording* date and doesn't always match the lecture date in the note filename — **match by lecture number, not by date**.

### Image naming

`lectureNN-pPPP.png`, where `PPP` is the page number in `docs/lectureNN.pdf` — `lecture02-p046.png` is p. 46 of `docs/lecture02.pdf`. Crops and hand-made figures get a descriptive slug plus the page number: `lecture02-gestalt-example-041.png`.

Images are embedded as **bare wikilinks** — `![[lecture02-p046.png]]` — with no path prefix; Obsidian resolves them by filename anywhere in the vault.

### Git LFS

`docs/**` and `appunti/assets/**` are tracked with [Git LFS](https://git-lfs.com) (see `.gitattributes`). Install it before cloning:

```sh
git lfs install
git clone <repo-url>
```

New PDFs and PNGs dropped into those folders go to LFS automatically.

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

Then grep the matching `subtitles/*.srt` for what the lecturer said but didn't put on a slide, and write the note in `appunti/`.

Only save images that carry something the text can't — diagrams, example charts, color scales, illusions, Gestalt figures. Pure bullet-text slides get transcribed, not screenshotted.

See `CLAUDE.md` for the full working guidelines.
