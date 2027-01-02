"""Check practice/banks/*.yaml and write the data of the practice page.

Usage: python3 practice/build.py [L08 L09 ...]   (no argument = all banks)
"""
import base64
import hashlib
import json, re, sys
import urllib.request
from pathlib import Path
import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
NOTES = HERE.parent / "appunti"
SITE = HERE / "site"
NEED = {"mc": {"opts", "why"}, "multi": {"right", "wrong", "why"}, "term": {"a", "why"},
        "free": {"points", "model"}, "oral": {"points", "model", "follow"}}
COMMON = {"t", "topic", "q", "ref"}


def plain(s):
    return re.sub(r"[*⭐`]", "", s).strip().lower()


def headings(lines):
    out, code = [], False
    for i, l in enumerate(lines):
        if l.startswith("```"):
            code = not code
        m = None if code else re.match(r"(#{1,6})\s+(.*)", l)
        if m:
            out.append((i, len(m[1]), plain(m[2])))
    return out


def section(lines, ref):
    """Return the text of the section whose heading starts with ref ('Parent > Child' allowed)."""
    hs, lo, hi = headings(lines), 0, len(lines)
    for part in ref.split(" > "):
        p = plain(part)
        hit = [h for h in hs if lo <= h[0] < hi and h[2].startswith(p)]
        if not hit:
            raise ValueError(f"heading not found: {part!r}")
        exact = [h for h in hit if h[2] == p] or hit
        if len(exact) > 1:
            raise ValueError(f"heading is ambiguous: {part!r}, use 'Parent > Child'")
        i, lvl, _ = exact[0]
        lo, hi = i + 1, next((h[0] for h in hs if h[0] > i and h[1] <= lvl), hi)
    title = re.sub(r"^#+\s*", "", lines[lo - 1]).replace("⭐", "").strip()
    return title, clean("\n".join(lines[lo:hi]))


