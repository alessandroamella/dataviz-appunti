"""Render the notes in appunti/ into two printable PDFs.

    python print/build.py   ->  print/pdf/DataVis - all notes.pdf   everything
                                print/pdf/DataVis - notes.pdf       the one to share

The one to share leaves out the notes in PRIVATE and every line that carries the
(invisible in Obsidian) comment %%private%%.

Obsidian syntax is rewritten into plain Markdown, pandoc makes HTML (MathML),
headless Chromium prints it. Cross-references get real page numbers: the PDF is
rendered repeatedly until the numbers printed match the pages they point to.
Needs pandoc, chromium-browser, ImageMagick and poppler (pdfinfo).
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "appunti"
ASSETS = NOTES / "assets"
OUT = Path(os.environ.get("OUT", ROOT / "print" / "pdf"))
CACHE = ROOT / "print" / "pdf" / ".img"
PRIVATE = {"002 - ChessViz Project"}
CSS = ROOT / "print" / "print.css"
CHROME = os.environ.get("CHROME", "chromium-browser")
MAGICK = shutil.which("magick") or "convert"  # ImageMagick 6 (Ubuntu) has no `magick`

EMBED = re.compile(r"!\[\[(?![^\]]*\.mp4)([^\]|\\]+)(?:\\?\|[^\]]*)?\]\]")
WIKILINK = re.compile(r"!?\[\[([^\]|#\\]*)(#[^\]|\\]*)?(?:\\?\|([^\]]*))?\]\]")
COMMENT = re.compile(r"\s*%%.*?%%")
CALLOUT = re.compile(r"^> \[!(\w+)\][+-]? ?(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


# a figure narrower than this (width / height) sits beside the text, not on its own row
SIDE = 2.0


def slug(s):
    # ASCII only: Chromium mangles accented anchor names in the PDF
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"\W+", "-", s.lower()).strip("-")


def anchor(note, heading=""):
    return "n-" + slug(note) + ("--" + slug(heading) if heading else "")


def short(note):
    m = re.match(r"\d{4}-\d\d-\d\d - (.*)", note) or re.match(r"\d{3} - (.*)", note)
    return m.group(1) if m else note


def clock(sec):
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def inline(text, note, ctx):
    parts = re.split(r"(`[^`]*`)", text)

    def link(m):
        target, heading, alias = m.group(1).strip(), (m.group(2) or "")[1:], m.group(3)
        if target.endswith(".mp4"):
            t = re.search(r"t=(\d+)", heading)
            return f"[▶ {target[:-4]}{' ' + clock(int(t.group(1))) if t else ''}]{{.rec}}"
        target = target or note
        if target not in ctx["notes"]:
            return f"*{alias or target}*"
        heading = heading.split("#")[-1]
        if alias in (None, "", "open later"):
            alias = short(target) + (f" › {heading}" if heading else "")
        a = anchor(target, heading)
        ctx["refs"].add(a)
        return f"[{alias} (p. {ctx['pages'].get(a, 100)})](#{a})"

    for i in range(0, len(parts), 2):
        p = EMBED.sub(lambda m: f"![]({ctx['img'] / m.group(1)}.jpg)"
                      + ("{.side}" if ctx["aspect"][m.group(1)] < SIDE else ""), parts[i])
        parts[i] = WIKILINK.sub(link, p)
    return "".join(parts)


def figure_callouts(lines):
    """Line numbers of the callouts that hold a chart and are followed by another: two per row."""
    starts = [i for i, l in enumerate(lines) if CALLOUT.match(l)]
    runs = []
    for i in starts:
        end = i + 1
        while end < len(lines) and lines[end].startswith(">"):
            end += 1
        if not any(EMBED.search(l) for l in lines[i:end]):
            continue
        if runs and all(not l.strip() for l in lines[runs[-1][-1][1]:i]):
            runs[-1].append((i, end))
        else:
            runs.append([(i, end)])
    runs = [r for r in runs if len(r) > 1]
    pairs = [r[k:k + 2] for r in runs for k in range(0, len(r), 2)]
    return {p[0][0] for p in pairs}, {p[-1][1] for p in pairs}


def text_beside(lines, n):
    """Is there enough running text after the figure on line n to fill the space next to it?"""
    k = n + 1
    while k < len(lines) and lines[k].strip():  # the caption belongs to the figure
        k += 1
    size = 0
    for l in lines[k:]:
        if l.startswith(("#", "|", "---", "```", "$$")) or EMBED.match(l):
            break
        size += len(l)
    return size > 250


def convert(path, ctx):
    note, out, fence, callout, seen = path.stem, [], False, False, set()
    md = path.read_text()
    if ctx["share"]:
        md = "\n".join(l for l in md.splitlines() if "%%private%%" not in l)
    md = COMMENT.sub("", md)
    if not md.lstrip().startswith("# "):
        md = f"# {short(note)}\n\n{md}"
    first = True
    lines = md.splitlines() + [""]
    row_start, row_end = figure_callouts(lines)
    for n, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if fence:
            out.append(line)
            continue
        if m := HEADING.match(line):
            a = anchor(note) if first else anchor(note, m.group(2))
            first = False
            ident = "" if a in seen else f" {{#{a}}}"
            seen.add(a)
            out += ["", f"{m.group(1)} {inline(m.group(2), note, ctx)}{ident}", ""]
            continue
        if m := CALLOUT.match(line):
            if callout:
                out += ["", ":::"]
            if n in row_start:
                out += ["", ":::: {.row}"]
            out += ["", "::: {.callout}", f"[{inline(m.group(2) or m.group(1).capitalize(), note, ctx)}]{{.callout-title}}", ""]
            callout = True
            continue
        if callout:
            if line.startswith(">"):
                out.append(inline(line[1:].removeprefix(" "), note, ctx))
                continue
            out += ["", ":::", ""]
            callout = False
            if n in row_end:
                out += ["::::", ""]
        text = inline(line, note, ctx)
        out.append(text if text_beside(lines, n) else text.replace("{.side}", "{.alone}"))
    return "\n".join(out)


def render(paths, ctx, tmp, pdf):
    src, html = tmp / "in.md", tmp / "out.html"
    src.write_text("\n\n".join(f'<div class="note">\n\n{convert(p, ctx)}\n\n</div>' for p in paths))
    ext = ("markdown+tex_math_dollars+lists_without_preceding_blankline+hard_line_breaks"
           "-implicit_figures-blank_before_header-blank_before_blockquote-yaml_metadata_block")
    subprocess.run(["pandoc", src, "-f", ext, "-t", "html5", "--standalone", "--mathml",
                    "--css", CSS.as_uri(), "--metadata", "pagetitle=DataVis - all notes",
                    "--metadata", "lang=en", "-o", html], check=True)
    # pandoc forces equal column widths on wide tables: let the browser decide
    html.write_text(re.sub(r"<colgroup>.*?</colgroup>", "", html.read_text(), flags=re.S))
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={pdf}", html.as_uri()],
                   check=True, capture_output=True)
    info = subprocess.run(["pdfinfo", "-dests", pdf], check=True, capture_output=True, text=True).stdout
    dests = {m[2]: int(m[1]) for m in re.finditer(r'^\s*(\d+) \[.*?\] "(.*)"$', info, re.M)}
    info = subprocess.run(["pdfinfo", pdf], check=True, capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info)[1]), dests


def shrink(name):
    """1500 px is ~200 dpi across an A4 page: enough for print, far smaller."""
    src, dst = ASSETS / name, CACHE / f"{name}.jpg"
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        subprocess.run([MAGICK, src, "-background", "white", "-flatten", "-fuzz", "3%", "-trim", "+repage",
                        "-resize", "1500x1500>", "-quality", "90", dst], check=True)
    # width / height, from the JPEG's own header
    w, h = subprocess.run([MAGICK, dst, "-format", "%w %h", "info:"],
                          check=True, capture_output=True, text=True).stdout.split()
    return name, int(w) / int(h)


def build(name, paths, aspect, share):
    pdf = OUT / name
    ctx = {"aspect": aspect, "notes": {p.stem for p in paths}, "img": CACHE, "pages": {}, "refs": set(), "share": share}
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(5):
            n, pages = render(paths, ctx, Path(tmp), pdf)
            missing = [r for r in ctx["refs"] if r not in pages]
            stable = all(ctx["pages"].get(r) == pages.get(r) for r in ctx["refs"])
            ctx["pages"] = pages
            print(f"{name}, pass {i + 1}: {n} pages", flush=True)
            if missing:
                sys.exit(f"broken references: {missing}")
            if stable:
                break
        else:
            sys.exit("page numbers did not settle")
    print("wrote", pdf, f"({pdf.stat().st_size / 1e6:.0f} MB)")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    paths = sorted(NOTES.glob("*.md"))
    used = {m for p in paths for m in EMBED.findall(p.read_text())}
    with ThreadPoolExecutor(4) as ex:
        aspect = dict(ex.map(shrink, used))
        jobs = [ex.submit(build, "DataVis - all notes.pdf", paths, aspect, False),
                ex.submit(build, "DataVis - notes.pdf", [p for p in paths if p.stem not in PRIVATE], aspect, True)]
        for j in jobs:
            j.result()


if __name__ == "__main__":
    main()
