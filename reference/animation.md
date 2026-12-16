# Building the animation in code

The secret to characters that never drift: **draw each character and each place once, as a function, and reuse that function in every shot.** You never draw a character "freshly" for a new scene.

## Recommended setup: one HTML page that can draw any moment

`anim/index.html` (plus `anim/characters.js`, `anim/locations.js`, `anim/shots.js`):

- `characters.js`: one function per character, e.g. `drawMimi(ctx, {x, y, scale, facing, pose, expression, mouth, blink, t})`.
  - All colours come from the character sheet (hex codes). Write them as constants at the top: `const MIMI = {fur:'#F6C28B', ...}`.
  - `pose` and `expression` choose from a fixed list on the sheet (e.g. `stand`, `walk`, `wave`; `happy`, `surprised`, `sad`).
  - `mouth` is a number 0–1 (closed → wide open), driven by the voice (see below).
  - `blink` lets eyes close for 2–3 frames every few seconds so characters feel alive.
- `locations.js`: one function per place, e.g. `drawKitchen(ctx, {camera, t})`, using the location sheet's colours and fixed items.
- `shots.js`: a list of shots from the script. Each shot has start and end times, location, characters with positions and poses over time, speaker, and camera.
- `index.html` exposes `window.renderAt(seconds)`, which clears the canvas and draws that exact moment. It must give the same picture every time for the same time (no `Math.random()` without a fixed seed; no real clock).

Canvas size: 1080×1920 for vertical, 1920×1080 for horizontal.

## Making it cute
- Big heads (about 1/3 of body height), big eyes with a white highlight, small mouth, round shapes, soft outlines (2–4 px, slightly darker than the fill).
- Gentle movement: idle breathing (scale 1.00→1.02), little bounces when walking, ease-in-out on every move.
- Squash and stretch for jumps and surprises.
- Soft, bright palettes. Shadows as simple darker ellipses under characters.

## Lip sync from voice files
1. Convert each voice file to WAV and measure loudness per frame:
   `python3 scripts/mouth_levels.py voices/S01-L01-mimi.mp3 --fps 30 --ffmpeg "$FFMPEG" > anim/mouth/S01-L01.json`
2. In `shots.js`, while a line is playing, set the speaker's `mouth` from that list (frame index = time × fps). Everyone else keeps `mouth: 0`.
3. Add a little smoothing so mouths do not flicker.

## Timing shots to voices
- Shot length = the length of its voice lines + a short pause (0.3–0.6 s) + any action time.
- Read real durations from the files (`mouth_levels.py` prints `duration`). Never guess.
- Keep a timeline in `script/timeline.md`: shot, start, end, voice files.

## Rendering frames (Playwright)
A small Python script opens `anim/index.html` in headless Chromium, and for each frame `n` calls `renderAt(n / fps)` and saves a PNG:

```python
from playwright.sync_api import sync_playwright
import sys, pathlib
fps, seconds, out = 30, float(sys.argv[1]), pathlib.Path("frames")
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((pathlib.Path("anim/index.html").resolve()).as_uri())
    for n in range(int(seconds * fps)):
        pg.evaluate(f"window.renderAt({n / fps})")
        pg.locator("canvas").screenshot(path=str(out / f"f{n:05d}.png"))
    b.close()
```

Render a **3–5 second test** first and show it before rendering the whole video.

## Joining everything (FFmpeg)
1. Build the voice track by placing each voice file at its start time (an FFmpeg `adelay` + `amix` filter, or a list made with a small script).
2. Mix the music under it at about −18 to −22 dB relative to the voices.
3. Join frames and audio:
   `"$FFMPEG" -framerate 30 -i frames/f%05d.png -i audio/mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest video/final.mp4`
4. Subtitles (if wanted): draw them in the canvas from the script text. This is the most reliable way, and fonts for any language work through the browser.
5. Make a small preview for phones if the file is big: `-vf scale=-2:720 -crf 28`.

## Checks before showing the user
- Every character matches its sheet in every shot (colours, clothes, signature item).
- Only the speaking character's mouth moves.
- Nothing important is cut off at the edges (keep a safe margin of about 5%).
- No text or signs in the scene that were not asked for.
- Total length matches the request. Audio peaks stay below −1 dB.