def clean(t):
    t = "\n".join(l for l in t.split("\n") if "%%private%%" not in l)
    # a video clip goes together with its caption line, which only links to the recording
    t = re.sub(r"!\[\[[^\]]+\.mp4\]\]\n\*\(.*\)\*", "", t)
    t = re.sub(r"!\[\[[^\]]+\]\]", "", t)
    t = re.sub(r"\(?\*?\(?see \[\[[^\]]+\.mp4[^\]]*\]\]\)?\*?", "", t)
    t = re.sub(r"\[\[([^\]|#]+\.mp4)[^\]]*\]\]", "", t)
    t = re.sub(r"(?<=[ *»”])\(\s*\)", "", t)  # what the removed links leave behind
    t = re.sub(r"[ \t]+—[ \t]*$", "", t, flags=re.M)
    t = re.sub(r"(?<=\w) +(?=[.,;](?:\s|$))", "", t)
    t = re.sub(r"\[\[[^\]|]*\\?\|([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\[\[(?:\d{4}-\d\d-\d\d - )?([^\]#]*)#?([^\]]*)\]\]", lambda m: " › ".join(x for x in m.groups() if x), t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def image(q, box=(1400, 1100), quality=86):
    src = NOTES / "assets" / q["img"] if "." in q["img"] else HERE / "figures" / f"{q['img']}.png"
    if not src.exists():
        raise ValueError(f"no such image: {q['img']}")
    im = Image.open(src).convert("RGBA")
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    name = src.stem
    if "hide" in q:  # paint over something that is not part of the chart
        x, y, w, h = (float(v) / 100 for v in q["hide"].split())
        W, H = im.size
        im.paste("white", (int(x * W), int(y * H), int((x + w) * W), int((y + h) * H)))
    if "crop" in q:
        x, y, w, h = (float(v) / 100 for v in str(q["crop"]).split())
        W, H = im.size
        im = im.crop((int(x * W), int(y * H), int(min(1, x + w) * W), int(min(1, y + h) * H)))
        name += "-c" + re.sub(r"\D+", "_", str(q["crop"]))
    im.thumbnail(box)
    (SITE / "img").mkdir(parents=True, exist_ok=True)
    im.save(SITE / "img" / f"{name}.webp", quality=quality)
    return f"{name}.webp", im.size


def build(path):
    d, errs, seen = yaml.safe_load(path.read_text()), [], set()
    lines = (NOTES / d["note"]).read_text().split("\n")
    qs, secs = [], {}
    for n, q in enumerate(d["questions"], 1):
        try:
            t = q.get("t")
            if t not in NEED:
                raise ValueError(f"unknown type {t!r}")
            extra = set(q) - COMMON - NEED[t] - {"img", "crop", "id"}
            miss = (COMMON | NEED[t]) - set(q)
            if extra or miss:
                raise ValueError(f"missing {sorted(miss)}, unexpected {sorted(extra)}")
            for k, v in q.items():
                vs = v if isinstance(v, list) else [v]
                for x in vs:
                    if k == "follow":
                        if set(x) != {"q", "a"}:
                            raise ValueError("follow needs q and a")
                    elif not isinstance(x, str) and k != "crop":
                        raise ValueError(f"{k}: not text, quote it: {x!r}")
            if t == "mc" and (len(q["opts"]) != 4 or len(set(q["opts"])) != 4):
                raise ValueError("needs 4 different options")
            if t in ("free", "oral") and not 3 <= len(q["points"]) <= 6:
                raise ValueError("needs 3-6 points")
            if q["q"] in seen:
                raise ValueError("duplicate question")
            seen.add(q["q"])
            title, text = section(lines, q["ref"])
            if not text:
                raise ValueError(f"section is empty: {q['ref']!r}")
            secs[title] = text
            o = {k: v for k, v in q.items() if k not in ("crop", "ref")}
            o["ref"] = title
            if "img" in q:
                o["img"], o["size"] = image(q)
            qs.append(o)
        except (ValueError, KeyError) as e:
            errs.append(f"{path.stem} #{n}: {e}")
    if errs:
        return None, errs
    lid = path.stem
    counts = {}
    for q in qs:
        # ids follow the type and its position, so a question keeps its history if text is corrected.
        # A question that replaces another one has its own id (term4b): it starts without history
        # and still counts as the old one (term), so the ids after it do not move.
        kind = re.match("[a-z]+", q.get("id", q["t"]))[0]
        counts[kind] = counts.get(kind, 0) + 1
        q["id"] = f"{lid}-{q.get('id') or kind + str(counts[kind])}"
    return {"id": lid, "n": int(lid[1:]), "title": d["title"], "questions": qs, "sections": secs}, []


def main():
    only, bad = set(sys.argv[1:]), False
    (SITE / "data").mkdir(parents=True, exist_ok=True)
    for p in sorted((HERE / "banks").glob("L*.yaml")):
        if only and p.stem not in only:
            continue
        try:
            b, errs = build(p)
        except yaml.YAMLError as e:
            b, errs = None, [f"{p.stem}: {e}"]
        if errs:
            bad = True
            print("\n".join(errs))
            continue
        (SITE / "data" / f"{p.stem}.json").write_text(json.dumps(b, ensure_ascii=False, indent=1))
        kinds = {}
        for q in b["questions"]:
            kinds[q["t"]] = kinds.get(q["t"], 0) + 1
        longest = sum(len(q["opts"][0]) == max(map(len, q["opts"])) for q in b["questions"] if q["t"] == "mc")
        print(f"{p.stem} {b['title']}: {kinds}, images {sum('img' in q for q in b['questions'])}, right option is the longest in {longest}/{kinds.get('mc', 0)}")
    bad = bool(pack()) or bad
    sys.exit(bad)


def answers(lectures):
    """banks/answers.yaml: a figure that is shown after the answer, by question id."""
    show, errs = yaml.safe_load((HERE / "banks" / "answers.yaml").read_text()), []
    qs = {q["id"]: q for b in lectures for q in b["questions"]}
    for k, a in show.items():
        try:
            if k not in qs or {"img", "cap"} - set(a) or set(a) - {"img", "cap", "crop"}:
                raise ValueError("no such question, or wrong keys")
            f, size = image(a) if (SITE / "img" / Path(a["img"]).with_suffix(".webp")).name in {q.get("img") for q in qs.values()} else image(a, (1100, 900), 80)
            if f == qs[k].get("img"):
                raise ValueError("the question already shows this image")
            qs[k]["show"] = {"img": f, "size": size, "cap": a["cap"]}
        except ValueError as e:
            errs.append(f"answer {k}: {e}")
    return errs


# What the chart code of Claude may use (site/draw.js). Fixed versions, checked against their hash.
LIBS = {"d3@7.9.0/dist/d3.min.js": "f2094bbf6141b359722c4fe454eb6c4b0f0e42cc10cc7af921fc158fceb86539",
        "vega@5.33.0/build/vega.min.js": "a71f14828abacac82fbe8adb07ce65cbb82561d8eef188053c4a1c09e0164dcb",
        "vega-lite@5.23.0/build/vega-lite.min.js": "58c27358e26f2d319cf62f45bc17a4c8362f08645001df2ec8d341eee4097c7f",
        "vega-interpreter@1.2.0/build/vega-interpreter.min.js": "13002339c7e6231ef919584cbdf7391b246ea5073f686ffd707c62628b7f87df"}


def libs():
    out = SITE / "draw-libs.js"
    if out.exists():
        return
    parts = []
    for path, sha in LIBS.items():
        b = urllib.request.urlopen(f"https://cdn.jsdelivr.net/npm/{path}").read()
        if hashlib.sha256(b).hexdigest() != sha:
            sys.exit(f"wrong hash: {path}")
        parts.append(f"/* {path} */\n" + re.sub(r"//# sourceMappingURL=.*", "", b.decode()))
    out.write_text("\n;\n".join(parts) + "\n")


PARTS = ["facts", "killer", "flaws", "fixes", "good"]


def critiques():
    """banks/critiques.yaml: one chart per entry. Its parts become the key points of an oral question."""
    out, errs, keys = [], [], {"name", "note", "ref", "img", "follow", "model", *PARTS}
    d = yaml.safe_load((HERE / "banks" / "critiques.yaml").read_text())
    for n, c in enumerate(d["charts"], 1):
        try:
            if keys - set(c) or set(c) - keys - {"start", "own", "fix", "hide"}:
                raise ValueError(f"wrong keys: {sorted(keys ^ set(c))}")
            points = [(p, x) for p in PARTS for x in ([c[p]] if p == "killer" else c[p])]
            if not all(isinstance(x, str) for _, x in points) or any(set(f) != {"q", "a"} for f in c["follow"]):
                raise ValueError("points must be text, follow needs q and a")
            _, text = section((NOTES / c["note"]).read_text().split("\n"), c["ref"])
            if "start" in c:
                text = text[text.index(c["start"]):]
            q = {"t": "crit", "id": f"crit-{n}", "topic": c["name"], "q": "Here is a visualization. Please critique it.", "ref": c["name"],
                 "points": [x for _, x in points], "parts": [p for p, _ in points], "model": c["model"], "follow": c["follow"], "own": c.get("own", ""),
                 "from": int(re.search(r"Lecture (\d+)", c["note"])[1]), "sections": {c["name"]: text}}
            q["img"], q["size"] = image(c)
            if "fix" in c:
                f, size = image(c["fix"])
                q["fix"] = {"img": f, "size": size, "cap": c["fix"]["cap"]}
            out.append(q)
        except (ValueError, KeyError, StopIteration) as e:
            errs.append(f"critique {n}: {e}")
    return out, errs


def pack():
    """The page loads the questions first (lectures, critiques), then the images as data URIs."""
    lectures = [json.loads(p.read_text()) for p in sorted((SITE / "data").glob("L*.json"))]
    wrong = answers(lectures)
    used = sorted({q["img"] for b in lectures for q in b["questions"] if "img" in q})
    uri = lambda f: "data:image/webp;base64," + base64.b64encode((SITE / "img" / f).read_bytes()).decode()
    (SITE / "lectures.json").write_text(json.dumps(lectures, ensure_ascii=False, indent=1))
    (SITE / "images.json").write_text(json.dumps({f: uri(f) for f in used}, indent=1))
    shown = {q["show"]["img"] for b in lectures for q in b["questions"] if "show" in q}
    (SITE / "answer-images.json").write_text(json.dumps({f: uri(f) for f in sorted(shown - set(used))}, indent=1))
    libs()
    crits, errs = critiques()
    table, size = image({"img": "lecture02-p027.png"})
    (SITE / "critiques.json").write_text(json.dumps({"charts": crits, "table": {"img": table, "size": size}}, ensure_ascii=False, indent=1))
    used = {table, *(q["img"] for q in crits), *(q["fix"]["img"] for q in crits if "fix" in q)}
    (SITE / "critique-images.json").write_text(json.dumps({f: uri(f) for f in sorted(used)}, indent=1))
    print(f"answer figures: {sum('show' in q for b in lectures for q in b['questions'])}, critiques: {len(crits)} charts", *wrong, *errs, sep="\n")
    return wrong + errs


if __name__ == "__main__":
    main()
