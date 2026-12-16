# Voices with ElevenLabs in the user's Chrome

The user is already logged in to ElevenLabs in Chrome. You drive it with Claude in Chrome. Page layouts change over time: look at the page, find the control, and adapt. If you cannot find something, ask the user.

## Hard rules
- Never buy, upgrade, top up, or turn on auto top-up or usage-based billing. If a payment or plan page appears, stop and tell the user.
- Never type passwords or API keys.
- Always tell the user the credit cost and get a yes before generating.
- Use the exact words from the approved script. Do not "improve" lines while generating.

## 1. Check credits
Open the account or subscription page and read the remaining credits. Roughly 1 credit = 1 character of text on most models (check the page; some models cost less or more).
Count the characters of every line you will generate. Tell the user:
> "All lines together are about X characters, roughly X credits. You have Y left. Shall I go ahead?"

If there are not enough credits, say so and stop. Offer to generate only some scenes, or let the user decide.

## 2. Choose a voice per character
- Open the voice library or "voices" page. Filter by the cartoon's language, gender and age.
- For cartoons, cheerful, clear, expressive voices work best.
- Shortlist 2–3 per character and play the preview. You cannot hear it, so describe the voices from their labels and ask the user to listen and pick.
- Some voices must be added to "My voices" before use, and some plans limit how many. If adding needs a paid plan, tell the user and pick another.
- Write the chosen voice name (and ID if shown) on the character sheet under **Voice (LOCKED)**.

## 3. Pick the model
Choose a model that supports the cartoon's language (look for "multilingual" or the language in the model description). Use the same model for the whole project and note it in `story/story.md`.

## 4. Generate line by line
For each line in script order:
1. Open Text to Speech.
2. Select the character's locked voice and the project model.
3. Paste the exact line. If the page supports emotion or style tags, you may add the tone from the script, but keep the words exact.
4. Generate, then download.
5. Rename and move the file to `voices/S<scene>-L<line>-<character>.mp3`, for example `voices/S02-L05-mimi.mp3`.
6. Keep a list in `voices/voices.md`: file, line text, voice, credits used.

After the first 3–5 lines, stop and ask the user to listen: is it the right voice, speed and pronunciation? Fix settings before doing the rest.

If a line sounds wrong (the user tells you), regenerate only that line. Keep old takes as `…-take2.mp3`. Do not delete them.

## 5. When downloads land in the wrong folder
Chrome saves to its download folder (often `~/Downloads`). Move each file into the project's `voices/` folder right after download, and check the newest file is the one you expect before renaming it.

## 6. Making voices by hand (fallback)
If Claude in Chrome is not available: give the user a table of every line (file name, voice, exact text). They generate and download each one into `voices/` with the given names, then tell you to continue.
