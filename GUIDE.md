# Dont Blink Every Day: how each short is made

General English shorts channel (@dontblinkeveryday). Topics follow what goes viral, above all on TikTok.

## Rules from the owner
- Up to two shorts a day, in English, vertical 1080x1920. One of each kind below; skip one rather than post a weak one.
- Narration: the whispering woman (default voice in `engine/kit.py`).
- **Never any music**: no drones, melodies, risers or stings. Only sounds that happen in the story.
- Original stories and drawings only. No other people's clips, songs, characters, brands or real people.

## Two kinds of short
- **Story**: a whispered scary story, 25 to 60 seconds, 60 to 120 words.
- **Challenge**: something to join in with, almost wordless (one short whispered hook and one closing line), 15 to 40 seconds. Contests, races, last one standing, spot the difference, follow the cup, optical illusions, quizzes with a timer, funny mishaps with faces on things. Rules clear within 2 seconds, a result at the end, and simulations must be real runs, never faked. Example: `examples/last_ball_standing.py`.

Take only the *format* of a trend. Skip trends that need a song, dance, real person, brand or someone else's footage, and dangerous stunts.

## Quality bar
- A new idea, setting, colour world, set of drawings and kind of ending each day. Read `EPISODES.md` first and repeat none of them: YouTube does not pay for near-identical template videos.
- The first sentence is the hook, with no introduction. One clear twist at the end; if possible the last line leads back into the first, so it loops.
- For everyone, never cruel: no gore, no violence against children or animals, no sexual content, no suicide or self-harm.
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
Updated from the channel's own numbers once there are enough.
- No data yet. Starting point from a 2026 study of 176,367 TikToks (revid.ai): median views were highest for faceless comedy (327K) and challenges (182K); faceless videos beat people on camera; little speech helped; length barely mattered.
