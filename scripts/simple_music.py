#!/usr/bin/env python3
"""Make a simple, cheerful looping background tune as a WAV file.

Uses only the Python standard library (no install needed).
It is a simple tune (melody + bass + soft beat), good for cute cartoon
background music, not a full produced song.

Usage:
  python3 simple_music.py --seconds 60 --mood happy --out music.wav
Moods: happy, calm, silly, adventure
"""
import argparse
import math
import random
import struct
import wave

RATE = 44100

MOODS = {
    # tempo (bpm), root MIDI note, scale steps, chord roots (scale degrees), melody density
    "happy":     (118, 60, [0, 2, 4, 5, 7, 9, 11], [0, 4, 5, 3], 0.75),
    "calm":      (84,  57, [0, 2, 4, 7, 9],        [0, 3, 4, 2], 0.45),
    "silly":     (132, 62, [0, 2, 4, 5, 7, 9, 11], [0, 5, 3, 4], 0.85),
    "adventure": (108, 55, [0, 2, 3, 5, 7, 8, 10], [0, 5, 6, 4], 0.70),
}


def freq(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def note_at(root, scale, degree):
    octave, step = divmod(degree, len(scale))
    return root + 12 * octave + scale[step]


def tone(buf, start, dur, f, vol, kind="soft"):
    """Add one note into buf (list of floats)."""
    n0 = int(start * RATE)
    n = int(dur * RATE)
    attack, release = int(0.01 * RATE), int(min(0.12, dur * 0.5) * RATE)
    for i in range(n):
        j = n0 + i
        if j >= len(buf):
            break
        t = i / RATE
        if kind == "soft":       # rounded, music-box like
            s = math.sin(2 * math.pi * f * t) + 0.3 * math.sin(4 * math.pi * f * t)
        elif kind == "bass":
            s = math.sin(2 * math.pi * f * t) + 0.15 * math.sin(6 * math.pi * f * t)
        else:                    # noise hat
            s = random.uniform(-1, 1)
        env = 1.0
        if i < attack:
            env = i / attack
        elif i > n - release:
            env = max(0.0, (n - i) / release)
        if kind == "hat":
            env *= math.exp(-t * 60)
        buf[j] += s * vol * env


def kick(buf, start, vol):
    n0, n = int(start * RATE), int(0.18 * RATE)
    for i in range(n):
        j = n0 + i
        if j >= len(buf):
            break
        t = i / RATE
        f = 120 * math.exp(-t * 18) + 40
        buf[j] += math.sin(2 * math.pi * f * t) * vol * math.exp(-t * 14)


def make(seconds, mood, seed):
    random.seed(seed)
    bpm, root, scale, chords, density = MOODS[mood]
    beat = 60.0 / bpm
    bar = 4 * beat
    # length rounded to whole 4-bar phrases so it loops cleanly
    phrase = 4 * bar
    phrases = max(1, math.ceil(seconds / phrase))
    total = phrases * phrase
    buf = [0.0] * int(total * RATE + RATE)

    # one 4-bar melody, repeated (with a small variation on repeats)
    melody = []
    deg = 7
    for b in range(4):
        for s in range(8):  # eighth notes
            if random.random() < density or s == 0:
                deg = max(4, min(12, deg + random.choice([-2, -1, 1, 2, 0])))
                if s == 0:
                    deg = 7 + chords[b]
                melody.append((b * bar + s * beat / 2, deg))

    for p in range(phrases):
        base = p * phrase
        for b in range(4):
            c = chords[b]
            t0 = base + b * bar
            # bass: root on beats 1 and 3
            for k in (0, 2):
                tone(buf, t0 + k * beat, beat * 1.6, freq(note_at(root - 24, scale, c)), 0.22, "bass")
            # soft chord pad on beat 1
            for d in (0, 2, 4):
                tone(buf, t0, bar * 0.95, freq(note_at(root - 12, scale, c + d)), 0.05, "soft")
            # beat: kick on 1 and 3, hat on off-beats
            for k in range(4):
                if k in (0, 2):
                    kick(buf, t0 + k * beat, 0.35)
                tone(buf, t0 + k * beat + beat / 2, 0.05, 0, 0.05, "hat")
        for (t, d) in melody:
            if p % 2 == 1 and random.random() < 0.2:
                d += random.choice([-1, 1])
            tone(buf, base + t, beat * 0.45, freq(note_at(root, scale, d)), 0.16, "soft")

    buf = buf[: int(seconds * RATE)]
    # gentle fade in/out, then normalise to about -3 dBFS
    fade = int(min(1.5, seconds / 6) * RATE)
    for i in range(fade):
        buf[i] *= i / fade
        buf[-1 - i] *= i / fade
    peak = max(1e-9, max(abs(x) for x in buf))
    gain = 0.7 / peak
    return [x * gain for x in buf]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seconds", type=float, default=30)
    ap.add_argument("--mood", choices=sorted(MOODS), default="happy")
    ap.add_argument("--seed", type=int, default=7, help="change for a different tune")
    ap.add_argument("--out", default="music.wav")
    a = ap.parse_args()
    data = make(a.seconds, a.mood, a.seed)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 32767)) for x in data))
    print(f"wrote {a.out}: {a.seconds:.1f} s, mood={a.mood}")


if __name__ == "__main__":
    main()
