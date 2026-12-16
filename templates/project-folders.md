# Project folder layout

```
<project-name>/
├─ story/
│  └─ story.md              approved story, length, format, language, voice model
├─ characters/
│  ├─ <name>.md             character sheet (LOCKED)
│  └─ <name>-sheet.png      character sheet image
├─ locations/
│  ├─ <place>.md            location sheet (LOCKED)
│  └─ <place>-preview.png
├─ script/
│  ├─ script.md             confirmed script
│  └─ timeline.md           real start/end time of every shot
├─ voices/
│  ├─ S01-L01-<name>.mp3    one file per line
│  └─ voices.md             list: file, text, voice, credits used
├─ audio/
│  ├─ music.wav
│  └─ mix.wav               voices + music
├─ anim/
│  ├─ index.html            renderAt(seconds)
│  ├─ characters.js
│  ├─ locations.js
│  ├─ shots.js
│  └─ mouth/                mouth levels per voice line (.json)
├─ frames/                  temporary PNG frames (delete after approval, ask first)
└─ video/
   ├─ final.mp4
   └─ preview-720p.mp4
```

For episode 2, copy `characters/`, `locations/`, `anim/characters.js` and `anim/locations.js`, and keep the same voices. Only the story, script, voices and shots are new.
