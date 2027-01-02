# Dont Blink Every Day: how each short is made

General English shorts channel (@dontblinkeveryday). Topics follow what goes viral, above all on TikTok.

## Rules from the owner
- Up to two shorts a day, in English, vertical 1080x1920. One of each kind below; skip one rather than post a weak one.
- Narration: a **different voice in every video**. Pick from `VOICES` in `engine/kit.py` the one that suits the story or game, and not one used in the last 4 videos (see `EPISODES.md`). Repeat a voice only when it clearly fits better, for example a series or a returning character. Dialogue may use two voices: give a line its own voice as fifth value.
- **Never any music**: no drones, melodies, risers or stings. Only sounds that happen in the story.
- Original stories and drawings only. No other people's clips, songs, characters, brands or real people.

## Three kinds of short
- **Story**: a scary story told by a narrator, 25 to 60 seconds, 60 to 120 words.
- **You wake up** (the owner's favourite, very viral on TikTok in December 2026; the usual kind for the Story slot): the viewer wakes up in a real, strange place. 60 to 85 seconds, 15 to 22 shots of 2 to 4 seconds, second person, present tense, short sentences. Order: the split-flap board stops on the place in the first 4 seconds, a normal morning with one odd detail after another, a rule or danger that raises the stakes, "But ..." with a darker second fact, a question to the viewer, "Close your eyes. Next time, you wake up somewhere else." **Every fact must be true and found in at least 2 good sources**; list them in the commit message. Choose strange towns, islands, climates, laws of nature, buildings, jobs. Not wars, genocide, living victims, religion, politics or making fun of a people. Our own cast (square heads, thick outlines), board and wording; other channels use a globe with a knife, we never do. Example and drawing kit: `examples/you_wake_up_whittier.py`.
- **Challenge**: something to join in with, almost wordless (one short spoken hook and one closing line), 15 to 40 seconds. Contests, races, last one standing, spot the difference, follow the cup, optical illusions, quizzes with a timer, funny mishaps with faces on things. Rules clear within 2 seconds, a result at the end, and simulations must be real runs, never faked. Example: `examples/last_ball_standing.py`. Challenge in the 3D look: `examples/dont_blink3d.js` with `examples/dont_blink_audio.py` (faces on things, countdown, answer ring, before/after wipe).

Take only the *format* of a trend. Skip trends that need a song, dance, real person, brand or someone else's footage, and dangerous stunts.

## Style: always the 3D look
The owner chose this look on 2026-12-30 for **every** video: painted textures, real light and shadow, blurred backgrounds, camera moves, thick ink lines, detailed cast.
- `engine3d/web/engine.js`: world helpers (`mk`, `box`, `card`, `spot`, `pt`, `room`, `door`, `mountains`, `snowP`), camera (`glide`), life (`blink`, `bob`), captions, grain, vignette, `film(scenes)`. `engine3d/web/paint.js`: textures (`TEX`) and `person({who,mood,look,lid,arm})` with moods calm, smug, shock, fear, angry. Add new people to `CAST` with their own clothes and headgear.
- `examples/whittier3d.js` is the full model episode (20 scenes). Copy its structure, never its places. `examples/coober_pedy3d.js` (sound: `you_wake_up_coober_pedy_audio.py`) shows caves, desert, a cutaway hill, holes in the ground, and `tail()`, which lengthens a body so the lower edge of a card never shows. `examples/green_bank3d.js` (sound: `you_wake_up_green_bank_audio.py`) shows a green valley with trees and houses, a giant dish (`gbt`), a structure that falls apart, `phone()` with a drawable screen, and `front()`, which lets an object stand in front of a card. `examples/first_bath3d.js` (sound: `first_bath_audio.py`) shows glass jars and pipes, flowing liquid with a real flow simulation, and a wall that turns round. A challenge is built the same way: run the game or simulation in plain code, then move 3D objects with it.
- `engine/kit.py` now only gives voices, sounds and timing: an audio script like `examples/you_wake_up_whittier.py audio` writes `t.json` and `mix.wav`.
- `python3 engine3d/render.py episode.js sheet` shows one frame per scene (about 20 s). `... render out.mp4` makes the video at about 4 frames a second; it is resumable, so run it with a 9 minute limit and start it again until it says it is done. After changing a scene, delete its pieces in `parts/`.
- Traps: at distance d the picture is only about 0.5 x d wide, so keep cameras back; faces end above the captions (y 1450); card bottoms stay out of the picture; keep rooms bright enough for a phone.

## Titles and descriptions
Never write that a video was made with AI or with the help of AI: the owner does not want it in titles, descriptions or captions. Never claim the opposite either (hand-drawn, filmed, real footage). If a video ever looks like real footage of a real person, place or event, do not publish it.

## Look at TikTok first, every time
Before writing anything, look at how similar videos look on TikTok right now: open `https://www.tiktok.com/tag/<topic>` for 2 or 3 fitting topics in a browser, wait about 6 seconds and take screenshots of the grid, scrolled once or twice. The grid works without an account. Single video pages ask for a login or a birth date: enter nothing there and go back to the grid. Note for yourself: which pictures catch the eye, framing, colours, text on screen, characters, how titles are worded, what several creators are doing at once. For pace, length and endings, add what current articles say about the format. Then make something that feels at home beside them **and is our own**: never copy a video's story, characters, drawings, wording or sound.

## Quality bar
- A new idea, setting, colour world, set of drawings and kind of ending each day. Read `EPISODES.md` first and repeat none of them: YouTube does not pay for near-identical template videos.
- The first sentence is the hook, with no introduction. One clear twist at the end; if possible the last line leads back into the first, so it loops.
- For everyone, never cruel: no gore, no violence against children or animals, no sexual content, no suicide or self-harm.
- Something moves in every scene, and the scene changes at least every 8 seconds. Draw recognisable things.
- Captions sit at y 1310. Keep important things between y 200 and 1250 and out of the right edge.

## Steps
The commands in "Style" replace the flat `sheet` and `render` commands named below.
1. `bash engine/setup.sh`
2. Write `examples`-style `episode.py` in a work folder outside the repository. `examples/mini.py` is the smallest complete one; `examples/the_extra_stair_*.py` is the full first episode (staircase, hallway, phone, numbers).
3. `python3 episode.py audio`, then `sheet`, and look at `sheet.png` at full size. Fix anything unreadable, overlapping or unrecognisable. Then `render`.
4. Check the file: 1080x1920, sound and picture equally long, under 60 MB.
5. Put the video on the branch `upload`, which only ever holds the newest video, so the repository stays small. Give each file its own name (date-slug.mp4).
6. Add the episode to `EPISODES.md` on `main`.

## What works on this channel
Updated from the channel's own numbers once there are enough.
- No data yet. Starting point from a 2026 study of 176,367 TikToks (revid.ai): median views were highest for faceless comedy (327K) and challenges (182K); faceless videos beat people on camera; little speech helped; length barely mattered.
