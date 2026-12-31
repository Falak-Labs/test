# Funny 3D videos (Build-It English and Arabic)

The style Ahmad approved on Dec 27 2026: a deadpan "here is how to survive an embarrassing moment" told over 3D people.
Each topic is one file in `videos/` with an English and an Arabic version. `videos/wrong-wave.js`, `trip.js` and `pull-door.js` are the models.

## Set up (once per container)
    cd kit/funny3d && npm install
Characters and animations are read from `/mnt/project-files/growth/funny3d` (set `ASSETS` to override). Needs ffmpeg and the installed Chromium.

## One new video
1. **Script**, EN and AR, each 22 to 36 s after speed-up (about 65 to 80 English words, 55 to 65 Arabic). Shape: the moment, what most people do, "Don't", "three moves", the third move pulls in a whole crowd, a last line cut off on "because" / "لأن" that loops to the start. Arabic is Gulf-flavoured with tashkeel on hard words. Topic lists: `/mnt/project-files/growth/trends/2026-12-27-walk-backwards/` (22 to 25). Never copy the reference video's hero, walk, script or sign, and never reuse a topic already in `videos/`.
2. **Voice** (ElevenLabs): EN Timothy `lfBVYbXnblkOddWFfEIg` with `[deadpan]` in front, AR Mansour `5HAezIQAaoSgJypcI0NP`. Transcribe each mp3 and keep the word timings.
3. **`videos/<slug>.words.json`**: `{"en":[[word,start,end],...],"ar":[...]}`, words only, without the `[deadpan]` tag.
4. **`videos/<slug>.js`**:
   - `captions`: short chunks that match the voice word for word (the render stops if they do not). Colour with `{r:word}` (r y g o b). A colour tag must cover whole words, never part of one.
   - `shots`: `[captionIndex, name]`, a new shot every 1.5 to 2 s; end with `'loop'`.
   - `stage(api)`: one function per shot that places people (`put`) and the camera (`look`, or `face` for a close-up). Props are built from boxes in the file itself.
5. **Stills first**, and look at the sheet yourself:
       python3 make.py <slug> <en|ar> voice.mp3 --stills
   Fix every `FAIL` and anything cut off, hidden behind the captions, facing away when a face matters, or floating.
6. **Render**: the same command without `--stills` (about 1.5 minutes). The file lands in `$OUT` (default `/tmp/funny3d`).
7. **Check**: `python3 ../gate/gate.py --project build-it --lang <en|ar> <file.mp4>` must pass. Look at one frame per second too.
8. Save finals to `/mnt/project-files/growth/funny3d/out/<date>/`, post with the AI label on, and commit the new `videos/` files by pull request.

## Shorts as one list of lines (`videos/_short.js`, Dec 28)
`short({en, ar, stage})` takes one list of lines per language (`[text, {shot, sfx, say}]`) and makes the captions (long ones are
cut), shots, lips and `text` for the voice from it, so nothing is counted by hand. Model: `videos/bus-goodbye.js`. In a long
story the shot `laugh <who>` shows someone laughing out loud.

## Talking, faces and moves (Ahmad liked the sample, Dec 27 2026)
- **Lips:** when a line is something a person on screen says (a quoted line, "ask: why are you late"), call `api.speak(actor, fromCaption, toCaption)` in `stage` (end index not included). English and Arabic. Use it for every quoted line; write scripts with two or three of them, and give each a shot where that face is large. The narrator's voice moves the lips.
- **Faces:** `happy side shock flat smug duck angry worried`. Blinking is automatic.
- **Moves:** besides the old clips: `gestic_talk_excited_01`, `gestic_talk_nervous_01`, `gestic_talk_neutral_02`, `gestic_talk_relaxed_01`, `idle_angry_01`, `gestic_listen_angry_01`, `gestic_listen_nervous_01`. Change clip and face with the mood of each shot; the listener reacts too.
- `videos/car.js` predates this: it has no `speak` lines, so do not copy it for these.
- Long stories (`_story.js`) get the new faces and blinking, not lips.

## Skits (Ahmad, Dec 30 2026: funnier, with characters who talk)
People on screen talk to each other, each with their own voice, no narrator. `videos/_skit.js` (lines: who, text, shot,
pause, reaction shot), `videos/tip-screen.js` and `videos/bill-fight.js` are the examples. Voice one take per line
(`python3 skit.py <slug> <lang> --list`), then `python3 skit.py <slug> <lang> take1.mp3 take2.mp3 ...` writes the word
timings and the voice file for `make.py`. Each language may tell its own joke, in its own video file.

