#!/usr/bin/env python3
"""Re-subtitle every recording in videos/ with AssemblyAI assemblyai-stt-3-7,
using the session's slide decks (../docs) as context.

Pipeline, per recording (several in parallel):
  1. context    decks -> pdftotext -> OpenAI -> short prompt + keyterms
  2. audio      ffmpeg -> mono 16 kHz opus (a few tens of MB instead of GB)
  3. subtitles  AssemblyAI -> subs/<name>.srt

The recordings are already local (no download step). A recording counts as done
when prompts/<name>.json carries a transcript id; until then its .srt is
overwritten (the old one stays in git history). Every step is cached, so
re-running only does what's missing. Delete prompts/<name>.json to redo one.

Setup (gitignored):
  .env    ASSEMBLYAI_API_KEY=..., OPENAI_API_KEY=...
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEOS = HERE / "videos"
AUDIO = HERE / "audio"
SUBS = HERE / "subs"
PROMPTS = HERE / "prompts"
DOCS = HERE.parent / "docs"

COURSE_NAME = "Data Visualization (DataVis), Fall 2026, at Aarhus University, taught by Hans-Jörg Schulz"

ASR_MODEL = "assemblyai-stt-3-7"
ASR_PRICE_PER_HOUR = 0.21
LLM_MODEL = "gpt-6-astra"
LLM_PRICE_PER_M = {"input": 10.0, "output": 50.0}  # $ per 1M tokens, Standard tier
KEYTERMS_MAX_WORDS = 900  # API cap is 1000 words, minus some headroom for tokenization

# Recordings whose decks don't share the session prefix.
EXTRA_DECKS = {
    "lecture08_crit": ["viscrit07.pdf", "viscrit08.pdf"],
    "lecture09_crit": ["viscrit09.pdf", "viscrit10.pdf"],
    "lecture10_crit": ["viscrit11.pdf", "viscrit12.pdf"],
    "lecture11_crit": ["viscrit13.pdf", "viscrit14.pdf"],
    "lecture12_crit": ["viscrit15.pdf", "viscrit16.pdf"],
    # lecture14.pdf is the "Project Possibilities" deck; the lecture itself recaps 8-13.
    "lecture14": ["chart_lexicon.pdf"] + [f"lecture{n:02}.pdf" for n in range(8, 14)],
    "lecture14_projects": ["lecture14.pdf"],
    "tasession06": ["blackhat.pdf"],
    "tasession09": ["tasession09.pdf", "tasession09_board.pdf", "speedcrit1.pdf", "speedcrit2.pdf",
                    "speedcrit3.pdf", "liefactor.pdf", "viscrit.pdf"],
    "sample_report_demo": ["sample_report_jimmy.pdf"],
}

# Used on their own when a session has no deck, and appended to the LLM's list otherwise.
COURSE_KEYTERMS = [
    "Hans-Jörg Schulz", "Aarhus University", "data visualization", "DataVis",
    "Brightspace", "vis critique", "Tamara Munzner", "visual encoding", "mark",
    "channel", "pre-attentive", "Gestalt", "scatterplot", "colormap",
]

print_lock = threading.Lock()


def log(*args):
    with print_lock:
        print(*args, flush=True)


def load_env():
    env = HERE / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            m = re.match(r"\s*([A-Z_]+)\s*=\s*(.*?)\s*$", line)
            if m and not os.environ.get(m[1]):
                os.environ[m[1]] = m[2].strip("'\"")


# ---------------------------------------------------------------- decks


def decks_for(name):
    """lecture04 -> lecture04.pdf; lecture04_crit -> lecture04_viscrit*.pdf;
    lecture05_crit_02 -> lesson05_viscrit*.pdf; tasession02 -> tasession02*.pdf."""
    if name in EXTRA_DECKS:
        return [DOCS / f for f in EXTRA_DECKS[name]]
    m = re.match(r"(lecture|tasession)(\d+)", name)
    if not m:
        return []
    kind, num = m[1], m[2]
    prefixes = [kind + num] + (["lesson" + num] if kind == "lecture" else [])
    crit = "_crit" in name
    out = []
    for pdf in sorted(DOCS.glob("*.pdf")):
        if not any(pdf.stem.startswith(p) for p in prefixes):
            continue
        if kind == "lecture" and crit != ("viscrit" in pdf.stem):
            continue
        out.append(pdf)
    return out


def slides_text(decks):
    return "\n\n".join(
        f"===== {pdf.name} =====\n" + run(["pdftotext", "-q", str(pdf), "-"], capture=True)
        for pdf in decks
    )


# ---------------------------------------------------------------- steps


def asr_context(name):
    """Prompt + keyterms for AssemblyAI, written by an LLM from the decks."""
    cache = PROMPTS / f"{name}.json"
    if cache.exists():
        return json.loads(cache.read_text())

    decks = decks_for(name)
    slides = slides_text(decks).strip() if decks else ""
    if not slides:
        ctx = {
            "prompt": f"Recorded university class session of the course {COURSE_NAME}. "
            "The lecturer speaks English about data visualization.",
            "keyterms": [],
        }
    else:
        ctx = ask_llm(name, slides[:150_000])
    ctx["keyterms"] = cap_keyterms(ctx["keyterms"] + COURSE_KEYTERMS)
    ctx.update(recording=name, decks=[d.name for d in decks], model=LLM_MODEL if slides else None)
    cache.write_text(json.dumps(ctx, indent=2, ensure_ascii=False) + "\n")
    return ctx


LLM_INSTRUCTIONS = f"""\
You prepare context for a speech-to-text model that will transcribe the recording \
of a university class session. You get the recording's name and the text extracted \
from its slide deck(s). The course is {COURSE_NAME}; the session is in English, \
spoken by a German native speaker. Recordings named "_crit" are visualization \
critiques: the class discusses one or two real-world charts shown on the slides. \
"tasession" recordings are exercise sessions.

