"""Check practice/banks/*.yaml and write the data of the practice page.

Usage: python3 practice/build.py [L08 L09 ...]   (no argument = all banks)
"""
import base64
import json, re, sys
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
    t = re.sub(r"!\[\[[^\]]+\]\]", "", t)
    t = re.sub(r"\(?\*?\(?see \[\[[^\]]+\.mp4[^\]]*\]\]\)?\*?", "", t)
    t = re.sub(r"\[\[([^\]|#]+\.mp4)[^\]]*\]\]", "", t)
    t = re.sub(r"(?<=[ *»”])\(\s*\)", "", t)  # what the removed links leave behind
    t = re.sub(r"[ \t]+—[ \t]*$", "", t, flags=re.M)
    t = re.sub(r"(?<=\w) +(?=[.,;](?:\s|$))", "", t)
    t = re.sub(r"\[\[[^\]|]*\\?\|([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\[\[(?:\d{4}-\d\d-\d\d - )?([^\]#]*)#?([^\]]*)\]\]", lambda m: " › ".join(x for x in m.groups() if x), t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def image(q):
    src = NOTES / "assets" / q["img"]
    if not src.exists():
        raise ValueError(f"no such image: {q['img']}")
    im = Image.open(src).convert("RGBA")
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    name = src.stem
    if "crop" in q:
        x, y, w, h = (float(v) / 100 for v in str(q["crop"]).split())
        W, H = im.size
        im = im.crop((int(x * W), int(y * H), int(min(1, x + w) * W), int(min(1, y + h) * H)))
        name += "-c" + re.sub(r"\D+", "_", str(q["crop"]))
    im.thumbnail((1400, 1100))
    (SITE / "img").mkdir(parents=True, exist_ok=True)
    im.save(SITE / "img" / f"{name}.webp", quality=86)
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
    pack()
    sys.exit(bad)


def pack():
    """The page loads two files: all lectures, and all images as data URIs."""
    lectures = [json.loads(p.read_text()) for p in sorted((SITE / "data").glob("L*.json"))]
    used = sorted({q["img"] for b in lectures for q in b["questions"] if "img" in q})
    uri = lambda f: "data:image/webp;base64," + base64.b64encode((SITE / "img" / f).read_bytes()).decode()
    (SITE / "lectures.json").write_text(json.dumps(lectures, ensure_ascii=False, indent=1))
    (SITE / "images.json").write_text(json.dumps({f: uri(f) for f in used}, indent=1))


if __name__ == "__main__":
    main()
