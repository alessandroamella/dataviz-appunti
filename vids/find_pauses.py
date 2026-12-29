# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pysilero-vad"]
# ///
"""Find the pauses in the recordings, so vids/watch can fast-forward them.

    uv run vids/find_pauses.py              every recording without a list yet
    uv run vids/find_pauses.py lecture07    only these (redone if they exist)

Reads vids/videos/NAME.mp4 (never modified), writes vids/pauses/NAME.txt with one
"start end" line in seconds per pause. Speech detection, not volume: chalk is a pause.
"""
import subprocess, sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAD, MIN_PAUSE = 0.2, 0.7      # seconds kept around speech / shortest pause kept
ON, OFF = 0.35, 0.2            # low speech thresholds, so faint questions count as speech


def analyse(name):
    import numpy as np
    from pysilero_vad import SileroVoiceActivityDetector
    raw = subprocess.run(["nice", "ffmpeg", "-v", "error", "-nostdin", "-i", ROOT / "videos" / f"{name}.mp4", "-vn",
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], check=True, stdout=subprocess.PIPE).stdout
    x = np.frombuffer(raw, np.int16)
    vad = SileroVoiceActivityDetector()
    n = vad.chunk_samples()
    pauses, start = [], 0.0    # start is None while someone speaks
    for i in range(0, len(x) - n + 1, n):
        p, t = vad(x[i:i + n].tobytes()), i / 16000
        if start is not None and p > ON:
            pauses.append((start + PAD if start else 0.0, t - PAD)); start = None
        elif start is None and p < OFF: start = t
    if start is not None: pauses.append((start + PAD, len(x) / 16000))
    pauses = [(s, e) for s, e in pauses if e - s >= MIN_PAUSE]
    out = ROOT / "pauses" / f"{name}.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text("".join(f"{s:.2f} {e:.2f}\n" for s, e in pauses))
    return f"{name}: {len(x)/960000:.1f} min, {sum(e - s for s, e in pauses)/60:.1f} min of pauses"


if __name__ == "__main__":
    names = [Path(a).stem for a in sys.argv[1:]] or sorted(
        v.stem for v in (ROOT / "videos").glob("*.mp4") if not (ROOT / "pauses" / f"{v.stem}.txt").exists())
    with ProcessPoolExecutor(2) as ex:   # the detector itself uses ~4 threads: more workers are slower
        for f in as_completed([ex.submit(analyse, n) for n in names]): print(f.result(), flush=True)
