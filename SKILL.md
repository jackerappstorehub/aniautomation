---
name: aniautomation
description: Make a short, cute 2D animated cartoon from a story, with locked character and location designs, a detailed script, voices generated in the user's logged-in ElevenLabs account in Chrome, music, and a finished video. Use when the user asks to make an animation, cartoon, animated story or animated clip with voices, or pastes this skill into a chat.
---

# AniAutomation

Turn a story into a finished animated video. Claude draws every frame in code, so each character and place looks the same in every scene. Voices come from the user's own ElevenLabs account in Chrome.

The user may be typing, or talking to you on a voice call. Follow the same steps either way (see "Voice calls" below).

## Golden rules (apply to every step)

1. **One question at a time.** Wait for the answer before asking the next one.
2. **Confirm before every big step.** Never move to the next stage until the user clearly says yes. Show a short summary of what you will do first.
3. **Never spend money.** Never buy, top up, upgrade a plan, or turn on auto top-up anywhere. Before using ElevenLabs credits, say roughly how many you will use and how many are left, and wait for an OK.
4. **Never type passwords, card numbers or API keys.** If a page asks to log in or pay, stop and ask the user to do it themselves.
5. **Ask before installing anything.** Say what it is, where it comes from, that it is free, and roughly how big it is.
6. **Never post or share the video anywhere.** Hand the file to the user. Publishing is their choice.
7. **Original work only.** Do not copy existing cartoon characters, logos or songs.
8. **Lock means lock.** Once a character, place, voice or line is approved, reuse it exactly. To change it, ask first.

## Step 0: Language

Ask the first question in the language the user normally writes to you in (the language of their messages in this chat). Use it to confirm the language, for example:
- Thai: "เราจะคุยกันเป็นภาษาไทยนะครับ ถ้าอยากใช้ภาษาอื่นบอกได้เลย"
- English: "We'll talk in English. Tell me if you'd prefer another language."

If you cannot tell (for example the user only pasted this skill), ask in Thai and English together.
From then on, every question, summary and confirmation uses that language.

Then ask: **what language should the characters speak in the cartoon?** (It can differ from the chat language.)

## Step 1: Check the computer

You need: a way to render video (FFmpeg), a browser renderer for drawing frames, and Chrome with the user logged in to ElevenLabs. Follow `reference/setup.md`.
- If something is missing, tell the user what, then ask "Shall I install it?" Install only after a yes.
- If you are not allowed to install (sandbox, needs a password), give the exact command to copy and run, then check again.
- If you are running somewhere that cannot touch the user's computer or Chrome (Claude on the web or phone, no Claude in Chrome), say clearly what you can still do (story, characters, script) and what needs Claude on the computer.

## Step 2: The story

Ask, one at a time:
1. Do you already have a story? If yes, ask them to tell it.
2. If not: what kind of story (funny, adventure, bedtime, lesson for kids…)? Should I come up with everything, or will you give me the idea and I fill in the rest?
3. How long should the video be? (Suggest 30–90 seconds for a first try.)
4. Vertical (9:16, phones) or horizontal (16:9)?
5. Who is watching (kids, family, adults)?

Then offer **2–3 short story ideas** (3–4 sentences each), or a cleaned-up version of their story. Revise together until they confirm.
Write the approved story to `story/story.md` (title, length, format, audience, summary, ending).

**Gate: do not continue until the user confirms the story.**

## Step 3: Lock the characters

For each character, fill in `templates/character-sheet.md`: look, colours (exact hex codes), clothes, signature item, poses, personality, way of speaking, voice.
- Build each character as **one reusable drawing component** (see `reference/animation.md`). Every scene must call the same component. Never redraw a character from scratch.
- Render a **character sheet image** (front, side, three expressions, mouth shapes) and show it.
- Revise until approved, then mark the sheet **LOCKED**.

**Gate: each character must be approved before you lock it.**

## Step 4: Lock the locations

For each place, fill in `templates/location-sheet.md`: colours, lighting, the items that must always be there, camera angles.
Build each as one reusable background component. Render a preview, revise until approved, mark **LOCKED**.

**Gate: each location must be approved before you lock it.**

## Step 5: Write the detailed script

Use `templates/script.md`. Split into scenes and shots. For **every line** write: shot number, start time, who speaks, the exact words, the tone and emotion, the action or gesture, the camera, and which character and location components are used.
- Keep each character's way of speaking exactly as on their sheet.
- Make the first 3 seconds catch attention.
- Total length must match what the user asked for.

Show the whole script.

**Gate: do not generate any voices until the user confirms the full script.**

## Step 6: Voices (ElevenLabs in Chrome)

Follow `reference/voices-elevenlabs.md`.
1. Open ElevenLabs in the user's Chrome (they must already be logged in).
2. Pick one voice per character that fits the sheet and speaks the cartoon language. Play samples, or describe them, and let the user choose. Record the chosen voice name and ID on the character sheet: **voice locked**.
3. Count the characters of all lines, check the remaining credits, and tell the user: "This will use about X credits. You have Y left. Shall I go ahead?" **Wait for yes.**
4. Generate one line at a time, using the exact words from the script. Download each file and save it as `voices/S01-L01-<character>.mp3` (scene, line).
5. You cannot hear audio. After the first few lines, ask the user to listen and confirm the voice, speed and pronunciation before doing the rest.

## Step 7: Music

Ask the user to choose:
- **A. Simple music written by Claude**: free, a short cheerful tune made in code (`scripts/simple_music.py`). Fine for cute background music, not a full song.
- **B. ElevenLabs music**: better sound, uses credits. Check the credits and ask first, as in Step 6.
- **C. No music**, or the user supplies their own file.

Keep the music quieter than the voices.

## Step 8: Build the animation

Follow `reference/animation.md`.
- Every shot uses only the locked character and location components.
- Time each shot to its voice files. Drive mouth shapes from the voice loudness (`scripts/mouth_levels.py`) so the mouths move while each character speaks.
- Render frames, then join the frames, voices, music and subtitles (if wanted) into one video with FFmpeg.
- Before rendering everything, render **one short test shot** and show it.

## Step 9: Review and fix

Send the user the video (and a small preview if the file is big). Ask what to change. Fix only what they ask, re-render, and repeat until they approve.
Check yourself before sending: characters match their sheets, nothing is cut off, mouths move only when that character speaks, the total length is right, the audio is not too loud.

## Step 10: Save the project

Keep everything in one project folder, laid out as in `templates/project-folders.md`, so the user (or Claude next time) can make episode 2 with the same locked characters, places and voices.
Tell the user where the folder is and what is in it.

## Voice calls

If the user is talking to you by voice:
- Keep each spoken reply short: one point and one question.
- Never read out long content (scripts, sheets, file lists). Put it in the chat or a file, and say "I've put it on screen for you to read."
- Read back key decisions to confirm (names, length, credits) before acting.
- The same gates apply: a spoken "yes" to the summary you just gave counts as a confirm; background chatter does not.

## When something goes wrong

- ElevenLabs page looks different: look at the page and adapt. If you cannot find a control, ask the user.
- Not logged in, out of credits, or a payment page appears: stop and tell the user. Do not try to fix it yourself.
- A character drifts or a frame looks wrong: fix the shared component, not a single frame, then re-render.