## Things people hold (red team, Dec 30: a plain blue slab behind an ear and cups beside wrists read as a broken render)
A thing a person holds is in the hand and looks like itself. Never put a bare box at `handOf()`. Use `hold.js`
(already on `api`), and call these AFTER `put()` in the same shot:
- `api.phone('call'|'video'|'chat', rimColour)` and `api.cup()` make the things (hidden until held).
- `api.ear(actor, phone, 'L'|'R')` phone at the ear. `api.view(actor, phone, 'R', {x, y, z, to, show})` held in front
  (`show:true` holds it up, screen to the camera). `api.tap(actor, phone)` the other finger presses it.
- `api.twoCups(actor, cupR, cupL)` a coffee in each hand. `api.offer(actor, 'R', cup, {x, y, z})` one cup held out.
Look at the 0.5 s still and every shot with a thing in it: if it floats or covers a caption, fix it before the gate.

## Headline (off by default)
Put `headline: 'Waved at a stranger'` in a language block (`en:` and `ar:` each have their own): one short line pinned at the top for the whole video. It makes the video a short one (`make.py` accepts 12 to 20 s; gate with `--min 12 --max 20`). Keep it to about 30 letters so it stays large, and look at the stills: no face may sit behind it.

## The evening look (Ahmad, Dec 28 2026: "I like the new style, apply it on the new videos")
- Automatic: outdoor sets (`park`, `harbour`) get the warm evening sky, towers with lit windows, glowing lamps; the `mall` and `room` sets get warm indoor lamps, glossy floors and a darker, deeper background.
- Cars and other shiny props: `api.paint(0xcolour)` for the body, `api.rbox(w,h,d)` for rounded parts (see the sample `growth/funny3d/samples/code/kefa.js`).
- Motion blur is on shots named `jump`, `runaway`, `chauffeur`; name other fast shots in `fast: [...]` in the language block.
- A short now renders in about 4 minutes (was 1.3): render in the background if the tool call would time out.
- `long-` videos skip glow, blur and extra smoothing on their own.

Sound is a voice plus small synthesised effects (`sfx: [[captionIndex, kind]]`, kinds in `make.py`). No music, no AI pictures or video, no paid assets. Licences: `/mnt/project-files/growth/funny3d/LICENSES.md`.

## One long story (about 5 minutes, one a day for each channel)
Ahmad's ask of Dec 27 2026. Slots (growth lead): English 5 PM PT (send by 4 PM), Arabic 8 PM PT (send by 7 PM), with title and caption.
`videos/long-waiter.js` is the model. A new story is only words: `videos/long-<name>.js` calls `story([...])` from `videos/_story.js`
with one beat per line `[english, arabic, shot, place?]` (the shot words are listed at the top of `_story.js`; places are `room` and `out`).
Mouths move when the shot ends with `say=<who>`: `"close B smug say=B"`. `say=B:1` starts at the second ` / ` part, so a narrator's "He says," stays silent.
Mark every quoted line (at least 10 in a story), in a shot where that face is large.
Aim for about 950 English words and 650 Arabic words (about 5 minutes). Arabic carries tashkeel. Draw everything; no AI pictures or video.

1. Write the voice texts: `node -e "import('./videos/long-<name>.js').then(m=>require('fs').writeFileSync('videos/long-<name>.text.json',JSON.stringify(m.default.text,null,1)))"`
2. Record each part (same voices, one take each; the English parts start with `[deadpan] `). A part is at most 1300 characters.
3. Time the words: `OUT=/tmp/f5 python3 align.py long-<name> en part1.mp3 part2.mp3 ...` (and `ar`). No transcription needed. It writes the joined voice wav.
4. Check one still per shot first: `OUT=/tmp/f5 python3 make.py long-<name> en /tmp/f5/long-<name>-en-voice.wav --stills`, look at the sheet, fix framing.
5. Render without `--stills` (run it in the background: it takes well over 10 minutes), then
   `python3 ../gate/gate.py --project build-it --lang en --min 240 --max 360 <file>.mp4`.
The file must stay under 95 MB (it goes through GitHub); `run.js` caps the bitrate for `long-` videos.
