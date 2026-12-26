# Build-It "decoded" cartoon videos (Ahmad's choice, Dec 19 2026)

Ahmad sent a TikTok of @theworlddcd (The World Decoded) and wrote "For build it and kef… Lets try this style more fun".
After the bubble wrap pilot: "Yes I like it , everyday day we gonna have 3 short more then 1 min like those and one long
5 mins you figure it out. Have a team that's gives ideas of new topics".

## CURRENT RULES (growth lead, Dec 23 2026): they replace the lengths, the script shape and the ending written above

The live rules are in /mnt/project-files/growth/playbook/build-it.md (read it first; it is updated from the real numbers).
What YouTube Studio showed on Dec 23: the question in the first second keeps 74-78% of viewers (best ever here), but they
watch only 20-29 s of a 48 s video, and they swipe away from the static FOLLOW card.
- Length is set by the word count, never by the voice pace. Measured on 26 builds at the engine's pace 1.12: Timothy
  speaks 3.3 English words a second, Mansour 2.3 Arabic words. "Why is ___? #N" 30-36 s (EN 100-115 words, AR 70-80),
  "What if ___? #N" 40-48 s (EN 135-155, AR 93-108). Count the words before voicing. (Until Dec 25 this line said
  85-100 and 110-130 English words, which gives 26-30 s and 33-39 s.)
- Shape of a "Why": question (0-3 s), wrong guess crossed out, real reason by second 12, one crazy NUMBER, payoff that leads
  back to the question so the video loops. No sentence that only repeats the picture; a new picture or motion every 2.5 s.
- ENDING: no spoken follow sentence and no follow scene. In the build file write
  `AUTO_FOLLOW = True` and `NEXT = {'en': 'PART 11 NEXT', 'ar': 'الجزء 11 بكرا'}`; the engine slides a FOLLOW banner over the
  last 3 s of the last (still moving) scene and ends 0.5 s after the last word. `follow_card` stays only for old builds.
- "Hidden feature #N" (from Dec 24, a test until Jan 4): #1 and #2 were 20-28 s (EN 68-88 words, AR 48-62). From #3 (made Dec 26)
  it is the 15-SECOND video: 13-17 s (EN 43-55 words, AR 30-38), the reveal in the last 4 seconds, the last picture leads back to
  the first. Why: viewers watched 12-13 s of #1 on YouTube whatever its length (22 s and 26 s), so half of it was not watched.
  The gate allows 13-30 s for `--kind fact`. Shape and topics in the playbook.
- The big label above the captions: `slabel(t, txt, k, col)` (pinned to the finished picture, inside the phone safe area).
  Never a `label()` above y 680. Every render ends with "SAFE AREA: ok" or "SAFE AREA: FAIL" (the label check, see the
  header of decoded.py); the result is written into the mp4 (comment "labels=OK") and the gate reads it there.
- Before queueing: `python3 -I kit/gate/gate.py <mp4> --project build-it --lang en|ar --kind why|whatif|fact --title "<title>"`
  (same file as /mnt/project-files/growth/tools/gate.py). Look at the `<mp4>.gate.jpg` it writes. Never queue a FAIL.

