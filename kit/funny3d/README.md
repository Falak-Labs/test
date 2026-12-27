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

Sound is a voice plus small synthesised effects (`sfx: [[captionIndex, kind]]`, kinds in `make.py`). No music, no AI pictures or video, no paid assets. Licences: `/mnt/project-files/growth/funny3d/LICENSES.md`.
