# Dont Blink Every Day: how each short is made

General English shorts channel (@dontblinkeveryday). It starts with horror; other formats can follow.

## Rules from the owner
- One new short a day, in English, vertical 1080x1920.
- Narration: the whispering woman (default voice in `engine/kit.py`).
- **Never any music**: no drones, melodies, risers or stings. Only sounds that happen in the story.
- Original stories and drawings only. No other people's clips, songs, characters, brands or real people.

## Quality bar
- A new idea, setting, colour world, set of drawings and kind of ending each day. Read `EPISODES.md` first and repeat none of them: YouTube does not pay for near-identical template videos.
- 25 to 60 seconds, about 60 to 120 words. The first sentence is the hook, with no introduction. One clear twist at the end; if possible the last line leads back into the first, so it loops.
- Creepy, not cruel: no gore, no violence against children or animals, no sexual content, no suicide or self-harm.
- Something moves in every scene, and the scene changes at least every 8 seconds. Draw recognisable things.
- Captions sit at y 1310. Keep important things between y 200 and 1250 and out of the right edge.

## Steps
1. `bash engine/setup.sh`
2. Write `examples`-style `episode.py` in a work folder outside the repository. `examples/mini.py` is the smallest complete one; `examples/the_extra_stair_*.py` is the full first episode (staircase, hallway, phone, numbers).
3. `python3 episode.py audio`, then `sheet`, and look at `sheet.png` at full size. Fix anything unreadable, overlapping or unrecognisable. Then `render`.
4. Check the file: 1080x1920, sound and picture equally long, under 60 MB.
5. Put the video on the branch `upload`, which only ever holds the newest video, so the repository stays small. Give each file its own name (date-slug.mp4).
6. Add the episode to `EPISODES.md` on `main`.

## What works on this channel
Updated every Sunday from the channel's own numbers. The daily short follows this section, inside the rules above.
- No data yet. Until there is: strong first sentence, 25 to 45 seconds, an ending that loops into the beginning.
