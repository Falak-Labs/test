# Yallah Say, new style (v2)

Started 29 Nov 2026, when Alex asked for a new look, new people and a new way to teach. The old style (`yallah/make.py`,
`yallah/kit/`) keeps posting until he approves a v2 sample.

## What a v2 Short is

- **Cast**: a local host who speaks the dialect only (Morocco: Yasmine, voice Loubna; Palestine: Nour, voice Sara) and
  **Emma**, an English-speaking friend who says all the English (voice Jessica). Real places (first: a café).
- **Look**: 3D animated-film people and places from the free art lab (`yallah/art/`, FLUX.2 klein on the runner),
  cut out as sprites with three mouths and a blink; a cream caption card with word-by-word highlight; a board for the
  hard word and the quiz; an end card with the follow line. 1080x1920, 30 fps, 1:20 to 1:30.
- **Teaching** (`kind: situation`): a real English line first ("did you understand it?"), a hook with a number, three
  phrases (meaning in dialect, Emma says it, **your turn** in silence, Emma again), the hard word (not this, slowly
  in parts, your turn, the whole word, well done, in a sentence with its meaning), the first line again at full
  speed, a quiz, follow.

## Files

| what | where |
|---|---|
| a lesson | `yallah/v2/lessons/<id>.json` |
| cast, places, lines every lesson uses, labels | `yallah/v2/common.json` |
| script of one Short (beats) | `gen.py <id> <ma\|pa> <page_dir>`; voice scripts `gen.py --lines <id>` |
| sound track and timeline | `build.py <page_dir> <out_dir>` (slow word: `slow.py`) |
| the page that draws it | `page/index.html`, `page/main.js`, `page/fonts/` |
| page folder for one Short | `mkpage.py <page_dir>` |
| stills / video of a page | `shoot.py` |
| one Short, start to finish, with checks | `make.py <id> <ma\|pa> <out_dir>` |
| sprites | `art/<name>/{base,talk1,talk2,blink}.png` (made by `cutout.py` from `art/src/<name>.png` and the lab's edits) |
| places | `art/bg/<place>_<ma\|pa>.jpg` (1080x1920) |

## A new lesson, step by step

1. Write `lessons/<id>.json` (copy `s001.json`).
2. `python3 yallah/v2/gen.py --lines <id>` writes `darija/lines/v2ma<id>.txt`, `v2pa<id>.txt`, `v2en<id>.txt` (and adds
   new shared lines to `v2macommon.txt` / `v2pacommon.txt`). Commit and push.
3. Record with the voice workflow only (`darija-voice.yml`, one run at a time), episodes `v2en<id>,v2ma<id>,v2pa<id>`
   (plus `v2macommon,v2pacommon` when a shared line is new). The workflow picks `darija/voices_v2en.json`,
   `voices_v2ma.json`, `voices_v2pa.json` from the episode name. Only changed lines are recorded again.
4. Listen to every take (speech-to-text) before using it.
5. `python3 yallah/v2/make.py <id> ma out/ma` and `... pa out/pa`, or the workflow **Yallah Say v2 production**
   (`yallah-v2.yml`, inputs `lessons`, `dialects`, `dest=lab|media`). A Short over 1:29.5 keeps one quiz question.
6. Look at `sheet.jpg`, then publish with `dest=media`.

## A new person or place

Add items to a job in `yallah/art/jobs/`, run **Yallah Say art lab**. People: 768x1024 on a plain light grey
background; then three edits with the base as `ref` ("change only her mouth…" slightly open, wide open; "change only her
eyes…" closed) and `cutout.py`. Places: 768x1344, "no people, no text, no signs". Each group saves to the `yallah-lab`
branch under `art/<job>/` as soon as it is done.
