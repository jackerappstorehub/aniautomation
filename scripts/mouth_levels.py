#!/usr/bin/env python3
"""Measure how loud a voice file is in each video frame, for lip sync.

Prints JSON: {"fps": 30, "duration": 2.41, "levels": [0.0, 0.12, 0.8, ...]}
Each level is 0 (silent, mouth closed) to 1 (loudest, mouth wide open).

WAV files are read directly. Other formats (mp3 from ElevenLabs) are
converted with FFmpeg first; pass --ffmpeg or set it on PATH.

Usage:
  python3 mouth_levels.py voices/S01-L01-mimi.mp3 --fps 30 --ffmpeg /path/to/ffmpeg > S01-L01.json
"""
import argparse
import array
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave


def to_wav(path, ffmpeg):
    if path.lower().endswith(".wav"):
        return path, None
    exe = ffmpeg or shutil.which("ffmpeg")
    if not exe:
        sys.exit("FFmpeg not found: pass --ffmpeg /path/to/ffmpeg (see reference/setup.md)")
    fd, tmp = tempfile.mkstemp(suffix=".wav")
    os.close(fd)
    subprocess.run([exe, "-y", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "22050",
                    "-sample_fmt", "s16", tmp], check=True)
    return tmp, tmp


def levels(wav_path, fps, smooth):
    with wave.open(wav_path, "rb") as w:
        ch, width, rate, n = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
        if width != 2:
            sys.exit("Only 16-bit WAV is supported; convert with FFmpeg first")
        raw = array.array("h", w.readframes(n))
    if ch > 1:
        raw = array.array("h", raw[::ch])
    duration = n / rate
    per = rate / fps
    out = []
    for f in range(int(math.ceil(duration * fps))):
        seg = raw[int(f * per): int((f + 1) * per)]
        rms = math.sqrt(sum(x * x for x in seg) / len(seg)) / 32768 if seg else 0.0
        out.append(rms)
    peak = max(out) if out else 0
    if peak > 0:
        out = [min(1.0, x / (peak * 0.8)) for x in out]
    # below this the mouth stays closed (breath and noise)
    out = [0.0 if x < 0.12 else x for x in out]
    # smoothing so the mouth does not flicker
    sm, prev = [], 0.0
    for x in out:
        prev = prev + (x - prev) * smooth
        sm.append(round(prev, 3))
    return duration, sm


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--smooth", type=float, default=0.6, help="0-1, lower = smoother")
    ap.add_argument("--ffmpeg", default=None)
    a = ap.parse_args()
    wav_path, tmp = to_wav(a.file, a.ffmpeg)
    try:
        duration, lv = levels(wav_path, a.fps, a.smooth)
    finally:
        if tmp:
            os.remove(tmp)
    json.dump({"fps": a.fps, "duration": round(duration, 3), "levels": lv}, sys.stdout)
    print()


if __name__ == "__main__":
    main()
