# Music options

Always let the user choose. Always keep music quieter than the voices.

## A. Simple music written by Claude (free)
`scripts/simple_music.py` makes a short, cheerful looping tune as a WAV file using only Python (no install needed).

```
python3 scripts/simple_music.py --seconds 60 --mood happy --out audio/music.wav
```
Moods: `happy`, `calm`, `silly`, `adventure`. Tempo and key change per mood. It loops cleanly, so set `--seconds` to the video length.

Tell the user honestly: it is a simple tune (melody, bass and soft beat), good for cute background music, not a full produced song.

## B. ElevenLabs music (uses credits)
If the user's ElevenLabs account offers a music feature:
1. Describe the music from the story: mood, tempo, instruments, "instrumental, no vocals", and length.
2. Check the credit cost shown on the page and the remaining credits. Tell the user and **wait for yes**.
3. Generate, download into `audio/`, and ask the user to listen.
If the feature is not available on their plan, say so and offer option A or C.

## C. No music, or the user's own file
The user can put their own music file in `audio/`. Remind them to use music they have the right to use.
