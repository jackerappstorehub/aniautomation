# Character sheet: <Name>

Status: DRAFT / **LOCKED** (date)

## Who
- **Role in the story:**
- **Personality (3–5 words):**
- **Age / species:**

## Look (be exact: someone should be able to draw the same character without guessing)
| Part | Description | Colour (hex) |
|---|---|---|
| Body shape | e.g. round, head = 1/3 of height | |
| Skin / fur | | #...... |
| Hair / ears | | #...... |
| Eyes | shape, size, highlight | #...... |
| Clothes | each piece | #...... |
| Signature item | always with them | #...... |
| Outline | thickness, colour | #...... |

**Must always be true (3–5 points):** e.g. "red bow on left ear", "blue scarf", "never without backpack"
**Must never appear:** e.g. "no hat", "no shoes"

## Poses (fixed list, the code may only use these)
- stand · walk · run · wave · sit · jump · point · ...

## Expressions (fixed list)
- happy · surprised · sad · angry · thinking · ...

## Mouth shapes
- closed · small · medium · wide (driven by voice loudness 0–1)

## Way of speaking
- **Speech style:** e.g. short sentences, polite, says "yay!" a lot
- **Catchphrase:**
- **Words they never use:**

## Voice (LOCKED after Step 6)
- **ElevenLabs voice name / ID:**
- **Model:**
- **Settings (speed, style):**

## Code
- **Component:** `drawName(ctx, {x, y, scale, facing, pose, expression, mouth, blink, t})` in `anim/characters.js`
- **Sheet image:** `characters/<name>-sheet.png`