Return two things:

1. "prompt": a description of the recording in 20 to 50 words, written as plain \
complete sentences in one short block. Say it is a recorded university class, \
name the course and the session topic, and mention the main subjects covered. \
Describe the audio; do not give transcription instructions and do not pack it with \
keyword lists.

2. "keyterms": the words and phrases from the slides that the lecturer is likely to \
say aloud and that a speech recognizer could get wrong or misspell: technical terms, \
chart and technique names (e.g. "scatterplot", "treemap", "parallel coordinates", \
"small multiples"), acronyms, tools and libraries (e.g. "D3", "Tableau", "Vega-Lite"), \
datasets, authors and other people's names (e.g. "Munzner", "Bertin", "Tufte"), \
perception and color vocabulary, and the titles of charts being critiqued. Write each \
as it should appear in a transcript, with the right capitalization and hyphenation. \
At most 6 words per phrase, at most 250 entries, most important first. Leave out \
everyday English words, slide boilerplate (page numbers, URLs, "DATAVIS FALL 2026", \
"Outline", "Questions?") and duplicates."""


def ask_llm(name, slides):
    from openai import OpenAI

    schema = {
        "type": "object",
        "properties": {
            "prompt": {"type": "string"},
            "keyterms": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["prompt", "keyterms"],
        "additionalProperties": False,
    }
    response = OpenAI().responses.create(
        model=LLM_MODEL,
        reasoning={"effort": "low"},
        instructions=LLM_INSTRUCTIONS,
        input=f"Recording: {name}\n\nSlide text:\n\n{slides}",
        text={"format": {"type": "json_schema", "name": "asr_context", "strict": True, "schema": schema}},
    )
    ctx = json.loads(response.output_text)
    usage = response.usage
    ctx["cost_usd"] = round(
        (usage.input_tokens * LLM_PRICE_PER_M["input"] + usage.output_tokens * LLM_PRICE_PER_M["output"]) / 1e6, 4
    )
    log(f"[context] {name}: {len(ctx['keyterms'])} keyterms, ${ctx['cost_usd']:.3f}")
    return ctx


def cap_keyterms(terms):
    out, seen, words = [], set(), 0
    for t in terms:
        t = " ".join(t.split())
        n = len(t.split())
        if not t or n > 6 or t.lower() in seen:
            continue
        if words + n > KEYTERMS_MAX_WORDS:
            break
        out.append(t)
        seen.add(t.lower())
        words += n
    return out


def extract_audio(name):
    dest = AUDIO / f"{name}.opus"
    if dest.exists():
        return dest
    tmp = dest.with_name(dest.stem + ".tmp.opus")
    run(
        [
            "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(VIDEOS / f"{name}.mp4"),
            "-vn", "-ac", "1", "-ar", "16000", "-c:a", "libopus", "-b:a", "32k", str(tmp),
        ]
    )
    tmp.rename(dest)
    return dest


def done(name):
    cache = PROMPTS / f"{name}.json"
    return (SUBS / f"{name}.srt").exists() and cache.exists() and "transcript_id" in json.loads(cache.read_text())


def transcribe(name):
    from assemblyai import TranscriptStatus
    from assemblyai.prerecorded import v2 as aai

    ctx = asr_context(name)
    audio = extract_audio(name)
    config = {"speech_models": [ASR_MODEL], "language_code": "en", "prompt": ctx["prompt"],
              "disfluencies": False}  # stt-3-7 keeps fillers and false starts by default
    if ctx["keyterms"]:
        config["keyterms_prompt"] = ctx["keyterms"]
    transcriber = aai.Transcriber(
        api_key=os.environ["ASSEMBLYAI_API_KEY"], config=aai.TranscriptionConfig(**config)
    )
    transcript = transcriber.transcribe(str(audio))
    if transcript.status == TranscriptStatus.error:
        raise RuntimeError(f"AssemblyAI: {transcript.error}")

    srt = SUBS / f"{name}.srt"
    tmp = srt.with_name(srt.name + ".tmp")
    tmp.write_text(transcript.export_subtitles_srt())
    tmp.rename(srt)
    # Marked done only after the .srt is in place, so a crash just redoes it.
    ctx.update(transcript_id=transcript.id, asr_model=ASR_MODEL, audio_duration=transcript.audio_duration)
    (PROMPTS / f"{name}.json").write_text(json.dumps(ctx, indent=2, ensure_ascii=False) + "\n")
    hours = (transcript.audio_duration or 0) / 3600
    return f"subtitled ({hours:.1f} h, ~${hours * ASR_PRICE_PER_HOUR:.2f})"


# ---------------------------------------------------------------- plumbing


def run(cmd, capture=False):
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=HERE)
    if p.returncode != 0:
        raise RuntimeError(f"{cmd[0]} failed: {(p.stderr or p.stdout).strip()[-800:]}")
    return p.stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="only these recordings (basename, e.g. lecture03_01)")
    ap.add_argument("-t", "--transcriptions", type=int, default=4, help="parallel transcriptions (default 4)")
    ap.add_argument("-l", "--list", action="store_true", help="only show recordings, their decks and what's done")
    args = ap.parse_args()

    load_env()
    names = sorted(p.stem for p in VIDEOS.glob("*.mp4"))
    if args.names:
        unknown = set(args.names) - set(names)
        if unknown:
            sys.exit(f"no such recording in videos/: {', '.join(sorted(unknown))}")
        names = args.names

    for n in names:
        decks = ", ".join(d.name for d in decks_for(n)) or "(no deck)"
        log(f"{'S' if done(n) else '-'}  {n:<40} {decks}")
    if args.list:
        return

    for key in ("ASSEMBLYAI_API_KEY", "OPENAI_API_KEY"):
        if not os.environ.get(key):
            sys.exit(f"{key} missing (put it in vids/.env)")
    for tool in ("ffmpeg", "pdftotext"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found on PATH")
    for d in (AUDIO, SUBS, PROMPTS):
        d.mkdir(exist_ok=True)

    todo = [n for n in names if not done(n)]
    failures = []
    started = time.time()
    with ThreadPoolExecutor(args.transcriptions) as tr:
        futures = {tr.submit(transcribe, n): n for n in todo}
        for fut in as_completed(futures):
            n = futures[fut]
            try:
                log(f"[subtitles] {n}: {fut.result()}")
            except Exception as e:  # keep going with the other recordings
                failures.append(n)
                log(f"[subtitles] {n}: FAILED - {e}")

    log(f"done in {(time.time() - started) / 60:.0f} min" + (f", {len(failures)} failed: {failures}" if failures else ""))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
