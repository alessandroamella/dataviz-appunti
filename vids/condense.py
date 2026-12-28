# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pysilero-vad"]
# ///
"""Condensed copy of a recording: speech at 1.5x, pauses at 6x, subtitles re-timed.

    uv run vids/condense.py lecture07 [--analyse]

Reads vids/videos/NAME.mp4 (never modified) and vids/subs/NAME.srt, writes
vids/videos/condensed/NAME_fast.mp4 + .srt. Chapters are named after the ORIGINAL time.
"""
import argparse, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from pysilero_vad import SileroVoiceActivityDetector

ROOT = Path(__file__).resolve().parent
SR = 48000
ap = argparse.ArgumentParser()
ap.add_argument("name")
ap.add_argument("--speech", type=float, default=1.5)
ap.add_argument("--pause", type=float, default=6.0)
ap.add_argument("--min-pause", type=float, default=0.7, help="shorter pauses stay at speech speed")
ap.add_argument("--pad", type=float, default=0.2, help="seconds kept around speech")
ap.add_argument("--fps", type=int, default=20)
ap.add_argument("--jobs", type=int, default=4, help="video chunks encoded in parallel")
ap.add_argument("--analyse", action="store_true", help="only print the numbers")
a = ap.parse_args()
src = ROOT / "videos" / f"{a.name}.mp4"
out = ROOT / "videos" / "condensed" / f"{a.name}_fast.mp4"


def pcm(rate, *af):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", src, "-vn", *af, "-ac", "1",
                          "-ar", str(rate), "-f", "s16le", "-"], check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.int16)


# --- find speech -------------------------------------------------------------
x = pcm(16000)
dur = len(x) / 16000
vad = SileroVoiceActivityDetector()
n = vad.chunk_samples()
prob = np.array([vad(x[i:i + n].tobytes()) for i in range(0, len(x) - n + 1, n)])
step = n / 16000
speech, on = [], False
for i, p in enumerate(prob):            # hysteresis; low thresholds, so faint questions count
    if not on and p > 0.35: on, t0 = True, i * step
    elif on and p < 0.2: on = False; speech.append((t0, i * step))
if on: speech.append((t0, dur))
merged = []
for s, e in speech:
    s, e = max(0, s - a.pad), min(dur, e + a.pad)
    if merged and s - merged[-1][1] < a.min_pause - 2 * a.pad: merged[-1][1] = max(e, merged[-1][1])
    else: merged.append([s, e])

# --- time map: segments (start, end, speed, output start) ----------------------
segs, t, o = [], 0.0, 0.0
for s, e in merged + [[dur, dur]]:
    for u, v, sp in ((t, s, a.pause), (s, e, a.speech)):
        if v > u: segs.append((u, v, sp, o)); o += (v - u) / sp
    t = e
total = o
xs, ys = [s[0] for s in segs] + [dur], [s[3] for s in segs] + [total]
remap = lambda t: float(np.interp(t, xs, ys))
paused = sum(v - u for u, v, sp, _ in segs if sp == a.pause)
print(f"{a.name}: {dur/60:.1f} min -> {total/60:.1f} min; pauses {paused/60:.1f} min in {len(segs)} segments", flush=True)

