# Scary Shorts: how each video is made

Vertical 1080x1920 Shorts under 60 seconds: an original story, narrated, with drawn scenes, captions and
synthesised sound. Styles: psychological twists, creepy everyday life, ghosts and hauntings.

## Making one
1. `sh setup.sh` once per fresh workspace.
2. Read `log.md` and never repeat a premise, twist, setting or title listed there.
3. Make `stories/NNN-short-name/story.py`. Read the two newest stories first as examples of the format.
   It defines TITLE, DESCRIPTION, TAGS, VOICE, SPEED, RED, LINES, `frame(...)` and `sounds(...)`.
4. `python3 engine.py stories/NNN-short-name voice`, then `preview`, and look at the preview image.
   Fix anything that is wrong, unclear or clumsy, preview again, and only then `render`.
5. The result is `build/NNN-short-name/video.mp4`. It must be under 58 seconds and under 95 MB.

## Story
- 11 to 14 short spoken lines, 85 to 130 words, British English. First line is the hook, and a complete thought.
- One simple idea, escalating, with a last line that changes what came before. Plain words. No gore, no real people,
  no harm to children, no suicide or self-harm, no copyrighted characters, no retelling of someone else's story.
- Vary the narrator (VOICE: bm_george, bf_emma, bm_lewis, bf_isabella, bm_fable, bf_alice), the setting and the colours.

## Pictures
- Draw new scenes for every story. Reusing only a recoloured old scene makes the channel repetitive.
- Keep faces and key details between y=200 and y=1250. Captions sit at y=1290-1490; the app's buttons cover the bottom.
- Something should move in every scene: a slow zoom, rain, flicker, a light, a figure. Cut or change every 2 to 5 seconds.
- Cairo: call `c.new_path()` after text or `restore()` before starting an arc, or a stray line appears.
- People need natural proportions; look closely at eyes, hands and hair in the preview.
- `frame` returns a 1080x1920 RGB picture, or None for black. Cache drawn scenes; do not redraw them every frame.

## Log
Add one line per video to `log.md`: number, date, title, the twist in a few words.

## Who uploads what
Windsor.ai's trial plan allows one YouTube upload a day (resets at midnight Pacific), so since 24 December 2026:
- The 10:00 video is uploaded automatically, private until its time.
- The 17:00 and 20:00 videos are sent to the user, who uploads them. Log them as `user uploads`; never upload them.
- Seasonal stories only make sense on their day.
