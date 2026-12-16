# Setup: check and install what AniAutomation needs

Check each item. If one is missing: say what it is, where it comes from, that it is free, and roughly how big it is, then ask "Shall I install it?". Install only after a yes. If you are not allowed to run the install yourself, give the exact command for the user to copy into their terminal, then check again.

## 1. Python 3

Check: `python3 --version`
- macOS: comes with Xcode Command Line Tools (`xcode-select --install`), or from python.org.
- Windows: `winget install Python.Python.3.12`

## 2. FFmpeg (joins frames, voices and music into a video)

Check: `ffmpeg -version`. If that fails, also check for the Python package: `python3 -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`.

Install, easiest first:
- Any computer with Python: `python3 -m pip install --user imageio-ffmpeg` (about 30 MB; gives an FFmpeg binary inside the package, use the path it prints)
- macOS with Homebrew: `brew install ffmpeg`
- Windows: `winget install Gyan.FFmpeg`

Use whichever works. Store the path you will use, for example `FFMPEG=/path/to/ffmpeg`.

## 3. Frame renderer (draws each animation frame)

The animation is an HTML page drawn by code (see `animation.md`). Frames are captured with Playwright and Chromium.

Check: `python3 -c "import playwright; print('ok')"`
Install:
```
python3 -m pip install --user playwright
python3 -m playwright install chromium
```
(Chromium download is about 150 MB. It is separate from the user's own Chrome and does not touch their logins.)

If Playwright cannot be installed, a fallback is drawing frames with Python Pillow (`python3 -m pip install --user pillow`) using the same shapes and colours.

## 4. Chrome with ElevenLabs logged in

You control the user's Chrome through Claude in Chrome. Check that:
- the Claude in Chrome tools are available in this chat. If not, tell the user to connect Claude in Chrome, or explain that voices must then be made by hand.
- opening `https://elevenlabs.io/app` shows their account, not a login page. If it shows a login page, ask the user to log in themselves. Never type their password.

## 5. Disk space

A 90-second video needs roughly 1–3 GB of temporary frames. Check free space and warn if it is low. Delete the temporary frames only after the final video is approved, and ask first.

## Where this works

| Where the user runs Claude | What works |
|---|---|
| Claude Code or Claude desktop on the computer, with Claude in Chrome | Everything |
| Claude on the computer, no Claude in Chrome | Everything except making voices automatically: the user makes voices by hand from your script, and you continue |
| Claude on the web or phone | Story, characters, script and drawing code only. Say so at the start |
