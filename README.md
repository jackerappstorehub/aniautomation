# AniAutomation

**ภาษาไทย** · [English](#english)

สกิลให้ Claude สร้างการ์ตูนแอนิเมชันน่ารักๆ พร้อมเสียงพากย์ ตั้งแต่คิดเรื่องจนได้ไฟล์วิดีโอ
ตัวละครและฉากหน้าตาเหมือนเดิมทุกฉาก เพราะ Claude เขียนโค้ดวาดแต่ละตัวไว้ชุดเดียว แล้วใช้ซ้ำทุกช็อต
เสียงพากย์เจนจากบัญชี ElevenLabs ของคุณเองใน Chrome

## สกิลนี้ทำอะไรบ้าง (เรียงตามลำดับ)
1. **ถามภาษา:** คุยภาษาที่คุณใช้ประจำ และถามว่าตัวละครในการ์ตูนจะพูดภาษาอะไร
2. **เช็กเครื่อง:** ขาดโปรแกรมอะไร จะบอกและถามก่อนติดตั้งให้ (ฟรีทั้งหมด)
3. **คิดเนื้อเรื่อง:** มีเรื่องอยู่แล้วก็เล่าให้ฟัง หรือให้ Claude คิดให้ แล้วช่วยกันแก้จนคุณคอนเฟิร์ม ความยาวกำหนดเองได้
4. **ล็อกตัวละคร:** ทำแผ่นตัวละครทีละตัว ทั้งหน้าตา สี ชุด ท่าทาง นิสัย วิธีพูด ผ่านแล้วล็อก
5. **ล็อกสถานที่:** ทำแผ่นฉากทีละที่ ผ่านแล้วล็อก
6. **เขียนบทละเอียด:** ทุกบรรทัดบอกว่าใครพูด พูดว่าอะไร น้ำเสียงไหน วินาทีไหน ท่าทาง มุมกล้อง คุณคอนเฟิร์มก่อนเจนเสียง
7. **เจนเสียงพากย์:** ใน ElevenLabs บน Chrome ที่ล็อกอินไว้ บอกก่อนว่าจะใช้เครดิตเท่าไหร่ แล้วรอคุณโอเค
8. **ดนตรี:** คุณเลือกเองว่าจะใช้เพลงง่ายๆ ที่ Claude เขียน (ฟรี) เพลงจาก ElevenLabs (ใช้เครดิต) หรือไม่ใส่เพลง
9. **ทำแอนิเมชัน:** Claude วาดด้วยโค้ด ปากขยับตามเสียง ลองทำช็อตทดสอบให้ดูก่อน แล้วประกอบเป็นวิดีโอ
10. **ตรวจและแก้:** คุณดูแล้วบอกจุดแก้ จนพอใจ งานทั้งหมดเก็บเป็นโฟลเดอร์ ทำตอนต่อไปใช้ตัวละครเดิมได้เลย

พิมพ์คุยหรือโทรคุยด้วยเสียงก็ทำตามขั้นตอนเดียวกัน

## สิ่งที่ต้องมี
- **Claude บนคอมพิวเตอร์:** Claude Code หรือแอป Claude desktop
- **Claude in Chrome:** ให้ Claude คุม Chrome ไปเจนเสียงได้
- **บัญชี ElevenLabs ล็อกอินไว้ใน Chrome:** ใช้แพ็กเกจที่มีอยู่ สกิลไม่ซื้อหรือเติมเงินเด็ดขาด
- **Python 3, FFmpeg, Playwright:** ถ้ายังไม่มี สกิลจะถามแล้วติดตั้งให้

ถ้าใช้ Claude บนเว็บหรือมือถือ ทำได้แค่เนื้อเรื่อง ตัวละคร บท และโค้ดวาด ส่วนเจนเสียงกับทำวิดีโอต้องใช้ Claude บนคอมพิวเตอร์

## วิธีติดตั้งและใช้
- **Claude Code:** ก๊อปโฟลเดอร์นี้ไปไว้ที่ `~/.claude/skills/aniautomation/` แล้วพิมพ์ว่า "อยากทำการ์ตูนแอนิเมชัน"
- **แอป Claude:** เพิ่มสกิลจากไฟล์ zip ของโฟลเดอร์นี้ในหน้าตั้งค่าสกิล หรือแนบไฟล์ `SKILL.md` ในแชตแล้วบอกว่า "ใช้สกิลนี้ทำการ์ตูนให้หน่อย"

## สิ่งที่สกิลจะไม่ทำเด็ดขาด
- ไม่ซื้อ ไม่เติมเงิน ไม่เปลี่ยนแพ็กเกจ ไม่เปิดเติมเงินอัตโนมัติ
- ไม่พิมพ์รหัสผ่าน เลขบัตร หรือ API key
- ไม่ใช้เครดิตโดยไม่ถาม ไม่ติดตั้งโปรแกรมโดยไม่ถาม
- ไม่โพสต์หรือแชร์วิดีโอที่ไหน ส่งไฟล์ให้คุณตัดสินใจเอง
- ไม่ลอกตัวละคร โลโก้ หรือเพลงของคนอื่น

## ไฟล์ในโฟลเดอร์นี้
| ไฟล์ | คืออะไร |
|---|---|
| `SKILL.md` | ขั้นตอนที่ Claude ทำตาม (ภาษาอังกฤษ Claude อ่าน แต่คุยกับคุณเป็นภาษาของคุณ) |
| `reference/setup.md` | วิธีเช็กและติดตั้งโปรแกรม |
| `reference/voices-elevenlabs.md` | วิธีเจนเสียงใน ElevenLabs |
| `reference/animation.md` | วิธีวาดแอนิเมชันให้ตัวละครคงที่ ปากตรงเสียง และประกอบวิดีโอ |
| `reference/music.md` | ทางเลือกดนตรี 3 แบบ |
| `templates/` | แบบฟอร์มแผ่นตัวละคร แผ่นสถานที่ บท และโครงโฟลเดอร์ |
| `scripts/simple_music.py` | เขียนเพลงประกอบง่ายๆ (ไม่ต้องติดตั้งอะไร) |
| `scripts/mouth_levels.py` | วัดความดังเสียงทีละเฟรม ใช้ขยับปากตัวละคร |

---

<a id="english"></a>
# AniAutomation (English)

A skill that lets Claude make a cute animated cartoon with voices, from the story idea to a finished video file.
Characters and places look the same in every scene, because Claude draws each one once in code and reuses it in every shot.
Voices are generated in your own ElevenLabs account in Chrome.

## What it does (in order)
1. **Language:** talks in the language you normally use, and asks what language the characters should speak.
2. **Check the computer:** if a program is missing, it tells you and asks before installing it (all free).
3. **Story:** tell it your story, or let Claude come up with one. You revise together until you confirm. You choose the length.
4. **Lock the characters:** one sheet per character (look, colours, clothes, poses, personality, way of speaking). Approved, then locked.
5. **Lock the locations:** one sheet per place. Approved, then locked.
6. **Detailed script:** every line says who speaks, the exact words, tone, timing, action and camera. You confirm before any voices are made.
7. **Voices:** made in ElevenLabs in your logged-in Chrome. It tells you the credit cost first and waits for your OK.
8. **Music:** you choose: simple music written by Claude (free), ElevenLabs music (uses credits), or none.
9. **Animation:** drawn in code, mouths move with the voices. A test shot first, then the full video.
10. **Review:** you ask for fixes until you are happy. Everything is saved in one folder, ready for episode 2 with the same characters.

Works the same whether you type or talk by voice.

## What you need
- **Claude on your computer:** Claude Code or the Claude desktop app
- **Claude in Chrome:** so Claude can use Chrome to make the voices
- **An ElevenLabs account logged in to Chrome:** your existing plan. The skill never buys or tops up anything.
- **Python 3, FFmpeg, Playwright:** if missing, the skill asks and installs them

On Claude web or mobile you get the story, characters, script and drawing code only. Voices and video need Claude on a computer.

## Install and use
- **Claude Code:** copy this folder to `~/.claude/skills/aniautomation/`, then say "I want to make an animated cartoon".
- **Claude app:** add the skill from a zip of this folder in the skills settings, or attach `SKILL.md` in a chat and say "use this skill to make a cartoon".

## What the skill will never do
- Buy, top up, change plans, or turn on auto top-up
- Type passwords, card numbers or API keys
- Spend credits or install programs without asking
- Post or share the video anywhere: it hands you the file
- Copy other people's characters, logos or songs

## License
MIT. Use, change and share freely.