## Every day, per language (EN @congratsengineer, AR @kef.tenbeni)
- 3 Shorts a day; their lengths and series are in CURRENT RULES above and in the playbook (the old "more than 60 s,
  65-80 s" line is dead since Dec 23). One topic each from TOPICS.md.
- 1 long of about 5 min: `long.py` joins 4-5 stories (made with `--story`) with an intro card, numbered chapter cards
  and a follow card. At least 2 stories in each long are NEW (made for the long); the rest may be earlier decoded
  Shorts. Never the same set or order twice (YouTube's inauthentic-content rule). Log it in routines/LONGS.md.

## Making one story
1. Pick the top `todo` row of TOPICS.md, check the fact on the web (mark doubtful ones "legend says").
2. Script: hook in the first sentence (the surprise), then the story, then 3-5 making steps, then a twist fact, then the
   follow line ("Follow to see how everyday things are made." / "تابعنا عشان تعرف كيف تنصنع الأشياء اللي حولك.").
   Word counts: CURRENT RULES above (the old "170-200 words" is dead). AR: Mansour's white Saudi dialect with easy words,
   no fusha.
3. Voice: ElevenLabs MCP creative_generate_speech, eleven_v4, generations_count 1, never a retry. These two are the ONLY
   live Build-It voices (voices.yml, with "Miles", belongs to the old series engine and is not used). EN Timothy
   lfBVYbXnblkOddWFfEIg, AR Mansour 5HAezIQAaoSgJypcI0NP. creative_get_flow_run_status gives media[0].words: save them
   as builds/<slug>/<slug>-<lang>.words.json ([[text, start, end], ...]). Download the mp3 from fallback_download_url
   (storage.googleapis.com is reachable) to builds/<slug>/<slug>-<lang>.mp3. About 400 credits a language.
   Pace: decoded.py plays the voice 1.12x faster (ffmpeg atempo, pitch kept) and scales the word times to match
   (Ahmad, Dec 20: "make it speak a lil faster"). Keep the saved mp3 and words at the recorded pace. 1.12 is the floor:
   the engine ignores a slower VOICE_SPEED. A video that is too short gets more words and a new voice take.
   Length after the speed-up: CURRENT RULES above (the old "40-55 s" target is dead).
4. Copy builds/bubblewrap/bubblewrap.py to builds/<slug>/<slug>.py and draw NEW scenes for the new object: one scene
   per sentence group (ANCHORS = first word of each scene, both languages), EVENTS for the moments a sound or stamp
   must land on, LABELS for the chunky words, MERGE for Arabic numbers said as words. Reuse the engine helpers
   (T.ell/rr/poly/thick/text, person, hand, burst, stamp, label, follow_card) and keep the cozy workshop.
5. Check stills first (`python3 decoded.py builds/<slug>/<slug>.py en 1 10 20 30 ...` -> /home/user/draw/*.png):
   captions readable, nothing important right of x 760 below y 860 on screen, the object fills the frame, Arabic joined.
   The run ends with the label check of those frames ("SAFE AREA: ok" or the labels that leave the phone safe area).
6. Render: `python3 decoded.py builds/<slug>/<slug>.py en` and `... ar` (~1 min each on 4 cores, about -14 LUFS).
   For a long: add `--story` (drops the follow ending), then
   `python3 long.py en "<title>" /home/user/draw/<long>.mp4 a-en-story.mp4 "<name>" b-en-story.mp4 "<name>" ...`.

## Notes
- Engine: decoded.py (2x supersampled PIL frames, 4 processes, ffmpeg). It needs kit/drawn/safe.py and kit/fonts.
- The bed is synthesized (key changes per build); pops, thuds, dings and hums come from the build's sfx().
- Dec 19 midday run (216-218 + 3 long stories): the ElevenLabs MCP returned word times (media[0].words) for the ARABIC
  voices only; the English ones came back without words. `python3 align.py <mp3> <script.txt> <out.words.json>` makes the
  words file from the mp3 and the exact script (pauses matched to punctuation; checked on the bubblewrap pilot: mean error
  0.09 s, sentence starts within ~0.15 s). It is fine to use it for both languages.
- The elevenlabsusercontent.com download_url is blocked by the proxy; fallback_download_url (storage.googleapis.com) works.
- ANCHORS may be word indexes (ints): a first word like "He"/"The" that also appears inside the scene before would match
  too early (each anchor is searched after the previous one, startswith). props.py holds shared props (belt, machine,
  press, blade, gear, arrow, house, money, calendar, lightbulb...). PIL alpha fills draw OPAQUE here (the frame is RGBA and
  is flattened without blending): never use alpha 0 to "hide" a fill, draw an outline instead.
- Render time on 4 cores: ~80 s per 65 s video when nothing else runs.
