"""Render every note in appunti/ into one printable PDF.

    python print/build.py        ->  print/pdf/DataVis - all notes.pdf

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
PDF = ROOT / "print" / "pdf" / "DataVis - all notes.pdf"
CSS = ROOT / "print" / "print.css"
CHROME = os.environ.get("CHROME", "chromium-browser")
MAGICK = shutil.which("magick") or "convert"  # ImageMagick 6 (Ubuntu) has no `magick`

EMBED = re.compile(r"!\[\[([^\]|\\]+)(?:\\?\|[^\]]*)?\]\]")
WIKILINK = re.compile(r"\[\[([^\]|#\\]*)(#[^\]|\\]*)?(?:\\?\|([^\]]*))?\]\]")
CALLOUT = re.compile(r"^> \[!(\w+)\][+-]? ?(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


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
        if alias in (None, "", "apri dopo"):
            alias = short(target) + (f" › {heading}" if heading else "")
        a = anchor(target, heading)
        ctx["refs"].add(a)
        return f"[{alias} (p. {ctx['pages'].get(a, 100)})](#{a})"

    for i in range(0, len(parts), 2):
        p = EMBED.sub(lambda m: f"![]({ctx['img'] / m.group(1)}.jpg)", parts[i])
        parts[i] = WIKILINK.sub(link, p)
    return "".join(parts)


def convert(path, ctx):
    note, out, fence, callout, seen = path.stem, [], False, False, set()
    md = path.read_text()
    if not md.lstrip().startswith("# "):
        md = f"# {short(note)}\n\n{md}"
    first = True
    for line in md.splitlines():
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
            out += ["", "::: {.callout}", f"[{inline(m.group(2) or m.group(1).capitalize(), note, ctx)}]{{.callout-title}}", ""]
            callout = True
            continue
        if callout:
            if line.startswith(">"):
                out.append(inline(line[1:].removeprefix(" "), note, ctx))
                continue
            out += ["", ":::", ""]
            callout = False
        out.append(inline(line, note, ctx))
    if callout:
        out += ["", ":::"]
    return "\n".join(out)


def render(paths, ctx, tmp):
    src, html = tmp / "in.md", tmp / "out.html"
    src.write_text("\n\n".join(f'<div class="note">\n\n{convert(p, ctx)}\n\n</div>' for p in paths))
    ext = ("markdown+tex_math_dollars+lists_without_preceding_blankline+hard_line_breaks"
           "-implicit_figures-blank_before_header-blank_before_blockquote-yaml_metadata_block")
    subprocess.run(["pandoc", src, "-f", ext, "-t", "html5", "--standalone", "--mathml",
                    "--css", CSS.as_uri(), "--metadata", "pagetitle=DataVis - all notes",
                    "--metadata", "lang=it", "-o", html], check=True)
    # pandoc forces equal column widths on wide tables: let the browser decide
    html.write_text(re.sub(r"<colgroup>.*?</colgroup>", "", html.read_text(), flags=re.S))
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={PDF}", html.as_uri()],
                   check=True, capture_output=True)
    info = subprocess.run(["pdfinfo", "-dests", PDF], check=True, capture_output=True, text=True).stdout
    dests = {m[2]: int(m[1]) for m in re.finditer(r'^\s*(\d+) \[.*?\] "(.*)"$', info, re.M)}
    info = subprocess.run(["pdfinfo", PDF], check=True, capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info)[1]), dests


def main():
    PDF.parent.mkdir(parents=True, exist_ok=True)
    paths = sorted(NOTES.glob("*.md"))
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        used = {m for p in paths for m in EMBED.findall(p.read_text())}
        # 1500 px is ~200 dpi across an A4 page: enough for print, far smaller
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda n: subprocess.run(
                [MAGICK, ASSETS / n, "-background", "white", "-flatten", "-resize", "1500x1500>",
                 "-quality", "90", tmp / f"{n}.jpg"], check=True), used))
        ctx = {"notes": {p.stem for p in paths}, "img": tmp, "pages": {}, "refs": set()}
        for i in range(5):
            n, pages = render(paths, ctx, tmp)
            missing = [r for r in ctx["refs"] if r not in pages]
            stable = all(ctx["pages"].get(r) == pages.get(r) for r in ctx["refs"])
            ctx["pages"] = pages
            print(f"pass {i + 1}: {n} pages", flush=True)
            if missing:
                sys.exit(f"broken references: {missing}")
            if stable:
                break
        else:
            sys.exit("page numbers did not settle")
    print("wrote", PDF.relative_to(ROOT), f"({PDF.stat().st_size / 1e6:.0f} MB)")


if __name__ == "__main__":
    main()