# sanity check: subtitle cues that the detector put (almost) entirely inside a pause
T = lambda s: sum(float(p) * m for p, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
srt_text = (ROOT / "subs" / f"{a.name}.srt").read_text("utf-8-sig")
cues = [(T(m[1]), T(m[2]), " ".join(m[3].split())) for m in
        re.finditer(r"([\d:]+,\d+) --> ([\d:]+,\d+)\n(.*?)(?=\n\s*\n|\Z)", srt_text, re.S)]
lost = [c for c in cues if c[1] > c[0] and (c[1] - c[0]) / max(1e-6, remap(c[1]) - remap(c[0])) > 4]
print(f"cues mostly inside pauses: {len(lost)} of {len(cues)}")
for c in lost[:25]: print(f"   {int(c[0])//60}:{int(c[0])%60:02d} ({c[1]-c[0]:.1f}s) {c[2][:90]}")
if a.analyse: raise SystemExit

out.parent.mkdir(exist_ok=True)
ts = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, t * 1000 % 1000)
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    # --- audio: splice whole-file 1.5x and 6x versions, with 10 ms fades -------------
    def audio():
        with ThreadPoolExecutor(2) as ex:
            fast = dict(zip((a.speech, a.pause), ex.map(
                lambda sp: pcm(SR, "-af", f"rubberband=tempo={sp}" if sp < 3 else f"atempo={sp}"),
                (a.speech, a.pause))))
        y = np.zeros(int(total * SR) + SR, np.float32)
        f = SR // 100
        for u, v, sp, o in segs:
            i, k, m = int(o * SR), int(u / sp * SR), int((v - u) / sp * SR) + f
            c = fast[sp][k:k + m].astype(np.float32) * (1.0 if sp == a.speech else 0.25)
            r = min(f, len(c))
            if r: c[:r] *= np.linspace(0, 1, r); c[-r:] *= np.linspace(1, 0, r)
            y[i:i + len(c)] += c
        np.clip(y[:int(total * SR)], -32768, 32767).astype(np.int16).tofile(tmp / "a.pcm")

    # --- video: the same map as a balanced if() tree over T ---------------------------
    def tree(lo, hi):
        if hi - lo == 1:
            u, _, sp, o = segs[lo]
            return f"({o:.4f}+(T-{u:.4f})/{sp})"
        mid = (lo + hi) // 2
        return f"if(lt(T,{segs[mid][0]:.4f}),{tree(lo, mid)},{tree(mid, hi)})"
    frames = int(total * a.fps)
    cuts = [frames * i // a.jobs for i in range(a.jobs + 1)]
    def chunk(i):
        o0 = cuts[i] / a.fps
        (tmp / f"vf{i}").write_text(f"setpts='({tree(0, len(segs))}-{o0:.4f})/TB',fps={a.fps}:start_time=0")
        ss = max(0, float(np.interp(o0, ys, xs)) - 1)
        subprocess.run(["nice", "ffmpeg", "-v", "error", "-nostdin", "-y", "-copyts", "-ss", f"{ss:.3f}",
                        "-i", src, "-an", "-sn", "-/vf", tmp / f"vf{i}", "-frames:v", str(cuts[i + 1] - cuts[i]),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-threads", "3",
                        "-g", str(a.fps * 5), "-pix_fmt", "yuv420p", tmp / f"v{i}.mp4"], check=True)
        print(f"video chunk {i + 1}/{a.jobs} done", flush=True)
    (tmp / "list").write_text("".join(f"file 'v{i}.mp4'\n" for i in range(a.jobs)))

    # --- subtitles and chapters --------------------------------------------------------
    new = re.sub(r"([\d:]+,\d+) --> ([\d:]+,\d+)",
                 lambda m: f"{ts(remap(T(m[1])))} --> {ts(remap(T(m[2])))}", srt_text)
    out.with_suffix(".srt").write_text(new)
    ch = ";FFMETADATA1\n"
    for t in range(0, int(dur), 300):
        ch += (f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(remap(t)*1000)}\nEND={int(remap(min(t+300, dur))*1000)}\n"
               f"title=original {t//3600}:{t//60%60:02d}:00\n")
    (tmp / "ch").write_text(ch)
    with ThreadPoolExecutor(a.jobs + 1) as ex:
        for job in [ex.submit(audio)] + [ex.submit(chunk, i) for i in range(a.jobs)]: job.result()
    part = out.with_name(out.stem + ".part.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-i", tmp / "list",
                    "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", tmp / "a.pcm",
                    "-i", out.with_suffix(".srt"), "-i", tmp / "ch",
                    "-map", "0:v:0", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "96k",
                    "-c:s", "mov_text", "-movflags", "+faststart", part], check=True)
    part.replace(out)
print("wrote", out, f"{out.stat().st_size/1e6:.0f} MB")
