# Night of Nov 9-10 2026 — working notes (read this first after any context reset)

## Where things stand (update the table at the bottom as episodes finish)
- Season 1 (Ep 1-5) is LIVE in English (15/15 posts) and Arabic (15 posts sent 08:50-09:10 UTC Nov 10; confirm with
  the status table in the repo: `state/status.md`).
- The user (asleep since ~00:40 PT) wants Episodes 6-20 (15 new, EN + Saudi) built tonight in the NEW format, stored
  for his review, NOT posted. New episodes therefore have NO file in `posts/` (post texts go to `drafts/`).
- He asked for "30 agents". 15 script agents were launched, then stopped by his interrupt at 00:39 PT. The harness
  says: only start new agents if he explicitly asks again. He was told to reply "go". Until he does: work inline.
  If he says go: one agent per remaining episode, brief = `series/AGENT_BRIEF_SCRIPTS.md` then
  `series/AGENT_BRIEF_ANIMATION.md` (model fable).
- Working alone is fast in wall-clock time (castle: ~15 min); the limit is context. Keep outputs small.

## Recipe for one episode (KIT = kit name), all from /home/claude/kit
1. Script `series/KIT_lines.txt` (14 lines). Several were already polished by the stopped agents and have a recorded
   voice `series/voice/KIT.{json,wav}`: check `diff` between the json texts and the lines file; re-record only if they
   differ: `python3 -I tools/make_vo.py series/KIT_lines.txt series/voice/KIT --tts-home /home/claude/tts --verify`
   (accept only number-format / homophone diffs; target 61.5-66.5 s). Then ALWAYS
   `python3 -I tools/align_words.py series/voice/KIT` and print the word times.
2. Saudi script `series/KIT_lines_ar_sa.txt`: same 14 beats, simple everyday Saudi (الحين، لين، كذا، عشان، مرة، محد،
   موية), no digits, no Latin letters. Line 1 "لو …، مبروك، كذا سويت لك …", line 10 "بس قبل لا …، تابعني، لأن الجاي
   بنبني …", line 13 "ومبروك، كذا سويت لك … بيدك".
3. Scene `episodes/KIT.py` on `episodes/v2_base.py` (pattern: `episodes/castle.py` = one world + several cameras;
   `episodes/rocket.py` = several worlds). Class data: BUILD_NO, FIRST_SET, TITLE, EMPH, KEYS["ar_sa"], TEXT (follow,
   stat, L) in en + ar_sa. `_tracks`: `self.anchors({...})`, `self.cut(t, set, ±1)`, cameras, `self.spans` (4 pairs),
   `self.shakes`. `draw_<set>`, `ui_<set>` (self.label / chip / badge / red / span), `sfx_events`.
4. Check: `tools/slot.sh python3 -I tools/v2_check.py KIT` (one frame per beat), then chosen times
   (`KIT 3.2,7.5 scale=0.34 cols=6 out=out/KIT_a`), read the sheet PNG, fix. Then
   `KIT lang=ar_sa nostills=1` (must say "anchors: all found"), `KIT sweep=0.5`, `KIT lang=ar_sa sweep=1.5`.
5. Copy the files to `/home/claude/test/kit/...`, add `- {slug: epNN-KIT, kit: KIT, look: 2}` to
   `/home/claude/test/episodes.yml`, commit, push, then
   `gh api -X POST repos/Falak-Labs/test/actions/workflows/produce.yml/dispatches -f ref=main -f "inputs[only]=epNN-KIT" -f "inputs[langs]=en,ar"`.
   The run writes `media/epNN-KIT-{en,ar}.mp4`, `review/epNN-KIT/{report.json,qa_en.png,qa_ar.png}` and the Saudi voice
   into `kit/series/voice/`. Read report.json (length 61-70.5 EN / 60.5-80 AR, -14 LUFS, peak <= -0.9, Saudi lines
   flagged by Whisper) and look at the QA sheets.
6. Post texts to `/home/claude/test/drafts/epNN-KIT.yml` (same format as posts/*.yml) — NOT in posts/.

## Framing rules learned tonight
- Portrait frame: zoom in. Ground line at screen y ~1230 means camera y = -270 / zoom. Close shots zoom 1.4-2.0,
  wide beauty shots 0.8-1.05. Captions live at y 1240-1420: nothing important there; cutaways under the ground only
  when the camera is aimed at them (hide them in wide shots).
- Crew (self.crew) must be inside the frame of the current camera; move them per beat.
- Labels need at least ~0.8 s on screen; keep them inside x 40..1040.
- First frame must already show the subject (start the first action at t = 0.1).
- Night overlay at most ~0.26 alpha. Stat cards at y 440: keep the hero below them in the stat shot.
- Arabic: one Saudi word per anchor via KEYS, must appear in that line; no digits in Arabic labels.

## CI / repo
- Repo /home/claude/test = github.com/Falak-Labs/test. `gh api` REST only. Workflows: produce.yml (videos),
  post.yml (schedules what is in posts/), tools.yml (`inputs[cmd]=status|diag|move_up`), status.yml.
- Pages limit 1 GB: new videos ~21 MB each (crf 24, preset medium). Migrate media to release assets later.
- Buffer API: free plan 600 requests/day, 3,000/30 days per account; schema cached in state/buffer-schema.json.

## Episode table (EN voice s = recorded length; A = Saudi script; scene; CI)
| # | kit | EN voice | Saudi script | scene | CI render |
|---|---|---|---|---|---|
| 6 | rocket | 65.6 final | done | done | EN ok (68.7 s, 20.7 MB); Saudi voice made on CI (66.4 s); AR render re-dispatched 09:51 UTC |
| 7 | castle | 66.2 final | done | done | dispatched 09:17 UTC |
| 8 | claw | 65.8 final, aligned | done | done (episodes/claw.py: arcade, 4 cameras; EN mix 0 errors) | dispatched 09:51 UTC en+ar |
| 9 | submarine | 64.9 final (lines 2,3,7 reworded), aligned | done | done | dispatched 10:13 UTC |
| 10 | toilet | 64.9 final, aligned | done | done | dispatched ~10:55 UTC |
| 11 | airplane | 66.9 final (lines 4, 9 trimmed), aligned | done | done | done; Saudi line 13 re-recorded (fix run 11:51 UTC) |
| 12 | fireworks | 64.4 final, aligned | done | done | EN done; AR re-run 11:45 UTC after the limiter fix (was peak -0.7) |
| 13 | vault | 62.3 aligned | done | done | dispatched 11:24 UTC |
| 14 | aircon | 60.5 recorded tonight (quotes removed from line 14), aligned | done | done | dispatched 11:44 UTC |
| 15 | station | 65.9 re-recorded (line 5 reworded), aligned | done | done | dispatched 12:07 UTC |
| 16 | bridge | 65.7 final, aligned | done | done | EN ok 68.8 s; AR ok 65.5 s; AR re-rendered 13:43 UTC (number fix: "من 1937"); Saudi line 14 weak (34%) -> fix run to do |
| 17 | vending | 66.2 re-recorded, aligned | done | done | EN ok 69.4 s; AR ok 70.5 s; voice ok |
| 18 | metro | 66.5 final (quotes removed line 11), aligned | done | done | EN ok 69.6 s; AR ok 66.8 s; AR re-rendered 13:43 UTC (number fix: "لندن، 1863") |
| 19 | dam | 66.9 re-recorded (line 3 trimmed, closer says "a hydroelectric dam"), aligned | done | done | EN ok 70.0 s; AR ok 65.7 s; voice ok |
| 20 | racecar | 65.9 final, aligned | done | done (episodes/racecar.py) | dispatched 13:43 UTC en+ar |

## Notes added 09:55 UTC
- All 30 Season-1 posts are sent (state/status.md shows 30 "sent").
- claw.py is the newest pattern for an INDOOR one-world episode (cutaway of a machine, flights of small objects,
  Track-driven claw). Robust-timing trick for Arabic word order: T["kid0"] = min(two anchors) etc.
- v2_base.label now keeps every label at least 0.85 s.
- Local mix check before pushing: `python3 make.py episodes/KIT.py series/voice/KIT out/KIT audio` then
  `python3 -I tools/verify_mix.py series/voice/KIT out/KIT` (must be 0 errors apart from number formats).
- Front framing for a tall narrow hero: z about 1.2, crew xs (262,300,338), badge at x=975,y=470.

## Notes added ~10:55 UTC
- CI Saudi voice check was cutting Whisper transcripts short (sherpa token limit): fixed by padding 3 s of silence and
  comparing letters (threshold 30%); rate limit now 14.5 letters/s. New workflow input `fix` re-records chosen Saudi
  lines: `-f "inputs[only]=epNN-kit" -f "inputs[langs]=ar" -f "inputs[force]=true" -f "inputs[fix]=6,11"`.
- Local check of a CI-made Saudi voice (after git pull): `python3 -I tools/check_ar_voice.py /home/claude/test/kit/series/voice/KIT_ar_sa`
  (rocket: no weak lines; castle: line 6 weak -> fix run dispatched 10:19 UTC for lines 6,11).
- White things behind the captions: draw a dark plate in ui_<set> (see toilet.py ui_tank).
- English key matching is startswith: "SEA" also matches "SEAL", "S" matches "SO". Use another word or self.w(..., nth=1).

## Notes added 12:08 UTC
- Ep 13-15 built inline (vault, aircon, station); each ~25 min. Remaining: 16 bridge, 17 vending, 18 metro, 19 dam, 20 racecar.
- Mastering now ends with `aresample,alimiter=limit=0.776` (brick wall at -2.2 dBFS): fireworks AR had failed the gate
  at -0.7 dBFS after AAC. Any video that fails with "peak" only needs a re-dispatch.
- Bottom of the frame belongs to the platform UI: in machine close-ups keep the subject in the upper-middle, captions
  under it, nothing important below (aircon.py "unit" view hides couch and crew).
- One world + whip cuts between cameras of the SAME set works (vault.py, station.py "inside"): cut(t, same_name, dir)
  with a camera key of duration 0 at the cut.
- aircon.py has reusable bits: Line (walk a polyline by distance), pipe(), fan(), wisps() (moving air), a room
  temperature pill (thermo) that follows a Track.
- Still to do after the last episode: read report.json + qa sheets for 8-20, check_ar_voice for each Saudi voice
  (done: rocket, castle, claw, submarine, toilet, fireworks OK; airplane line 13 re-recorded), drafts/epNN-*.yml post
  texts, update the project handoff doc, morning report to the user (agents were stopped; Buffer keys to rotate).

## Notes added 14:05 UTC (all 15 scenes written)
- ALL FIFTEEN (6-20) are written, checked and dispatched. Reports read for 6-19: every EN and AR file ok (length, -14 LUFS,
  peak <= -1.1). Mix diffs are number formats / near-homophones only.
- BUG FOUND AND FIXED in bik/arabic.py: a label that mixes Arabic with a multi-digit number was shaped as one right-to-left
  run, so the digits came out reversed ("1937" drawn as "7391"). shape() now lays the label out run by run (numbers and Latin
  words left to right). Only bridge ("من 1937") and metro ("لندن، 1863") had such labels: both AR videos re-rendered with
  force (run 13:43 UTC). Episodes 1-5 (posted) had none. Racecar uses "320 كم/س", "20 شخص", "12 طن", "N زر": fine now.
- Saudi voices measured with tools/check_ar_voice.py: all fine except station line 6 (fix run dispatched 13:57 UTC) and
  bridge line 14 (the year; 34%: fix=14 to dispatch after the forced bridge run ends).
- Draft post texts for 6-20 are in the repo: drafts/epNN-kit.yml (dates 2026-11-11 .. 11-25 proposed: Season 1 all went out Nov 9-10, so no gap). Buffer free plan queues at most 10
  posts per channel: move 6-15 first, 16-20 once some have gone out. To schedule after his
  approval: git mv drafts/epNN-kit.yml posts/ and push (the post workflow reads posts/ only).
- racecar.py reusable bits: car() with parts as 0..1 parameters (wings, halo, nose crumple, paint wipe, stickers, x-ray);
  world that scrolls past a fixed car (self.speed Track -> self.dist_at(t), tiles drawn modulo a period, long periods so the
  kerb does not strobe at 30 fps); hstreaks(); stopwatch(); foil() card; pit crew that runs in (crew_x); custom sounds rev(),
  screech(), gun_snd(), crunch().
- Light subject on a dark, calm background: the first racecar pass had a dark car in front of bright boards and was unreadable.

## Notes added 15:00 UTC (delivery)
- Episode 20 final: EN 69.0 s, AR 68.8 s. The Saudi line 14 was reworded to name the Gulf podium drink (rose water,
  checked: Bahrain, Abu Dhabi and Saudi races use a non-alcoholic sparkling rose-water drink) and re-recorded (fix=14).
- Re-recorded this morning: station line 6 (now 16%), bridge line 14 (the year is heard right now).
- PAGES: deployments timed out once the published repo passed about 900 MB, so new videos were not public. Fixed by
  `_config.yml` (exclude everything but media/) and removing `.nojekyll`; first good deployment 14:59 UTC. Every push
  cancels the deployment in progress: push once, then wait for a successful "pages build and deployment" run.
- Review page for the user: https://claude.ai/artifact/CNbhyzqS3HDGTBVVneyLQG (generator kept only in the session:
  it embeds one thumbnail per build and links to falak-labs.github.io/test/media/<slug>-en.mp4 / -ar.mp4).
- Waiting for his approval. Nothing is in posts/ for 6-20.

## Posting day, Nov 10 (the user approved all 15 at 07:26 PT)
- He asked for one episode every 10 minutes on all six channels, and for no more than 10 posts queued per channel
  at once (Buffer free plan; failed posts count too). posts/*.yml now carry `at:` times and `hold:` lists.
- TikTok, Arabic account: TikTok blocked builds 7, 8, 9 as "potential spam" at a 10-minute rhythm and again at
  40 minutes (7 went through on the retry). 10-15 are parked at 2026-11-20 placeholders; 16-20 held. English TikTok
  took 6-15 with no block (15 posts in 24 h).
- YouTube: unverified channels take 10 uploads per 24 h; 11-17 failed, 18-20 held. Needs youtube.com/verify or a
  re-post from Nov 11 16:50 UTC.
- Buffer API: the EN account ran out of daily allowance at ~18:28 UTC (status polling in post.yml every 30 s for
  8 minutes, several runs). post.yml now checks once.
- New scripts: requeue.py (edit posts, also failed ones, to new times), find_posts.py (diagnostics).

## Nov 11, 18:35 UTC: 80 of 90 Season 2 posts live
- YouTube 11-20 went out on both channels through Buffer, 16:50-18:20 UTC Nov 11 (requeue.py for the 7 failed
  posts per channel, post.yml for 18-20), once 24 h had passed since the last uploads. Unverified channels: 10
  uploads per 24 h each.
- Arabic TikTok 8-15 went out on Nov 11 03:25-03:32 UTC (one a minute, no spam flag); 16-20 were refused by TikTok
  ("large number of posts published through the API ... wait 24 hours": 15 API posts in 24 h) and wait in Buffer
  for Nov 12 04:00-04:40 UTC. English TikTok 16-20: on hold until the user decides.
- The user wants to post from a browser without Buffer. Claude in Chrome connected once (Nov 10 20:50 PT) for five
  minutes: no account was signed in. Videos are served at https://falaklabs.com/test/media/ (github.io redirects
  there). Page scripts can fetch them on youtube.com; tiktok.com and instagram.com block the fetch (CSP). Details
  in the project handoff doc.

## Nov 12, 06:10 UTC: Season 2 fully posted, 90 of 90 live
- Status run 06:10 UTC: 120 of 120 rows "sent" (Season 1 + Season 2), nothing waiting in Buffer, no holds left.
- Nov 12 02:16-02:21 UTC ("publish everything now, use buffer"): English TikTok 16-20 and Arabic TikTok 20 went
  out; Arabic TikTok 16-19 were refused as "potential spam" when sent together.
- The same four passed one at a time, 45 minutes apart (requeue.py): 03:46, 04:32, 05:16, 06:01 UTC.
- Lesson: the Arabic TikTok spam refusal is on the request, not on the video or the daily count. Send, check the
  status once, and requeue a blocked post later; do not send several Arabic TikToks in the same minute.
- Next: Episode 21 "a cruise ship" (Season 3). Before it, shrink media/ on Pages (limit near 900 MB).

## Season 3 (Nov 12): ElevenLabs voices, Egyptian Arabic, three builds a day
- Narrators (voices.yml): English ElevenLabs XA3P1cj7XJexe6Zq0ATX, Arabic ElevenLabs IES4nrmZdUBHByLBde0P, model
  eleven_multilingual_v2, made on the runner by tools/make_vo_eleven.py (secret ELEVENLABS_API_KEY). Takes are saved per
  line in series/voice/KIT[_ar_sa]_lines/ and reused while the text is the same: to change one line, edit it, delete
  only KIT[_ar_sa].json + .wav and run produce again (only the changed lines cost credits).
- The Arabic voice is EGYPTIAN (user, Nov 12 03:37 PT). Write every Arabic script in Egyptian: "لو …، مبروك، كده انت
  بنيت …" / "بس قبل ما …، تابعني، عشان اللي جاي هنبني …" / "ومبروك، كده انت بنيت … بإيدك"; Egyptian words (دلوقتي، عايز،
  أوضة، مية، ساقعة، برة، المكن، طلمبات، كوباية) and Egyptian jokes (build 23: the fish turns into fesikh). Files keep the
  _ar_sa name and lang=ar_sa. KEYS["ar_sa"] must use the Egyptian words.
- Length: ElevenLabs reads slower than Easton/NAMAA; make_vo_eleven speeds up to 1.12 at most. At that cap English runs
  ~3.4 words/s and Egyptian ~2.4 words/s. Keep English to about 225 words (232 gave 71.3 s, over the 70.5 s gate) and
  Arabic to about 165 words (166 gave 72.7 s; the Arabic gate is 60.5-80 s).
- check_ar_voice on the Egyptian takes: weak lines none, 0-23% per line (the high ones are numbers heard as digits).
- Chat bubbles and other text boxes: size them to the text (arabic.width_ar / text_width); a fixed 240 px bubble cut the
  Arabic question in build 22.
- Posting: posts/epNN-KIT.yml may carry `at:` inside each language block (post.py fixed_time(ep, platform, lang)).
  Day slots: English 06:00, 10:00, 16:00 PT; Arabic 09:00, 11:00, 13:00 PT (7, 9, 11 pm Cairo), Arabic TikToks 2 h apart.
  Push a post file only after its videos are committed AND a Pages deployment after that commit ended in success.

## Voices from Nov 12 2026 17:41 PT: English back on free Easton, only Arabic on ElevenLabs
- Owner: "use English voice the free one ... no need to waste money on new voice. So only Arabic use ElevenLabs."
  voices.yml: en {engine: phonon, voice: Easton}, ar {engine: eleven, voice: IES4nrmZdUBHByLBde0P}. Builds 21-23 keep
  their ElevenLabs English (already posted).
- The runner now makes Easton itself: requirements-ci.txt has ptts==0.6.0, ci_models.sh "en" fetches
  gradium/phonon-31m-en and the Easton embedding (gradium/phonon-voices voices/LMDIYE0Oa377Qh6Z.safetensors) from
  Hugging Face, and produce.py runs tools/make_vo.py --verify then tools/align_words.py (word times).
- New workflow "Make voices" (.github/workflows/voice.yml, scripts/make_voices.py): narration only, inputs kit, langs,
  force; commits kit/series/voice/KIT* and prints each voice's length. Make the voices before animating, then check
  the scene with the real timings. Test Nov 13 01:51Z: build 24 English 221 words -> 63.84 s, 0% word errors.
- Credits now: only Arabic, about 950 per build, about 57,000 a month at two builds a day.

## Nov 13 2026 (daily task, first run 02:40 UTC): builds 24 nuclear and 25 aircraft carrier
- Fresh cloud box: pip install skia-python numpy scipy soundfile pillow pyyaml uharfbuzz sherpa-onnx
  --break-system-packages. check_ar_voice needs /home/claude/tts/asr/sherpa-onnx-whisper-small: download
  https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 (639 MB) and
  extract only "*int8*" and "*tokens*". The GitHub MCP tools (actions_run_trigger, actions_list, get_job_logs) start
  and read the workflows; git push from /home/claude/test works.
- Voices: nuclear EN 221 words -> 63.8 s, AR 160 words -> 66.3 s; carrier EN 224 words -> 62.5 s, AR 166 words ->
  66.0 s (tempo 1.11). Easton's --verify diffs were number formats and "sails" heard as "sales" only.
- nuclear.py (seven sets): Integral() = smooth spin/flow phases from a Track (never t * speed(t)); a chain reaction
  from precomputed split times per atom (rate grows 2x every 0.5 s, then follows the control-rod depth); neutrons
  stop at a control rod they cross; fuel_rod(heat, melt); trefoil(); tower() rises out of the ground; dome_path()
  cross-sections (steel shell + concrete ring); kettle morph of the cooling tower; tea_glass() for the Egyptian tag.
- carrier.py (four worlds): jet_side(), jet_top(), side-view ship in red primer (the reveal paints it gray from
  above), fields() overlay, deck_path(ang) morphs the straight deck into the angled deck, strip(ang) gives the
  landing axis, the caught cable bends into a V at the hook, gas_station() at sea, car() for the parking tag.
- A whip cut to the SAME set hides a reset (site at fix4, top at fix3).
- A callout leader is vertical then horizontal: give the card the anchor's own y (ly = ay) for a flat leader that
  does not cross the subject.
- AUDIO PEAKS (build 25 Arabic failed the gate at +0.1 dBFS true peak): ffmpeg's native AAC encoder's PNS and TNS tools
  made random 2-4 dB inter-sample overshoots on the dense ElevenLabs Arabic voice, after the -2.2 dBFS brick wall; a
  lower limiter did not help (it moved the spike). bik/render.py mux() now encodes with -aac_pns 0 -aac_tns 0 (falls
  back to the old command if an ffmpeg lacks them): the same mixes then measure -1.5 to -2.7 dBFS. Local check of a
  mix: build_mix() to a wav, ffmpeg -c:a aac -b:a 192k -aac_pns 0 -aac_tns 0, then ebur128=peak=true.
- PAGES SIZE: media/ is about 844 MB after build 25 (50 videos). Deployments slow down near 900 MB and timed out
  above it before. BEFORE the next produce run, take the posted Season 1 videos out of media/ (ep01-ep05, 162 MB,
  all 30 posts are live and Buffer no longer needs them): git rm media/ep0[1-5]-*.mp4, commit, push, and wait for a
  successful Pages run.
- Scheduled Nov 13 04:15 UTC, all 12 targets "scheduled" in state/: build 24 AR 17:00Z (09:00 PT), EN 18:00Z
  (10:00 PT); build 25 AR 20:00Z (12:00 PT), EN 00:00Z Nov 14 (16:00 PT). Next: 26 the world's tallest tower (promised
  by 25), 27 tunnel boring machine.

## Arabic voice from Nov 12 2026 20:33 PT: UZbXudn9g5q7bjznYXcC
- The owner switched the Arabic ElevenLabs voice to UZbXudn9g5q7bjznYXcC (voices.yml); it replaced IES4nrmZdUBHByLBde0P.
  Builds 24-25 (posting Nov 13) keep the old voice. A three-line Egyptian sample (kit/series/sample_lines_ar_sa.txt,
  voice/sample_ar_sa.*) checks clean: 3-8% per line, weak lines none. Scripts stay Egyptian until the owner names
  another dialect for this voice. The ElevenLabs key is Text-to-Speech only: GET /v1/voices/{id} answers 400, so the
  voice's labels cannot be read from the runner.
- Make voices: a kit whose name starts with "sample" keeps natural speed (no 59-66 s fitting).
- Nov 12 21:12 PT: the owner did NOT like UZbXudn9g5q7bjznYXcC. He is trying kU20U5bOr9ND3yqlsdwV with a JORDANIAN
  script: sample kit/series/sample_jo_lines_ar_sa.txt (4 lines, 2.42 words/s, 3-14% per line, no weak lines; Whisper
  hears the Jordanian "g" for qaf). Until he approves it, voices.yml is back on IES4nrmZdUBHByLBde0P with
  dialect: egyptian. If he approves: voices.yml ar {voice: kU20U5bOr9ND3yqlsdwV, dialect: jordanian}, and write the
  Arabic in Jordanian ("لو ...، مبروك، هيك إنت بنيت ..." / "بس قبل ما ...، تابعني، لأنه الجاي رح نبني ..." /
  "ومبروك، هيك إنت بنيت ... بإيدك"). Make voices can try any voice without touching voices.yml: input voice=<ID>.

## Nov 14 2026 (daily task, run of Nov 13 18:37 PT): builds 26 tallest tower and 27 tunnel boring machine
- Status 02:40Z: Nov 13 posts 10 of 12 sent. 25 ar.tiktok waited for 04:00Z (requeued the run before); 24 ar.tiktok got
  "potential spam" again at 02:00Z and was requeued to 06:00Z (2 h after 25's).
- PAGES: the posted Season 1 videos are off the site (git rm media/ep0[1-5]-*.mp4, 162 MB). episodes.yml marks them
  `retired: true` and produce.py's plan skips retired episodes, so a run without `only` never remakes them. media/ is
  about 765 MB after builds 26-27 and every build adds about 40 MB. TO DO BEFORE THE NEXT PRODUCE RUN: retire the next
  posted builds the same way (ep06-ep10, about 200 MB: all their posts are live), then wait for a green Pages run.
- Check that `git push` really went through before dispatching a workflow: a post.yml state commit landed between my
  commit and push, the push was refused, and the first voice runs ran on the old main (cancelled, dispatched again).
- Easton read "side to side" as "side to side to side" (both Whisper models heard the repeat). Reworded the line and made
  the English again. Read the --verify diff lines for repeated words, not only number formats.
- The mix check heard "wings" as "wanes": three -6 dB pops sat right on the word. Sounds that land on a key word: -15 dB.
- check_ar_voice flags the all-numbers stat line as weak (68%, 48%) because Whisper writes the numbers as digits; the
  digits were right, so no fix run. Every other line 1-23%.
- New tool: tools/save_check.py <kit> [lang=ar_sa] draws every 0.25 s and reports frames that leave the canvas save
  count changed (a missing restore makes the picture drift without any error). Run it with the sweeps.
- tower.py (desert, ground, plan, sky, pump, lobby): tower() is a stack of 27 tiers with wing (skinny core -> winged),
  step (straight box -> setbacks on alternate sides = the spiral), built, spire, lights; vortex(), crane(), mixer() with
  a turning drum, ice(), pencil(), tripod(), hexagon(), big_arrow(); v2.sky(pal=...) takes a mixed day/night palette.
- tunnel.py (city, face, side, portal): tbm_side() (shield, back-up gear, teeth, packed chamber, name plate),
  tbm_front() (spokes, disc cutters popping in), a Gaussian street trough with tilting houses, the side cutaway scrolls
  the world (rings, stones) instead of moving the machine, phone() with signal bars, portal arch + cell tower arcs.
- Facts (tower = Burj Khalifa): 828 m, 163 floors, 57 lifts (burjkhalifa.ae); 192 piles, 1.5 m x 43 m, more than 50 m
  deep; 27 spiral setbacks against wind vortices; 2,909 stairs (Wikipedia); concrete pumped a record 606 m, poured at
  night with ice in the mix (Putzmeister, Pumps & Systems); spire of 4,000+ t steel built inside and jacked up to over
  200 m (burjkhalifa.ae). TBM: disc cutters, screw conveyor, ring segments, pushing off the lining, earth pressure
  balance (Wikipedia); women's names for good luck, Saint Barbara (ICE); Bertha 17.5 m wide, 99 m long, 6,100 t.
- Scheduled for Nov 14 PT: 26 AR 09:00 (17:00Z), EN 10:00 (18:00Z); 27 AR 12:00 (20:00Z), EN 16:00 (00:00Z Nov 15).
  Next: 28 bullet train (promised by 27), 29 humanoid robot.

## Nov 14 2026 ~00:00 PT: video covers (the owner: "Can't we start having a video cover? ... if someone open my account they can see the video covers you design")
- Every v2 video's FRAME 0 is now a designed cover: the finished build (the world at the middle of the closer beat, no
  HUD/labels/captions), a yellow "BUILD #N" / "البناء رقم N" badge, and "CONGRATS, YOU JUST BUILT" + the name in big
  yellow letters ("مبروك، كده انت بنيت" + name in Arabic). The name is parsed from the closer line ("you just built X
  yourself" / "بنيت ... بإيدك"; a/an dropped), so keep closers in that form. All text sits inside y 240-1680, the 3:4
  middle that TikTok and Instagram profile grids show.
- Code: kit/bik/cover.py (design), EpisodeV2.draw_world() (split out of draw()), draw_cover(), COVER_T (a beat label,
  (label, fraction) or seconds; default ("closer", 0.5); tunnel.py uses ("fix1", 0.6), the cutter head).
  make.py's first step "cover" writes out/cover.png and bik/render.py draws it as frame 0 (BIK_COVER=0 turns it off).
  produce.py keeps review/<slug>/cover_<lang>.jpg and report.json says "cover": true. Look at a cover on its own with
  python3 -I tools/make_cover.py <kit> [lang=ar_sa] [t=<beat or seconds>] (prints whether the text is inside the crop).
- Posting: post.py / requeue.py / move_up.py send assets[].video.metadata.thumbnailOffset = 0 (ms) on TikTok and
  Instagram, so both pick frame 0 as the cover (a post file may set cover_ms). Read back with tools.yml
  cmd=show_assets args="<lang> <slug> ..." (prints Buffer's stored video URL, thumbnailOffset, due time).
  YouTube: Buffer cannot set a Shorts thumbnail through the frame offset (thumbnailOffset stays null); YouTube picks
  its own frame. VideoAssetInput also has thumbnailUrl (a custom image URL): untested; worth a try for YouTube once the
  channels are verified (custom thumbnails need a verified channel).
- Builds 26-27 (already scheduled) were re-rendered with covers (run 43570294697, same lengths and checks) and their
  12 Buffer posts edited at the same times to media/<slug>-<lang>-cover.mp4 (new names so Buffer fetched them fresh;
  show_assets confirmed the URLs and thumbnailOffset 0 on TikTok/Instagram). The old names media/ep26-tower-*.mp4 and
  media/ep27-tunnel-*.mp4 now hold the same covered videos; nothing points at them any more. media/ is about 836 MB:
  retire ep06-ep10 (and drop those four duplicates) BEFORE the next produce run, as noted above.
- Posts made before Nov 14 keep their old covers: TikTok cannot change a cover after posting; Instagram can only in the
  app (Edit > Edit cover).
- Nov 14 01:41-01:42 PT: the owner phone-verified BOTH YouTube channels (screenshots "Phone number verified", the
  blue hard-hat avatar = English, the green one = Arabic). That unlocks YouTube's intermediate features: custom
  thumbnails, videos over 15 minutes, live streaming. The higher daily UPLOAD limit is an advanced feature (channel
  history or an ID check), so keep the "daily video upload limit" requeue rule; two uploads a day per channel stay far
  below it anyway. YouTube covers via Buffer (VideoAssetInput.thumbnailUrl) are still untested; the owner said covers
  on YouTube are "not that important", so only try it if he asks.

## Nov 15 2026 (daily task, run of Nov 14 18:37 PT, three builds a day): 28 bullet train, 29 humanoid robot, 30 self-cooling stadium
- Status 02:40Z: all 12 posts of Nov 14 (builds 26-27) sent; all 162 rows "sent". Metrics 02:42Z: Buffer refreshed only
  English Instagram since Nov 14 morning (the other channels' numbers are stale, see the performance doc).
- The cloud copy was a SHALLOW clone with an old local main (no merge base with origin): fetch, then
  `git reset --hard origin/main` (the working tree was clean).
- PAGES: retired ep06-ep12 (episodes.yml `retired: true`, git rm media) and dropped the four old-named copies
  media/ep26-tower-{en,ar}.mp4 and media/ep27-tunnel-{en,ar}.mp4 (Buffer used the -cover files): media/ 836 -> 517 MB.
  Three builds add about 120 MB a day, so retire about three posted builds per run from now on (next: ep13-ep15).
- Voices: three Make voices runs at once work (the concurrency group is per kit). Easton 63.9 / 63.6 / 65.5 s for
  226 / 228 / 231 words; ElevenLabs Egyptian 69.9 / 68.1 / 69.2 s for 168 / 167 / 167 words (2,710 characters).
  Whisper base.en in the verify step heard "dives" as "dyes" and "built" as "build"; the local Whisper small heard both
  right (a 15-line script: sherpa whisper-small with language="en" on the line's span). Check that way before rewording.
  In the MIX of build 28 even Whisper small heard "dyes" (moving the sounds off the word did not help), so line 7 became
  "which dives into water without a splash": English voice remade (voice.yml langs=en force=true, free) and the English
  video rendered again (produce only=ep28-bullettrain langs=en force=true); the Arabic video was kept.
- A missing `xx += 900` in a while loop made v2_check hang for 10 minutes with no output. When a check seems stuck,
  time one frame per beat with a small script (every frame should take under a second).
- v2.speed_streaks only moves streaks vertically; for sideways speed use hstreaks (racecar.py, copied into bullettrain.py).
- Bright day skies plus the bloom pass wash the whole frame white: keep dusk palettes (stadium.py DAYSKY is dusk) and a
  small sun glow. A translucent effect drawn OVER the stands (the stadium's cool-air bubble) reads; behind them it vanishes.
- Language-specific tag pictures: `if self.rtl:` (humanoid: the fitted sheet in English, the mother sending it for bread
  with the battery dying in Arabic; stadium: the guy in a jacket vs. the mother saying "close the AC").
- bullettrain.py (line, power, map, tunnel, quake, station): train_side(tip, n, k, ...) with k morphing a round nose into
  the kingfisher beak and an x-ray motors overlay, old_train(), fuji(), kingfisher(), bower() (a cleaner who bows),
  gauge() speedometer, board() station clock, Poly (walk a polyline: x, y, angle), train_top() with a derail point,
  an air wave running ahead of the nose through the tunnel, P/S earthquake rings and line-side sensors.
- humanoid.py (lab, sim, hand, road): a front-view robot on two-bone IK (pose()/mixp()/robot()/robot_at()), the backflip
  is a rotation around the pelvis with a tuck pose, falls are rotations around a foot edge, a support zone + weight line
  for the step, run_pose() toward the camera on a perspective road, hand() with curling fingers and fingertip pads,
  egg()/splat(), lantern(), stick() for the push, sheet() for the tag.
- stadium.py (bowl, stands): stands_path()/roof_path(wing) for a cut-open bowl, thermo(), tank(), chiller(), nozzle(),
  puff_air(), lever(), jacket_guy(), mom() (headscarf), bubble(); the stands close-up seats fans on maroon seats with a
  grille under each.
- Facts: Shinkansen 320 km/h (E5, Wikipedia), 16 cars / 1,323 seats (N700), 24 s average delay (JR Central, fiscal 2016,
  nippon.com), kingfisher nose of the 500 Series (Eiji Nakatsu; booms heard 400 m away), UrEDAS stops trains from the
  P-wave (web-japan.org), 7-minute cleaning (Japan Today). Humanoids: years of practice in hours in simulation (Figure),
  tactile fingertips (Optimus Gen 2 egg demo, Unitree Dex3), Beijing half marathon Apr 19 2025: 21 km, Tiangong Ultra
  2 h 40 min, three battery swaps (AP via ABC, Al Jazeera). Qatar stadiums: spot cooling, outlets under every seat and
  nozzles by the pitch, roof edge shaped like a wing, chilled water made at night and stored, air pulled back and
  re-cooled, about 21 C, Khalifa International first in 2017 + six new = seven cooled, 40,000 people = 80,000 laptops of
  heat, switched on two hours before an event (The Athletic, AP via Yahoo, Gulf Times).

## Nov 16 2026 (daily task, run of Nov 15 18:37 PT): 31 wind turbine, 32 space telescope, 33 robot camel jockey
- Status 02:41Z: Nov 15 posts 15 of 18 sent. Requeued: 28 ar.tiktok ("potential spam") to 05:00Z; 30 en.youtube and
  ar.youtube to 03:30Z / 03:40Z (Buffer "An unknown error has occurred. Please retry the post again": first time seen,
  both YouTube posts of the same build, Instagram and TikTok took the same files).
- Metrics 02:55Z: all six channels refreshed; 107,685 views in total. English TikTok's nuclear plant jumped to 7,226
  two days after posting (watched 11%); the humanoid robot was the weakest opener (6% watched on English TikTok).
  Details in the project doc claude/build-it-performance.md.
- PAGES: retired ep13-ep15 (episodes.yml `retired: true`, git rm media): media/ 627 -> 523 MB before today's six
  videos. Next to retire: ep16-ep18.
- Voices (three Make voices runs at once): Easton 62.95 / 67.47 / 64.49 s for 229 / 231 / 226 words; the telescope was
  over 67 s, five lines trimmed to 223 words and English remade (langs=en force=true, free): 66.38 s. ElevenLabs
  Egyptian 66.1 / 66.5 / 66.7 s for 168 / 166 / 165 words (908 + 903 + 903 characters). check_ar_voice: only the
  telescope's all-numbers stat line flagged (45%, Whisper writes digits).
- Local English check with Whisper small (the "15-line script" of Nov 15): sherpa whisper-small, language="en", each
  line's span padded with 0.5 s before and 2 s after, words compared with difflib. Only number formats this time.
- DO NOT run `python3 scripts/post.py --help` locally: it is not a help flag, it runs the posting pass without keys and
  writes state/last-run.md plus empty state/epNN.json for every new post file. Revert those, never commit them.
- turbine.py (farm, foil, top, gear): turbine(c, x, s, ang, air, wk, black, blur, sway, dark, ring) in front view;
  blade_pts(L, air, wk) morphs a flat wooden paddle into a tapered wing (air) and squeezes it edge-on (wk = pitch);
  Spin = integral of a turns-per-second Track (the storm spins up and the feathered rotor stops without jumps);
  far_turbine() silhouettes on two ridges pop in for "a hundred of them"; foil_path(k) plate -> airfoil with
  streamlines that bunch or curve and a LIFT arrow; a top view with eight yaw motors, a wind vane and the rotor drawn
  as three projected blades; gear() and a one-stage gearbox cutaway; eagle(), skyscraper(), house(), desk_fan(),
  comment_card(), mustache_dad() (Arabic tag: the dad switches the house lights off).
- telescope.py (space, light, rocket, focus, map, deep, room): mirror() = 18 hexagons in axial coordinates around an
  empty centre, the two 3-segment side wings fold about their hinges (x' = hinge + (x - hinge) cos a); shield() five
  layers that unfold; giraffe() for scale; wave() a light wave whose wavelength stretches and reddens, dashed where it
  is invisible heat; clamshell fairing halves that swing shut on the folded mirror; the focus board with 18 blurry
  copies that merge into one star with Webb's 6 + 2 spikes; galaxy(), star_spikes(), couch(), mom().
- camel.py (track, scale, road): camel() side view with two-segment legs (Run = integral of a speed Track, the ground
  and rail posts scroll past a camel that stays near x = 0); robot_new() = saddle pad, battery/radio box, antenna, a
  cordless drill spinning a plastic whip, a speaker, a mannequin face with cap and sunglasses, racing silks;
  robot_old(); suv() with the owner in ghutra and agal and a walkie-talkie; scale_dial(), suitcase(), keyfob().
  The gallop thuds are built in sfx_events from the speed Track (about 140 sounds: fine).
- ARABIC STAT CARDS: the big value is drawn in Poppins only, so Arabic letters there come out as boxes ("107 م",
  "300 كم/س", "48 جرام" did on the first render). Keep the big value to digits and symbols ("107", "300", "6.5",
  "1,000,000+", "233°") and put the Arabic unit in the small label ("متر طول الريشة", "كم/س سرعة الطرف"). The three
  Arabic videos were rendered again (produce only=... langs=ar force=true; the voices were reused, no credits).
- The CI mix check (Whisper base.en) heard the telescope's "a mirror" as "a mere"; Whisper small on the same mix heard
  it right (ffmpeg the mp4 to 16 kHz mono, cut the line at voice time + 0.5 s lead). No re-render needed.
- A warm sunset + orange sand + a tan camel washed out under the bloom pass: a navy-to-plum sky, darker sand and a
  dark outline on the animal fixed it. A pale subject on a darker background, as always.
- Facts: wind: GE Haliade-X 107 m blades, one rotation powers a UK home for more than two days (GE); blade tips over
  100 m/s (Hackaday, leading-edge erosion); Smøla, Norway, one black blade = 71.9% fewer bird deaths (Ecology and
  Evolution, via Smithsonian); yaw, pitch, feathering and brakes (scienceinsights.org); gearbox 1:78 on a 1.5 MW
  turbine (Kirkwood); Zafarana on the Red Sea, average wind over 9 m/s (Bibliotheca Alexandrina). Webb (NASA): 6.5 m,
  18 beryllium segments, gold about 100 nm, 48 g in all (Big Think), wings of 3 segments folded like a drop-leaf table,
  6 + 1 actuators per segment, 10 nm steps = 1/10,000 of a hair (Space.com), sunshield 21 x 14 m, five Kapton layers,
  85°C / -233°C, L2 1.5 million km, galaxies more than 13 billion light-years away. Camels: first working robot 2003
  (Qatar Scientific Club), Swiss K-Team robots for Qatar 2004-05 about 25 kg with saddle (swissinfo), later 2-3 kg
  (Wikipedia), cordless drill + whip + two-way radio (Hackaday), mannequin faces, sunglasses, silks and jockeys'
  perfume because the first robots scared the camels (Wikipedia), one SUV per robot beside the track (Scholastic),
  65 km/h bursts, 40 km/h over distance, races 4-10 km, camels over Dh1 million, season October-April (Khaleej Times).
- Scheduled for Nov 16 PT (post run 04:16Z, all 18 targets "scheduled"): 31 EN 06:00 (14:00Z), AR 09:00 (17:00Z);
  32 EN 10:00 (18:00Z), AR 12:00 (20:00Z); 33 AR 15:00 (23:00Z), EN 16:00 (00:00Z Nov 17). Also waiting in Buffer:
  28 ar.tiktok 05:00Z, 30 en.youtube 13:30Z and 30 ar.youtube 16:30Z (the YouTube pair failed twice with Buffer's
  "unknown error"; tools.yml cmd=show_assets showed the same asset as build 29's, which went out). Next: 34 electric
  car (promised by 33), 35 smartphone, 36 the Great Pyramid of Giza.
- Nov 16 13:45 PT status: builds 26-29 6/6 live. YouTube failing on BOTH channels since Nov 15: "unknown error" and, on
  31 ar.youtube, "Buffer has lost authorization to post on your behalf. Please refresh your channel". Likely tied to
  the owner moving his YouTube channels to Brand Accounts. Asked him to reconnect both YouTube channels in Buffer.
  Until he says it's done, don't keep requeueing YouTube; afterwards requeue 30/31/32 youtube (en + ar), spaced.
  Arabic TikTok 31 and 32 ("potential spam") requeued to 01:30Z and 04:00Z Nov 17.
- Nov 16 14:25 PT: the owner reconnected both YouTube channels in Buffer. The six failed YouTube posts of builds 30-32
  went out right away (22:21-22:25Z, Buffer retried them on reconnect). YouTube works again: requeue as usual.

## Nov 17 2026 (daily task, run of Nov 16 18:37 PT): 34 electric car, 35 smartphone, 36 Great Pyramid of Giza
- Status 02:41Z: Nov 16 posts 17 of 18 sent; 32 ar.tiktok went out on its 04:00Z requeue (04:01Z): 198 of 198 "sent".
- Metrics 02:43Z: 118,509 views (+10,824). Buffer has not refreshed YouTube numbers since Nov 15 03:27Z / 05:10Z (the lost
  authorization): YouTube posts of builds 28-33 read 0, not real zeros. Details in claude/build-it-performance.md.
- PAGES: retired ep16-ep18 (episodes.yml `retired: true`, git rm media): media/ 630 -> 529 MB, about 620 MB with today's
  six videos (13-17 MB each). Next to retire: ep19-ep21.
- Voices: Easton 63.95 / 64.96 / 65.1 s for 228 / 226 / 233 words; ElevenLabs Egyptian 67.7 / 66.0 / 69.0 s for 160 / 167
  / 166 words (922 + 912 + 938 characters, plus one pyramid line remade). check_ar_voice: only the all-numbers stat lines
  flagged (digits). Videos: EN 67.1 / 68.1 / 68.2 s, AR 70.8 / 69.1 / 72.1 s, peaks -1.3 to -2.2 dBFS, covers in.
- Whisper small on the first English takes caught: "down the Nile on boats" -> "nylon boats" (now "on boats down the
  Nile"); "Great Pyramid of Giza" in the phone's line 10 -> "Diza" (now "Egypt's Great Pyramid"; the pyramid's own lines
  say Giza fine); "case it in polished white stone" -> "in case it" (now "cover it in"); "gleamed" -> "gleaned" (now "was
  once shiny white"). Arabic: "أقل من عُشر درجة" came back as "10 درجة" (a tenth read as ten): now "كسر صغير من درجة".
  The pyramid English was rendered twice (produce only=ep36-pyramid langs=en force=true after the voice remake).
  The CI mix check (base.en) still writes "Diza" and "an appointed roof"; Whisper small on the MIX hears "Giza" and "and a
  pointed roof" (scratch tool: Timeline(...).s/e per line on the mp4's 16 kHz audio).
- BUG PATTERN: Track.to(t, v, dur) STARTS the move at t. I passed arrival times as t four times (evcar: the car and the
  walker in the crossing, the charge and the dawn): the motion began when it should have ended. Write .to(start, v, dur).
- evcar.py's x-ray set: view() plus an inner save need two restores; save_check caught the missing one.
- A white casing under the bloom pass washed the pyramid into a flat white triangle: casing #CFC2A3 / #7E7464 with faint
  course lines and a weak glint keeps the faces and the cover readable.
- evcar.py (street, xray, cross, garage, uncle): ev_side() (pearl sedan, the front-trunk hood opens on a grocery bag,
  xray mode), sports_car(), traffic_light(), cells() (cells fly from a block into a flat layer), battery_block(),
  cg_mark(), gas_engine() (pumping pistons, sparks, gears), motor() (copper stator, magnet rotor), dash_line() (moving
  dashes along a polyline), pedal(), battery_pill(), speaker_waves() (or a crossed-out speaker), ev_top() + walker_top()
  for a top view of a zebra crossing, window_sky() (night to sunrise), overalls_man() (mechanic with a mustache).
- phone.py (moon, brick, screen, space, night, mom): phone() front view with screen content (cat video, apps, map, dark)
  and an inner(c, sx, sy, sw, sh) callback, content_rot (the landscape fix), a touch grid; cat_face(); lander() (Apollo
  LM); earth(); satellite(); mini_clock(); brick() (the 1973 phone); chip() whose grid gets finer; finger(); rice();
  mems() (a proof mass on springs with comb fingers); pocket(); flower_card() (good-morning picture); mom().
- pyramid.py (giza, sledge, nile, inside, base, shelf): pyramid() two-face view with courses, built 0..1 (stacks from the
  bottom), casing 0..1 and a glint band; palm(); worker() (white kilt); sledge(); small_car() for scale; jar(); a Nile map
  (river_pts/at_river walk the river, boats sail it); boat(); arrow(); a cut through the pyramid with the king's room, five
  relieving rooms and a gable; compass(); level_tool(); books() falling off a shelf.
- Facts: EV: 8,256 cells in a Model S P100D pack (Teslarati teardown); EU AVAS on every new EV since July 2021, sound up to
  about 20 km/h and when reversing (BVRLA); 96% of new cars sold in Norway in 2025 were electric (Reuters and others).
  Phone: Martin Cooper, Apr 3 1973, about 2.5 lb, 10 h to charge, 35 min of talk (AARP); Apollo Guidance Computer 2,048
  words of RAM vs a phone's GBs, a million times and more (Big Think); A17 Pro 19 billion transistors (Wikipedia);
  capacitive grid, gloves don't work (ScienceAlert); MEMS accelerometer smaller than a grain of rice (MakeTechEasier);
  GPS about 20,200 km up, clocks 38 µs a day fast, about 10-11 km a day without the fix; Night Sight merges up to 15
  frames (Google Research). Pyramid (Wikipedia): 146.6 m, about 2.3 million blocks, tallest for 3,800+ years, base level
  to 21 mm, sides about 3.6' off the cardinal directions, Aswan granite 900+ km away, five relieving chambers; wet sand
  halves the pull (Univ. of Amsterdam 2014, Live Science; Djehutihotep painting); Diary of Merer: Tura limestone by
  boat to the Giza harbour.
- Scheduled for Nov 18 PT (post runs 04:05Z and 04:19Z, all 18 targets "scheduled"): 34 EN 06:00 (14:00Z), AR 09:00
  (17:00Z); 35 EN 10:00 (18:00Z), AR 12:00 (20:00Z); 36 AR 15:00 (23:00Z), EN 16:00 (00:00Z Nov 19). Next: 37 a desert
  wind tower that cools a house (promised by 36; Egyptian "ملقف" / Gulf "برجيل"), 38 Petra, 39 Japanese pagoda.

## Nov 17 2026 ~18:15 PT: an empty day, and the fix
- The run of Nov 16 18:37 PT scheduled builds 34-36 for Nov 18 PT instead of Nov 17: it took "tomorrow" from the UTC
  date (18:37 PT is already the next day in UTC). Nothing posted on Nov 17 until the owner asked at 17:59 PT ("I didn't
  see anything posted?").
- Fixed the same hour with requeue (all 18 targets "scheduled" at the new times): English tonight: 34 at 18:40 PT
  (02:40Z Nov 18), 35 at 20:00 PT (04:00Z), 36 at 21:30 PT (05:30Z). Arabic in the Arab morning: 34 at 06:00Z (22:00 PT,
  8 am Cairo), 35 at 08:30Z, 36 at 11:00Z (03:00 PT, 1 pm Cairo). The at: lines in posts/ep34-36 follow.
- So Nov 18 PT is FREE for builds 37-39 at the normal slots (EN 06:00 / 10:00 / 16:00, AR 09:00 / 12:00 / 15:00 PT).
  Arabic 36 goes out at 11:00Z, six hours before Arabic 37 at 17:00Z.
- The daily task's prompt now has a DATES paragraph (TODAY = `TZ=America/Los_Angeles date` at the start of the run; turn
  every at: time back into PT before pushing) and its step 0 goes by state/ (not by the dates in post files) and counts
  what went out today.
- Handoff doc (claude/build-it-series-handoff.md): this is not in it yet. Add these lines to its daily log when you
  update it tonight.

## Nov 18 2026 (daily task, run of Nov 17 18:37 PT): 37 desert wind tower, 38 Petra, 39 Japanese pagoda
- TODAY was Nov 17 PT, TOMORROW Nov 18 PT (checked with `TZ=America/Los_Angeles date` first, and every at: time turned
  back into PT before the push). Status 02:42Z: nothing went out during the day of Nov 17 (the slip of the Nov 16 run);
  English 34 went out at 18:40 PT, the rest of 34-36 follow tonight and early Nov 18 (see "an empty day" above).
  Nothing to requeue. Metrics 02:45Z: 127,679 views; English YouTube Shorts now about 1,100 a build (doc updated).
- The GH_TOKEN for `gh` was invalid in this cloud session: workflows were dispatched and watched with the GitHub MCP
  tools (actions_run_trigger, actions_list, actions_get); git push worked as usual.
- Another project shares the repo: a Darija lessons voice workflow (darija/, other Claude sessions push to main). Pull
  with --rebase before every push; its ElevenLabs use comes out of the same plan.
- Local checks need: pip install skia-python numpy scipy soundfile pillow pyyaml uharfbuzz sherpa-onnx; Whisper small
  for check_ar_voice.py: the GitHub release asset k2-fsa/sherpa-onnx asr-models/sherpa-onnx-whisper-small.tar.bz2
  (640 MB, downloads fine through the proxy), keep only small-{encoder,decoder}.int8.onnx + small-tokens.txt in
  /home/claude/tts/asr/sherpa-onnx-whisper-small.
- Bash calls stop at 10 minutes: run sweeps, save checks and covers as separate calls (two sweeps take ~3.5 min).
- PAGES: retired ep19-ep21 (episodes.yml `retired: true`, git rm media): media/ 616 -> 509 MB before today's six videos.
  Next to retire: ep22-ep24.
- Voices: Easton 64.25 / 64.84 / 69.33 s for 231 / 229 / 232 words: the pagoda was too long (Japanese names and
  numbers read slowly); four lines trimmed to 219 words and English remade (langs=en force=true): 65.68 s.
  ElevenLabs Egyptian 66.0 / 66.0 / 68.6 s for 165 / 166 / 168 words (872 + 860 + 921 characters, one take each).
  check_ar_voice: no weak lines (max 25%, the all-numbers stat lines). Whisper small heard Petra's "1812" right on the
  last 2.2 s of the line (the whole line gave "1882").
- Produce: one slug per run as each scene was ready (37 at 03:25Z, 38 at 03:47Z, 39 at 04:04Z); runs can overlap
  (save_state.sh re-applies files onto a fresh main).
- windtower.py (house, street, top, still, water, ac): house() = a mud house in section with tower_body() on the roof
  (TX0..TX1, openings OPEN0..OPEN1 with the barjeel's wooden sticks, split = a wall down the shaft, heat glow, wet
  cloths), flow() = moving dashes along a smoothed polyline (PathMeasure segment + arrowhead) for air in / out / stack /
  low inflow, thermo() + readout() for 45° outside / 35° inside, a top view of the tower with an X of walls and the
  quarter facing the wind in blue, a limp flag for "no wind", a pool with vapour, town silhouettes for the reveal,
  ac_unit() smoking for the tag. The cover needs the closer camera zoomed out (0.74) so the tower top clears the badge.
- petra.py (cliff, carve, pipe, map, siq, urn): treasury() front view (6 columns, pediment, side pavilions with half
  pediments, the tholos and the urn), carved 0..1 top-down or bottom-up through a clip band, cracks, bullet dents;
  cliff() with striations; tomb() with crow-steps; theater(); chips_fall(); the pipe set (channel cut into the wall,
  clay pipes laid one by one, water running inside); a map (wadi, Siq, dam, tunnel around the city); the Siq view with
  the Treasury glowing at the end; camel riders imported from camel.py (`from camel import camel`); the tag's blue
  cookie tin. The salmon cliff behind a salmon facade had no contrast: ROCK darkened to #9E5646..#3A1A18.
- pagoda.py (temple, quake, xray, eaves, home): pagoda() five storeys (body + upturned tiled roof, eave 0..1 width,
  rot stains, red 0..1 posts, x-ray, the trunk drawn over the floors in x-ray, a 'gone' storey that slides off, nine
  rings on the spire), sway() = the snake dance (alternating offsets) or one rigid lean, fuji() from bullettrain.py and
  mom() from phone.py, skytree() with its glowing core, jenga() and dishes() that topple. Language-specific tag: Jenga +
  "ACHOO!" in English, the dish stack in the sink that falls from mom's look in Arabic.
- Facts: wind tower: up to ~10 °C cooler (Ferrovial; Dubai studies via Matador), barjeel about 5 m above the roof, open
  on four sides, works as a solar chimney with no wind, water sprinkled under it (Bayut), wet cloths on poles (Matador),
  lee-side suction and internal walls (Wikipedia), Yazd about 700 windcatchers, Dowlatabad 33 m (AFP via Al-Monitor),
  ancient Egyptian windcatchers on the house of Nakht (Book of the Dead, 18th Dynasty) and nearly every Cairo house in
  Napoleon's drawings (TheCollector). Petra: Treasury facade 39.5 m, 60 BC-AD 50, bullet marks on the urn from people
  hoping to break it open, Burckhardt 1812 (Petra authority pdtra.gov.jo); top-down carving (Lonely Planet, the
  Unfinished Tomb); pipes from Ain Mousa along the Siq wall, about 20,000 people, a diversion dam and tunnel at the Siq
  entrance (MDPI Water 2020); Siq 1.2 km, 3 m at its narrowest (Wikipedia). Pagoda: only two pagodas lost to
  earthquakes in 1,400 years, Horyu-ji pillar from a cypress felled in 594 (Wikipedia Shinbashira); about a thousand
  mortise joints, almost no nails, storeys sway in alternating directions like a snake dance (web-japan.org Nipponia);
  the pillar stops a storey that swings too far (The Economist 1997, Ishida's shake-table models); wide eaves add
  stability (Wikipedia); Skytree 634 m, a 375 m concrete central column, up to about 50% less shaking
  (gov-online.go.jp).

## Nov 17 2026 ~21:00 PT: six builds a day from Nov 19, new English voice and a richer look on the way
- The owner: "I will pay the Pro" (ElevenLabs Pro, 600,000 credits a month) and "Let's start posting 6 videos a day".
  Two runs a day, three builds each, both for TOMORROW (PT): "Build-It midday production" (11:23 PT, new) takes
  TOMORROW's first three slots, English 06:00 / 08:30 / 11:00 and Arabic 00:00 / 03:00 / 06:00 PT; "Build-It daily
  production" (18:37 PT) takes the last three, English 13:30 / 16:00 / 18:30 and Arabic 09:00 / 12:00 / 15:00 PT.
  kit/series/LINEUP.md is the shared lineup (posting order, line 10 promises, how to add ideas). First six-a-day day:
  Thu Nov 19 (40-42 from the midday run of Nov 18, 43-45 from the evening run of Nov 18).
- ElevenLabs account on Nov 17 (MCP account_get_usage): Creator, 58,098 of 127,949 used, resets Dec 12. Six Arabic
  builds a day is about 5,400 credits a day: Creator alone would run out before Dec 12, hence Pro.
- He is bothered by the English Easton voice: samples of four ElevenLabs English voices go to him tonight; English
  stays on Easton until he picks one (then voices.yml en: {engine: eleven, voice: <id>, model: ...}).
- He wants "some taste": he picked "richer animation" and "cinematic AI shots" (Higgsfield: a 5 s Kling 3.0 clip,
  9:16, no sound, costs about 7.5 credits; Veo 3.1 fast 4 s about 16; Seedance 2.5 720p 5 s about 35; the Higgsfield
  balance was 55.83 credits on the Plus plan). Samples first; keep the v2 look until he approves one.
- Repo size: GitHub reports 2.1 GB for Falak-Labs/test (search API `size`), most of it videos in git history;
  GitHub asks for under 5 GB. Six builds a day add about 250 MB a day: move the videos to GitHub Releases soon.

## Nov 17 2026 ~21:50 PT: the Arabic accounts, by the numbers (the owner asked "do you think we still have a hope for Arabic accounts? I don't feel they are doing good")
- Check-in 21:45 PT: all nine English posts of builds 34-36 are live (34 at 18:40, 35 at 20:00, 36 at 21:30 PT); 37-39
  are "scheduled" on Nov 18 PT at the right times, so the DATES fix worked. Arabic 34-36 go out 06:00Z, 08:30Z, 11:00Z.
- Numbers (metrics of 02:44Z Nov 18, builds 1-33): Arabic 26,069 views, English 101,610 (Arabic is a fifth of the total).
  Arabic Instagram 20,138 (median 195; English median 1,976), Arabic TikTok 4,882 (last eight 113-444, like a typical
  English TikTok, median 184), Arabic YouTube 1,049 (median 10; two at 256 and 312; English Season 3 about 1,000 each).
- Arabic Instagram is two-level: a video gets either about 150-250 views or 1,200-2,400. Builds 1-20 (Saudi voice, all
  sent on Nov 10, the account's first day): 8 of 20 took off (pool, waterslide, claw, submarine, toilet, vault, aircon,
  bridge), 17,417 views. Builds 21-33 (Egyptian voice and #مصر tags, 2-3 a day): 1 of 13 (the Qatar stadium, 1,248),
  2,721 views, and three got only 6-10 views (data center, nuclear, tower). Arabic/English ratio per build on Instagram:
  median 0.74 in Season 2, 0.09 since build 21, while English Instagram went UP. Not known which change did it: the
  dialect and tags, the topics (heavy machines), or the first-day batch.
- Told the owner: there is hope (TikTok recovered, YouTube is waking, nine Instagram videos passed 1,200) but Arabic is
  behind; proposed a test of a Gulf-dialect ElevenLabs voice against the Egyptian one for a few days, Arab-world and
  everyday topics for Arabic, and a decision on Dec 1. NOTHING is decided: keep Arabic exactly as voices.yml says until
  he answers. Evening run: carry these numbers into claude/build-it-performance.md with your next entry.

## Nov 17 2026 ~22:40 PT: second daily run created, voice and style samples sent
- Scheduled tasks: "Build-It midday production" (trig_01ALubp472TNeQtwzvYgGG9A, 11:23 PT daily, first run Nov 18 for
  Nov 19's first three slots) and "Build-It daily production" (trig_018LnswgiUywWnrkauA1Ujhd, 18:37 PT, last three).
  Both prompts point at LINEUP.md, which now has a claim rule: mark the three entries you take "(taken: midday|evening
  run of <date>)" and push LINEUP.md right away, so the two runs never make the same build.
- English voice samples (owner to pick one): scripts kit/series/sample_{brian,liam,todd,dan}_lines.txt (pyramid lines
  1, 2, 3, 10, 12, 13, 14), voices kit/series/voice/sample_*.{wav,json,mp3}. make_voices.py: the `voice` input of
  Make voices now also applies to English when the kit name starts with "sample". IDs: 1 Brian nPczCjzI2devNBz1zQrb
  (premade, deep narrator), 2 Liam "Viral Short-Form Storyteller" VCgLBmBjldJmfphyB8sZ (library), 3 Todd "Clear,
  Engaging and Educational" g14YnDYCsy3k7XLlcKlO (library), 4 Dan XA3P1cj7XJexe6Zq0ATX (builds 21-23). Library voices
  work over the API on a paid plan without adding them. All four were clean in Whisper small (number formats only).
- At natural speed these voices read 3.1-3.3 words/s (117 words = 35.6-38.2 s), slower than Easton: with an ElevenLabs
  English voice keep scripts to about 205-215 words (make_vo_eleven speeds up 12% at most to fit --max 66 s).
  When he picks: voices.yml en: {engine: eleven, voice: <id>, model: eleven_multilingual_v2}; about 1,300 credits a build.
- Look 3 proposal (sample only, production stays on v2 until he approves): bik/v2.py Post3 (film grade, warm halation,
  god rays from post.light, dust, breathing camera) and helpers tex()/texture() (tileable sand, stone, grain, cloud),
  soft_shadow(), tile_noise(); sample scene episodes/pyramid3.py (not in episodes.yml) = build 36's opening in golden-hour
  light with textures, cast shadows, haze, rim-lit palms, a glittering Nile. Lessons from the first pass: bright flat
  areas + bloom + rays wash the frame out; keep mid-tones darker, bloom threshold 0.74, rays only from the sun's glow.
  Speed: after blurring the bloom levels at low resolution (no image filter on the scaled-up draws) Post3 takes about
  0.33 s a frame against 0.54 s for v2's Post; a whole look-3 frame of the sample is about 0.9-1.0 s (v2 0.6-0.7 s),
  the extra being the textures on big areas.
- Sent to the owner (~22:20 PT): deliver files before_after_pyramid.mp4 (current left, new right) and
  new_look_pyramid.mp4, 17.5 s each, narrated by Brian for lines 1-3 (a hybrid voice: sample lines 1-3 + build 36's
  lines 4-14, made by a scratch script). He was asked for: voice 1-4, new look yes/no, AI shots yes/no.
- IF HE APPROVES THE NEW LOOK: set `LOOK = 3` in the scene class (EpisodeV2 then finishes with v2.Post3). In every
  draw_<set>: self.post.light = (screen x, y) of the key light (sun, lamp), self.post.rays 0.3-0.7 when that light is
  in or near the frame, self.post.dust 0.5-0.9 outdoors / in workshops (0 underwater or in space). Paint big surfaces
  with tex(c, path_or_rect, "sand" | "stone" | "grain" | "cloud", scale, a) (overlay blend; it moves with the world),
  cast shadows with soft_shadow(c, points, a, blur), contact shadows under everything that touches the ground, haze
  between far and near layers, a rim light on silhouettes, darker mid-tones (no big bright flat areas: they bloom).
  Reference: episodes/pyramid3.py (plateau, foreground, pyramid3, palm3).
- AI shots: Kling 3.0 pro, 5 s, 9:16, no sound = 8.75 Higgsfield credits (std 7.5, Kling 2.6 5.0, Seedance 480p 15).
  Two sample clips were made for the pyramid (jobs b8f74f06-0cf1-467d-82e0-1a0d7745db71 hook, dd1dfecb-5302-4ac6-be1f-
  0c814dcb0ce7 sledge and water); balance after: about 38 credits on Plus. This session's network policy refuses
  Higgsfield's file host (d8j0ntlcm91z4.cloudfront.net), so the clips cannot be checked or mixed into videos here.
  Do not fetch them any other way: mixing AI shots needs the owner to allow that host, or another decision from him.
- Nov 17 22:10 PT: the owner asked for "a couple samples of gulf voice". Sent three Saudi (white dialect) ElevenLabs
  library voices reading five wind-tower lines in Saudi dialect (kit/series/sample_gulf_a/b/c_lines_ar_sa.txt, Make
  voices with the voice input, eleven_multilingual_v2): 1 Mansour 5HAezIQAaoSgJypcI0NP, 2 Raed lBgZD85rJJVmqahd7yzK,
  3 Adam iw6tHUyMo0UfbjntW0h3. 31-33 s for 71 words (about 2.2 words/s), check_ar_voice 1-7% per line, no weak lines,
  qaf read as "g". Library voices work with the API key directly on his paid plan. About 1,200 credits. Waiting for
  his pick; voices.yml stays on the Egyptian voice until he says. Saudi frames, as in Seasons 1-2: "لو ...، مبروك، كذا
  سويت لك ..." / "بس قبل لا ...، تابعني، لأن الجاي بنبني ..." / "ومبروك، كذا سويت لك ... بيدك".
- Nov 17 22:15 PT: the owner picked Gulf voice 1 (Mansour 5HAezIQAaoSgJypcI0NP). A/B test set up: voices.yml ar_alt
  (Saudi dialect, kits list) + make_voices.py uses it for kits listed there; LINEUP.md rule: odd builds from 41 get
  Mansour with a Saudi script, even builds stay Egyptian (IES4nrmZdUBHByLBde0P). Builds 37-40 are unchanged. Decision on
  Dec 1: compare Arabic views per voice (metrics.json), keep the winner. Record each voice per build in performance doc.
- The two run prompts (last changed Nov 17 ~21:40 PT) were written before the Arabic A/B test and name only the
  Egyptian and Jordanian frames. Follow LINEUP.md and voices.yml `ar_alt` anyway: every odd build from 41 gets a Saudi
  script and Mansour (add the kit to ar_alt.kits and push before its voice is made); even builds stay Egyptian.
  (Changing a scheduled task's prompt needs the owner's OK in a chat turn; a scheduled run cannot do it.)

## Nov 18 2026 (midday run, 11:23 PT): 40 Panama Canal locks, 41 Dutch storm barrier, 42 Venice (first six-a-day day)
- TODAY Nov 18 PT, TOMORROW Thu Nov 19 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT before
  the push). PST from Nov 1: 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; 06:00 / 08:30 / 11:00 PT = 14:00Z /
  16:30Z / 19:00Z.
- Status 19:26Z: Arabic 35-36 (00:30, 03:00 PT) and English 37-38 (06:00, 10:00 PT) all live; Arabic 37 Instagram and
  YouTube live, its TikTok "potential spam" at 17:00Z -> requeued to 02:00Z Nov 19 (18:00 PT Nov 18): 3 h after Arabic
  39's TikTok (23:00Z), 6 h before Arabic 40's (08:00Z). The evening run's step 0 should see it "sent".
- Pages: retired ep22-ep24 (all sent): media/ 609 -> 507 MB before today's six videos (about 105 MB). Next: ep25-ep27.
- A/B test: 41 is odd -> `barrier` added to voices.yml ar_alt.kits (Mansour, Saudi script). scripts/produce.py now
  applies ar_alt too (before, any Arabic voice produce.py had to make, or a `fix` run, used the Egyptian voice).
- Voices: Easton 66.41 / 64.93 / 66.26 s (227 / 232 / 225 words; Venice was 67.02 s at 228 words, trimmed and remade).
  ElevenLabs (one take each, 961 + 868 + 920 characters): Egyptian panama 71.57 s (166 words) and venice 68.68 s
  (165), Mansour barrier 68.63 s (155 words). All three hit make_vo_eleven's 12% speed-up cap (tempo 1.12): Mansour
  reads about 2.0 words/s, so keep Saudi scripts near 145-150 words; Egyptian 165 words lands at 69-72 s.
- Whisper small on the first English voices misheard "riverbed" (river but), "tonnes an arm" (tons in arm), "rots"
  (rods) and "Istrian" (history and): reworded ("to the bottom", "per arm", "goes rotten", "hard white stone").
  check_ar_voice: no weak lines; the Saudi lines over 10% (barrier 9 and 12) are digits only (Whisper writes numbers).
- Scenes: panama.py (canal = side view of the staircase, levels(u) gives every chamber's water and the ship for climb
  progress u 0..3, gate_closed(); map of the Americas with the long way round; dam; lock = one chamber in section with
  the culvert, floor holes, a crossed-out pump and a bath duck; gate = one leaf = 400 cars, x-ray hollow cells, then the
  two leaves from above closing into a V; mules = top view, ship_top(), mule()); barrier.py (river/dam/docks from above:
  arm_pose(swing) turns each arm 90 degrees about its ball joint J, gate_arm() draws truss + curved gate; surge and sink
  in section; tag: riders on old bikes in English, the dallah and the desert in Arabic); venice.py (city cut open:
  palaces on pile forests, tree() flips into a pile, the Rialto arch, carbody() -> gondola; mud with the drop-weight
  rig and singing crew; deep with the rock far below and the spiral of pile heads from above; rot; wall with bricks
  that soak up salt, sawn piles, boards and the stone band; cafe with the folded napkin).
- Lessons: Track.to(t, v, dur): dur is the length of the move; dur 0 jumps (the first hook climb sat still).
  v2 has no splash(): use splash() from v2set (v2_base imports it). Bright yellow facades bloom white in v2's Post:
  keep big flat areas mid-tone (Venice facades were darkened). A glyph like the subscript 2 or an arrow may be missing
  in Poppins: write "O2", avoid arrows.
- Produce: one slug per run as each scene was ready (40 at 20:21Z, 41 at 20:28Z, 42 at 20:35Z).
- Videos: 40 EN 69.5 s / AR 74.7 s, 41 EN 68.0 / AR 71.7 (Mansour), 42 EN 69.4 / AR 71.8; -14 LUFS, peaks -1.7 to
  -2.2 dBFS, covers in. Whisper small on the English mixes: number formats, plus Easton's "in dry docks" -> "and dry
  docks" and "gate bobs" -> "gatebods" in 41 (captions carry the words; left as is). All 18 targets "scheduled" for
  Thu Nov 19 PT (state/ep40-42 checked by turning every dueAt back into PT).
- Arabic 38 TikTok got "potential spam" at 20:00Z: requeued to 05:00Z Nov 19 (21:00 PT Nov 18), 3 h from Arabic 37's
  requeue (02:00Z) and 40's (08:00Z). Arabic TikTok is refusing about one post a day: keep 3 h between Arabic TikToks.

## Nov 18 2026 (evening run, 18:37 PT): 43 Great Wall of China, 44 Omani falaj, 45 Machu Picchu (for Thu Nov 19)
- TODAY Nov 18 PT, TOMORROW Thu Nov 19 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT before the
  push). PST: Arabic 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 19; English 13:30 / 16:00 / 18:30 PT =
  21:30Z Nov 19 / 00:00Z / 02:30Z Nov 20.
- Status 02:40Z: English 37-39 all live; Arabic 35-36 and 37-39 Instagram + YouTube live. Arabic TikTok refused all three
  of the day ("potential spam": 37 twice, 38, 39). 38 waits for 05:00Z Nov 19; 37 and 39 requeued to 02:00Z and 05:00Z
  Nov 20 (one requeue call can carry several slug=time pairs). With seven Arabic TikToks a day from Nov 19 (05, 08, 11,
  14, 17, 20, 23Z) the only 3-hour gaps left are at night UTC: put refused Arabic TikToks at 02:00Z / 05:00Z.
- Pages: retired ep25-ep27 (all sent): media/ 619 -> 515 MB before tonight's videos. Next to retire: ep28-ep30.
- A/B test: 43 and 45 are odd -> `greatwall` and `machupicchu` added to voices.yml ar_alt.kits (Mansour, Saudi scripts);
  44 falaj is Egyptian.
- Voices: Easton 64.6 / 65.6 / 70.1 s at first (226 / 224 / 226 words): Machu Picchu was too long (the name, Pachacuti,
  "fourteen fifty"); trimmed to 215 words -> 65.8 s. Whisper small then caught "Ming" -> "main" (twice, even as "the Ming
  dynasty": now "Centuries later, it's rebuilt in brick"), "in sight of" -> "inside of" (now "that can see each other"),
  "so gently sloped" -> "slope", "wells sixty" -> "while 60", "so well hidden" -> "so while hidden". English remakes are
  free: langs=en force=true. Final: greatwall 65.2 s, falaj 65.5 s, machupicchu 65.8 s.
  ElevenLabs one take each (Arabic): Mansour greatwall 66.0 s (157 words, tempo 1.04: faster than barrier), Egyptian falaj
  68.6 s (168 words, 1.12 cap), Mansour machupicchu 68.5 s (159 words, 1.12 cap). check_ar_voice: no weak lines except
  the digit lines (greatwall 12 at 34%, falaj 12 at 31%); "ماتشو بيتشو" is heard as "ما تشو بيتشو"-like (name only).
- A Make voices run hung 20+ minutes in apt-get ("ffmpeg and the libraries Skia needs"): cancel it and dispatch again.
- Scenes (all three on v2_base, look 2):
  - greatwall.py (ridge, plain, gobi, mortar, beacon, chat): crest(x, seed) sine crests for three parallax ranges,
    wall_on(c, fn, x0, x1, u) draws a wall along any crest function (band, lit walkway, merlons, shadow), tower() with
    arched windows and a beacon fire, smoke_col() = v2.smoke columns (n columns for "five smokes"), horse() galloping
    rider with banner (rear for the cliff), house_cn(), tent(), bowl() of rice soup, earth_globe() with a >180 degree
    arc, wok(), crystals() magnifier (loose vs packed), phone_chat() for the tag, wolf_icon(). The beacon relay timing
    adapts (dt_relay) so the last tower lights before "one smoke".
  - falaj.py (oasis, section, dig, aerial, share, bath): channel() side view of the stone channel with a flow front,
    mouth(), mudhouse(), fort_tower(), section with surf(x) plain + aquifer band + mother well + tunnel_pts() and
    windtower.flow() for the water, dig set with pick_digger() + timer() + lit shafts + windlass()/basket(), an aerial
    set (dotted line of shaft mounds + plane), share set with gates that open one at a time + sundial() + night stars,
    door_queue() for the tag (bathroom at 7 a.m.). Imports palm (pyramid), flow/sun/heat_lines/arrow/plug_off
    (windtower), pump (panama).
  - machupicchu.py (city, slope, layers, water, quake, stones, ac): huayna() peak, front_terraces() = the terraced slope
    seen from the front (grey wall bands + green steps, widening downward) - this is what makes it read as Machu Picchu;
    side-view terraces did not show at all. house() stone houses with a side face, trapezoid door, thatched gable.
    gauge() rain tube with a person for scale, helmet() for "the Spanish never found it", ashlar_stones() polygons,
    a trapezoid doorway, window_ac() + facade() for the tag.
- Framing lessons tonight: put the ground at screen y ~1000-1150 (camera cy so that (0 - cy) * z + 960 lands there),
  never in 1240-1420; when a section diagram is wider than the frame, pan along it (well -> village -> wide) instead of
  zooming out to 0.4; fill everything under a close-up set (a sky gradient left under a wall shows a bright band).
- falaj's first produce run was cancelled to render it again with a closer closer shot (bigger channel on the cover).
- Machu Picchu was rendered three times: the hook's "knife-edge" came out as "9th edge" in Whisper small on the mix.
  Moving the whoosh and lowering the rain hiss (-10 -> -20 dB) did not change Whisper small (the voice alone reads
  right, CI's base.en reads the final mix right): Easton's "knife" is just borderline. Accepted; the caption shows
  KNIFE-EDGE. make.py <scene> <vo prefix> <out> audio builds only the mix locally: test effect changes that way first.
- Final videos: 43 EN 68.3 / AR 69.1 s, 44 EN 68.6 / AR 71.7 s, 45 EN 68.9 / AR 71.5 s; -14 LUFS, peaks -1.7 to -2.6
  dBFS, covers in. ElevenLabs (MCP account_get_usage, 04:36Z): still Creator, 62,444 of 127,949 used, reset Dec 12; at
  about 5,400 a day (six Arabic voices) it lasts until about Dec 1.

## Nov 19 2026 (midday run, 11:23 PT): 46 Aswan High Dam, 47 igloo, 48 Moroccan riad (for Fri Nov 20)
- TODAY Nov 19 PT, TOMORROW Fri Nov 20 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT before the
  push). PST: Arabic 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; English 06:00 / 08:30 / 11:00 PT = 14:00Z /
  16:30Z / 19:00Z Nov 20.
- **YOUTUBE: Buffer now takes only 2 posts a day per YouTube channel.** New on Nov 19 (between 08:00Z and 11:00Z):
  Arabic YouTube 41, 42, 43 failed at post time with "The daily posting limit for this channel has been reached!", and
  requeue answers "You have already scheduled the maximum number of posts YouTube allows in a day (2)". New tool:
  tools.yml cmd=limits (scripts/limits.py) prints Buffer's dailyPostingLimits per channel for today and the next two
  days: YouTube 2, TikTok 25, Instagram 50 a day; the day is the channel's time zone (all six are America/Los_Angeles),
  and it counts scheduled + sent posts of that PT day. Six builds a day cannot all reach YouTube.
  Rule until the owner decides: each run gives YouTube to ONE build per language per day, its FIRST build (midday: EN
  06:00 / AR 00:00 PT; evening: EN 13:30 / AR 09:00 PT); its other two post files carry
  `hold: [en.youtube, ar.youtube]`. Before requeueing any YouTube post, run cmd=limits and pick a PT day with room.
  Nov 19 PT has four English YouTube posts queued (43 13:30, 44 16:00, 42 19:12, 41 20:58 PT): two will fail (if
  Buffer counts the day's sent + scheduled, 43 and 44 fail and 42 / 41 go out). Arabic 45 (15:00 PT) should go out
  (only 40 sent that day). EN 40 / 45 and AR 41-44 YouTube stay failed (no free day); the owner was told.
- Today's posts (status 19:28Z): English Instagram 40, 41, 42, 44 and English TikTok 40, 43, 44, 45 went out early
  at 05:40-05:43Z (21:40 PT Nov 18). No workflow of ours ran then (post 05:09Z, status 07:31Z): most likely "share now"
  in Buffer. English YouTube 40 and 45 failed "unknown error" at 07:25Z; English YouTube 41 and 42 were moved in Buffer
  to 03:12Z / 04:58Z Nov 20. Arabic 40, 41 live except 41's YouTube; Arabic TikTok 42 (14:00Z) and 43 (17:00Z)
  "potential spam" -> requeued to 01:30Z and 04:00Z Nov 21 (the 3-hour grid of Nov 20 is full). Status 21:09Z: Arabic
  44 Instagram live, its TikTok "potential spam" (20:00Z) -> requeued to 06:00Z Nov 21 (22:00 PT Nov 20), its YouTube
  failed on the daily limit with only 40 sent that day: Buffer counts sent + still-scheduled posts of the day at post
  time, so on a day with more than 2 queued the EARLIER ones fail. Arabic 45 at 15:00 PT, English 43-45 at 13:30 /
  16:00 / 18:30 PT. Next free Arabic TikTok gap 2 h from the others: after 23:00Z Nov 21 (the evening run of Nov 20
  fills 17:00 / 20:00 / 23:00Z).
- Pages: retired ep28-ep30 (all 18 sent): media/ 629 -> 520 MB before today's six videos. Next: ep31-ep33.
- A/B test: 47 is odd -> `igloo` in voices.yml ar_alt.kits (Mansour, Saudi script); 46 and 48 Egyptian.
- Voices: Easton aswan 65.69 s (226 words), igloo 63.99 s (229), riad 64.88 s (231). ElevenLabs one take each:
  Egyptian aswan 66.0 s (164 words, 863 characters), Mansour igloo 66.0 s (159 words, tempo 1.075, 825 characters),
  Egyptian riad 67.6 s (164 words). check_ar_voice: no weak lines (max 21%, the number lines).
- Whisper small heard Easton's "riad" as "riot" (riad lines 1 and 13, igloo line 10). tools/make_vo.py now has a SAY
  map (riad -> "ree-ahd") used only for the text sent to Easton; captions and the json keep the script's spelling.
  English remade free for igloo and riad (langs=en force=true): Whisper now writes "re aid" / "riyadh" (the right
  sound). Add a word to SAY whenever Easton says a name wrong.
- Scenes (all v2 look 2):
  - aswan.py (valley, section, divert, temple, shower): valley = raised view upstream, lake_half(y) with the inlets of
    the shore, up_half / dn_half for the river, mini_pyramid() x17 in two rows for the hook, the dam face with stepped
    berms, crest road + lamps, power house and outflow, flood (mud colour, houses half under) / dry (cracks, a thread
    of water) states, months() bars panel (all in summer -> every month), pylons at dusk; section = the hill of rock
    and sand with along() seepage paths stopped by the clay core and the cement curtain; divert = from above, a dump
    truck whose rocks are swept away, blasts along CHAN, water in the channel, a rock barrier; temple = facade() with
    statue() (the head drawn 1.35x about the neck; the second colossus broken, its head at its feet), cut lines,
    lifted 300 with cranes while the water rises; shower_guy() for the tag.
  - igloo.py (tundra, wind, blocks, build, cut, tag): aurora() curtains, blizzard(), igloo_outside() with spiral
    seams, the tunnel and warm light, a cutaway (interior() clipped to the dome) for the hook, hood_person() parka,
    magnifier() of snow grains, jacket_icon(), the spiral build with a key block, shell() of the wall in section with
    an ice glaze, lamp() qulliq, the trench where cold air pools; tag EN mom with a jacket, AR a Saudi man in a red
    shemagh who puts on the farwa (fur_cloak()) by a fire with the dallah (from barrier.py) at 20 degrees.
  - riad.py (court, city, section, wall, door, fez, tag): courtyard() front view (far wall arches, cedar gallery,
    green roof tiles, zellige_band() / zellige_star() laid piece by piece, perspective floor, orange trees,
    fountain()), facade() halves that slide shut and open, roofs() of the medina from above with shadows and green
    courtyards, donkey(), the house in section growing taller / narrower with the sun's shaft and cool night air, the
    wall that melts in rain then lime plaster + stone + black soap + beading water, the entrance from above (sight line
    stopped by the bent corridor), the neighbour with binoculars for the tag ("PASTA AGAIN?" / "ملوخية تاني؟").
- Lessons: skia Path.getLastPt() returns a bool in this binding (keep your own last point). Light snow, white domes,
  light floors and plaster bloom to pure white in v2's Post: keep them mid-tone (snow #AFC3DA..#5A7396, dome
  #DCE6F2..#6E88A8, riad floor #BFA984..#B59F78, rooms #CDB08A). draw.P takes 6-digit hex plus an alpha, not
  "#RRGGBBAA". In a shell, `cd X && (A) & (B) &` puts the cd in A's background shell only: start background chains
  after a plain `cd X;`. The riad's fountain sat behind the cover's name block (y 1227+): the closer camera was moved
  so the subject's key part sits above y 1200.
- Final: aswan EN 68.8 s / AR 69.1 s, igloo EN 67.1 s / AR 69.1 s (Mansour), riad EN 68.0 s / AR 70.7 s; all -14 LUFS,
  peaks -1.8 to -2.4 dBFS, covers in. Whisper small on the English mixes: number formats, riad -> "riyade" / "re aid"
  (the respelling), zellige -> "zelage"; nothing else. Credits 863 + 825 + 918 characters. 46 posts to all six targets;
  47 and 48 hold YouTube (four targets each).

## Nov 19 2026 (evening run, 18:37 PT): 49 Hagia Sophia's dome, 50 Korean heated floor, 51 Burj Al Arab (for Fri Nov 20)
- TODAY Nov 19 PT, TOMORROW Fri Nov 20 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT before the
  push). PST: Arabic 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 20; English 13:30 / 16:00 / 18:30 PT =
  21:30Z Nov 20 / 00:00Z / 02:30Z Nov 21.
- Status 02:42Z (Nov 19 PT, the first six-a-day day): Arabic Instagram 40-45 all six live at their slots; Arabic TikTok
  only 40 and 41 (42, 43, 44 wait for 01:30Z / 04:00Z / 06:00Z Nov 21; 45 refused at 23:00Z); Arabic YouTube only 40.
  English Instagram + TikTok of all six live, but eight of those twelve went out at 21:40 PT Nov 18 (not our runs, most
  likely "share now" in Buffer); English YouTube only 43 so far (40 and 45 "unknown error" at 23:25 PT Nov 18, 44 the
  daily limit at 16:00 PT; 41 and 42 still queued for 20:58 / 19:12 PT Nov 19 and will probably fail).
- **Buffer counts FAILED YouTube posts toward the day's 2**: Arabic 45's YouTube (15:00 PT) failed on the daily limit
  with only 40 sent that day, after 41-44 had failed. So a failed YouTube post uses up its day's slot: never requeue a
  YouTube post onto a PT day that already has two YouTube posts sent, scheduled OR failed (check with cmd=limits).
- Requeued: Arabic TikTok 37 (third refusal, 02:00Z) and 45 (23:00Z) to 01:30Z and 04:30Z Nov 22 (17:30 / 20:30 PT
  Nov 21): the 3-hour grid of Nov 20-21 UTC is full, these are the first gaps 2 h from every other Arabic TikTok. The
  failed YouTube posts (EN 40, 44, 45; AR 41-45) stay failed: no PT day has room while each run keeps its YouTube slot.
- Metrics 02:51Z: 157,183 views (+16,139). Arabic YouTube woke up (car 1,159, phone 1,029, wind tower 988, pyramid
  536); the pagoda is the best Arabic Instagram post of Season 3 (1,588, 46% watched). Doc updated.
- Pages: retired ep31-ep33 (all 18 sent): media/ 634 -> 527 MB before tonight's six videos. Next to retire: ep34-ep36.
- A/B test: 49 and 51 are odd -> `hagiasophia` and `burjalarab` in voices.yml ar_alt.kits (Mansour, Saudi scripts);
  50 ondol is Egyptian.
- Voices (one take each): Easton hagiasophia 66.50 s (229 words), ondol 65.99 s (230), burjalarab 63.25 s (228).
  ElevenLabs: Mansour hagiasophia 72.57 s (163 words, 872 characters), Egyptian ondol 70.35 s (168 words, 930),
  Mansour burjalarab 66.03 s (155 words, 815); all three at the 1.12 speed-up cap. Mansour at 163 words is near the top:
  keep Saudi scripts at 150-160 words. Whisper small on the English voices: number formats, its/it's, here/hear,
  Easton's "shaped like" -> "shape like"; "Hagia Sophia's" and "Burj Al Arab" come out right. check_ar_voice: no weak
  lines (max 29%, the digit line). The voice runs took 5-8 minutes each, the three in parallel.
- ElevenLabs (MCP account_get_usage 04:15Z): still Creator, 69,490 of 127,949 used, reset Dec 12; at about 5,400 a
  day it lasts until about Dec 1 (the Pro upgrade has not happened yet).
- Scenes (all v2 look 2):
  - hagiasophia.py (hall, pend, frame, city, tag): hall() = the building cut through its middle (section mass, aisle
    arcades with green marble columns, the far tympanum with three rows of windows, gold spandrels, the window band
    with win_x() for the far half's 20 windows, the dome's inner far half with ribs as projected meridians, gold that
    spreads from the crown, cracks, `lift` to float it, sun beams with an additive paint Padd()). pend = a real 3D
    pendentive diagram: p3() orthographic projection (yaw 32, pitch 24), pier3(), arch3() in the planes x = +-A3 /
    z = +-A3, pend3(k) = the sphere patch between two arches filled from the corner up (the horizontal section at
    height hk is an arc of radius sqrt(2A^2 - hk^2)), ring3(), dome3() (upper half circle + front half of the ring's
    ellipse); a round drum morphs into a square box with red corners; emperor() with a crown. frame() = the dome on two
    piers in section: piers that tip out (lean), half domes sliding in, buttresses hugging the piers, the first dome
    breaking into falling chunks with dust, a dashed ghost of the old profile; bricks_mag() = a magnifier with mortar as
    thick as the bricks swaying. exterior() = the south elevation (body, exedrae, half domes, tympanum, buttresses,
    drum with windows, lead dome with ribs, four minarets) for the stat, closer and cover. Tag: phone() from phone.py
    slides off a couch and cracks (crack_snd from humanoid.py).
  - ondol.py (house, winter, plan, layers, room, city, tag): hanok() = the house in section (sunken kitchen, stove with
    the rice pot and fire(), the room's layered floor: flues with stone supports, stones, clay, oiled paper, a warm
    glow; the pit and chimney; a tiled roof with snow); smoke_dash() = moving dashes along a smoothed path (dash phase
    from t); plan = the floor's underside from above with a heat-map grid (heat()), one channel vs rows of channels,
    stone_slab() laid one by one; layers = section close-up with clock(), battery(), sleeper(); room = front view, the
    oiled paper laid strip by strip with a shine sweep and a wipe; city = tower_block() cut open with red pipes, a pan
    to an American house; tag EN: dad in sunglasses guarding a thermostat inside a vault door with lasers; AR: the
    barefoot kid on cold tiles and mom (phone.mom) with a slipper, bubble "البس الشبشب!" (different visual per language).
  - burjalarab.py (coast, island, piles, shore, sail, tag): burj() = the hotel from the side (the sail's curve is a
    quadratic, the body with floors, the fabric band, a two-leg steel exoskeleton with X bracing, the restaurant pod, a
    cantilevered helipad with two tennis players), island(), skyline() drawn far away (scaled 0.42, with the tallest
    tower), sea_band(), wave(), hexagon() armour blocks, saudi_man() (thobe, red shemagh, agal), shampoo(). The section
    sets work in screen space. Tag EN: tiny shampoo bottles filling a suitcase in a gold room; AR: the uncle at his door,
    "فندق؟! وبيتي وش فيه؟" (the third "فندق" of the line, found with self.w(..., nth=2)).
- Lessons: bik.draw.P() takes no blend mode: build the paint and call setBlendMode(PLUS). Arabic stat cards: the big
  value stays digits only and the unit goes in the small Arabic label ("55" + "متر علو", not "55 m"; the first ep49
  render was cancelled to fix it). Bright flat areas bloom (snow ground #B9C9DE, gold-leaf walls, white tiles in a
  tag): keep them mid-tone (snow #8DA2C0..#4E6488). A frame-wide darkening belongs in screen space (a world rect shows
  its edges when the camera moves). Where two shapes meet along a slope (sand and sea), build the second from the
  first one's edge or the sky shows through the gap. A far skyline drawn at full scale looks like it stands next to the
  subject: scale it down.
- Produce: one slug per run as each scene was ready (49 at 03:33Z, after a 1-minute cancelled run; 50 at 03:51Z; 51 at
  04:07Z), about 25 minutes each.
- Final videos: hagiasophia EN 69.6 s / AR 75.7 s, ondol EN 69.1 s / AR 73.4 s, burjalarab EN 66.4 s / AR 69.1 s; all
  -14 LUFS, peaks -1.8 to -2.6 dBFS, covers in and inside the grid crop. Whisper small on the English mixes: number
  formats and homophones only (49 "in mortar" -> "and mortar", 51 "sail" -> "sale", "two tennis" -> "to tennis").
  Local scratch tools for this (not in the repo): Whisper small line by line on a voice json + wav, and on the mp4's
  16 kHz audio cut by Timeline(vo_json, LABELS, lead=0.5, pause=0.6, tail=2.0).s/e per line.
- Posts: 49 all six targets "scheduled" (YouTube at EN 13:30 / AR 09:00 PT Nov 20, this run's slot); 50 and 51 hold
  YouTube; their English Instagram + TikTok and Arabic Instagram are "scheduled" at 16:00 / 18:30 PT and 12:00 / 15:00
  PT. **Their Arabic TikToks "wait": the Arabic TikTok channel already had 10 posts queued** (39 at 05:00Z, 46-49 on
  Nov 20, the requeued 42-44 on Nov 21 and 37, 45 on Nov 22; config.yml queue_limit 10). post.py adds a waiting
  target only when post.yml runs again (a push to posts/ or media/, or a dispatch), so a check-in of this session at
  08:20Z Nov 20 (send_later, trig_01KpU6SFMYCu3dFe1NrAWrm1) dispatches post.yml once 39 and 46 have left the queue.
  If state/ep50-ondol.json or state/ep51-burjalarab.json still has no ar.tiktok when the midday run of Nov 20 starts,
  that run should dispatch post.yml first (before 20:00Z) and requeue whichever time has already passed. With
  refusals being requeued 1-2 days out, the Arabic TikTok queue will keep hitting 10: from now on, check
  state/last-run.md for "waits" after every post push.
- Resolved Nov 20 08:24Z: ep50's Arabic TikTok was added by the 05:30Z post run (started by the config push), ep51's by
  the check-in's post.yml dispatch; both "scheduled" (12:00 and 15:00 PT Nov 20). Arabic TikTok 39 (05:00Z) and 46
  (08:00Z) went out first try.
- Nov 19 21:13 PT: owner chose "option 1" for YouTube: 2 builds a day per channel get YouTube, the other 4 are held
  (rule in LINEUP.md). Builds 46 and 49 already carry YouTube for Nov 20, 47/48/50/51 hold it; failed YouTube posts stay failed.
- Nov 19 21:18 PT, the owner: "Let's start mention at the end, follow us on YouTube for more videos and give it the
  @congratsengineer and the other one", and asked for a deep check of the money plan ("I need 10 million views and 1000
  subscriber ... are we going to the right path ... in a couple months maybe we'll start making money"). Done / found:
  - config.yml cta: English default (Instagram + TikTok) and Arabic Instagram now end with a second line "Follow us on
    YouTube for more builds: @congratsengineer" / "وتابعنا على يوتيوب لفيديوهات أكثر: @kef.tenbeni" (the handles are the
    same on all three apps per the owner; the YouTube pages could not be opened from this session to confirm). Arabic
    TikTok left out for now (potential-spam refusals); he was told. Applies to posts created from now on (52+);
    posts already in Buffer (46-51) keep their captions. Checked with caption_for on ep51: no issues on any platform.
  - **The 2-a-day YouTube limit is Buffer's FREE plan** (support.buffer.com daily posting limits: YouTube Shorts free 2,
    paid 100 with a verified email). Essentials is $6 a channel a month ($5 yearly), 3 channels per account = $18, both
    accounts $36; it also removes the 10-scheduled-posts cap. Not bought: our own numbers say 2-3 YouTube posts a day get
    ~1,000 views each while the bulk days got a median of 11, so more YouTube posts a day is not the lever. His call.
  - Money rules checked Nov 19 2026 (details + sources in the project doc claude/build-it-money-plan.md): YouTube ads =
    1,000 subs + 10M Shorts views / 90 days or 4,000 watch hours / 12 months; **from Feb 1 2027 new channels need 20M /
    90 days or 8,000 hours, and Shorts ads pay only channels holding 10M / 90 days**. YouTube's July 2026 "inauthentic
    content" clarification names template-based, AI-heavy, near-identical videos made in volume as not monetizable.
    TikTok Creator Rewards: 10k followers + 100k views / 30 days, videos over 1 minute, 8 countries (no Arab country),
    about $0.40-1.00 per 1,000 qualified views. Instagram: no per-view pay.
  - Where we are (metrics 02:51Z Nov 20): EN YouTube about 2,000 views a day against 111,000 a day needed (~55x), AR
    YouTube about 800 a day; EN TikTok 26,195 views in 10 days; EN Instagram 77,586 (half of all 157,183). Follower and
    subscriber counts are unknown here (Buffer gives none); asked him for the six numbers.
  - Told him: payouts in a couple of months are unlikely at this pace; proposed 3 builds a day again with the effort
    going into the first seconds, English TikTok + English YouTube as the money targets, and one long YouTube
    compilation a week (watch hours, long-form ad rates). WAITING for his yes/no: do not change the pace until he answers.
  - The config.yml push (05:28Z Nov 20) started post.yml, as any config.yml push does: it scheduled 50's waiting Arabic
    TikTok (20:00Z Nov 20) because the queue had one free place; 51's Arabic TikTok still waits (10 queued). Nothing
    else changed. The money plan is saved as the project doc claude/build-it-money-plan.md.
- Nov 19 22:15 PT, the owner: "What the next strategy to post longer videos that entertaining on YouTube plus other
  social media". PROPOSED (not started, waiting for his go; the daily runs change nothing):
  - "One story, three sizes": the daily 65 s build stays; twice a week a vertical 3-minute "trilogy" (three builds that
    beat one problem, one hook, no repeated intros or follow lines) for Instagram, TikTok and YouTube Shorts; once a
    week a 9-10 minute HORIZONTAL YouTube episode (eight builds as one adventure, new hook + linking lines + a running
    joke and counter, the vertical animation in the middle with a designed side panel).
  - Why these lengths (checked Nov 19 2026): YouTube treats vertical/square up to 3:00 as a Short and Shorts time never
    counts toward watch hours; 16:9 is a regular video at any length; mid-roll ads need 8:00+. Instagram allows 20-minute
    Reels but recommends only up to 3 minutes to non-followers (Buffer study: 90 s to 3 min reach best). TikTok: 60 s+
    gets more reach and is the floor for Creator Rewards; uploads up to 60 minutes. A plain stitch of Shorts adds
    nothing under YouTube's reuse rule: the long video must be a new story.
  - Buffer posts only Shorts to YouTube: a long video needs a YouTube Studio upload (the owner, or his Chrome).
  - First samples offered, English, private until he has watched them: trilogy "3 ways people beat the desert with no
    electricity" (37 wind tower, 44 falaj, 48 riad) and episode "No engines: build 8 wonders anyway" (36 pyramid, 38
    Petra, 39 pagoda, 42 Venice, 43 Great Wall, 44 falaj, 45 Machu Picchu, 49 Hagia Sophia). All are in media/; older
    builds are in git history (the clone is not shallow). The mixes have no music bed, so lines can be cut cleanly.

## Nov 20 2026 (midday run, 11:23 PT): 52 Palm Jumeirah, 53 refrigerator, 54 Eiffel Tower (for Sat Nov 21)
- TODAY Nov 20 PT, TOMORROW Sat Nov 21 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT before the
  push). PST: Arabic 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; English 06:00 / 08:30 / 11:00 PT = 14:00Z /
  16:30Z / 19:00Z Nov 21.
- Status 19:29Z (Nov 20 PT, builds 46-51): 46-48 English Instagram + TikTok live; 46 Arabic all three live; 47 all four
  live; 48 Arabic Instagram "an issue with the media attached" (14:00Z) -> requeued to 21:00Z Nov 20, and its Arabic
  TikTok "potential spam" -> 01:30Z Nov 23; 49 Arabic Instagram + YouTube live, its TikTok "potential spam" (17:00Z) ->
  04:30Z Nov 23. Status 20:27Z: 50 Arabic Instagram live, its TikTok "potential spam" (20:00Z) -> 21:00Z Nov 20
  (exactly 2 h before 51's 23:00Z). The only 2-hour gaps left in the Arabic TikTok grid are at night UTC after the
  23:00Z slot (01:30Z / 04:30Z the next day), already used through Nov 23 UTC.
- **English YouTube 46 (06:00 PT Nov 20) failed on the daily limit although Nov 20 PT had only 46 and 49 queued.**
  The English channel had 42 sent at 03:12Z and 40/41/44/45 failed at 04:59Z, all on Nov 20 UTC (19:12-20:59 PT Nov 19).
  So Buffer's 2-a-day YouTube count is NOT the PT day. 49's English YouTube (21:30Z Nov 20) will probably fail the same
  way. [Corrected by the 23:30Z check-in at the end of this section: the count is 2 SENT posts in a rolling 24 h,
  failed posts do not count, and the evening run's English YouTube must NOT be its 13:30 PT build.] This run's YouTube
  posts: EN 19:00Z, AR 14:00Z Nov 21.
- Pages: retired ep34-ep36 (all 18 sent): media/ 636 -> 549 MB before today's six videos (about 128 MB). Next: ep37-ep39
  (37's Arabic TikTok waits for 01:30Z Nov 22: retire 37 only after it is sent).
- A/B test: 53 is odd -> `fridge` in voices.yml ar_alt.kits (Mansour, Saudi script); 52 and 54 Egyptian.
- YouTube slot: given to 54 the Eiffel Tower (the strongest topic of the three, as the performance doc asks), not to the
  first build: 52 and 53 carry `hold: [en.youtube, ar.youtube]`; 54 posts YouTube at EN 11:00 / AR 06:00 PT.
- Voices: Easton palmjumeirah 63.29 s (227 words), fridge 64.21 s (228), eiffel 67.20 s at first (229 words, many
  numbers) -> trimmed to 223 words, 66.08 s. Whisper small heard "seabed" as "sieved" and "tide" as "tie": reworded
  ("sea floor", "fresh sea water flows in") and English remade free. "Jumeirah" comes out as "Jumira" / "you mirror"
  (name only; the caption carries it). ElevenLabs (one take each): Egyptian palmjumeirah 66.0 s (165 words), Mansour
  fridge 66.0 s (156 words), Egyptian eiffel 70.6 s (165 words). check_ar_voice: fridge line 8 "للحين مضغوط" was 20%
  (heard "الحمد غوط"), rewritten "بس هذا السائل للحين تحت ضغط قوي" -> 6% (one line remade); everything else under 22%.
- Research: WebSearch here returns only titles and links (no page text), and agents are not allowed, so facts were
  checked against result titles (toureiffel.paris "Why does the Eiffel Tower change size?", the 15 cm summer growth,
  compressed-air caissons in Google Arts & Culture, Scientific American on the Einstein-Szilard refrigerators, the
  magnetic door seal patent) plus well-documented figures (Palm: 94 million m3 of sand, 7 million t of rock, 11 km
  crescent, 16 fronds, rainbowing, vibro-compaction, two gaps; Eiffel: 18,038 parts, 2.5 million rivets, 57 m first
  floor, 60 t of paint in three shades, 20-year permit; melted = 7,300 t / 7.87 t/m3 / 125 m x 125 m = 5.9 cm).
- Scenes (all v2 look 2):
  - palmjumeirah.py (top, coast, plan, sand, storm, quake, tag): palm_island() draws the island from above: frond(i,
    side) gives the 16 fronds (tips on a circle), arc_pts() the crescent (closes from both ends, GAPS opens two cuts,
    boulders along the outer edge), shallow-water halos, villas_top(), towers on the trunk, the big hotel at the top,
    `dusk` for the sunset closer; sea_top()/coast_top(); dredger_top() + sand_arc() (rainbow option) for rainbowing;
    plan = blueprint with numbered fronds and glowing beach lines; quake = grains() section, soup jitter, vibro probes
    with rings, house_side(); tag = towel_person() biting a sandy sandwich.
  - fridge.py (kitchen, ice, loop, tag): LOOP = the refrigerant path (compressor -> condenser zigzag on the back ->
    capillary coil -> evaporator in the freezer -> suction line), loop_at(s) / temp_col(s) colour the dots by
    temperature; the loop set shows one part per beat (evaporator boils, compressor cutaway piston, coils with heat
    lines, two gauges, capillary) then the whole loop flowing; fridge_front() front view with the door swinging open;
    ship() with ice blocks for break1; tag: an empty lit fridge, a person staring, a spinning clock; AR adds mom (phone.mom)
    with "سكّر الثلاجة!".
  - eiffel.py (paris, wind, ground, legs, rivets, tag): eiffel() draws the tower from w_out(h) / w_in(h) (outline and the
    gap between the legs, metres x U=2.4), lattice diagonals per panel, the arch, three platforms, shades by height,
    `lit` + `sparkle` for the night closer, `solid` and `sway` for the sail; rooftops() of Paris; caisson section with an
    air hose and two diggers; legs set at zoom 3.2 with one leg low and a jack; rivets close-up (gusset plate, red-hot
    rivets cooling, forge, hammer); tag: the protest letter, the pinch photo; AR adds the aunt: "برج القاهرة أحلى!".
- Lessons: light interiors bloom white in v2's Post (fridge inside, frozen lake): keep them mid-tone (#7FA8CC..#5E86AE,
  body #8E98A6). A stat-beat camera key `.key(s("closer"), ...)` overrides the closer's own key: end the stat drift
  before the closer. Captions over a low sun wash out: keep the sun above y ~700. The Arabic TikTok queue (10) is the
  bottleneck at six builds a day plus requeues: 54's Arabic TikTok "waits" until 51 (23:00Z) leaves the queue.
- Produce: one slug per run as each scene was ready (52 at 20:05Z, 53 at 20:22Z, 54 at 20:29Z), 24-30 minutes each.
  Final videos: palmjumeirah EN 66.4 s / AR 69.1 s, fridge EN 67.3 s / AR 69.1 s (Mansour), eiffel EN 69.2 s / AR 73.7 s;
  all -14 LUFS, peaks -1.8 to -2.4 dBFS, covers in and inside the grid crop. Whisper small on the English mixes: number
  formats, "Jumeirah", "so fresh" -> "soap fresh", "in sawdust" -> "and sawdust" (captions carry the words).
- Posts (state 21:06Z): 52 and 53 four targets each "scheduled" (YouTube held), 54 five of six: its Arabic TikTok
  "waits" (queue 10). A check-in of this session at 23:20Z Nov 20 (send_later trig_011SuFGKr9sKkow9RpoeyDb4) dispatches
  post.yml once 51 (23:00Z) has left the queue; if that did not happen, the evening run's own post push adds it (its
  slot is 14:00Z Nov 21).
- 21:06Z: 48's Arabic Instagram went out on its requeue (21:00Z); 50's Arabic TikTok was refused again at 21:00Z. Its
  requeue is left to the 23:20Z check-in, AFTER post.yml has added 54's Arabic TikTok: post.py counts scheduled future
  posts against the 10, so requeueing 50 first would keep 54 waiting. Free 2-hour gaps: 01:30Z / 04:30Z Nov 24.
- 23:20Z check-in: post.yml (dispatch, state 23:25Z) put 54's Arabic TikTok on Buffer, "scheduled" for 14:00Z Nov 21
  (06:00 PT Sat): all 14 targets of 52-54 are scheduled. 51's Arabic TikTok went out at 23:01Z on its first try. 50's
  Arabic TikTok requeue (01:30Z Nov 24) was REFUSED by Buffer: "Scheduled posts limit reached. You have 10 scheduled
  posts out of 10 allowed" (Buffer's own count: an errored post does not count, putting it back does). 50 stays "error"
  and goes to the evening run: requeue it to 01:30Z Nov 24 (still free) only AFTER post.yml has put that run's own three
  Arabic TikToks (17:00Z / 20:00Z / 23:00Z Nov 21) on Buffer. The queue empties as 42 (01:30Z), 43 (04:00Z), 44
  (06:00Z), 52 (08:00Z), 53 (11:00Z) and 54 (14:00Z Nov 21) go out: at ~05:00Z there is room for two, so plan a
  check-in for the third and for 50.
- **YouTube limit, corrected: 2 SENT posts per channel in any rolling 24 h; failed posts do not count.** At about
  21:43Z the failed English YouTube posts were retried in Buffer (not by our runs): 41 went out at 21:43:50Z, 13 minutes
  after 43's send (21:30:56Z Nov 19) left its 24 h window, and 40, 44, 45, 46, 49 failed again (42 at 03:12Z and 41 in
  the window). That fits every YouTube result since the limit appeared on Nov 19 (46 at 14:00Z and 49 at 21:30Z failed
  with 43 + 42 in the window; Arabic 45 at 23:00Z Nov 19 with 39 at 23:02Z Nov 18 + 40); the UTC-day and PT-day ideas
  do not. Rule: a YouTube post at T passes only if fewer than 2 posts of that channel were SENT in the 24 h before T
  (sentAt in state/status.md, plus scheduled ones due before T); keep 15 min of margin, a post sends 0-4 min after its
  slot. For the evening run of Nov 20 (55-57): English has 41 (21:43:50Z Nov 20) and 54 (19:00Z Nov 21), so 13:30 PT
  (21:30Z) FAILS, 16:00 PT (00:00Z Nov 22) and 18:30 PT (02:30Z) pass; Arabic has 49 (17:02Z Nov 20) and 54 (14:00Z
  Nov 21), so 09:00 PT (17:00Z) FAILS, 12:00 PT (20:00Z) and 15:00 PT (23:00Z) pass. Give YouTube to its 2nd or 3rd
  build (put the strongest topic there) and hold it on the 1st. The same slot on the next day fails too (the earlier
  post is still in the window by seconds), so every run checks the rule for each YouTube slot and holds YouTube for a
  language when none of its slots passes (Sunday's midday slots all fail after 54 + the evening run's post).

## Nov 20 2026 (evening run, 18:37 PT): 55 Suez Canal, 56 escalator, 57 Sydney Opera House (for Sat Nov 21)
- TODAY Nov 20 PT, TOMORROW Sat Nov 21 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT before the
  push). PST: Arabic 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 21; English 13:30 / 16:00 / 18:30 PT =
  21:30Z Nov 21 / 00:00Z / 02:30Z Nov 22.
- Status 02:43Z (Nov 20 PT, builds 46-51): English Instagram + TikTok all six live at their slots; English YouTube 46
  and 49 failed on the 2-in-24-h limit (41 went out at 21:43Z on a retry made in Buffer). Arabic Instagram all six live
  (48 on its requeue); Arabic YouTube 46 and 49 live; Arabic TikTok 46, 47, 51 live, 48 / 49 refused and waiting for
  01:30Z / 04:30Z Nov 23, 50 refused twice ("error"), and 42's requeue (01:30Z Nov 21) was refused again ("error").
- Metrics 02:47Z: 168,374 views (+11,191). English YouTube numbers have not been refreshed by Buffer since Nov 20
  02:25Z (+0, not real); English Instagram last refreshed 19:09Z. Arabic Instagram's best day of Season 3 (+4,340:
  igloo 1,629 Mansour, Aswan 1,427, ondol 910). Six a day: English views per post less than half of the Season 3
  median (EN Instagram 809 vs 1,980, EN TikTok 65 vs 328), Arabic per post unchanged. Doc updated.
- Pages: retired ep38, ep39, ep47 (all posts sent; 37 still waits for its Arabic TikTok, 40-46 and 48-50 have failed
  YouTube or waiting/errored Arabic TikToks): media/ 669 -> 570 MB before tonight's six videos. Next: the oldest builds
  whose posts are all "sent" (51 is; 37 after 01:30Z Nov 22).
- A/B test: 55 and 57 are odd -> `suez` and `operahouse` in voices.yml ar_alt.kits (Mansour, Saudi scripts); 56
  escalator Egyptian.
- YouTube (rolling 24 h rule, checked per slot): English 13:30 PT fails (41 at 21:43:50Z Nov 20 + 54), 16:00 / 18:30
  pass; Arabic 09:00 PT fails (49 at 17:02Z Nov 20 + 54), 12:00 / 15:00 pass. YouTube went to 57 (EN 18:30, AR 15:00
  PT); 55 and 56 hold it. For the midday run of Nov 21 (Sun Nov 22 PT): English 14:00Z / 16:30Z / 19:00Z Nov 22 all have
  54 (19:00Z Nov 21, by seconds) or 57 (02:30Z Nov 22) in their window -> hold English YouTube; Arabic 08:00Z / 11:00Z /
  14:00Z Nov 22 have 54 (14:00Z Nov 21, by seconds) + 57 (23:00Z Nov 21) -> hold Arabic YouTube too.
- Voices: Easton suez 67.58 s at first (230 words) -> trimmed twice to 222 words, 66.47 s; escalator 64.04 s (231);
  operahouse 66.49 s (229). ElevenLabs one take each: Mansour suez 67.77 s (161 words, 890 characters), Egyptian
  escalator 66.37 s (165, 890), Mansour operahouse 67.70 s (159, 861); all at the 1.12 cap. check_ar_voice: no weak
  lines (max 26%, the digit lines). Whisper small on the English voices: number formats, "fresh water" ->
  "freshwater", "sails" -> "sales", "mould" written "mold" (the script now says mold); escalator line 11 "with" heard as
  "of" (reworded: "staff stood at the top with brandy and smelling salts").
- ElevenLabs (MCP account_get_usage, ~03:40Z Nov 21): still Creator, 101,849 of 127,949 used (26,100 left), reset Dec 12.
  That is +32,359 since Nov 20 04:15Z, while this project's six Arabic voices of Nov 20 used about 5,400: the other
  projects on the plan are burning about 27,000 a day. At that pace the plan runs out within about a day: the owner
  was told (the Pro upgrade has not happened).
- Research: WebSearch still gives titles and links only; facts were checked against result titles (NASA Earth
  Observatory "The New Suez Canal", House Divided "130 mile fresh water canal ... completed", napoleon.org "Dredgers
  specially built for the Suez Canal", The National on the Ever Given digger operator, The Vintage News on Harrods'
  first escalator and the cognac, CNN on Hong Kong's escalator, sydneyoperahouse.com "The spherical solution", Guinness
  "Largest proportional increase in cost for a building project", NSW Treasury "The House the Lotteries Built") plus
  well-documented figures.
- Scenes (all v2 look 2):
  - suez.py (desert, map, cut, camp, dig, lakes, level, tag): desert = side view with the canal's water hidden behind
    the near dune so the container ship (panama.cargo_ship, 760 long) seems to sail on sand; the Eiffel Tower
    (eiffel.eiffel rotated 90, scale 0.7) lies on the containers for scale; on "congrats" the near bank drops to show
    the water. map = geo(lon, lat) -> world (10.4 x 10.8 units a degree), polygons for Africa, Eurasia, the UK,
    Madagascar, Black Sea and Caspian, the long route round the Cape and the short one through the canal drawn with
    along(); cut = the isthmus from above (Mediterranean, Nile delta, Gulf of Suez, lake beds, the cut drawn top to
    bottom, then both seas running in and meeting in the Bitter Lakes); camp (tents -> mudhouse city, a fresh water
    canal with palms); dig (trench section, workers with head baskets, dredger() bucket chain + slide_sand());
    lakes (one lane nose to nose; ship_on(pts, u) moves panama.ship_top along a polyline: southbound convoy anchors
    in the lake, northbound passes; the lake bed flashes white salt); level (both seas level, a crossed-out ghost lock
    staircase); tag EN: the stuck ship + excavator(), then laundry() vs you; AR: barrier.suv blocked by a second car
    and burjalarab.saudi_man with a bubble "جواله مقفل!".
  - escalator.py (mall, stairs, wheels, comb, rail, harrods, long, tag): ypass(x) = the passenger side (flat, 30 degree
    incline, flat), steps_at(t) puts NSTEP steps on a loop (top run moving right, return run RET below moving left,
    hidden turnarounds), step_top() draws tread + riser so the stairs form and flatten by themselves, step_ret() the
    upside-down return, truss_path() the side panel (see-through in the x-ray of the hook and fix1, with the dashed
    chain, sprockets and the motor). wheels = the lower transition at zoom 2.6 with the two tracks (yellow ypass+30,
    cyan ypass(x + D - 16)+30) and two wheels per step; comb = top view of grooved plates sliding under the floor plate,
    a sneaker with a red lace, then yellow comb teeth; rail = the camera follows one rider up the slope, the rider tips
    back when the rail lags; harrods = 1898 moving ramp, dizzy shopper, staff with a tray (no glass in Arabic);
    long = Moscow's long tunnel escalator + Japan's 5-step one; tag EN: up to the GYM, then a stair machine; AR:
    grandma() in a headscarf at the bottom, waiting for a step to stop.
  - operahouse.py (harbour, sketch, sphere, molds, cranes, tiles, tag): shell_path(bx, bw, h, d) = a sail-like shell
    leaning toward d, SHELLS = the front and back rows, opera() = podium + shells (tile chevrons clipped to each shell,
    dirt, glare, lit); bridge() = the harbour's arch bridge far away; sphere_ball() with a highlighted spherical
    triangle, orange() peeling; molds (a different mold per shape and $$$, then identical rib_piece()s); cranes (a ghost
    shell, rib pieces placed up its edge, crane() hook, steel cable glowing); tiles (dirty + glare flash, then tiles
    and rain); harbour at dusk for the reveal (fireworks for 1973, the architect's boat sailing away), the 67 m ruler
    for the stat, night for the closer; tag EN: the bill unrolling x14 and a calendar 1963 -> 1973; AR: the
    contractor's bubble "أسبوعين وأسلمك!".
- Produce: one slug per run as each scene was ready (55 at 03:29Z, 56 at 03:32Z, 57 at 03:35Z), about 25 minutes each.
  Final videos: suez EN 69.6 s / AR 70.9 s (Mansour), escalator EN 67.2 / AR 69.5, operahouse EN 69.6 / AR 70.8
  (Mansour); all -14 LUFS, peaks -1.9 to -2.6 dBFS, covers in and inside the grid crop. Whisper small on the English
  mixes: number formats, "sails" -> "sales", "you'd" -> "you", "cover it in" -> "cover in" (captions carry the words).
  media/ 681 MB with the six new videos.
- Posts (state 04:09Z): 13 of 14 targets "scheduled" at their Sat Nov 21 PT slots (checked by turning every dueAt back
  into PT); 55 and 56 hold YouTube; 57's Arabic TikTok "waits" (queue 10: 44, 52-56, 37, 45, 48, 49). 43's Arabic
  TikTok went out at 04:01Z on its requeue. A check-in of this session at 11:20Z Nov 21 (send_later
  trig_01JmXxJMDHQE1PryN529GJ48) dispatches post.yml for 57's Arabic TikTok (slot 23:00Z) and requeues 50 and 42 to
  01:30Z / 04:30Z Nov 24. If state/ep57-operahouse.json still has no ar.tiktok when the midday run of Nov 21 starts,
  that run does both first.
- YouTube with fixed daily slots: a post sends 0-4 minutes after its slot, so the previous day's post in the SAME slot
  is still inside the 24 h window (54 at 19:00Z Nov 21 blocks every 19:00Z-or-earlier slot of Nov 22). To get two a
  day again, give each YouTube post its own at: (posts accept a per-platform map, e.g. at: {default: ..., youtube:
  ...}) about 20 minutes after the matching YouTube post of the day before, or accept one a day on some days.
- 11:20Z Nov 21 check-in (status 11:23Z): 44's Arabic TikTok (06:01Z, its requeue) and 52 / 53 in Arabic (08:02Z /
  11:03Z) went out. post.yml (dispatch, state 11:29Z) put 57's Arabic TikTok on Buffer, "scheduled" 23:00Z Nov 21 (15:00
  PT): all 14 targets of 55-57 are scheduled. Requeued 50 -> 01:30Z and 42 -> 04:30Z Nov 24 (17:30 / 20:30 PT Mon Nov
  23); the Arabic TikTok queue is 10 of 10 (when the midday run starts at 19:23Z only 54 and 55 will have gone: room for
  two of its three). English YouTube: a retry made in Buffer at 03:12Z Nov 21 sent 44 (45 failed again), so 54's English
  YouTube (19:00Z Nov 21) will fail on the limit (41 at 21:43Z Nov 20 + 44 in its window); 57's (02:30Z Nov 22) still
  passes. That changes the plan above for the midday run of Nov 21: with 54 failed, English 14:00Z Nov 22 has only 57 in
  its window (one English YouTube can go there, 16:30Z / 19:00Z then fail); check the status first. Arabic: still hold
  (54 + 57).
- Lessons: a sweep or a save check runs about 2 minutes here; queue them with nohup + tools/slot.sh and write the next
  scene meanwhile. A sand-coloured ground rect must reach the bottom of the frame (the sky shows a pale band below).
  falaj.basket() draws a 1200-unit rope (it hangs from a windlass): write your own head basket. panama.cargo_ship's
  white bridge blooms: tone it down with a grey overlay. English anchors: "HAND" also matches "HANDRAIL" (startswith):
  use self.w(..., nth=1) for English only.
- Nov 20 20:44 PT, the owner: "Every day 4 mins videos / We need to upgrade our contents / Try new themes new sounds effects
  new sounds / We need to be come a trend everywhere / Let's work on something that will attrac people to watch and get to
  the moooon". Done the same evening (this chat): a PILOT of the 4-minute show, sent to him to watch. NOT POSTED, and the
  daily runs are unchanged until he answers.
  - "SURVIVAL MODE: ZERO ELECTRICITY", 264.6 s (4:24.6), 1080x1920, -14.0 LUFS, true peak -2.1 dBFS. One story from four
    finished English builds as four game levels: 37 wind tower (boss HEAT), 44 falaj (THIRST), 47 igloo (COLD), 50 ondol
    (THE NIGHT). No new animation. Each build is cut to hook..fix4 (the follow line and its pause dropped), the reveal, a
    2.5 s level-clear panel (achievement + three stat cards + score), then the joke; stat line and closer dropped.
  - New on top: a cold open (three "no" icons, four clean world shots drawn with draw_world, the title), a level card
    before each build, a game bar that covers the kit's HUD pill (level, boss name, a health bar that each fix knocks
    down by a quarter, score +250 per fix), "achievement unlocked", a results card ("WORLD CLEAR", power used 0 W, rank).
    New narration: kit/series/survival1_lines.txt (9 lines; voice.yml kit=survival1 langs=en -> series/voice/survival1.*).
    New sound, all synthesized in kit/show/sounds.py (no samples, no licences): a music bed per world that adds layers
    with every fix (desert: D Phrygian dominant, maqsum drums, oud-like plucks; falaj: water drops; arctic: bells and
    wind; ondol: G pentatonic in 12/8 with a janggu), and game jingles in each level's key (boss appears / attacks / hit
    / down, achievement, level start, fanfare). Music sits about 13 dB under the voice and dips 6 dB while anyone talks.
  - How to build it again: python3 kit/show/build_survival.py <dir with windtower.mp4 falaj.mp4 igloo.mp4 ondol.mp4> <out>
    (steps prep audio stills video mux qa; here prep 90 s, audio 60 s, video 280 s on 2 CPUs). The builds' videos are
    media/ep37-windtower-en.mp4, ep44-falaj-en.mp4, ep50-ondol-en.mp4 and `git show 7897b0a:media/ep47-igloo-en.mp4`
    (retired from media/). The 124.8 MB master is NOT in the repo; the owner got a 43.6 MB copy.
  - Checked: 28 frames across the finished file and every kind of cut (sheet), each sound piece against the final mix
    (all within 4 ms of the plan), every music pattern against its scale. NOT checked: how it sounds. This session
    cannot listen, and the owner was told his ears are the test.
  - Platform rules for a vertical video over 3 minutes (checked Nov 19-20): YouTube treats it as a regular video (it
    counts toward watch hours), but Buffer only posts Shorts to YouTube, so it needs a YouTube Studio upload (untested).
    Instagram allows it (Buffer: Reels of 3 s to 15 min, under 300 MB) but does not recommend Reels over 3 minutes to
    non-followers: post it there as two halves under 3 minutes. TikTok takes it (over 1 minute is also the pay floor).
  - If he likes it: a daily episode from four builds (57 builds = 14 episodes in stock), the day's builds planned in sets
    of four on one theme, two more themes to test against this one ("The King's Engineer", "Level Up"), an Arabic
    version (about 700 ElevenLabs characters for the nine lines; the plan was almost empty on Nov 20), and a workflow so
    the runs can build it on Actions. The spec is in the project doc claude/build-it-4-minute-show.md.
- Nov 21 09:26 PT, the owner: "Ok my plan is we start promoting the YT channel after we post on social media! Like now we
  have 4 min video. We still can post one or two mins and at the end to check out yt channel has everything or something
  idk. But we can keep the tk and ig short and YouTube 4 mins". Done the same morning (this chat):
  - Two cuts from one builder: python3 kit/show/build_survival.py <src> <out> full|short [thumb prep audio stills video
    mux qa] (files land in <out>/full and <out>/short; the cache is shared). FULL (YouTube) 264.83 s: the pilot with a
    YouTube ending ("The next world is coming. Subscribe, or the boss wins.", NEXT WORLD COMING, a SUBSCRIBE pill). SHORT
    (TikTok + Instagram) 78.67 s: cover, cold open, level 1 whole, three flashes of the other bosses ("Three more bosses
    are waiting."), a card ALL 4 LEVELS / ON YOUTUBE / @congratsengineer ("Watch all four levels on our YouTube channel,
    Congrats Engineer."), then "Subscribe, or the boss wins." (cut out of the third line at its real pause). Closing
    lines: kit/series/survivalpromo_lines.txt (voice.yml kit=survivalpromo). Both -14.0 LUFS, true peak under -2 dBFS,
    new lines within 4 ms of the plan, frames checked from the finished files. `thumb` draws a 1280x720 thumbnail.
    The voice JSON's word times are estimates (0.2 s off at a sentence break): snap_pauses() moves them onto the real
    silences for the closing lines.
  - Buffer cannot publish a video over 3 minutes to YouTube (its help page: such videos "can't be published
    automatically", they become phone notifications; no long-form support). Its YouTube limit is 2 posts per 24 hours
    on the free plan. So the full video went up in YouTube Studio through the owner's own Chrome (Claude in Chrome; he is
    signed in there; one Google login holds four channels: Yallah Say MA, Congrats Engineer, Yalla Say PS, Kef Tenbeni;
    switch with the account menu, and switch back when done). How, since the browser tool's file upload stops at 3.8 MB:
    push the file to a throwaway branch (`uploads`), open studio.youtube.com/channel/<id>/videos/upload?d=ud, and in the
    page fetch https://raw.githubusercontent.com/Falak-Labs/test/uploads/<file> (CORS is open there; the Pages address
    fails), wrap it in a File, set it on `ytcp-uploads-file-picker input[type=file]` with a DataTransfer and fire
    `change`. Title and description: focus `#title-textarea #textbox` / `#description-textarea #textbox`, select all,
    document.execCommand('insertText'). Thumbnail: the same File trick on `ytcp-thumbnail-uploader input#file-loader`.
    Radios by name (VIDEO_MADE_FOR_KIDS_NOT_MFK, VIDEO_PAID_PRODUCT_PLACEMENT_NO, VIDEO_HAS_ALTERED_CONTENT_NO, PRIVATE /
    PUBLIC), language under `#language-input`, then #next-button x3 and #done-button. Screenshots time out in that
    browser: read the DOM instead, and never print a URL with a query string (the tool blocks the whole answer).
  - Result: https://youtu.be/Z-o9Kc-oCe4 uploaded 18:00Z Nov 21 on Congrats Engineer, PRIVATE, 4:25, listed under Videos
    (not Shorts), checks "No issues found". Title "Survival Mode: Beat 4 Deadly Places With Zero Electricity"; the
    description has six chapters (0:00, 0:11, 1:09, 2:10, 3:11, 4:11); thumbnail set; not made for kids; no paid
    promotion; the AI question answered No (it asks about realistic fakes of people, places or events and AI music as
    the main focus; this is cartoon animation with background music); language English; category Education.
  - Making it PUBLIC was stopped by this chat's permission check (publishing through his browser needs his own yes;
    that is also what he agreed for browser posting: his OK before a batch goes public). He was asked. Until the video
    is public the short stays on hold: posts/sm01-survival.yml holds en.youtube (for good), en.tiktok and en.instagram
    (until the go; then set `at:` and drop those two from `hold`). media/sm01-survival-en.mp4 is 28 MB.
  - Numbers read in YouTube Studio (the first real ones): Congrats Engineer 50 subscribers (+50 in 28 days), 18.9K views
    and 124.7 watch hours in 28 days; latest Short (falaj) 813 views in 14.5 h, 73.1% average viewed. Its Earn page
    (data of Nov 16): fan-funding step 50 of 500 subscribers + 3 uploads (done) + 3,000 watch hours or 3M qualified
    Shorts views in 90 days (0 h, 8.3K views); ads step 50 of 1,000 subscribers + 4,000 hours or 10M (0 h, 8.3K). Shorts
    add nothing to the hours: only videos over 3 minutes do. Kef Tenbeni: 10 subscribers.
  - Open: a daily 4-minute episode still needs a builder that takes any four builds (levels, bosses, lines from a spec)
    and a workflow; the YouTube upload needs his computer on with Chrome open and his yes to publish; the Arabic version
    needs narration (ElevenLabs was almost empty on Nov 20). Idea to offer him: link the four builds' Shorts to the full
    video with the "Related video" field in Studio (a tappable link inside the Shorts player).

## Nov 21 2026 (midday run, 11:23 PT): 58 giant Ferris wheel, 59 Statue of Liberty, 60 microwave oven (for Sun Nov 22)
- TODAY Nov 21 PT, TOMORROW Sun Nov 22 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push). PST: Arabic 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z;
  English 06:00 / 08:30 / 11:00 PT = 14:00Z / 16:30Z / 19:00Z Nov 22.
- Status 19:31Z (Nov 21 PT, builds 52-57): 52 and 53 all four live; 54 Arabic Instagram + YouTube and English
  Instagram + TikTok live, its Arabic TikTok refused ("potential spam", 14:00Z) and its English YouTube failed on the
  limit at 19:00Z (as planned: 41 + 44 in its window); 55 Arabic Instagram live, its Arabic TikTok refused (17:00Z); the
  rest of 55-57 scheduled ahead. A retry made in Buffer at 17:27Z Nov 21 (not ours) failed 45 / 46 / 49 English YouTube
  again. Old YouTube failures (EN 40, 45, 46, 49, 54; AR 41-45) stay failed: no 24 h window has room for them.
- NOT requeued by this run: 54 and 55's Arabic TikToks. The next free 2-hour gaps are 01:30Z / 04:30Z Nov 25, and the
  Arabic TikTok queue (10) only had room for this run's own three (37, 42, 45, 48, 49, 50, 57 + 58, 59, 60 = 10 at the
  push). The evening run of Nov 21 requeues them to 01:30Z / 04:30Z Nov 25 AFTER its own three Arabic TikToks are on
  Buffer (57 leaves at 23:00Z, 37 at 01:30Z and 45 at 04:30Z Nov 22; Buffer refuses a requeue while 10 are pending).
- Pages: retired ep51-ep53 (all posts sent): media/ 707 -> 591 MB before today's six videos, 719 MB after. Next to
  retire: 37 once its Arabic TikTok (01:30Z Nov 22) is out, 56 and 57 once all their posts are sent.
- A/B test: 59 is odd -> `liberty` in voices.yml ar_alt.kits (Mansour, Saudi script); 58 and 60 Egyptian.
- YouTube (2 SENT posts per channel in any rolling 24 h): Sun Nov 22 PT has room for ONE English and ONE Arabic post,
  because 57 (English 02:30Z, Arabic 23:00Z Nov 21) is in every Sunday window. Both went to 59, the strongest topic:
  English at its own slot 16:30Z (08:30 PT; window: only 57), Arabic with a per-platform at: {default: 11:00Z, youtube:
  14:20Z} (06:20 PT), 19 minutes after 54's send (14:01:09Z Nov 21) leaves the window, so only 57 is in it. 58 and 60
  hold YouTube. **The evening run of Nov 21 must hold YouTube in both languages** (every Sunday slot has 57 + 59 in its
  window). For the midday run of Nov 22 (Mon Nov 23): English 14:00Z passes (only 59 at 16:30Z Nov 22 in the window) and
  19:00Z passes (59 has left, only 14:00Z in it), 16:30Z fails; Arabic 08:00Z passes (only 59 at 14:20Z Nov 22), 11:00Z
  and 14:00Z fail, a youtube at: of 14:40Z or later passes. Check the status first: a retry made in Buffer can send an
  old failed post at any time and fill a window.
- Voices: Easton ferriswheel 64.42 s (229 words), liberty 65.96 s (230) -> three lines reworded after Whisper small
  ("in salty air" heard "and salty air", "shellac-soaked" -> "shellax", "a refund" -> "to refund") and English remade
  free: 66.73 s (231 words); microwave 65.51 s (229). ElevenLabs one take each: Egyptian ferriswheel 69.70 s (169
  words), Mansour liberty 73.78 s (167 words: long for Mansour, keep Saudi scripts near 160), Egyptian microwave 69.14 s
  (169). check_ar_voice: no weak lines (liberty line 12 30% and line 9 19% are digits and the Saudi "g" for qaf).
  ElevenLabs (MCP account_get_usage, 19:30Z Nov 21): still Creator, 101,993 of 127,949 used (25,956 left, reset Dec 12):
  only +144 since 03:40Z, so the other projects slowed down; about 2,700 more for these three.
- Research: WebSearch still gives titles and links only (no agents); facts were checked against result titles (NPS
  "Statue Statistics" and "Fun Facts", Smithsonian "The Statue of Liberty arrived in 350 pieces", Atlas Obscura "Well
  traveled before she reached her final home", NIST / copper.org on the 1980s restoration and the galvanic corrosion,
  Building "Millennium Wheel hoisted upright" and Mammoet's London Eye case, NPR / The National / Khaleej Times on Ain
  Dubai, Post-Gazette "When a Pittsburgher went to Chicago to beat France" on Ferris 1893, APS / IEEE Spectrum /
  Smithsonian on Percy Spencer, HyperPhysics and maketecheasier "flips an electric field 2.45 billion times a second")
  plus well-documented figures. Ain Dubai has been closed and reopened (Dec 2024) more than once: the scripts say what
  it is (250 m, 48 cabins, 38 minutes a turn), not that it is open today.
- Scenes (all v2 look 2):
  - ferriswheel.py (dubai, spokes, cabin, drive, lift, chicago, tag): wheel(c, t, rot, cabins, spokes, thick, buckle,
    glow, lit, legs, cab_n, bolted, cx, cy) = front view: two leg pairs, 64 laced cables (glow = the tension highlight),
    a rim of two rings with a zigzag truss, LEDs at night, 48 cabins outside the rim (cab_n hangs them one by one);
    thick + buckle = wagon-wheel beams bending at the bottom; cabin() = glass capsule (detail=True draws real people,
    ring= its own ring); island() with a boarding deck; bicycle(); gear(); tyre(); old_wheel() = Chicago 1893 with 36
    cars next to eiffel.eiffel(). Hook: the camera rises from the boarding deck to the whole wheel by "Dubai" (the
    "lift"). lift set: the wheel drawn with c.scale(1, sin(angle)) around its bottom edge = lying flat -> upright, cables
    from a mast; LONDON grey palette because a white wheel on the golden horizon disappears.
  - liberty.py (harbor, frame, skin, battery, paris, tag): statue(c, x, y, s, t, green, xray, crumple, sway, lit, steel,
    glint) = front view 300 units tall (robe with folds, raised arm, torch, tablet, crown of seven rays), green 0..1 =
    copper -> patina, xray shows Eiffel's pylon + the thin bars, crumple squashes the skin like foil; pedestal() = star
    fort + granite pedestal; hook = her copper face in a storm (STORMP palette, rain(), lightning()) pulling back to the
    whole statue, a two-coin inset; paris = 1884 over eiffel.rooftops, then pieces flying into crates on fridge.ship;
    tag EN: the ring and the green finger, "REFUND!"; AR: saudi_man + "وش هالغش؟!".
  - microwave.py (kitchen, fire, box, spots, door, lab, tag): oven(c, t, xray, door, light, running, waves, plate_ang,
    food, heat, display) = front view 560 x 340 (cavity, turntable, mug/bowl, mesh door, panel with display text),
    xray shows the magnetron + waveguide and bounce_path() rays drawn with wave_line() (a sine along a polyline);
    molecule() = a water V; magnetron(); first_oven() = the 1947 Radarange; hook = x-ray mug boiling with a magnifier of
    flipping molecules; spots = top view, hot/cold grid, burnt and frosted spots, then the turntable; door fix4 = two
    hooks + switches and an ON/OFF lamp; tag EN: stop at 0:01; AR: phone.mom + "ابعد عن الميكروويف!".
- Produce: one slug per run as each scene was ready (58 and 59 at 20:09Z, 60 at 20:11Z), about 20-26 minutes each.
  Final videos: ferriswheel EN 67.5 s / AR 72.8 s, liberty EN 69.9 s / AR 76.9 s (Mansour), microwave EN 68.6 s / AR
  72.2 s; all -14 LUFS, peaks -1.7 to -2.1 dBFS, covers in and inside the grid crop. Whisper small on the English
  mixes: number formats, "tyres" -> "tire", "door's" -> "doors", "replaced" -> "replace" (captions carry the words; the
  CI base.en also wrote "waits" -> "wakes", "melted" -> "knelt it", "bolt" -> "both", "wet" -> "what", which Whisper
  small heard right).
- Posts (post.yml on the push, state 20:44Z): all 14 targets of 58-60 "scheduled" at their Sun Nov 22 PT slots (every
  dueAt turned back into PT): 58 and 60 four each (YouTube held), 59 all six (Arabic YouTube 14:20Z = 06:20 PT). No
  Arabic TikTok had to wait. Pushed only after "pages build and deployment" for the last produce commit (2363b80)
  ended in success.
- Lessons: Camera.key(t, x, y, z, dur) starts moving AT t: to finish a pull-back on a word, start it early and let dur
  end on the word. A white or pale subject on the golden horizon washes out (the lift set): use a grey or dusk palette
  there. person(): the "point" hand is at (x + 40u*face, y - 150u) with u = h / 140 (put a held phone there).

## Nov 21 2026, afternoon (this chat): the 4-minute show goes daily, in English and Arabic
- The owner answered "Publish now" (14:07 PT) and wrote at 14:08 PT: "Let's keep the shorts too / The one you post on ig
  and tk post it on yt shorts too , and 4 min video. / We gonna do it daily. / So we gonna do daily 4 mins videos for yt
  'ar & en' plus the min short".
- Episode 1 (sm01, English only) is out: full video public 22:09Z https://youtu.be/Z-o9Kc-oCe4; short on YouTube Shorts
  22:13Z https://youtube.com/shorts/5N4qtsV9x6s (269 views in its first 55 minutes; the channel's Shorts get 100-800 in
  a day), on Instagram and TikTok 22:45Z (state/sm01-survival.json has the links).
- New: kit/show/build_show.py builds any episode from kit/show/specs/<id>.yml in `en` or `ar` (the old
  build_survival.py still builds the pilot). kit/show/README.md is the guide (pick, spec, lines, voices, build, post);
  kit/show/stock.py lists the builds still free by Arabic narrator (10 episodes in stock on Nov 21). The layer now
  draws Arabic (layout.text / fit / text_width route Arabic through bik.arabic with Tajawal; `side()` mirrors panels),
  takes every word from a table (layout.T, filled from the spec), has an icon library (layout.ICON), and finds its
  cues by word ("four", "congrats", ...) instead of fixed word numbers. sm01 through the new builder gives the same
  7,945 / 2,360 frames as the published files.
- Episode 2 (sm02) "You vs Water": panama, venice, aswan, palmjumeirah (all four Egyptian in Arabic). English full
  4:28.9, short 1:20.7; Arabic full 4:52.1, short 1:32.8; all -14.0 LUFS, true peak about -2 dBFS; frames of the four
  finished files checked. Voices: Easton 8 lines (one harmless diff, "tamed the" heard "tame the"; line 7 reworded
  after "The open sea." was heard wrong), Egyptian ElevenLabs 8 lines (521 characters; check_ar_voice 3-9% a line) and
  the three shared closing lines in Arabic (kit survivalpromo, 142 characters; line 1 scores 21% only because Whisper
  splits "زعماء").
- Posted for Sun Nov 22 PT. YouTube, uploaded in Studio and SCHEDULED there (they go public by themselves, the
  owner's computer can be off): Arabic full https://youtu.be/ugHmQS08wiY 09:00 PT (20:00 Riyadh), English full
  https://youtu.be/DUbMYDcOxaY 10:00 PT, Arabic Short https://youtube.com/shorts/jGhNKsbtOr4 10:30 PT, English Short
  https://youtube.com/shorts/ijimsOUeC9A 12:15 PT. Buffer (posts/sm02.yml): Arabic Instagram + TikTok 18:30Z, English
  Instagram + TikTok 20:15Z. post.py: `text:` may now be {default: ..., tiktok: ...} (the Arabic TikTok caption leaves
  out the word YouTube).
- YouTube Studio, more of the how-to (see the morning entry for the upload itself): channels Congrats Engineer
  UCDkfxHa7q5Ea0OoiSSi8DHA, Kef Tenbeni UC8qDuZpMDQXRrowaNp29vow; switch with the Account button > "Switch account" >
  the `ytd-account-item-renderer` whose text has the handle (the page reloads: read the result in a second call), and
  switch back to the channel you found it on (Yallah Say MA on Nov 21). To schedule: on the Visibility step click
  `#second-container-expand-button`, the date in `#datepicker-trigger` is already tomorrow (the browser is on Pacific
  time), put the time into `ytcp-datetime-picker #time-of-day-container input` (focus, select, insertText "10:00 AM",
  Enter, blur), wait until the progress label no longer says "Uploading", then `#done-button` (it reads "Schedule");
  the dialog answers "Your video will be set to public on ...". After the Next clicks the Details radios are gone from
  the DOM: read them before. A video over 3:00 lands under Videos, a shorter vertical one under Shorts
  (/videos/short). The "Related video" link on a Short is refused: "Only channel owner can gain access" (the Chrome
  login is a manager; the primary owner must finish YouTube's verification). Large files travel on the `uploads`
  branch: force-push one orphan commit with the files, fetch them in the page from raw.githubusercontent.com, then
  force-push an empty commit again (the proxy refuses to delete the branch).
- The permission check of this chat refused "Public" until the owner said yes; after his "We gonna do it daily" the
  four scheduled uploads went through. A run that is refused must leave the video private and tell him.
- ElevenLabs at 22:15Z, before episode 2's Arabic: 24,701 characters left, reset Dec 12. Six Arabic builds a day use
  2,500-5,400, the show about 520 more: the Arabic voice runs out in about a week, well before the reset. The owner
  was told with the options (Pro is $99 a month for 600,000; Creator is $22 for 121,000).
- For the build runs: see the new LINEUP rule (leave posts/sm*.yml and media/sm* alone; the show's Arabic TikTok and
  Instagram posts sit in the same Buffer queues as the builds).
- Daily task: "Build-It 4-minute show", every day 13:17 PT (created Nov 21 from this chat; first run Sun Nov 22 makes
  episode 3 for Mon Nov 23). It was created without a binding to the owner's computer ("runs in the cloud only"), so
  whether its session gets the Claude in Chrome tools is only known after the first run. If it does not, the run stops
  before YouTube, keeps the short cuts back and tells the owner; this chat looks at 15:40 PT on Nov 22 and can do the
  Studio uploads itself (its browser tools worked all day on Nov 21).
- 16:10 PT, the owner, asked whether all six builds should go to YouTube Shorts through Studio or only the best two:
  "Ok let's keep buffer then for IG and TK / You got it boss". So YouTube leaves Buffer: see the new YouTube rule in
  LINEUP.md (every build to Shorts through Studio, Buffer as the fallback when the browser is out of reach). Done
  right away for the two builds of Sun Nov 22 that were on hold: 58 Ferris wheel (English 06:00 PT
  https://youtube.com/shorts/FWkyE8zhGCc, Arabic 00:00 PT https://youtube.com/shorts/Xp63m__gDB8) and 60 microwave
  (English 11:00 PT https://youtube.com/shorts/RScSVg5TLFU, Arabic 06:00 PT https://youtube.com/shorts/DDg7NsgvBJw),
  each scheduled in Studio from an upload sheet (scripts/yt_meta.py + the two calls in YOUTUBE_STUDIO_UPLOAD.md,
  section "Builds"; one browser_batch per video, about a minute each). 59 Statue of Liberty stays on Buffer's YouTube
  (already scheduled there), like 57 tonight. Builds 61-63 (the evening run of Nov 21) are the first to follow the
  new rule. Older builds that never reached YouTube (English 40, 45, 46, 49, 52-56; Arabic 41-45, 52-56) are NOT
  uploaded: the owner has not asked for the backlog.
- YOUTUBE_STUDIO_UPLOAD.md (repo root) is the guide for any chat; the owner pasted a short prompt pointing to it into
  another chat of his on Nov 21 (that chat posts long videos to its own channels, so check the channel name every time).

## Nov 21 2026 (evening run, 18:37 PT): 61 Leaning Tower of Pisa, 62 Bedouin tent, 63 washing machine (for Sun Nov 22)
- TODAY Nov 21 PT, TOMORROW Sun Nov 22 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push). PST: Arabic 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z
  Nov 22; English 13:30 / 16:00 / 18:30 PT = 21:30Z Nov 22, 00:00Z / 02:30Z Nov 23.
- Status 02:43Z (Nov 21 PT, builds 52-57): six builds out in both languages (Instagram all twelve, English TikTok all
  six). English YouTube 57 FAILED at 02:30Z Nov 22 on the 2-in-24-h limit: a retry made in Buffer (not ours) sent the
  old failed 40 at 23:28:44Z Nov 21 (45, 46, 49 failed again at 23:29Z) and filled 57's window. Arabic TikTok 54, 55,
  56 refused ("potential spam"), 37's fourth try refused at 01:30Z Nov 22; 45 waits for 04:30Z Nov 22.
- YouTube: YouTube Studio was OUT OF REACH for this scheduled run (no Claude in Chrome / browser tools in the session,
  no desktop bridge), so the LINEUP fallback applied: Buffer for 2 builds per channel per PT day. Sunday has 59 (EN
  16:30Z, AR 14:20Z) and now 61 Pisa with per-platform at: EN youtube 23:50Z Nov 22 (15:50 PT; 40's send of 23:28:44Z
  Nov 21 has left the window, only 59 in it), AR youtube 23:20Z Nov 22 (15:20 PT; 57's send of 23:00:32Z Nov 21 has
  left, only 59 in it). 62 and 63 hold YouTube (and so stay off YouTube unless a chat with the browser uploads them).
  cmd=limits before the push: Sunday PT EN youtube scheduled 1, AR 1 (limit 2).
- For the midday run of Nov 22 (Mon Nov 23), if Studio is out of reach again: English 14:00Z and 16:30Z Nov 23 FAIL
  (59 at 16:30Z Nov 22 + 61 at 23:50Z Nov 22 in the window); a youtube at: of 16:50Z or later passes (only 61), e.g.
  its own 19:00Z slot: ONE English YouTube. Arabic 08:00Z, 11:00Z and 14:00Z Nov 23 FAIL (59 at 14:20Z + 61 at 23:20Z
  Nov 22); a youtube at: of 14:40Z Nov 23 (06:40 PT) or later passes: ONE Arabic YouTube. Check the status first:
  retries made in Buffer send old failed posts at any time and fill a window.
- Arabic TikTok: the show's sm02 sits at 18:30Z Nov 22, so 61's TikTok moved to 16:30Z (08:30 PT) and 62's to 20:30Z
  (12:30 PT), 2 h from it; 63 at 23:00Z. post.py counts the queue from state/: 61 and 62 go on at the push, 63 waits
  for the 08:20Z check-in (post.yml) once 58 has gone out.
- Requeues: the Arabic TikTok queue is full every night (the six builds + the show + the long-dated 48, 49 at 01:30Z /
  04:30Z Nov 23 and 50, 42 at 01:30Z / 04:30Z Nov 24), so one requeue a day at most fits without starving the next
  run's three. The 11:20Z check-in requeues 54 to 01:30Z Nov 25 (the first free 2-hour gap) if 59 has left room. Still
  in error for later runs: 55 (-> 04:30Z Nov 25), 37 and 56 (-> 01:30Z / 04:30Z Nov 26). Refusals (2-3 a day) arrive
  faster than the queue takes retries.
- Pages: retired ep40 (all sent) and ep41, ep43, ep44, ep46, whose only unsent targets were YouTube posts that failed
  on Buffer's limit and stay failed (no run requeues them; the owner has not asked for the YouTube backlog): media/
  774 -> 586 MB before tonight's six videos. Next to retire: 57 (only its failed EN YouTube is left), 45 after 04:30Z
  Nov 22, then 48-50 and 42 after their Arabic TikToks, 37 and 54-56 after their requeues.
- A/B test: 61 and 63 are odd -> `pisa`, `washer` in voices.yml ar_alt.kits (Mansour, Saudi scripts); 62 Egyptian.
- Voices: Easton pisa 65.55 s (226 words) after three free remakes: Whisper small heard "Bedouin tent" as "Badoo
  intent", "Pisa yourself" as "peace of yourself", "tilts it" as "tilted", "Pisa sits" as "pieces sits", "But build"
  as "Mabild". kit/tools/make_vo.py SAY now respells "bedouin" -> "bed-oo-in" and "pisa" -> "peesa" for Easton only
  (tested first with a throwaway 12-line kit, vtest61, langs=en, removed afterwards); three lines reworded. tent 64.0 s
  (227 words), washer 64.66 s (226). ElevenLabs one take each: Mansour pisa 66.56 s (162 words; line 2 remade after
  check_ar_voice heard "على طين" as "عالقين"), Egyptian tent 67.65 s (164), Mansour washer 69.06 s (160);
  check_ar_voice: only the digit stat lines over 30%. ElevenLabs (MCP account_get_usage, 03:58Z Nov 22): Creator,
  104,745 of 127,949 used (23,204 left, reset Dec 12): about four days of six Arabic voices.
- Research (WebSearch gives titles only; no agents): Pisa (ICE "Stabilising the Leaning Tower of Pisa", Ingenia,
  Britannica, History.com, Bristol 2018 "500-year-old Leaning Tower of Pisa mystery unveiled"): 1173, sinking by
  1178, almost a century's pause for wars, upper floors taller on the low side (curved), 5.5 deg and closed in 1990,
  600 t of lead in 1993, cables round the 3rd floor, about 38 m3 of soil drilled out 1999-2001 and 45 cm back, 56 m,
  14,500 t, 3.97 deg, at least four strong earthquakes since 1280 (dynamic soil-structure interaction). Bedouin tent
  (AramcoWorld "The Black Tent", Smithsonian Folklife, PBS, Saudipedia, UNESCO Al Sadu 2011 / 2020): goat hair woven
  by women in strips on a ground loom and sewn together, swells when wet, loose weave breathes, wall panels pinned,
  a curtain splits guests and family, packs onto camels; no figures I could check, so the stat is 0 nails, 0 bricks,
  1000s of years. Washing machine (HowStuffWorks, Whitegoods Help on concrete weights, The Henry Ford's Thor "circa
  1907"): drum with holes and paddles, surfactants, 1,400 rpm, about 500 g and about 130 km/h at the wall of a 48 cm
  drum (computed), about 25 kg of concrete, springs and shock absorbers, electric washers over a century ago.
- Scenes (all v2 look 2):
  - pisa.py (piazza, ground, floors, lead, drill, quake, tag): tower(c, x, y, s, t, lean, bend, built, lit, wedge) =
    eight floors (blind-arcade base, six galleries of columns and arches, the bell chamber); floor_frames() chains a
    numpy affine per floor, each upper floor tilted back about its bottom-LEFT corner (BEND) with the gap filled by a
    wedge (yellow with wedge=1) = built taller on the low side; tower_top() = the top centre. ghost() = dashed outline
    of the straight tower: the hook tips the tower from it to 3.97 deg (e_back) and stops. soil() = cut-open silt, soft
    clay (firm, wob = earthquake jelly) and sand; foundation(), ingots(), drill(), wedge_diagram() (two floors close
    up), wardrobe() (AR tag, cardboard under the lifted foot), viewfinder() (EN tag, a tourist "holding it up").
  - tent.py (camp, sun, weave, wind, move, loom, tag): tent(c, t, ...) = black goat-hair tent 900 wide, front view:
    roof_pts() with three pole peaks and sagging cloth, eave_pts(), strips and hairy texture clipped to the roof, rug,
    cushions, sadu_band() curtain, fire + dallah, people (duck=True in the sand), wall panels, thin=1 = a white tent;
    goat(), umbrella(flip), weave(swell) close-up. Camera zoom about 1.6 with the ground near y 1200.
  - washer.py (laundry, soak, soap, spin, walk, old, tag): machine(c, t, x, xray, ang, spin, water, towel, parts, rot,
    fly, foam) = front loader 420 x 540, porthole, drum holes, paddles, tumble_pos() (garments ride up and drop),
    spin = a blurred colour ring; xray shows the tub, springs, shock absorbers, concrete block, motor. rpm_gauge() (a
    rev counter: bullettrain.gauge always prints km/h). soap_mol() = water-loving head + grease-loving tail.
- Lessons: a wide, low subject (a tent) needs a tight camera that crops its sides; a white subject (the washer) vanished
  on light tiles, so the set went dark steel blue; run Whisper small on a closer whose name ends right before
  "yourself" (it blends) and test respellings with a throwaway English kit (free) before the real remake.
- Produce: one slug per run, all three dispatched together at 03:50Z (renders landed 04:13-04:16Z). Final videos: pisa
  EN 68.7 s / AR 69.7 s, tent EN 67.1 s / AR 70.7 s, washer EN 67.8 s / AR 72.1 s; all -14 LUFS, peaks -1.8 to -2.3
  dBFS, covers in and inside the grid crop. Whisper small on the English mixes (tools: a 30-line script that builds
  the episode's Timeline and cuts each beat from the mp4's audio): number formats and homophones, plus the tent hook's
  "weave" heard as "leave"; the hook rain went from -14 to -23 dB and the English was rendered again (langs=en,
  force=true, 04:36Z) but Whisper still writes "leave" (the caption carries it). CI's base.en mix check also writes
  "Pisa" as "pizza" and "Bedouin tent" as "bedu intent": Whisper small hears both right on the voice and the mix.
- Posts (state 04:46Z): 13 of 14 targets "scheduled" at their Sun Nov 22 PT slots (every dueAt turned back into PT):
  61 all six (YouTube on Buffer EN 15:50, AR 15:20 PT), 62 and 63 four each minus 63's Arabic TikTok, which "waits"
  (10 queued) until 58 has gone out: a send_later check-in at 11:20Z Nov 22 (trig_01HXvQXkoLfnQnSBb8xUQC2S) dispatches
  post.yml and requeues 54's Arabic TikTok to 01:30Z Nov 25 if the queue has room. The midday run's own pushes also
  add it. Pushed 61 after "pages build and deployment" for 199607d succeeded, 62 and 63 after the one for 6f6e540.

## Nov 21 2026, 21:20-22:00 PT (main chat): runs have no browser, YouTube's daily limit, the YouTube desk
- The owner asked whether every scheduled run follows the new plan. Two findings changed the YouTube part of it.
- (1) Scheduled runs get NO browser (the evening run above found no Claude in Chrome tools). Only the main chat (the
  one the owner talks to; session_013LqBzNLVgZe7hUsTDVUKn7) reaches his Chrome. So no run uploads to YouTube Studio
  any more; the main chat does it in two rounds a day, about 16:45 and 21:30 PT ("The desk" in
  YOUTUBE_STUDIO_UPLOAD.md; `scripts/yt_desk.py plan | done | refused | release | check`; record of uploads
  `youtube/ledger.json`; settings `youtube/desk.yml`).
- (2) YouTube's daily limit. At 21:30 PT the main chat tried builds 62 and 63 in Studio: both channels answered "Daily
  upload limit reached. Upload more videos daily after a one-time verification or wait 24 hours." The login had made
  10 Studio uploads since about 13:40 PT (sm01 full + short, sm02 four, builds 58 and 60 in both languages: 6 English,
  4 Arabic). The same evening the owner's other new channels were refused (The Dark Told Me 18:28 PT, Yalla Say PS
  18:39 and 18:51 PT), while Yallah Say MA, whose Advanced features are enabled, uploaded at 18:42 PT. Uploads through
  Buffer still worked (they are counted apart). Studio > Settings > Channel > Feature eligibility on Congrats
  Engineer and on Kef Tenbeni: Standard and Intermediate "Enabled", Advanced "Eligible" (it lists "Upload more videos
  daily" and "Eligible to apply for monetization"; requirements: video verification OR valid ID OR channel history;
  "Only channel owners can complete the one-time verification"; this Chrome login gets no button). The owner was told
  at 21:40 PT: the verification is his to do, and it is also needed before he can apply for monetization.
- So until `youtube/desk.yml` says `verified: true`: about 10 Studio uploads per rolling 24 hours for ALL his
  unverified channels. Build-It uploads 6 a Pacific day in Studio (`per_day`: the show's four + one build in both
  languages), which leaves 2 for his other channels (a scary-stories retry is set for Sun Nov 22 18:50 PT) and 2 spare,
  because the 24 hours roll. Each run: build #1 on Buffer's YouTube, build #2 held with `studio: 1`, build #3 held with
  `studio: 2` (the YouTube rule in LINEUP.md). In a normal day that puts 3 of the 6 builds on YouTube in both
  languages (2 through Buffer, 1 through Studio: the midday run's #2) plus the show; the evening run's #2 and both #3
  go up only when the day has room (for example when the show did not come).
- This replaces the Buffer advice in the evening note above only in one point: the midday run of Nov 22 still puts ONE
  build on Buffer's YouTube per language (English 16:50Z Nov 23 or later, Arabic 14:40Z Nov 23 or later, as computed
  there), and marks the other two `studio: 1` / `studio: 2`.
- Builds 62 and 63 (Sun Nov 22) stay off YouTube: no room in Sunday's limit. They join the builds that never reached
  YouTube (English 45, 46, 49, 52-57, 62, 63; Arabic 41-45, 52-56, 62, 63). The owner has not asked for that backlog;
  once he is verified it can go up a few a day.
- The show: the 13:17 run no longer needs a browser. It writes `kit/show/youtube/<id>.yml` (titles, descriptions,
  chapter labels), pushes media + posts with ALL six targets on hold, and runs `kit/show/handoff.py` (full cuts,
  thumbnails and sheet.json on the `show` branch; build_show.py's qa step now writes qa.json with the chapter times).
  The main chat uploads the four videos at 16:45 PT and then releases the TikTok and Instagram posts.
- Studio was found on The Dark Told Me (another chat had switched it) and was left there. The login now shows six
  channels (list in the guide). Congrats Engineer showed 56 subscribers at 21:30 PT (50 that morning).
- New call 2 in the guide stops by itself on a refusal (`.error-short` in the upload dialog); a thumbnail call for
  entries with `thumb`. Not yet run: the thumbnail call as a snippet, and handoff.py's push (its --no-push test with
  sm02's files passed).
- Scheduled tasks after 21:55 PT Nov 21: the three daily ones were rewritten to this arrangement (midday 11:23,
  show 13:17, evening 18:37 PT; none looks for a browser any more). The main chat's rounds: afternoon
  trig_012mzGGsMXgjfgBJeBV4kwFM (Sun Nov 22 16:45 PT) and evening trig_01P7og3RBmFU4kwBMyfXFUFB (Sun 21:30 PT); each
  round sets its own next day. An older check-in of the main chat stays at Sun 15:40 PT with its old wording
  (trig_0116ag8a4Z6po2KjC929Z5CK; rewriting it was refused): when it fires, do the desk round as the guide says.
  The project docs claude/build-it-money-plan.md and claude/build-it-4-minute-show.md carry the same facts.
- Wake-up test, Nov 21 21:58 PT (send_later into the main chat, trig_01LMFLZkL4dQJ4aG7c2A2JeE): the turn it started had the Claude in
  Chrome tools; tabs_context_mcp answered (the tab group was gone, as left) and list_connected_browsers showed
  "Browser 1" (Linux) connected and in use. No tab was opened. So the main chat's scheduled rounds can reach the
  owner's Chrome while it is open; a full upload from a wake-up is first tried on Sun Nov 22 (15:40 / 16:45 PT).
- Check-in Sun Nov 22 03:20 PT (11:20Z, the evening run's trig_01HXvQXkoLfnQnSBb8xUQC2S): 58 and 59 Arabic Instagram +
  TikTok sent (08:00Z, 11:00Z); every other 58-63 target scheduled for Sun PT (62/63 YouTube held), no failures.
  post.yml added 63's Arabic TikTok (23:00Z); requeue put 54's Arabic TikTok at 01:30Z Nov 25. Arabic TikTok queue 10
  of 10 until 60, 61 and sm02 go out (by 18:30Z), which leaves 3 for the midday run; 55, 37, 56 still in error.

## Nov 22 11:00 PT: both channels verified
Owner did the Advanced features verification on Congrats Engineer and Kef Tenbeni; Studio shows Advanced features: Enabled on both. youtube/desk.yml now says verified: true (the daily upload cap should be lifted; if Studio still answers "Daily upload limit reached", run yt_desk.py refused en|ar and set verified back to false).

## Nov 22 11:25 PT: ElevenLabs is now Pro, the credit rules (owner's words: "be very smart how to use credits and save more for other chats but keep the quality. Always save voice that you gonna reuse in the future so you don't need to recreate them. Be smart how to have longer videos but smart use of credits")
- Plan: Pro, 613,234 characters (credits) a month, resets Dec 22 2026 (reset 1797966947). Used so far: 1,792. Shared with the owner's other chats (scary stories, Yallah Say, others).
- BUILD-IT BUDGET: at most 8,000 characters a day in all (about 240,000 a month, under 40% of the plan). A normal day is about 5,900 (six Arabic builds at about 900 plus the show's Arabic at about 520). The rest of the plan belongs to the other chats.
- Before any voice job, a run reads the balance (elevenlabs account_get_usage). If the account has used more than 75% of its limit, or over 60% of the limit before the 15th of the period, make English only and tell the owner. Never go into overage.
- Quality stays: model eleven_multilingual_v2 for every Arabic line that ships. No cheaper model (flash/turbo) for shipping lines.
- SAVE AND REUSE: every generated line is a saved take (kit/series/voice/KIT_ar_sa.json + .wav, per line). Never make a voice again when its files exist; change one line, make only that line (tools make_vo_eleven.py already works per line). Re-rendering video from saved voice costs nothing. Time scripts with the saved takes or word counts, not with test generations. Voice IDs live in voices.yml (do not invent new voices: IES4nrmZdUBHByLBde0P Egyptian, 5HAezIQAaoSgJypcI0NP Saudi A/B). A new voice is tried once on a 150-character sample, and the winner goes into voices.yml the same day.
- No retries by hand through the elevenlabs connector's speech tool (it bills twice): voices are made only by the voice.yml/produce workflows.
- LONGER VIDEOS, cheaply: length comes from the picture, not the narrator. English narration is free (Easton), so English may run long. The 4-minute show may grow to about 6 minutes (more level time, boss fights, a recap and results card) when the four builds give the material; Arabic narration for the show stays at or under 1,500 characters a day. Builds stay 62-71 s. Do not pad lines to fill time.
- English on ElevenLabs would cost about 1,300 a build (7,800 a day): over budget for builds. Only the show's English could move to it (about 600 a day) if the owner picks a voice.

## Nov 22 11:35 PT: voices (owner: "keep Easton for all English videos. And only ElevenLabs for Arabic, not the Egyptian one")
- English: free Phonon Easton for every English video, builds and show. No ElevenLabs English.
- Arabic: ElevenLabs only, and from build 64 on EVERY new Arabic voice is Saudi Mansour (voices.yml ar = 5HAezIQAaoSgJypcI0NP, dialect saudi). Never the Egyptian voice for anything new. Scripts in the Saudi dialect: hook "لو ...، مبروك، كذا سويت لك ...", line 10 "بس قبل لا ...، تابعني، لأن الجاي بنبني ...", closer "ومبروك، كذا سويت لك ... بيدك"; Saudi everyday words (وش، كذا، زين، مرة، الحين، يبي، ما يسوى), humour from Saudi daily life; 150-160 words (Mansour reads slower). Old Egyptian builds stay as they are (already posted; nothing is remade).
- The 4-minute show: its Arabic cut plays the builds' own voices, so pick all four levels from the Mansour group (stock.py now counts every build from 64 as Mansour); the show's own Arabic lines are read by Mansour too. Until four free Mansour builds share an idea, take them from the odd builds 41-63.

## Nov 22 2026 (midday run, 11:23 PT): 64 Big Ben's clock, 65 Shibam, 66 Tower Bridge (for Mon Nov 23)
- TODAY Nov 22 PT, TOMORROW Mon Nov 23 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push). PST: Arabic 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z;
  English 06:00 / 08:30 / 11:00 PT = 14:00Z / 16:30Z / 19:00Z Nov 23.
- Status 19:28Z (builds 58-63): 58 and 59 all out, 60 all but its Arabic TikTok ("potential spam" 14:00Z), 61 Arabic
  Instagram + TikTok out, 61-63 rest scheduled for the afternoon, sm02 Arabic out. Requeued 55's Arabic TikTok to
  04:30Z Nov 25 (the evening run's plan). Still in error: 37, 56, 60 (Arabic TikTok; one requeue a day fits the
  10-post queue: next free 2-hour gaps 01:30Z / 04:30Z Nov 26, then Nov 27). yt_desk check: nothing overdue.
- YouTube: desk.yml says verified: true (owner, Nov 22 11:00 PT), so all three builds carry `hold: [en.youtube,
  ar.youtube]` + `studio: 1` and nothing goes to YouTube through Buffer.
- Voices: the owner's call of 11:35 PT came in while this run was writing (another session changed voices.yml):
  every new Arabic voice is Saudi Mansour. 64 and 66 had been written in Egyptian: both were rewritten in Saudi
  dialect BEFORE any voice was made (no credits lost). Mansour, one take each: bigben 66.00 s (161 words, x1.11),
  shibam 68.86 s (160 words, hit the x1.12 cap), towerbridge 66.01 s (160 words); towerbridge line 4 "بس كل نص وزنه"
  was heard as "كلنا الصوزنا" by check_ar_voice (26%) and became "بس الواحد منهم يوزن أكثر من ألف طن" (one line remade,
  36 characters). Other lines: only the digit stat lines over 20%. Credits: about 2,600 characters for the three
  (ElevenLabs Pro: 19,234 of 613,234 used at 20:55Z, reset Dec 22). Easton: bigben 66.05 s (230 words), shibam 66.45 s
  (230), towerbridge 64.66 s (231). kit/tools/make_vo.py SAY now respells "shibam" -> "shee-bahm" for Easton; Whisper
  small writes it "She-Bomb", which is how "shi-BAAM" sounds in American English (the caption carries SHIBAM).
- Research (WebSearch titles only, no agents): parliament.uk "Great Clock facts" / "Great Clock adjustments",
  Britannica, Seiko museum "The escapement of Big Ben", scienceblog on the 1859 crack; Wikipedia / National Geographic /
  Atlas Obscura / UNESCO on Shibam (about 500 tower houses, 5-11 storeys, some over 30 m, mostly 16th century, re-mudded,
  lime tops); towerbridge.org.uk "How does Tower Bridge work?" and "The day a bus jumped over Tower Bridge" (Albert
  Gunter, Dec 1952), Wikipedia on the bascules (over 1,000 t each, counterweights, hydraulic accumulators, 42 m walkways,
  about 800 lifts a year, free).
- Scenes (all v2 look 2):
  - bigben.py (pend, tower, airy, escape, hands, bell, tag): elizabeth(c, t, lit, dusk, hour, minute) = the clock tower
    front view 960 units (dial at y -585, r 36), palace(), london_eye(); dial(c, x, y, r, hour, minute, lit, hand_kind
    blue|iron|copper, detail, min_ang) at any size (Roman numerals over r 60); pendulum(c, px, py, L, t, ang, pennies,
    heat, cold, stretch) = rod, penny shelf (fractional pennies drop in), bob; hand_drop(); escape_wheel() (double
    three-legged), gear(), observatory(), great_bell(crack, ring, hammer), bed_scene(rtl, spin). Hook: the giant dial
    lit from BEHIND (mirrored numerals) over the swinging pendulum while a hand drops a penny, then a cut on "famous"
    to the dial and out to the whole tower over the Palace at dusk.
  - shibam.py (wadi, flood, plan, wall, rain, inside, tag): CITY = three rows of tower houses from a fixed seed;
    tower_house(c, x, y, w, floors, t, built, lime, seed, dark, melt, lit, taper) (3 m floors, lime only on the top
    floor: more white blooms the frame out), mound(), city_wall(), cliffs() (screen parallax), flood_water(level, front),
    section() (a cut tower: crush / taper), ny_ghost() (dashed 1930s skyline). break2 is a TOP view of the mound with
    houses spilling off it. Lesson: towers that start below the city wall's height are hidden behind it, so the hook's
    first frame was empty until they started at half height, centre first.
  - towerbridge.py (river, map, pier, engine, walk, bus, tag): side view, 1 m = 10 units, road y 0, river 90; tower()
    (cut + stairs), pier(cut), leaf(side, ang, tail, cw) = a bascule turning about (+-300, 14) with rotate(side*ang),
    leaf_tip()/on_leaf(), walkways(people), chains(), front_water() (draw AFTER the piers so they stand in the water),
    ship_bow() (a tall ship bow-on, behind the bridge while scale < 1, in front after), bus() (a red double-decker),
    thames_map(), engine_room(on, fill, release) + leaf_inset(). The raised leaves stand just inside the towers' inner
    faces: draw them AFTER the towers or they vanish; the bus crossing on the road is clipped out where it passes
    through the towers. A pale stone bridge on the golden horizon washed out: the hook uses a dusk palette (DUSKP).
- Produce: one slug per run (64 and 66 at 20:17Z, 65 at 20:24Z), 20-22 minutes each. Final videos: bigben EN 69.2 s /
  AR 69.1 s, shibam EN 69.6 s / AR 72.0 s, towerbridge EN 67.8 s / AR 69.1 s; all -14 LUFS, peaks -2.0 to -2.2 dBFS,
  covers in and inside the grid crop. Whisper small on the English mixes: number formats, "checked twice" -> "check
  twice", "cracked today" -> "crack today", Shibam -> "She-Bomb", Tower Bridge's "heavy end" -> "heavy and" (caption
  carries it). CI base.en also wrote "heat and cold" -> "he and Cole", "roars" -> "wars", "lives" -> "lets": Whisper
  small hears those right on the mix.
- Pages: retired ep45 and ep57 (only failed Buffer YouTube posts left) and ep58, ep59 (all sent): media/ 711 -> 547 MB
  before today's six videos (about 650 MB after). Next to retire: 61-63 once all their posts are out, 60 and 37 after
  their Arabic TikTok requeues, 42, 48-50, 54-56 after theirs.
- Posts: pushed 64 + 66 after "pages build and deployment" for 1d2d79b succeeded, 65 after the one for eee6a87.
  Lineup: four ideas appended (73 the Lighthouse of Alexandria, 74 Maraya in AlUla, 75 Chand Baori, 76 a pressure cooker).

## Nov 22 2026 (show run, 13:17 PT): Survival Mode 3 "You vs Gravity" (sm03) for Mon Nov 23
- TODAY Sun Nov 22 PT, TOMORROW Mon Nov 23 PT. Hand-off done 14:08 PT (the whole run took under an hour; the four cuts
  render in about 18 minutes when the English and the Arabic chain run side by side on the 2 CPUs).
- Step 0: status 21:24Z: sm02's four TikTok + Instagram posts all sent (links in state/sm02.json), nothing to requeue.
  yt_desk check: nothing overdue (the `show` branch did not exist before this run: its hand-off is the first real push).
- Pick: pisa, machupicchu, operahouse, liberty (all Mansour). Gravity's four moves: it tips (Pisa), slides (Machu Picchu),
  is too heavy (Sydney's 15-tonne pieces), crumples (Liberty's skin as thin as two coins). Left out on purpose: 64-66 (they
  post as builds on the same day), hagiasophia (a religious building: the show rule), burjalarab (too close to sm02's Palm
  Jumeirah). Stock left in the Mansour group: barrier, greatwall, hagiasophia, burjalarab, fridge, suez, washer, bigben,
  shibam, towerbridge = two episodes (ideas: You vs the Sea = barrier, burjalarab, suez, towerbridge; You vs Time = bigben,
  shibam, greatwall + one more; a home-appliances world once 69 and 71 exist).
- The local clone is shallow (51 commits): fetch found machupicchu, operahouse, liberty in git history only because they
  were retired today. barrier, greatwall, burjalarab, fridge need `git fetch --deepen` first (README).
- First Saudi episode. Arabic closing lines in Saudi dialect: new kit survivalpromosa ("باقي قدامك ثلاثة زعماء." / "شوف
  المراحل الأربع كلها على قناتنا في يوتيوب، كيف تنبني." / "العالم الجاي قريب. اشترك، ولا الزعيم يفوز."), spec `ar:` block
  `promo: survivalpromosa`, `or_boss`, `next`. voices.yml untouched (its `ar` is Mansour already).
- New, tempo: the length window of make_vo_eleven.py slowed the show's 8-line Arabic script to x0.92 (sm02), while the
  builds around it play Mansour at x1.04 to x1.12. Now make_vo_eleven.py takes `--tempo` and scripts/make_voices.py
  (`show_tempo`) gives a show kit the mean tempo of its four builds (sm03: x1.12) and survivalpromo* kits x1.12. Builds
  are not touched by it.
- Voices: balance read first (19,234 of 613,234, 3%). Easton 42.76 s, 140 words: CI Whisper base.en and local Whisper
  small both differ only on homophones ("mud slides" -> "mudslides", "sails" -> "sales", "tonnes" -> "tons"); nothing
  reworded. Mansour: 8 lines, 611 characters, 49.98 s at x1.12, check_ar_voice 0-9% a line; closing lines 121 characters,
  2-5%. Whisper writes his qaf as g ("جدامك", "جريب"): the Saudi sound. 732 characters asked for in all; the account's
  counter read 19,588 afterwards.
- New in the layer: icons `rock`, `flat`, `down` (layout.ICON); spec keys `shot` / `still` now set for every level,
  because the default (the end of the hook) was two floors of the tower, a bare slope, a blueprint board. Liberty's
  camera pulls back earlier in the Arabic build, so its shot is per language (en 2.6, ar 1.85).
- Cuts (all -14.0 LUFS): English full 4:37.1 (true peak -2.3 dBFS, 86.8 MB, chapters 0:00 0:11 1:13 2:15 3:17 4:21),
  short 1:22.3 (-2.2, 39.5 MB); Arabic full 4:56.7 (-2.1, 88.6 MB, chapters 0:00 0:13 1:16 2:23 3:29 4:39), short 1:26.1
  (-2.0, 40.7 MB). Stills sheets and 140 frames pulled from the four finished files looked at (words, Arabic right to
  left, the right boss on each level); Whisper small on the finished mixes hears every new line in its place.
- Hand-off: media/sm03-en.mp4 + media/sm03-ar.mp4 and posts/sm03.yml on main with ALL six targets on hold (the Post
  workflow ran: state/sm03.json has no targets). kit/show/youtube/sm03.yml -> handoff.py pushed the two full cuts, the two
  thumbnails and sheet.json to the `show` branch (28c1b1f); every raw link answers 200 and `yt_desk.py plan` lists the
  four videos first. For Mon Nov 23 PT: Arabic full 09:00, English full 10:00, Arabic Short 10:30, English Short 12:15
  (YouTube, the main chat's 16:45 PT round); TikTok + Instagram Arabic 10:30 (18:30Z), English 12:15 (20:15Z) after
  `yt_desk.py release sm03`.
- For the build runs: media/sm01-survival-en.mp4 and media/sm02-*.mp4 may be retired (all their posts are sent, their
  YouTube uploads are in the ledger); media/sm03-* stays until its four posts are out.

## Nov 22 16:00 PT: desk round done early (check-in 15:40)
Verified: true worked: all 10 Studio uploads for Nov 23 went through with no daily-limit refusal (sm03 full+short and builds 64-66, both channels). Ledger updated, sm03 released, state/sm03.json has all four TikTok/Instagram targets scheduled (AR 18:30Z, EN 20:15Z). Episode 2 (sm02) is public everywhere. Studio showed "We are still checking your content" after Schedule: click "Got it" (the call 2 script now does it).

## Nov 22 2026 (evening run, 18:37 PT): 67 the Colosseum, 68 Taipei 101, 69 a dishwasher (for Mon Nov 23)
- TODAY Sun Nov 22 PT, TOMORROW Mon Nov 23 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT
  before the push). PST: Arabic Instagram 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 23, Arabic TikTok
  08:30 / 12:30 / 15:00 PT (2 h either side of the show's Arabic TikTok at 10:30 PT); English 13:30 / 16:00 / 18:30 PT =
  21:30Z Nov 23, 00:00Z / 02:30Z Nov 24. YouTube: desk.yml verified: true, so all three hold YouTube with `studio: 1`.
- Status 02:49Z (Nov 22 PT, builds 58-63): six builds out. English Instagram + TikTok all twelve, Arabic Instagram all
  six, Arabic TikTok four (60 and 62 "potential spam"; 48's requeue refused again at 01:30Z Nov 23). YouTube: 59 and 61
  through Buffer, 58 and 60 in Studio, 62 and 63 none (as planned). yt_desk check: nothing overdue.
- Arabic TikTok in error: 37, 48, 56, 60, 62. The queue held 9 of 10 (49 at 04:30Z Nov 23, 64-66, sm03, 50 and 42 on
  Nov 24, 54 and 55 on Nov 25), so nothing was requeued at once: the check-in at 11:20Z Nov 23 (03:20 PT) dispatches
  post.yml for this run's waiting Arabic TikToks and requeues ONE error (60 -> 01:30Z Nov 26); the rest one a day
  (04:30Z Nov 26, then 01:30Z / 04:30Z Nov 27 ...). Old failed Buffer YouTube posts are left alone (verified channels:
  YouTube is Studio's job now).
- Metrics 02:54Z: 198,833 views (+14,176). English TikTok nearly stopped showing new posts since Nov 21 (52-59 median 6
  views; only the Eiffel Tower broke out, 944). English Instagram pushed only 2 of Nov 21's six. Arabic Instagram builds
  52-57 median 1,162. Entry in claude/build-it-performance.md.
- ElevenLabs Pro: 19,588 of 613,234 used before the voices (3%); three Mansour voices 882 + 879 + 860 characters.
- New tool: kit/tools/check_en_voice.py (Whisper small, line by line, the Nov 15 method; also takes a mix: `... <kit>
  mix.wav lead=0.5`). It caught "masts" -> "masks" (now "poles"), "want out" -> "went out" (now "try to leave") and "Abu
  Dhabi" -> "Abu Dhabi Dhabi" (line 10 of 69 now "a dome that rains light"). SAY now maps "101" -> "one-oh-one", so the
  script, the captions and the cover keep "TAIPEI 101" while Easton says it right.
- Anchor lesson: English keys match by START of word, so "SHADE" found "shaded" first; colosseum.py takes the second
  match for English (`self.w("tag", "SHADE", 0.95, nth=1)`). Check that no key is the start of an earlier word in its line.
- Scenes (all v2 look 2):
  - colosseum.py (section, ring, gates, ruin, tag): section() = the amphitheatre cut across its short axis (STEPS seat
    profile, crowd_on_steps, the outer wall with corridors, masts + sailcloth that slides out from them, wind that fills
    it, ropes down to stone posts, the hypogeum with shafts, cages, capstans and men, a lion on the lift); ring() = the
    whole ellipse from outside and above, 40 bays a side on three tiers + attic, half columns, cornices, the bowl and
    crowd, the awning (only the back panels, so the bowl stays visible), gate numerals, crowd jam / flow, holes, and
    `broken` for the ring today. Hook: sails pulled over the crowd, a lion rising through a trapdoor, then a whip to the
    ring at "congrats". Tag: a parking lot from above, one tree, a car circling (AR: "تدوّر موقف بظل").
  - taipei.py (city, room, ball, tag): tower() in elevation (1 m = 2 units) bending with `sway` (offset grows with height
    squared), eight flared sections, a cut window with the ball (drawn larger than life); bamboo(); seismo(); fireworks
    for the closer (and the cover); draw_ball_room() = the damper floors in screen space: ball on four cables, four
    pistons, visitors, storm windows, `frame` tilts the floors (in step = growing, against = dying). Tag: a car hits a
    speed bump and the cup in the inset empties (AR: a tea glass on a white thobe).
  - dishwasher.py (kitchen, sink, box, arms, enzyme, old, tag): machine() front view with xray / door: two racks, plates
    (mid-tone colours: light plates bloom into white discs in the finishing pass), two spray arms foreshortened with jets,
    the sump puddle, scraps pulled into the filter, pump, heater, pipe with dash_line flow; sink() with a litre counter;
    arm_top() + sprinkler(); chain() + enzyme(); old_machine() + lady() + maid() for 1886. Tag: mom at the sink, the open
    machine as her drying rack (AR "نشّافة!").
- Pages: retired ep61 and ep63 (all posts sent): media/ 723 -> 640 MB before the six new videos (about 760 MB after).
  Every other build still has an Arabic TikTok to requeue (37, 48, 56, 60, 62) or scheduled (42, 49, 50, 54, 55), and
  64-66 carry `studio:` with slots on Nov 23. media/sm* untouched (the build runs never retire the show's files).
- Produce (one slug per run, 17-26 minutes each): Colosseum EN 68.8 s / AR 70.2 s, Taipei EN 69.3 s / AR 73.0 s,
  dishwasher EN 67.9 s / AR 71.6 s; all -14 LUFS, peaks -2.0 to -2.4 dBFS, covers in and inside the grid crop.
  Whisper small on the mixes (`check_en_voice.py series/voice/<kit> mix.wav lead=0.5 pause=0.6`): number formats and
  homophones only ("sails" -> "sales"). Posts: 67 + 69 pushed after "pages build and deployment" for d4b10bf succeeded,
  68 after the one for e43b8f9. State 04:11Z: every Instagram + TikTok target scheduled on Mon Nov 23 PT except the
  Arabic TikToks of 68 and 69 (queue full): 68's added at 04:34Z by a post.yml dispatch after 49 left at 04:30Z (12:30 PT
  slot), 69's by the
  11:20Z check-in (send_later trig_014RdivAr2wbjiU92Wt1axfA, which also requeues 60's Arabic TikTok to 01:30Z Nov 26).
- Check-in Mon Nov 23 03:20 PT (11:20Z): status 11:22Z: 49's Arabic TikTok went out at 04:31Z (its requeue), 64-65
  Arabic all out; all 12 Instagram + TikTok targets of 67-69 scheduled on Mon Nov 23 PT after post.yml added 69's Arabic
  TikTok (15:00 PT); 60's Arabic TikTok requeued to 01:30Z Nov 26 (17:30 PT Wed Nov 25): queue 10 of 10 again. Still in
  error: 37, 48, 56, 62 (next free 2-hour gaps 04:30Z Nov 26, then 01:30Z / 04:30Z Nov 27).

## Nov 23 2026 (midday run, 11:23 PT): 70 the Louvre Abu Dhabi, 71 a vacuum cleaner, 72 the Petronas Twin Towers (for Tue Nov 24)
- TODAY Mon Nov 23 PT, TOMORROW Tue Nov 24 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push). PST: Arabic 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z;
  English 06:00 / 08:30 / 11:00 PT = 14:00Z / 16:30Z / 19:00Z Nov 24. YouTube: desk.yml verified: true, so all three
  carry `hold: [en.youtube, ar.youtube]` + `studio: 1`.
- Status 19:28Z (builds 64-69 + sm03): 64 and 65 all out; 66 all but its Arabic TikTok ("potential spam" 14:00Z); 67
  Arabic Instagram out, Arabic TikTok refused (16:30Z), English 21:30Z; 68-69 scheduled for the afternoon; sm03 Arabic
  TikTok refused (18:30Z; the show run's job). Requeued 37's Arabic TikTok (fifth try) to 04:30Z Nov 26 (20:30 PT Wed).
  Still in error: Arabic TikTok 48, 56, 62, 66, 67 (+ sm03). Next free 2-hour gaps: 01:30Z / 04:30Z Nov 27, then Nov 28.
  Old failed Buffer YouTube posts (41-46, 49, 54, 57) left alone. yt_desk check: nothing overdue.
- ElevenLabs Pro: 20,859 of 613,234 used before the voices (3%). Mansour: louvre 879 characters + one remade line (L12
  "تحتها" was heard as "احتى" -> "تحت القبة"), vacuum 881, petronas 896, about 2,700 asked; the counter read 22,179 at 21:14Z.
- Voices: Easton louvre 64.29 s (226 words), vacuum 64.40 s (229), petronas 66.82 s (229; video 69.9 s, close to the
  70.5 s gate: keep Petronas-length scripts with four long numbers near 225 words). Mansour louvre 70.75 s, vacuum 71.41 s
  (x1.12 cap), petronas 69.00 s; check_ar_voice: only the digit stat lines flagged. Whisper small on the English voices:
  louvre L7 "rest it" -> "rested" (now "give it just four legs"), vacuum L9 "traps specks ... than a" (now "catches dust");
  English remade free. SAY now maps "nouvel" -> "noo-vel" (Whisper writes "Nouveau"); "Petronas" is written
  "Patronas"/"Patronus" (the right sound; the caption carries it).
- Research (WebSearch titles only, no agents): Louvre Abu Dhabi (louvreabudhabi.ae architecture, ArchDaily "engineering
  behind the dome", The National "final position for Louvre's 7000-tonne dome", "waterproofing work starts", "sea
  integration begins" / "museum on the sea" June 2016): 180 m, about 7,500 t, 7,850 stars in 8 layers (4 steel, 4
  aluminium), four hidden supports, the rain of light from palm-leaf roofs, 55 buildings like a medina, opened Nov 2017.
  Vacuum (Wikipedia / History.com / Smithsonian on Booth, Dyson's pages): Booth 1901, handkerchief on a dusty chair,
  'Puffing Billy' with hoses through windows; Dyson 5,127 prototypes, motors up to 125,000 rpm; HEPA 99.97% at 0.3 um.
  Petronas (Wikipedia, "Race to sky: How Japan, Korea built Malaysia's Twin Towers", FMT "5 fascinating facts", Otis):
  452 m, 88 floors, tallest 1998-2004, bridge on 41-42 at 170 m not bolted (slides), legs to floor 29, high-strength
  concrete (steel imports dear; twice the sway damping, twice the weight), site moved 60 m off cavernous limestone, 104
  piles up to 114 m, Hazama vs Samsung C&T / Kukdong.
- Scenes (all v2 look 2):
  - louvre.py (sea, plan, pit, beach): elevation 1 m = 4 units, sea level 0; dome lens d_top()/d_bot() (RX 360) with
    twinkling star holes, beams() = shafts + spots + falling specks (PLUS) through the holes, galleries() (BLD list,
    warm-lit at night), legs() x-ray, columns() forest, water() with the dome mirrored + sparkles; plan set =
    star_layers() (up to 8 lattices of eight-point stars on a sun disc), palm_top(), town_plan(); pit = a section with
    sheet piles, a pump, the yellow tub drawn with PathMeasure, the sea let back in; beach tag (umbrella from tent.py, dad
    = saudi_man in Arabic). Lessons: white galleries vanish on a pale noon sky (NOONP is deep blue now); Arabic labels need
    ASCII digits: Arabic-Indic digits come out reversed ("٤٥" was drawn "٥٤").
  - vacuum.py (room, can, carpet, bin, filter, street, tag): stick_vac() leaning ANG 28° (x-ray brush roll, crumbs up the
    wand, clear bin with a tornado and the dust level, motor fan, filter cap), rug(), room_bg(), broom() + dust_cloud(), a
    sealed can with air molecules + gauge(), fibres() + brush_roll(), a clogging bag vs a cyclone cone, the outlet +
    hair_mag(), Booth leaning onto the chair (person rotated 38°), booth_wagon() + horse(), robot_vac() + couch(). The stat
    camera zooms out (0.8) so the cards do not cover the vacuum.
  - petronas.py (city, ship, ground, bridge, race, tag): tower() in elevation (SECTIONS setbacks + pinnacle rings, sway
    grows with height squared, x-ray core + columns, the bridge slot), sky_bridge() (the deck keeps its length so its ends
    slide; legs to floor 29; bolts / bearings / snap), kl_city() with the KL Tower, ship() + price_tag(), a ground section
    at 2.2 px/m (limestone caves, the 60 m shift, 114 m piles), the race with crane() + flag() (jp / simplified kr), wifi().
    Lesson: lit silver towers blew out to white bars under the bloom: mid-grey SILVER, no add_glow on the towers.
- Produce: one slug per run (70 at 20:09Z, 71 at 20:23Z, 72 at 20:39Z): Louvre EN 67.4 s / AR 73.9 s, vacuum EN 67.5 /
  AR 74.5 s, Petronas EN 69.9 / AR 72.1 s; all -14 LUFS, peaks -1.9 to -2.8 dBFS, covers in and inside the grid crop.
  Whisper small on the mixes (`check_en_voice.py series/voice/<kit> mix.wav lead=0.5 pause=0.6`): number formats,
  a/the, Nouvel -> "Nouveau", Petronas -> "Patronas".
- Pages: retired ep49, ep64, ep65 (all posts sent; 64-65 in the Studio ledger): media/ 750 -> 651 MB before the six new
  videos (about 770 MB after). Next: 66-69 once their Arabic TikToks are out; 42, 50, 54, 55, 60, 37 after their requeues.
- Lineup: 80 Jeddah's giant sea fountain, 81 a zipper, 82 the Hong Kong-Zhuhai-Macau Bridge appended (checked by title).
- Arabic TikTok queue after 72: 10 of 10 (69, 50, 42, 54, 55, 60, 37, 70, 71, 72). Room comes back as 69 (23:00Z), 50
  (01:30Z), 42 (04:30Z) and 70 (08:00Z Nov 24) go out: the show's sm04 and the evening run's third Arabic TikTok may wait
  for a post.yml dispatch after one of those times.
- Status 21:22Z: 68's Arabic TikTok was refused too ("potential spam" at 20:30Z), 68's Arabic Instagram out at 20:03Z,
  66's English out at 19:05Z. Not requeued (the Arabic TikTok queue is 10 of 10). Arabic TikTok in error now: 48, 56,
  62, 66, 67, 68 (+ sm03). Free 2-hour gaps for them start at 01:30Z / 04:30Z Nov 27.

## Nov 23 2026, 13:55 PT: the hook rules (from build 73 on, both languages, both runs)
The owner brought a checklist ("I got this advice so let's check them out ... I don't want to stay stuck at 1,000 views,
so check if: specific clear hook, 3rd grade vocab, use names/numbers in hook, relatable topic, hook is NOT boring, cut
fluff, open loop"). The main chat checked builds 1-72 against it with state/metrics.json of Nov 23 02:54Z. Full study:
project doc claude/build-it-hook-checklist.md.
- What it found. Line 1 has drifted: builds 1-20 said it in 17 words and 4.2 s (Arabic 12 words, about 4 s), builds
  64-72 need 25 words and 6.6 s (Arabic 18 words, 6.8 s), two or three facts chained with commas, a 9th-grade sentence
  (builds 1-20: 5th grade). The first problem is now told by 10.6 s (was 8.4 s); the average TikTok viewer is gone by
  15 s in English and 11.6 s in Arabic. Same pace era (builds 1-39), short hook against long hook: English Instagram
  42% watched against 37% (29 s against 26 s) and 2,099 against 1,834 views; Arabic Instagram 32% against 29% and 286
  against 176 views; TikTok shows no difference. Small samples (15 to 24 posts a side), so this is a lean, not proof;
  the topic still decides more (turbine, wind tower, electric car and falaj were hits with long hooks). A number in the
  hook did not lift views by itself. The whole script's reading level (median grade 4.7) shows no link to watch time;
  the hook's does.
- THE RULES (write them into every new script; nothing already made is redone):
  1. Line 1: the series' frame stays ("If you ..., congrats, you just built X." / "لو ...، مبروك، كذا سويت لك ..."),
     but with ONE picture, no comma before "congrats" / "مبروك": at most 18 English words and 5.0 s spoken, at most 13
     Arabic words and 5.5 s. Words a nine-year-old uses. Models: "If you put a hotel on a boat, congrats, you just
     built a cruise ship." "If you build a train with a bird's beak for a nose, congrats, you just built a bullet train."
  2. The second fact you cut from line 1 (the number, the "then ...") opens line 2. The first problem must be fully
     told by 9.5 s in English and 10.0 s in Arabic.
  3. One name or one number in the hook is welcome when it fits in those words (the build's name is already on the
     cover frame); never both a number and a second clause.
  4. Open loop: line 2 tells the first danger AND raises one real question that only the reveal (line 11) answers; line
     11 answers it in its first sentence. A real fact, never an empty "wait for it". Example for Taipei 101: line 2
     "But typhoons hit this city every year. So why is it still standing?", line 11 "In twenty fifteen a typhoon
     swung the ball a full meter, and the tower stood calm."
  5. Plain words everywhere: aim for a reading grade of 4.5 or lower for the English script (the tool lists the long
     sentences and the 3-syllable words to swap; the build's own name and real part names may stay). Arabic: everyday
     Saudi words, one idea a sentence.
  6. Cut fluff: one fact a line, no stacked adjectives ("giant golden", "whole"), no line over 22 words.
  7. Relatable: the first number gets a comparison a child knows (cars, buses, a football field), and the topic rules
     of claude/build-it-performance.md stay (famous places with a story, everyday things).
- THE CHECK: from the kit folder, `python3 -I tools/check_hook.py <kit>` after writing the scripts, and again after
  the voice job (it then reads the spoken seconds). It must print no FAIL before you animate (the scene's word anchors
  depend on line 1). Two rewrite passes at most; if a FAIL remains, ship and say why in these notes. "aim for" lines
  are advice, not failures.
- THE TEST: the evening run's numbers study compares builds 73 and later with builds 64-72 at the same age (English
  and Arabic Instagram: average time watched / length, and views; TikTok after 3 days) and writes the result into
  claude/build-it-performance.md. Tell the owner the result in the evening message of Nov 28.
- Not changed: the 4-minute show's opening lines (already short), covers, closer, tag joke, line 10.

## Nov 23 2026, ~18:30 PT: Survival Mode 4 finished by the main chat
The show run of Nov 23 stopped at 13:36 PT on Claude's usage limit (ROUTINE_RUN_FAILURE_REASON_USAGE_LIMIT_REACHED), after its spec and voices were pushed. The main chat built the four cuts (EN full 4:40, short 1:23; AR full 4:54, short 1:28; all -14.0 LUFS, peaks -2.0 to -2.3 dBFS; stills sheets looked at), wrote posts/sm04.yml and kit/show/youtube/sm04.yml from sm03, ran handoff.py, uploaded the four videos in Studio for Tue Nov 24 (AR full 09:00, EN full 10:00, AR Short 10:30, EN Short 12:15 PT) and released the TikTok + Instagram posts. Builds 70-72 also uploaded (6 videos). sm03 Arabic TikTok failed at 10:30 PT Nov 23: requeued to 02:00Z Nov 25 (18:00 PT Nov 24). The afternoon round prompt now says to finish a failed show run the same way.

## Nov 23 2026 (evening run, 18:37 PT): 73 the Lighthouse of Alexandria, 74 Maraya, 75 Chand Baori (for Tue Nov 24)
- TODAY Mon Nov 23 PT, TOMORROW Tue Nov 24 PT (`TZ=America/Los_Angeles date` first; every at: turned back into PT
  before the push). PST: Arabic Instagram 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 24, Arabic TikTok
  08:30 / 12:30 / 15:00 PT (2 h either side of the show's Arabic TikTok at 10:30 PT); English 13:30 / 16:00 / 18:30 PT =
  21:30Z Nov 24, 00:00Z / 02:30Z Nov 25. YouTube: desk.yml verified: true, so all three hold YouTube with `studio: 1`.
- Status 02:45Z (Nov 23 PT, builds 64-69): six builds out. English Instagram + TikTok all twelve, Arabic Instagram all
  six, Arabic TikTok only 64 and 65 (66-69 "potential spam"; 50's requeue refused again at 01:30Z Nov 24). YouTube: all
  six in Studio (ledger), sm03 too. yt_desk check: nothing overdue. Arabic TikTok in error: 48, 50, 56, 62, 66, 67, 68,
  69; the queue is 10 of 10 (37, 42, 54, 55, 60, 70-72, sm03, sm04), so nothing was requeued.
- Metrics 02:49Z: 215,479 views (+16,646). Pisa's Arabic TikTok 1,247 (the best Arabic TikTok since Nov 16); English
  TikTok near zero for a third day (58-64: 1-12 views); Arabic Instagram 58-63 median 1,505. Entry in
  claude/build-it-performance.md.
- First builds written to the hook rules (check_hook.py: all pass). English hooks 15-16 words, spoken 4.5-4.8 s, first
  problem by 8.5-9.2 s; Arabic hooks 12 words, 4.1-4.6 s, problem by 7.8-9.5 s. Lesson: check_hook's reading grade
  counts long names, so "the Lighthouse of Alexandria" left room for only one plain picture ("If you top a giant tower
  with fire"; "a fire on top of a skyscraper" failed at grade 7.8).
- Voices: ElevenLabs Pro 23,928 of 613,234 used before (4%), 30,241 after (other projects ran at the same time; ours
  about 2,500 characters: 810 + 821 + 822 + one remade closer line). Easton pharos 61.9 s (215 words), maraya 61.3 s
  (216), stepwell 61.0 s (213): short of 62 s but the videos are 64-65 s, inside the gate. Mansour 66.0 s each (tempo
  1.00-1.12). Whisper small on the English voices: "thirty-floor" -> "34" (now "a building with thirty floors"), "It
  guided ships" lost "It" (now "This tower guided ships"), "in mirrors" -> "and mirrors" (now "with mirrors"); English
  remade free. SAY now respells maraya -> "mah-rah-yah" (Whisper writes "Mariah" / "Mara Ya"), chand -> "chahnd", baori ->
  "bow-ree" (Whisper writes "Chanbo-ri"); the captions carry the names. check_ar_voice: only the digit lines over 10%
  except stepwell's closer, where the bare name "تشاند باوري" was heard "جنبا ور" (15%): the closer became "بير تشاند
  باوري" (one line remade, 11%), which also puts "بير" on the Arabic cover.
- Research (WebSearch titles only, no agents): Lighthouse of Alexandria (Wikipedia, World History, AramcoWorld on Ibn
  al-Shaykh, Archaeology magazine July 2025 "Submerged blocks lifted from seafloor": 22 blocks, Qaitbay citadel on its
  site); Maraya (Guinness 2020 "largest mirrored building", 9,740 m2, Giò Forma, Guardian Glass); Chand Baori
  (Wikipedia, Incredible India, India Water Portal: 3,500 steps, 13 levels, about 30 m, 5-6 °C cooler at the bottom,
  8th-9th century). Maraya's panel gaps and coating are said as general façade practice, not as Maraya specifics.
- Scenes (all v2 look 2):
  - pharos.py (harbor, far, ramp, street): tower() in elevation (1 m = 6 units, sea level 0): square tier, octagon tier
    with angled faces, cylinder, lantern with a bronze dish beside the flames (rays flame -> dish -> sea), a statue;
    `built` reveals it bottom-up, `dark` makes it a black shape, `fall` drops the tiers into the sea; galley() (an old
    ship with a striped square sail, tilt/sink/lamp), rocks_under() (x-ray reefs), water() with the beam's sparkles,
    seabed() with 22 blocks and one lifted on a crane cable; the ramp set is the tower cut open with a zigzag ramp and
    donkey_side() walking it (PathMeasure); tag: a delivery scooter circling identical houses while you wave a phone
    torch from a balcony. Light stone on a pale sky bloomed: day scenes use a deep blue DAYP.
  - maraya.py (valley, panel, home): landscape() = rounded sandstone outcrops (cliff_shape with quad bulges) on both
    sides of the hall, a far mesa, acacias; hall() is a box whose mirror shows the landscape flipped (saveLayer + clip,
    sky drawn in screen space), panel seams that fade as it "vanishes", a sheen; panel set: 2 x 3 panels that grow and
    shrink day/night and crack, then gaps, a sandstorm that dulls them and a coating that sends the sand back. Lesson:
    cliffs placed beyond the camera's width left a flat orange frame: put their inner edges just behind the hall.
  - stepwell.py (well, lobby): well() in section: back wall of zigzag double flights per floor (zig_stairs), side walls
    that go from straight (lean 0) to 13 stepped floors (lean 1), a green pool with a level, rain, caving chunks, one
    narrow stair for break4; `dug` 0 fills the frame with earth (otherwise the sky showed under the ground).
- Pages: media/ was 817 MB with no build fully sent. Retired ep48, ep50 and ep56 (their only unsent posts are Arabic
  TikToks in error that keep failing): 817 -> 699 MB before the six new videos (about 800 MB after). If a later run
  wants to requeue one of those three, restore its media from git history first (Buffer may fetch it again).
- Lineup: 83 a Thermos flask, 84 the Hoover Dam, 85 the Dubai Frame appended (checked by title: usbr.gov "one solid pour
  would take 125 years", Gulf News Dubai Frame sky walk at 150 m, Royal Institution / Britannica on Dewar's flask).
- Produce reports: pharos EN 65.0 s / AR 69.1 s, maraya EN 64.4 / AR 69.1, stepwell EN 64.1 / AR 69.1 (all -14 LUFS,
  covers true). Whisper small on the three English mixes: only numbers as digits and the names Maraya / Chand Baori
  (CI's smaller model wrote "with 34s" for pharos line 3; small hears "with 30 floors", so it was left).
- Posts: 73 + 74 pushed 04:13Z (after the Pages deploy of f783904 succeeded), 75 at 04:27Z (after 33b3a3c's deploy;
  Pages runs were cancelled by other projects' pushes for 15 minutes in between). State 04:16Z: 73 and 74 English
  Instagram + TikTok and Arabic Instagram scheduled at their Tue Nov 24 PT times; state 04:30Z: 75's the same, and
  73's Arabic TikTok got in at 16:30Z (42 had gone out at 04:30Z). The Arabic TikToks of 74 (20:30Z) and 75 (23:00Z)
  wait for queue room (10 of 10): check-in of this session at 11:20Z Nov 24 (send_later trig_01EoaDvsSa6p8qmJqLjJAEsA)
  dispatches post.yml once 70 (08:00Z) and 71 (11:00Z) have gone out. Errors 48, 50, 56, 62, 66-69 were not requeued
  (no room; free 2-hour gaps start 01:30Z / 04:30Z Nov 27). Watch: 54's requeue (01:30Z Nov 25) and sm03's (02:00Z
  Nov 25) are only 30 minutes apart, so one may be refused as spam; left alone (sm03 is the show's).
- Check-in 11:20Z Nov 24: nothing to dispatch. Other pushes' post.yml runs had already added the waiting Arabic
  TikToks (74 at 08:40Z, 75 at 11:08Z), so 73-75 are all scheduled: 08:30 / 12:30 / 15:00 PT Tue Nov 24 (queue 10 of 10).


## Nov 23 20:45 PT: NEW STYLE for every build: Seedance (owner approved)
- Owner after the Taipei 101 sample (Seedance footage only, cinema captions): "We can start making all our next
  videos like that? Change the plans to the new one." Recipe: series/SEEDANCE_STYLE.md (two 6-shot Seedance jobs per
  build, tools/seedance_cut.py, tools/seedance_publish.py writes media/ + review/ like produce.yml). This is the look
  the STYLE paragraph of the production prompts waits for: follow it from the Nov 24 runs on.
- Footage queue: higgsfield/queue.yml (76 cooker, 77 Golden Gate, 78 air fryer, 79 Kuwait Towers, 80 Jeddah
  fountain, 81 zipper queued). The hourly task "Higgsfield runner" makes them on the owner's Chrome.
- Free Seedance video ends Nov 28: bank footage until then. After that the same on-screen style runs on free
  unlimited pictures (GPT Image 2.6 / Nano Banana Pro / Seedream) with slow zoom; the cutter takes .png shots.
- Owner: the Easton voice is "annoying". Four ElevenLabs samples sent (Dan XA3P1cj7XJexe6Zq0ATX, Larry
  fIGaHjfrR8KmMy0vGEVJ, Liam VCgLBmBjldJmfphyB8sZ, Brian nPczCjzI2devNBz1zQrb); voices.yml en changes when he picks.
- Nov 23 21:59 PT: English voice is now J. Ballen (ElevenLabs 2LxhCRvenFtT95JOekmF, Southern storyteller with comic
  timing), owner's pick. voices.yml en switched. English costs about 1,000 ElevenLabs characters a build now, so the
  Build-It daily cap goes from 8,000 to 12,000 (6 builds x EN+AR ~ 11,400; the month still fits the 613k plan).
  Write the jokes for his timing.
- Nov 23 22:04 PT, owner on the English voice: "make his role kinda funny, like he is almost gonna laugh while
  talking, and add some humor words like he is talking to the viewers". English is J. Ballen on eleven_v4 with
  audio tags (voices.yml). HOW TO WRITE EVERY ENGLISH SCRIPT NOW (sample: series/sample_tpf_lines.txt, video
  sent 22:15 PT): start most lines with a tag ([amused], [playful], [chuckles], [laughs softly], [warmly], [proudly];
  [laughs] / [laughs harder] on the tag joke), talk to the viewer ("Y'all", "Now listen", "I'm serious", "oh boy",
  "Yes... a dishwasher"), keep the facts. Tags never reach the captions (make_vo_eleven strips them).
  LENGTH: he is slow and the laughs take time: 217 words = 93 s. Write about 160-170 words (14 lines) to land near
  70 s, and keep the hook line under 15 words. v4 has no speed setting; do not speed him up more than 1.1x.
- OVERRIDES for the two production prompts (midday 11:23 and evening 18:37), from Nov 24 on. Where a prompt says
  otherwise, these win:
  1. Look: Seedance builds (series/SEEDANCE_STYLE.md). Skip step 5 (v2 scene) and produce.yml; make the build with
     tools/seedance_publish.py, episodes.yml line `look: sd`. Take the LINEUP builds in order, but only ones whose
     two clips are `status: done` in higgsfield/queue.yml (ai_media.py get them); a slot with no ready footage gets
     the next ready build, and v2 only if none is ready. Never generate on Higgsfield in a scheduled run.
  2. English script: about 160-170 words (not 210-230), Ballen's funny delivery with [audio tags]; English voice up
     to about 74 s is fine (not 67); gates are seedance_publish's (EN 55-75 s, AR 55-85 s, -15..-13 LUFS).
  3. Each line must fit its shot: watch the clips (one frame per shot) before writing, and match line N to shot N
     (shot plan table in SEEDANCE_STYLE.md). Lines 12-13 use the still or the best A shot.
  4. ElevenLabs: Pro plan since Nov 22 (613,234 characters a month, resets Dec 22); the Build-It share is about
     12,000 characters a day. The "Creator, 23,000 left" line in the prompts is out of date.
- Nov 23 22:36 PT, owner: "I approve the new English voice with the sense of humor." Ballen + v4 tags is FINAL for
  English. He asked to try the same in Arabic: sample sent 22:55 PT (Mansour on eleven_v4 with the same tags, Saudi
  lines that talk to the viewer: series/sample_tpf_lines_ar_sa.txt; 156 words = 87 s, so Arabic needs ~125-135 words).
  Until he answers, Arabic builds stay on eleven_multilingual_v2 (voices.yml ar unchanged).
- Nov 23 23:01 PT, owner: "Love it we gonna use those voices and style for our next future videos." Arabic Mansour on
  eleven_v4 with funny tags is FINAL (voices.yml ar switched). Arabic scripts: talk to the viewer in Saudi, ~125-135
  words, voice <= ~80 s (gate 55-85 s); speed no more than 1.1x.
- Same message: owner asked about 16:9. Answer: Shorts/Reels/TikTok need 9:16, so SHORTS STAY 9:16 (Higgsfield stays
  9:16). 16:9 only for long YouTube videos (the 4-minute show). Never leave Higgsfield on 16:9 for a short build.
- Nov 23 23:53 PT, owner, STANDING TARGET: every day 6 shorts + 2 long videos, each in Arabic AND English, posted on all
  social media (shorts: YouTube Shorts, TikTok, Instagram; long videos: YouTube, 16:9 allowed for long). If Higgsfield
  refuses (busy slot: another chat runs scheduled jobs on the same account), schedule a retry (send_later 12 min) and keep
  retrying until the target is reached. A Cloudflare "Verify you are human" box is NOT a refusal to retry past: never click it,
  tell the owner. Higgsfield shorts stay 9:16.
- Nov 24 01:00 PT: build 78 (air fryer) is ALREADY MADE and checked, EN + AR: media/airfryer-b78-en.mp4 (73 s) and
  media/airfryer-b78-ar.mp4 (77 s), covers in review/airfryer-b78/cover_{en,ar}.jpg, spec kit/episodes/airfryer_sd.json.
  Owner saw both and said "everything looks great". Do NOT remake it: post it in the next free slots (standing approval:
  check, post, he removes what he dislikes). Builds 76 (cooker) and 77 (Golden Gate) are also ready as footage.
  Build 79 (Kuwait Towers): clip A fetched, B generating (kuwait-A/B in higgsfield/queue.yml).
- Build 79 Kuwait Towers made (VOICE_SPEED=1.08 on seedance_publish): media/kuwaittowers-b79-en.mp4 74 s, -ar.mp4 76 s, covers in review/kuwaittowers-b79/. Must be posted.
- Build 80 King Fahd's Fountain made (VOICE_SPEED=1.04): media/fountain-b80-en.mp4 72 s, -ar.mp4 69 s, covers review/fountain-b80/. Must be posted. Build 81 zipper: zipper-A fetched, zipper-B generating (02:18 PT).
- Build 81 zipper made (VOICE_SPEED=1.08): media/zipper-b81-en.mp4 73 s, -ar.mp4 70 s (AR audio re-normalised with ffmpeg loudnorm two-pass to -14.3 LUFS / -1.0 dBFS after the first cut measured -15.2). Must be posted. Tease shot in B4 looks like Golden Gate, not HZMB. hzmb-A generating since 02:31 PT.
- Build 82 HZM Bridge made (no speed-up needed): media/hzmb-b82-en.mp4 71 s (audio re-normalised, loudnorm two-pass), -ar.mp4 67 s. Must be posted. Tease = Thermos (build 83). thermos-A generating. Queue label "taipei = build 83" is wrong (taipei is LINEUP 68).
- Build 83 Thermos flask made (VOICE_SPEED=1.07, both passed gates): media/thermos-b83-en.mp4 71 s, -ar.mp4 67 s. Must be posted. Tease = Hoover Dam (build 84): hoover-A generating since ~03:38 PT, hoover-B todo. Minor: line 8 picture shows a steel flask falling (glass shot is B2 in the clip).
- Build 84 Hoover Dam: both clips fetched (hoover-A hf_113552, hoover-B hf_115235); episode next. Build 85 Dubai Frame: dubaiframe-A generating, B todo.
- Build 84 Hoover Dam made (VOICE_SPEED=1.06, both passed): media/hooverdam-b84-en.mp4 73 s, -ar.mp4 71 s. Must be posted. Tease = Dubai Frame (build 85): dubaiframe-A done, B generating. Note: hoover-B had no style line; look is fine.
- Build 85 Dubai Frame made (VOICE_SPEED=1.10, both passed): media/dubaiframe-b85-en.mp4 74 s, -ar.mp4 72 s. Must be posted. Tease = kettle (build 86): kettle-A done, kettle-B generating.
- Build 86 Electric kettle made (VOICE_SPEED=1.06, both passed): media/kettle-b86-en.mp4 73 s, -ar.mp4 71 s. Must be posted. Tease = hot air balloon (build 87): balloon-A generating since 05:50 PT, balloon-B todo.
- Build 87 Hot air balloon made (VOICE_SPEED=1.05, both passed): media/balloon-b87-en.mp4 72 s, -ar.mp4 69 s. Must be posted. Tease = Pont du Gard (build 88): pontdugard-A generating since 06:37 PT, B todo; noor-A/B (build 89) todo.
- Build 88 Pont du Gard made (VOICE_SPEED=1.11, both passed): media/pontdugard-b88-en.mp4 74 s, -ar.mp4 70 s. Must be posted. Tease = Noor Ouarzazate (build 89): noor-A generating since 07:13 PT, noor-B todo.
- Build 89 Noor Ouarzazate made (VOICE_SPEED=1.09, both passed): media/noor-b89-en.mp4 74 s, -ar.mp4 73 s. Must be posted. Tease = ballpoint pen (build 90): pen-A generating since 07:52 PT, pen-B todo; arch-A/B (build 91) todo.
- Build 90 ballpoint pen made (VOICE_SPEED=1.10 after 1.07 gave EN 76 s): media/pen-b90-en.mp4 74 s, -ar.mp4 73 s, post file posts/ep90-pen.yml. Tease = Gateway Arch (build 91): arch-A generating since 12:05 PT, arch-B todo. Builds 78-89 post files were missing; created Nov 24, queued on Buffer.

## Nov 24 2026 (midday run, 11:23 PT): 76 a pressure cooker, 77 the Golden Gate Bridge (Seedance; post Thu Nov 26)
- TODAY Tue Nov 24 PT, TOMORROW Wed Nov 25 PT, but TOMORROW was already full: the main chat posted builds 78-90 every
  2.5 h (EN 21:00 PT Nov 24 -> 03:00 PT Nov 26, AR 00:00 PT Nov 25 -> 06:00 PT Nov 26), about 9-10 builds per language
  on Nov 25 PT, and all four Buffer queues were 10 of 10 (25 targets waiting). So this run's builds take the next two
  slots of that 2.5 h grid after 90, on Thu Nov 26 PT: 76 EN 05:30 PT (13:30Z), AR Instagram 08:30 PT (16:30Z), AR
  TikTok 12:30 PT (20:30Z); 77 EN 08:00 PT (16:00Z), AR Instagram 12:00 PT (20:00Z), AR TikTok 15:30 PT (23:30Z) (Arabic
  TikToks 3 h apart and 2 h from the show's 10:30 PT; Arabic Instagram clear of the show's 10:30). FOR THE MAIN CHAT AND
  THE EVENING RUN: schedule 91 after 77 (EN from 18:30Z, AR from 21:30Z Nov 26), because 77's line 10 promises the
  Gateway Arch. Posting order 89 -> 90 -> 76 -> 77 -> 91: 90's own promise of the arch arrives two posts late.
- Only two builds: 90 (pen) was being made by the main chat (scripts 11:39 PT, posted 12:02 PT) and no other footage was
  done (arch-A/B, seatbelt-A/B todo at 11:45 PT). No v2 build: the v2 fallback is for days with empty slots, and the
  queues were overfull. 76-77 were the footage-ready LINEUP entries nobody had made.
- 78-90 were not in episodes.yml, so the LINEUP rule would have let a run pick them again: episodes.yml now lists them
  (look: sd, media slugs <kit>-bNN) and LINEUP 78-90 say "made by the main chat".
- FIXED, seedance_cut.py Arabic captions: two white words side by side merged into one libass run, and libass reversed
  them inside it, so in every 3-word chunk the words swapped places whenever the first or the last word was gold (the
  word order jumped as the highlight moved: "الألواح العادية الشمسية" in noor-b89-ar at 7.9 s). Now each word alternates
  two whites (&H00FFFFFF / &H00FEFEFE). EVERY Seedance Arabic video made before 12:30 PT Nov 24 (78-90) has the bug;
  they are already queued in Buffer, so a re-cut needs a new file name and an edit of the Buffer post (the main
  chat's call; the owner was told).
- New: a shot may carry "len" (seconds of footage to use); the cutter slows that shot to fill its line, so a long line
  no longer runs into the next Seedance shot. 76-77 use one detected shot per line (ffmpeg scdet threshold 4; cuts
  near 5/10/15/20/25 s, some shots have a second cut inside). 77's line 10 uses pen-B4 (the Gateway Arch at sunset):
  goldengate-B4 is an air fryer (78), already posted.
- post.py now fills free Buffer queue places in posting order (earliest fixed time first), not in file-name order:
  ep76/ep77 sorted before ep78-89 and would have jumped the queue ahead of posts due a day earlier.
- seedance_publish.py keeps the other language in report.json when one language is made again.
- Scripts (Ballen / Mansour v4 tags, 178-181 EN words, 133-138 AR words): cooker hook "this pot gets water hotter
  than boiling", the Andes kitchen, lid + rubber seal, rattling pot, weight that whistles, a bean skin plugs it, the
  melting backup plug, the lid lock pin, India counts whistles; Golden Gate hook "its famous orange started out as the
  undercoat", tides/waves/fog, the concrete tub pumped dry, a gray tower lost in fog, Morrow kept the orange (the Navy
  wanted bumblebee stripes), 27,572 wires a cable, the net and the Halfway to Hell Club (19 men), 200,000 walkers on
  opening day. Arabic tags: "وبتلبس المرقة", "امش عليه بشماغك الجديد... والهوا ياخذه ذكرى". Research: WebSearch titles
  only (Wikipedia pressure cooking / steam digester / high-altitude cooking, TTK Prestige and Wonderchef whistle guides,
  Presto manuals; NPR "accidental color", goldengate.org "a bathtub for the south tower", "cross section of a main
  cable", Wikipedia Half Way to Hell Club, History.com "6 things", May 27 1937 opening).
- check_hook.py: "Y'all," / "يا جماعة،" reads as a second picture (the old frame's comma test) in the Seedance style;
  timings after one rewrite pass: cooker EN hook 5.0 s, problem by 10.4 s; AR 4.7 / 10.2 s; Golden Gate EN 5.3 / 9.7 s,
  AR 5.4 / 10.1 s (better than 78-90, which tell the problem at about 12.7 s). Shipped.
- Whisper small on Ballen: "rubber ring" -> "rain" (now "rubber seal"), "Golden Gate" -> "Golden Day" (now "San
  Francisco's Golden Gate Bridge"), "in fog" -> "and fog" (reworded twice), "Hell Club" -> "Hill Club" (caption carries
  it). Mansour: "تسعطعش" heard "ساطع" (now "تسعة عشر"); "قدر الضغط" is heard "قدرة وغضب" but "اضغط" is heard right (left).
- Voices (tempo 1.12 both, no VOICE_SPEED): cooker EN 68.5 s / AR 67.7 s; Golden Gate EN 72.8 s / AR 71.2 s.
  ElevenLabs: about 5,100 characters with the remakes (EN 1,130 + 1,170, AR 920 + 974, remakes 335 + 243 + 239 + 119).
- Videos (seedance_publish, gates ok): ep76-cooker EN 69.9 s -14.7 LUFS / AR 69.1 s -14.9; ep77-goldengate EN 74.2 s
  -14.9 / AR 72.6 s -15.0 (EN close to the 75 s gate). Whisper small on both English mixes: number formats only.
- Pages: retired ep42, ep62, ep66-ep72 (sent, or only refused Arabic TikToks left; 66-72 in the Studio ledger):
  media/ 1.4 GB -> 1.06 GB, about 1.15 GB with 76-77. 78-90 alone are about 640 MB: retire them as their posts go out.
- Status 19:37Z: Nov 24 PT 70, 71 all out; 72 all but its Arabic TikTok (spam, 14:00Z); 73 Arabic Instagram out, its
  Arabic TikTok refused (16:30Z); sm04's Arabic TikTok refused (18:30Z). Arabic TikTok in error: 48, 50, 56, 62, 66-69,
  72, 73 (+ sm04). Not requeued: every queue is 10 of 10 with 25 new targets waiting, and a requeue takes a place
  from them. yt_desk check: nothing overdue.
- LINEUP: 96 a hand warmer, 97 the Museum of the Future, 98 Jewel Changi's Rain Vortex, 99 instant noodles appended.
- State (posting run 20:56Z, the first with the due-time order): the 8 Instagram + TikTok targets of 76-77 wait for
  queue room (every channel 10 of 10; 82-90 go first); the 4 YouTube targets hold for Studio. Post files pushed 20:53Z
  after the Pages deploy of 5165d15 succeeded. Check-in of this session at 12:50Z Nov 26 (trig_01GDbqqo7WNFquMfMEy6P1V4)
  dispatches post.yml if any still waits. The main chat was making 91 (arch, line 10 -> seatbelt) at 12:45 PT.
- Build 91 Gateway Arch made (VOICE_SPEED=1.13): media/arch-b91-en.mp4 74 s, -ar.mp4 72 s, post file posts/ep91-arch.yml. Tease = car seatbelt (build 92): seatbelt-A generating since ~12:45 PT, seatbelt-B todo; Huajiang (93) is teased by seatbelt-B.
- Build 92 seatbelt made (VOICE_SPEED=1.13): media/seatbelt-b92-en.mp4 72 s, -ar.mp4 72 s, post file posts/ep92-seatbelt.yml. Tease = Huajiang Grand Canyon Bridge (93): huajiang-A done, huajiang-B generating since 13:45 PT; then smoke alarm (94).

## Nov 24 2026 (evening run, 18:37 PT): 94 a smoke alarm, 95 the Falkirk Wheel (Seedance; post Fri Nov 27)
- TODAY Tue Nov 24 PT, TOMORROW Wed Nov 25 PT, but Wednesday was already full (the main chat's 78-87 English and
  78-87 Arabic, every 2.5 h) and Thursday held 88-90, 76, 77, 91, 92. So 94 and 95 post on Fri Nov 27 PT, right after
  the slot kept free for 93 (93's line 10 promises 94): 94 EN 06:00 PT (14:00Z), AR Instagram 00:00 PT (08:00Z), AR
  TikTok 03:30 PT (11:30Z); 95 EN 08:30 PT (16:30Z), AR Instagram 03:00 PT (11:00Z), AR TikTok 06:30 PT (14:30Z).
  Every at: turned back into PT before the push. YouTube: verified, so both hold it with `studio: 1`.
  NEXT FREE SLOTS AFTER 95 (for the runs of Nov 25; 96 goes first, 95's line 10 promises it): Fri Nov 27 English from
  11:00 PT, Arabic Instagram from 06:00 PT, Arabic TikTok from 12:30 PT (3 h after 95's 06:30 PT would be 09:30 PT, but
  that is within 2 h of the show's Arabic TikTok at 10:30 PT).
- 91 and 92 (main chat) were written at the same times as 76 and 77 (EN 13:30Z / 16:00Z Thu): moved after 77, as the
  midday run asked: 91 EN 10:30 PT, AR Instagram 14:30 PT, AR TikTok 18:30 PT; 92 EN 13:00 PT, AR Instagram 17:00 PT,
  AR TikTok 21:30 PT (Thu Nov 26). Nothing of them was on Buffer yet. 93's slot (kept free, LINEUP 93): EN 15:30 PT
  Thu, AR Instagram 19:30 PT Thu, AR TikTok 00:30 PT Fri.
- Builds picked: 93 (Huajiang) has scripts, voices and a spec from the main chat (14:04 PT) but no video: left to it.
  94 and 95 were the footage-ready LINEUP entries nobody had made (falkirk-B was fetched at 18:52 PT); 96 (hand warmer)
  had no footage (handwarmer-A not started at 19:26 PT), so two builds, no v2 (queues overfull, slots full for days).
  episodes.yml now lists the main chat's 91-92; LINEUP 91-92 say "made by the main chat".
- Status 02:48Z: Nov 24 PT six builds out (70-75): EN Instagram + TikTok all twelve, AR Instagram all six, AR TikTok
  70, 71, 75 (72-74 and sm04 refused). Arabic TikTok in error: 48, 50, 54, 56, 62, 66-69, 72-74, sm03, sm04; not
  requeued (every queue 10 of 10 with 25 new targets waiting). yt_desk check: nothing overdue.
- Metrics 02:56Z: 220,177 views (+4,698; Arabic Instagram +1,034 against +5,805 the day before). Arabic Instagram now
  stalls every other reel like English (64-69 median 175 views against 1,507 for 58-63). Entry in
  claude/build-it-performance.md; the owner is told ~6 a day per language looks like what the numbers support.
- Pages: retired ep54 (only a refused AR TikTok left) and ep73-75 (sent; Studio done): media/ 1.3 -> 1.15 GB before
  94-95 (+92 MB). 78-92 are about 750 MB: retire them as their posts go out (each keeps its media until its Studio slot).
- Research (WebSearch titles only, no agents): smoke alarm (NRC and EPA on americium ionization detectors; Kidde and
  First Alert "why smoke alarms chirp in the middle of the night"; Brown University 2004 / ScienceDaily "smell is not
  a wake-up call"; UL / NIST modern vs legacy furnishings: flashover in about 3:40 against about 29:30; First Alert and
  Illinois' 10-year sealed battery law; UW 2008 / CPSC on photoelectric alarms and cooking); Falkirk Wheel (ICE, ASME,
  Hackaday Feb 2026, Guinness "largest rotating boatlift", Wikipedia: 24 m, 1.5 kWh per half turn = about eight kettles,
  about 15,000 hand-tightened bolts, three 8 m gears, the 11 locks dismantled in 1933, the tunnel under the Antonine Wall
  and two locks up 11 m to the Union Canal, opened 2002). Higgsfield runner's facts in higgsfield/ideas.md were checked
  against these titles.
- Scripts: Ballen v4 tags, 189 and 186 English words; Mansour v4, 146 and 147 Arabic words. Hook pass twice (check_hook):
  94 EN hook 4.5 s, problem by 9.0 s; AR 5.2 / 9.9 s; 95 EN 4.1 / 8.8 s; AR 5.4 / 10.1 s (0.1 s over, shipped). The
  remaining "one picture" FAILs are the known "Y'all," / "يا جماعة،" comma false positive of the Seedance style.
- Whisper small on Ballen: "hide a speck" -> "high the speck" (now "have a speck ... inside"), "the house is coldest
  then" -> "cold as then" (now "cools down at night"), "seesaw" -> "sea salt" (now "like kids on a seesaw"), "Scotland
  built" -> "got" (left; the caption carries it). "Y'all" -> "Yo" and "So" -> "No/When" stay (whole series).
  check_ar_voice: no weak lines (max 20%, the digit lines and "اسكتلندا").
- Voices (tempo 1.12, no VOICE_SPEED): 94 EN 71.4 s / AR 75.3 s; 95 EN 69.4 s / AR 73.8 s. ElevenLabs about 5,000
  characters with the remakes (four EN passes on short lines).
- NEW in tools/seedance_cut.py (both for every later build):
  1. Loudness: the mix is raised to -14 LUFS by gain + limiter (alimiter 0.79), measured again until within 0.3 LU.
     Mansour's v4 takes peak about 20 dB over their loudness, so the old single loudnorm pass (and a two-pass loudnorm,
     tried) left 94-ar at -15.2 / -15.1 LUFS, under the gate (the main chat had the same on 82-ar). Now -14.1 to -14.2.
  2. A shot may carry a per-language override: {"line": 4, "src": A, "at": 15.5, "len": 4.9, "ar": {"src": ..., "at":
     0, "len": 4.95}}. 94's line 4 shows bacon frying in English; the Arabic cut uses a crop of the same shot without
     the pan (alarm, smoke, battery dropping out): out/aishots/buildit-smokealarm-sdA-kitchentop.mp4, made with
     `ffmpeg -ss 15.46 -t 4.96 -i buildit-smokealarm-sdA.mp4 -vf "crop=428:760:146:0,scale=720:1280:flags=lanczos,setsar=1"
     -c:v libx264 -crf 14 -an` (not in ai-media; remake it the same way). Watch the footage for pork, alcohol and
     similar before an Arabic cut.
  3. 94's line 10 uses falkirk-A shot 1 (smokealarm-B4 came out as canal locks, not the wheel); 95's reveal uses
     falkirk-A shot 1 again (falkirk-B5 came out as a round pool of boats, not the wheel).
- Videos (seedance_publish, gates ok, covers true): ep94-smokealarm EN 72.8 s -14.2 LUFS / AR 76.7 s -14.1; ep95-falkirk
  EN 70.8 s -14.2 / AR 75.2 s -14.2. QA sheets looked at (right shot under every line, Arabic words in reading order);
  Whisper small on both English mixes: number formats and the words above.
- LINEUP: 100 the Jeddah Tower (Build #100), 101 a fire sprinkler, 102 Abu Dhabi's Al Bahar Towers, 103 bubble wrap,
  104 Tokyo's G-Cans flood tunnel, 105 the Brooklyn Bridge appended (checked by search titles).
- Posts pushed 03:45Z after the Pages deploy of 606b4aa (after the videos' d6e1aa4) succeeded. All 8 Instagram +
  TikTok targets of 94-95 wait for queue places (every channel 10 of 10; 88-92, 76-77 and 93 come first in due-time
  order); later post.yml runs add them. Check-ins of this session: 15:10Z Nov 25 (trig_01Qc6n2WEvBG6xJgWjKDL78E,
  dispatches post.yml once if targets wait and places have freed) and 05:00Z Nov 27 (trig_0181nf4XBeMQf4pkL6iqGME5,
  makes sure 94-95 are on Buffer before their slots).
- Watch (not changed): Arabic TikTok on Wed evening PT is crowded: 60 (requeue) and 85 both at 01:30Z Nov 26, then 86
  04:00Z, 37 (requeue) 04:30Z, 87 06:30Z. 85-87 are not on Buffer yet, so a run may give 85 its own tiktok: time.
- The 4-minute show: its run of Nov 24 (13:17 PT) stopped on Claude's usage limit and no fallback made sm05, so Wed
  Nov 25 has no show episode (no long videos, no show short). The owner was told.

## Nov 25 2026 (midday run, 11:23 PT): 93 the Huajiang bridge (Seedance), 96 a hand warmer (v2) (post Thu Nov 26 / Fri Nov 27)
- TODAY Wed Nov 25 PT, TOMORROW Thu Nov 26 PT. Thursday was full (88-90, 76, 77, 91, 92) except the slot kept for 93,
  so 93 takes it (EN 15:30 PT Thu = 23:30Z, AR Instagram 19:30 PT Thu = 03:30Z Nov 27, AR TikTok 00:30 PT Fri = 08:30Z:
  3 h from 92 and from 94), and 96 takes Friday's third morning slot after 94-95 (EN 11:00 PT = 19:00Z, AR Instagram
  06:00 PT = 14:00Z, AR TikTok 12:30 PT = 20:30Z Nov 27). Every at: turned back into PT before the push. YouTube held,
  `studio: 1`. Only two builds: 97 (museum) is the next Seedance build and its footage was todo (see the picks below).
- Status 19:30Z: the main chat's 78-82 all out except the Arabic TikToks of 80 (13:00Z) and 82 (18:00Z), "potential
  spam"; 83 English out; 84-87 scheduled. 88-92, 76-77, 94-95 were waiting for Buffer places and post.yml had not run
  since 03:45Z (the 15:10Z check-in did not dispatch it): this run's pushes let it add them; every channel is 10 of 10
  again (20:26Z). yt_desk check: nothing overdue (its plan lists 78 and 79 English as already due, not uploaded).
- Requeues. The Arabic TikTok grid runs every 2.5-3 h through Friday; the only 2-hour gaps left were 16:00Z Nov 26 and
  16:30Z Nov 27 (both 2 h clear of the show's 18:30Z). 85's Arabic TikTok (not on Buffer yet, same minute as 60's
  requeue at 01:30Z) got its own `tiktok:` time, 16:00Z Nov 26 (08:00 PT Thu, 19:00 Riyadh); 80's (Jeddah's fountain)
  was requeued to 16:30Z Nov 27 (08:30 PT Fri, 19:30 Riyadh). Still in error, no gap and no queue place before Saturday:
  48, 50, 54, 56, 62, 66-69, 72-74, 82 (+ sm03, sm04). 37 (04:30Z Nov 26) sits 30 minutes after 86 (04:00Z): left, it
  was scheduled ahead.
- Picks. 93 had the main chat's footage, scripts, voices and spec since Nov 24 14:04 PT but no video: its English voice
  was 79.8 s (over the 75 s Seedance gate) and the hooks failed the rules (problem told at 13.9 s EN / 12.9 s AR). 96 had
  no footage at 11:40 PT, so it was made in the v2 look (SEEDANCE_STYLE.md fallback) and handwarmer-A/B were marked
  skipped; in fact the runner on the owner's computer had made handwarmer-A at 11:12 PT (its note came at 12:00 PT): it
  stays a spare in ai-media. 97 stays for Seedance: museum-A/B are next in the queue, then rainvortex-A/B (98).
- 93 fixes (one Seedance shot per line, with `len`; both fire lines on the burning-cable shot B1; reveal on A1, stat on
  A6): English 225 -> 187 words. Hook "Y'all, China hung a road over a canyon called... the Earth's crack." + line 2
  "Cars used to crawl down and back up: two hours! Now? Guess.", answered by line 11 "About two minutes." Unverified
  figures dropped: 96 trucks / 3,000 t -> "almost a hundred loaded trucks"; "1,100 degrees for a whole hour" -> "made to
  take eleven hundred degrees". Arabic lines 1, 2, 7, 9, 11, 12, 13 remade (closer "جسر هواجيانغ الكانيون الكبير" ->
  "جسر هواجيانغ"). Voices: EN 72.4 s (hook 4.8 s, problem by 9.6 s: 0.1 s over after two passes, shipped), AR 70.8 s
  (4.6 / 9.9 s). Whisper small: "old road" -> "whole road" and "in a gust" -> "Auguste" were reworded; on the mix only
  number formats, "Huajian" and sail/sale. Videos: EN 73.8 s / AR 72.2 s, -14.2 LUFS, peaks -1.6 / -1.7 dBFS.
- 96 (kit/episodes/handwarmer.py, v2): pouch(c, t, fill, cryst, heat, press, flash, melt, cold) = the clear pouch with
  its disc (world 600 x 380, disc at (-100, -50)); the crystal front is a circle from the disc clipped to the pouch,
  `melt` shrinks a rounded core (the boil); mitten() in two passes (behind / front) with `bare` cold hands; fingertip()
  clicks the disc; lens() = molecules wandering or snapping into a hex grid with sparks of heat; dominoes();
  chips_bag(); pocket_fire() (jeans pocket with a campfire, crossed out); packet() = a throwaway warmer whose wrapper
  tears, air streams in and an x-ray window shows iron grains rusting with salt, charcoal and vermiculite;
  pot_scene(), slope_scene() (a light pouch on white snow vanished: it sits in a dark glass card), bench_scene().
- Ballen v4 on a v2 build: v2's gate is 61-70.5 s and the video is the voice + 3.1 s, so keep the English to about 165
  spoken words (171 words = 68.0 s of voice at tempo 1.12 failed; 168 words = 66.5 s -> a 69.6 s video). Mansour v4
  131 words = 68.7 s -> 71.8 s. Videos: EN 69.6 s / AR 71.8 s, -14.0 LUFS, peaks -2.2 / -2.1 dBFS; Whisper small on the
  mix: disc/disk, "kind" -> "con", number formats (CI's base.en heard "heated seats" as "he did seats"; small hears it).
- Research (WebSearch titles only): Huajiang (China Daily "World's tallest bridge gets 1,100 C fireproof armor", People's
  Daily "Nearly 40,000 steel wires", Free Press Journal "around 100 heavy trucks", Tribune / Outlook "2 hours to 2
  minutes", VnExpress "across 'Earth's crack'", inkl "I can touch the clouds"); hand warmer (Frostburg "How do dry
  chemical heatpacks work", SFU heat pack demo, Science Focus, Wikipedia on sodium acetate as the salt and vinegar chip
  seasoning, HowStuffWorks disposable warmers, HotHands "up to 10 hours").
- Credits: ElevenLabs Pro 153,251 of 613,234 used at 19:40Z, 155,162 at 21:00Z (25% on day 3 of the period: the
  other projects use about 40,000 a day).
- Pages: retired ep55 (all sent), zipper-b81 (all sent, both Studio uploads done) and hzmb-b82 (only a refused Arabic
  TikTok left, Studio done): media/ 1.3 -> 1.2 GB with 93 and 96. Next: 83 after its Arabic posts (20:30Z Nov 25); 78
  and 79 once their English Studio uploads are done (still due in the desk plan); 37 and 60 after their requeued
  Arabic TikToks; 80 after Fri 16:30Z; 84-87 as they go out.
- LINEUP: 106 the Riyadh Metro, 107 a detachable chairlift, 108 an ice resurfacer appended (12 entries ahead of 96).

## Nov 25 2026 (show run, 13:17 PT): Survival Mode 5 "You vs the Sun" (sm05) for Thu Nov 26
- TODAY Wed Nov 25 PT, TOMORROW Thu Nov 26 PT. Hand-off done 14:17 PT (the run took an hour; no episode went out today,
  because the Nov 24 run died on the usage limit).
- Step 0: status 21:25Z: sm04's English TikTok + Instagram and Arabic Instagram are sent; its Arabic TikTok was blocked
  by TikTok ("potential spam", 18:30Z Nov 24), and sm03's was blocked again on its requeue (02:00Z Nov 25). sm04 was
  NOT requeued: the Arabic TikTok queue is 10 of 10 with nine targets waiting (76, 77, 91-96, then sm05), the grid has
  no 2-hour gap before Fri 20:30Z, and a requeue made before sm05 is released would take the place sm05's own Arabic
  TikTok needs at the 16:45 PT round (LINEUP: leave room for the show's posts). First free slot: Sat Nov 28 16:30Z
  (19:30 Riyadh, 2 h before the show's 18:30Z). Whoever has a free queue place after sm05 is on Buffer:
  `tools.yml cmd=requeue args="ar tiktok sm04=2026-11-28T16:30:00Z"`. yt_desk check: nothing overdue.
- Pick: colosseum, stepwell, louvre, maraya (all Mansour, all v2). The sun is the enemy in each script: the crowd bakes
  (Colosseum's roof of sails), it hardly rains (Chand Baori's 3,500 steps), a plaza like a frying pan (the Louvre Abu
  Dhabi's dome), a box baked like an oven (Maraya's mirrors). Left out: hagiasophia (show rule) and every build that
  posts tomorrow (88-93, 76, 77; they are Seedance builds anyway, see the last point).
- VOICES CHANGED since sm04. voices.yml `en` is J. Ballen (eleven_v4), and make_voices.py gives a show kit whatever
  voices.yml says, so the show's 8 English lines are Ballen now, one audio tag at the start of each line, at x1.10
  (`show_tempo` applies to English too now that it is an ElevenLabs voice: the mean Arabic tempo of the four builds).
  The four v2 builds inside still play Easton, so the English cut has two voices until the show can use Ballen builds.
  New kit `survivalpromob`: the three English closing lines by Ballen (spec `en: promo: survivalpromob`, x1.12).
  Arabic: voice.yml was dispatched with `model=eleven_multilingual_v2`, so Mansour's 8 lines match the v2 builds and
  `survivalpromosa` (voices.yml `ar` is eleven_v4 now; the input only changes the Arabic). kit/show/README.md says all this.
- Checks with Whisper small (downloaded again from the sherpa-onnx GitHub release, 639 MB in seconds). English take 1
  was heard as "a fine pan" (frying), "the sun makes" (bakes) and "you'd be a Roman summer" (you beat): lines 6-8
  reworded ("one big frying pan", "is baking", "you just beat"). Take 2 was heard as "the salty desert" (Saudi): line 7
  now says "Saudi Arabia" (the level card too). Take 3: only number formats differ. Ballen's closing lines 0 of 25.
  Arabic 0-5% a line, no weak lines. On the four finished files Whisper hears every new line in its place.
- ElevenLabs: about 2,300 characters (English 1,480 with the retakes, closing lines 176, Arabic 634). The account read
  155,162 before and 168,683 after (27% of 613,234; most of that hour's use was other projects).
- New in the layer: icon `umbrella` (layout.ICON, "No shade"). stock.py reads the main chat's slugs (airfryer-b78
  crashed it) and lists v2 builds only. Arabic level card: a boss name that ends in a deep tail (the ي of "شمس أبوظبي")
  runs into a long sub line under it, so keep that sub short ("ساحة على البحر · صارت فرن").
- Shallow clone: `git config remote.origin.promisor true; git config remote.origin.partialclonefilter blob:none;
  git fetch --filter=blob:none --deepen=400 origin main` reached every retired build in under a minute, and `fetch`
  then pulled only the eight videos (colosseum and louvre were retired in 0bc48b0, maraya and stepwell in 8d6fd17).
- Cuts (all -14.0 LUFS): English full 4:45.6 (true peak -2.1 dBFS, 85.7 MB at crf 24, chapters 0:00 0:13 1:18 2:19 3:23
  4:24), short 1:28.1 (-1.9, 39.0 MB); Arabic full 4:55.3 (-2.1, 87.3 MB at crf 24, chapters 0:00 0:13 1:17 2:22 3:30
  4:36), short 1:26.7 (-2.0, 39.0 MB). Stills sheets and 144 frames pulled from the four finished files looked at
  (words, Arabic right to left, the right boss on each level). Render: Arabic chain 13:44-14:02, English 13:55-14:13.
- Hand-off: media/sm05-en.mp4 + media/sm05-ar.mp4 and posts/sm05.yml on main with ALL six targets on hold (the Post
  workflow ran: state/sm05.json has no targets). kit/show/youtube/sm05.yml -> handoff.py pushed the two full cuts, the
  two thumbnails and sheet.json to the `show` branch; every raw link answers 200 and `yt_desk.py plan` lists the four
  videos first on each channel. For Thu Nov 26 PT: Arabic full 09:00, English full 10:00, Arabic Short 10:30, English
  Short 12:15 (YouTube, the main chat's 16:45 PT round); TikTok + Instagram Arabic 10:30 (18:30Z), English 12:15
  (20:15Z) after `yt_desk.py release sm05`.
- THE SHOW RUNS OUT OF BUILDS. build_show.py cuts a build with its scene file kit/episodes/<kit>.py (chapter_cuts:
  tl.pause_start, the reveal and tag chunks, ep.spans; prep: ep.draw_world for the cold-open shots, the card backdrops
  and the thumbnail). Seedance builds (look: sd, all from 76 on except 96) have none. Left in the Mansour group: barrier,
  burjalarab, fridge, suez, washer, taipei, dishwasher, vacuum, petronas, pharos, handwarmer (v4 voices) + hagiasophia
  (excluded) = about three episodes (ideas: the sea = barrier, burjalarab, suez, pharos; the house = fridge, washer,
  dishwasher, vacuum; then taipei, petronas, handwarmer + one). For the adapter: an sd build has the same 14 lines
  (2-9 the four breaks and fixes, 10 follow, 11 reveal, 12 stat, 13 closer, 14 tag), series/voice/<kit>.json gives
  every line's start and end, kit/episodes/<kit>_sd.json gives each line's shot; what is missing is the build's own
  time offset (tools/seedance_cut.py) and clean pictures (frames of the source clips instead of draw_world). The owner
  was told in the run's message.

## Nov 25 2026 (evening run, 18:37 PT): 97 the Museum of the Future, 98 the Rain Vortex, 99 instant noodles (v2; post Fri Nov 27)
- TODAY Wed Nov 25 PT, TOMORROW Thu Nov 26 PT. Thursday already carries 8 builds (88-90, 76, 77, 91-93), so 97-99 take
  Friday's evening slots right after 94-96 (96's line 10 promises 97): 97 EN 13:30 PT (21:30Z), AR Instagram 09:00 PT
  (17:00Z), AR TikTok 15:30 PT (23:30Z); 98 EN 16:00 PT (00:00Z Nov 28), AR Instagram 12:00 PT (20:00Z), AR TikTok 18:30
  PT (02:30Z Nov 28); 99 EN 18:30 PT (02:30Z Nov 28), AR Instagram 15:00 PT (23:00Z), AR TikTok 21:30 PT (05:30Z Nov 28).
  Arabic TikToks 3 h apart, the first 3 h after 96's (12:30 PT) and 5 h after the show's (10:30 PT). Every at: turned
  back into PT before the push. YouTube: verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS AFTER 99 (for the runs of Nov 26; 100 goes first, 99's line 10 promises "Build #100, the Jeddah
  Tower"): Sat Nov 28 English from 06:00 PT, Arabic Instagram from 00:00 PT, Arabic TikTok from 00:30 PT (3 h after
  99's 21:30 PT; keep 2 h from the show's 10:30 PT).
- Why v2: museum-A/B and rainvortex-A/B were still todo (no Chrome on the runner since 11:51 PT; its 18:02 PT note:
  nothing generating), so 97-99 were made in the v2 look (SEEDANCE_STYLE.md fallback) and the four jobs are marked
  skipped in higgsfield/queue.yml ("next pair: build 100"). Seedance's free unlimited mode ends Nov 28.
- Status 02:51Z: Nov 25 PT English 80-86 out (87, 88 at 19:30 / 22:00 PT), Arabic Instagram 78-85 (86, 87 tonight),
  Arabic TikTok 78, 79, 81, 84 out; 82 and 83 refused, 60's requeue refused again (01:30Z); 80's requeue waits for Fri.
  Nothing requeued (no 2-hour gap in the Arabic TikTok grid through Friday, and queue places go to new posts first).
  yt_desk check: nothing overdue. Metrics 02:57Z: 227,490 views (+7,313); entry in claude/build-it-performance.md.
- Pages: retired ep60 (only a refused Arabic TikTok left), thermos-b83 (the same) and hooverdam-b84 (all sent); all
  three in the Studio ledger: media/ 1.3 -> 1.1 GB before 97-99. Keep 78 and 79 (their English Studio uploads are
  still listed as due). Next: 85 after its Arabic TikTok (16:00Z Nov 26), 86-88 as they go out, 37 after 04:30Z Nov 26.
- Voices (ElevenLabs Pro 169,520 of 613,234 before, about 6,500 characters with the remakes): Ballen v4 museum 66.28 s
  (first take 67.86 s: a 71 s video, over the v2 gate; hook and line 2 shortened), rainvortex 66.00 s (first 67.56 s;
  hook and line 4 shortened), noodles 66.00 s; Mansour v4 museum 66.88 s, rainvortex 66.09 s, noodles 66.00 s (x1.07).
  Hooks after the remakes: EN 4.4-4.8 s, problem by 7.9-8.8 s; AR 4.4-4.9 s, problem by 8.3-9.3 s (only the known
  "Y'all," / "يا جماعة،" comma FAILs). Whisper small on Ballen: "glass wall" -> "blast wall" (now "a low wall made of
  glass"), "pumps send" -> "pumps in" (now "pumps carry"), "rushes" -> "rashes" (now "soaks right back in").
  check_ar_voice: museum line 11 reads 49-51% because Whisper stops after the "!" of "برّاه هو اللي شايله!"; the
  second half on its own is heard right ("الفين واربعمية عارضة حديد متشابك مثل السلة"; the first take was heard
  "1200" and was rewritten "ألفين وأربع مية"), so it ships: check a long line in halves before remaking it. noodles L2
  "الطازجة" -> the Saudi "الطازة"; L13 remade as "ومبروك... كذا سويت لك" (Whisper heard "كيف أساعد لك" before).
- The cover parser (bik/cover.py _AR) does not take "..." after مبروك: noodles.py overrides draw_cover to read it as a
  comma ("مبروك، كذا سويت لك" + "النودلز"). Keep closers in the plain frame when you can.
- Scenes (v2 look 2):
  - museum.py (ring, grow, street, panel, glass, mom): the torus as the band between two ellipses (rp(u, s): u around
    the ring, s from the void's edge 0 to the outer edge 1), a 36 x 2 diagrid drawn as polylines in band space, the
    calligraphy windows as abstract strokes from a seed (no real words: no loops, they read as zeros), a hill drawn
    after the ring to hide its foot, x-ray floors, a blueprint with jittering trial nets settling into one, a truck
    whose curved beam jams under a sign gantry, a saddle mould that wrinkles a flat sheet, a robot arm, a water jet
    tracing a letter with PathMeasure; tag: mom with a spray bottle in front of the ring and a window cleaner's cradle.
    Lesson: the first layout put the ring's lower half in the caption band; camera y 190-210 at zoom 1.1 keeps it
    above y 1240.
  - rainvortex.py (inside, roof, section, sink): the dome seen from inside (ribs and rings converging on the oculus,
    a funnel of falling water with streaks, a clear drum, terraced forest, a sky train, a light-show palette at night),
    the doughnut roof from above with rain running to the hole, a section (arch with the oculus off centre, floors
    stepping down, pit, pool, tanks, pump and pipe loop, air streamlines with dash_paint, a low glass wall); camera
    (OX, 135, 0.85) keeps the floor and pit above the captions, the reveal pulls out to 0.74 to show the tanks.
  - noodles.py (macro, fresh, dry, pot, shed, kitchen, cup, tag): a noodle brick of wavy lines, a strand blown up with
    pores, steam out (frying) and water in (soaking), a plate with growing mould and a day calendar, a drying rack, a
    slow pot with a clock, a backyard shed with a wok, the cup in x-ray with the block at the bottom (cracks) or wedged
    mid-cup (water swirling under it), a bouncing van; the tag differs by language (EN a 3-minute timer and someone
    crunching; AR end of the month, three cups). Lesson: light gold and white bloom to flat shapes: mid-tone gold for the
    strand, a warm cream cup.
- Produce (one slug per run, about 16 minutes of rendering each, 03:33-03:50Z): museum EN 69.4 s / AR 70.0 s, rainvortex
  EN 69.1 / AR 69.2 s, noodles EN 69.1 / AR 69.1 s; all -14.0 LUFS, peaks -1.9 to -2.2 dBFS, covers true (the noodles
  Arabic cover reads "مبروك، كذا سويت لك" + "النودلز"). QA sheets and covers looked at in both languages. Whisper small
  on the three English mixes: number formats, "Y'all" -> "Yo", "And congrats" -> "Hey, congrats" only (CI's base.en
  heard "glass" as "blast" and "a pot and a stove" as "a pot in a soul"; small hears both right). Anchors all found,
  sweeps and save checks clean in both languages.
- Posts: posts/ep97-museum.yml, ep98-rainvortex.yml, ep99-noodles.yml pushed after the Pages deploy of 13e6a9a (the
  last produce commit) succeeded. All 12 Instagram + TikTok targets wait for Buffer places (every channel 10 of 10
  with 92-96 first in due-time order); later post.yml runs add them. Check-in of this session at 12:30Z Nov 27 (04:30
  PT Fri, trig_013c6esiLCurkqCNWftgX4jQ) dispatches post.yml if any of 94-99 still waits and requeues failures.
- Check-in 12:37Z Nov 27 (04:37 PT Fri): every Instagram + TikTok target of 94-99 is on Buffer at its Fri Nov 27 PT
  time (94's Arabic Instagram + TikTok and 95's Arabic Instagram already out); nothing failed, nothing dispatched.

## Nov 26 2026 (midday run, 11:23 PT): 100 the Jeddah Tower, 101 a fire sprinkler, 102 Al Bahar Towers (v2; post Sat Nov 28)
- TODAY Thu Nov 26 PT (Thanksgiving), TOMORROW Fri Nov 27 PT, but Friday already carries six builds (94-99), so 100-102
  take Saturday's first three slots, as the evening run of Nov 25 set out: EN 06:00 / 08:30 / 11:00 PT = 14:00Z /
  16:30Z / 19:00Z Nov 28; AR Instagram 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; AR TikTok 00:30 / 03:30 /
  06:30 PT = 08:30Z / 11:30Z / 14:30Z (3 h after 99's 21:30 PT Fri). Every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push. YouTube: verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS (the evening run of Nov 26, builds 103-105; 102's line 10 promises bubble wrap): Sat Nov 28 English
  13:30 / 16:00 / 18:30 PT, Arabic Instagram 09:00 / 12:00 / 15:00 PT, Arabic TikTok from 12:30 PT (2 h after the show's
  10:30 PT). 08:30 PT Sat (16:30Z) is left free in the Arabic TikTok grid for the sm04 requeue the show run planned.
- Status 19:30Z: Thursday's English 89, 90, 76, 77, 91 out (92 13:00, 93 15:30 PT scheduled); Arabic Instagram 88-90,
  76, 77 out (91, 92, 93 tonight); Arabic TikTok 88, 89 out, 90 refused (14:00Z), 85's requeue refused (16:00Z), 76
  refused (20:30Z), 77, 91, 92 scheduled tonight. Not requeued: the Arabic TikTok queue is 10 of 10 again and the grid
  has no 2-hour gap before Saturday. In error now: 48, 50, 54, 56, 60, 62, 66-69, 72-74, 76, 82, 83, 85, 90 (+ sm03, sm04).
- yt_desk check: OVERDUE sm05 (all four: AR full 09:00, EN full 10:00, AR Short 10:30, EN Short 12:15 PT Thu): the main
  chat's round of Nov 25 16:45 PT did not upload them, so sm05's six TikTok + Instagram targets are still on hold (no
  show today). `yt_desk.py plan` also lists Thursday's builds 88-93, 76, 77 as due and not uploaded (the last ledger
  entries are from 01:07Z Nov 25). Told the owner at the top of the run's message; not repaired here.
- post.yml had not run since 04:02Z: a dispatch at 19:37Z added the waiting targets of 92-97 and 98 (English +
  Arabic Instagram). FIXED: ep99's English Instagram + TikTok were refused by post.py ("6 hashtags (limit 5)"): its
  `next:` "Build #100, the Jeddah Tower" made the cta line carry a hashtag. Now "Build 100, ..." (both scheduled at
  02:30Z Nov 28). Never put a "#" in `next:` or `text:` (100's caption says "Our 100th build"). 99's Arabic TikTok
  waits for a queue place (later post.yml runs; the 12:30Z Nov 27 check-in of the evening run of Nov 25).
- BUFFER API ALLOWANCE (state/last-run.md, the "30d" r=): Arabic 356 at 01:59Z -> 174 at 21:25Z, English 443 -> 253:
  about 170 a day each, and the 30-day window resets only in about 13.4 days (about Dec 10). Every post.yml run cost
  about 15 per account (post.py 2-4, then status.py about 11: it lists every post, 25 a page); a tools.yml status run
  and the status.yml cron (about twice a day) about 13 each. At that pace the Arabic account runs out around Fri Nov 27
  and then nothing new reaches Buffer until the reset. FIXED IN PART: post.yml now skips status.py on push runs
  (dispatches, tools.yml status and the cron still look), so a push costs 2-4. Six builds a day still need about 25 a
  day for posting alone, more than 174 lasts: the owner was told. Dispatch post.yml or tools.yml only when something
  waits, and skip the metrics run while the allowance is this low.
- Why v2: jeddahtower-A was made at 09:12 PT, but jeddahtower-B and sprinkler-A/B, albahar-A/B were todo (the
  on-computer runner made no job at 10:08, 11:08 or 12:08 PT), so no build had both clips; all three are v2 and the five
  jobs are marked skipped in higgsfield/queue.yml (jeddahtower-A stays a spare). The runner then queued bubblewrap-A/B and
  gcans-A/B for 103-104.
- Pages: retired ep37 (its Arabic TikTok requeue went out), dubaiframe-b85 (only a refused Arabic TikTok), kettle-b86
  and balloon-b87 (all out); all Studio uploads of 85-87 are in the ledger: media/ 1.2 GB -> about 1.0 GB, about 1.1 GB
  with 100-102. Keep 78, 79, 88-93 and 76-77 until their Studio uploads are done (all listed due).
- Voices: ElevenLabs Pro 172,707 of 613,234 before (28%, day 5 of the period), 176,152 at the end (29%). Ballen
  v4 + Mansour v4. First takes: jeddahtower EN 66.0 s / AR 66.0 s; sprinkler EN 70.3 s (x1.12 cap: over the v2 gate)
  / AR 70.7 s; albahar EN 68.3 s / AR 68.8 s. Two English passes: sprinkler lines 1, 2, 4, 11, 14 shortened (the
  [chuckles] in the hook cost 0.6 s: hook 5.4 -> 4.9 s); albahar lines 2, 5, 10, 14 shortened, then line 2 again (0.1 s
  over the 9.5 s mark); jeddahtower line 8 "steel lift ropes" heard "still lift ropes", then "metal lift ropes" heard
  "metal if ropes" -> "metal ropes", line 14 "your glasses still fog up" heard "your glass is still fog of" -> "stepping
  out of the car still fogs up your glasses". Final: EN 66.0 / 66.3 / 66.0 s; hooks EN 4.3 / 4.9 / 4.6 s, problem by
  9.1 / 8.8 / 9.4 s; AR hooks 4.1 / 4.9 / 4.3 s, problem by 8.5 / 8.4 / 10.0 s (only the "Y'all," / "يا جماعة،" comma
  FAILs). check_ar_voice: no weak line except jeddahtower line 3 (42%: "ميتين وسبعين" and "مية وخمسة" written as digits).
- Research (WebSearch titles plus higgsfield/ideas.md, no agents): Jeddah Tower (Newsweek Oct 30 "484 meters", the
  121st floor, Newsweek "El Niño challenge before major milestone" = 500 m not reached yet, Thornton Tomasetti 270 piles
  up to 105 m under a 5 m raft, ENR on the shell limestone and the taper against vortex shedding, KONE's 630+ m
  UltraRope ride); fire sprinkler (FPA "only the heads in the area of the fire operate", NFPA Journal 2022: one head in
  77% of fires where they operated, failures mostly a system shut off; NFSA bulb colours; Parmelee 1874); Al Bahar (AHR
  2,098 units, DesignCurial 1,049 a tower with a motor in each, JFDE roof light/wind/rain sensors and the mid-fold in a
  storm, "about half" the solar gain).
- Scenes (v2 look 2):
  - jeddahtower.py (sky, ground, wind, plan, lift, tag): tower_hw(f) = a three-wing taper whose wings end at 66% and 79%
    of the height; jtower(built, plan, lit) = the solid part (mid-grey concrete: light grey bloomed white) and the rest as
    a dashed glowing outline drawn upward; crane(); ruler() to 1,000 M; outline_building() petronas / taipei / burj for
    the height race; ground_cut(sink, piles, raft) with shells in soft limestone; box_tower() + vortex() + wind_streaks();
    plan_view(wings) + pencil() + tripod(); lift_shaft(heavy, belt, rise) + scale_card(); car_door(fog). The hook opens
    close on the cranes (zoom 2.3) and pulls out to the whole kilometre: a thin tower alone was a weak first frame.
  - sprinkler.py (office, factory, bulb, bakery, valve, tag): proj() = a one-point perspective ceiling with about a
    hundred heads (scale 3.2/Z); head(bulb, fill, burst, old, melt) = a pendent sprinkler (frame, glass bulb with its
    bubble, toothed deflector; old=True: an 1870s brass rose with a soft-metal plug); spray() = an umbrella of falling
    streaks; tongue() = a flame of three mid-tone teardrops (v2.flame's white additive core bloomed into a white blob on
    the dark sets); bakery(chart) with the five bulb colours; valve_room(shut, chain, wrench, alarm, drip) with an
    upstairs inset; ring_gauge() for the 77%; cake() / mabkhara() for the tag (EN 90 candles, AR dad's incense in a hotel).
  - albahar.py (towers, city, office, lattice, unit, storm, tag): unit(o, fx) = an umbrella shade of six triangles whose
    angular width opens with o (o=0: thin spikes), fx squeezes it round the cylinder; shaded_tower(sun) opens the units
    that face the sun (sun = azimuth); the hook starts close on the sunny side (zoom 2.3) so the wave of opening shades
    reads, then pulls out to both towers; mid-tone cream fabric (white bloomed); glass_tower(tint, glare); office_dark();
    old_house() + lattice_window() + dappled(); actuator_unit() + screen_sun(); sandstorm() + an anemometer inset;
    sunshade(opened) for the tag (a twisted bundle that springs into two discs).
- Produce (one slug per run, 17-24 minutes each; 101 at 20:20Z, 100 at 20:29Z, 102 at 20:37Z): Jeddah Tower EN 69.1 s /
  AR 69.1 s, fire sprinkler EN 69.4 s / AR 73.8 s, Al Bahar EN 69.1 s / AR 71.9 s; all -14.0 LUFS, peaks -2.1 / -2.2
  dBFS, covers true (the cover pictures: the finished tower at night; the sprinkler head big; the two towers at dusk).
  QA sheets and covers looked at in both languages; Whisper small on the three English mixes: number formats, "Jedda",
  "Alba Haar", "Y'all" -> "Yo" only. Anchors all found, sweeps and save checks clean in both languages.
- Posts: 100 + 101 pushed 21:08Z after the Pages deploy of 8017043 (after both produce commits) succeeded; 102 pushed
  21:22Z after the deploy of 619a493 (after 10269ad, the Al Bahar produce commit) succeeded. State 21:25Z: all six
  English Instagram + TikTok targets of 100-102 scheduled (14:00Z / 16:30Z / 19:00Z Nov 28) and 100's Arabic Instagram
  (08:00Z); 100's Arabic TikTok, 101's and 102's Arabic Instagram + TikTok (and 99's Arabic TikTok) wait for queue places
  (every Arabic channel 10 of 10 with Thursday's and Friday's posts): later post.yml runs add them in due-time order; a
  check-in of this session at 06:30Z Nov 28 (22:30 PT Fri, trig_01B8mDajFB4ywxA6hPqkaNvx) dispatches post.yml once if
  any still waits.
- LINEUP: 109 the Eastgate Centre (Harare), 110 the Bahrain World Trade Center, 111 a pin tumbler lock appended (nine
  entries ahead of 102: 103-111).
- Check-in 06:31Z Nov 28: all 12 Instagram + TikTok targets of 100-102 and 99's Arabic TikTok were already on Buffer at
  their Sat Nov 28 PT times (the later runs' pushes added them), so no dispatch; no error in state (not refreshed since
  the evening run's status look); allowance at 04:18Z Arabic 39 / English 117.

## Nov 26 2026 (show run, 13:17 PT): Survival Mode 6 "You vs the Sea" (sm06) for Fri Nov 27
- TODAY Thu Nov 26 PT, TOMORROW Fri Nov 27 PT. Hand-off done 14:17 PT (the run took an hour).
- Step 0: status 21:30Z (13-14 Buffer requests per account: the "30d" line then read Arabic 161, English 239; no second
  status run and no `limits`). sm05 is NOT OUT on TikTok and Instagram: posts/sm05.yml still holds all six targets and
  state/sm05.json has none. `yt_desk.py check` prints all four of its YouTube videos as OVERDUE (the ledger's last entry
  is 01:07Z Nov 25). But the main chat's own round ("Build-It YouTube desk: afternoon round" in list_triggers, next
  16:45 PT today) says in its prompt that a commit "YouTube desk: 17 uploads scheduled for Nov 26" from the Nov 25
  round may be unpushed: so the uploads may exist on YouTube while the repo cannot show them. Told the owner at the top
  of the message; nothing repaired. For whoever picks sm05 up:
  (1) handoff.py force-pushes the `show` branch, so sm05's full cuts, thumbnails and sheet were kept first on the branch
  `show-sm05` (the same commit, 450f1e6; the links inside its sheet still say /show/).
  (2) sm05's `at:` times have passed, and post.py gives a released target with a past time "now + 2 minutes": release
  it only when its shorts should go out, or give it new times first. A release also takes four queue places.
- sm04's Arabic TikTok (in error since Nov 24) was not requeued: all four Buffer queues are 10 of 10 with the Arabic
  TikToks of 99-102 waiting for a place, requeue.py lists every sent post before it moves one (about a dozen of the 161
  requests left), and TikTok has refused every Arabic show short so far (sm03 twice, sm04). The slot the midday run kept
  for it (Sat Nov 28 16:30Z) is free for a build.
- Pick: burjalarab, suez, pharos, barrier (all Mansour, all v2): land where there is none, a shortcut between two seas, a
  light for ships at night, a wall against the storm. "No land. No shortcut. No light." names levels 1 to 3 and the
  storm is the final boss. Bosses: the waves / the detour (لفّة أفريقيا) / the dark / the North Sea; joke row "TIMES YOU
  GOT SEASICK 0" ("كم مرة دوّخك البحر؟"); line 8 ends "with sand, steam, fire and steel". Left out: 96-99 (they post as
  builds on Friday), 100-102 (Saturday), hagiasophia (show rule). Stock after sm06 (stock.py): fridge, washer, taipei,
  dishwasher, vacuum, petronas, handwarmer, museum, rainvortex, noodles, jeddahtower, sprinkler, albahar = 13 builds,
  three episodes (ideas: the house = fridge, washer, dishwasher, vacuum; towers against the wind = taipei, petronas,
  jeddahtower, albahar; then handwarmer, noodles, sprinkler, rainvortex, museum).
- Voices in one pass, nothing recorded twice. ElevenLabs read 176,152 before; Ballen (eleven_v4, x1.09) 907 characters,
  57.33 s; Mansour (eleven_multilingual_v2 through the `model` input, x1.09) 619 characters, 51.58 s; the account read
  187,886 afterwards (31%; the other 10,000 of that half hour were other projects). Whisper small: English only number
  formats and "beat the sea" heard "beat the C"; Arabic 0-3% a line, no weak lines. On the four finished files every new
  line is heard in its place (worst line 4% / 7% / 5% / 11%, under the effects).
- New in the layer: icons `shortcut` (a straight arrow over a dotted long way round) and `lighthouse` (layout.ICON).
- Two lessons, both in the README now. (1) `shot`: the Burj Al Arab's hook ends on bare sea and Suez's on a map (shots
  1.0 / 4.4 / 3.3 for the hotel, the ship in its canal, the whole lighthouse). The barrier's hook is a view from above,
  two thin arms on a river, which cannot be read in half a second; the storm pushing the sea over the dike (EN 11.7,
  AR 10.7) reads at once and fits the stamp "STORM SURGE" / "البحر جاي". (2) Arabic card 1: the ج of "الموج" ran into
  the sub "ما فيه أرض · كله بحر"; the sub is now "كله بحر" and the stamp "ما فيه أرض". Both were seen on full-size
  frames before the long render (a ten-line script: `Show(work, out, plan).frame(g, sequential=False)` for the four
  cards and the four flashes) and cost one restart each, two to three minutes.
- The session's clone: `main` and `origin/main` sat at a Nov 23 commit with HEAD detached at today's tip, so a plain
  `git fetch origin main` asked for three days of media and hung. `git update-ref refs/remotes/origin/main HEAD` and
  `git checkout -B main HEAD` first; then the fetch is instant, and the blobless deepen (`--deepen=800`) reached the
  barrier's videos (retired in 13a5e57).
- Cuts (all -14.0 LUFS): English full 4:44.9 (true peak -2.2 dBFS, 91.4 MB at crf 22, chapters 0:00 0:13 1:16 2:21 3:20
  4:24), short 1:26.6 (-2.0, 40.1 MB); Arabic full 4:50.1 (-2.2, 83.1 MB at crf 24, chapters 0:00 0:12 1:18 2:24 3:25
  4:31), short 1:27.7 (-2.3, 41.6 MB). Stills sheets and 160 frames pulled from the four finished files looked at
  (words, Arabic right to left, the right boss on each level). Render: both chains side by side, 13:50 to 14:14.
- Hand-off: media/sm06-en.mp4 + media/sm06-ar.mp4 and posts/sm06.yml on main with ALL six targets on hold.
  kit/show/youtube/sm06.yml -> handoff.py pushed the two full cuts, the two thumbnails and sheet.json to the `show`
  branch (b1baad3); every raw link answers 200 and `yt_desk.py plan` lists the four videos first on each channel (then
  builds 94-99). For Fri Nov 27 PT: Arabic full 09:00, English full 10:00, Arabic Short 10:30, English Short 12:15
  (YouTube, the main chat's 16:45 PT round); TikTok + Instagram Arabic 10:30 (18:30Z), English 12:15 (20:15Z) after
  `yt_desk.py release sm06`.

## Nov 26 2026 (evening run, 18:37 PT): 103 bubble wrap, 104 Tokyo's G-Cans flood tunnel, 105 the Brooklyn Bridge (v2; post Sat Nov 28)
- TODAY Thu Nov 26 PT, TOMORROW Fri Nov 27 PT, but Friday already carries six builds (94-99) and Saturday's first three
  slots hold 100-102, so 103-105 take Saturday's evening slots, as the midday run set out: EN 13:30 / 16:00 / 18:30 PT =
  21:30Z Nov 28 / 00:00Z / 02:30Z Nov 29; AR Instagram 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 28; AR
  TikTok 12:30 / 15:30 / 18:30 PT = 20:30Z / 23:30Z Nov 28 / 02:30Z Nov 29 (2 h after the show's 10:30 PT, 3 h apart).
  Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push. YouTube: verified, so all three
  hold it with `studio: 1`.
  NEXT FREE SLOTS (the runs of Nov 27, builds 106-111; 105's line 10 promises the Riyadh Metro): Sun Nov 29 PT, the usual
  grid (midday run EN 06:00 / 08:30 / 11:00, AR 00:00 / 03:00 / 06:00, AR TikTok 00:30 / 03:30 / 06:30 PT, 3 h after
  105's 18:30 PT Sat; evening run EN 13:30 / 16:00 / 18:30, AR 09:00 / 12:00 / 15:00, AR TikTok from 12:30 PT).
- Status 02:55Z (Nov 26 PT, Thanksgiving, builds 88-93 + 76-77): English Instagram + TikTok 89, 90, 76, 77, 91, 92, 93
  out at their slots (88 went Wed 22:00 PT); Arabic Instagram 88-90, 76, 77, 91, 92 out, 93 at 19:30 PT; Arabic TikTok
  88 and 89 out, 90, 76, 77, 91 and 85's requeue refused ("potential spam"), 92 at 21:30 PT. Nothing requeued: the Arabic
  TikTok grid has no 2-hour gap before Saturday evening, the queue goes to 99-105 first, and every requeue lists all
  sent posts first (about a dozen of the Arabic account's ~133 API requests left).
- yt_desk check: "nothing overdue", but only because the `show` branch's sheet.json now holds sm06 (due Fri): the check
  reads only the newest show. sm05's four Studio uploads (due Thu) are still not in youtube/ledger.json and posts/sm05.yml
  still holds all six targets. The ledger's newest entries are the Nov 25 round (80-88 EN, 78-87 AR).
- Metrics: not run (Buffer's 30-day allowance: Arabic 146 / English 223 at 22:20Z before this run's status run, reset
  about Dec 10). Entry in claude/build-it-performance.md without new numbers; run metrics once on Nov 28 for the two tests.
- Pages: nothing retired. Every build in media/ (1.2 GB) still has a Studio upload due (78-79 EN, 88 AR, 89-99, 76-77),
  a post ahead (80's AR TikTok requeue at 16:30Z Nov 27, 92-102) or is the show's (sm*). The 700 MB rule cannot hold
  while the Studio backlog lasts. media/ is 1.3 GB with 103-105 and the Pages upload is now 1.53 GB: the deploy step
  warns "exceeds the allowed size of 1 GB. Deployment might fail". It still deploys, but retire builds the moment their
  Studio uploads are done.
- Pages wait: every "pages build and deployment" run from 03:21Z to 04:38Z was cancelled by the other projects' pushes
  (darija voice, Yallah, higgsfield: every 1-5 minutes), and a run needs about 6 minutes (checkout 3.7 min, upload 50 s,
  deploy 50 s). Run 1667 (09a3a1e, after the produce commit b605066) shows "cancelled", but its deploy step logged
  "Reported success!" at 04:38:17Z: the push that cancelled it came a second after the deployment went live. The post
  files went up after that (post.py also checks each file on Pages with its exact size before it uses the link). Read
  the deploy job's log, not only the run's conclusion.
- Why v2: bubblewrap-A was done (13:30 PT) but bubblewrap-B, gcans-A/B and brooklyn-A/B were todo at 19:40 PT (the
  on-computer runner idle since 13:24 PT): all five marked skipped in higgsfield/queue.yml (bubblewrap-A stays a spare).
- Voices: ElevenLabs Pro 187,886 of 613,234 used before (31%, day 5), 191,687 after the remakes (+3,801, other
  projects included). Ballen v4 + Mansour v4. First takes: bubblewrap EN
  66.0 s (x1.076) / AR 66.0 s; gcans EN 68.77 s (x1.12 cap, over the v2 gate) / AR 69.73 s; brooklyn EN 67.81 s (cap) /
  AR 66.0 s. Remakes (changed lines only): gcans hook "for floodwater" -> "for floods" and line 2 "the towns north of" ->
  "towns near" (hook 5.5 -> 4.8 s, problem by 10.2 -> 9.3 s), lines 3, 7, 9 shortened, AR hook and line 2 shortened (problem
  by 10.3 -> 9.6 s); brooklyn lines 3 and 9 shortened. Final: bubblewrap 66.0 / 66.0 s, gcans 66.03 / 69.05 s, brooklyn
  66.33 / 66.0 s; hooks EN 3.9 / 4.8 / 4.9 s, problem by 8.1 / 9.3 / 9.3 s; AR 4.8 / 4.8 / 4.4 s, by 9.1 / 9.6 / 8.7 s (only
  the known "Y'all," / "يا جماعة،" comma FAILs).
- Whisper small on Ballen: gcans "five wells" -> "five whales" (line 4 now "But they fill up in no time"), brooklyn
  "Its designer died" -> "Its desire died" (now "Its engineer died"); both remade and heard right. Otherwise "Y'all" ->
  "Yo", number formats, "Edo" -> "Ido", "computer" -> "computers". check_ar_voice: no weak lines (max 30%, brooklyn's
  digit line 9; bubblewrap lines 3 and 5 about 20%: "فحبسوا", "فسووا").
- Research (WebSearch titles only, no agents): bubble wrap (Smithsonian "the accidental invention of bubble wrap",
  Mental Floss, Wikipedia: Fielding and Chavannes 1957, two shower curtains, wallpaper and greenhouse flops, Sealed Air
  1960, IBM's 1401; iBubble / flat-shipped film inflated on site); G-Cans (MLIT Edogawa office, Scientific American,
  Tokyo Updates, Wikipedia: 6.3 km tunnel about 50 m down, five shafts about 70 m, the 177 x 78 x 18 m tank with 59
  pillars of about 500 t, four aircraft-type gas-turbine pumps, about 200 m3/s, "a 25 m pool in about a second");
  Brooklyn Bridge (History.com, Wikipedia, Linda Hall, ASCE: John Roebling died 1869 before work began, caissons and the
  bends, Washington bedridden with a telescope, Haigh's bad wire and 150 extra wires a cable, 5,434 wires a cable, Emily
  first across May 24 1883 with a rooster, Barnum's 21 elephants May 1884).
- Scenes (v2 look 2):
  - bubblewrap.py (wall, box, factory, truck, computer, sheet, tag): bubble(c, x, y, r, popped, squash) and sheet() = a
    hex grid of clear domes on a film, culled to the clip bounds (the zoomed hook drew ~440 bubbles: 1.4 s a frame);
    wall_room() = a 1957 living room papered with bubbles; card_box() a box with its front cut away; vase(broken);
    air_pillow(squash, popped) with molecules; drum() with cups and vacuum arrows; truck(cargo air|flat, coins);
    computer() = three 1959 cabinets with lights and tape reels, wrapped and crated; roll(unroll, big) for the closer;
    tag EN a giant box with one phone charger, AR mom's sofa still in its plastic ("من خمس سنين!").
  - gcans.py (hall, town, section, pool, tag): hall() = one-point perspective (HZ 880, F 700) of pillars at Z 14-140 m with
    ceiling light beams and tiny people; town() a typhoon; the section (surface y 470, tunnel y 900): shaft(), tunnel(surge),
    tank(level, calm), pump_house(on, lift) with four turbine fans, edo_river(); pool() + stopwatch() for the reveal; tag EN a
    sink clogged by one noodle, AR a street flooded after ten minutes of rain. Lesson: a light kitchen and a white car
    bloomed to white; keep tag sets mid-tone.
  - brooklyn.py (bridge, office, river, bends, cable, emily, tag): bridge() side view (deck y 820, towers x 270 / 810 with
    pointed arches, cable_y() catenary spans, stays and suspenders, lamps at night); elephant() walking, 21 of them in the
    hook (the stat's elephants use t - s("stat"), or they walk off screen); desk() 1869 with the drawing; caisson_section()
    (sink, water_in, air, dig, stones); blood_inset() bubbles; window_room() telescope; cable_cut(bad, snap, extra) =
    hex-packed wires and +150 green ones; lady() an 1880s dress, rooster(), carriage(); plastic_chair(broke) for the tag.
- LINEUP: 112 the Sydney Harbour Bridge, 113 Abu Dhabi's Formula Rossa, 114 an aluminum soda can appended (nine entries
  ahead of 105: 106-114).
- State (posting run 04:44Z Nov 27): 103's EN Instagram + TikTok (21:30Z Nov 28) and AR Instagram (17:00Z) scheduled;
  103's AR TikTok and all eight Instagram + TikTok targets of 104-105 wait for Buffer places (every channel 10 of 10 with
  94-99 and 100-103). The same run scheduled 99's and 100's AR TikToks and the AR Instagram of 101-102 (101's and 102's AR
  TikToks still wait). The runs of Nov 27 add them with their pushes as Friday's posts go out; the midday run's check-in
  at 06:30Z Nov 28 (trig_01B8mDajFB4ywxA6hPqkaNvx) and this run's at 15:00Z Nov 28 (trig_01Juzuz8MiV4WvyYVXvx3QgF)
  dispatch post.yml once if any still waits. Buffer's 30-day allowance after the run: English 205, Arabic 126 requests.

## Nov 27 2026 (midday run, 11:23 PT): 106 the Riyadh Metro, 107 a high-speed chairlift, 108 an ice resurfacer (v2; post Sun Nov 29 PT)
- TODAY Fri Nov 27 PT, TOMORROW Sat Nov 28 PT, but Saturday already carries six builds (100-105), so 106-108 take
  Sunday's first three slots, as the evening run of Nov 26 set out: EN 06:00 / 08:30 / 11:00 PT = 14:00Z / 16:30Z /
  19:00Z Nov 29; AR Instagram 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; AR TikTok 00:30 / 03:30 / 06:30 PT =
  08:30Z / 11:30Z / 14:30Z (6 h after 105's 18:30 PT Sat). Every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push. YouTube: verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS (the evening run of Nov 27, builds 109-111; 108's line 10 promises the Eastgate Centre, "an office
  that breathes like a termite mound"): Sun Nov 29 PT English 13:30 / 16:00 / 18:30, Arabic Instagram 09:00 / 12:00 /
  15:00, Arabic TikTok from 12:30 PT, 3 h apart.
- Status at the start (tools.yml status, about 19:30Z): Friday's English 94, 95, 96 out at 06:00 / 08:30 / 11:00 PT (97
  13:30, 98 16:00, 99 18:30 PT scheduled); Arabic Instagram 94-97 out (98 12:00, 99 15:00 PT); Arabic TikTok 94 out, 95
  refused (06:30 PT), 80's requeue refused (08:30 PT), 96 12:30, 97 15:30, 98 18:30, 99 21:30 PT scheduled. Nothing
  requeued: every requeue lists all sent posts first and the Arabic account has almost no API requests left (below).
- yt_desk check: OVERDUE sm06, all four (AR full 09:00, EN full 10:00, AR Short 10:30, EN Short 12:15 PT Fri): the main
  chat did not upload them, so posts/sm06.yml still holds its six TikTok + Instagram targets. The ledger's newest
  entries are still the Nov 25 round. Told the owner at the top of the run's message; not repaired here.
- BUFFER API ALLOWANCE ("30d" r= in state/last-run.md): after the status run Arabic 87 / English 163; after the
  retirement push (19:51Z) 78 / 157; after this run's post-file push (21:10Z) Arabic 72 / English 153; resets in about
  12.4 days (about Dec 10). A production run costs about 13 (status) + 4-9 (push) per account and the status.yml cron
  about 13 twice a day: the Arabic account runs out around Sat Nov 28, after which no new Arabic post reaches Buffer until
  the reset. The owner was told (his call: Buffer's API upgrade, fewer status runs, or a pause). This run made no
  requeue, one push for all three post files and no check-in.
- Pages: retired ep76, airfryer-b78, kuwaittowers-b79, fountain-b80, pontdugard-b88, noor-b89, pen-b90 (41ce37e):
  TikTok + Instagram all out or only a refused Arabic TikTok left, and their Studio dates more than a day past (the
  desk offers only videos that go public tomorrow, so it no longer lists them; the files are in git history at
  41ce37e^ if the main chat still wants them). media/ 1.3 -> 0.97 GB, 1.1 GB with 106-108.
- Why v2: riyadhmetro-A/B and chairlift-A/B were todo at 12:20 PT (no build had both clips; nothing was queued for 108):
  the four jobs are marked skipped in higgsfield/queue.yml; next pair eastgate-A/B (109), and the runner queued
  bahrainwtc-A/B (110) at 13:00 PT.
- Voices: Ballen v4 + Mansour v4, about 6,600 ElevenLabs characters with the remakes (only changed lines cost). Voice
  runs 204-206 (first takes 19:46Z), 207-209 (rewordings 20:00Z), 210 (107 line 8, 20:09Z). Riyadh EN first take 67.7 s
  at the x1.12 cap (the video would be 70.8 s, over the 70.5 s v2 gate): five lines shortened. Whisper small on Ballen:
  Riyadh "groundwater" heard "brown water" (line 4 now "they hit water! Lots of it!") and "Riyadh Metro" heard "Rehab
  Metro" (reworded and remade); chairlift hook and line 2 too slow for the 5 s / 10 s marks (hook now "these chairs let
  go of their cable... on purpose"), "warm" heard "worn" and "steel" heard "still" (line 8 now "that cable gets longer
  in the heat, and loose cable slips"); resurfacer line 9 "hot water" heard "out water" ("spreads water... hot water!").
  Arabic: resurfacer line 9 "ففوطة" -> "وورا، فوطة". Final voices: Riyadh EN 66.7 s (x1.12) / AR 66.0 s, chairlift 66.0
  / 66.3 s (x1.12), resurfacer 66.0 / 66.0 s; hooks EN 4.4 / 4.1 / 4.4 s with the problem told by 9.0 / 8.8 / 9.4 s, AR
  4.2 / 4.2 / 4.3 s by 9.0 / 9.0 / 9.0 s. check_ar_voice: only Riyadh's digit line 12 weak (38%: "دقيقة 2.5").
  check_en_voice on the final resurfacer voice: number formats and "'cause" only.
- Anchors after the rewordings: Riyadh ("break2", "LOTS") with KEYS ("break2", "LOTS") -> "جوفية"; chairlift
  ("break4", "CABLE") -> "كيبل". Both languages "anchors: all found".
- Research (WebSearch, no agents): Riyadh Metro 176 km, six lines, 85 stations, the longest driverless metro network,
  TBMs and viaducts, groundwater pumped out and watertight tunnel lining, a control centre, platform screen doors,
  over 180 trains; detachable chairlifts: the grip opens in the station, tires slow the chair to a walk and speed it
  back up, springs close the grip and a weak grip stops the lift, a concrete counterweight keeps the cable tight as it
  grows in the heat, about 1,000 ft (300 m) a minute and 1,800 people an hour, the first chairlift by James Curran of
  the Union Pacific (Sun Valley, 1936) from his banana-loading hooks; ice resurfacer: blade, auger, wash jets, vacuum,
  a towel spreading hot water that melts the top and bonds, Frank Zamboni 1949 in Paramount, California, about 15
  minutes against about 90 by hand.
- Scenes (v2 look 2):
  - riyadhmetro.py (city, traffic, section, net, platform, map, tag): a night skyline with a Kingdom-Centre-like and a
    Faisaliah-like tower, the viaduct and a driverless train with a kid at the front window (the hook zooms 3.0 -> 1.0
    off the kid); a traffic jam with a 50 °C thermometer; the section with a TBM (tunnel +-90 px), a groundwater layer,
    pumps and lining rings, a train on the viaduct (train_x lerp 1125 -> 1700); six coloured lines and a crossed-out
    driver's cap on a dark disc, then a control room zoomed in; glass platform walls and doors; a 176 counter (Arabic:
    "176" + "كيلو" through arabic.text_ar) and a medal; tag: the uncle from behind in a red-checked shemagh steering an
    imaginary wheel.
  - chairlift.py (closer, station, slope, grip, terminal, port, tag): lift_line() between CAB0 (110, 1090) and CAB1
    (790, 560), the top station at CAB1 (the hook at a station placed further right showed black past the world's
    edge); closer_scene() a big foreground chair (scale 1.55) on a raised cable, also the cover; the station with the
    chair at scale 2.2, a bike for the speed, a skier knocked flat, tires and a speedo; grip_closeup() springs, a tester
    and STOP; terminal() heat sag and the counterweight pit; port() bananas to chairs; tags EN a glove dropped halfway
    up, AR the wedding buffet line (thobes toned to #C9D1DC / #B3BCC9 so they do not bloom white). floor_dark(c,
    y=1250) and mid-tone snow (#C3D0E2 / #9AACC6 / #71839F).
  - resurfacer.py (rink, grooves, cutaway, lens, reveal, tag): mid-tone ice (#9DB7D3 / #7F9DC0 / #6382A8, gloss
    #4F86C2); a top-down rink with a wet strip behind machine_top(); machine_side() cut away (blade, augers, jets,
    vacuum, towel) zoomed 1.45 -> 1.0 before break3, on a dark floor; a magnifier at (250, 590) r 160 for the bond;
    tags EN an arena cheering a mop vs the kitchen (dark floor), AR mom: "لا تشرب بارد وأنت حرّان!".
  - Lessons: build a skia Path first and then call addCircle on it (do not use the return of Path().addCircle(...));
    there is no sfx.rumble or sfx.screech (rumble comes from v2set); light snow, ice and machine colours bloom to
    white under the captions: mid-tones and a dark floor below y 1250.
- Produce (one slug per run: 106 at 20:41Z, 107 at 20:51Z, 108 at 21:00Z): Riyadh EN 69.8 s / AR 69.1 s, chairlift EN
  69.1 s / AR 69.43 s, resurfacer EN 69.1 s / AR 69.1 s; all -14.0 LUFS, peaks -1.9 to -2.2 dBFS, covers true (the
  driverless train on the viaduct at night, a four-seat chair on the cable over the slope, the rink from above with the
  machine and its glossy strip). QA sheets and covers looked at in both languages. Whisper on the mixes (report.json):
  number formats, "Y'all" -> "Yo", dropped "So"/"And", Riyadh "a train" -> "are trained", resurfacer line 2 "with hot
  water" -> "without water" (the voice alone is heard right; the caption carries it), "grooves" -> "droves", "packed
  arena" -> "pacterena".
- Posts: one commit (067865a) pushed at 21:07Z after the Pages deploy of c8ff1cf (after all three produce commits)
  logged "Reported success!" at 21:06:15Z. State 21:10Z: 106 all four scheduled (EN 14:00Z, AR Instagram 08:00Z, AR
  TikTok 08:30Z Nov 29); 107's and 108's AR Instagram scheduled (11:00Z / 14:00Z); 107's and 108's EN Instagram +
  TikTok and AR TikTok wait for Buffer places (every channel 10 of 10 with Friday's 97-99 and Saturday's 100-105). The
  evening run's push adds them first (due-time order) once two of Friday's posts are out on each channel (English 97-98
  by 16:00 PT, Arabic TikTok 97-98 by 18:30 PT); the runs of Nov 28 add any still waiting before the first slot, 107's
  AR TikTok at 03:30 PT Sun. The check-ins of Nov 26 (trig_01B8mDajFB4ywxA6hPqkaNvx 06:30Z, trig_01Juzuz8MiV4WvyYVXvx3QgF
  15:00Z Nov 28) only look at 99-105. If the Arabic allowance runs out first, the Arabic TikToks of 107-108 cannot be
  added: tell the owner, do not dispatch again.
- LINEUP: 106-108 taken; 115 a tower crane, 116 the Akashi Kaikyo Bridge, 117 float glass appended (nine entries ahead
  of 108: 109-117).

## Nov 27 2026 (show run, 13:17 PT): Survival Mode 7 "You vs Chores" (sm07) for Sat Nov 28
- TODAY Fri Nov 27 PT, TOMORROW Sat Nov 28 PT. Hand-off done 14:17 PT (the run took an hour).
- Step 0. No `tools.yml cmd=status` dispatch: the status.yml cron (the same scripts/status.py) ran by itself at 21:25Z,
  three minutes after this run began, so the state was fresh and a second look would only have cost about 13 more
  requests per account (the Arabic account had 72 left before the cron). sm06 is NOT OUT: posts/sm06.yml still holds all
  six targets, state/sm06.json has none, and `yt_desk.py check` prints its four YouTube videos as OVERDUE (sm05 the same
  since Nov 26). The ledger's last entry is still 01:07Z Nov 25, and `yt_desk.py plan` lists builds 91-99 under "not for
  tomorrow": nothing has gone through the desk for Thu Nov 26 or Fri Nov 27. list_triggers (one-shots, completed ones
  included): the main chat's "Build-It YouTube desk: afternoon round" last fired 00:45Z Nov 27 (Thu 16:45 PT) and its
  "evening round" 05:30Z Nov 26 (Wed 21:30 PT); neither set its next day, so NO desk round is scheduled today. Told the
  owner at the top of the message: nothing uploads until he opens the main chat with Chrome open and writes "go".
  Nothing repaired, no trigger touched or fired.
- For whoever picks sm06 up: handoff.py force-pushes the `show` branch, so sm06's full cuts, thumbnails and sheet were
  kept first on the branch `show-sm06` (b1baad3, the commit of the Nov 26 hand-off; the links inside its sheet still say
  /show/), as `show-sm05` keeps sm05's. Their `at:` times have passed: a released target goes out "now + 2 minutes".
- sm03's and sm04's Arabic TikToks stay in error ("potential spam"); not requeued (the Arabic allowance, and TikTok has
  refused every Arabic show short so far).
- Pick: dishwasher, washer, fridge, vacuum (all Mansour, all v2, all retired: after the blobless deepen `fetch` took
  them from git history, fridge e0dc8f9^, washer a1a9ddd^, dishwasher and vacuum 0bc48b0^). The first episode set in a
  house: the worlds are rooms (the dinner table / wash day / the kitchen / the living room; Arabic السفرة / غرفة الغسيل /
  المطبخ / الصالة) and the bosses are the chores (the dishes, the laundry, the heat, the dust). "No hands. No ice. No
  broom."; joke row "FINGERS LIFTED 0" ("كم إصبع حرّكت؟"); line 8 "you never lifted a finger. Your hands say thank you ...
  with enzymes, concrete, a boiling liquid and a tornado". Level 1 is the dishwasher: the best-watched of the four as a
  build in English (state/metrics.json: 1,603 Instagram views, 27 s average watch; the fridge led in Arabic with 1,590),
  and its joke (mom washes every plate by hand first / uses the machine as a drying rack) ends the short cut. Left out:
  100-105 (they post as builds on Saturday), 106-108 (Sunday), hagiasophia (show rule). Stock after sm07 (stock.py):
  taipei, petronas, handwarmer, museum, rainvortex, noodles, jeddahtower, sprinkler, albahar, bubblewrap, gcans, brooklyn,
  riyadhmetro, chairlift, resurfacer = 15 builds, almost four episodes, and it grows while the daily builds stay v2
  (ideas: towers against the wind = taipei, petronas, jeddahtower, albahar; water on the loose = gcans, sprinkler,
  rainvortex + one; getting people across = brooklyn, riyadhmetro, chairlift + one).
- Voices. ElevenLabs read 195,387 before and 205,457 at 13:57 PT (33.5% of 613,234); this episode took about 2,030 of
  those (English 921 + two retakes of lines 5 and 7, about 510; Arabic 599 in one pass), the rest of that half hour was
  other projects. Ballen eleven_v4 x1.11, 54.3 s; Mansour eleven_multilingual_v2 (the `model` input) x1.11, 47.1 s.
  Whisper small on Ballen: take 1 "The laundry room" -> "The Laundry Boon" and "Your broom" -> "Your bloom"; take 2 (the
  world changed to "The bathroom", "A broom") -> "the Bathrain" and "Final level" -> "I ain't no level". Both bad lines
  carried `[amused]` in both takes; with `[playful]` and the world "Wash day", take 3 differs only in number formats.
  Lesson: when an `[amused]` line is misheard, change the tag, not only the words. Arabic 0-8% a line, no weak lines. On
  the four finished files every new line is heard in its place (English only number formats; Arabic worst 12% / 11%, on
  the shared closing lines under the fanfare and the flashes).
- New in the layer: icons `hand` and `broom` (layout.ICON), and `flash_dim`, a level's optional key that darkens that
  world's flashes in the cold open and in the short's teaser (not the thumbnail). The washing machine close up is almost
  all white and the white stamp and captions sank into it: `flash_dim: 0.28`, and its `still` moved to 6.5 s (the machine
  small on its dark wall) so the level card is not pale. Shots: dishwasher 4.9 (the pull-back from the racks to the whole
  machine), washer 3.9 (full spin, the speedometer at 130 km/h), fridge 1.6 (open and glowing, the sun in the window),
  vacuum 2.0 (the motor and the bin close up); every default hook-end was a bare start (a sink, a bucket, a frozen lake,
  a broom on a dusty floor). All in the README.
- Arabic cards: dots under the boss name collide like deep tails do. The ي of "الغسيل" met the sub "الوسخ لاصق في الخيوط"
  (now "النقع ما ينفع") and the ب of "الغبار" met the shadda of "تطيّره" in the sub (now written without it). Seen on
  full-size crops of the four cards before the long render.
- Cuts (all -14.0 LUFS): English full 4:46.1 (true peak -2.1 dBFS, 81.7 MB at crf 24, chapters 0:00 0:13 1:17 2:22 3:25
  4:26), short 1:27.9 (-2.2, 42.2 MB); Arabic full 4:50.3 (-2.5, 83.1 MB at crf 24, chapters 0:00 0:12 1:16 2:23 3:27
  4:33), short 1:25.9 (-2.3, 42.3 MB). Stills sheets and 128 frames pulled from the four finished files looked at
  (words, Arabic right to left, the right boss on each level). Render: Arabic chain 13:46-14:06, English 13:57-14:16
  (the English voice was only ready at 13:56).
- Hand-off: media/sm07-en.mp4 + media/sm07-ar.mp4 and posts/sm07.yml on main with ALL six targets on hold (790f76a).
  kit/show/youtube/sm07.yml -> handoff.py pushed the two full cuts, the two thumbnails and sheet.json to the `show`
  branch; every raw link answers 200 and `yt_desk.py plan` lists the four videos first on each channel (then builds
  100-105). For Sat Nov 28 PT: Arabic full 09:00, English full 10:00, Arabic Short 10:30, English Short 12:15 (YouTube,
  the main chat); TikTok + Instagram Arabic 10:30 (18:30Z), English 12:15 (20:15Z) after `yt_desk.py release sm07`.
- The session's clone again sat on a Nov 23 `main` with HEAD detached at the tip, and a plain pull hung for two minutes
  on four days of media. The recipe of the Nov 26 entry (`git update-ref refs/remotes/origin/main HEAD`, `git checkout
  -B main HEAD`, then the blobless deepen with `--deepen=800`) is the fast way; a local branch `old-main-snapshot` keeps
  the old pointer and can be ignored.
- After the push: the Post workflow (22:20Z) logged all six sm07 targets "on hold" (state/sm07.json has none) and, a
  queue place being free, scheduled 107's English Instagram + TikTok (16:30Z Nov 29). 107's Arabic TikTok and 108's
  English Instagram + TikTok and Arabic TikTok still wait for places. Allowance after it ("30d" r=): English 135,
  Arabic 56 (the 21:25Z status cron took 14 from each, this push 4 and 2). Message, push notification, the two short
  cuts and the two thumbnails went to the owner at 14:20 PT; claude/build-it-4-minute-show.md has episode 7 in its table.

## Nov 27 2026 (evening run, 18:37 PT): 109 the Eastgate Centre, 110 the Bahrain World Trade Center, 111 a pin tumbler lock (v2; post Sun Nov 29 PT)
- TODAY Fri Nov 27 PT, TOMORROW Sat Nov 28 PT, but Saturday already carries six builds (100-105) and the midday run put
  106-108 on Sunday's first three slots, so 109-111 take Sunday's evening slots: EN 13:30 / 16:00 / 18:30 PT = 21:30Z
  Nov 29 / 00:00Z / 02:30Z Nov 30; AR Instagram 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 29; AR TikTok
  12:30 / 15:30 / 18:30 PT = 20:30Z / 23:30Z Nov 29 / 02:30Z Nov 30 (6 h after 108's 06:30 PT, 2 h after the show's
  10:30 PT, then 3 h apart). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push.
  YouTube: verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS (the runs of Nov 28, builds 112-117; 111's line 10 promises the Sydney Harbour Bridge, "the bridge
  Sydney calls the Coathanger"): Mon Nov 30 PT, the usual grid (midday EN 06:00 / 08:30 / 11:00, AR 00:00 / 03:00 /
  06:00, AR TikTok 00:30 / 03:30 / 06:30 PT, 6 h after 111's 18:30 PT Sun; evening EN 13:30 / 16:00 / 18:30, AR 09:00 /
  12:00 / 15:00, AR TikTok from 12:30 PT).
- Status at the start (tools.yml status, 02:51Z): Friday's six builds 94-99: English Instagram + TikTok all twelve out
  at their slots, Arabic Instagram all six; Arabic TikTok 93 (00:30 PT), 94 and 98 out, 99 at 21:30 PT; 95, 96 and 97
  refused ("potential spam") and 80's requeue refused again (08:30 PT). Not requeued: every requeue lists all sent
  posts first and costs Arabic requests the new posts need, and refused posts have kept being refused on requeue.
- BUFFER API ALLOWANCE, FIXED IN PART: scripts/buffer.py now lists posts in pages of 100 instead of 25 (it falls back
  to 25 for the rest of the run if Buffer ever refuses a big page; it did not). This run's status run cost 5 requests
  per account (about 14 before); every status, metrics and requeue listing and the status.yml cron (about twice a day,
  "17 */6" but GitHub drops most) now cost about a third. After the status run: Arabic 51, English 130 ("30d" r=,
  resets about Dec 10). The schema cache (state/buffer-schema.json) expires 03:30Z Nov 29; the first account that runs
  after that (English, listed first) pays the ~15-request re-read.
- yt_desk check: "nothing overdue", but only because it reads the newest show (sm07, due Sat): sm05 and sm06 were never
  uploaded (posts/sm05.yml and sm06.yml still hold all six targets) and the ledger's newest entry is still 01:07Z
  Nov 25, so 88-99 are not on YouTube either. No desk round is scheduled (list_triggers). Told the owner; not repaired.
- Metrics (02:58Z): 243,736 views (+16,246 in two days; Arabic Instagram +7,547). The two tests planned for Nov 28:
  the hook rules (73-75 vs 64-72) and Seedance (76-95 vs 64-72) show no lift in views and lower watch-through for
  Seedance; English TikTok woke up on Friday (94-97: 102-228 views in hours). Entry in claude/build-it-performance.md.
- Pages: retired ep77, arch-b91, seatbelt-b92 and ep93 (Studio date Thu Nov 26; TikTok + Instagram out or only a
  refused Arabic TikTok left): media/ 1.2 GB -> 944 MB, about 1.05 GB with 109-111. Next: 94-99 once their Friday Studio
  date is a day past (95-97 carry only refused Arabic TikToks; 99's goes out at 21:30 PT).
- Why v2: eastgate-A/B and bahrainwtc-A/B were todo (the on-computer runner has made nothing since 13:24 Nov 26; its
  task shows no bound device); the four jobs are marked skipped in higgsfield/queue.yml. Free Seedance video ends Nov 28.
- Voices: Ballen v4 + Mansour v4. First takes: Eastgate EN 72.2 s at the x1.12 cap (180 words read slowly: long words
  and "..." pauses) / AR 73.1 s; Bahrain EN 68.3 s (cap) / AR 71.8 s; pin lock EN 66.0 s / AR 68.5 s. Eastgate English
  took three more passes: ten lines shortened to 160 words (67.5 s), lines 2, 4 and 11 again (line 2 ended at 9.5 s),
  then line 9 ("brick" heard "Brit"; now "pours out of forty-eight chimneys") -> 66.0 s. Bahrain: the hook lost "between
  them" (5.1 -> 4.8 s), line 6 "a gust" heard "August" (now "in strong winds"), lines 8 and 11 shortened -> 66.8 s. Pin
  lock line 3 "springs" heard "sprains" (now "a spring pushes each pin") -> 66.5 s. Left as heard: "Y'all" -> "Yo",
  Eastgate line 10 "Hit" -> "If" (the pill and caption carry it), number formats. Arabic voices unchanged; only the two
  digit stat lines read weak (Eastgate 31%, Bahrain 34%: Whisper writes the years as digits, the words are right). Hooks
  EN 4.4 / 4.8 / 4.0 s with the problem told by 9.0 / 9.1 / 8.5 s, AR 4.6 / 4.9 / 4.0 s by 9.7 / 9.5 / 8.4 s (only the
  known comma FAILs). ElevenLabs characters this run (voice job logs): first takes 6,372, remakes 1,596 (about 7,970).
- Lesson: keep Ballen v2 scripts near 160-170 words when lines carry long words, names and "..." pauses: 180 words was
  72 s at the cap for Eastgate and 66 s for the pin lock.
- Research: WebSearch (titles) plus the runner's sourced notes in higgsfield/ideas.md for all three (Eastgate: Pearce,
  Arup, ASME, Nautilus, Harvard SEAS, E4C, Hidden Architecture; Bahrain: Wikipedia, Gulf Construction Online, Building,
  Arabian Business, ENR, TU/e 2014, SKF, IET; pin lock: Wikipedia, Lemelson-MIT, antique-padlocks, Schuyler Towne,
  Explain That Stuff). Claims kept to the safe forms the notes give: "no ordinary air conditioning" (it runs fans),
  "about ten air changes an hour" by night, the mounds "mostly breathe, like a lung" (Turner, Harvard 2015), "a later
  study says the other way round they'd make fourteen percent more" (TU/e), "about four thousand years", "by the 1860s
  an American father and son" (Yale Sr. and Jr.).
- Scenes (v2 look 2):
  - eastgate.py (city, oven, section, mound, tag): facade() = two long concrete blocks with ledges over small deep
    windows, vine columns, red tiled roofs with 24 brick chimneys shimmering (wavy()) and a glass atrium; termite_mound()
    a knobbly earth spire with turrets; the hook zooms 2.7 -> 1.0 off the mound's top to the building; oven() a glass
    tower glowing in the sun with workers, a thermometer and a mound inset; section() one block cut open through a day
    (tod 0-3 sky): hollow slabs with concrete teeth, the outer wall with ledges and small windows, a shaft to a chimney,
    a thermal tint (wall_heat, slab_heat), people and computers with heat puffs, night fans with flow_arrows() along each
    slab, floor grilles by day, warm air bands under the ceilings, then up the shaft and out; mound_set() a breathing
    mound with in/out arrows and a lung; office_tag() the AC-remote tug of war (both languages).
  - bahrainwtc.py (towers, plan, front, study, tag): tower(side, taper, sway) = sail-shaped glass towers with the crown
    on the gap side; bridges() trusses with rotors (r 80 in a 176 px gap), strain glows and rubber bearings; plan() a top
    view with sail-shaped footprints (round front to the north, pointed tail), streamlines that slant (wind_ang) and bend
    through the gap (bend), the turbine bar with a padlock; front() towers swaying by different amounts, wind arrows
    longer up high, taper 0 (straight) -> 1; study() the plan turned 180 degrees and a meter to +14%; dad_tag() the light
    switch with the towers in the window. draw_cover() drops "THE" from the English name (see the cover lesson).
  - pinlock.py (door, cutaway, ancient, copy, tag): lock_section() = housing, plug (stripes slide when it turns), the
    dashed shear line (green when every gap sits on it), five pin stacks (spring, driver pin, key pin of KEY_LEN), a key
    whose V-notched blade_top_at() profile lifts the pins as it slides in (off), a screwdriver, red circles for a wrong
    key; end_view() the lock face turning or rattling; door_scene() with an x-ray lens over the lock; ancient() the
    wooden bolt lock and an arm-long key shrinking into a cylinder and a flat key; copy: two keys with height markers;
    tags EN the spare key under the doormat, AR looking for the key that is in your pocket.
  - Lessons: bik's hexrgb() reads only #RRGGBB, so "#FFFFFF00" is OPAQUE white (it painted both Bahrain towers white):
    put alpha in P(color, a) or the lin_paint a=; cover._fit() falls back to ONE line that runs off the frame when no
    two-line split fits at size 88 ("THE BAHRAIN WORLD TRADE CENTER"), and make_cover's "inside the grid crop" checks
    only y: look at every cover; light grey pins and a silver key bloomed white: mid-tone metals (#6B7484 / #A3ACB9).
- Produce (one slug per run; 109 and 110 dispatched 03:36Z, 111 at 03:43Z; commits b5ff964 04:01Z, 27bb619 04:05Z,
  f5d947e 04:09Z): Eastgate EN 69.1 s / AR 76.23 s, Bahrain EN 69.87 s / AR 74.93 s, pin lock EN 69.57 s / AR 71.6 s;
  all -14.0 LUFS, peaks -2.0 to -2.2 dBFS, covers true (the office at dusk with its chimneys, the two towers lit with
  three rotors, the lock cut open with every gap glowing on the shear line). QA sheets and covers looked at in both
  languages. Whisper small on the three English mixes: number formats, "Yo", "If follow", "Hey, congrats", "sidewind",
  "pinlocks" only; CI's base.en heard "termite mound" as "turn-right mound", "breathe, like a lung" as "brief, like
  alone" and "wind turbines" as "winter bonds": small hears all three right. Anchors, sweeps and save checks clean in
  both languages.
- Posts: one commit (975f846) pushed at 04:15Z after the Pages deploy of f5d947e (the last produce commit) ended in
  success (run 46106226493). The retirement push before it (7a2491f, it touches media/) had already started a posting
  run at 03:45Z that added 107's AR TikTok and 108's EN Instagram + TikTok and AR TikTok. State 04:16Z: 109's EN
  Instagram + TikTok (21:30Z Nov 29) and AR Instagram (17:00Z) scheduled; 109's AR TikTok and all eight Instagram +
  TikTok targets of 110-111 wait for Buffer places (every channel 10 of 10 with Saturday's 100-105 and Sunday's
  106-109). Saturday's posts free places from 00:00 PT; the runs of Nov 28 add them in due-time order with their pushes
  (the earliest waiting slot is 110's AR Instagram, 12:00 PT Sun), and this session's check-in (trig_01LQ3CoRmeEGZ6qq8sqJwb1d) at 15:30Z Nov 29 (07:30
  PT Sun) dispatches post.yml once if any still waits.
- BUFFER ALLOWANCE AFTER THE RUN: Arabic 39, English 117 (status 5, metrics about 5, two posting runs 4 + 3 per
  account). At six builds a day the posting alone costs about 16 a day per account (one request per post created plus
  two or three per run), the cron about 10 and each production run's status look 5: Arabic runs out around Sun Nov 29,
  English around Mon Nov 30, and then nothing new reaches Buffer until about Dec 10. Told the owner (his call: Buffer's
  API upgrade, or fewer posts a day until the reset).
- LINEUP: 109-111 taken; 118 the King Fahd Causeway, 119 Velcro, 120 Table Mountain's rotating cable car appended (nine
  entries ahead of 111: 112-120).
- Check-in 15:30Z Nov 29 (07:31 PT Sun, trig_01LQ3CoRmeEGZ6qq8sqJwb1d): all twelve Instagram + TikTok targets of 109-111
  are on Buffer at their Sun Nov 29 PT slots (added by the pushes of Nov 28); nothing waits or failed, nothing
  dispatched, no notification. Allowance at the 04:09Z Nov 29 posting run: Arabic 7, English 75.

## Nov 28 2026 (midday run, 11:23 PT): 112 the Sydney Harbour Bridge, 113 Formula Rossa, 114 an aluminum soda can (v2; post Mon Nov 30 PT)
- TODAY Sat Nov 28 PT, TOMORROW Sun Nov 29 PT, but Sunday already carries six builds (106-111), so 112-114 take Monday's
  first three slots, as the evening run of Nov 27 set out: EN 06:00 / 08:30 / 11:00 PT = 14:00Z / 16:30Z / 19:00Z Nov 30;
  AR Instagram 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; AR TikTok 00:30 / 03:30 / 06:30 PT = 08:30Z / 11:30Z /
  14:30Z (6 h after 111's 18:30 PT Sun). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the
  push. YouTube: verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS (the evening run of Nov 28, builds 115-117; 114's line 10 promises the tower crane, "a crane that
  makes itself taller"): Mon Nov 30 PT English 13:30 / 16:00 / 18:30, Arabic Instagram 09:00 / 12:00 / 15:00, Arabic
  TikTok 12:30 / 15:30 / 18:30 PT (2 h after the show's 10:30 PT, 3 h apart).
- Status at the start (tools.yml status, 19:32Z): Saturday's 100 and 101 all out; 102 out but its Arabic TikTok
  ("potential spam", 06:30 PT); 103's Arabic Instagram out (09:00 PT), the rest of 103-105 scheduled for the afternoon;
  Sunday's 106-108 all scheduled, 109's English + Arabic Instagram scheduled, 109's Arabic TikTok and 110-111 waiting for
  queue places. Not requeued (102's Arabic TikTok and the older refusals): the Arabic Buffer allowance (below).
- yt_desk check: OVERDUE sm07, all four (AR full 09:00, EN full 10:00, AR Short 10:30, EN Short 12:15 PT Sat): no desk
  round ran (the ledger's newest entry is still 01:07Z Nov 25), so sm05-sm07 and builds 88 on are not on YouTube and
  sm07's TikTok + Instagram targets stay held. Told the owner at the top of the message; not repaired here.
- BUFFER API ALLOWANCE ("30d" r=): after the status run Arabic 29 / English 107; the 20:13Z status cron took about 5 more
  each. The post push of 112-114 (20:56Z) cost Arabic 12 / English 8 requests: **Arabic 12, English 94 left** (resets
  about Dec 10, t=991124 s). A status read costs about 5 Arabic requests (the status.yml cron and tools.yml status
  alike) and a push about 3 plus 1 per new post, so the cron and the evening run use the Arabic rest tonight: after that
  no new Arabic post reaches Buffer and no Arabic status read works until the reset. The owner was told again (his
  call: Buffer's API upgrade, or pausing the status cron until the reset).
- Pages: retired ep94-ep97 (TikTok + Instagram out or only a refused Arabic TikTok left; Studio dates more than a day
  past, the desk no longer lists them): media/ 1.1 GB -> 889 MB, about 1.0 GB with 112-114. The retirement commit carried
  [skip ci] so it started no posting run (saves Arabic requests). Next: 98-102 once their Studio dates are a day past.
- Why v2: harbourbridge-A/B and formularossa-A/B were todo (the on-computer runner has made nothing since 13:24 Nov 26);
  the four jobs are marked skipped in higgsfield/queue.yml. Free Seedance video ended Nov 28. The runner queued
  towercrane-A/B for 115 at 12:15 PT.
- Voices: Ballen v4 + Mansour v4. First takes (voice runs 222-224): harbourbridge EN 66.0 s (x1.09) / AR 66.0 s,
  formularossa EN 66.0 s (x1.11) / AR 66.7 s (x1.12 cap), sodacan EN 66.2 s (x1.12 cap) / AR 66.0 s. Whisper small on
  Ballen: harbourbridge line 7 "cranes" heard "clans" (tag [amused] -> [playful] and a "..." before "as it grew": heard
  right), sodacan line 8 "pull tabs" heard "pool tabs" (now "old tabs came right off"): remade, only those lines (runs
  225-226). Final: harbourbridge 66.0 / 66.0 s, formularossa 66.0 / 66.7 s, sodacan 66.4 / 66.0 s; hooks EN 4.7 / 3.8 /
  3.9 s with the problem told by 9.3 / 8.4 / 8.6 s, AR 4.7 / 4.7 / 4.0 s by 9.3 / 9.2 / 9.4 s (only the known comma FAILs).
  check_ar_voice: no weak lines but formularossa's digit lines 2 and 12 (32% / 40%; line 2 is 6% with the digits read
  as words). ElevenLabs Pro 210,271 -> 213,187 of 613,234 (35%) by the counter.
- Research: WebSearch titles plus the runner's sourced notes in higgsfield/ideas.md (Harbour Bridge: NMA, MHNSW, NSW
  Government Dec 2024, Wikipedia, ICE, BridgeClimb, Technology in Australia; Formula Rossa: Guinness Apr 2026, Wikipedia
  incl. Accelerator Coaster, RCDB, Popular Science 2011, How It Works, Eureka; soda can: CSMonitor and Hackaday Apr 2015,
  Machine Design 2009, Penn State MATSE 81, Smithsonian). Safe forms kept: the arch "rises up to 18 cm" and "stands on
  four giant pins" as two facts (no page ties them), "one night in August 1930"; "a launch like this" for the
  accumulators, catch car and magnetic brakes (general Intamin accelerator design), "a Guinness World Record" for the
  launch, never "the fastest coaster" (Falcons Flight passed it on Dec 31 2025); "about as thin as paper", "as hard as
  a car tire" (normal fill about 45 psi), "up to ninety PSI".
- Scenes (v2 look 2):
  - harbourbridge.py (harbour, build, heat, close, tag, chair): a side elevation in screen space: yb()/yt() the bottom
    and top chords (BEAR_Y 840, RISE 340, crown about y 466), half_arch(side, b) builds each half panel by panel from its
    bearing (b 0..1), granite pylons with road arches, cables() fanning from the top chord over the pylon into a tunnel
    cut in the sandstone, creeper() cranes riding the tips, a barge crane that falls short, a ferry, ghost pillars
    crossed out, rotate() about the bearing for the tip-over (break2) and for the closing (reveal: the tips lowered
    until they touch, sparks), a heat close-up (sun, thermometer, dashed cold arch, the arch raised, a ruler, a
    hinge-pin lens), 22 locomotives on the deck for the stat, fireworks and the Opera House's sails in the front right
    for the cover, a coat-hanger outline drawn over the arch for the tag, then a chair under a coat (AR: the thobe on the
    couch). STAT_Y 1080 puts the stat cards over the water, below the bridge.
  - formularossa.py (park, launch, brakes, goggles, tag): rider() heads in profile with goggles and blown hair; car() a
    red race-car-shaped car (no badge), train(); the launch and brake sets use a close camera (Z_L 1.7) so two cars fill
    the frame; ghost_hill() a 200 m hill and a 70-floor tower crossed out, carrier() a jet catapulted off a deck in a lens,
    power_pole() + a two-bar gauge (what the wires give vs one launch), tanks() oil squeezing gas drawn as springs and a
    winch, catch_cart() a yellow cart with its hook up into the front car, red-hot pads with sparks vs magnets with eddy
    rings, speedo(); face() a big profile with goggles, sand and a fly that bounces off; tags EN a drive-thru line and a
    spinning clock, AR a green light and the car in front lit by a phone.
  - sodacan.py (table, pressure, factory, taste, coat, beach, lid, squeeze, tag): can() a plain can (silver, a teal wave
    band of bubbles, no writing) with dents/crumple by squeezing the outline, drops and cold mist; lens() the wall's
    edge beside a sheet of paper; xray_can() fizz and push arrows, the bottom flat-bulging vs domed; tire_gauge();
    factory() disk -> press -> cup -> ironing rings -> tall body; drinker() with a nuts-and-bolts thought bubble; a
    spray nozzle coating the inside; beach() old ring tabs and a foot; lid_top() the stay-on tab as a lever that pushes
    the flap in; squeeze() two cans in hands (empty crumples, full barely dents); tag a friend shaking the can, a hand
    reaching in, spray.
  - Lessons: a wide subject (a bridge) in a 9:16 frame: move it up (crown near y 470) and fill the lower third with
    foreground (water, ferry, Opera House) rather than zooming it off the pylons; put stat cards where the subject is not
    (STAT_Y); Arabic stat cards: no Latin letters in the big value ("6M" -> "6" + "ملايين مسمار", "100B+" -> "100+" +
    "مليار علبة بالسنة"); a run cancelled after its plan job still runs its collect job: cancel it again.
- Produce (one slug per run; 113 dispatched 20:13Z, 112 and 114 again at 20:19Z after the Arabic stat fix; commits
  5f7792c 20:40Z, 2ad8171 and eed401f 20:46Z): harbourbridge EN 69.1 s / AR 69.1 s, formularossa EN 69.1 s / AR 69.77 s,
  sodacan EN 69.47 s / AR 69.1 s; -13.9 to -14.0 LUFS, peaks -2.0 to -2.2 dBFS, covers true (the lit bridge with fireworks
  and the Opera House, the red train at night under the lit hill, the cold can). QA sheets and covers looked at in both
  languages. Whisper small on the three English mixes: number formats, "Yo", "hope they" for "hoped they'd", formularossa
  "fly" -> "flight" under the bounce sound (the voice alone and the caption are right), sodacan "tab" -> "tap"; CI's
  base.en heard "as it grew" -> "as a group", "fizz" -> "fist", "shape" -> "shake": small hears all three right.
  Anchors, sweeps and save checks clean in both languages.
- LINEUP: 112-114 taken; 121 the yakhchal, 122 popcorn, 123 the cat's eye road stud appended (nine entries ahead of 114:
  115-123).
- State (posting run 20:56Z, after the Pages deploy of the produce commits succeeded): 112 all four scheduled (EN 06:00,
  AR Instagram 00:00, AR TikTok 00:30 PT Mon); 113 AR Instagram 03:00 + AR TikTok 03:30 PT scheduled; 114 AR Instagram
  06:00 PT scheduled. Waiting for queue places (10 of 10): 113 and 114 English Instagram + TikTok and 114's Arabic
  TikTok; the evening run's push adds them in due-time order once Saturday's 103-105 have gone out. The same push
  scheduled 109's Arabic TikTok and all eight Instagram + TikTok targets of 110-111.

## Nov 28 2026 (show run, 13:17 PT): Survival Mode 8 "You vs Impossible" (sm08) for Sun Nov 29
- TODAY Sat Nov 28 PT, TOMORROW Sun Nov 29 PT. Hand-off done 14:17 PT (the run took an hour).
- Step 0. No `tools.yml cmd=status` dispatch: the state was 25 minutes old (posting run 20:56Z; status cron 20:13Z), the
  Arabic Buffer allowance stood at 12 requests ("30d" r=12, English 94) and a status look costs about 5 of them, and no
  target of the show is in Buffer at all: posts/sm05.yml, sm06.yml and sm07.yml still hold all six targets and their
  state files are empty, so there was nothing to requeue. `yt_desk.py check`: OVERDUE sm07, all four (AR full 09:00, EN
  full 10:00, AR Short 10:30, EN Short 12:15 PT Sat). The ledger's newest entry is still 01:07Z Nov 25. list_triggers
  (one-shots, completed ones included): the main chat's "Build-It YouTube desk: afternoon round" last fired 00:45Z
  Nov 27 (Thu 16:45 PT) and its "evening round" 05:30Z Nov 26; neither set its next day, so NO desk round is scheduled
  today either. Told the owner at the top of the message. Nothing repaired, no trigger touched or fired.
- For whoever picks sm07 up: its full cuts, thumbnails and sheet were kept on the branch `show-sm07` (b7333d0, the
  commit of the Nov 27 hand-off; made with the GitHub MCP create_branch from `show`, no download) before handoff.py
  replaced `show` with sm08. `show-sm05` and `show-sm06` keep the two before it. After this hand-off `yt_desk.py check`
  says "nothing overdue" again, only because it reads the newest sheet.
- Pick: jeddahtower, museum, albahar, rainvortex. THE FIRST EPISODE MADE ONLY OF eleven_v4 BUILDS (96 on): J. Ballen
  reads the builds and the show's lines, so the English cut has one voice all through (the owner's choice of Nov 23);
  the Arabic lines were recorded WITHOUT the `model` input, so Mansour is on eleven_v4 like the four builds, and each
  Arabic line starts with one audio tag like the English ones. `build_show.py` cut the newer builds without a change
  (their scene files give the same tl / spans / reveal / tag labels). Left out: 106-111 (they post as builds on Sunday),
  112-114 (Monday), hagiasophia (show rule). Idea: four buildings that sound impossible. "No columns. No river. No solid
  ground." (museum / rainvortex / jeddahtower); bosses the height, the shape, the desert sun, the splash (Arabic
  الارتفاع / الشكل / شمس الصحرا / الرذاذ); joke row "STAIRS CLIMBED 0" ("كم درجة طلعت؟"); line 8 "you never took the
  stairs. Your knees say thank you ... with three wings, a steel basket, two thousand umbrellas and a glass doughnut"
  (Arabic "رجولك تشكرك": "ركبك" can be read two ways without vowels). Level 1 is the Jeddah Tower (build 100, a Saudi
  story for Kef Tenbeni; its joke about glasses fogging up outside the car ends the short). metrics.json (02:58Z) is
  older than builds 100-105, so the numbers did not help choose.
- Stock after sm08 (stock.py): taipei, petronas, handwarmer, noodles, sprinkler, bubblewrap, gcans, brooklyn,
  riyadhmetro, chairlift, resurfacer, eastgate, bahrainwtc, pinlock, harbourbridge, formularossa, sodacan = 17 builds,
  four episodes, and it grows while the daily builds stay v2. Only taipei and petronas still play Easton in English and
  eleven_multilingual_v2 in Arabic: an episode with them has two English voices again (ideas: the wind = taipei,
  petronas, eastgate, bahrainwtc; small things in your pocket = handwarmer, bubblewrap, pinlock, sodacan or noodles;
  crossings = brooklyn, harbourbridge, riyadhmetro, chairlift; water = gcans, sprinkler + two).
- Voices. ElevenLabs read 213,187 before and 224,630 at 14:18 PT (36.6% of 613,234); this episode took 2,087 of those
  (English 1,006 + a retake of lines 4 and 7, 302; Arabic 779 with the tags, in one pass), the rest of that hour was
  other projects. Ballen eleven_v4 x1.117, 61.2 s; Mansour eleven_v4 x1.117, 57.8 s (runs 227 and 228, five minutes
  each). Whisper small, Arabic: 0-11% a line, no weak lines. English take 1: line 4 "You want a tower" heard "You want
  to tower" and line 7 "falling water" heard "fallen water", also in the lines' own takes at natural speed. Reworded
  ("You're building a tower", "a straight drop would splash everybody"): line 4 clean; line 7 "would" heard "with" in
  the sped-up voice file but right in its own take at natural speed, so it stayed. Lesson (in the README): Ballen
  swallows small words; when only a little word differs, run Whisper on series/voice/<id>_lines/L0N.mp3 before a retake.
  On the four finished files every new line is heard in its place (English: number formats, "four" as "for", "at noon"
  as "that noon" under the music, "donut"; Arabic worst 13%, line 2 and the shared closing line under the flashes).
- New in the layer: icons `column` and `tower` (layout.ICON). `tower` is a small skyline: a lone tapering tower on a
  ground line read as a traffic cone at ribbon size. `flash_dim: 0.25` on albahar: its cream shades sat under the white
  stamp ("BAKED OFFICES" / "مكاتب أفران") and under the boss name in the short's teaser; seen on frames of the first
  render, so all four cuts were rendered twice. Shots: jeddahtower 0.6 (the tower close up at sunset, its crane on top;
  the hook ends on bare ground with seashells), museum 3.4 (the pull-back from the glowing letters to the whole ring),
  albahar 3.2 (both towers with their shades shut; the hook ends on three bare glass towers), rainvortex 1.6 (the
  waterfall pouring through the roof; the hook ends with the water off). The same times fit both languages.
- Arabic cards: the ع of "الارتفاع" reaches down beside the sub line, so the sub is two words ("كيلو لفوق"). Stat labels:
  "270 عمود تحت الأرض" for the piles, because the cold open says "بدون عمدان" about the museum; "~50% HEAT STOPPED" /
  "من الحر توقفه" (a long label is drawn very small). The blue boxes under the captions in the Rain Vortex level are the
  build's own water tanks, as posted on Nov 27.
- Cuts (all -14.0 LUFS): English full 4:51.9 (true peak -2.2 dBFS, 93.8 MB at crf 22, chapters 0:00 0:14 1:20 2:23 3:26
  4:30), short 1:30.1 (-2.2, 38.6 MB); Arabic full 4:51.9 (-2.1, 91.0 MB at crf 22, chapters 0:00 0:14 1:18 2:23 3:30
  4:32), short 1:27.6 (-2.1, 37.1 MB). Looked at: the stills sheets, about 120 frames pulled from the four final files
  and 66 from the first Arabic render (words, Arabic right to left, the right boss on each level). Render: one full
  cut alone took about 7 minutes to its master file and 10 with the smaller copy; the final pass, both languages side
  by side, 13:58-14:14 for the four cuts.
- Hand-off: media/sm08-en.mp4 + media/sm08-ar.mp4 and posts/sm08.yml on main with ALL six targets on hold (ca11744).
  THE COMMIT CARRIES [skip ci]: with every target on hold a posting run has nothing to send for the show and would
  still cost Arabic requests (2 to 3 of the 12); the builds waiting for queue places (113 and 114 English, 114's Arabic
  TikTok, all due Monday) are added by the evening run's push as planned. So state/sm08.json does not exist yet
  (`yt_desk.py release` does not need it; post.py falls back to the raw link if Pages has not built the media).
  kit/show/youtube/sm08.yml -> handoff.py pushed the two full cuts, the two thumbnails and sheet.json to the `show`
  branch; every raw link answers 200 with the right size, and `yt_desk.py plan` lists the four videos first on each
  channel (then builds 106-111). For Sun Nov 29 PT: Arabic full 09:00, English full 10:00, Arabic Short 10:30, English
  Short 12:15 (YouTube, the main chat); TikTok + Instagram Arabic 10:30 (18:30Z), English 12:15 (20:15Z) after
  `yt_desk.py release sm08`. By then the Arabic Buffer account may have no requests left (resets about Dec 10).
- The session's clone again sat on a Nov 23 `main` with HEAD detached at the tip, and a plain `git fetch origin` hung
  for two minutes on the other branches. `git fetch origin main` (seconds), then `git checkout -B main origin/main`, and
  `git pull --rebase origin main` before every push, is enough; the 50-commit clone reached museum's retired video
  (d791c1c^) without a deepen. The Whisper model (639 MB) downloaded and unpacked in about two minutes.
- Message, push notification, the two short cuts and the two thumbnails went to the owner at 14:21 PT (top of the
  message: sm07 overdue, sm05 to sm07 never uploaded, no desk round scheduled, the Arabic Buffer allowance);
  claude/build-it-4-minute-show.md has episode 8 in its table.
- Seen after the pushes (Actions list): [skip ci] kept the Post workflow from starting (no "Post episodes" run for
  ca11744), but "pages build and deployment" still ran for every one of these commits, so Pages gets media/sm08-*.mp4
  anyway. The Pages host itself is not reachable from the run's shell (the proxy answers 403 for falak-labs.github.io),
  so only the raw links were checked; not retried.

## Nov 28 2026 (evening run, 18:37 PT): 115 a tower crane, 116 the Akashi Kaikyo Bridge, 117 float glass (v2; post Mon Nov 30 PT)
- TODAY Sat Nov 28 PT, TOMORROW Sun Nov 29 PT, but Sunday already carries six builds (106-111) and the midday run put
  112-114 on Monday's first three slots, so 115-117 take Monday's evening slots: EN 13:30 / 16:00 / 18:30 PT = 21:30Z
  Nov 30 / 00:00Z / 02:30Z Dec 1; AR Instagram 09:00 / 12:00 / 15:00 PT = 17:00Z / 20:00Z / 23:00Z Nov 30; AR TikTok
  12:30 / 15:30 / 18:30 PT = 20:30Z / 23:30Z Nov 30 / 02:30Z Dec 1 (6 h after 114's 06:30 PT, 2 h after the show's 10:30
  PT, then 3 h apart). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push. YouTube:
  verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS (the runs of Nov 29, builds 118-123; 117's line 10 promises the King Fahd Causeway, "a road across the
  sea to Bahrain"): Tue Dec 1 PT, the usual grid (midday EN 06:00 / 08:30 / 11:00, AR 00:00 / 03:00 / 06:00, AR TikTok
  00:30 / 03:30 / 06:30 PT, 6 h after 117's 18:30 PT Mon; evening EN 13:30 / 16:00 / 18:30, AR 09:00 / 12:00 / 15:00, AR
  TikTok from 12:30 PT). BUT the Arabic Buffer account will have about 1 request left (below): Tuesday's Arabic posts
  cannot reach Buffer unless the owner upgrades Buffer's API or the window resets (about Dec 10).
- BUFFER ALLOWANCE, NEW RULE IN THE SCRIPTS: Arabic had 12 requests left (20:56Z), a status read costs about 5 and the
  Arabic posts of 114-117 need about 2 + 7. So scripts/buffer.py now records what every answer leaves of the 30-day
  window in state/buffer-quota.json (post.py, status.py and metrics.py save it), and status.py and metrics.py skip an
  account with fewer than 20 left (`--reserve N` overrides, 0 always reads). A skipped (or failed) read no longer marks
  that account's targets "not listed": they keep their state, status.md shows "(not re-read)", and metrics.json keeps
  the last numbers of the unread account ("kept": {"ar": "2026-11-28T02:58Z"}). The status.yml cron and post.yml's
  status step use the same rule, so they no longer spend Arabic requests. English reads stop too once English is under
  20. Posting (post.py) is never held back by it.
- Status at the start (tools.yml status, English only, 02:51Z): Saturday's English Instagram + TikTok all twelve out
  (100-105). Arabic (last read 20:13Z): Instagram 100-104 out, TikTok 100-101 out, 102 refused ("potential spam"); 105's
  Instagram and the TikToks of 103-105 not re-read. Nothing requeued (Arabic allowance; refused posts keep being
  refused). English allowance 94 -> 89.
- yt_desk check: "nothing overdue", only because it reads the newest sheet (sm08, due Sun): sm05-sm07 were never uploaded
  and the ledger's newest entry is still 01:07Z Nov 25 (builds 88 on are not on YouTube). Told the owner; not repaired.
- Metrics (02:57Z, English only): 245,822 views (+2,086); English TikTok stayed awake (94-99 median 170 views, the hand
  warmer 394), English Instagram flat at about 206 a post. Entry in claude/build-it-performance.md.
- Pages: retired ep98 and ep99 (all TikTok + Instagram sent, Studio date Fri Nov 27 a day past): media/ 1.1 GB -> 984 MB
  (the show's sm01-sm08 are about 570 MB of it and are never retired by these runs). Next: 100-102 once their Saturday
  Studio date is a day past, then 103-105.
- Why v2: towercrane-A/B and akashi-A/B were still todo (free Seedance video ended Nov 28); the four jobs are marked
  skipped in higgsfield/queue.yml. Lesson: a status text with ": " in it must be quoted in queue.yml (my first edit broke
  the YAML for a minute; fixed in cedb94f).
- Research: WebSearch (titles only) plus the runner's sourced notes in higgsfield/ideas.md (tower crane: HowStuffWorks
  "How Tower Cranes Work" and "How do tower cranes grow?", HSE FOD 5-2014 and 2-2014, Vertikal 2006; Akashi: Wikipedia,
  Britannica, PBS Building Big, Structurae; float glass: Pilkington "Invention of float glass", "Plate process" and "The
  float process step by step", Wikipedia "Float glass", Vaclav Smil in IEEE Spectrum Mar 2022). Safe forms kept: "a
  concrete slab heavier than a hundred cars" (182,000 kg in HowStuffWorks' example), "eighty meters on its own" and
  "eighteen tons a lift" as a typical crane's figures, "after work it spins free... like a weathervane" (HSE: jibs free
  slew out of service); Akashi "built for way bigger quakes" (design M8.5, the 1995 quake M7.3), "almost as tall as the
  Eiffel Tower" (283 m against 300-330 m), "almost thirty-seven thousand wires" (36,830), "up to two meters a day",
  "wire to wrap the Earth seven times" (PBS: 7.5), no deaths of 1955 or 1995; float glass "about a fifth ... as sand"
  (Pilkington), "almost three times heavier" (tin about 7.0 g/cm3, glass about 2.5), "eleven hundred degrees" (the glass
  entering the bath), "seven years of trying" (1952-1959), "lines that run over ten years nonstop" (Smil: 11 to 15).
- Voices: Ballen v4 + Mansour v4. First takes (voice runs 229-231): crane EN 67.2 s (line 2 ended 9.6 s) / AR 69.5 s,
  Akashi EN 66.6 s (line 2 ended 10.3 s) / AR 66.6 s, float glass EN 68.4 s / AR 68.4 s (line 2 ended 10.1 s). Whisper
  small: Akashi "typhoons slam towers" heard "Typhoon Slam Tower is", "steel" heard "still" (again: say "metal"), "wire to
  wrap" heard "wired to wrap"; float glass "tin" heard "Tim" and "melted tin" heard "note to 10" (Ballen's "tin": the
  reveal now says "That metal"), the closer "float glass" heard "Float Blast" (now "[proudly] ... a float glass window
  yourself", heard right); crane "makes itself taller" heard "makes it so taller" and "that tall" heard "that's all"
  (line 1 [amused] -> [playful], line 2 "But tall things tip over!"). Remakes: runs 232-234 and 235 (only changed lines).
  Final: crane EN 66.2 s / AR 69.5 s, Akashi 66.4 / 66.6 s, float glass 66.0 / 67.4 s; hooks EN 4.3 / 5.0 / 4.7 s with the
  problem told by 8.6 / 9.2 / 9.4 s, AR 4.7 / 4.5 / 5.0 s by 9.3 / 9.6 / 9.1 s (only the known comma FAILs). Left as
  heard: "Hit follow 'cause" -> "It followed because", "Y'all" -> "Yo", "Old glass" -> "Oh, glass", number formats.
  check_ar_voice: no weak lines but Akashi's digit lines 7 and 12 (31% / 29%: Whisper writes the numbers as digits); the
  float glass closer 25% on the second pass (12% on the first, same audio).
- Lesson (English length): 176 / 173 / 173 spoken words came out 66-68 s at the x1.12 cap; for the v2 gate (video =
  voice + about 3 s, at most 70.5 s) keep Ballen scripts near 170 words and line 2 short (the problem by 9.5 s).
- Scenes (v2 look 2):
  - towercrane.py (site, base, balance, climb, storm, down, tag): crane(c, t, mast_y, slew, trolley, load, drop, lean,
    weights, gap, frame, piece, lit, a, x, base_y, s, strain, cab_glow) draws the crane in side view with lattice() for the
    mast, truss_h() arms, the apex and ties, three counterweight blocks that drop in, the slewing unit and cab, a trolley
    and hook, a climbing frame with rams and a loose mast piece; slew turns the arms through cos (side view of a swing);
    scale s is about the base, so mast_y for a small crane is base_y - (height / s). tower_block() a rising concrete
    building with formwork; the stat cards at STAT_Y 1010 (the crane's top stays clear); the closer crane at mast_y 610 so
    the arm sits under the cover badge; tags EN the lunch box left on a bench, AR a phone ringing in the cab and a loaf of
    bread ("وأمك تتصل: انزل جيب خبز!").
  - akashi.py (strait, tower, cable, heat, deck, tag): cable_y() a parabola between tower tops with straight backstays;
    bridge(c, t, night, lit, cables, deck, segs, apart, sway, heat, strain, day) with towers on round caissons, suspenders,
    a truss deck hung piece by piece (segs) and a necklace of lights at night; the hook: two bare towers in the sea, quake
    ripples, a tape 1,990 -> 1,991 (no "M" in Arabic); a tower with a window of twenty pendulums swinging against the sway;
    a cable cut through (hex-packed wires appearing from the rim in) with a person 1.6x its width for scale; a lens on the
    joint at the tower opening and closing; tag: a kid on tiptoe under the top shelf.
  - floatglass.py (window, old, bath, lehr, float, tag): bath_top() the float bath from above with the ribbon pouring from
    the furnace lip and spreading (ribbon_x), dross spots and a gas blanket with bubbles; window_scene() a window at
    sunset whose view bends when wavy; grinders and a sand pile; side_line() rollers, a lehr tunnel, a cold blast, cracks
    and stacked sheets; a cut through the bath and a scale (tin vs glass); tag: someone walks into a glass door (AR: a
    mall). Colours: the first sheet bloomed the hot ribbon and the tin to white; mid-tone tin (#B4BFCC / #8C99A8 /
    #5F6B7A), an orange-to-teal ribbon and a mid-tone wall fixed it.
  - Lessons: Arabic labels must not carry multi-digit numbers (Arabic-Indic "٣٧" drew as "٧٣"): write them as words;
    bump() takes (t, a, b); a stat line needs three anchor words for the three cards.
- Produce (one slug per run, dispatched 03:18Z / 03:23Z / 03:28Z; commits 82c8fe0 03:45Z float glass, dbf1346 03:50Z
  Akashi, 453d940 03:55Z crane): crane EN 69.33 s / AR 72.57 s, Akashi EN 69.5 s / AR 69.67 s, float glass EN 69.1 s / AR
  70.53 s; all -14.0 LUFS, peaks -2.0 to -2.2 dBFS, covers true (the lit crane at night beside the finished tower, the
  bridge lit at night, a window at sunset). QA sheets and covers looked at in both languages. Whisper small on the three
  English mixes: number formats, "Yo", "It followed because", crane "So it" -> "The solid" under the slab's thud, Akashi
  "lonely" -> "long" and "winds" -> "wins", float glass "Old glass" -> "Whole glass" (the voice alone and the captions
  are right). Anchors, sweeps and save checks clean in both languages.
- Posts (aab9da4 04:08Z, pushed after Pages run 1907 on b2c14f2 succeeded; Post episodes run 138, 04:09Z): 115's
  four IG/TikTok targets scheduled Mon Nov 30 PT (EN 13:30, AR Instagram 09:00, AR TikTok 12:30); the same run added
  113-114's waiting English posts and 114's Arabic TikTok. 116 and 117 (all eight IG/TikTok targets) wait for room in
  Buffer's 10-post queue: the next post run adds them (the midday run's push of Nov 29; if no post run happens by
  Monday morning PT, dispatch post.yml). Allowance after it: English 75, Arabic 7 (resets about Dec 10). A post run
  spends about 2 requests per account besides 1 a post (tonight Arabic 5 for 3 posts), so 116-117's four Arabic posts
  take about 6 of the 7: from Tuesday (118 on) Arabic posts cannot reach Buffer unless the owner upgrades its API.
- LINEUP: 115-117 taken; 124 Tokyo Skytree, 125 the car airbag, 126 the Dubai Fountain appended (nine entries ahead of
  117: 118-126).

## Nov 29 2026, 07:50 PT: STYLE v4 (owner): a normal voice, plain talking, simple Arabic, the pro look, new topics
Owner, Nov 29, three messages from his phone: "I wanna change the way it talks, make it normal that people like to
heard it. People getting annoyed from the way it sounds and talk." / "Since we no longer have the video free. You gonna
go back and make the old style you used to do, but make it from professional and high top level videos and talking.
change the topics to something people will like to watch it and learn" / "Some people said the Arabic explainer needs
an explanation too cuz it's not clear for a lot of people! Can you simplify the wording in Arabic". Asked what to fix,
he chose both: a calmer natural voice at normal speed AND plain conversational scripts.
THIS REPLACES the Nov 23 "funny Ballen" rules (audio tags, "Y'all", a joke in every line, Saudi slang) for EVERY build
made from now on, in both runs, and for the show's own lines. Builds already made are not redone. Seedance is over
(the free video ended Nov 28): every build is a v2 cartoon build.
1. VOICES (voices.yml, switched). English: Miles (ElevenLabs nqaA40rgmx8bErepAi0Y, warm natural American), eleven_v4,
   no tags. Arabic: Mansour stays (5HAezIQAaoSgJypcI0NP), eleven_v4, no tags. Normal speed: the voice job no longer
   squeezes a build into 66 s (voices.yml max: 75 English, 77 Arabic; scripts/produce.py GATE now takes an English video of 61-78.5 s, Arabic stays 60.5-80 s). Aim for 61-70 s of English voice (Miles reads about 2.9 words a second) and 64-75 s of Arabic (Mansour reads simple Arabic at about 1.75); if a voice runs over, cut words and
   re-voice those lines, never speed it up.
2. NO AUDIO TAGS, NO ACT. Not one "[...]" in any line. No "Y'all", "'cause", "gonna", no "..." for effect, at most two
   exclamation marks in a script. The narrator is a calm friend who knows the subject and explains it clearly.
3. THE SCRIPT keeps its 14 lines and labels (hook, break1, fix1 ... fix4, cta, reveal, stat, closer, tag), so scenes,
   tools and the show keep working; the wording changes:
   - hook: one surprising TRUE sentence about the thing, said plainly, that does not give the answer (18 words at most).
   - break1: the first problem in plain words, ending with the ONE question the video answers.
   - every "break" line says what goes wrong AND why; every "fix" line says what people did AND why it works
     ("because", "so"). A line may be two or three short sentences. Someone who has never heard of the subject must be
     able to follow with eyes closed. If a line needs one more fact to make sense, give it that fact and drop a weaker one.
   - every technical word is explained the first time with an everyday comparison ("melted tin, a soft metal",
     "it floats like oil on water"). Five numbers at most in a script, each compared with something a child knows.
   - cta: "Follow along, because next we are building X." reveal: answers break1's question in its first sentence.
     stat: one or two numbers that prove it. closer: "And congrats, you just built X yourself." (the only "congrats").
   - tag: ONE light, dry closing line (he wants humour at the end of every video), said calmly, no laughing.
   - English: 180-205 words, reading grade 5 or lower, no sentence over 22 words.
   Model: series/sample_v4_lines.txt (build 117 retold; compare it with series/floatglass_lines.txt).
4. [REPLACED Nov 30: the owner does not want fusha. Read "Nov 30 2026, 02:10 PT: ARABIC" further down instead of this rule.]
   ARABIC = SIMPLE ARABIC EVERYONE UNDERSTANDS. This replaces the Saudi-dialect script rule of Nov 22 (LINEUP.md). The
   file is still <kit>_lines_ar_sa.txt and voices.yml still says dialect: saudi, only because the tools use those names.
   - Easy Modern Standard words that a Moroccan, an Egyptian, a Palestinian and a Saudi child all understand at first
     listen, in a warm spoken rhythm. Not heavy fusha, not any local dialect.
   - Never: وش، ليش، كذا، الحين، يبي، لين، شوي، اللي، عشان، هالـ، يا جماعة, nor Egyptian or Levantine words. Use: ماذا، لماذا،
     هكذا، الآن، يريد، حتى، قليلًا، الذي، لأن، جدًا.
   - Short full sentences (14 words at most), one idea each. Say the reason: "لأن ..." / "لذلك ..." three times or more.
   - Explain every hard word in three to five words the first time ("القصدير، وهو معدن يذوب بسهولة"). Prefer "مهندس
     إنجليزي" to a foreign name; one name at most.
   - Not a line-by-line translation: the same facts in the same 14 lines, told the way a patient teacher would.
   - cta: "تابعنا، ففي المرة القادمة نبني ...". closer: "ومبروك، لقد صنعتَ ... بنفسك." Diacritics only where the voice could
     misread a word. 110-130 words (measured Nov 29: 139 words took 80 s, so 130 words is about 75 s of voice). tools/check_ar_voice.py as before.
   Model: series/sample_v4_lines_ar_sa.txt.
5. THE CHECK: from the kit folder, `python3 -I tools/check_plain.py <kit>` after writing both scripts. It must print no
   FAIL before the voice job. check_hook.py still runs; a FAIL that only says line 1 lacks the "congrats" frame is
   expected now (line 1 no longer carries it): note it, do not rewrite for it.
6. THE LOOK ("professional, top level"): every new scene class sets LOOK = 3 (the film-grade finish, v2.Post3; name
   each set's light as episodes/taipei2.py does). And the picture must explain as clearly as the words:
   - the thing is recognisable in the first frame: draw its real shape and proportions, not a symbol of it;
   - one idea on screen at a time; every part the narrator names gets a callout the moment it is named; arrows show
     what moves (air, heat, force, water);
   - cause and effect: the failure happens on screen, then the fix visibly stops it;
   - something changes every 2-4 s (a camera move, a new part, a callout); the camera never rests for 3 s;
   - fill the frame: the subject is large, and no flat empty area bigger than a sixth of the picture above the captions.
   Read the stills sheet as a stranger with the sound off: a frame that does not say what is happening gets redrawn.
7. TOPICS (LINEUP.md rewritten from 119 on): things a normal person uses, rides or watches every week and has wondered
   about (planes, cars, phones, football, food, money, the home), and famous places only when there is a gripping true
   story. One clear lesson a viewer can retell in a sentence. No niche industrial process, no little-known building.
   The cover title is the question a viewer would ask ("Why are airplane windows round?").
8. What the owner has heard: an English sample (Miles) and an Arabic sample (Mansour, simple Arabic) in the main chat,
   Nov 29. If he changes a voice, voices.yml changes and these notes get a line.
9. WHERE THIS OVERRIDES THE RUN PROMPTS (written Nov 22; they still describe Easton and dialect scripts): the VOICES
   paragraph's "Use the dialect's own words and humour, never formal Arabic" and its dialect frames (now the Arabic
   rule of Nov 30: the white Saudi dialect with easy words; "never formal Arabic" holds again, the humour stays out); step
   3's word counts and "a joke from that dialect's everyday life" (now rules 3 and 4: the tag is one light line);
   step 4's "English voice over about 67 s or Arabic over about 76 s" (now 70 s and 75 s); step 6's length check (the
   gate is English 61-78.5 s now). "look: 2" stays in episodes.yml: the look-3 finish is switched on by LOOK = 3 in the
   scene class. The show's own narration lines follow rules 2-4 too (kit/show/README.md has the note). Everything else
   in the prompts stands.

## Nov 29 2026, 09:10 PT: the YouTube desk caught up (main chat): 64 uploads, shows 6-8 included
- Why it was behind: the main chat's upload rounds stopped on Nov 25 (its disk was full, the rounds were not re-armed).
  Owner, Nov 29: "post all the videos you created and we gonna start the new style with the new videos".
- Uploaded and scheduled in Studio today (youtube/ledger.json has every id): builds 112-117 at their own slots on
  Nov 30; builds 93-111 in both languages and 78-79 in English as extra slots on Nov 30 - Dec 3 (English 07:15, 09:45,
  14:45, 17:15, 19:45, 21:00 PT; Arabic 01:30, 04:30, 07:30, 13:30, 16:30, 18:00 PT, six a day, oldest first); show 8
  today (Arabic full 11:30, short 13:00; English full 12:30, short 14:15 PT); show 6 on Nov 30 and show 7 on Dec 1
  (English full 15:15, short 22:15; Arabic full 20:00, short 22:00 PT). Retired videos came from git history and the
  old shows from earlier commits of the `show` branch (GitHub's activity API lists them).
- TikTok + Instagram: the ENGLISH shorts of shows 6-8 were released (posts/sm06-08.yml: sm08 today 13:30 PT, sm06
  Nov 30 21:15 PT, sm07 Dec 1 21:15 PT). Their ARABIC shorts stay on hold: the Arabic Buffer allowance is 1 request
  until about Dec 10. English allowance after the run: 64. The owner has been told both run out.
- The rounds are re-armed (16:45 and 21:30 PT) and use the slim worktree /home/claude/bi and youtube/desk_fast.js
  (a queue that runs in the page; it clicks the calendar for another day's date).
- 09:20 PT: the Arabic uploads of shows 6 and 7 (four files) had to be made again: their files were still sending when
  the chat switched channel, and Studio marked them "Upload interrupted". The new ones are scheduled as above and the
  ledger has their ids; the four interrupted stubs are still in Kef Tenbeni's Studio lists until the owner says to
  delete them. youtube/desk_fast.js now waits for the file before it schedules.

## Nov 29 2026, 10:05 PT: Buffer's monthly budget (main chat; the owner asked "We have limits with buffer in a month?")
- THE LIMIT: Buffer's free plan gives each account 3,000 API requests per 30 days (1,000 per connected channel, three
  channels; Buffer's help center, read Nov 29). It counts every call our scripts make, not posts. Both windows reset
  about Dec 10 (state/buffer-quota.json). Today: Arabic 1 left, English 64.
- WHERE IT WENT: reads, not posts. The status cron ran every 6 hours (about 13 requests an account each time, about
  1,560 a month), each run's step 0 read status again (13), plus metrics and the listings before Nov 27.
  Posting itself needs about 20 a day (about 600 a month).
- THE RULE FROM NOW ON (it keeps six builds a day and the show inside the free 3,000):
  1. status.yml's cron is once a day (09:17 UTC). Do not put it back.
  2. Only the EVENING run dispatches tools.yml cmd=status and cmd=metrics in its step 0. The MIDDAY run and the SHOW
     run skip their step-0 status dispatch and go by the state files as the last read left them (a post that failed
     waits for the evening run's requeue). This overrides step 0 of those two prompts.
  3. One push for all of a run's post files (each push starts one posting run: about 2 requests an account plus 1 a
     post). No extra post.yml dispatches except to add posts that wait for room in the 10-post queue.
  4. Read state/buffer-quota.json before anything that talks to Buffer: under 60 left on an account, only posts.
- Until Dec 10 the owner can lift the limit with Buffer's paid plan or its 14-day trial (his call; he was told Nov 29).
- 11:12 PT (main chat): show 8's English TikTok + Instagram short moved from 13:30 to 15:00 PT and is scheduled (it had
  waited for room in the 10-post queue). Builds 116-117 English still wait for room: a later posting run adds them.
  Buffer allowance after that run: English 60, Arabic 0.

## Nov 29 2026 (midday run, 11:23 PT): 118 the King Fahd Causeway, 119 the round airplane window, 120 the car airbag (the first STYLE v4 builds; post Tue Dec 1 PT)
- TODAY Sun Nov 29 PT, TOMORROW Mon Nov 30 PT, but Monday already carries six builds (112-117), so 118-120 take Tuesday's
  first three slots, as the evening run of Nov 28 set out: EN 06:00 / 08:30 / 11:00 PT = 14:00Z / 16:30Z / 19:00Z Dec 1;
  AR Instagram 00:00 / 03:00 / 06:00 PT = 08:00Z / 11:00Z / 14:00Z; AR TikTok 00:30 / 03:30 / 06:30 PT = 08:30Z / 11:30Z /
  14:30Z (6 h after 117's 18:30 PT Mon). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the
  push. YouTube: verified, so all three hold it with `studio: 1`.
  NEXT FREE SLOTS (the evening run of Nov 29, builds 121-123; 120's line 10 promises the World Cup's offside robot, 121):
  Tue Dec 1 PT EN 13:30 / 16:00 / 18:30, AR Instagram 09:00 / 12:00 / 15:00, AR TikTok 12:30 / 15:30 / 18:30 PT.
- ARABIC INSTAGRAM + TIKTOK ON HOLD (new for builds; the main chat holds the show's Arabic shorts the same way): Buffer's
  Arabic allowance is 0 until about Dec 10 (state/buffer-quota.json). post.py skips an account whose allowance is used
  up and leaves its targets waiting, unheld; the first post run after the reset would then send every waiting Arabic
  post at once (past times go out 2 minutes from now, 10 per channel): a burst of Arabic TikToks invites "potential
  spam". So 118-120 carry `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]` with their Tuesday times written
  in. RELEASE when the Arabic account has requests again (the owner upgrades Buffer, or the reset): take ar.instagram
  and ar.tiktok off hold and give each a time ahead in the usual grid (Arabic TikToks 3 h apart). The evening run
  should hold its Arabic Instagram + TikTok targets the same way. The Arabic videos are still made: the main chat
  uploads them to YouTube in Studio.
- Step 0: no status dispatch (rule of Nov 29 10:05). A tools.yml status dispatched by habit at 19:26Z was cancelled
  during its checkout, before any Buffer request. By the state files: Saturday's posts out except 102's refused Arabic
  TikTok; Sunday's 106-111 English scheduled (106-108 due already, not re-read since 07:34Z); Arabic not re-read since
  Nov 28. Nothing requeued. yt_desk check: nothing overdue (plan: nothing to upload now).
- Pages: retired ep100-ep102 (TikTok + Instagram sent or a refused Arabic TikTok; Studio uploads in the ledger): media/
  1.1 GB -> 950 MB, about 1.0 GB with 118-120 (36 MB in all: the v4 cartoons compress well). Next: 103-105 once their
  Arabic posts are known to be out (not re-read: Arabic reads are off until the reset), then 106-111.
- ElevenLabs Pro 238,076 of 613,234 (39%) before the voices; Miles + Mansour, both eleven_v4, no tags.
- STYLE v4 in practice (these are the first builds written to it):
  - Scripts: EN 201 / 191 / 200 words, AR 127 / 126 / 129 words, check_plain OK. The first drafts ran 224-260 EN and
    151-158 AR words: write short from the start (14 lines of 12-16 words).
  - Voices (voice runs 239-241, airwindow remade in run 242 for its changed lines only): causeway EN 68.9 s / AR 73.7 s,
    airwindow EN 73.3 -> 70.4 s / AR 77.0 -> 75.8 s (EN lines 5, 6, 11, 12 and AR 9, 11 shortened; the restated question
    at the start of line 11 cut in both), airbag EN 67.1 s / AR 70.1 s. Miles reads about 2.9 words a second with the
    pauses (201 words = 68.9 s), Mansour about 1.7 (127 words = 73.7 s). Whisper small on the English voices: number
    formats, "seafloor", "Newland", "King Fahd Qasway" (the voice alone; the mix is heard right); check_ar_voice: no
    weak lines but causeway's digit line 12 (30%, numbers written as digits).
  - Hooks (check_hook with the voices, all pass): EN 4.0 / 4.3 / 3.0 s, problem told by 8.0 / 7.5 / 5.8 s; AR 4.7 / 4.3 /
    4.8 s by 8.4 / 6.8 / 7.6 s. Line 1 has no "congrats" now, and check_hook raised no FAIL for it.
  - bik/cover.py: the Arabic regex now also reads the v4 closer "ومبروك، لقد صنعتَ ... بنفسك." (small line
    "مبروك، لقد صنعتَ", the name from the closer); without it the Arabic covers fell back to TITLE.
  - config.yml: the Arabic cta is simple Arabic ("البناء القادم: {next} تابعنا حتى لا يفوتك." and "اشترك حتى لا يفوتك")
    instead of the Egyptian "عشان ما يفوتكش".
  - Rule 7's "cover title is the question": used as the post TITLE ("Why Are Airplane Windows Round?", "How Does an
    Airbag Fill Faster Than a Blink?", "King Fahd Causeway: How Do You Drive to an Island Country?"). The cover picture
    keeps "Congrats, you just built" + the name, as the run prompts' COVERS paragraph still asks (rule 9 lists what v4
    overrides, and covers are not on it). If the owner wants the question on the cover itself, bik/cover.py needs a
    question mode.
- Research: WebSearch (titles only, no agents) plus higgsfield/ideas.md (causeway: Wikipedia, Road Traffic Technology,
  Structurae, Saudipedia, Creamer Media, ACI SP-109 1988; airbag: Scientific American, Clemson CVEL, USC Illumin,
  ChemMatters 2018; NHTSA's 50,457 lives 1987-2017) and the Comet story (FAA lessons learned, Smithsonian, Engineers
  Ireland titles; the tank test: 3,057 cycles, the crack from a window opening's corner; Comet 4 with rounded windows
  flew the first transatlantic jet service on 4 Oct 1958). Safe forms kept: "the sea there is mostly shallow" (the
  embankments are in the shallower water), "a wall of sand would block its flow" (no page says it was the design
  reason: said as plain physics), "tested it in the sea for years" (ACI: specimens in submerged, tidal and air zones),
  "nearly square windows", "the crack began at a window's sharp corner", "about three thousand flights, real and
  pretend", "like hitting a wall at bike speed" (USC: 10-15 mph), "mostly nitrogen", "a quarter of a blink" (50 of
  about 200 ms).
- Scenes (LOOK = 3, each set names its light: self.post.light / rays / dust):
  - causeway.py (sea, map, build, deep, salt, tag): the sea set projects the world through a simple camera (Cam: X
    across, Z along the road, Y up, in km; p() and k()); SEGS lays the 25 km out with real proportions (7 land strips
    incl. the border island No. 4, 5 bridges, Umm an Nasan); band() draws strips along the road, blob() islands; the
    island gets parking lots, customs halls and canopies, two towers exaggerated about 4x with shadows; ISLAND_CAM
    (0.4, 10.25, 1.1) for the hook, the camera pulls back to WIDE_CAM on "sea"; break1 from the Saudi shore with no road;
    LONG_CAM (0.35, 9.35, 1.0) along the long bridge to the island for the closer and the cover. The map set (reveal,
    stat) is a top-down diagram on a Bezier (map_pt) where the land strips, then the bridges, then the island light up.
    build: a cut across an embankment (a dredger's sand arc, waves eroding the side, two rows of boulders); deep: from
    above, a sand wall stops the current arrows and the bridge lets them through; salt: a cut leg with rebar rusting
    and cracks, then dense concrete the salt bounces off and test blocks on a rope; tag: the four-year bar and a holiday
    queue on the bridge.
  - airwindow.py (sky, window, cabin, tank, burst, flow, tag): jet() a 1950s airliner (square or oval windows, split,
    crack, swell, wings optional); soft_cloud() for a sea of clouds (v2.cloud drew dark puffs at this size);
    window_frame() an airliner window from inside (the cover); the cabin cut with air molecules and a paper clip that
    snaps; the tank with the wings out through its walls on jacks and a flight counter to 3,057; burst: a tube of
    squeezed air explodes, under water it only leaks; flow: streamlines bunch red at a square window's corners and
    spread around a round one; tag: a window seat beside a blank panel.
  - airbag.py (lab, chip, road, inflate, bounce, timeline, tag): car_interior(), dummy() (target marks), bag() (seam,
    vents, soft/hard), eye() (a blink in slow motion beside a 0.030 s timer); chip: a MEMS weight on springs; road: a
    pothole and a meter with the firing line; inflate: a pump and a clock, then a pellet and N2 pairs; timeline: the
    blink bar against the airbag bar, split in quarters.
  - Lessons: sfx has no boom (it is v2set's, imported by v2_base as `boom`); Poppins has no ◯ ✓ → ✈ ★ for stat cards
    (digits, + % ° × ½ • — only); a low perspective camera flattens an island into a plate (lift it to about 1 km for the
    hook and the cover); verify_vo.py loads base.en file names, so for Whisper small point WHISPER_DIR at a folder of
    links (base.en-encoder/decoder.int8.onnx -> small-*.int8.onnx, base.en-tokens.txt -> small-tokens.txt).
- Checks: anchors all found, sweeps clean, save/restore balanced, covers inside the grid crop, in both languages.
  Produce (one slug per run, dispatched 20:25Z; commits da27926 20:44Z causeway, b3781ba 20:47Z airbag, ea985e4 20:49Z
  airwindow): causeway EN 71.97 s / AR 76.83 s, airwindow EN 73.47 s / AR 78.93 s, airbag EN 70.2 s / AR 73.2 s; all
  -14.0 LUFS, peaks -1.7 to -2.0 dBFS, covers true; 13.5 / 13.8, 12.1 / 12.3, 10.0 / 9.9 MB. QA sheets and covers looked
  at in both languages. Whisper small on the three English mixes: number formats only (CI's base.en heard "rusts" ->
  "rests", "King Fahd" -> "Kingfaihaed", "fills" -> "shows" under the airbag's boom: small hears all three right).
- LINEUP: 118-120 taken; fourteen entries ahead (121-134), nothing appended.
- Posts (e7513a4, pushed 20:54Z after Pages run 2036 on ea985e4 succeeded; Post episodes run 141, 20:56Z): the six
  English Instagram + TikTok targets of 118-120 WAIT for room in Buffer's 10-post queue (English is 10 of 10 with
  Sunday evening's 109-111 + sm08 and Monday's 112-115; 116-117's English still wait too). The evening run's push adds
  them in due-time order (116, 117 first) once Sunday's posts are out; the runs of Nov 30 add the rest (118 is due
  06:00 PT Tue). If none of 118-120 is on Buffer by Tue 00:00 PT, dispatch post.yml once. Arabic: the account is
  blocked (allowance 0) and the targets are held anyway; YouTube held for Studio. state/ep118-120.json: no targets yet.
  English allowance 60 -> 58 (this push cost 2); at about 15-20 a day it runs out around Dec 2 (reset about Dec 10).

## Nov 29 2026 (show run, 13:17 PT): Survival Mode 9 "You vs a Bad Day" (sm09) for Mon Nov 30; the show's first STYLE v4 lines
- TODAY Sun Nov 29 PT, TOMORROW Mon Nov 30 PT. Run 13:20-14:35 PT; hand-off done 14:22 PT.
- Step 0. No `tools.yml cmd=status` dispatch (the rule of Nov 29 10:05: the show run goes by the state files). By the
  state files: sm08's English Instagram + TikTok are scheduled for 23:00Z (15:00 PT today), its Arabic ones held;
  nothing failed, nothing requeued. `yt_desk.py check`: nothing overdue; the ledger has all sixteen videos of sm05 to
  sm08. list_triggers: the main chat's afternoon round is set for 00:45Z Nov 30 (16:45 PT today), its evening round for
  05:30Z (21:30 PT). ONE THING LEFT FROM LAST WEEK, not touched: posts/sm05.yml still holds all six targets and
  state/sm05.json is empty, so sm05's TikTok + Instagram shorts never went out (the Nov 29 catch-up released the English
  shorts of sm06 to sm08 only). The main chat decides; its `at:` times are long past.
- Pick: handwarmer (96), noodles (99), bubblewrap (103), pinlock (111): four small everyday things, the owner's topic
  rule of Nov 29, and the hand warmer is the best of the recent builds in state/metrics.json (394 TikTok / 380 Instagram
  views; the others about 150). Idea: ONE BAD DAY BY THE CLOCK. The worlds are times, not places: 6 AM, lunch time,
  5 PM, midnight (Arabic السادسة صباحًا / وقت الغداء / الخامسة مساءً / منتصف الليل); bosses the cold, the hunger, the drop,
  the wrong key (البرد / الجوع / السقوط / المفتاح الخطأ). "No fire. No kitchen. No guard." (hand warmer / noodles /
  lock); joke row "TIMES YOU COMPLAINED 0" ("كم مرة اشتكيت؟"); line 8 "you did not complain once. Nobody at home will
  believe it ... All it took was a salty liquid, tiny holes, trapped air and five little pins." Left out: 112-117 (they
  post Monday), 118-120 (Tuesday), hagiasophia (show rule).
- Stock after sm09 (stock.py, 19 without hagiasophia): free now taipei, petronas, sprinkler, gcans, brooklyn,
  riyadhmetro, chairlift, resurfacer, eastgate, bahrainwtc; free for the run of Nov 30 also harbourbridge,
  formularossa, sodacan, towercrane, akashi, floatglass; for the run of Dec 1 also causeway, airwindow, airbag (v4) and
  whatever the evening run of Nov 29 posts on Dec 1. Ideas: the city (riyadhmetro, brooklyn, gcans, sprinkler),
  crossings (brooklyn, harbourbridge, akashi + riyadhmetro or chairlift), the wind (taipei, petronas, eastgate,
  bahrainwtc), the factory (sodacan, floatglass, towercrane + one). THE FIRST v4-ONLY EPISODE (one calm voice all
  through) needs four of 118 on: possible for Wed Dec 2. `load_ep` and `chapter_cuts` already read causeway, airwindow
  and airbag in both languages (tried; nothing rendered from them yet).
- STYLE v4 in the show (kit/show/README.md has the how-to at its top):
  - Lines: 8 per language, no tags, full plain sentences, EN 785 characters / 155 words, AR 655 / 112 words in simple
    Arabic (no dialect word; check_plain's word lists and sentence limits applied by hand, since the tool wants 14 lines).
  - Voices: voices.yml as it stands, NO `model` input: Miles eleven_v4 54.9 s (2.8 words a second), Mansour eleven_v4
    65.6 s (1.7). scripts/make_voices.py: `show_tempo` would have sped the show's lines up to the builds' mean (about
    x1.11); under v4 (voices.yml carries min/max) the show's lines and its closing lines now get tempo 1.0. So inside
    this episode Miles and the calm Mansour introduce levels that still play Ballen / the tagged Mansour at x1.1.
  - NEW CLOSING LINES, kit `survivalpromov4` (both languages; `promo: survivalpromov4` in both blocks): the same three
    English lines read by Miles (10.2 s), and in simple Arabic "ينتظرك ثلاثة زعماء آخرون. / شاهد المراحل الأربع كلها على
    قناتنا في يوتيوب، كيف تنبني. / العالم القادم قريب. اشترك، وإلا سيفوز الزعيم." by Mansour (13.0 s). The pill and the
    results card say "وإلا سيفوز الزعيم" and "العالم القادم قريب" (`or_boss`, `next`). Recorded once; reuse them.
  - Voice runs 243-246 (three minutes each). Whisper small: English, number formats only ("Level 1, 6 in the
    morning", "lunchtime"). Arabic take 1: no weak lines, but line 6 "قوية" was heard "أوية" (also on the line's own
    take: a glottal stop for the qaf) and the closing line "ما زال أمامك" was heard "مزان أمامك" twice. Both reworded
    ("وسقطة واحدة تكسرها"; "ينتظرك ثلاثة زعماء آخرون") and remade with `langs=ar force=true`: 0-6% a line, the closing
    lines 0-1%. This episode cost 1,827 characters (EN 785, AR 655 + 87 for the retake, closing lines 148 + 127 + 25);
    the account read 240,959 before and 252,134 after (41.1%), the rest of that hour was other projects.
- New in the layer: icons `pot` (a pot on a burner: "No kitchen"), `shield` ("No guard") and `storm` (a cloud with a
  bolt: the ribbon of "You vs a Bad Day"). build_show.py is unchanged.
- Shots (the same times fit both languages): handwarmer 0.7 (the finger clicking the disc in the blue liquid),
  noodles 58.6 (the steaming cup with the fork: the hook is a bare block), bubblewrap 0.6 (the wall of bubbles),
  pinlock 43.0 (the whole front door). LESSON: these builds draw in the upper two thirds of the frame, so a subject in
  the middle (the pouch in its mittens, the lens with the pins) hides behind the thumbnail's title and under the red
  stamp of the cold-open flash; take a moment where the subject is high or fills the frame. Stamps of two short words
  ("TOO COLD", not "FROZEN FINGERS": a long one shrinks to nothing in its thumbnail column).
- Arabic cards: the ح in the middle of "المفتاح الخطأ" came down into a long sub, so the sub is "آلاف المفاتيح"; "الجوع"
  sits over "بلا مطبخ". Arabic chips say "1000+" where the English say "1000s".
- Cuts (all -14.0 LUFS): English full 4:48.2 (true peak -2.3 dBFS, 77.5 MB at crf 24: crf 22 gave 97.0 MB, over the
  95 MB line; chapters 0:00 0:13 1:17 2:19 3:22 4:26), short 1:27.8 (-2.1, 37.2 MB); Arabic full 5:01.7 (-2.0, 77.2 MB
  at crf 24; chapters 0:00 0:15 1:22 2:26 3:29 4:35), short 1:35.3 (-2.1, 38.5 MB). The normal-speed lines make each
  cut 5 to 10 s longer than sm08's. Looked at: the four stills sheets, 236 frames pulled from the four final files
  (words, Arabic right to left, the right boss on each level), the cards drawn alone before the voices came. Whisper on
  the four FINAL files, line by line at the plan's times: every new line is heard in its place (English worst 6%,
  number formats; Arabic worst 5%). Render 13:50-14:18 PT for the four cuts, the two languages side by side.
- Hand-off: media/sm09-en.mp4 + media/sm09-ar.mp4, posts/sm09.yml with ALL six targets on hold and
  kit/show/youtube/sm09.yml on main (7326ded, [skip ci] like sm08: no posting run, no Buffer request; English
  allowance still 58, Arabic 0). handoff.py put the two full cuts, the two thumbnails and sheet.json on `show` (it
  replaced sm08, whose four videos are in the ledger); every raw link answers 200 with the right size, and
  `yt_desk.py plan` lists the four videos first. For Mon Nov 30 PT: Arabic full 09:00, English full 10:00, Arabic
  Short 10:30, English Short 12:15 (YouTube, the main chat); TikTok + Instagram English 12:15 (20:15Z) after
  `yt_desk.py release sm09`; the Arabic TikTok + Instagram short (10:30 PT, 18:30Z) has to stay held until Buffer's
  Arabic allowance is back, like those of sm06 to sm08. Monday also carries sm06 on YouTube (15:15 / 20:00 / 22:00 /
  22:15 PT): two shows on each channel that day, at different hours.
- media/ is at 1.1 GB again with sm09 (the show's shorts sm01 to sm09 are about 615 MB of it). sm01's and sm02's
  TikTok + Instagram posts are all sent (state/sm01-survival.json, state/sm02.json) and their YouTube Shorts are long
  up, so a build run may retire those three files (86 MB) under the show rule in LINEUP.md; not done here.
- The session's clone again sat on an old `main` with HEAD detached at the tip; a plain `git fetch origin` hung for two
  minutes, `git fetch origin main` took seconds. handwarmer's and noodles' retired videos needed the README's
  `--filter=blob:none --deepen=400` (d791c1c^, 41fc83f^). Whisper's 639 MB came down in about two minutes.
- claude/build-it-4-minute-show.md: episode 9 in the table, and episodes 5 to 8 brought up to what the ledger and the
  main chat's notes of Nov 29 say. Message, push notification, the two short cuts and the two thumbnails went to the
  owner at about 14:35 PT.

## Nov 29 2026, 17:35 PT: main chat, after the afternoon YouTube round (Buffer: where it stands, what was tried)
- YOUTUBE: show 9 (sm09) is uploaded and scheduled on both channels for Mon Nov 30 (youtube/ledger.json). Its English
  TikTok + Instagram short is scheduled (12:15 PT Mon); its Arabic short stays on hold like sm06-sm08. Builds 116-117
  English found room in the queue and are scheduled. STYLE v4 check of 118-120: no FAIL, LOOK = 3.
- ALLOWANCE NOW: English 50, Arabic 0 (both reset Dec 10). Every posting run costs 2 requests an account even with
  nothing to post, plus 1 a post, so at full volume English lasts about two more days of posts. One push per run.
- THE LIMIT, CHECKED AGAIN (Buffer's help center, "Troubleshooting Buffer's API"): 30 days = 1,000 a channel on Free
  (3,000 at most), 3,000 a channel on Essentials (30,000 at most). The plan decides it, so the free 14-day trial of
  Essentials should lift it (not yet seen in our own numbers).
- ONLY THE OWNER CAN START IT (asked Nov 29, twice; no answer yet). Tried from his Chrome, read-only: Buffer's site and
  Instagram are signed in as another brand of his (the scary Arabic one), TikTok is signed out, and the Higgsfield
  connector has no TikTok account. So there is no browser route for Build-It's Instagram or TikTok: do not open those
  sites to try, and never sign in.
- UNTIL HE ANSWERS nothing changes for the runs: Arabic Instagram + TikTok stay on hold with their times written in;
  English posts as usual while requests last. A run that sees Arabic above 0 in state/buffer-quota.json (the trial
  started) releases the held Arabic targets as the midday note of Nov 29 says (fresh times, TikToks 3 h apart) and
  says so in its message.

## Nov 29 2026 (evening run, 18:37 PT): 121 the World Cup's offside robot, 122 noise-cancelling headphones, 123 popcorn (STYLE v4; post Tue Dec 1 PT afternoon)
- TODAY Sun Nov 29 PT, TOMORROW Mon Nov 30 PT, but Monday already carries six builds (112-117) and Tuesday's first three
  slots hold 118-120, so 121-123 take Tuesday's last three, as the midday note set out: EN 13:30 / 16:00 / 18:30 PT
  (21:30Z Dec 1 / 00:00Z / 02:30Z Dec 2), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 1), AR
  TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z Dec 1 / 02:30Z Dec 2: 6 h after 120's, 2 h after the show's 10:30 PT,
  then 3 h apart). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push.
  NEXT FREE SLOTS (the runs of Nov 30, builds 124-129; 123's line 10 promises 124, the airplane's black box that is
  orange): Wed Dec 2 PT, midday run EN 06:00 / 08:30 / 11:00, AR Instagram 00:00 / 03:00 / 06:00, AR TikTok 00:30 / 03:30 /
  06:30 PT (6 h after 123's 18:30 PT); evening run EN 13:30 / 16:00 / 18:30, AR Instagram 09:00 / 12:00 / 15:00, AR TikTok
  12:30 / 15:30 / 18:30 PT.
- Step 0: NO Buffer reads. English had 50 of its 30-day requests left, Arabic 0 (state/buffer-quota.json, reset about
  Dec 10), and the rule of Nov 29 10:05 says an account under 60 gets posts only, so the evening run's status + metrics
  were skipped too. A tools.yml status dispatched by habit at 02:49Z was cancelled during its checkout (run 152), before
  any Buffer request: read buffer-quota.json BEFORE the first dispatch. By the state files: Sunday's 106-111 were in
  Buffer's queue at all twelve slots per language and sm08's English short at 15:00 PT; not re-read, nothing requeued.
  `yt_desk.py check`: nothing overdue (the plan lists only 118-120 for the main chat, public Dec 1).
- Pages: retired 103-105 (all Studio uploads in the ledger, posts due more than a day ago; the Arabic account cannot
  requeue before Dec 10 anyway): media/ 1.1 GB -> 990 MB. sm* untouched (the run prompt forbids it). Next: 106-108,
  then 109-111 (all in the ledger).
- LINEUP: 121-123 taken (pushed first); eleven entries ahead (124-134), nothing appended.
- STYLE v4 in practice, second run:
  - Miles read slower than the midday run measured: 203 / 204 / 200 words came out 71.1 / 73.3 / 72.3 s (2.8 words a
    second with the pauses). After cuts: EN 188 / 189 / 195 words = 66.4 / 67.3 / 70.6 s; AR 128 / 121 / 129 words =
    71.5 / 72.4 / 73.5 s. Write the English at about 185-190 words from the start.
  - check_hook with the real voices: line 2 must END by 9.5 s (EN) / 10.0 s (AR), the hook at most 5.0 / 5.5 s. With
    Miles that means line 1 at most about 13 words and line 2 about 13; Arabic line 2 about 6-8 words. offside went
    from 13.3 s to 8.8 s (EN) and 11.0 to 9.3 s (AR), headphones from 10.8 to 8.7 s (EN) and 10.5 to 8.7 s (AR).
  - Whisper small on the English voices: "Qatar" was heard "Kapar" (line 12; reworded to "the 2021 Arab Cup"), "past
    the line" heard "pass the line" (reworded "and a teammate was offside"); the rest spelling ("canceling") and
    digits. Arabic: no weak lines (worst 14%, digits).
  - tools/check_keys.py is broken (it calls `self.cap.find`; the finder is `self._finder` now): use v2_check's
    "anchors: all found" with the real voices instead.
- Scenes (LOOK = 3, each set names its light):
  - offside.py (pitch, roof, body, frames, brush, line, tag): `runner()` a side-view footballer built from joint angles
    (returns the joints in screen space, "front" = the body part nearest the goal with arms left out, "top"); skel=1
    draws the tracking dots and bones, ghost=1 the see-through replay look, fold=(thigh, bend) a swing leg (knee forward,
    foot folded back: the only pose where "a knee ahead while the feet are behind" reads); `stadium()` side view with
    three crowd tiers and roof cameras; `goal()`, `offside_line()`, `heartbeat()` (the ball sensor's trace with a spike),
    `camera_box()` (eyes=1 for the tag's innocent 'robot'), `ball()` (xray=1 shows the chip on its suspension).
    `zoom_in()` / `zp()`: draw the side view zoomed 1.3 around a world x and map joints back to the screen for labels
    (at zoom 1 the players were only 300 px tall). The hook story (a cross brushes A's head, B scores, NO GOAL, the ball's
    heartbeat) is one function, `story()`, reused frozen at the brush for the 3D replay in the reveal.
  - headphones.py (cabin, cup, timing, cushion, sum, tag): `wave_path()/draw_wave()`, `headphones_on()` a head from the
    side with over-ear cups, `cabin()` airliner wall with two windows and an engine, `cup_cut()` the ear cup cut open
    (microphone outside, chip, speaker cone, cushion, ear); the timing graph draws the hum, the flipped copy and their sum
    (2·A·|sin(lag/2)|) so a late copy visibly grows the noise and a long wave forgives it; row labels say which is which.
  - popcorn.py (pan, kernel, fire, burst, tag): `kernel()` (cut, water, steam, crack, char, swell, thick), `popped()`,
    `rings()` (sound rings from the steam, not the hull), `steam_puff()`, `dial()` a pressure gauge, `pan()`.
  - Lessons: near-white foam (popcorn, starch) and light cabin walls bloom under look 3: keep foam at cream tones (about
    #FBEFD2 at most) and backgrounds mid-dark; two dark flakes on a round white piece read as a pair of eyes: put flakes
    on the rim; a big still subject wants a dark frame around it.
- Checks: anchors all found, sweeps clean, save/restore balanced in both languages for all three; covers inside the grid
  crop (EN "THE OFFSIDE ROBOT" 148 px, "NOISE-CANCELLING HEADPHONES" 92 px, "POPCORN" 156 px; AR "روبوت التسلل",
  "سماعات إلغاء الضجيج", "الفشار"). ElevenLabs Pro 256,333 of 613,234 (41.8%) after the voices.
- Produce (one slug per run; commits 2ea9112 03:47Z offside, 22cf9c8 / 8878173 03:59Z headphones and popcorn):
  offside EN 69.5 s / AR 74.63 s, headphones EN 70.43 s / AR 75.47 s, popcorn EN 73.67 s / AR 76.63 s; all -14.0 LUFS,
  peaks -1.9 to -2.1 dBFS, covers true; 13.9 / 13.7, 12.7 / 12.9, 11.2 / 11.0 MB. QA sheets and covers looked at in
  both languages. Whisper small on the three English mixes (verify_mix.py with WHISPER_DIR=/home/claude/tts/asr/
  small-as-base, a folder of base.en-named links to the small model): spelling and digits only; CI's base.en heard "deep
  hums" as "D-Pumps", small hears it right. media/ 990 MB -> about 1.06 GB.
- Posts (33722ac, pushed 04:07Z after Pages run 2093 on 027c848, which holds all three produce commits, succeeded;
  Post episodes run 143): 118's English Instagram + TikTok went on Buffer (Tue 14:00Z); the English Instagram + TikTok
  of 119-123 WAIT for room in the 10-post queue (Monday's 112-117, sm09 and the shows' shorts fill it). The runs of
  Nov 30 add them in due-time order with their pushes (the midday push after 112-114 are out, the evening push after
  sm09 and 115-117); a check-in of this session at 11:00 PT Tue Dec 1 (trig_01Njc84cbpD4Vv8EQ8j3GmFj) dispatches
  post.yml once if any of 121-123 still
  waits. Arabic held (allowance 0) and YouTube held for Studio. Buffer allowance after the run: English 46, Arabic 0.

## Nov 30 2026, 02:10 PT: ARABIC = the narrator's white Saudi dialect, easy words, NO fusha (owner; replaces STYLE v4 rule 4)
Owner, Nov 30 01:40 PT, after hearing build 119 in standard Arabic: "لا تخلي عربي فصحى، خلي لهجة الاصلية للصوت ولكن كلام
سهل ومفهوم للناس" (no fusha; keep the voice's original dialect, but easy words people understand). Mansour is a Saudi
voice (his own description: "neutral Saudi Arabic, white Saudi dialect"), so from now on EVERY Arabic script, and the
show's own Arabic lines, are written in WHITE SAUDI DIALECT. He has now said no to both ends: the heavy dialect before
Nov 29 (fragments, local slang, jokes in every line: "not clear for a lot of people") and standard Arabic (Nov 29-30:
a news reader, not the narrator). Everything else of STYLE v4 stands: no audio tags, normal speed, the 14 lines, the
reason said, the look-3 picture, the topics.
1. HOW IT SOUNDS: a calm Saudi explaining something to a friend from another Arab country. Saudi sentence shapes and
   small words, but only vocabulary an Egyptian, a Moroccan and a Palestinian also understand at first listen. Full
   sentences that say what happens and why (STYLE v4 rule 3), never the old fragments.
2. USE: اللي، ليش، عشان، عشان كذا، كذا، مو، ما + verb، فيه / ما فيه، بس، لسّا، كمان، شوي، لما، لحد ما، راح / بـ for the
   future (بنبني)، هذا / هذي، وين، مين، طيب، زمان، بعدين، كويّس، جدًا. Verbs every Arab knows: يحط، يشيل، يطلع، ينزل،
   يصير، يقدر، يشوف، يحس، يخلّي، يرجع، يلقى، ياخذ. Everyday nouns: طيارة، شباك، موية، كورة، كمبيوتر، مايك، راس.
3. NEVER (tools/check_plain.py fails most of these):
   - formal-only words: لماذا، ماذا، هكذا، الذي / التي، لذلك، لقد، سوف، ليس، أيضًا، حيث، ثم، نحن، أين، عندما، كلما،
     لم / لن، فقط، هذه، أما ... فـ; the dual (طائرتان تحطّمتا -> طيارتين تحطّمت); adverbs in ـًا that have a spoken
     word (قديمًا -> زمان، قليلًا -> شوي، مرارًا -> مرات كثيرة، دائمًا -> دايمًا); the vowelled passive (تُصنع ->
     يصنعونها / تنصنع، أُلغي -> انلغى);
   - heavy local words, the reason listeners got lost before Nov 29: لين (say لحد ما)، وايد، حيل، دحين، زين، دريشة،
     يا جماعة، هالـ more than once، مرّة for "very" (say جدًا)، حق for "of"، يبي / يبغى where لازم works, proverbs,
     idioms, a joke inside a fix line;
   - other dialects: ده، دلوقتي، كده، عايز، ازاي، مش، هيك، هلأ، شو، كتير، بدّي، بزاف، دابا.
   A technical word stays the plain word everyone knows (الضغط، المعدن، الخرسانة، الوسادة الهوائية، الشريحة) and gets
   three to five words of explanation the first time.
4. SHAPE: short full sentences (14 words at most), one idea each. Say the reason three times or more: "لأن ..." /
   "عشان ..." / "عشان كذا ..."; vary the fix lines ("فـ ..."، "فالحل ..."), do not open every one with "عشان كذا".
   Line 2 ends on the question in the way a Saudi asks it ("طيب، كيف توصل لها بالسيارة؟" / "ليش حبة الفشار تنفجر؟").
   cta: "تابعنا، لأن المرة الجاية بنبني ...". closer: "ومبروك، كذا صنعت ... بنفسك." (بنيت for a structure). Numbers as
   he says them (خمسة وعشرين كيلو، أربع سنين، سبعين سنة). Diacritics only where the voice could misread: نُصّه، سُبع،
   يسقّط، لسّا، قدّامه.
5. LENGTH: 122-138 words. Mansour reads the dialect at about 1.9 words a second, a little faster than standard Arabic
   (measured Nov 30 on six builds: 131-136 words came out at 67.0-72.8 s, hooks 2.9-5.1 s, line 2 ending by 8.8 s).
   Aim for 64-74 s of voice; over 75 s, cut words and re-voice those lines, never speed it up.
6. MODELS: series/sample_v5_lines_ar_sa.txt (float glass; sample_v4_lines_ar_sa.txt is the same story in the fusha he
   rejected) and the rewritten scripts of builds 118-123: series/causeway|airwindow|airbag|offside|headphones|popcorn
   _lines_ar_sa.txt. A script before 118 (towercrane) shows the heavy style to stay away from.
7. THE SCENE FILE: KEYS["ar_sa"] and EMPH["ar_sa"] hold the spoken words as they are now said (طيارتين, شبابيكها,
   موية); an Arabic label that quotes the narration says it the same way ("كيف شباك يكسّر طيارة؟", "مو صوت القشرة",
   "الجاي: ..." on the follow card). The title and plain noun labels may stay written Arabic.
8. CHECKS: `python3 -I tools/check_plain.py <kit>` (rewritten Nov 30: fails formal-only words, other dialects, heavy
   local words, and a script with fewer than four dialect words), then check_hook.py and check_ar_voice.py as before.
   Whisper writes a dialect line in its own spelling, so read what it heard before you call a line misread.
9. THE SHOW: its own Arabic lines follow this rule; Arabic closing lines are kit survivalpromov5 (dialect, normal
   speed) with or_boss "ولا الزعيم يفوز" and next "العالم الجاي قريب" (kit/show/README.md, top note). sm09, made Nov 29,
   went out with standard-Arabic lines; it is not redone.
10. POST TEXTS: the Arabic title and caption text of a build are written the way the narrator talks (the hook line
    as he says it, "ليش شبابيك الطيارة مدوّرة؟", "منشن صاحبك اللي ..."), as they were before Nov 29; the `seo` paragraph
    and the hashtags stay plain written Arabic, because that is what people type into search. config.yml's Arabic
    caption lines are back in the dialect ("البناء الجاي: {next} تابعنا عشان ما يفوتك."). Posts of 118-123 rewritten.
11. REDONE BY THE MAIN CHAT (Nov 30): the Arabic of builds 118-123. New scripts, scene words (KEYS, EMPH, labels), voices
    (67.0-72.8 s) and Arabic videos, all before their YouTube upload; the English of those builds is untouched.
    What the speech check taught: Mansour says qaf as "g" in dialect text (قشرته, قدّامه, بفرقعة), which is right for
    him, and Whisper then writes odd words; two emphatic letters in a row slur ("يسقّط طيارة", "يسدّ طريق": reworded to
    "يكسّر طيارة", "يوقّف الموية"), and so can "بس ال..." before a ح ("بس الحبة" -> "بس لو الحبة نشفت").

## Nov 30 2026 (midday run, 11:23 PT): 124 the black box, 125 the touchscreen, 126 GPS (STYLE v4, Saudi-dialect Arabic; post Wed Dec 2 PT)
- TODAY Mon Nov 30 PT, TOMORROW Tue Dec 1 PT, but Tuesday already carries six builds (118-123), so 124-126 take
  Wednesday's first three slots, as the evening run of Nov 29 set out: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z /
  19:00Z Dec 2), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT
  (08:30Z / 11:30Z / 14:30Z; 6 h after 123's 18:30 PT Tue). Every at: turned back into PT with `TZ=America/Los_Angeles
  date -d`. YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the evening run of Nov 30, builds 127-129; 126's line 10 promises 127, a golf ball, "dimples and
  all"): Wed Dec 2 PT EN 13:30 / 16:00 / 18:30, AR Instagram 09:00 / 12:00 / 15:00, AR TikTok 12:30 / 15:30 / 18:30 PT.
- Step 0, a mistake to avoid: a tools.yml status was dispatched by habit at 19:38Z (third run in a row; the rule of
  Nov 29 10:05 says only the evening run reads Buffer). Cancelling it was refused by this session's permission check, so
  it ran: English read (46 -> 41 requests), Arabic skipped (0 left, under READ_RESERVE). DO NOT DISPATCH STATUS FROM THE
  MIDDAY RUN: read state/buffer-quota.json and the state files only. What it showed: 112-114 English Instagram + TikTok
  sent at 06:00 / 08:30 / 11:00 PT; 115-117 and sm09 English scheduled; Arabic not re-read since Nov 30 04:10Z.
  Nothing requeued. yt_desk check: nothing overdue.
- A second lesson: a commit that touches media/ (the Pages retirement, `git rm media/...`) starts a posting run unless
  its message carries [skip ci]. The retirement commit fcced138 did (run 19:49Z): it scheduled 119-121's English
  Instagram + TikTok (Tue 16:30Z / 19:00Z / 21:30Z), the job this run's push was meant to do, for 8 requests (41 -> 33).
  The English queues are 10 of 10 again (115-121, sm06, sm07, sm09), so the post files of 124-126 went up with
  [skip ci]: a posting run now would only spend 2 requests. The evening run's push adds the waiting English targets in
  due-time order (122, 123 first); a check-in of this session at 06:30Z Dec 2 (22:30 PT Tue) dispatches post.yml once
  if any English target of 124-126 still waits. English allowance 33 (reset about Dec 10): about two more days.
- Pages: retired 106-108 (English all sent, Arabic due Nov 29 and not re-read, Studio uploads in the ledger): media/
  1.1 GB -> 977 MB, about 1.05 GB with 124-126 (about 23 MB per build in both languages). Next: 109-111, then 112-114.
- Repo size: GitHub's API reports the repo at about 11.3 GB (11,314,669 KB; 2.1 GB on Nov 17, GitHub asks for under
  5 GB): every project's videos stay in history. Moving the videos to Releases is still the open technical task.
- LINEUP: 124-126 taken (pushed first); 135 why airplane wings bend, 136 the stripes in toothpaste, 137 the long pin on
  the plug appended from higgsfield/ideas.md (eleven entries ahead: 127-137).
- Scripts: EN 191 / 191 / 194 words, AR 137 / 136 / 138 words (white Saudi dialect, NIGHT_NOTES Nov 30 02:10);
  check_plain OK; check_hook passes (EN hooks 4.5 / 4.0 / 3.4 s, problem told by 9.3 / 8.4 / 7.4 s; AR hooks 5.2 /
  4.3 / 4.0 s, line 2 ending by about 9.6 / 7.9 / 7.0 s). One check_hook FAIL on the first drafts: a comma in line 1
  ("works with a sausage, but not with a glove") counts as two pictures; dropping the comma passes.
- Voices (voice runs at 19:48Z, one per kit): blackbox EN 68.69 s / AR 73.85 s, touchscreen EN 68.62 / AR 71.07, gps EN
  70.58 / AR 69.01 (kept: popcorn shipped at 70.6 s). Credits asked: EN 1,012 + 1,053 + 1,054, AR 781 + 756 + 733
  characters. Whisper small on the English voices: blackbox 0/191, touchscreen "phone's" -> "phone" and "pinch to zoom"
  -> "pinched to zoom" (kept; the mix is heard right), gps number formats only. check_ar_voice: no weak lines (max 19%,
  the 2010 line; Whisper writes Mansour's dialect qaf as g: يلغونه).
- Scenes (LOOK = 3, each set names its light):
  - blackbox.py (sky, desk, lab, fire, sea, field, lab50, couch): recorder() a three-quarter flight recorder (paint
    black -> orange, white reflective stripes, the armoured memory end on, the beacon on the side, soot), core() the
    memory cut open (steel, insulation, board; heat and cool), board() a bare board that shatters, flames(), ship(),
    remote(); airwindow.jet(oval=True) for the night jet. Hook: an x-ray circle finds the box in the tail while the
    camera zooms there and brings the tail to the middle (translate to lerp(tail, centre), scale, translate back).
  - touchscreen.py (phone, glass, grid, old, glove, circuit, snow, call): sausage(), wool_finger(smart=silver tip),
    ripple(), Sheet (a layer seen at an angle with pt(u, v)), grid_on() (rows, columns, charge dots, scan ring, lit
    crossings, drain), mitten(); phone.phone() and phone.finger(). finger() draws down from its tip: a finger pressing
    from above needs ang about 168.
  - gps.py (street, orbit, measure, map, clocks, corner): city_map(), clock_face(rate), blue_dot(), hand_phone();
    circles() draws distance circles from fixed ground points through P0, err grows them all (the cheap clock);
    phone.phone / satellite / earth.
- Checks: anchors all found, sweeps clean, save/restore balanced in both languages for all three; covers inside the
  grid crop (EN "AIRPLANE'S BLACK BOX", "TOUCHSCREEN", "GPS"; AR "الصندوق الأسود", "شاشة اللمس", "الجي بي إس").
- Produce (one slug per run; commits a28dd9d 20:37Z blackbox, 6941012 / f7a8b18 20:47Z touchscreen and gps): blackbox
  EN 71.8 s / AR 76.93 s, touchscreen EN 71.73 / AR 74.17, gps EN 73.67 / AR 72.1; all -14.0 LUFS, peaks -1.8 to -2.1
  dBFS, covers true; 11.9 / 12.4, 11.4 / 11.2, 12.0 / 11.4 MB. QA sheets looked at in both languages. Whisper small on
  the mixes: blackbox 0/191, touchscreen 1/191 ("phone's"), gps number formats plus "It" -> "Hit" under the reveal's
  whoosh (CI's base.en heard the gps tag as "have you still been around"; small hears it right).
- Posts (d826ef6, pushed 20:54Z with [skip ci] after Pages run 46509986625 on f7a8b18, which holds all three produce
  commits, succeeded): no posting run, so state/ep124-126.json have no targets yet. The six English Instagram + TikTok
  targets wait for room in the 10-post queue (the evening run's push adds 122-125 once 115-117 and sm09 are out; 126
  follows); Arabic held; YouTube held for Studio (the main chat). Check-in trig_01DXJ6XDutesstHDGj6Wz8hh at 06:30Z Dec 2.

## Nov 30 2026, 21:00 Casablanca: STYLE v4 + ARABIC DIALECT ARE FINAL; MODEL = SONNET 5.5
Owner approved the samples ("تمام كلشي. اعتمد هذا الستايل الجديد لكل الفيديوهات القادمه. استخدم Sonnet 5.5 لكل الفيديوهات").
1. Every new video (builds, 4-minute show, Higgsfield runner) follows STYLE v4 and the Nov 30 Arabic rule (Mansour's white Saudi dialect, easy words, no fusha). Run tools/check_plain.py before pushing.
2. The scheduled production tasks (midday, evening, show, footage runner) now run on claude-sonnet-5-5. Where a task prompt says "Claude Opus 5.5" in commit trailers, use "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" instead.
3. Schedule unchanged: six builds a day (midday 11:23 PT makes the first three, evening 18:37 PT the last three), show 13:17 PT, YouTube desk rounds 16:45 and 21:30 PT.

## Nov 30 2026 (show run, 13:17 PT): Survival Mode 10 "You vs the City" (sm10) for Tue Dec 1; the first show episode with the Nov 30 Arabic rule
- TODAY Mon Nov 30 PT, TOMORROW Tue Dec 1 PT. Run 13:20-14:25 PT; hand-off done 14:20 PT (main 537daaf6, `show` branch 48c86e71).
- Step 0. No `tools.yml cmd=status` dispatch (the Nov 29 rule: the show run goes by the state files). `yt_desk.py check`:
  nothing overdue (the main chat uploaded sm09 on both channels today). state/sm09.json: the English Instagram + TikTok are
  "scheduled" for 20:15Z (12:15 PT today); only the evening run reads Buffer, so "sent" shows later. Buffer allowance (state of
  19:52Z): English 33 requests left, Arabic 0, both reset about Dec 10. list_triggers: the main chat's afternoon round is set
  for 00:45Z (16:45 PT today), its evening round for 05:30Z (21:30 PT). ONE THING LEFT FROM LAST WEEK, not touched: posts/sm05.yml
  still holds all six targets (its TikTok + Instagram shorts never went out).
- Pick: brooklyn (Brooklyn Bridge), riyadhmetro (Riyadh Metro), gcans (Tokyo's flood tunnel), sprinkler (fire sprinkler): four
  builds of 96-117 (Ballen in English, Mansour on eleven_v4 in Arabic, about x1.1, so one narrator inside the levels in each
  language). Idea: FOUR THINGS A BIG CITY CANNOT LIVE WITHOUT, the worlds are places again (BROOKLYN / RIYADH / TOKYO / THE OFFICE;
  Arabic بروكلين / الرياض / طوكيو / المكتب); bosses THE RIVER, THE TRAFFIC, THE FLOOD, THE FIRE (النهر / الزحمة / الفيضان / الحريق).
  "No bridge. No driver. No drain." (بدون جسر. بدون سواق. بدون بلاعة.); joke row "TIMES YOU SAT IN TRAFFIC 0" ("كم مرة علقت في
  الزحمة؟"); line 8 "nobody honked once. Not even the twenty-one elephants ... four cables, a train with no driver, fifty-nine pillars and
  one little glass bulb." Left out: hagiasophia (show rule), 112-117 and the v4 builds (they post later).
- Lines (STYLE v4 + the Nov 30 Arabic rule, kit/show/README.md top note): EN 765 characters / 139 words, read by Miles at normal speed
  (52.6 s); AR 626 characters / 104 words in the narrator's white Saudi dialect with easy words, read by Mansour at normal speed
  (57.2 s). check_plain, check_en_voice and check_ar_voice passed. Closing lines: `survivalpromov4` (Miles) and
  `survivalpromov5` (Mansour, dialect, `or_boss: "ولا الزعيم يفوز"`, `next: "العالم الجاي قريب"`), both already recorded: this episode
  cost 1,391 voice characters (EN 765 + AR 626, no retakes). One voice run, commit a660c49a.
- Shots (cold-open flash and thumbnail), stamps ELEPHANTS / STUCK / TYPHOON / ONLY ONE (AR فيلة / زحمة / إعصار / واحد بس): brooklyn 4.2
  (the wide bridge at sunset), riyadhmetro 7.0 (the traffic jam under the towers: the build's hook is the driver's train, the jam is
  the problem), gcans 6.4 (the typhoon over the houses: the hook, a hall of pillars, does not say flood), sprinkler 8.0 (the brick
  wall with the sprinkler on its pipe, flames below; the default 5.4 s sat on the cut from the wide office to this wall).
  LESSON: a `shot` is shared by both languages but each language's build runs its own timing. The flash plays 25 frames (0.83 s)
  from `shot`, and brooklyn's Arabic build cuts from the bridge to the engineer's desk at 5.05 s (the English one at 5.5 s), so the
  first `shot: 4.6` showed the desk under the "فيلة" stamp in Arabic. Look at `<work>/<lang>/cache/shotN_00..24.jpg` in BOTH
  languages (a contact sheet of the 25 frames) or the flash window every 4 frames, and take a moment where the picture lasts 0.9 s
  in both. `d.update(lv[lang])` in load_spec lets a level's `en:` / `ar:` block carry its own `shot:` / `still:` if one time cannot fit both.
- Cards (looked at full size before the long render): no boss name runs into its sub in Arabic (الزحمة / ملايين عالقين, الفيضان /
  أعاصير وأنهار are fine).
- Cuts (QA): English full 4:47.9 (-14.0 LUFS, true peak -1.9 dBFS, 82.6 MB at crf 24: the first copy at crf 22 was over 95 MB; chapters
  0:00 0:12 1:16 2:19 3:21 4:25), short 1:26.7 (-13.9, -2.0, 36.5 MB); Arabic full 4:57.2 (-14.0, -2.1, 85.2 MB at crf 24; chapters
  0:00 0:14 1:17 2:20 3:25 4:31), short 1:28.6 (-14.0, -2.2, 36.7 MB). Looked at: the four stills sheets, the cards, clears and cold-open
  frames at full size, the flash window of both languages, and frames pulled from the four FINAL files (a frame every 5 s from the
  full cuts and every 3 s from the shorts, plus the last 10 s of both full cuts): words readable, Arabic right to left, the right boss
  on each level, the subscribe pill on the last frame. Render 13:56-14:19 PT on 2 CPUs: both full cuts side by side took 9 minutes
  of frames plus 5 for the crf search, the two shorts 5 minutes.
- Hand-off: media/sm10-en.mp4 + media/sm10-ar.mp4, posts/sm10.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back with `TZ=America/Los_Angeles date -d`), kit/show/youtube/sm10.yml (date 2026-12-01) on main
  with [skip ci] (no posting run, no Buffer request); handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00,
  Arabic short 10:30, English short 12:15 on Tue Dec 1; sheet.json and both thumbnails answer 200. The Arabic post and YouTube texts
  are in the narrator's easy dialect (the descriptions use only the builds' own facts: Emily, twenty-one elephants, 176 km, 85
  stations, 59 pillars, four jet-engine pumps, the red bulb at about seventy degrees, 1874).
- Stock after sm10 (stock.py): the Mansour group lists 22 builds (21 without hagiasophia): taipei, petronas, chairlift, resurfacer,
  eastgate, bahrainwtc free now; harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass posted today; causeway, airwindow,
  airbag, offside, headphones, popcorn (v4) post Dec 1; blackbox, touchscreen, gps (v4) Dec 2. Ideas: the wind (taipei, petronas,
  eastgate, bahrainwtc), crossings (harbourbridge, akashi + chairlift), the factory (sodacan, floatglass, towercrane + one). The first
  v4-only episode (one calm voice all through) needs four of 118 on that have posted.
- Process notes: `git fetch origin main` only (a plain fetch hangs on the huge `show*` branches); `git checkout -B main origin/main` when a
  stale local main shows only old specs; handoff.py prints "push negotiation failed; proceeding anyway" for the 170 MB push and it still
  works (check the link); a Bash call runs 10 minutes at most, so every render ran under nohup.

## Nov 30 2026 (evening run, 18:37 PT): 127 the golf ball, 128 the undersea internet cable, 129 tap to pay (STYLE v4, Saudi-dialect Arabic; post Wed Dec 2 PT afternoon)
- TODAY Mon Nov 30 PT (`TZ=America/Los_Angeles date`), TOMORROW Tue Dec 1 PT is full (118-123) and Wednesday's first three
  slots hold the midday run's 124-126 (126's line 10 promises 127), so 127-129 take Wednesday's last three: EN 13:30 / 16:00 /
  18:30 PT (21:30Z Dec 2 / 00:00Z / 02:30Z Dec 3), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 2), AR
  TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z Dec 2 / 02:30Z Dec 3: 6 h after 126's 06:30 PT, then 3 h apart). Every at:
  turned back into PT with `TZ=America/Los_Angeles date -d` before the push.
  NEXT FREE SLOTS (the runs of Dec 1, builds 130-135; 129's line 10 promises 130, the halo of a Formula 1 car): Thu Dec 3 PT,
  midday run EN 06:00 / 08:30 / 11:00, AR Instagram 00:00 / 03:00 / 06:00, AR TikTok 00:30 / 03:30 / 06:30 PT (6 h after 129's
  18:30 PT); evening run EN 13:30 / 16:00 / 18:30, AR Instagram 09:00 / 12:00 / 15:00, AR TikTok 12:30 / 15:30 / 18:30 PT.
- Step 0: NO Buffer reads and no dispatch at all. English had 28 of its 30-day requests left, Arabic 0 (state/buffer-quota.json,
  reset about Dec 10), and the rule of Nov 29 10:05 says an account under 60 gets posts only. This time buffer-quota.json was
  read BEFORE anything was dispatched (the habit status dispatch of the last two runs did not happen). `yt_desk.py check`:
  nothing overdue. By the state files Monday's 112-117 were in the queue at their slots; not re-read, nothing requeued.
- Pages: retired 109-111 (English sent, Arabic due Nov 29 and not requeueable before Dec 10, Studio uploads in the ledger):
  media/ 1.1 GB -> 1019 MB, about 1.09 GB with 127-129. The retirement commit (04dbcf3) carried [skip ci]: a commit touching
  media/ starts a posting run otherwise (the lesson of the midday run). Next: 112-114.
- LINEUP: 127-129 taken (pushed first); 138 why a car's side mirror says objects are closer than they appear, 139 the little
  switch on a ceiling fan, 140 why planes dim the cabin lights for take-off, 141 contrails appended (twelve entries ahead:
  130-141).
- STYLE v4, third run with the real numbers: the three English scripts came out at 203 / 195 / 191 words (reading grade 3.3 /
  3.8 / 3.9) and the first voices fitted every gate: no remakes, ElevenLabs 1,853 + 1,851 + 1,736 characters (both languages
  on Pro; the job log does not show the counter). check_hook with the real voices: EN hook 3.8 / 3.5 / 3.9 s, the problem
  told by 8.3 / 8.0 / 7.8 s; AR hook 3.5 / 3.6 / 5.1 s, by 7.9 / 7.3 / 8.0 s.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean, save/restore balanced in both
  languages, covers inside the grid crop; EN "GOLF BALL" 156 px, "UNDERSEA / INTERNET CABLE" 112, "TAP-TO-PAY / CARD" 136; AR
  "كورة الجولف", "كابل الإنترنت / تحت البحر", "بطاقة الدفع / بالتقريب"):
  - golfball.py (range, tee, wind, shop, spin, paper, pond; sources Scientific American 2004, Penn State 2007, ScienceABC,
    Mental Floss, Gizmodo): `ball()` with a dimple pattern that turns, `flight()`, `stream()` + `swirl()` for the air going
    round a ball and the wake behind it, `draw_flow()` (smooth or dimpled, a thin calm layer that lets go early or a layer
    stirred into tiny swirls; the reveal runs two side by side); a spin bar "spin = half, dimples = half"; no brand, no person.
  - seacable.py (seabed, cable, line, power, anchor, telegram, call; Engadget 2026, WEF 2016, Hackaday 2023, SubTel Forum
    2026, IEEE Spectrum 2019, History.com 2025): `cable_section()` and `hose_section()` (a cable cut open beside a garden
    hose), `repeater()`, `pulse_dot()`, `ship()`, `anchor_icon()`, `envelope()`, a sea floor `floor_y()`; the hook cuts through
    the ocean, the envelope thrown at the sea sinks, repeaters flash, current runs from the shore, an anchor and a net drag
    the floor, a telegram for 1858, a call that freezes. No company names or logos.
  - tappay.py (desk, field, codes, phone, watch; EMVCo and NFC Forum notes, card-network contactless pages, Octopus history):
    helpers `card()` (a generic blue "BANK" card with a wire-loop coil, electricity dots and a glowing chip), `reader()`
    (states idle / ok / no / code), `ticket()` for the secret codes, `waves()` the contactless symbol, `stopwatch()`,
    `train()`, `thief()`, `recorder()`, `die()` (a magnifier on the chip), `eye()`, `padlock()`; the field is drawn as dashed
    domes over the card. The stat cards are its own list (`TEXT["stat"] = []` and a "stat2" list drawn in ui_watch at x 340 /
    740, reversed for RTL) because it has two numbers (under half a second, 1997) and the base ui_common draws three at x
    190 / 540 / 890.
  - Lessons: (1) Arabic anchors match as SUBSTRINGS of the normalized text, so a key must not sit inside another word:
    "طاقة" is inside "البطاقة" (the card) and fired early; tappay's reveal POWER uses "لحظة". (2) Poppins has no ✓ ◯ ✈ ★:
    draw checks and crosses as lines (`badge("check")` and own strokes). (3) A field that must show over a card has to be
    redrawn AFTER the card (the fix2 domes were hidden behind it). (4) `xxd` is not installed here: do not guard a newline
    with `tail -c1 | xxd -p` (it always appended a blank line: ep126/ep127 got an empty line in episodes.yml; fixed with a
    Python rewrite in the seacable commit).
- Produce (one slug per run; golfball run 46567415281 on 0a8a1b3, collect e54e643 03:43Z; seacable run 46569106726 on
  ca4ee32, collect 2cbef15 03:55Z; tappay run 46570202718 on fb8a57c, collect 9c4b689 04:00Z): golfball EN 74.67 s / AR
  75.0 s, seacable EN 74.87 / AR 75.27, tappay EN 66.1 / AR 71.7; all -14.0 LUFS, peaks -1.4 to -2.2 dBFS, covers true;
  15.0 / 14.6, 13.0 / 12.6, 12.2 / 12.7 MB. QA sheets and covers looked at in both languages (tappay's English chip "YOUR
  REAL ONE STAYS HIDDEN" auto-shrinks but reads). Whisper small on the English mixes: golfball 3/203, seacable 9/195
  (number formats, "dents" -> "dense", "sea" -> "C" under the music), tappay 0/191.
- Posts (29c2670, pushed 04:12Z WITHOUT [skip ci] after Pages run 46573385920 on f38d04b, which holds all three produce
  commits, succeeded; Post run 46574089504 finished 04:16Z, state saved in 4030360): English Instagram + TikTok of 122-125
  scheduled (122 Dec 2 00:00Z, 123 02:30Z, 124 14:00Z, 125 16:30Z); 126-129 wait for room in Buffer's 10-post queue
  (state/ep126-129.json have no targets): a push of posts/ without [skip ci] starts post.yml and adds them in due-time
  order as 118-121 go out, and the check-in trig_01DXJ6XDutesstHDGj6Wz8hh at 06:30Z Dec 2 (covers 124-126) dispatches it
  once if 126 still waits. Arabic Instagram + TikTok held (allowance 0, frees in about 220 h, Dec 10 08:15Z); YouTube
  held for Studio. English allowance after the run: 18 (10 used: 8 targets + 2; resets Dec 10 06:33Z): enough for 126-129
  and one or two more builds at most, so English Instagram + TikTok posts run out around builds 130-131 until the reset.
- For the Dec 1 runs: push the posts of 130-132 and 133-135 WITHOUT [skip ci] once 118-121 have gone out (118-120 about
  19:00Z, 121 21:30Z), so post.yml puts 126-129 on Buffer before their Dec 2 slots (it adds in due-time order, so the new
  builds come after them); read state/buffer-quota.json first and, under 10 English requests, do not dispatch anything and
  say so at the top of the owner message.

## Dec 1 2026 (midday run, 11:23 PT): 130 the halo, 131 Velcro, 132 manhole covers (STYLE v4, Saudi-dialect Arabic; post Thu Dec 3 PT morning)
- TODAY Tue Dec 1 PT (`TZ=America/Los_Angeles date`), TOMORROW Wed Dec 2 PT is full (124-129: the midday run of Nov 30
  took its first three slots, the evening run its last three), so 130-132 take Thursday's first three slots, as the
  evening run of Nov 30 set out: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 3), AR Instagram 00:00 /
  03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z; 6 h after
  129's 18:30 PT Wed). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push. YouTube
  verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the evening run of Dec 1, builds 133-135; 132's line 10 promises 133, a parachute with a hole in the
  top): Thu Dec 3 PT EN 13:30 / 16:00 / 18:30 (21:30Z / 00:00Z / 02:30Z Dec 4), AR Instagram 09:00 / 12:00 / 15:00
  (17:00Z / 20:00Z / 23:00Z), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z / 02:30Z Dec 4).
- Step 0, the habit again: a tools.yml status was dispatched at 19:28Z (11:28 PT, run 46726615351) although the rule of
  Nov 29 10:05 says the midday run reads no Buffer. Cancelling it was refused by this session's permission check, so it
  ran to the end (19:31Z). It cost nothing this time: "en: not read: 14 Buffer API requests left in this 30-day window
  (under 20)" and "ar: not read: 0 left", so it only rewrote state/status.md (cc0ec9e) and every Buffer row says "not
  re-read". DO NOT DISPATCH STATUS FROM THE MIDDAY RUN: read state/buffer-quota.json and the state files only. By the
  state files the English Instagram + TikTok of 118-125 are scheduled at their slots; nothing requeued. yt_desk check:
  nothing overdue.
- Pages: retired 112-114 (English sent, Arabic due Nov 30 and not requeueable before Dec 10, Studio uploads in the
  ledger): media/ about 1.1 GB -> 1.01 GB, 1.08 GB with 130-132. The retirement commit (4233114) carried [skip ci]. Next:
  115-117. Pages run 46744273153 on 2bdfb97 (all three produce commits) succeeded at 21:07Z.
- LINEUP: 130-132 taken (pushed first, 287fa92); 142 the stethoscope, 143 the cold gel at a baby scan, 144 the carbon
  monoxide alarm and 145 why a hearing aid whistles appended from higgsfield/ideas.md, with the runner's second pass of
  12:16 PT (91ee838: the tube carries sound and keeps the room out and never "amplifies", the air figure "almost 99%",
  why a smoke alarm is not a carbon monoxide alarm, six Saudi pages, a correction on the hearing aid): thirteen entries
  ahead (133-145).
- Scripts: EN 191 / 190 / 204 words (reading grade 3.4 / 3.5 / 3.7), AR 133 / 131 / 138 words (white Saudi dialect);
  check_plain OK; check_hook passes (EN hooks 3.9 / 3.3 / 3.4 s, the problem told by 7.8 / 6.6 / 7.1 s; AR hooks 3.9 /
  3.8 / 3.8 s, by 7.0 / 8.3 / 7.3 s). A comma inside line 1 counts as two pictures (as on Nov 30): none left.
- Voices (one voice run per kit at 19:48-19:50Z, first takes all kept, no remakes): halo EN 63.47 s / AR 66.83 s, velcro
  EN 64.52 / AR 71.14, manhole EN 66.34 / AR 71.32. ElevenLabs characters asked: EN 939 + 942 + 1,019, AR 710 + 741 +
  744. Whisper small on the English voices: number formats only in halo (5/191: "1", "twelve", "five", "seven") and
  manhole (3/204: "we're", "60"), and in velcro "onto" and "Georges" (the engineer's first name as the voice says it; the
  captions spell George); check_ar_voice: no weak lines (the digit line 12 of velcro and manhole at 18%).
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean, save/restore balanced in both
  languages, covers inside the grid crop; EN "FORMULA 1 HALO", "VELCRO", "MANHOLE COVER"; AR "حلقة حماية الفورمولا",
  "الفيلكرو", "غطاء منهول"):
  - halo.py (cockpit, build, press, escape, bahrain, kitchen; sources Formula 1 / FIA "How to make an F1 halo" and "halo
    strong enough to hold a bus", Autocar and ESPN on Bahrain 2020): `f1_front()` a made-up blue car from the front with
    an orange helmet, `halo()` (hoop, three arms, numbered bolts, a glow when a hit spreads through the car), `bus()`,
    `dial()` (the 12-tonne press gauge), `flag()`; the Bahrain set weighs the hoop (7 KG) and a steel barrier parts.
  - velcro.py (walk, strip, cotton, peel, shoe, patent, library; sources Lemelson-MIT, APS News, WIPO, History.com):
    `hook()`, `loop()`, `band()`, `pair()` (two strips with a peel angle `ang`, a front that travels along them, wear),
    `burr()`, `dog()`, `fur_patch()`, `sneaker()`, `lens_open()` / `lens_close()`, `wire_flag()`. The hook goes dog ->
    burrs -> a lens on one burr; the patent set ends velours + crochet = VELCRO.
  - manhole.py (top, roll, cut, grip, tape): `round_lid()` / `square_lid()` with a thickness that shows when they tilt,
    `round_hole()` / `square_hole()`, `slab()` (sag, crack), `truck()`, `balance()` (a lid against a man), `tire()`,
    `shoe()`, `tread()`. The truck is one model: `self.hits[key] = (time the front wheel hits the lid, speed in px/s)`, the
    rear wheels follow 310 and 410 px later, and `wheel_times(key)` feeds the lid's dip, the shakes and the clunk
    sounds, so picture, shake and sound agree.
  - Lessons: (1) Arabic anchors match as SUBSTRINGS of the normalized text, and the normalization drops diacritics: write
    keys without shadda or tashkeel and keep a key from sitting inside another word (as on Nov 30). English anchors match
    the START of the spoken word. (2) Chips and badges follow the order the words are spoken: where the Arabic puts them
    in another order than the English, sort the chips by their spoken time (halo AR). (3) A flat disc must not take an
    off-centre radial highlight: the first manhole lid read like a disco ball; `lid_face` now has a gentle gradient (a
    flat plate, not a ball). (4) Velcro's peel: the band's angle falls as the peel moves on, the peeled strip leaves to
    the left, and the flat band is skipped once the front has passed the strip's end (xa >= x1 + 30). (5) Contact
    sheets caught a badge sitting on the halo's kitchen cabinet (moved to y 930) and a scale label (HEAVY -> KG).
    (6) The status dispatch by habit, again (see Step 0).
- Produce (one slug per run, all three dispatched at 20:31Z on 06c92f6; halo run 46738731445, collect c71c85a 20:57Z;
  manhole 46738760521, collect 7da2cca 20:58Z; velcro 46738747280, collect 2bdfb97 21:01Z): halo EN 66.57 s / AR 69.93 s,
  velcro EN 67.63 / AR 74.23, manhole EN 69.43 / AR 74.43; all -14.0 LUFS, peaks -2.0 to -2.2 dBFS, covers true; 11.3 /
  11.4, 12.4 / 12.9, 11.8 / 12.0 MB. QA sheets and covers looked at in both languages (the right picture under every
  beat). Whisper small on the English mixes: halo 5/191 (line 3 "as strong as steel" heard "a strongest steel" under the
  music, right in the voice alone and in the caption), velcro 1/190 (the engineer's name), manhole 3/204 (number formats).
- Posts (90b00ad, pushed 21:33:09Z WITHOUT [skip ci], after Pages run 46744273153 on 2bdfb97 (21:07Z) and the Pages run on
  9bbc3e5 had succeeded and 121's 21:30Z slot had passed; state/buffer-quota.json read first: English 14 left, Arabic 0):
  posts/ep130-halo.yml, ep131-velcro.yml, ep132-manhole.yml, each `date: 2026-12-03`, `hold: [en.youtube, ar.youtube,
  ar.instagram, ar.tiktok]`, `studio: 1`; EN at 14:00Z / 16:30Z / 19:00Z, AR at.default 08:00Z / 11:00Z / 14:00Z, at.tiktok
  08:30Z / 11:30Z / 14:30Z; titles "Why Do F1 Cars Have a Halo Over the Driver's Head? 🏎️", "How Does Velcro Hold So Tight
  Yet Open So Easily? 🐕", "Why Are Manhole Covers Round? ⭕"; `next:` halo -> Velcro -> manhole -> "a parachute with a
  hole in the top 🪂" (133); capcheck.py: all 18 captions OK.
  RESULT (Post episodes run 46750118053, job 143010575719, 21:33-21:39Z, state commit 0aab9e1): English Instagram + TikTok
  SCHEDULED for 126 (Dec 2 19:00Z), 127 (21:30Z), 128 (Dec 3 00:00Z), 129 (02:30Z) and 130 (Dec 3 14:00Z). 131 and 132 English
  WAIT ("10 posts already queued on this channel (Buffer's limit); a later run adds it"; state/ep131-132.json have no
  targets). **English allowance after the run: 2** (12 requests: 2 channel reads + 10 targets; resets Dec 10 06:33Z), Arabic
  0 (frees Dec 10 08:15Z). Arabic Instagram + TikTok and every YouTube target stay on hold. The check-in
  trig_01DXJ6XDutesstHDGj6Wz8hh (06:30Z Dec 2) now finds 126-130 scheduled and has nothing to add; no new check-in.
  WHAT THIS MEANS: (1) Buffer takes no more English Instagram/TikTok posts (131, 132, 133 and on, the show's sm11) before
  Dec 10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/
  and posts/); he is told in the message. (2) post.py opens each language's account (about 2 requests) on EVERY run, so a
  posting run with 2 left only spends them on channel reads; and once 126's slot passes (Dec 2 19:00Z) a queue place is
  free, so a run would try 131/132, get "allowance used up" and count one of their 3 tries. (3) THE EVENING RUN OF DEC 1
  (133-135) finds English at 2 (under 10): push its posts with [skip ci] (no posting run), dispatch nothing, and say so at
  the top of the owner message. (4) When English requests are back: move the `at:` of the waiting posts to free future
  slots BEFORE the run (post.py turns a past `at:` into now + 2 min, so several posts would go out together and the
  `next:` chain would be out of order).

## Dec 1 2026 (show run, 13:17 PT): Survival Mode 11 "You vs the Trip" (sm11) for Wed Dec 2; the first show episode made only of STYLE v4 builds
- TODAY Tue Dec 1 PT, TOMORROW Wed Dec 2 PT. Run 13:17-14:10 PT; hand-off done 14:01 PT (main f3eb353, `show` branch c14d606).
- Step 0. No `tools.yml cmd=status` dispatch (the Nov 29 rule, repeated at 538688d). state/buffer-quota.json read at the start: English 14,
  Arabic 0; the midday build run's posting run (21:33-21:39Z) then spent 12 English requests: **English 2 left, Arabic 0, both reset
  about Dec 10** (read again at 14:05 PT). `yt_desk.py check`: nothing overdue (twice). list_triggers: the main chat's afternoon round
  is set for 00:45Z Dec 2 (16:45 PT today), its evening round for 05:30Z (21:30 PT). state/sm10.json: English Instagram + TikTok
  scheduled for 12:15 PT today. posts/sm05.yml still holds all six targets (its TikTok + Instagram shorts never went out).
- Pick: causeway (118), airwindow (119), airbag (120), headphones (122): four STYLE v4 builds (Miles in English, Mansour on eleven_v4
  in Arabic, normal speed), so one calm voice runs through the whole cut in each language. Idea: FOUR THINGS THAT KEEP A TRIP ALIVE,
  "No airbag. No bridge. No headphones." (بدون وسادة هوائية. بدون جسر. بدون سماعات.), the round window is the surprise of level 3.
  Order airbag, causeway, airwindow, headphones; worlds THE ROAD / BAHRAIN / THE SKY / YOUR SEAT (الطريق / البحرين / السما / مقعدك);
  bosses THE CRASH / THE SEA / THE CRACK / THE NOISE (الحادث / البحر / الشق / الضجيج); stamps A BLINK / NEW LAND / SPLIT OPEN / THE HUM;
  joke row `TIMES YOU ASKED "ARE WE THERE YET" 0` (كم مرة سألت: متى نوصل؟); line 8 "nobody asked if we were there yet. Not even on a
  holiday weekend" (the causeway's own joke). Chips only from the builds' scripts (1/20 s, a quarter of a blink, 50,000+ lives; 25 km, 5
  bridges, 1986 / "forty years ago" in Arabic; about three thousand flights, 1958, seventy years of round windows; 1978, thousands of
  flips a second, one microphone).
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 726 characters / 149 words, read by Miles (50.7 s); AR 631 characters / 105 words in
  Mansour's white Saudi dialect with easy words (60.1 s). check_plain OK; check_en_voice 3/149 (only "one/two/three" heard as digits);
  check_ar_voice: weak lines none (0-6%; Whisper hears "نجوت" as "أنا جاوت", as it did in sm10). Closing lines reused
  (`survivalpromov4` / `survivalpromov5`): this episode cost 1,357 voice characters (EN 726 + AR 631, no retakes). One voice run (e438318).
- Icons: three new ones in kit/show/layout.py (`icon_airbag`, `icon_plane`, `icon_headphones`). LESSON: the first airbag icon (thick body,
  a hollow gap round the bag) read as a blob on the cold-open card and the head was clipped by the gap ring. Redrawn thin, with a solid
  bag and a small shine, and looked at on a test sheet at the cold-open size BEFORE the long render. Draw every new crossed-out icon
  and look at it small first.
- Shots (flash + thumbnail), picked from contact sheets of both languages (three of the four defaults were poor: the bag cropped, a
  bare beach, a plain window pane): airbag 3.1 / still 3.6 (the bag fully white in front of the dummy from 3.1 s in both languages;
  the Arabic build inflates it about a second later than the English one), causeway 2.0 / 2.8 (the island with the road at sunset),
  airwindow 2.3 / 3.0 (the jet breaking apart in the clouds), headphones 6.2 / 7.0 (the seat and the red hum wave). The 25-frame flash
  windows were looked at in both languages. Cards looked at at full size in both languages: no boss name runs into its sub line.
- Cuts (QA): English full 4:55.2 (-14.0 LUFS, true peak -2.0 dBFS, 83.0 MB at crf 22 the first time; chapters 0:00 0:12 1:16 2:21 3:29
  4:33), short 1:26.3 (-14.0, -1.9, 25.2 MB); Arabic full 5:09.5 (-14.0, -2.0, 81.4 MB at crf 22; chapters 0:00 0:14 1:19 2:25 3:38
  4:45), short 1:31.2 (-14.0, -2.3, 25.2 MB). Looked at: the stills sheets, the cards, and frames pulled from the four FINAL files (every
  5 s from the full cuts, every 3 s from the shorts, plus full-size frames of the clear panels, the results card and the end cards):
  words readable, Arabic right to left, the right boss on each level, the subscribe pill on the last frame, the YouTube card on both
  shorts. Render: both full cuts side by side 7.5 and 8 minutes of frames, the two shorts 3 minutes, 13:46-13:59 PT on 2 CPUs.
- Hand-off: media/sm11-en.mp4 + media/sm11-ar.mp4, posts/sm11.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back with `TZ=America/Los_Angeles date -d`), kit/show/youtube/sm11.yml (date 2026-12-02), on main with
  [skip ci] (no posting run, no Buffer request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic
  short 10:30, English short 12:15 on Wed Dec 2 (it also printed "push negotiation failed; proceeding anyway" and pushed). sheet.json and
  the four video links answer 200 with the right sizes. The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's
  easy dialect; the Arabic TikTok text has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** With English at 2 requests and Arabic at 0 until about Dec 10 (06:33Z / 08:15Z), Buffer
  cannot queue sm11's TikTok + Instagram shorts in EITHER language (a posting run needs about 2 requests to open the account plus 1 per
  target, and the English queue holds 10 posts), the same wall as 131-133. They stay on hold in posts/sm11.yml (its header says so); a
  release now would only spend the last 2 requests. The owner's call: upgrade Buffer's API, or post media/sm11-en.mp4 and
  media/sm11-ar.mp4 by hand (the captions are in posts/sm11.yml). YouTube is not affected: all four videos go up through Studio.
  The next show run: do not dispatch status, and expect the same for sm12.
- Stock after sm11 (stock.py): the Mansour group lists 23 builds without hagiasophia. Free at the next run: taipei, petronas, chairlift,
  resurfacer, eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all posted), offside (121) and
  popcorn (123) (post today); blackbox, touchscreen, gps (124-126) post Dec 2 morning; golfball, seacable, tappay (127-129) later on
  Dec 2; halo, velcro, manhole (130-132) on Dec 3. A second v4-only episode is possible from 121, 123 and 124-126. Ideas from sm10 still
  stand: the wind (taipei, petronas, eastgate, bahrainwtc), crossings (harbourbridge, akashi, chairlift), the factory (sodacan,
  floatglass, towercrane + one).

## Dec 1 2026 (evening run, 18:37 PT): 133 the parachute's hole, 134 the Dubai Fountain, 135 why an airplane wing bends (STYLE v4, Saudi-dialect Arabic; post Thu Dec 3 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first). The English Instagram + TikTok of 133-135 cannot go on Buffer (the same wall as 131
  and 132); nothing was dispatched (no status, no metrics, no post run) and the post files went up with [skip ci].**
- TODAY Tue Dec 1 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 2), TOMORROW Wed Dec 2 PT is full
  (124-129) and Thursday's first three slots hold 130-132, so 133-135 take Thursday's last three: EN 13:30 / 16:00 / 18:30
  PT (21:30Z / 00:00Z / 02:30Z Dec 4), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z), AR TikTok 12:30 /
  15:30 / 18:30 PT (20:30Z / 23:30Z / 02:30Z Dec 4; 6 h after 132's 06:30 PT, then 3 h apart). Every at: turned back into
  PT with `TZ=America/Los_Angeles date -d` before the push. YouTube verified: all three hold it with `studio: 1`; Arabic
  Instagram + TikTok held (allowance 0). `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]` as in 130-132: English
  Instagram + TikTok are NOT held, so post.py leaves them waiting ("10 posts already queued") like 131-132. A posting run
  before Dec 10 would only spend a try on each: if one is expected, put en.instagram and en.tiktok of 131-135 on hold first.
  NEXT FREE SLOTS (the midday run of Dec 2, builds 136-138; 135's line 10 promises 136, a tube that puts stripes in
  toothpaste): Thu Dec 3 PT is full (130-135), so Fri Dec 4 PT's first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z /
  19:00Z Dec 4), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z /
  11:30Z / 14:30Z; 6 h after 135's 18:30 PT Thu). The evening run of Dec 2 takes Friday's last three (EN 13:30 / 16:00 /
  18:30 PT = 21:30Z / 00:00Z Dec 5 / 02:30Z Dec 5, AR Instagram 17:00Z / 20:00Z / 23:00Z, AR TikTok 20:30Z / 23:30Z / 02:30Z
  Dec 5). Verify every one with `TZ=America/Los_Angeles date -d` before writing it.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads).
  Entry in claude/build-it-performance.md (no new numbers).
- Pages: retired 115-117 (English sent, Arabic due Nov 30 and not requeueable before Dec 10, Studio uploads in the ledger;
  8d3a1cc with [skip ci], because a commit touching media/ starts a posting run): media/ 1.19 GB -> 1.10 GB (1,104,526,921
  bytes) before 133-135 (the result with them is under Pages below). Deployments at 1.19 GB (36bc125, 03:08Z) and 1.10 GB
  (1d87bb5, 03:45Z) succeeded tonight. Next: 118-120, once their Studio uploads are in youtube/ledger.json.
- LINEUP: 133-135 taken (f1e1a0b); ten entries ahead (136-145: 136 the toothpaste stripes, 137 the long plug pin, 138 the side
  mirror, 139 the ceiling fan switch, 140 dimmed cabin lights, 141 contrails, 142 the stethoscope, 143 the baby-scan gel, 144
  the carbon monoxide alarm, 145 the hearing-aid whistle); nothing appended.
- Scripts (5d55fe3): EN 200 / 193 / 204 words (reading grade 2.9 / 3.2 / 1.5), AR 138 / 136 / 136 (white Saudi dialect);
  check_plain OK; check_hook passes (EN hooks 3.6 / 4.2 / 4.1 s with the problem told by 7.3 / 6.8 / 8.3 s; AR hooks 3.1 /
  4.3 / 4.6 s by 6.5 / 6.8 / 8.8 s). Facts: 133 the vent keeps a canopy from swinging (air spilling out one edge, then the
  other), the hole is about half a meter on cloth over ten meters wide, it softens the first jolt, a landing is six or
  seven meters a second (a door-high wall), Leonardo's pyramid parachute and the 2000 copy (the LINEUP note); 134 the Dubai
  Fountain (Wikipedia, WET's release in blooloop, ASME: a 275 m lake, more than 80,000 liters in the air at once, jets
  higher than a thirty-floor tower, thousands of lights and color projectors); 135 why a wing bends (14 CFR 25.305: hold 1.5
  times the limit load for 3 seconds; the A380's first test wing, Toulouse, Feb 2006: it rose 7.4 m and broke at about 1.5
  times, within 3% of the prediction). WebSearch returns titles only here, so the figures come from the LINEUP notes'
  sources.
- Voices (one voice run per kit at 03:01-03:06Z, first takes all kept, no remakes; voice lengths, the video is 3.1 s
  longer): parachute EN 66.18 s / AR 69.73 s, dubaifountain EN 67.02 / AR 70.92, wingbend EN 67.66 / AR 71.44. ElevenLabs characters asked: EN 977 + 984 + 983, AR 745 +
  762 + 734 (2,944 + 2,241). Whisper small on the English voices: number formats only; check_ar_voice: no weak lines but the
  digit line 12 of dubaifountain (31%).
- AMERICAN SPELLING (found late, fixed before the scenes went out): the three English scripts had "metre", "litre", "colour"
  and "two-storey" (the series is American: "meters" 85 times in the doc, "liters"). The audio is the same, but the word
  has to change in FIVE places together: series/<kit>_lines.txt, the voice json (`lines[].text` and `words[].w`, timings
  untouched; sed on the raw file does it), the scene file's English anchor keys (METRES, LITRES, COLOUR: an English key
  matches the START of the spoken word, so it must follow the json), its TEXT labels and its T names. `grep -i
  "metre\|litre\|colour\|storey\|centre\|tyre\|grey"` over the lines and the scene BEFORE the voices are made. Commit
  4a15999 carries the change.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean, save/restore balanced in both
  languages, covers inside the grid crop; EN "PARACHUTE", "DUBAI FOUNTAIN", "AIRPLANE WING"; AR "الباراشوت", "نافورة دبي",
  "جناح الطيارة"):
  - parachute.py (sky, swing, size, open, land, history, bucket; 792 lines; a made-up canopy and a faceless jumper, no
    marks): the hook shows the canopy with a callout on the vent; swing: no hole, the air spills out one edge, then the
    other, and the canopy swings, then the hole opens, a stream leaves the top and it settles; size: a big hole and a fast
    jumper, then the hole shrinks to half a meter against ten meters; open: the snap-open jolt on a tall bar gauge
    (`meter()`, with a ghost mark of the first value); land: the same impact as a jump off a door-high wall; history:
    Leonardo's sheet, a balloon, a copy, a modern canopy; the tag is a bucket with a hole against a canopy with one.
  - dubaifountain.py (lake, nozzle, beat, sway, night, length, toe; 811 lines; a made-up skyline and a faceless crowd, no
    brand marks): lake: a water column above a thirty-floor tower (the whole show at the reveal and the closer); nozzle: an
    open pipe only gushes, then pressure and a narrow nozzle; beat: one jet, then a row switched by a computer; sway: stiff
    jets, then robots turn them; night: a dark lake, then lights and color projectors; length: the lake's length and the
    water hanging in the air; toe: a jet dances beside a shoe and never touches it. Helpers: `jet_up()`, `jet_arc()`,
    `jet()`, `night_bg()`, `tower()`, `crowd()`, `person_sil()`, `projector()`, `uw_light()`, `show()`.
  - wingbend.py (bend, flex, limit, proof, predict, flight, tests, window; 790 lines; a made-up plane, no maker or airline
    marks, no faces): bend: a wing in a test rig bent up as high as a two-story house, then it snaps; flex: the wing as a
    spring under a gust; limit: bent too far, then one and a half times the worst load for three seconds; proof: a storm
    nobody flies into, then a real wing bent in a giant rig until it breaks; predict: a computer predicts the break (2006);
    flight: the plane; tests: 7.4 m and 1.5 x; window: the wing waves. Helpers: `wing_shape()`, `wing()`, `tip_of()` (a
    wing bent along a curve), `rig_frame()`, `house()`, `gauge()`, `plane_front()`, `plane_side()`, `coil()`, `monitor()`,
    `snap_pieces()`.
  - Lessons: (1) A scene file of 800 lines does NOT fit one tool call: the first dubaifountain.py write was cut off at the
    output limit and never ran. Write the file in chunks (Write for the first part, then `cat >> file <<'EOF'` appends)
    and check the syntax after each. (2) Contact sheets caught: jets too thin to read (widths up), sway arrows on the
    captions (moved to y 1210), a stat chip on the crowd (y 650), a bracket drawn under the crowd (draw it after), an
    engine fan that looked like a car logo (now 14 thin blades), a plane seen from the front whose three round windows read
    as a FACE (now a windshield band and a cutaway seat with a passenger), a tag-set wing mostly clipped (root raised to y
    960, amplitude 100), a gauge on a chip, and a "3%" bracket that read as an "H" (a translucent gap, a leader line and
    the text at y 1222). (3) English anchors must come in the same order in both languages: out-of-order ones were
    skipped. (4) Round windows in a row, a three-pointed fan and similar shapes turn into "faces" and "logos" by accident:
    look at every first contact sheet for them.
- Produce (one slug per run, all three dispatched at 03:52Z on 4a15999; parachute run 46805788246, collect df85c04 04:14Z;
  dubaifountain 46805794895, collect 2bd860d 04:17Z; wingbend 46805801497, collect 8ed1eb5 04:24Z; 22, 25 and 33 minutes,
  of which each job's actions/checkout alone took 1-4 minutes now that media/ is 1.2 GB): parachute EN 69.3 s / AR 72.83,
  dubaifountain EN 70.13 / AR 74.03, wingbend EN 70.77 / AR 74.53; all -14.0 LUFS, peaks -1.9 to -2.1 dBFS, covers true;
  14.8 / 15.2, 17.4 / 18.0, 12.6 / 12.7 MB. QA sheets and covers looked at in both languages (the right picture under
  every beat; two frames of 134 looked at full size to check the small labels: fine). 134's English cover wraps "THE DUBAI
  FOUNTAIN" onto two lines, so the small "CONGRATS, YOU JUST BUILT" line sits over the crowd's feet: readable, not remade
  (the cover is frame 0, so a new one is a new produce run). Whisper small on the English mixes (report.json
  `mix_word_errors`): parachute 2/200 ("6 or 7 meters"), dubaifountain 3/193 ("30-floor", "80,000"), wingbend 1/204 ("3%"):
  number formats only.
- Pages: media/ is 1,195,201,515 bytes (1.20 GB) with 133-135. The Pages runs on 2bd860d (133 + 134; 04:17-04:23Z) and on
  8ed1eb5 (all three; run 46809682434, build 04:25-04:30Z, deploy 04:30-04:31Z) succeeded, so the site carries 1.20 GB.
  EVERY push to main starts a Pages run, even one with [skip ci] and even one outside media/ (the posts commit d08edfc
  started 46810575292), each about 6 minutes, and a newer push cancels the older run: only the newest one has to succeed.
  The next run retires 118-120 first (1.19 GB deployed tonight, 1.20 GB now).
- Posts (d08edfc, pushed 04:32:18Z WITH [skip ci], after the Pages run on 8ed1eb5 had succeeded; state/buffer-quota.json
  read first: English 2, Arabic 0, seen 21:39Z Dec 1, resets Dec 10 06:32:59Z / 08:15:09Z): posts/ep133-parachute.yml,
  ep134-dubaifountain.yml, ep135-wingbend.yml, each `date: 2026-12-03`,
  `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`, `studio: 1`; EN at 21:30Z Dec 3 / 00:00Z / 02:30Z Dec 4, AR
  at.default 17:00Z / 20:00Z / 23:00Z, at.tiktok 20:30Z / 23:30Z / 02:30Z Dec 4; titles "Why Does a Parachute Have a Hole in
  the Top? 🪂", "How Does the Dubai Fountain Dance? ⛲", "Why Does an Airplane Wing Bend? ✈️"; `next:` parachute -> fountain
  -> wing -> "a tube that puts stripes in toothpaste 🪥" (136); capcheck2.py: all 18 captions OK; no other post file uses
  these slots (scanned posts/*.yml for Dec 3-5).
  RESULT: no posting run started (the push carried [skip ci]: the Actions list shows only the Pages run 46810575292 on
  d08edfc) and no state/ep133-135.json exists, so the English Instagram + TikTok of 133-135 are NOT on Buffer, like 131-132
  (state/ep131-132.json have no targets); Arabic Instagram + TikTok and every YouTube target stay on hold (`studio: 1`:
  the main chat uploads 133-135 in Studio); English 2 / Arabic 0 unchanged (nothing read, nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-135 (nor 136 on, nor the show's sm11) before Dec
  10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/ and
  posts/); he is told first in the message. (2) 131-135 do NOT have en.instagram / en.tiktok on hold, so post.py would try
  them on any posting run: with 2 requests left a run only spends them on channel reads, and once a queue place is free it
  would try 131, get "allowance used up" and count one of its 3 tries. If a posting run is expected before Dec 10, put
  en.instagram and en.tiktok of 131-135 on hold first. (3) THE RUNS OF DEC 2 (136-141) find English at 2 as well: push their
  posts with [skip ci], dispatch nothing, say so first in the owner message. (4) When English requests are back: move the
  `at:` of the waiting posts to free future slots BEFORE the run (post.py turns a past `at:` into now + 2 min, so several
  posts would go out together and the `next:` chain would be out of order).

## Dec 2 2026 (midday run, 11:23 PT): 136 the toothpaste stripes, 137 the long plug pin, 138 the side mirror (STYLE v4, Saudi-dialect Arabic; post Fri Dec 4 PT morning)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 136-138 cannot go on Buffer
  (the same wall as 131-135); nothing was dispatched (no status, no metrics, no post run) and the post files went up with
  [skip ci].**
- TODAY Wed Dec 2 PT (`TZ=America/Los_Angeles date`; the run began 11:23 PT = 19:23Z), TOMORROW Thu Dec 3 PT is full (130-135: the
  midday run of Dec 1 took its first three slots, the evening run its last three), so 136-138 take Friday's first three
  slots, as the evening run of Dec 1 set out: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 4), AR Instagram
  00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z; 6 h after
  135's 18:30 PT Thu). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push. YouTube verified:
  all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the evening run of Dec 2, builds 139-141; 138's line 10 promises 139, the little switch on a ceiling fan):
  Fri Dec 4 PT EN 13:30 / 16:00 / 18:30 (21:30Z Dec 4 / 00:00Z Dec 5 / 02:30Z Dec 5), AR Instagram 09:00 / 12:00 / 15:00
  (17:00Z / 20:00Z / 23:00Z), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z / 02:30Z Dec 5; 6 h after 138's 06:30 PT, then
  3 h apart). Verify every one with `TZ=America/Los_Angeles date -d` before writing it.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads). By
  the state files (last written Dec 1 21:39Z) the English Instagram + TikTok of 118-130 are scheduled at their slots (124-129
  today, 130 on Dec 3 14:00Z); 131-132 have no targets; not re-read from Buffer.
- Pages: retired 118-120 (English sent Dec 1 14:00Z / 16:30Z / 19:00Z, Arabic due Dec 1 and not requeueable before Dec 10, Studio
  uploads in youtube/ledger.json at 05:39Z / 05:45Z Dec 1; 56fa2722 with [skip ci], because a commit touching media/ starts a
  posting run): media/ 1.2 GB -> 1.1 GB before 136-138 (the result with them is under Pages below). Next: 121-123, once their Studio
  uploads are in youtube/ledger.json (121 is in it: check 122 and 123 first).
- LINEUP: 136-138 taken (pushed first, 50594fe1); 146 the highlighter, 147 the bathroom scale and 148 sticky tape that flashes
  X-rays appended; ten entries ahead (139-148: 139 the ceiling fan switch, 140 dimmed cabin lights, 141 contrails, 142 the
  stethoscope, 143 the baby-scan gel, 144 the carbon monoxide alarm, 145 the hearing-aid whistle, 146-148 as above).
- Scripts (ad9241f4): EN 204 / 206 / 201 words (reading grade 2.7 / 2.9 / 2.9), AR 138 / 138 / 138 (white Saudi dialect);
  check_plain OK; check_hook passes (EN hooks 3.5 / 3.6 / 3.3 s with the problem told by 8.5 / 8.2 / 8.2 s; AR hooks 4.0 /
  3.4 / 3.9 s by 8.8 / 7.3 / 8.4 s). Facts: 136 (the LINEUP note: no wall inside the tube, a thick paste does not swirl, colors
  filled side by side like pizza slices, the 1950s pipe in the neck with holes, a patent filed in 1955, one chamber today);
  137 (BS 1363: the long earth pin opens the shutters and links a metal case to the ground so a fuse melts; a fuse must match
  its wire, a fuse per plug after World War Two; sleeved pins since 1984; the plug began in 1947 and is used from Ireland
  to Saudi Arabia); 138 (a flat mirror shows a thin slice, a curved one much more but smaller, the brain reads small as far;
  FMVSS 111: the US driver's mirror must be flat; Europe does not require the "closer than they appear" warning). WebSearch
  returns titles only here, so the figures come from the LINEUP notes' sources.
- AN ARABIC "YEARS AGO" LINE IS A SUM: plugpin AR line 12 first said "قبل سبعين سنة" for 1947, which is 79 years ago on Dec 2
  2026: now "قبل ثمانين سنة" (127aef27 script, voice remade with force=true, run 8b5d8020; the scene's KEYS, EMPH and L followed).
  Toothpaste says "قبل سبعين سنة" for 1955 (71 years: fine). Work out every "N years ago" from the date of the run.
- Voices (one voice run per kit, first takes kept except the plugpin Arabic remake above; voice lengths, the video is 3.1 s
  longer): toothpaste EN 69.30 s / AR 69.16 s, plugpin EN 70.27 / AR 72.02, sidemirror EN 69.08 / AR 73.60. ElevenLabs
  characters asked: EN 1,085 + 1,049 + 1,061, AR 771 + 795 + 781 (+ 795 for the remake). Whisper small on the English voices:
  toothpaste 6/204 ("ketchup" heard "catch up", "stripes" "stripe", "we are" "we're"), plugpin 2/206 ("two" "ii", "three"
  "3"), sidemirror 0/201; check_ar_voice: no weak lines (max 12% / 13% / 9%).
- WHISPER IS NOT IN A FRESH CLOUD SESSION: check_en_voice.py and check_ar_voice.py crash with "small-encoder.int8.onnx failed:
  File doesn't exist". Fetch it first (609 MB, about 45 s through the GitHub allowlist): `mkdir -p /home/claude/tts/asr && cd
  /home/claude/tts/asr && curl -fL -o w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/
  sherpa-onnx-whisper-small.tar.bz2 && tar xjf w.tar.bz2 && rm w.tar.bz2`.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean, save/restore balanced in both
  languages, covers inside the grid crop; EN "STRIPED TOOTHPASTE TUBE", "THREE-PIN PLUG", "SIDE MIRROR"; AR "معجون أسنان
  بخطوط", "فيشة ثلاثية", "مراية جانبية"):
  - toothpaste.py (tube, thick, squeeze, factory, pipe, done, patent, bath; 885 lines; a made-up tube, no brand marks, no
    faces): `tube()` (a striped tube with a squeeze `sq`), `ribbon()`, `lens()` on the line where red meets white, `brush()`;
    thick: thin liquid mixes and thick paste stays put; squeeze: a bag of ketchup and mayo; factory: filled side by side
    like pizza slices; pipe: the cutaway of the neck (white paste up the pipe, color in through holes); patent: 1955 and
    one chamber; bath: the family argument about squeezing.
  - plugpin.py (plug, shutter, toaster, fuses, slip, done, map, floor; 1,143 lines; a made-up plug, nothing but the plug in
    a socket, no hands, no faces): `plug_side()` (seam, grip ridges, sleeves, power dots UNDER the sleeves, a bare glow on
    the power pin only), `socket_cut()` with shutters that open for the long pin, `toaster()`, `fuse()`, `lamp()`,
    `kettle()`, `house()`, `plug_front()`, `plug_box()`, `foot_side()` (hover, then stomp, the burst drawn first), `ll()` + GB /
    IE / SA coastlines from lon/lat for the map; the closer shows the plug going in, then the plug itself.
  - sidemirror.py (mirror, curve, brain, both, blind, done, law, park; 892 lines; made-up cars, no brand marks, no faces):
    `mirror_glass()` (flat or convex, cars, the warning text on the glass), `road_top()`, `car_top()`, `rear_car()`, `wedge()`
    (the view cone), `mirror_td()` (a mirror from above, flat or bent), `eye()`, `spoon()`, `brain()`; curve: a thin slice
    against a wide view; blind: the hatched zone beside the car and the glance over the shoulder; law: the US flat driver's
    mirror, a mirror with the warning and the EU one without; park: seven check dots and the beeping bar.
  - Lessons: (1) A plastic body in white-grey blooms to a white blob under the look-3 finish: use a mid-tone gradient and
    draw a seam and ridges on it. (2) Draw anything that sits on a part (current dots on a pin) BEFORE the part. (3) Blobs do not
    read as countries: build the coastline from lon/lat points with `ll()`. (4) A foot needs a hover, then a stomp, and the
    burst goes under it. (5) A stat set with three mirrors needs room under its chip (sidemirror's `law` set: first mirror
    at y 840 under the chip at 640, labels at y 1264, captions start near y 1330). (6) The first contact sheet of a scene
    this size found layout only, no crash: look at it before the sweep.
- Produce (ONE run for all three kits this time: `only=ep136-toothpaste,ep137-plugpin,ep138-sidemirror`, langs en,ar,
  dispatched 20:37Z on 542e6cf5, run 46965313133; the three make jobs ran side by side: sidemirror 13.5 min, toothpaste
  15.5, plugpin 18.2 (the slowest sets the time), collect f13cb9f6 at 20:58Z; 22 minutes in all, against 22-33 minutes
  EACH for three one-slug runs the night before, and one collect commit instead of three): toothpaste EN 72.4 s / AR
  72.27, plugpin EN 73.37 / AR 75.1, sidemirror EN 72.17 / AR 76.7; all -14.0 LUFS, peaks -1.9 to -2.1 dBFS, covers true;
  11.7 / 11.3, 12.3 / 12.1, 12.5 / 12.5 MB. QA sheets and all six covers looked at in both languages (the right picture
  under every beat, no overlaps). Whisper small on the English mixes (report.json `mix_word_errors`): toothpaste 2/204
  ("we are" heard "we're"), plugpin 2/206 ("waits" heard "weights", "World War Two" written "II"), sidemirror 2/201
  ("beeping" heard "beep bin"): none is a defect of the voice.
- Pages: media/ is 1,197,212,617 bytes (1.20 GB) with 136-138 (1.1 GB after retiring 118-120). The Pages run on f13cb9f6 (the
  collect commit; run 46969339061, build 20:59-21:03Z, deploy 21:03-21:04Z) succeeded, so the site carries 136-138 (a second
  run on f13cb9f6, 46969335587, was cancelled by it: collect POSTs a Pages build AND its push starts one). The posts commit
  f00985bd started another (46970479781). Next retirement: 121-123, once their Studio uploads are in youtube/ledger.json
  (121 is in it: check 122 and 123 first).
- Posts (f00985bd, pushed 21:05:14Z WITH [skip ci], after the Pages run on f13cb9f6 had succeeded; state/buffer-quota.json
  read first: English 2, Arabic 0, seen 21:39Z Dec 1, resets Dec 10 06:32:59Z / 08:15:09Z): posts/ep136-toothpaste.yml,
  ep137-plugpin.yml, ep138-sidemirror.yml, each `date: 2026-12-04`,
  `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`, `studio: 1`; EN at 14:00Z / 16:30Z / 19:00Z Dec 4, AR
  at.default 08:00Z / 11:00Z / 14:00Z, at.tiktok 08:30Z / 11:30Z / 14:30Z; titles "Why Don't Striped Toothpaste Colors Mix?
  🪥", "Why Is One Pin on a Plug Longer? 🔌", "Why Does Your Side Mirror Shrink the Road? 🚗"; `next:` toothpaste -> plug ->
  mirror -> "the little switch on a ceiling fan 🌀" (139); capcheck3.py: BAD 0 on all 18 captions; no other post file uses
  these slots (scanned posts/*.yml for Dec 4-5; every `at:` turned back into PT once more before the push).
  RESULT: no posting run started (the push carried [skip ci]: the Actions list shows only the Pages run 46970479781 on
  f00985bd) and no state/ep136-138.json exists, so the English Instagram + TikTok of 136-138 are NOT on Buffer, like
  131-135 (state/ep131-132.json have no targets, 133-135 have no state files); Arabic Instagram + TikTok and every YouTube
  target stay on hold (`studio: 1`: the main chat uploads 136-138 in Studio); English 2 / Arabic 0 unchanged (nothing read,
  nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-138 (nor 139 on, nor the show's sm11) before
  Dec 10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/
  and posts/); he is told first in the message. (2) 131-138 do NOT have en.instagram / en.tiktok on hold, so post.py would
  try them on any posting run: with 2 requests left a run only spends them on channel reads, and once a queue place is free
  it would try 131, get "allowance used up" and count one of its 3 tries. If a posting run is expected before Dec 10, put
  en.instagram and en.tiktok of 131-138 on hold first. (3) THE EVENING RUN OF DEC 2 (139-141) finds English at 2 as well:
  push its posts with [skip ci], dispatch nothing, say so first in the owner message. (4) When English requests are back:
  move the `at:` of the waiting posts to free future slots BEFORE the run (post.py turns a past `at:` into now + 2 min, so
  several posts would go out together and the `next:` chain would be out of order).
- THE HANDOFF DOC IN THE PROJECT IS BIG AND GUARDED: `project_read` of claude/build-it-series-handoff.md returns all of it
  inline (about 265 KB, roughly 70K tokens) and saves no file, and `project_write` (even with `local_path`) is REFUSED
  unless a `project_read` of the current text is in THIS conversation: a compaction drops it. So: make the entry first
  (the text is in the session transcript JSONL, or the previous `project_read`), do the doc LAST after the owner message,
  and read + write back to back. The doc keeps the newest entry on top, right under the "## Daily production log" line,
  and its title line carries an "updated" stamp.

## Dec 2 2026 (show run, 13:17 PT): Survival Mode 12 "You vs Your Phone" (sm12) for Thu Dec 3; the second show episode made only of STYLE v4 builds
- TODAY Wed Dec 2 PT, TOMORROW Thu Dec 3 PT. Run 13:17-14:06 PT; hand-off done 14:03 PT (main f5f8dd3, `show` branch a7d389a).
- Step 0. No `tools.yml cmd=status` dispatch (the Nov 29 rule). state/buffer-quota.json: English 2, Arabic 0 (seen 21:39Z Dec 1), both reset
  about Dec 10 (06:33Z / 08:15Z); nothing in this run spent a request. `yt_desk.py check` at 14:03 PT: nothing overdue. list_triggers at
  14:04 PT: the main chat's afternoon round is set for 00:45Z Dec 3 (16:45 PT today), its evening round for 05:30Z (21:30 PT). The ledger
  shows the main chat uploaded sm11 at 16:53-17:00 PT on Dec 1 (ids in the project doc); posts/sm11.yml still holds all six targets.
- Pick: touchscreen (125), GPS (126), tap to pay (129), undersea cable (128): four STYLE v4 builds, Miles in English and Mansour in Arabic, so
  one calm voice runs through each cut. Idea: FOUR THINGS YOUR PHONE DOES FOR YOU IN ONE DAY, "No touchscreen. No GPS. No tap to pay."
  (بدون شاشة لمس. بدون جي بي إس. بدون دفع بالتقريب.), the undersea cable is the surprise of level 4. Order = the day: tap, find, pay, call.
  Worlds YOUR HAND / SPACE / THE SHOP / THE SEA FLOOR (يدك / الفضاء / المحل / قاع البحر); bosses THE GLASS / THE CLOCK / THE THIEF / THE
  OCEAN (الزجاج / الساعة / السارق / المحيط); stamps A SAUSAGE / LOST / NO BATTERY / THE DEEP (سجق / ضايع / بدون بطارية / العمق); joke row
  `TIMES YOUR CALL FROZE 0` (كم مرة علقت مكالمتك؟); line 8 "nobody's call froze mid-sentence. Not even across an ocean." (the sea cable's
  own joke). Chips only from the builds' scripts (2 fingers, 1 chip, 2010 sausages; 30 satellites, 300 m, 4 satellites; 1/2 s, 1 new code,
  1997 Hong Kong trains / "30 years" in Arabic; 99%, 16 h for 98 words in 1858, 1 wire carries power).
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 768 characters / 149 words, AR 604 characters / 106 words in Mansour's white Saudi dialect.
  check_plain OK; check_en_voice and check_ar_voice passed. Closing lines reused (`survivalpromov4` / `survivalpromov5`): this episode cost
  1,372 voice characters (EN 768 + AR 604, no retakes), one voice run (e04ecef). LESSON: a fresh session has no Whisper small; fetching it
  takes a couple of minutes, and the checks fail with "small-encoder.int8.onnx doesn't exist" until the extraction has finished.
- Icons: three new ones in kit/show/layout.py (`icon_phone`, `icon_pin`, `icon_card`), looked at on a test sheet at the cold-open size BEFORE
  the long render (the sm11 lesson held: no blob this time).
- Shots (flash + thumbnail), picked from contact sheets of both languages: touchscreen 2.2 / still 2.8 (the sausage lands on the screen and a
  ripple opens; the default 6.9 s is a plain glass slab), gps 3.8 / 4.2 (the satellites and their clocks above the phone; they arrive 0.6 s
  later in Arabic and both are there from 3.6 s; the default 5.7 s has a red X), tappay 7.4 / 7.8 (the card with the battery AND the plug
  crossed out; the Arabic build crosses the plug about a second after the English one, both done by 7.3 s), seacable 5.7 / 6.0 (the deep
  trench with the depth arrow, cable lights, city and ship; no envelope yet). The 25-frame flash windows were looked at in both languages.
- LESSON, chip labels: the first labels were long ("OF IT RUNS UNDER THE SEA", "NEW SECRET CODE EACH TIME") and the clear panel shrank them to
  tiny text. Shortened to about 20 characters ("GOES UNDER THE SEA", "NEW CODE EACH TIME"). The Arabic "سنة على قطارات هونغ كونغ" is still
  the smallest label on screen, legible at full size.
- Cuts (QA): English full 4:51.0 (-14.0 LUFS, true peak -1.1 dBFS: under the limit, but only just; 87.8 MB from the mux, 82.2 MB after the
  copy re-encode at crf 22; chapters 0:00 0:12 1:17 2:22 3:21 4:28), short 1:27.3 (-14.0, -2.0, 26.3 MB at crf 21); Arabic full 4:59.3
  (-14.0, -2.1, 78.9 MB at crf 22; chapters 0:00 0:15 1:22 2:26 3:29 4:35), short 1:33.4 (-14.0, -2.2, 26.7 MB). Looked at: the cards, the
  flashes and the thumbnails before the long render, then frames pulled from the four FINAL files (every 5 s from the full cuts, every 3 s
  from the shorts, plus full-size frames of the clear panels, the results cards and the end cards): words readable, Arabic right to left,
  the right boss on each level, the subscribe pill on the last frame, the YouTube card on both shorts. (The clear panel pops its three chips
  in one after another over about 1.5 s: a frame taken in the first second shows one or two. That is by design, not a missing chip.)
  Render on 2 CPUs: both full cuts side by side 453 s and 462 s of frames, the two shorts 171 s and 183 s, 13:44-14:00 PT in all.
- Hand-off: media/sm12-en.mp4 + media/sm12-ar.mp4, posts/sm12.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm12.yml (date 2026-12-03), on main with [skip ci] (no posting run, no Buffer
  request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short 12:15 on Thu Dec 3
  (it also printed "push negotiation failed; proceeding anyway" and pushed). sheet.json, both full cuts, both thumbnails and both shorts answer
  200 with the right sizes. The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's easy dialect; the Arabic TikTok text
  has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm12's TikTok + Instagram
  shorts stay on hold in posts/sm12.yml (its header says so), like sm11's; a release now would only spend the last 2 requests. The owner's call:
  upgrade Buffer's API, or post media/sm11-*.mp4 and media/sm12-*.mp4 by hand (captions in posts/), or wait for the reset. YouTube is not
  affected. The next show run: do not dispatch status, and expect the same for sm13.
- Stock after sm12 (stock.py): the Mansour group lists 26 builds, 25 without hagiasophia. Free at the next run: taipei, petronas, chairlift,
  resurfacer, eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all posted), offside (121), popcorn
  (123), blackbox (124), golfball (127) (posts today afternoon), halo, velcro, manhole (130-132, post Thu Dec 3 morning), parachute, dubaifountain,
  wingbend (133-135, post Thu Dec 3 afternoon). NOT free yet: toothpaste, plugpin, sidemirror (136-138 post Fri Dec 4, the day sm13 posts).
  Ideas still stand: the wind (taipei, petronas, eastgate, bahrainwtc), crossings (harbourbridge, akashi, chairlift), the factory (sodacan,
  floatglass, towercrane + one).
- Project doc claude/build-it-4-minute-show.md updated (status row 12, row 11's YouTube links from the ledger, two build lessons).

## Dec 2 2026 (evening run, 18:37 PT): 139 the ceiling fan switch, 140 dimmed cabin lights, 141 contrails (STYLE v4, Saudi-dialect Arabic; post Fri Dec 4 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 139-141 cannot go on
  Buffer (the same wall as 131-138); nothing was dispatched (no status, no metrics, no post run) and the post files went up
  with [skip ci].**
- TODAY Wed Dec 2 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 3), TOMORROW Thu Dec 3 PT is full
  (130-135), and Friday's first three slots hold 136-138 (the midday run), so 139-141 take Friday's last three: EN 13:30 /
  16:00 / 18:30 PT (21:30Z Dec 4 / 00:00Z Dec 5 / 02:30Z Dec 5), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z /
  23:00Z Dec 4), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z Dec 4 / 02:30Z Dec 5; 6 h after 138's 06:30 PT, then 3 h
  apart). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push. YouTube verified: all three
  hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0). `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]` as in 130-138: English Instagram + TikTok are NOT held, so post.py leaves them waiting like 131-138.
  NEXT FREE SLOTS (the midday run of Dec 3, builds 142-144; 141's line 10 promises 142, a stethoscope): Fri Dec 4 PT is full
  (136-141), so Sat Dec 5 PT's first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 5), AR Instagram 00:00 /
  03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z; 6 h after 141's
  18:30 PT Fri). The evening run of Dec 3 takes Saturday's last three (EN 13:30 / 16:00 / 18:30 PT = 21:30Z Dec 5 / 00:00Z
  Dec 6 / 02:30Z Dec 6, AR Instagram 17:00Z / 20:00Z / 23:00Z Dec 5, AR TikTok 20:30Z / 23:30Z Dec 5 / 02:30Z Dec 6). Verify
  every one with `TZ=America/Los_Angeles date -d` before writing it.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads). By
  the state files (last written Dec 1 21:39Z) the English Instagram + TikTok of 124-129 were scheduled at slots that have
  passed (Dec 2 14:00Z - Dec 3 02:30Z) and 130's waits for Dec 3 14:00Z; not re-read from Buffer. Entry in claude/build-it-performance.md (no new numbers).
- Pages: retired 121-123 (English sent Dec 1 21:30Z / Dec 2 00:00Z / 02:30Z, Arabic due Dec 1 and not requeueable before Dec
  10, Studio uploads in youtube/ledger.json; f44316bd with [skip ci], because a commit touching media/ starts a posting run):
  media/ 1,250,158,008 bytes (1.25 GB, with sm12) -> 1,175,698,899 (1.18 GB) before 139-141 (the result with them is under
  Pages below). The last Pages run that succeeded before the produce was 0dbef12f at 1.25 GB (03:06Z). Next: 124-129 (all
  twelve Studio uploads are in the ledger; the English slots passed Dec 2 14:00Z - Dec 3 02:30Z; keep the one-day lag, so
  124-126 first at the midday run of Dec 3).
- OTHER CHATS PUSH TO MAIN ALL EVENING (darija voice, lesson 41 tts, higgsfield hourly runner: a push every 2-6 minutes from
  03:24Z), and each push starts a Pages run that cancels the one before it (ten runs were cancelled between 03:24Z and 03:43Z; the
  one on 2ea49527, 03:46-03:51Z, got through; the next twelve were cancelled until 04:13Z). Only the newest run has to succeed: wait for a Pages run on a commit that contains yours (any later commit does),
  do not wait for one on your own sha.
- LINEUP (8ea95eb2, pushed first): 139-141 taken; 149 the dash cam that never runs out of space, 150 shampoo and oil, 151 the
  bicycle chain appended from the owner chat's Dec 2 18:20 notes in higgsfield/ideas.md; ten entries ahead (142-151: 142 the
  stethoscope, 143 the baby-scan gel, 144 the carbon monoxide alarm, 145 the hearing-aid whistle, 146 the highlighter, 147
  the bathroom scale, 148 sticky tape that flashes X-rays, 149-151 as above).
- Scripts (e367e22c): EN 204 / 202 / 206 words at the start (contrail then cut to 191, see below), AR 137 / 137 / 139 (white
  Saudi dialect); check_plain OK; check_hook passes. Facts: 139 the ceiling fan (US Department of Energy: a fan cools people
  and not the room, moving air takes heat off the skin, the switch turns the motor the other way, counterclockwise blows air
  down in summer and clockwise on low lifts it in winter, about 4 F higher thermostat with the fan on, turn it off when you
  leave); 140 dimmed cabin (eyes need about 20 to 30 minutes to see best in the dark, Scientific American; in a rare night
  evacuation the eyes already have a head start; exit signs and floor lights glow and show best in a dim cabin, AFAR and
  pilot Patrick Smith; the lights go low only for take-off and landing; no "critical eleven minutes", nothing about a crash);
  141 contrails (FAA and Met Office pages: burning jet fuel makes water vapor, the air at cruise height is far below
  freezing, the vapor freezes onto soot, the line is a thin cloud of ice; in dry air the ice turns back into vapor and the
  line fades in seconds, in humid air it stays for hours and spreads; trials in which pilots flew about 300 m higher or
  lower formed far fewer lines (Air France's Sep 2026 report and arXiv 2603.06909, 1,000 ft converted); at ten kilometers
  the air is that wet only five to ten percent of the time (Popular Science); the sources: higgsfield/ideas.md, the entry that starts
  "Why planes leave white lines in the sky, the contrail"). WebSearch returns titles only here, so the figures come from the LINEUP notes' and ideas.md sources.
- Voices (one voice run per kit at 02:55-02:56Z, first takes kept except contrail English; voice lengths, the video is 3.1 s
  longer): fanswitch EN 67.96 s / AR 71.07, cabinlights EN 63.75 / AR 69.64, contrail EN 70.36 / AR 73.90. CONTRAIL ENGLISH
  WAS REMADE: the first take was 74.8 s (the video would be 77.9 s, inside the 78.5 s gate but over the 70 s aim), so 206 words
  became 191 (7f5a4a67) and the voice was made again at 03:06Z (0dbef12f): never speed a voice up. ElevenLabs characters
  asked: EN 1,035 + 1,017 + 1,002 (+ 1,080 for the contrail first take), AR 752 + 780 + 772 (4,134 + 2,304). Whisper small on
  the English voices: number formats and one small mishearing (fanswitch 3/204, line 14 "climbed a" heard "climb to";
  cabinlights 7/204 and contrail 7/191: "20 to 30", "300 meters", "5 to 10%"); check_ar_voice: no weak lines in any of the
  three.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean, save/restore balanced in both
  languages, covers inside the grid crop; EN "CEILING FAN", "DIMMED CABIN", "CONTRAIL"; AR "مروحة السقف", "كابينة خافتة", "خط الطيارة"; the
  covers read CEILING FAN / مروحة سقف, DIMMED AIRPLANE CABIN / كابينة طيارة خافتة, CONTRAIL / خط الطيارة الأبيض):
  - fanswitch.py (room, skin, winter, bill, leave, switch, tag; 740 lines; a made-up living room, a faceless person, no
    brand): room: the fan spins and the wall thermostat does not move (hook, break1, cta, the closer for the cover); skin: a
    tilted blade throws a breeze on a person and the heat lifts off the skin; winter: warm air sits at the ceiling, a cold
    draft, the switch slides, the blades turn the other way and the warm air rolls down the walls; bill: an empty room and a
    power meter, then the thermostat goes up (75 to 79 F, 24 to 26 C in the Arabic) and the air conditioner works less;
    leave: the person walks out and the fan spins on, then the wall switch flips; switch: summer panel (air down) against
    winter panel (air up) and the "4 F higher" card; tag: a person on a wobbling stool reaching for the switch. Helpers:
    `ceiling_fan()` (blades, motor, a lever), `thermostat()`, `wall_switch()`, `stream()`, `air_curve()`, `flow_dots()`,
    `meter()`, `mini_room()`, `stool()`.
  - cabinlights.py (cabin, eyes, flight; 512 lines; a side-view cabin cut-away with cartoon passengers, no airline mark, no
    face, nothing about an accident): cabin: bright, then dimmed on purpose (hook, break1), you are just sitting (break2),
    a rare night exit with the eyes already ahead (fix2), exit signs and floor lights that glow (break3, fix3), the dimmed
    cabin for the cover, the neighbor's bright phone in the tag; eyes: a big eye steps from bright light into the dark and
    sees nothing at first (fix1), two runners with the dim cabin's eye ahead (reveal), a 20 to 30 minute ring timer (stat);
    flight: a plane on its arc, dim only at take-off and landing (break4, fix4). Helpers: `cabin_glow()` (the dimming),
    `big_eye()`, `plane_side()`, `arc_point()`.
  - contrail.py (sky, engine, ice, air; 772 lines; made-up planes, no airline marks, no faces): sky: two planes, one line
    gone in seconds and one that stays; the invisible vapor; a wet band with a 300 m climb and a ruler; dry against humid
    zones in the reveal; a golden-hour sky with a weather card as the tag; engine: a jet engine cut-away with fuel drops and
    water droplets; ice: a thermometer at minus 40, soot and vapor dots turning into a crystal and a zoom out to a cloud
    of crystals; air: dry and humid panels, then a 100-square grid (5 wet squares against 10). Helpers: `trail()` (soft
    radial-gradient puffs, a shade pass then a white pass), `jet()`, `sky_bg()`, `wet_band()`, `crystal()`, `soot()`,
    `thermometer()`, `vapor_ghost()`.
  - Lessons: (1) bik/cover._shade darkens the top 520 px of a cover (ink 0.62 to 0) and the bottom from y 1060, so a WHITE
    object in the top 450 px comes out grey on the cover: the contrail sun did, and was moved to (180, 470) (look at both
    covers before the sweep: `make_cover.py` must say "inside the grid crop", and say nothing about grey). (2) A trail drawn
    from soft puffs reads only when thick, opaque and big: the first pass was too faint on the bright sky; a wet band needs
    alpha 0.62 with dashed white edges; a ruler on bright sky needs a dark outline; side-by-side panels on a bright sky wash
    out unless they are dark. (3) A "?" must be drawn after the chip it sits on; drops thrown out of a macro scene fly above
    the HUD unless the scene is clipped (`c.clipRect(R(0,150,W,1100))`). (4) When the Arabic order of two beats differs from
    the English (the ice froze before the vapor), add an anchor (`T["macro0"]`) instead of a fallback fraction. (5)
    tools/check_keys.py still crashes (AttributeError: 'Captions' object has no attribute 'find'): v2_check's "anchors: all
    found" does the job. (6) A hung apt step cost a run: see Produce.
- Produce (TWO runs, because one make job hung): run 47029751756 (dispatched 03:42:53Z on f44316bd for all three kits, langs
  en,ar): the fanswitch and cabinlights make jobs finished in about 11 minutes (video done in 323 s per language), but the
  contrail job sat on the first step after checkout, "ffmpeg and the libraries Skia needs" (an apt-get that takes 15-40 s
  every other time), for 15 minutes; job logs are not readable while a job runs (404), and `make` has timeout-minutes 170,
  so collect, which needs every make job, would have waited for hours. At 03:59:47Z a second run for the contrail alone
  was dispatched (47031875143, `only=ep141-contrail`, langs en,ar; its apt step took the normal time) and at 04:03:58Z the
  first run was cancelled (`gh api -X POST repos/falak-labs/test/actions/runs/<id>/cancel`): collect has `if: always()`,
  so it still ran and saved the two finished builds (ad13b532 at 04:07Z; the run's conclusion is "cancelled", collect
  "success"). The contrail run: video done in 449 s (EN) and 472 s (AR), make job 17 minutes, collect 6058b050 at 04:27Z.
  LESSON: a make job still on its first steps after 5 minutes is hung: dispatch that slug alone at once (a second run in
  parallel costs nothing) and cancel the stuck run when the other jobs are done. Results: fanswitch EN 71.07 s / AR
  74.17, cabinlights EN 66.87 / AR 72.73, contrail EN 73.47 / AR 77.0; all -14.0 LUFS, peaks -1.7 to -2.1 dBFS, covers true;
  12.5 / 12.4, 10.7 / 11.2, 13.2 / 13.1 MB. QA sheets and all six covers looked at in both languages (the right picture
  under every beat, no overlaps; the contrail sun on the covers is a pale disc with a halo, acceptable). Whisper small on
  the English mixes (report.json `mix_word_errors`): fanswitch 0/204, cabinlights 3/204 (line 4 "are" heard "were", line 10
  "lines" heard "line's", "20 to 30"), contrail 3/191 ("300 meters", "5 to 10%"): number formats and small mishearings,
  not defects of the voice. The contrail video shows a thermometer at -40 C (the LINEUP figure); the script says only "far
  below freezing" because no page read by the runs gives -40 (higgsfield/ideas.md): the English and Arabic post texts of
  141 leave -40 out too. It is the usual textbook figure; if the owner objects, it is the thermometer label in `ice`.
- Pages: media/ is 1,248,768,897 bytes (1.25 GB) with 139-141 (1.18 GB after retiring 121-123; 1,222,498,788 with 139-140
  alone): the size it had before tonight's retirement (sm12 arrived during the day). The Pages run on e4263f27 (04:13:58-
  04:20:05Z) already carried 139-140, and the run on 6058b050 (the last collect commit; run 47035398984, build 04:27:32Z,
  deploy done 04:32:17Z) succeeded, so the site carries all three. The posts commit 910414a2 started another. Other chats'
  pushes cancelled every run between them (a run needs about 5 minutes without a newer push). Next retirement: 124-129 (all
  twelve Studio uploads are in youtube/ledger.json; the English slots passed Dec 2 14:00Z - Dec 3 02:30Z; keep the one-day
  lag: 124-126 at the midday run of Dec 3).
- Posts (910414a2, pushed 04:33:58Z WITH [skip ci], after the Pages run on 6058b050 had succeeded; state/buffer-quota.json
  read first: English 2, Arabic 0, seen Dec 1 21:39Z, resets Dec 10 06:32:59Z / 08:15:09Z): posts/ep139-fanswitch.yml,
  ep140-cabinlights.yml, ep141-contrail.yml, each `date: 2026-12-04`, `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]`, `studio: 1`; EN at 21:30Z Dec 4 / 00:00Z / 02:30Z Dec 5, AR at.default 17:00Z / 20:00Z / 23:00Z Dec 4,
  at.tiktok 20:30Z / 23:30Z Dec 4 / 02:30Z Dec 5; titles "What Is the Little Switch on a Ceiling Fan For? 🌀", "Why Do Planes
  Dim the Cabin Lights Before Take-Off? ✈️", "Why Do Planes Leave White Lines in the Sky? ✈️"; `next:` fan -> cabin -> contrail ->
  "a stethoscope 🩺" (142); capcheck4.py: all 18 captions OK; no other post file uses these slots (scanned posts/*.yml for Dec
  4-6: no clash within 20 minutes in any lane, EN 136-141 and both Arabic lanes run in order). The English SEO texts carry no
  "Facts as given by ..." line (136-138 have none either).
  RESULT: no posting run started (the push carried [skip ci]: the Actions list shows only the Pages run on 910414a2) and no
  state/ep139-141.json exists, so the English Instagram + TikTok of 139-141 are NOT on Buffer, like 131-138; Arabic
  Instagram + TikTok and every YouTube target stay on hold (`studio: 1`: the main chat uploads 139-141 in Studio); English 2 /
  Arabic 0 unchanged (nothing read, nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-141 (nor 142 on, nor the show's sm11 and sm12)
  before Dec 10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in
  media/ and posts/); he is told first in the message. (2) 131-141 do NOT have en.instagram / en.tiktok on hold, so post.py
  would try them on any posting run: with 2 requests left a run only spends them on channel reads, and once a queue place
  is free it would try 131, get "allowance used up" and count one of its 3 tries. If a posting run is expected before Dec
  10, put en.instagram and en.tiktok of 131-141 on hold first. (3) THE MIDDAY RUN OF DEC 3 (142-144) finds English at 2 as
  well: push its posts with [skip ci], dispatch nothing, say so first in the owner message. (4) When English requests are
  back: move the `at:` of the waiting posts to free future slots BEFORE the run (post.py turns a past `at:` into now + 2
  min, so several posts would go out together and the `next:` chain would be out of order).
- THE HANDOFF DOC WAS EASIER TONIGHT (updates the note of the midday run of Dec 2 above): `project_read` of
  claude/build-it-series-handoff.md returned a `local_file` path (read-only, in memory) and NO inline text, so nothing
  big entered the conversation. Do: `project_read`, `cat <local_file> > handoff-new.md` in the working directory, insert the
  entry under the "## Daily production log" line and change the "updated" stamp on line 1 (a few lines of python), then
  `project_write` with `local_path` = that copy (it answered `replaced: true`), `project_read` again, `cmp` the local_file
  against the copy, delete the copy. The read came right before the write in the same turn, so the "read it in THIS
  conversation" guard was met. The evening run's doc entry went in at 04:40Z (Dec 3).

## Dec 3 2026 (midday run, 11:23 PT): 142 the stethoscope, 143 the baby scan gel, 144 the carbon monoxide alarm (STYLE v4, Saudi-dialect Arabic; post Sat Dec 5 PT morning)
- THE PROMPT WAS STALE AGAIN; these notes and voices.yml won. Followed: STYLE v4 (plain talk, 14 lines, Miles + Mansour at normal
  speed, look-3 finish, white Saudi-dialect Arabic), NO Buffer status / metrics dispatch (Buffer's API allowance is English 2 /
  Arabic 0 until Dec 10, state/buffer-quota.json), `verified: true` for YouTube on both channels so all three posts carry the
  YouTube hold plus `studio: 1`, post-file pushes with [skip ci], commit trailers "Claude Sonnet 5.5". No key was handled and
  no agent was started.
- DATES: TODAY = Thu Dec 3 PT (the run began 11:23 PT = 19:23Z), TOMORROW = Fri Dec 4 PT is already full (136-141), so the
  three builds take Saturday Dec 5 PT's first slots (told to the owner): EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z),
  AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z /
  14:30Z). Every at: turned back into PT with `TZ=America/Los_Angeles date -d`.
- LINEUP (e804a24, pushed first): 142 the stethoscope, 143 the baby-scan gel, 144 the carbon monoxide alarm marked taken;
  152 the day-night rear-view mirror, 153 polarized sunglasses, 154 freezer burn appended; ten entries ahead (145-154), the next
  one is 145 the hearing-aid whistle (the line 10 promise of 144).
- Scripts (c5444f2): EN 203 / 203 / 203 words, AR 132 / 137 / 137 (white Saudi dialect); check_plain OK, check_hook passes.
  Arabic first failed check_plain (the reason words were too few and three scripts ran 142-145 words): rewritten shorter with
  "عشان كذا". Facts and limits are the LINEUP entries' notes: 142 (a doctor in 1816 who could not put his ear on a patient's
  chest rolls paper into a tube; a wooden tube; two bendy tubes with soft tips in the 1850s; a cup for low sounds and a flat disc
  for high ones; no "amplify" or "louder", no Hz, no brand, a made-up doctor and patient; the Arabic leaves the year out and says
  "more than two hundred years"); 143 (a Glasgow doctor and an engineer built the first prototype from a steel flaw tester,
  toy parts and a hospital bed table; air sends almost all the sound back, between muscle and air almost 99 percent; gel
  pushes the air out, olive oil at first; the 1958 paper held the first pictures of unborn babies; "bounces off", never "absorbs";
  the pair are never called the inventors of ultrasound; nothing intimate); 144 (carbon monoxide has no colour, smell or taste;
  a fire or heater with too little air makes it; a small chemical cell gives a tiny electric signal when the gas touches it; a
  smoke alarm waits for smoke and cannot sense it; the gas takes the place of oxygen in the blood; the alarm tracks amount and
  time, a little for hours or a lot in minutes sounds it; charcoal burns with little smoke; never burn it in a home, garage, car
  or tent; four beeps means go outside and call for help; replace the alarm every five to seven years; no story of harm, no ppm
  figures, no placement height, no brand or UL number). Line 10 chain: 142 -> baby scan, 143 -> carbon monoxide alarm, 144 ->
  hearing aid. Closers: "And congrats, you just built a stethoscope / baby scan / carbon monoxide alarm yourself.", AR "ومبروك،
  كذا صنعت سماعة دكتور / جهاز السونار / جهاز إنذار أول أكسيد الكربون بنفسك."
- Voices (voice.yml run for the three kits at 19:49Z, first takes kept; voice lengths, the video is 3.1 s longer): stethoscope EN
  68.82 s / AR 69.62, babyscan EN 71.07 / AR 69.36, coalarm EN 70.56 / AR 69.28 (a727251, 745a1e7, 3b1255b). eleven_v4,
  Miles stability 0.5, Mansour dialect saudi. check_en_voice and check_ar_voice: no weak lines. Nothing was sped up.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found in English and Saudi Arabic, sweeps clean (about 145
  frames each, EN and AR), save/restore balanced in both languages, covers inside the grid crop; EN "STETHOSCOPE", "BABY SCAN",
  "CO ALARM"; AR "سماعة الدكتور", "جهاز السونار", "جهاز إنذار الغاز"; the covers read STETHOSCOPE / سماعة دكتور, BABY SCAN /
  جهاز السونار, CARBON MONOXIDE ALARM / جهاز إنذار أول أكسيد الكربون):
  - stethoscope.py (roll, ward, chest, full, time, kid; about 830 lines; a made-up faceless doctor and patient, no brand, no
    "amplify", no Hz): roll: the stethoscope fades into a paper roll (hook); ward: front-view doctor and a patient's chest with a
    beating heart, rings that fade before the ear, paper tube, wooden tube, two bendy tubes with soft tips, noise arrows that
    bounce off the walls (break1 to fix3); chest: heart and lungs as sources, a cup and a disc (break4, fix4); full: the whole
    stethoscope with flow dots (cta, reveal, closer = the cover); time: paper roll, wood tube, Y tubes, a doctor with the loop
    round the neck on a timeline (stat 1816 / 200+ / 1); kid: a kid listening to dad through a kitchen roll (tag). Helpers:
    `tube()`, `paper_roll()`, `stetho()`, `chestpiece()`, `doctor()`, `patient()`, `kitchen_roll()`, `noise_arrow()`, `bounce()`.
  - babyscan.py (steel, body, scope, lab, scan, numbers, phone; about 650 lines; no real faces, nothing intimate, no brand):
    steel: the scan picture, then a steel block with a crack, the echo and the scope spike, the block turns into a body
    (hook, fix1); body: sound goes into a body, a 40 px band of air bounces it back, gel fills it and pushes the air out,
    olive oil first (break1, break2, fix2, reveal); scope: one echo is one spike, an empty dashed sector with "?", then the
    picture is drawn left to right while the probe slides (break3, fix3); lab: a steel tester and a shrugging person, then
    a doctor and an engineer with the tester on a wheeled hospital bed table (break4, fix4); scan: the machine with the
    picture (cta, closer = the cover); numbers: 100 dots, 99 bounce and 1 gets in, then 1958 (stat 99% / 1958 / 1ST); phone:
    the picture in the family group chat and a door (tag). Helpers: `probe()`, `scan_image(upto)`, `monitor()`, `gel_bottle()`,
    `round_trip()` (sound out in blue, the echo back in orange), `scope_screen()`, `tester()`, `meccano()`.
  - coalarm.py (room, alarm, smoke, blood, graph, tent, outside, numbers, calm; about 870 lines; a cartoon tent, a faceless
    person, no brand, no UL mark, no placement height, no story of harm, no ppm figures): room: a gas heater with blue flames,
    the gas drawn almost invisible, three senses crossed out one by one (hook), the flames turn yellow when the air gets thin
    and the gas appears, "?" (break1); alarm: the cut-open alarm with a chemical cell, gas molecules drifting in through the
    vents, a spark along the wire to a chip and a buzzer (fix1), then the alarm on the wall with a "CO" face for cta, reveal
    (a crossed-out nose card) and the cover; smoke: a smoke alarm that rings for smoke from a pan and stays silent while the
    gas drifts past, then a second alarm marked CO that rings (break2, fix2); blood: a red cell with four oxygen molecules,
    the gas swaps them one by one (break3); graph: amount against time with the alarm line and a red zone, a low dot that
    crosses it late and a high dot that crosses it at once (fix3); tent: a cartoon tent with a glowing grill, a thin wisp and a
    silent smoke alarm (break4); outside: home, car and tent crossed out, a grill outdoors with a green check (fix4); numbers:
    four beeps, a door with a person walking out and a phone, a calendar with 5-7 (stat 4 / 1ST / 5-7); calm: a sleeping
    person under a blanket, the alarm with a slow green light (tag). Helpers: `alarm_unit(label="CO")`, `co_mol()`,
    `o2_mol()`, `co_cloud()`, `heater()`, `grill()`, `blood_cell()`, `card()`, `no_sign()`, the icons, `poly_at()`.
  - Lessons: (1) tools/save_check.py caught a real imbalance in babyscan: `c.save()` followed by `c.saveLayerAlpha()` needs TWO
    restores when the alpha layer is on; keep a `layered = alpha < 1` flag and restore the layer first (alarm_unit and probe do).
    (2) A "?" at (905, 700) sat under the alert badge at (950, 520): keep a "?" at least 250 px away from the badge or lower
    than y 800. (3) A small panel placed in the world beside a chip is cut by the left edge once the camera zooms to 1.1: keep
    world UI between x 130 and 950 and between the chip (y 290-370) and the block top. (4) A set whose first thing appears at an
    anchor shows an empty frame for a second (the graph axes): draw the frame at the start of the beat, the anchored things
    after it. (5) Label the product on its face ("CO" on the alarm): the cover of a plain white disc says nothing. (6) The
    stills sheet at the beats alone misses transitions: also look at a second sheet of chosen moments (t = anchor + 0.3 s) and
    one in Arabic. (7) tools/check_keys.py still crashes: v2_check's "anchors: all found" does the job.
- Produce (ONE run for all three kits: `only=ep142-stethoscope,ep143-babyscan,ep144-coalarm`, langs en,ar, dispatched
  20:46:21Z on 09c2b0c, run 47199498409; plan 3 min; the three make jobs ran side by side from 20:49:35Z: stethoscope 16.7 min,
  coalarm 17.7, babyscan 26.0; collect adc6faa at 21:19:43Z, run done 21:19:59Z; 33.6 minutes from dispatch to collect):
  stethoscope EN 71.93 s / AR 72.73, babyscan EN 74.17 / AR 72.47, coalarm EN 73.67 / AR 72.37; all -14.0 LUFS, peaks -1.8 to
  -2.1 dBFS, covers true; 12.9 / 12.6, 12.4 / 11.7, 11.0 / 10.3 MB. QA sheets and all six covers looked at in both languages
  (the right picture under every beat, no overlaps). Whisper small on the English mixes (report.json `mix_word_errors`):
  stethoscope 6/203 ("some body sounds" heard "somebody sounds", "doctors' necks" heard "doctors next", number formats),
  babyscan 6/204 ("gel" written "Gell" three times, "1950s", "99%", "1958"), coalarm 3/203 ("we are building" heard "we're
  building", "4 beeps", "5 to 7 years"): none is a defect of the voice.
  THE BABYSCAN JOB WAS SLOW, NOT HUNG: checkout 2 min 55 s, then `actions/cache@v4` 9 min 33 s (20:54:05-21:03:38Z), then
  Models and Make the videos (21:03:59-21:15:29Z, 11.5 min). At 20:58Z I took the cache step for the apt hang of Dec 2 and
  dispatched a one-slug duplicate (run 47201620069); it was cancelled at 21:06Z once the first run's job had moved on. It cost
  nothing, but the rule is: a make job stuck on its FIRST apt step for 5+ minutes is a hang (dispatch that slug alone); a slow
  checkout or cache step is the runner's network and clears by itself, so wait for it (10 minutes) before a duplicate.
- Pages: retired 124-126 in the scenes commit (09c2b0c, [skip ci], because a commit touching media/ starts a posting run; their
  English slots were Dec 2 14:00Z / 16:30Z / 19:00Z, Arabic due Dec 2 and not requeueable before Dec 10, Studio uploads in
  youtube/ledger.json): media/ is 1,249,361,074 bytes (1.25 GB, 59 files) with 142-144. The collect commit adc6faa started two
  Pages runs (47205466479 at 21:19:52Z and 47205475597 at 21:19:56Z): the first was cancelled by the second as usual, and the
  second (build and report-build-status green, deploy running) was cancelled at 21:30:13Z by another chat's "state: status"
  push (b4db63b). The run on b4db63b (47207297617, 21:30:13Z - 21:36:37Z, deploy done 21:36:37Z) succeeded and the commit
  contains adc6faa, so the site carries 142-144. The posts commit 208f6eb started another (47208493848). Next retirement:
  127-129 (English slots Dec 2 21:30Z - Dec 3 02:30Z; check each channel's Studio upload in youtube/ledger.json first), keeping
  the one-day lag.
- Posts (208f6eb, pushed 21:36Z WITH [skip ci], after the Pages run on b4db63b had succeeded; state/buffer-quota.json
  read first: English 2, Arabic 0, seen Dec 1 21:39Z, resets Dec 10 06:32:59Z / 08:15:09Z): posts/ep142-stethoscope.yml,
  ep143-babyscan.yml, ep144-coalarm.yml, each `date: 2026-12-05`, `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`,
  `studio: 1`; EN at 14:00Z / 16:30Z / 19:00Z Dec 5, AR at.default 08:00Z / 11:00Z / 14:00Z, at.tiktok 08:30Z / 11:30Z /
  14:30Z; titles "Why Was the First Stethoscope Just a Roll of Paper? 🩺", "Why Does a Baby Scan Need Gel? 👶", "How Does an
  Alarm Find a Gas You Can't Smell? 🔔"; `next:` stethoscope -> "a baby scan 👶" -> "a carbon monoxide alarm 🔔" -> "a hearing
  aid 🦻" (145); caption check (an inline script with scripts/post.py `caption_for` and `check_post`: capcheck4.py is NOT in the
  repo): all 18 captions OK; no other post file uses these slots (scanned posts/*.yml for Dec 5-6: no clash within 20 minutes
  in any lane, EN 136-144 and both Arabic lanes run in order).
  RESULT: no posting run started (the push carried [skip ci]: the Actions list shows only the Pages run on 208f6eb) and no
  state/ep142-144.json exists, so the English Instagram + TikTok of 142-144 are NOT on Buffer, like 131-141; Arabic
  Instagram + TikTok and every YouTube target stay on hold (`studio: 1`: the main chat uploads 142-144 in Studio); English 2 /
  Arabic 0 unchanged (nothing read, nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-144 (nor 145 on, nor the show episodes) before
  Dec 10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/ and
  posts/); he is told first in the message. (2) 131-144 do NOT have en.instagram / en.tiktok on hold, so post.py would try
  them on any posting run: with 2 requests left a run only spends them on channel reads, and once a queue place is free it
  would try 131, get "allowance used up" and count one of its 3 tries. If a posting run is expected before Dec 10, put
  en.instagram and en.tiktok of 131-144 on hold first. (3) THE EVENING RUN OF DEC 3 (145-147, 145 = the hearing-aid whistle)
  finds English at 2 as well: push its posts with [skip ci], dispatch nothing, say so first in the owner message. Its slots
  are Sat Dec 5 PT's last three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 5 / 00:00Z / 02:30Z Dec 6), AR Instagram 09:00 /
  12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z / 02:30Z Dec 6). (4) When
  English requests are back: move the `at:` of the waiting posts to free future slots BEFORE the run (post.py turns a past
  `at:` into now + 2 min, so several posts would go out together and the `next:` chain would be out of order).
- Handoff doc (claude/build-it-series-handoff.md, 21:50Z): `project_read` returned a `local_file` and no inline text;
  `cat <local_file> > handoff-new-1203.md` in the working directory, the entry inserted under the "## Daily production log"
  line (a few lines of python), the "updated" stamp on line 1 changed to "Dec 3 2026 ~21:50 UTC (13:50 PT)",
  `project_write` with `local_path` (answered `replaced: true`), `project_read` again, `cmp` identical, copy deleted. The entry
  has the headline, the Buffer note, DATES (with the evening run's free slots), the chain of line 10, Pages, the three builds,
  checks, voices, produce and posts.

## Dec 3 2026 (show run, 13:17 PT): Survival Mode 13 "You vs Common Sense" (sm13) for Fri Dec 4; the third show episode made only of STYLE v4 builds
- TODAY Thu Dec 3 PT, TOMORROW Fri Dec 4 PT. Run 13:17-14:20 PT; hand-off done 14:15 PT (main a6fc0eaa, `show` branch 2a0f807).
- Step 0. I dispatched `tools.yml cmd=status` although the show's run has skipped it since Nov 29 (the stored prompt still lists it): no harm,
  accounts under the reserve are skipped and no Buffer request was spent. state/buffer-quota.json is unchanged: English 2, Arabic 0 (seen
  21:39Z Dec 1), both reset about Dec 10 (06:33Z / 08:15Z). `yt_desk.py check` at 14:15 PT: nothing overdue. list_triggers (recurring false)
  at 14:20 PT: the main chat's afternoon round is set for 00:45Z Dec 4 (16:45 PT today), its evening round for 05:30Z (21:30 PT). The
  ledger shows the main chat uploaded sm12 at 16:53-17:01 PT on Dec 2 (ids in the project doc); posts/sm11.yml and sm12.yml still hold all six targets.
- Pick: parachute (133), golfball (127), halo (130), wingbend (135): four STYLE v4 builds, Miles in English and Mansour in Arabic, so one calm
  voice runs through each cut. Idea: FOUR DESIGNS THAT LOOK LIKE MISTAKES AND ARE NOT, "No holes. No dents. No bends." (بدون فتحة. بدون حفر.
  بدون انحناء.), the F1 halo is the surprise of level 3. Order = the sky, the course, the track, the storm. Worlds THE SKY / THE FAIRWAY / THE
  TRACK / THE STORM (السما / الملعب / الحلبة / العاصفة); bosses THE SWING / THE SWIRL / THE CRASH / THE GUST (التمايل / الدوامة / الحادث /
  الهزة); stamps ON PURPOSE / DENTS / A BUS / IT SNAPPED (مقصودة / حفر / باص / انكسر); joke row `MISTAKES FOUND 0` (كم غلطة لقينا؟); line 8
  "not one mistake. Not even the hole in the parachute." Chips only from the builds' scripts (0.5 m hole, 10 m cloth, 6-7 m/s; 2x as far, 300-500
  dimples, 1/2 the lift; 12 t, 7 kg, 5 s; 7.4 m, 1.5x, 3%). The manhole was rejected for this idea (visually plain).
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 741 characters / 151 words, AR 590 characters / 98 words in Mansour's white Saudi dialect.
  check_plain OK. check_ar_voice: weak lines none (worst line 4 at 14%). check_en_voice: take 1 of line 7, "A wing has to bend in a gust",
  was heard "in August" (Whisper small), so it was reworded "bend when a gust hits" and recorded again: clean. Cost 1,415 voice characters
  (EN 734 + the retake of line 7, 91, + AR 590; closing lines reused), two voice runs (47209103912, 47211004989).
- LESSON, a one-line retake: make_vo_eleven.py asks ElevenLabs only for the lines whose take files are missing. `git rm
  kit/series/voice/<id>_lines/L07.json L07.mp3`, push the reworded lines file, run voice.yml with `langs=en force=true`: only line 7 was sent.
  LESSON, waiting: a voice run took 8 minutes (the runner spent four of them on checkout and apt). The voices are per language, so the
  Arabic cuts were built while the English line was recorded again.
- Icons: four new ones in kit/show/layout.py (`icon_chute`, `icon_ball`, `icon_wing`, `icon_bulb`), looked at on a test sheet at the cold-open
  size BEFORE the long render. The wing took three tries (a curved bar read as nothing; the last is an airliner from the front with its wings
  flexed up and a dashed straight line) and is still the least clear icon at that size: its caption ("NO BENDS" / بدون انحناء) carries it. The
  parachute's hole is an inner ellipse with a white rim, because a navy hole vanished against the dark disc.
- Shots (flash + thumbnail), picked from contact sheets of both languages: parachute 2.2 / still 2.8 (the hole and its call-out are on screen
  from 1.5 s in both), golfball 5.2 / 5.6 (the big ball on its tee at sunset from 4.5 s; the first seconds are two small arcs), halo 3.9 / 4.1
  (the bus lands on the car at about 3.8 s in both), wingbend 3.6 / 3.9 (the wing bent up beside the house; the snap comes at about 5.0 s in
  English and 5.5 s in Arabic). The 25-frame flash windows were looked at in both languages (shots_en / shots_ar sheets).
- Cuts (QA): English full 4:47.1 (-14.0 LUFS, true peak -2.1 dBFS; 97.3 MB from the mux, 90.5 MB after the copy re-encode at crf 22; chapters
  0:00 0:12 1:13 2:21 3:21 4:25), short 1:23.7 (-14.0, -2.1, 32.4 MB at crf 21); Arabic full 4:57.5 (-14.0, -2.1, 96.7 MB from the mux, 89.7 MB
  at crf 22: both full cuts are the heaviest so far and close to the 95 MB line; chapters 0:00 0:13 1:17 2:26 3:28 4:35), short 1:28.8
  (-14.0, -2.1, 33.2 MB). Looked at: the stills sheets of all four cuts before the long renders (cards, bosses, clear panels, results cards,
  end cards, the "x" glyph, Arabic right to left), then contact sheets pulled from the FINAL files (every 5 s from both full cuts, every 3 s
  from both shorts, the cold open of the Arabic short at 4 fps, plus full-size results and last frames): words readable, the right boss on
  each level, the YouTube card on both shorts, the subscribe pill on the last frame of the full cuts. Render on 2 CPUs with the four cuts
  overlapping (13:49-14:11 PT): frames of the full cuts 504 s (AR) and 599 s (EN), shorts 197 s (AR) and 308 s (EN). The "Broken pipe /
  Error muxing a packet" lines at the end of some renders are harmless: the files had every frame (8,614 and 8,925 counted).
- Hand-off: media/sm13-en.mp4 + media/sm13-ar.mp4, posts/sm13.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm13.yml (date 2026-12-04), on main with [skip ci] (no posting run, no Buffer
  request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short 12:15 on Fri Dec 4
  (again "push negotiation failed; proceeding anyway", then pushed). sheet.json, both full cuts, both thumbnails and both shorts answer 200
  with the right sizes. The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's easy dialect; the Arabic TikTok text
  has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm13's TikTok + Instagram
  shorts stay on hold in posts/sm13.yml (its header says so), like sm11's and sm12's; a release now would only spend the last 2 requests. The
  owner's call: upgrade Buffer's API, or post media/sm11-*.mp4, media/sm12-*.mp4 and media/sm13-*.mp4 by hand (captions in posts/), or wait
  for the reset. YouTube is not affected. The next show run: do not dispatch status, and expect the same for sm14.
- Stock after sm13 (stock.py): the Mansour group lists 28 builds, 27 without hagiasophia. Free at the next run: taipei, petronas, chairlift,
  resurfacer, eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all posted), offside (121), popcorn
  (123), blackbox (124), velcro (131), manhole (132), dubaifountain (134) (posted by Dec 3), toothpaste, plugpin, sidemirror (136-138, post Fri
  Dec 4 06:00-11:00 PT, so posted by the next run). NOT free yet: fanswitch (139, Dec 4 13:30 PT), cabinlights, contrail (140-141, Dec 4 16:00 and
  18:30 PT), stethoscope, babyscan, coalarm (142-144, post Sat Dec 5). Ideas still stand: the wind (taipei, petronas, eastgate, bahrainwtc),
  crossings (harbourbridge, akashi, chairlift), the factory (sodacan, floatglass, towercrane + one).
- Project doc claude/build-it-4-minute-show.md updated (status row 13, row 12's YouTube links from the ledger, three build lessons).

## Dec 3 2026 (evening run, 18:37 PT): 145 the hearing-aid whistle, 146 how a highlighter glows, 147 the bathroom scale (STYLE v4, Saudi-dialect Arabic; post Sat Dec 5 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 145-147 cannot go on
  Buffer (the same wall as 131-144); nothing was dispatched to Buffer (no status, no metrics, no post run) and the post files
  went up with [skip ci].**
- TODAY Thu Dec 3 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 4), TOMORROW Fri Dec 4 PT is full
  (136-141), and Saturday Dec 5 PT's first three slots hold 142-144 (the midday run), so 145-147 take Saturday's last three: EN
  13:30 / 16:00 / 18:30 PT (21:30Z Dec 5 / 00:00Z Dec 6 / 02:30Z Dec 6), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z /
  23:00Z Dec 5), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z Dec 5 / 02:30Z Dec 6; 6 h after 144's 06:30 PT, then 3 h
  apart). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across
  posts/*.yml (no clash within 20 minutes; the show's sm13 is on Dec 4 only). YouTube verified: all three hold it with
  `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the midday run of Dec 4, builds 148-150; 147's line 10 promises 148, sticky tape): Sat Dec 5 PT is full
  (142-147), so Sunday Dec 6 PT's first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 6), AR Instagram 00:00 /
  03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 6), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z Dec 6; 6 h
  after 147's 18:30 PT Sat). The evening run of Dec 4 takes Sunday's last three (EN 21:30Z Dec 6 / 00:00Z / 02:30Z Dec 7, AR
  Instagram 17:00Z / 20:00Z / 23:00Z Dec 6, AR TikTok 20:30Z / 23:30Z Dec 6 / 02:30Z Dec 7). Verify every one with
  `TZ=America/Los_Angeles date -d` before writing it.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads). By the
  state files (last written Dec 1 21:39Z) only 130's English Instagram + TikTok (scheduled Dec 3 14:00Z) was ever on Buffer of
  130-141; not re-read from Buffer. Entry in claude/build-it-performance.md (no new numbers).
- LINEUP (2601b742, pushed first): 145-147 taken; 155 the plasma ball, 156 the soap bubble, 157 the stud finder appended from
  higgsfield/ideas.md; ten entries ahead (148-157: 148 sticky tape that flashes X-rays, 149 the dash cam, 150 shampoo and oil, 151
  the bicycle chain, 152 the day-night mirror, 153 polarized sunglasses, 154 freezer burn, 155-157 as above).
- Scripts (c078ec67): EN 202 / 194 / 201 words, AR 137 / 133 / 137 (white Saudi dialect); check_plain OK; check_hook passes.
  Facts (from the researched entries in higgsfield/ideas.md and the LINEUP notes): 145 the
  hearing aid (a wedding microphone squeals when its sound loops from the speaker back into it, the same loop as the aid's sound
  leaking from the ear into its own microphone; a snug fit and a small vent of the right size let less sound out; ears change and
  wax builds up, and turning the volume down stops the whistle but you hear less; a chip that listens for the whistle and takes
  it out began around 1990, and then the aid can be louder before it whistles; wax, a loose fit or a worn tube can bring it back;
  the first electric aid, 1898, a six-volt battery in a rubber case, very bulky; the Arabic says "from about thirty-six years"
  and "a hundred and twenty-eight years ago"); 146 the highlighter (see-through ink, a dye soaks up light you cannot see and gives
  it back as yellow, no light no glow, a black light makes it glow hard, yellow leaves no shadow on a photocopy, first highlighter
  1963, yellow still the most common color; the Arabic "sixty-three years ago"); 147 the bathroom scale (four small metal bars
  bend, a thin metal strip on each changes how electricity flows when it stretches, four strips form a diamond called a bridge,
  your weight throws it off balance and makes a small voltage, a chip reads the voltage and shows a number; old scales: four
  levers cut your weight to a twelfth so a small spring could carry it and turn a dial; no claim about accuracy or body weight).
- Voices (one voice run per kit at 02:57-02:58Z Dec 4, first takes kept; voice lengths, the video is 3.1 s longer): hearingaid EN
  69.02 s / AR 71.74, highlighter EN 66.08 / AR 65.58, bathscale EN 67.84 / AR 72.52; ElevenLabs characters asked: EN 1,051 +
  1,045 + 1,056, AR 782 + 704 + 780 (3,152 + 2,266); nothing was sped up. Whisper small on the English voices: number formats and
  small mishearings only; check_ar_voice: no weak lines in any of the three.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean (139-152 frames each, the slowest frame
  0.40-0.44 s), save/restore balanced in both languages (hearingaid 289 / 300 frames, highlighter 277 / 275, bathscale 284 / 303),
  covers inside the grid crop; EN "HEARING AID",
  "HIGHLIGHTER", "BATHROOM SCALE"; AR "جهاز السمع", "القلم الفسفوري", "ميزان وزن"):
  - hearingaid.py (show, wedding, ear, chip, check, old; 954 lines; a made-up aid, a faceless ear cross-section, no brand):
    show: the whistling aid (hook, cta, reveal "keep the sound in, take the whistle out", the closer for the cover); wedding: a
    wedding mic squeals at its speaker (hook) and the DJ walks the mic away (tag); ear: sound leaks out of the ear into the mic
    (break1), a snug fit and a small vent (fix1), ears change and wax builds and the volume wheel goes down (break2), a loose fit
    and wax bring the whistle back (break4); chip: the whistle and its mirror wave cancel (fix2), a loud aid reaches the whistle
    line (break3) and the chip moves the line (fix3); check: wax, a loose fit, a worn tube (fix4); old: the 1898 aid and its
    battery (stat cards 1898 / 6 V / BULKY).
  - highlighter.py (desk, macro, dark, pens, copier, show; 810 lines; a made-up pen, no brand, no faces): desk: a stripe glows with
    no battery (hook), plain ink hides the words (break1), see-through ink (fix1), pale against bright (break2), the whole page
    highlighted so nothing stands out (tag); macro: dye molecules soak up unseen light and give back yellow (fix2); dark: the lamp
    goes off and the glow stops (break3), a black light and the ink glows hard (fix3); pens: why yellow (break4), yellow wears the
    crown (stat: 1963 / YELLOW / STILL); copier: a yellow stripe vanishes on the copy while a dark one leaves a gray bar (fix4);
    show: unseen light in, yellow out (reveal), the pen for the cover (closer).
  - bathscale.py (side, gauge, bridge, chip, old, show; 1,212 lines; no faces, no brand, bare feet drawn as outline plus fill):
    side: four bars bend as feet step on the slab (hook), a bent bar is not a number (break1); gauge: the strain strip relaxed and
    stretched (fix1), a tiny change on a ruler (break2); bridge: four strips make a diamond and your weight unbalances it (fix2),
    a voltage is not your weight (break3); chip: the chip reads the voltage and a number appears (fix3); old: a dial scale with no
    chip and no power (break4), four levers cut the weight to a twelfth and a spring turns the dial (fix4); show: the scale from
    above with its bars, strips and chip (cta, reveal, stat 4 / 4 / 1), feet and the number for the cover, then the breath
    (tag). Helpers: `layer()` / `unlayer()` (a save plus an optional transparency layer, closed together: no imbalance),
    `strip_edge()`, `bare_foot()`, `lcd()`, `coil()`, `dial()`, `meter()`.
  - Lessons: (1) a scene module is not registered under its own name, so a `hasattr(sys.modules[__name__], "bump")` guard raised
    KeyError: 'episode' in highlighter's macro set: do not look modules up by `__name__`, write the helper or leave it out.
    (2) A 1,200-line scene in ONE Write call overran the output limit and nothing was kept: write the file in 4-5 chunks (the
    first with Write, the rest with `cat >> file <<'PYEOF'`) and run `ast.parse` after each. (3) First renders showed the usual
    layout traps: a "?.?" panel under the alert badge, small mini-pictures that must be about twice the size to read on a phone,
    an arrow label hidden behind the chip row (put it beside the arrow), bare feet that read as blobs (an outline pass, then the
    fill, in a darker skin tone), a "≠" glyph the font may not have (draw it with two lines), a white slab that blows out under
    the look-3 finish (darken the steel palette; the cover's top 520 px shading greys white objects: the slab starts at y 530 and
    came out fine). (4) When Arabic reorders two beats (fix1, fix2 of bathscale; fix4 has no "dial" word) take the times from
    separate anchors (`fs`/`fe`, `vs`/`ve`) instead of fallback fractions. (5) `v2_check.py ... sweep=0.5 nostills=1` and
    `save_check.py` for both languages run in the background while the next scene is written (about 6 minutes per kit).
    (6) ARABIC IN A STAT CARD'S BIG VALUE DRAWS EMPTY BOXES. v2.stat_card sets the big value in Poppins-Black (no Arabic
    glyphs) and only the small label goes through text_ar, so hearingaid's ("ثقيل", ...) and highlighter's ("أصفر", ...) and
    ("لسا", ...) showed boxes in the Arabic videos. v2_check stills, the sweeps, save_check and the QA sheet (one frame per
    beat, and the cards come in one by one) all passed: it was found in a frame cut from the finished video. The big value
    is digits or a short Latin value in every earlier build ("1ST", "5-7", "99%"); fixed with ("XL", "كبير وثقيل") and ("1ST",
    "أكثر لون") + ("2026", "لين اليوم"), and the two Arabic videos were rendered again (see Produce). NEW TOOL:
    `python3 -I tools/check_arabic_font.py KIT [lang=ar_sa] [step=0.5]` draws every frame of the episode and lists every
    string with Arabic letters that went through the Latin `text()` path (exit 1 if any; about 50 s). Run it with the other
    Arabic checks BEFORE the push. Its first version patched the wrong thing (the original function was kept in a bare module
    variable that the patch loop replaced too, so it saw nothing): keep the original in a list.
- Produce (TWO runs; the second remade the Arabic videos of 145 and 146 only): run 47262258978 (`only=ep145-hearingaid,ep146-highlighter,
  ep147-bathscale`, langs en,ar, dispatched 03:51:24Z on 1b05b272); the three make jobs ran side by side from 03:54:27Z (checkout 3
  min, the apt step 03:57-03:59, the cache and models steps, "Make the videos" from 04:00Z): bathscale 17.6 min, highlighter 19.2,
  hearingaid 19.8; video done in 334-403 s per language; collect df578361 at 04:17Z; 26 minutes from dispatch to collect, no hang
  (the apt step took 2 minutes, a hang is 5+). The QA sheets looked right, but one defect shows only between the sampled frames
  (the Arabic stat cards, Lessons 6), so run 47266807530 (`only=ep145-hearingaid,ep146-highlighter`, `langs=ar`, `force=true`,
  dispatched 04:28:20Z on e3072c65; the voices were reused, no credits) made the two Arabic videos again: make jobs 04:31:45-
  04:44:20Z (11.6 and 12.6 min), collect e6e5b6f2 at 04:47Z. THE ARABIC-ONLY RUN REPLACED ONLY the two Arabic mp4s, qa_ar.png and
  log_ar.txt: report.json is NOT rewritten (its numbers stay those of the first render; the new QA lines say the same: 74.83 s and
  68.67 s, -14.0 LUFS, -2.1 / -2.2 dBFS). Results: hearingaid EN 72.13 s / AR 74.83, highlighter EN 69.17 / AR 68.67, bathscale EN
  70.93 / AR 75.63 (all inside the gates: English 61-78.5 s, Arabic 60.5-80 s); all -14.0 LUFS, peaks -2.0 to -2.2 dBFS, covers
  true; 13.0 / 13.1, 10.5 / 9.9, 11.6 / 11.6 MB. QA sheets and all six covers looked at in both languages (the right picture
  under every beat, no overlaps); the fixed Arabic cards checked in frames cut from the new videos (`ffmpeg -ss T -i
  media/X-ar.mp4 -frames:v 1`: 1898 / XL / 6 V and 1963 / 1ST / 2026 with their labels). Whisper small on the English mixes
  (report.json `mix_word_errors`): hearingaid 2/203 ("It's" for "Its", "6 volt"), highlighter 1/196 (line 11 "A" heard as
  "The"), bathscale 2/201 ("we're" for "we are"): number formats and small mishearings.
- Pages: retired 127-129 in the scenes commit 1b05b272 with [skip ci] (all six of their Studio uploads are in youtube/ledger.json and
  their English Instagram + TikTok were in Buffer's queue at Dec 2 21:30Z - Dec 3 02:30Z; a commit touching media/ starts a posting
  run): media/ is 1,304,668,638 bytes (1.30 GB, 61 files) with 145-147 (1,384,713,509 before the retirement). The Pages run on the
  produce commit e6e5b6f2 (run 47269179554, 04:47:50Z-04:52:58Z; no other chat pushed during those five minutes, after a string
  of runs cancelled by darija, yallah, scary-posts and higgsfield pushes from 03:46Z on) succeeded, so the site carries all three
  with the re-rendered Arabic videos. Next retirement: 130 (its Studio uploads are in the ledger and its English slot passed Dec 3
  14:00Z; it is the only build of 130-147 whose English Instagram + TikTok ever went to Buffer). Builds 131-147 must STAY in media/
  until their English Instagram + TikTok are posted (by hand or after Dec 10), because post.py waits for the file; media/ keeps
  growing meanwhile (Pages has taken 1.25-1.30 GB so far).
- Posts (d4900696, pushed 04:55:08Z WITH [skip ci], after the Pages run on e6e5b6f2 had succeeded; state/buffer-quota.json read
  first: English 2, Arabic 0, seen Dec 1 21:39Z, resets Dec 10 06:32:59Z / 08:15:09Z): posts/ep145-hearingaid.yml,
  ep146-highlighter.yml, ep147-bathscale.yml, each `date: 2026-12-05`, `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`,
  `studio: 1`; EN at 21:30Z Dec 5 / 00:00Z / 02:30Z Dec 6, AR at.default 17:00Z / 20:00Z / 23:00Z Dec 5, at.tiktok 20:30Z / 23:30Z
  Dec 5 / 02:30Z Dec 6 (each turned back into PT with `TZ=America/Los_Angeles date -d` and scanned against posts/*.yml in every
  lane: no clash within 20 minutes; the show's sm13 is on Dec 4 only); titles "Why Does a Hearing Aid Whistle? 🦻", "How Does a
  Highlighter Glow With No Battery? 🖍️", "How Does a Bathroom Scale Know Your Weight? ⚖️"; `next:` hearing aid -> "a highlighter 🖍️"
  -> "a bathroom scale ⚖️" -> "sticky tape 📦" (148). Captions: all 18 (3 platforms x 2 languages x 3 builds) went through post.py's
  own `caption_for` and `check_post` (4-5 hashtags, 559-1,420 characters, no problem); `post.py --preview` skips held targets, so
  import scripts/post.py with `python3 -I` (sys.path to scripts/) and call them yourself. The English SEO texts carry no "Facts as
  given by ..." line (136-144 have none either).
  RESULT: no posting run started (the push carried [skip ci]: the Actions list shows only the Pages run on d4900696) and no
  state/ep145-147.json exists, so the English Instagram + TikTok of 145-147 are NOT on Buffer, like 131-144; Arabic Instagram +
  TikTok and every YouTube target stay on hold (`studio: 1`: the main chat uploads 145-147 in Studio); English 2 / Arabic 0
  unchanged (nothing read, nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-147 (nor 148 on, nor the show's sm11-sm13) before
  Dec 10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/ and
  posts/); he is told first in the message. (2) 131-147 do NOT have en.instagram / en.tiktok on hold, so post.py would try them on
  any posting run: with 2 requests left a run only spends them on channel reads, and once a queue place is free it would try 131,
  get "allowance used up" and count one of its 3 tries. If a posting run is expected before Dec 10, put en.instagram and
  en.tiktok of 131-147 on hold first. (3) THE MIDDAY RUN OF DEC 4 (148-150) finds English at 2 as well: push its posts with [skip
  ci], dispatch nothing, say so first in the owner message; its slots are Sunday Dec 6 PT's first three (see DATES above). (4)
  When English requests are back: move the `at:` of the waiting posts to free future slots BEFORE the run (post.py turns a past
  `at:` into now + 2 min, so several posts would go out together and the `next:` chain would be out of order).

## Dec 4 2026 (midday run, 11:23 PT): 148 sticky tape that flashes X-rays, 149 the dash cam, 150 shampoo and oil (STYLE v4, Saudi-dialect Arabic; post Sun Dec 6 PT morning)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 148-150 cannot go on
  Buffer (the same wall as 131-147); nothing was dispatched to Buffer (no status, no metrics, no post run) and the post files
  went up with [skip ci].**
- TODAY Fri Dec 4 PT (`TZ=America/Los_Angeles date`; the run began 11:24 PT = 19:24Z), TOMORROW Sat Dec 5 PT is full (142-147: the
  midday run of Dec 3 took the first three slots, the evening run the last three), so 148-150 take Sunday Dec 6 PT's first three:
  EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 6), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec
  6), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z Dec 6; 9.5 h after 147's 18:30 PT Sat, then 3 h apart). Every at:
  turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across posts/*.yml (no clash
  within 20 minutes). YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the evening run of Dec 4, builds 151-153; 150's line 10 promises 151, the bicycle chain): Sunday Dec 6 PT's last
  three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 6 / 00:00Z / 02:30Z Dec 7), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z
  / 23:00Z Dec 6), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z Dec 6 / 02:30Z Dec 7; 6 h after 150's 06:30 PT, then 3 h
  apart). After that Monday Dec 7 PT is empty again (the midday run of Dec 5 would take its first three). Verify every one with
  `TZ=America/Los_Angeles date -d` before writing it.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads). By the
  state files (last written Dec 1 21:39Z) only 130's English Instagram + TikTok was ever on Buffer of 130-147; not re-read from
  Buffer. Entry in claude/build-it-performance.md (no new numbers).
- LINEUP (a2b9248a, pushed first): 148-150 taken; 158 the car differential, 159 aerogel, 160 the water-pushing spray can appended
  from higgsfield/ideas.md; ten entries ahead (151-160: 151 the bicycle chain, 152 the day-night mirror, 153 polarized sunglasses,
  154 freezer burn, 155 the plasma ball, 156 the soap bubble, 157 the stud finder, 158-160 as above).
- Scripts (905a3bb9): EN 202 / 203 / 202 words, AR 137 / 138 / 138 (white Saudi dialect; 138 is the top of the 122-138 range);
  check_plain OK; check_hook passes. Facts (from the researched entries in higgsfield/ideas.md): 148 sticky tape (Nature 455, 2008:
  peeling tape in a vacuum gives nanosecond X-ray flashes that follow the stick-slip of the peel, strong enough to X-ray a finger;
  electrons jump from the roll to the sticky side; in normal air no X-rays; "about a billionth of a second"; the first clear tape
  1930, Richard Drew; the English line 14 says at your desk it makes no X-rays and only hides the end of the roll); 149 the dash
  cam (loop recording: short clips, the card full, it records over the oldest; a motion sensor (G-sensor) feels a hard stop and
  locks that clip; a small battery or a capacitor saves the last clip when the power goes off; parking mode waits for a bump or
  movement; "about four hours" on a small card; in 2013 most videos of the meteor over a Russian city (Chelyabinsk) came from dash
  cams); 150 shampoo (oil and water do not mix; a molecule with two ends, one loves water and one loves oil; the oil-loving ends
  grab the oil and the molecules form tiny balls, micelles, oil inside and water-loving ends outside; the rinse carries the balls
  away; foam is not the cleaning, it only helps spread the shampoo; hair is a little acidic, about 5 where plain water is 7, and
  shampoo is made that way too; no claim about any brand, ingredient or hair type).
- Voices (one voice run per kit at 19:43Z Dec 4, first takes kept; voice lengths, the video is 3.1 s longer): tapexray EN 70.30 s /
  AR 71.92, dashcam EN 68.92 / AR 70.06, shampoo EN 70.80 / AR 70.45; ElevenLabs characters asked: EN 1,051 + 1,039 + 1,052, AR
  764 + 776 + 784 (3,142 + 2,324); nothing was sped up. Whisper small on the English voices: tapexray 0/210, dashcam 3/203 ("a" for
  "the", "dash cam" as "dashcam"), shampoo 4/204 ("here is", "five", "seven" written as "here's", "5", "7"): number formats and
  small mishearings only; check_ar_voice: no weak lines in any of the three.
- Scenes (LOOK = 3, each set names its light; all three: anchors all found, sweeps clean (145-151 frames each, the slowest frame
  0.58-0.66 s), save/restore balanced in both languages (tapexray 294 / 301 frames, dashcam 289 / 293, shampoo 296 / 295),
  check_arabic_font 0 in all three (the new tool of the Dec 3 evening run: no Arabic through the Latin text path; the stat cards'
  big values are digits or short Latin: EN "1 NS", "FIRST", "1930" / "2013", "1", "MOST" / "5", "7", "5"; AR "1 NS", "1", "1930" /
  "2013", "1", "CAM" / "5", "7", "5"), covers inside the grid crop;
  EN "STICKY TAPE", "DASH CAM", "SHAMPOO"; AR "شريط لاصق", "كاميرا السيارة", "شامبو"; durations EN 73.40 / 72.02 / 73.90 s, AR 75.02
  / 73.16 / 73.55 s before the mix):
  - tapexray.py (chamber, peel, eye, finger, desk, time; 786 lines; a made-up roll, no brand, no faces, no dose, nothing about a risk
    at home): chamber: the roll in a glass jar flashes as the air is pumped out (hook; fix4: the same jar with the air gone, the
    flashes appear; cta; the closer for the cover); peel: clear plastic and sticky glue (break1), electrons jump across the gap from
    the roll to the sticky side (fix1), a steady pull should glow steadily (break2), stick, slip, stick, slip and a burst of
    electrons each time (fix2), the reveal; eye: a flash is gone before a blink (break3); finger: the X-ray picture of a finger
    (fix3); desk: peeling in normal air makes nothing (break4), the end of the roll hides (tag); time: one flash is a billionth of
    a second, the first clear tape, 1930 (stat).
  - dashcam.py (dash, card, lock, power, park, meteor; 797 lines; a made-up cartoon cam and car, no brand, no faces, no real crash
    shown): dash: the view through the windshield, the cam records (hook, cta, the closer); card: a small card and its bar fill
    (break1), six clips in a row where the newest writes over the oldest (fix1), the same row with one clip locked and skipped
    (reveal); lock: a crash clip about to be written over (break2), the car stops hard and the sensor locks the clip (fix2); power:
    the car's power goes off (break3), a battery or a capacitor saves the last clip (fix3); park: hours of an empty street (break4),
    the cam waits and wakes on a bump or a person walking by (fix4, tag); meteor: 2013, one meteor, most videos from dash cams
    (stat).
  - shampoo.py (hair, mix, mol, grab, rinse, foam, ph, bottle; about 950 lines; a made-up bottle, no brand, no faces, a hair
    strand drawn as a thick curved line): hair: a strand with oil blobs, rinse drops, a clock, the oil stays (hook); mix: oil in a
    glass of water breaks into drops and joins again (break1); mol: a molecule with a water-loving head and an oil-loving tail, drops
    run to the head and blobs to the tail (fix1; the reveal); grab: twelve loose molecules (break2), they gather around an oil ball
    with the tails in and the heads out and lift it (fix2); rinse: three balls sit in the hair (break3), the heads glow and the
    rinse carries the balls away (fix3); foam: a mound of bubbles (break4), the "!" and a foam-is-not-cleaning row, then the foam
    spreads the shampoo (fix4); ph: a 0-14 bar with the hair and plain water above and the bottle below (stat 5 / 7 / 5, ACID /
    BASE); bottle: a bobbing bottle with a short foam stream and the tag cards RINSE / LATHER (cta, closer, tag).
  - Lessons: (1) `v2_check.py ... nostills=0` STILL SKIPS THE STILLS: every option value is a truthy string, so leave `nostills`
    out when the stills are wanted. (2) A "?" mark must stay away from the alert badge at (950, 520) (radius about 56): shampoo's
    mix, rinse and foam "?" first sat under it and moved to (925, 800), (860, 720) and (800, 700). (3) A beat whose picture starts
    on the spoken word can be EMPTY for a second after the cut: pop the picture in at `s("fixN") + 0.05`, and time what arrives (the
    drops, the blobs) to the spoken word (`T["water"]`, `T["oil"]`), not to the cut. (4) A foam stream or a tag card that reaches
    the chip row or the follow pill is a defect even if the sweeps are clean: shorten it and keep cards inside x 90-990. (5)
    `clamp` as a local name shadowed the helper in tapexray's chamber set; do not reuse helper names for local variables. (6) The
    Arabic stat-card lesson of the Dec 3 evening run held: digits or short Latin only in the big value, and check_arabic_font was
    run before the push. (7) Writing a 950-line scene in chunks (the first with Write, the rest with `cat >> file <<'PYEOF'`, an
    `ast.parse` after each) worked again; the data constants (strand points, seeded RNG blobs, foam bubbles) belong at the top so
    every set can read them. (8) A FRAME CUT FROM THE
    FINISHED VIDEO IN THE LAST 0.12 s BEFORE A BEAT'S CUT LANDS IN THE WHIP PAN: the picture has slid down about 300 px, the
    caption sits over it and the background shows vertical streaks. Shampoo's stat frame at 64.9 s looked like a layout defect
    (the caption "WAY TOO" over the pH bar) and was only the whip; cut the stat frames at s3 + 0.25 s (before the cut at
    s("closer") - 0.12), not at the end of the beat. (9) A two-line English cover title (STICKY / TAPE) lifts "CONGRATS, YOU JUST
    BUILT" by about 150 px against the one-line Arabic title, so it can meet the picture's lower edge: check the English covers of
    long names in a crop of y 1040-1700 and leave room under the closer picture (about 60 px) when the title is two words of
    six letters or more.
- Produce: ONE run, no re-render: run 47419918365 (`only=ep148-tapexray,ep149-dashcam,ep150-shampoo`, langs en,ar,
  dispatched 20:34:14Z on a24c81bf): plan 20:34-20:38Z (the checkout alone took 4 minutes), then the three make jobs side by side
  from 20:38:21Z (checkout 3 min, the apt and Python-package steps about 2 min, the cache and models steps, "Make the videos"
  from 20:43:40Z for tapexray and dashcam and 20:44:56Z for shampoo): video done in 390 s EN / 395 s AR (tapexray), 301 / 305
  (dashcam), 306 / 301 (shampoo); the make jobs ended 20:54:36Z (dashcam), 20:55:56Z (shampoo), 20:57:44Z (tapexray); collect
  d9c76bd7 at 21:00:58Z; 26.7 minutes from dispatch to collect, no hang. Results (all inside the gates: English 61-78.5 s, Arabic
  60.5-80 s): tapexray EN 73.40 s / AR 75.03, dashcam EN 72.00 / AR 73.17, shampoo EN 73.90 / AR 73.57; all -14.0 LUFS, peaks
  -1.8 / -1.8, -2.0 / -1.9 and -2.2 / -2.2 dBFS, `issues: []`, covers true; 12.4 / 12.6, 10.6 / 10.3, 12.1 / 11.7 MB. Whisper
  small on the English mixes (report.json `mix_word_errors`): tapexray 1/210 (line 4 "pull" heard as "pole"), dashcam 1/203
  (line 11, "a sensor" said as "the sensor"), shampoo 3/204 ("here is" / "5" / "7" as "here's", "five", "seven"): small
  mishearings and number formats. QA sheets and all six covers looked at in both languages (the right picture under every beat,
  no overlaps); the Arabic stat cards checked in frames cut from the finished videos across the stat beat (1 NS / 1 / 1930, CAM
  / 1 / 2013, 5 / 7 / 5, each with its Arabic label: no empty boxes). One cosmetic point, accepted: on the ENGLISH cover of 148
  the title wraps to two lines ("STICKY" / "TAPE"), so "CONGRATS, YOU JUST BUILT" sits a few pixels (under 20) over the lower edge
  of the jar's gauge box; it reads fine and stays inside the grid crop (the Arabic cover has one line and no overlap).
- Pages: retired 130 (media/ep130-halo-{en,ar}.mp4; both Studio uploads are in youtube/ledger.json and its English slot
  passed Dec 3 14:00Z) in the scenes commit a24c81bf with [skip ci] (a commit touching media/ starts a posting run): media/ is
  1,351,733,527 bytes (1.35 GB, 65 files) with 148-150 (1,304,668,638 bytes with 145-147). THE PAGES RUNS OF THE PRODUCE COMMIT
  d9c76bd7 (21:01:08Z) WERE CANCELLED by the Higgsfield runner's run 254, which pushed three times in six minutes (820dc938 at
  21:03:23Z, ae7e413f at 21:08:16Z, 6dca5f1b at 21:09:07Z; the runs on 820dc938 and ae7e413f were cancelled at 21:08:45Z and
  21:09:19Z); the run on 6dca5f1b (47425752834, 21:09:14Z-21:24:42Z, no other push meanwhile) succeeded and contains d9c76bd7, so
  the site carries all three. THE PAGES RUN TOOK 15.5 MINUTES (the build 8 min, most of it the checkout; the deploy 7) against 7
  minutes for the run on a24c81bf at 20:34Z: with media/ at 1.35 GB a clean window is long and the deploy step runs close to a
  10-minute limit; if a deploy ever fails on a timeout, re-run its failed jobs and keep media/ from growing (retire a build only by
  the rule below). Next retirement: none. Builds 131-150 must STAY in media/ until their English Instagram + TikTok are posted (by
  hand or after Dec 10), because post.py waits for the file; media/ keeps growing (about 70 MB for each run's three builds).
- Posts (b753ec5e, pushed 21:24:5xZ WITH [skip ci], after the Pages run on 6dca5f1b (it contains the produce commit
  d9c76bd7) had succeeded at 21:24:42Z; state/buffer-quota.json read first: English 2, Arabic 0, seen Dec 1 21:39Z, resets Dec
  10 06:32:59Z / 08:15:09Z): posts/ep148-tapexray.yml, ep149-dashcam.yml, ep150-shampoo.yml, each `date: 2026-12-06`,
  `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`, `studio: 1`; EN at 14:00Z / 16:30Z / 19:00Z Dec 6, AR at.default
  08:00Z / 11:00Z / 14:00Z Dec 6, at.tiktok 08:30Z / 11:30Z / 14:30Z Dec 6 (each turned back into PT with
  `TZ=America/Los_Angeles date -d` and scanned against posts/*.yml in every lane: no clash within 20 minutes); titles "Why Does
  Sticky Tape Make X-Rays When You Peel It? 🩻", "How Does a Dash Cam Never Run Out of Space? 🚗", "How Does Shampoo Get the Oil Out
  of Your Hair? 🧴"; `next:` a dash cam 🚗 -> shampoo 🧴 -> a bicycle chain 🚲 (151). Captions: all 18 (3 platforms x 2 languages x
  3 builds) went through post.py's own `caption_for` and `check_post` (4-5 hashtags, 554-1,460 characters, no problem); import
  scripts/post.py with `python3 -I` (sys.path to scripts/) and call them yourself, because `post.py --preview` skips held targets.
  The English SEO texts carry no "Facts as given by ..." line (136-147 have none either).
  RESULT: no posting run started (the push carried [skip ci]: the Actions list shows only the Pages run on b753ec5e, and a Tools
  run on 6dca5f1b that another chat started at 21:22:30Z) and no state/ep148-150.json exists, so the English Instagram + TikTok of
  148-150 are NOT on Buffer, like 131-147; Arabic Instagram + TikTok and every YouTube target stay on hold (`studio: 1`: the
  main chat uploads 148-150 in Studio); English 2 / Arabic 0 unchanged (nothing read, nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-150 (nor 151 on, nor the show's sm11-sm13) before Dec
  10 06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/ and
  posts/); he is told first in the message. (2) 131-150 do NOT have en.instagram / en.tiktok on hold, so post.py would try them on
  any posting run: with 2 requests left a run only spends them on channel reads, and once a queue place is free it would try 131,
  get "allowance used up" and count one of its 3 tries. If a posting run is expected before Dec 10, put en.instagram and
  en.tiktok of 131-150 on hold first. (3) THE EVENING RUN OF DEC 4 (151-153) finds English at 2 as well: push its posts with
  [skip ci], dispatch nothing, say so first in the owner message; its slots are Sunday Dec 6 PT's last three (see DATES above). (4)
  When English requests are back: move the `at:` of the waiting posts to free future slots BEFORE the run (post.py turns a past
  `at:` into now + 2 min, so several posts would go out together and the `next:` chain would be out of order).

## Dec 4 2026 (show run, 13:17 PT): Survival Mode 14 "You vs Danger" (sm14) for Sat Dec 5; the fourth show episode made only of STYLE v4 builds
- TODAY Fri Dec 4 PT, TOMORROW Sat Dec 5 PT. Run 13:17-14:10 PT; hand-off done about 14:00 PT (main 812d6d57 for the shorts, posts and
  texts; `show` branch replaced by handoff.py).
- Step 0. A Tools status run (47427991302, 13:22 PT, state commit 46233d5b) refreshed state/*.json; state/buffer-quota.json is unchanged
  (read again at 14:03 PT): English 2, Arabic 0 (seen Dec 1 21:39Z), resets about Dec 10 (06:33Z / 08:15Z); no Buffer request was spent.
  `yt_desk.py check`: nothing overdue. The ledger shows the main chat uploaded sm13 at 16:53-17:00 PT on Dec 3 (ids in the project doc).
  list_triggers (recurring false) at 14:05 PT: the main chat's afternoon round is set for 00:45Z Dec 5 (16:45 PT today), its evening
  round for 05:30Z (21:30 PT). The Arabic TikTok posts of sm03 and sm04 still read "error" (TikTok's "potential spam", Nov 23-24): not
  requeued, Arabic has 0 requests. posts/sm11.yml to sm13.yml still hold all six targets.
- Pick: plugpin (137), manhole (132), sidemirror (138), cabinlights (140): four STYLE v4 builds, Miles in English and Mansour in Arabic,
  one calm voice through each cut. Idea: FOUR SMALL THINGS THAT KEEP YOU SAFE FROM DANGER, "No shock. No fall. No crash." (بدون صعقة. بدون
  سقوط. بدون حادث.). Order = the kitchen, the street, the highway, the cabin. Worlds THE KITCHEN / THE STREET / THE HIGHWAY / THE CABIN
  (المطبخ / الشارع / الطريق السريع / الكابينة); bosses THE SHOCK / THE FALL / THE CRASH / THE DARK (الصعقة / السقوط / الحادث / الظلام);
  stamps A SHOCK / A TRUCK / BLIND SPOT / LIGHTS OUT (صعقة / شاحنة / نقطة عمياء / ظلام); joke row `TIMES YOU GOT HURT 0` (كم مرة تأذيت؟);
  line 8 "nobody got hurt. Not even your bare foot on a plug." Chips only from the builds' scripts (3 pins, 1947, 1984; 60 cm, 100 kg, 0;
  USA, EU, 1; 20-30, 2, EXIT). The ribbon has a shield (`ribbon_icon: shield`, `ribbon_crossed: false`); the cold open reuses the bolt,
  down-arrow and airbag icons, so no new icon and no change to layout.py or build_show.py. The builds were chosen because their media is
  still in media/ (no history deepening). cabinlights (140) posts today 16:00 PT, so it is out before the show's Dec 5 slots.
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 677 characters / 135 words, AR 572 characters / 94 words. check_plain OK. Whisper small
  (sherpa-onnx, model fetched with curl from the k2-fsa release as the README says, about a minute): EN only the digits "one/two/three"
  heard as "1/2/3" (3 of 135 words); AR weak lines none (worst line 4 at 11%). No retakes. Cost 1,249 voice characters (EN 677 + AR 572;
  closing lines reused), one voice run (47429362565, 21:31Z, 5 minutes).
- Shots (flash + thumbnail), picked from contact sheets of both languages, each language with its own time where the builds differ:
  plugpin 16.0 / still 16.6 (the toaster glowing pink with sparks and the red "!": 15.5-18.6 s in English, 14.5-17.4 s in Arabic);
  manhole EN 26.1 / 26.4, AR 28.8 / 29.0 (the truck over the shaft: it is above it 26.0-27.0 s in English and 28.8-29.8 s in Arabic;
  the default shots, 27.4 and 29.7, caught a truck that had left the frame); sidemirror EN 41.1 / 41.5, AR 42.8 / 43.0 (the blue car,
  its view cones and the orange car beside it); cabinlights EN 14.3 / 14.5, AR 14.8 / 15.0 (the big eye in the dark; the English build
  cuts to the cabin at about 15.5 s, which the default window hit). The 25-frame windows were looked at on a 24-tile strip, both languages.
- Cuts (QA): English full 4:46.1 (-14.0 LUFS, true peak -2.1 dBFS; 86.9 MB from the mux, 81.3 MB after the copy re-encode at crf 22;
  chapters 0:00 0:12 1:18 2:19 3:26 4:25), short 1:28.1 (-14.0, -2.0; 28.8 MB at crf 21); Arabic full 5:04.0 (-14.0, -2.1; 86.6 MB from
  the mux, 81.3 MB at crf 22; chapters 0:00 0:13 1:20 2:26 3:37 4:41; a few seconds over 5:00, as sm11's 5:09), short 1:31.6 (-14.0, -1.9;
  28.4 MB). Looked at: the stills sheets before the long renders, then contact sheets pulled from the FINAL files (every 5 s from both
  full cuts, every 3 s from both shorts, both cold opens at 4 fps, the level 3 and level 4 clear panels at 1 fps, the results card and last
  frame of both full cuts, both thumbnails): words readable, the right boss on each level, Arabic right to left, the YouTube card on both
  shorts, the subscribe pill on the last frame of the full cuts. Only blemish: a fading caption ghosts behind the score of the English
  level 4 clear panel for a frame or two. Render on 2 CPUs, the four cuts overlapping (13:43-13:57 PT): frames of the full cuts 608 s (EN)
  and 629 s (AR), shorts 284 s (EN) and 302 s (AR). "Broken pipe / Error muxing a packet" at the end of the full renders is harmless
  (8,582 and 9,120 frames counted).
- LESSON, the full cut is VERTICAL (1080x1920) like the short: tile the contact sheets from it at 270x480 (6x2), not 16:9; the first
  sheet I made at 480x270 came out squashed and had to be redone.
- Hand-off: media/sm14-en.mp4 + media/sm14-ar.mp4, posts/sm14.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm14.yml (date 2026-12-05), on main with [skip ci] (no posting run, no
  Buffer request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short 12:15
  on Sat Dec 5 (again "push negotiation failed; proceeding anyway", then pushed, with GitHub's size warning for the two full cuts).
  sheet.json, both full cuts, both thumbnails and both shorts answer 200 with the exact sizes (81,301,579 / 81,317,295 / 152,783 /
  134,480 / 28,807,757 / 28,402,266 bytes). The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's easy dialect;
  the Arabic TikTok text has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm14's TikTok +
  Instagram shorts stay on hold in posts/sm14.yml (its header says so), like sm11's to sm13's; a release now would only spend the last 2
  requests. The owner's call: upgrade Buffer's API, or post media/sm11-*.mp4 to media/sm14-*.mp4 by hand (captions in posts/), or wait
  for the reset. YouTube is not affected. The next show run expects the same for sm15.
- Stock after sm14 (stock.py): the Mansour group lists 30 builds, 29 without hagiasophia. Free at the next run (Dec 5, 13:17 PT): taipei,
  petronas, chairlift, resurfacer, eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all
  posted), offside (121), popcorn (123), blackbox (124), velcro (131), dubaifountain (134) (posted by Dec 3), toothpaste (136),
  fanswitch (139), contrail (141) (post Dec 4 06:00, 13:30, 18:30 PT) and stethoscope, babyscan, coalarm (142-144, post Sat Dec 5
  06:00-11:00 PT): 23. NOT free yet: hearingaid, highlighter, bathscale (145-147, Dec 5 13:30, 16:00, 18:30 PT) and tapexray, dashcam,
  shampoo (148-150, Sun Dec 6 06:00-11:00 PT). Ideas still stand: the wind (taipei, petronas, eastgate, bahrainwtc), crossings
  (harbourbridge, akashi, chairlift), the factory (sodacan, floatglass, towercrane + one).
- Project doc claude/build-it-4-minute-show.md updated (status row 14, row 13's YouTube links from the ledger, the episode 14 format
  bullet, its shots and voice cost, stock counts).

## Dec 4 2026 (evening run, 18:37 PT): 151 the bicycle chain, 152 the day-night mirror, 153 polarized sunglasses (STYLE v4, Saudi-dialect Arabic; post Sun Dec 6 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 151-153 cannot go on
  Buffer (the same wall as 131-150); nothing was dispatched to Buffer (no status, no metrics, no post run) and the post files
  went up with [skip ci].**
- TODAY Fri Dec 4 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 5), TOMORROW Sat Dec 5 PT is full (142-147:
  the two runs of Dec 3), and Sunday Dec 6 PT's first three hold 148-150 (the midday run of Dec 4), so 151-153 take Sunday's last
  three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 6 / 00:00Z / 02:30Z Dec 7), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z
  / 23:00Z Dec 6), AR TikTok 09:30 / 12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 6; 3 h after 150's 06:30 PT, then 3 h apart).
  Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across posts/*.yml
  (EN gaps 2.5 h, AR gaps 3 h, no clash). YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held
  (allowance 0). NEXT FREE SLOTS (the midday run of Dec 5, builds 154-156; 153's line 10 promises 154, freezer burn): MONDAY DEC 7
  PT IS EMPTY, so its first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 7), AR Instagram 00:00 / 03:00 / 06:00
  PT (08:00Z / 11:00Z / 14:00Z Dec 7), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z Dec 7; 9 h after 153's 15:30 PT
  Sun). The evening run of Dec 5 would take Monday's last three (EN 13:30 / 16:00 / 18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT,
  AR TikTok 09:30 / 12:30 / 15:30 PT). Verify every one with `TZ=America/Los_Angeles date -d` before writing it.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads). By the
  state files (last written Dec 1 21:39Z) only 130's English Instagram + TikTok was ever on Buffer of 130-153; not re-read from
  Buffer, so how many builds went out today is not known. Entry in claude/build-it-performance.md (no new numbers).
- LINEUP (21221c58, pushed first): 151-153 taken; 161 cotton candy, 162 the spam filter, 163 the first webcam appended from
  higgsfield/ideas.md; ten entries ahead (154-163: 154 freezer burn, 155 the plasma ball, 156 the soap bubble, 157 the stud finder,
  158 the car differential, 159 aerogel, 160 the water-pushing spray, 161-163 as above).
- Research: WebSearch returned only lists of links in this run, so every fact comes from the researched entries in
  higgsfield/ideas.md and the LINEUP lines (their pages are named there); nothing was added from memory.
- Scripts: EN 203 / 205 / 204 words and 1,047 / 1,049 / 1,117 characters, AR 138 / 136 / 137 words and 753 / 813 / 745
  characters (white Saudi dialect; AR 136-138 is the top of the 122-138 range); check_plain OK; check_hook: every rule passes on the
  scripts (hook 12 / 15 / 13 English words, 10 / 9 / 9 Arabic, one picture, grades 5.9 / 4.4 / 3.1), but WITH THE REAL VOICES three
  timing lines FAIL, see HOOK TIMING below. Facts: 151 a good bike chain delivers about 98 percent
  of the leg power; it is a loop of tiny rollers, so a tooth pushes a roller that turns
  instead of scraping; one link can open (a small tool presses out its pin, or a quick link clicks shut); an old chain does not
  stretch, the pins inside wear thinner so each link sits farther apart; more gears means a thinner chain (thinner than a pencil with
  thirteen gears); twenty steps of a new chain are ten inches and ten and a sixteenth is worn out (no inventor: the pages differ);
  152 the glass of a rear-view mirror is a thin wedge, its front makes a weak picture (about 4 percent of the light) and its shiny
  back a strong one; the tab tilts the mirror so the strong picture swings away from your eyes and the dim one stays; by day you flip
  it back, at night the road is dark so a dim copy still shows headlights; 1959 a carmaker used a magnet to flip it (no brand, and
  not called auto-dimming); today an electric current darkens the glass itself; flip tabs began in the 1930s; 153 glare off a
  lake or a road mostly wiggles sideways; the lens filter passes only up-and-down light, so sideways light stops and glare fades;
  light off metal or an upright window does not mostly wiggle sideways, so a metal car door looks the same; the test is a shiny car
  hood seen through one lens, turned a quarter turn (90 degrees); the tag says a phone that goes dark when you tilt your head is
  not an update. No Brewster's angle, no percent of glare, no year, no health or driving advice, no brand.
- Voices (one voice run per kit at 02:56Z Dec 5, first takes kept; voice lengths, the video is about 3.1 s longer): bikechain EN
  71.77 s / AR 72.02, nightmirror EN 70.47 / AR 75.77, polarized EN 74.31 / AR 70.26; eleven_v4, Miles stability 0.5 (EN) and
  Mansour with the Saudi dialect (AR), tempo 1.0, nothing sped up. TWO VOICES ARE CLOSE TO THEIR LIMITS: polarized EN 74.31 s is
  0.7 s under the 75 s `max` in voices.yml (a longer voice is sped up by the voice job) and nightmirror AR 75.77 s is 1.2 s under
  its 77 s; voice + 3.1 s must also stay inside the gates (English 61-78.5 s, Arabic 60.5-80 s), which they do (about 77.4 s and
  78.9 s). Length follows CHARACTERS more than words: English 1,047 chars = 71.8 s, 1,049 = 70.5 s, 1,117 = 74.3 s (0.067 s per
  character); Arabic 745 = 70.3 s, 753 = 72.0 s, 813 = 75.8 s (0.094 s per character). So keep an English script under about 1,120
  characters and an Arabic one under about 810, or a slow take hits the speed-up or the gate.
- HOOK TIMING (check_hook with the real voices, which I ran only AFTER the produce run: the rule says run it again after the voice job
  and fix before animating, and I skipped that step): line 2 must END by 9.5 s (EN) / 10.0 s (AR) and the hook at most 5.0 / 5.5 s. The
  hooks all pass (EN 3.7 / 4.3 / 4.0 s, AR 4.9 / 5.4 / 4.7 s). Line 2 ends at EN bikechain 9.1 s ok, nightmirror 9.1 s ok, polarized
  9.6 s FAIL by 0.1 s; AR bikechain 10.3 s FAIL by 0.3 s, nightmirror 10.7 s FAIL by 0.7 s, polarized 9.5 s ok. SHIPPED AS THEY ARE, per
  the rule "if a FAIL remains, ship and say why in these notes": the misses are 0.1-0.7 s; a fix means new takes for lines 1-2 and a
  produce run of about 25 minutes per language; and the main chat uploads builds with `studio: 1` to YouTube in its rounds (the next at
  05:30Z Dec 5 = 21:30 PT), so a later re-render would leave the Studio versions different from media/. The Nov 28 test found no lift
  from the hook rules yet (73 on against 64-72). If the owner wants them fixed: polarized EN line 2 loses "together" (no anchor sits on
  it), bikechain AR line 1 loses "حوالي" or line 2 about 0.3 s, nightmirror AR loses "الوسط" from line 1 (its on-screen label
  "مراية السيارة الوسط" changes with it) and "السيارات" from line 2; then new takes, `v2_check` anchors, and produce with `only` and
  `langs` for those languages. NEXT RUNS: run check_hook AFTER the voices exist and rewrite before animating; with Miles keep line 1 at
  about 13 words and line 2 about 13, and with Mansour line 2 at 6-8 words (the lesson of the Nov 29 evening run above).
- Scenes (LOOK = 3, each set names its light; all three: anchors all found in both languages, stills of both languages looked at at
  every beat, sweeps clean, save/restore balanced in both languages (EN 300 / 295 / 310 frames, AR 301 / 316 / 294 frames),
  check_arabic_font 0 in all three (the stat cards' big values are digits or short Latin: EN "20" / "10" / "1/16", "4%" / "1930s",
  "1/4" / "90°"; AR the same digits with Arabic labels), covers inside the grid crop; EN "BICYCLE CHAIN", "DAY-NIGHT MIRROR",
  "POLARIZED SUNGLASSES"; AR "جنزير دراجة", "مراية سيارة", "نظارة شمس مستقطبة"; line counts 14 / 14 / 14 and cover time ("closer", 0.5)):
  - bikechain.py (drive, teeth, open, wear, gears, ruler, leg; 1,130 lines; a made-up chain, no brand, no faces; the chain is
    drawn as an X-ray, the plates see-through so the rollers show): drive: the whole drive train with the chain running (hook, cta,
    closer); teeth: bare pins scraping the gear teeth (break1), rollers turning on the teeth (fix1, the reveal); open: a loop with
    no ends (break2), a pin pressed out and a quick link clicking shut (fix2); wear: a new and an old chain, rubber against steel
    (break3), a worn pin and sleeve and the step that grows (fix3); gears: a wide chain rubbing the next gear (break4), more gears
    and a thinner chain, thinner than a pencil (fix4); ruler: twenty steps, ten inches, ten and a sixteenth (stat 20 / 10 / 1/16);
    leg: the grease stripe on a trouser leg (tag).
  - nightmirror.py (road, side, wedge, dn, auto, facts; 1,148 lines; a made-up mirror and car, no brand, no faces, an eye icon
    only): road: the mirror seen from the driver's seat with a bright and a dim picture of the road (hook, cta, closer), a hand
    reaching for the tab (break4), the car behind with blinding lights (tag); side: the side view, a car behind, the wedge mirror
    and the eye, the tab tilting the mirror (break1, break2, fix2, the reveal); wedge: the glass cross-section zoomed, a weak ray off
    the front and a strong one off the shiny back (fix1); dn: a day panel and a night panel seen in the dim mirror (break3, fix3);
    auto: a magnet flipping the tab in 1959 and an electric current darkening the glass today (fix4); facts: a light bar with the 4
    percent and a short timeline (stat 4% / 1930s).
  - polarized.py (lake, bounce, filter, tiles, hood, phone; 1,009 lines; a made-up lake, car and phone, no brand, no faces): the
    wiggle direction of light is drawn as a double-headed arrow (horizontal = sideways, vertical = up-and-down; the picture is ours,
    as the LINEUP asks); lake: a lake with stones under a white glare and a pair of sunglasses over it (hook, break1, cta, closer);
    bounce: sunlight hits the water and the glare leaves with mostly sideways arrows (fix1); filter: arrows of every angle stream
    into a lens whose grille of vertical slats passes the up-and-down ones and stops the sideways ones (break2, fix2, the reveal);
    tiles: four split tiles, "no lens | polarized lens", on water, a road, a metal door and an upright window (break3, fix3);
    hood: two identical pairs (break4), then one lens turned in front of a car hood, the glare going stronger and weaker (fix4, stat
    1/4 TURN / 90° DEGREES); phone: a phone screen going dark as the head tilts (tag).
  - Lessons: (1) A PICTURE KEYED TO A SPOKEN WORD CAN LEAVE A PANEL EMPTY FOR SECONDS: nightmirror's hook mirror stayed black for
    3.9 s in Arabic because the bright picture waited for the word "قوية"; the first picture of a beat belongs at `s("hook") + 0.3`
    and only what ADDS to it (labels, cards, arrows) is keyed to words. (2) A second panel or card that arrives late leaves a big
    empty area: lay the first one out so it stands alone and let the second slide in from below (nightmirror's day panel starts at y
    = 800 and slides to 610 when its words arrive; `auto` card A is offset 190 px with `a_off` until card B comes). (3) Small cards
    read poorly on a phone: nightmirror's `auto` mirrors went from scale 0.58 / 0.62 to 0.70 / 0.74 and the magnet from 0.5 to
    0.6 (retune the tip and knob positions with them). (4) Polarized: a card with no words under it looks unfinished (the `bounce`
    compass card needed `self.say(c, "sidew", ...)`); a check badge needs a window long enough to read (`fixNend = max(min(X + 1.0,
    s(next) - 0.6), X + 0.1)`); a pair must not enter before its panel (`T["sung"] = max(T["sung"], s("hook") + 0.7)`); packets
    of light at scale 0.8 were too small, 0.95 reads; the break4 glasses were too small until the "?" moved to x = 915 and the pairs
    grew (now r 120, gap 270). (5) AN ARABIC KEY MUST NOT BE THE START OF ANOTHER WORD IN THE SAME LINE: bikechain's "ten" card is keyed
    to "إنشات" (inches) because the substring "عشر" sits inside "عشرين" (twenty) and "ستة عشر" too; nightmirror's "4%" card is keyed to
    "أربعة", so in Arabic it arrives about 3.5 s into the stat beat and the light bar carries the first seconds: that is fine, but
    do not key a card to a word that comes after the beat's middle. (6) A contact sheet frame cut in the first 0.3 s of a beat is
    the whip pan and looks empty (nightmirror's stat beat at 62.7 s): sample at the beat start + 0.4 s before calling a beat empty.
    (7) CHARACTERS, NOT WORDS, SET THE LENGTH (see Voices above): polarized EN 1,117 characters = 74.3 s, 0.7 s under voices.yml's
    75 s `max`; keep English under about 1,120 characters and Arabic under about 810. (8) The cover title is read from the script's
    CLOSER line by bik/cover.py (the words after "you just built" / "كذا صنعت"), not from TITLE or the chip: nightmirror's Arabic
    cover reads "مراية سيارة" and polarized's "نظارة شمس مستقطبة" because line 13 says so; both looked right, so write line 13
    with the name you want on the cover. (9) RUN check_hook AFTER THE VOICES EXIST, not only on the scripts: three of the six
    voices missed the line-2 time (HOOK TIMING above), and the fix is cheapest before the scenes are animated.
- Checks: all six videos ok on the first render (-14.0 LUFS, peaks -2.0 to -2.1 dBFS, `issues: []`, covers true; EN 74.87 / 73.57 /
  77.40 s, AR 75.13 / 78.87 / 73.37 s, all inside the gates); QA sheets and all six covers looked at in both languages (the right
  picture under every beat, no overlaps; the Arabic one reads right to left); the Arabic stat beats looked at in ten frames each cut
  from the finished videos (20 / 10 / 1/16 with their labels, 4% then 1930, 1/4 then 90°: no empty boxes); Whisper small on the English
  mixes (report.json `mix_word_errors`): bikechain 3/204 ("98%", "13 gears" and "20 / 10 / 10 and a 16th" as digits), nightmirror
  3/208 (line 9 "car maker" for "carmaker", line 12 "4%" for "4 percent"), polarized 4/206 ("Lightoff metal" run together, "Some or not" for
  "Some are not", "The lens" for "A lens" in line 11): number formats and small mishearings; Arabic voices:
  no weak lines (`problems` null on every line).
- Produce: ONE run, no re-render: run 47476232070 (`only=ep151-bikechain,ep152-nightmirror,ep153-polarized`, langs en,ar, dispatched
  03:59:57Z on c6b71a65): plan 04:00:00-04:03:39Z (the checkout alone took 3.6 minutes), then the three make jobs side by side from
  04:03:41Z (checkout 2.6-4.4 min, the apt and Python-package steps 1.3-1.4 min, no hang; "Make the videos" 04:08:45Z-04:22:17Z
  polarized, 04:09:46Z-04:24:15Z nightmirror, 04:10:42Z-04:24:46Z bikechain: video done in 385 s EN / 370 s AR (polarized), 395 / 419
  (nightmirror), 393 / 396 (bikechain)), collect 04:24:54Z-04:28:58Z (checkout 3.7 min), produce commit d743e427 at 04:28Z (with [skip
  ci] in its message, so no posting run); 29.0 minutes from dispatch to the commit. Results: bikechain EN 74.87 s / AR 75.13, nightmirror
  EN 73.57 / AR 78.87, polarized EN 77.40 / AR 73.37 (the two long ones, nightmirror AR and polarized EN, are 1.1 s and 1.1 s under their
  gates); file sizes 13.9 / 13.8, 11.0 / 11.1, 13.4 / 12.0 MB.
- Pages: nothing retired (builds 131-150 must STAY in media/ until their English Instagram + TikTok are posted, because post.py waits
  for the file; 130 went last run). media/ is 1,484,263,858 bytes (1.48 GB, 73 files) with 151-153 and the show's sm14 (1,351,733,527 bytes
  with 148-150). THE PAGES RUN ON THE PRODUCE COMMIT d743e427 (47478873421, 04:28:57Z-04:35:17Z, 6.3 minutes; its twin 47478872830 was
  cancelled at once, no other push meanwhile) SUCCEEDED, so the site carries 151-153; the posts push 9080f589 started another one
  (47479645775). Last evening's run took 15.5 minutes at 1.35 GB because pushes overlapped and the checkout was slow: a Pages run needs a
  clean window of 7-16 minutes, and if a deploy ever fails on a timeout, re-run its failed jobs. media/ grows about 75 MB for each run's
  three builds plus the show's cuts (sm14 added 57 MB).
- Posts (9080f589, pushed 04:37:30Z WITH [skip ci], after the Pages run on the produce commit had succeeded at 04:35:17Z;
  state/buffer-quota.json read first: English 2, Arabic 0, seen Dec 1 21:39Z, resets Dec 10 06:32:59Z / 08:15:09Z):
  posts/ep151-bikechain.yml, ep152-nightmirror.yml, ep153-polarized.yml, each `date: 2026-12-06`, `hold: [en.youtube, ar.youtube,
  ar.instagram, ar.tiktok]`, `studio: 1`; EN at 21:30Z Dec 6 / 00:00Z / 02:30Z Dec 7, AR at.default 17:00Z / 20:00Z / 23:00Z Dec 6, at.tiktok
  17:30Z / 20:30Z / 23:30Z Dec 6 (each turned back into PT with `TZ=America/Los_Angeles date -d` and scanned against posts/*.yml in every
  lane: EN gaps 2.5 h, AR gaps 3 h, no clash); titles "How Does a Bike Chain Waste So Little Power? 🚲", "How Does the Tab on Your Rear-View
  Mirror Dim Headlights? 🪞", "How Do Polarized Sunglasses Cut Glare? 🕶️"; Arabic "كيف يضيّع جنزير الدراجة قوة قليلة؟ 🚲", "وش الزر الصغير تحت
  مراية السيارة؟ 🪞", "كيف تخفف النظارة المستقطبة لمعة الموية؟ 🕶️"; `next:` a day-night mirror 🪞 -> polarized sunglasses 🕶️ -> freezer burn 🧊
  (154), Arabic مراية السيارة -> نظارة الشمس -> حرق الفريزر. Captions: all 18 (3 platforms x 2 languages x 3 builds) went through
  post.py's own `caption_for` and `check_post` (4-5 hashtags, 577-1,416 characters, no problem; import scripts/post.py with `python3 -I`, sys.path
  to scripts/, `sys.argv = ["post.py"]`); every caption restates only facts in the scripts. RESULT: no posting run started (the Actions
  list after the push shows only the Pages run 47479645775) and no state/ep151-153.json exists, so the English Instagram + TikTok of
  151-153 are NOT on Buffer, like 131-150; Arabic Instagram + TikTok and every YouTube target stay on hold (`studio: 1`: the main chat
  uploads 151-153 in Studio); English 2 / Arabic 0 unchanged (nothing read, nothing spent).
  WHAT THIS MEANS: (1) Buffer takes no English Instagram/TikTok posts of 131-153 (nor 154 on, nor the show's sm11-sm14) before Dec 10
  06:33Z unless the owner upgrades Buffer's API (his call) or posts them by hand (videos and captions are in media/ and posts/); he is told
  first in the message. (2) 131-153 do NOT have en.instagram / en.tiktok on hold, so post.py would try them on any posting run: with 2
  requests left a run only spends them on channel reads, and once a queue place is free it would try 131, get "allowance used up" and count
  one of its 3 tries. If a posting run is expected before Dec 10, put en.instagram and en.tiktok of 131-153 on hold first. (3) THE MIDDAY RUN
  OF DEC 5 (154-156) finds English at 2 as well: push its posts with [skip ci], dispatch nothing, say so first in the owner message; its
  slots are Monday Dec 7 PT's first three (see DATES above). (4) When English requests are back: move the `at:` of the waiting posts to
  free future slots BEFORE the run (post.py turns a past `at:` into now + 2 min, so several posts would go out together and the `next:`
  chain would be out of order).

## Dec 5 2026 (midday run, 11:23 PT): 154 freezer burn, 155 the plasma ball, 156 the soap bubble (STYLE v4, Saudi-dialect Arabic; post Mon Dec 7 PT morning)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 154-156 cannot go on
  Buffer (the same wall as 131-153); nothing was dispatched to Buffer (no status, no metrics, no post run) and the post files
  went up with [skip ci].**
- TODAY Sat Dec 5 PT (`TZ=America/Los_Angeles date`; the run began 11:25 PT = 19:25Z), TOMORROW Sun Dec 6 PT is full (148-153: the
  midday run of Dec 4 took the first three slots, the evening run the last three), so 154-156 take MONDAY Dec 7 PT's first three:
  EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 7), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec
  7), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z Dec 7; 9 h after 153's 15:30 PT Sun, then 3 h apart). Every at:
  turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across posts/*.yml (90 lane
  items from Dec 5 12:00Z on, no clash within 20 minutes). The owner message says why the builds are not on Sunday: it was full.
  YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the evening run of Dec 5, builds 157-159; 156's line 10 promises 157, the stud finder): Monday Dec 7 PT's last
  three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 7 / 00:00Z / 02:30Z Dec 8), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z
  / 23:00Z Dec 7), AR TikTok 09:30 / 12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 7; 3 h after 156's 06:30 PT, then 3 h apart).
  After that Tuesday Dec 8 PT is empty again (the midday run of Dec 6 would take its first three). Verify every one with
  `TZ=America/Los_Angeles date -d` before writing it (done for these nine on Dec 5).
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads).
- LINEUP: 154-156 taken (pushed first); five entries appended from the researched sections of higgsfield/ideas.md (Dec 5, runs 275
  and 276, strings re-checked by fresh checker runs): 164 camera autofocus (section CH), 165 the Faraday cage / the microwave door
  (CC), 166 the green wave (CB), 167 sonar (CD), 168 the stiletto heel (CA). Twelve entries ahead (157-168), so the evening run
  (157-159) still finds nine ahead of it and needs no top-up. Left on the open list (not numbered): railway air brake (CF),
  welded rail (CG), Ethernet (CI), the standard rail gauge (CK), jackhammer (CL), image stabilization (CM), pile driver (CN).
- Scripts (the `kit/series/<kit>_lines.txt` and `_ar_sa.txt`): EN 200 / 201 / 205 words, AR 138 / 137 / 140 (a plain whitespace
  split, the same count as the Dec 4 notes; 156's Arabic is two words over the old 138 top and still ends 3.1 s under the 80 s
  gate); check_plain OK; check_hook passes. Facts, all from the LINEUP lines and their care notes: 154 freezer burn (ice leaves the
  food as vapor with no melting in between, sublimation; dry grey leathery patches; a loose wrap lets air in and the vapor frosts
  inside the bag; a freezer that warms and cools each time the door opens speeds it up; 0 F / -18 C or colder, eat within two to
  four months, write the date on the bag; food safety pages: still safe, just dry; no bacteria claim, no thawing rule, no brand);
  155 the plasma ball (a metal tip sends thousands of volts into mixed gases; one gas alone is a dull red blob, a little argon makes
  the threads, a tiny bit of xenon the flowers; glass blocks electricity, your hand is the easy way out because the body is mostly
  salt water; a tiny radio transmitter that can disturb cordless phones, Wi-Fi and laptop touchpads; about 35,000 swings a second;
  nothing about the gas pressure (Wikipedia contradicts itself) and nothing about pacemakers); 156 the soap bubble (a thin sheet
  of water between two layers of soap; plain water cannot hold a bubble; soap spreads back where the skin stretches; the skin pulls
  inward and a ball has the least skin for the air inside; water slides down and dries so the top thins; sugar or glycerin slows
  it; the colors are light bouncing off the front and back of the skin, two bounces that blend; the top turns black just before the
  pop; no direction for soap and surface tension (the pages disagree), no number, no brand).
- Voices (one voice run per kit at 19:43Z / 19:44Z Dec 5, first takes kept; voice lengths, the video is about 3.1 s longer):
  freezerburn EN 71.33 s / AR 68.91, plasmaball EN 70.07 / AR 71.53, soapbubble EN 71.55 / AR 73.81; ElevenLabs characters asked:
  EN 1,077 + 1,074 + 1,070 (3,221), AR 763 + 781 + 783 (2,327); nothing was sped up. ElevenLabs Pro after the run: 343,423 of
  613,234 characters used (56.0%), resets Dec 22 19:15:47Z, no overage.
- Hook check with the real voices (tools/check_hook.py, run before the animation and again after the produce run): all hook rules
  pass for all three kits in both languages. English hook 3.4 / 3.6 / 4.1 s (10 / 12 / 12 words, grade 4.8 / 1.9 / 1.9), first problem
  told by 7.8 / 7.6 / 8.3 s; Arabic hook 4.3 / 4.0 / 5.2 s (9 words each), first problem by 8.9 / 7.6 / 9.0 s (limit 10.0). The
  open loops read together: line 2 asks "why does frozen food do that", "why would light chase a finger", "where do the colors come
  from" and line 11 answers each. No re-render was needed.
- Scenes (LOOK = 3, every set names its light; for the first time all three share kit/episodes/b3mix.py, a `Mix` class with the
  beat phase, the per-beat camera, the background and foot, `say`, the "?" mark, `chipf`, `seq` (chips in time order, at least 0.8 s
  apart), `lab` (labels kept inside the frame), `cards` and `ui_common`; write new scenes as `class Scene(Mix, EpisodeV2)` and set
  STAT_XS, STAT_KEYS, STAT_W; freezerburn.py still keeps the same methods inline). Anchors all found in both languages, sweeps clean
  (EN 149 / 147 / 150 frames, AR 49 / 50 / 52 frames, slowest frame 0.36-0.73 s), save/restore balanced (freezerburn 298 / 289
  frames, plasmaball 293 / 299, soapbubble 299 / 308), check_arabic_font 0 in all three, covers inside the grid crop; EN covers
  "FREEZER BURN", "PLASMA BALL", "SOAP BUBBLE"; AR "حرق الفريزر", "كرة بلازما", "فقاعة صابون":
  - freezerburn.py (1,023 lines; sets steak, sub, bag, temp, cal, stat, pizza; a made-up steak and bag, no brand, no faces): steak
    with ice flakes and grey patches (hook, break1, cta, reveal, closer); sub = an ice cube that skips the puddle and rises as vapor
    (fix1, a dashed "NO PUDDLE" puddle crossed out); bag = a loose bag with air, then a vacuum sealer or a straw pulling the air out
    (break2, fix2); temp = the freezer door opens and the temperature curve spikes, then a flat 0 F = -18 C line (break3, fix3);
    cal = twelve months, then JAN-APR ticked for "within two to four months" (break4, fix4); stat = a thermometer and a month keypad
    with cards "0°F FREEZER" and "2-4 MONTHS" (AR "-18°" "الفريزر", "2-4" "شهور"); pizza = a frosted pizza at the back (tag).
  - plasmaball.py (869 lines; sets ball, tip, gas, glass, radio, stat, hand): the ball with the finger (hook, break1, cta, reveal,
    closer); tip = the bare electrode (fix1); gas = a dull red blob, then argon threads and xenon flowers (break2, fix2); glass =
    red crosses on the glass wall, then the body as the easy way out (break3, fix3); radio = rings out to a phone, a router and a
    laptop, then the devices moved away (break4, fix4, labels at 34 px so nothing meets the foot); stat = a sine wave, one card
    "35,000 SWINGS PER SECOND" (AR "35,000" "مرة بالثانية"); hand = a hand reaches for the ball, a heart (tag).
  - soapbubble.py (847 lines; sets bub, skin, stretch, round, drain, stat, pop): bub = a rainbow bubble with a sweep-gradient ring
    and small bubbles (hook, break1, cta, closer); skin = the bubble with a gold zoom ring that crossfades into the layers (water
    between two soap strips), a plain-water ghost bubble that pops with a cross, and in the reveal the light rays off the front and
    back that blend (fix1, reveal); stretch = a bubble inflating, a dashed red crack, then the soap strip healing (break2, fix2);
    round = a square wand with a round bubble, then a wobbly bubble that pulls into a ball (break3, fix3); drain = drops sliding
    down, a stopwatch, the top thinning, then sugar and glycerin cards (break4, fix4); stat = the three layers and a small bubble
    whose top turns black, one card "3 LAYERS IN THE SKIN" (AR "3" "طبقات في الغشاء"); pop = a finger reaches and the bubble
    bursts (tag). Fixed before the render: the first two seconds of fix1 were empty (the layers waited for the word "water"), the
    stat black cap was too small to see, and the English and Arabic cuts of the bubble were dull until the sweep ring went in.
    The Arabic contact sheet showed one frame with neither the bubble nor the layers (the two fades did not overlap): they now do.
- Produce: freezerburn run 47563517030 (dispatched 20:07Z, 26.7 min), plasmaball 47565915907 (20:31Z, 29.3 min), soapbubble
  47566948743 (20:42Z, 27.2 min); each run is plan (checkout, 2-6 min) + make (about 18-20 min) + collect (3-6 min), and produce.yml has no
  concurrency group, so a kit was dispatched the moment its checks passed and the runs overlapped. Results:
  | build | EN s | AR s | LUFS | peaks EN / AR | Whisper small on the EN mix | issues |
  | 154 | 74.43 | 72.00 | -14.0 | -2.0 / -2.1 | 7/200 (gray for grey, "0FH", "rap" for wrap) | none |
  | 155 | 73.17 | 74.63 | -14.0 | -1.8 / -2.1 | 7/203 ("maker's mixed", "touch pads", 35,000) | none |
  | 156 | 74.67 | 76.90 | -14.0 | -2.0 / -2.1 | 1/205 ("bubble's" heard as "bubble") | none |
  QA sheets and all six covers looked at; the stat beats of 154, 155 and 156 cut from the finished videos in both languages (every
  card shows, no empty box; in 155's Arabic the card comes with the words "خمسة وثلاثين"; in 156 the top of the small bubble goes
  black in both languages).
- Pages: nothing retired (builds 131-153 stay in media/ until their English Instagram + TikTok are posted). media/ is 1,562,255,193 bytes
  (1.56 GB, 79 files) with 154-156. THE PAGES RUN ON THE PRODUCE COMMIT 0bdf89d6 (47569530108, 21:09:19Z-21:16:15Z, 7.0 minutes)
  SUCCEEDED before the posts push (c3aa669a, then the notes abe9ae4d, 21:16:32Z, both [skip ci]); that push started one more Pages run
  (47570233940). All 18 captions pass post.py's check_post (4-5 hashtags, 438-1,388 characters). No posting run started and no
  state/ep154-156.json exists: the English Instagram + TikTok of 154-156 are NOT on Buffer, like 131-153.
- Posts: posts/ep154-freezerburn.yml, ep155-plasmaball.yml, ep156-soapbubble.yml (date 2026-12-07, `hold: [en.youtube, ar.youtube,
  ar.instagram, ar.tiktok]`, `studio: 1`, per-language at:, the Arabic text in the white dialect, the hashtags plain, the "next:"
  lines 155 "a soap bubble", 156 "a stud finder", 154 "a plasma ball"). Line 10 of 154 promises 155, of 155 promises 156, of 156
  promises 157 (the stud finder, the first of the evening run).
- Lessons of this run: (1) nothing may be drawn below about y 1245 (the foot rect from y 1250 is opaque), and a label of 34 px at
  dy + 130 under a device is the safe place; cards sit at y 1135. (2) Do not call a variable `R` in a scene file: it is the rect
  helper. (3) Entries in episodes.yml are indented two spaces under `episodes:`; check with `yaml.safe_load` before the push (a flat
  line broke the file once). (4) Write a long scene in pieces (one Write for the first part, then heredoc appends): one call with a
  whole 900-line file hit the output limit. (5) When two pictures swap, overlap their fades, or one frame shows neither; a
  contact sheet of both languages finds it. (6) Check the finished videos around the stat beat, not only the QA sheet: the QA
  frames land where a card may not have started yet.

## Dec 5 2026 (show run, 13:17 PT): Survival Mode 15 "You vs the Invisible" (sm15) for Sun Dec 6; the fifth show episode made only of STYLE v4 builds
- TODAY Sat Dec 5 PT, TOMORROW Sun Dec 6 PT. Run 13:17-14:15 PT; hand-off done about 14:05 PT (main e840a99d for the shorts, posts and
  texts; `show` branch replaced by handoff.py).
- Step 0. A Tools status run (state commit e146c374, 13:28 PT) refreshed state/*.json; state/buffer-quota.json is unchanged: English 2,
  Arabic 0 (seen Dec 1 21:39Z), resets about Dec 10 (06:33Z / 08:15Z); no Buffer request was spent. `yt_desk.py check` (read again at
  14:05 PT): nothing overdue. The ledger shows the main chat uploaded sm14 at 16:52-16:59 PT on Dec 4 (ids in the project doc). The only
  failed show targets are still the Arabic TikTok posts of sm03 and sm04 ("potential spam", Nov 23-24): not requeued, Arabic has 0
  requests. posts/sm11.yml to sm14.yml still hold all six targets. list_triggers (recurring false) at 14:07 PT: the main chat's
  afternoon round is set for 00:45Z Dec 6 (16:45 PT today), its evening round for 05:30Z (21:30 PT).
- Pick: babyscan (143), stethoscope (142), coalarm (144), contrail (141): four STYLE v4 builds, Miles in English and Mansour in Arabic,
  one calm voice through each cut. Idea: FOUR THINGS THAT CATCH WHAT YOUR SENSES CANNOT, "No sight. No sound. No smell." (ما تشوف. ما
  تسمع. ما تشم.). Order = the scan room, the clinic, the home, the sky. Worlds THE SCAN ROOM / THE CLINIC / THE HOME / THE SKY (غرفة
  الفحص / العيادة / البيت / السماء); bosses THE AIR / THE NOISE / THE GAS / THE VAPOR (الهوا / الضجة / الغاز / البخار); stamps A SCAN /
  A HEARTBEAT / NO SMELL / A WHITE LINE (سونار / نبض / بدون ريحة / خط أبيض); joke row `THINGS YOU MISSED 0` (كم شي فاتك؟); line 8 "you
  missed nothing. Not even a gas with no smell." The three "No ..." lines name the senses of levels 1 to 3; the contrail's invisible
  vapor is the surprise of the final level. Chips only from the builds' scripts (99%, 1950s, 1958; 1816, 1850s, 2 sides; 4, 5-7, 3;
  300 m, 5-10%, 1). The ribbon carries a crossed-out eye (`ribbon_icon: eye`, `ribbon_crossed: true`). TWO NEW ICONS in
  kit/show/layout.py, `icon_eye` and `icon_scent` (three wavy lines), registered in ICON; the headphones icon existed. Both were looked at
  at cold-open size on a test sheet before the long render. The builds were chosen because their media is still in media/.
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 738 characters / 149 words, AR 594 characters / 109 words. check_plain OK. Whisper small
  (sherpa-onnx): EN only the digits "one/two/three" heard as "1/2/3" (3 of 149 words); AR weak lines none. No retakes. Cost 1,332 voice
  characters (EN 738 + AR 594; closing lines reused), one voice run (commit c230b6c8, 21:39Z). The first `fetch prep thumb` run, made
  before the voices existed, stopped at the plan with FileNotFoundError for series/voice/sm15.json, as the README says; the
  thumbnails were made again once the voices were in.
- Shots (flash + thumbnail), from contact sheets of both languages, each language with its own time where the builds differ: babyscan
  1.3 / still 1.8 (the baby on the scan screen, on screen 0.5-2.5 s in both); stethoscope 1.3 / 1.8 (the stethoscope on its stand);
  coalarm EN 7.4 / 7.9, AR 7.7 / 8.2 (the heater, the red gas and the yellow "?"; the Arabic build is about 0.6 s later, and the
  default window showed the Arabic "?" only at its end); contrail 2.9 / 3.4 (the plane with its long white line; the first thumbnail
  frame, shot + 0.4 s, fell on the English cut-away at about 4.1 s and showed a faded plane, so the shot moved earlier). The 25-frame
  windows were looked at on a strip, both languages.
- Cuts (QA): English full 5:01.0 (-14.0 LUFS, true peak -2.0 dBFS; 91.2 MB from the mux, 85.2 MB after the copy re-encode at crf 22;
  chapters 0:00 0:12 1:18 2:24 3:31 4:40), short 1:28.3 (-14.0, -2.1; 28.3 MB at crf 21); Arabic full 5:06.4 (-14.0, -2.0; 87.9 MB from
  the mux, 81.7 MB at crf 22; chapters 0:00 0:13 1:19 2:26 3:33 4:45), short 1:30.6 (-14.0, -2.2; 27.3 MB). Looked at: the stills sheets
  before the long renders, then contact sheets pulled from the FINAL files (every 5 s from both full cuts tiled 270x480, every 3 s from
  both shorts, both cold opens at 4 fps, the level 4 clear panels at 1 fps, the last frame of both full cuts, both thumbnails): words
  readable, nothing cut off, the right boss on each level, Arabic right to left, the YouTube card on both shorts, the subscribe pill on
  the last frame of the full cuts. No blemish found. Render on 2 CPUs, the four cuts overlapping (13:47-14:01 PT): frames of the full
  cuts 611 s (EN) and 619 s (AR), shorts 313 s (EN) and 329 s (AR). "Broken pipe / Error muxing a packet" at the end of the full
  renders is harmless.
- Fact check before the hand-off: every number and fact in the chips, the YouTube texts and the posts texts was found in the four
  builds' own scripts (series/<kit>_lines.txt and _lines_ar_sa.txt).
- Hand-off: media/sm15-en.mp4 + media/sm15-ar.mp4, posts/sm15.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm15.yml (date 2026-12-06), on main with [skip ci] (no posting run, no
  Buffer request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short 12:15
  on Sun Dec 6 (again "push negotiation failed; proceeding anyway", then pushed, with GitHub's size warning for the two full cuts).
  sheet.json, sm15.json, both full cuts, both thumbnails and both shorts answer 200 with the exact sizes (85,224,157 / 81,684,437 /
  157,204 / 145,892 / 28,340,711 / 27,308,274 bytes). The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's easy
  dialect; the Arabic TikTok text has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm15's TikTok +
  Instagram shorts stay on hold in posts/sm15.yml (its header says so), like sm11's to sm14's; a release now would only spend the last 2
  requests. The owner's call: upgrade Buffer's API, or post media/sm11-*.mp4 to media/sm15-*.mp4 by hand (captions in posts/), or wait
  for the reset. YouTube is not affected. The next show run expects the same for sm16.
- Stock after sm15 (stock.py): the Mansour group lists 32 builds, 31 without hagiasophia. Free at the next run (Sun Dec 6, 13:17 PT):
  taipei, petronas, chairlift, resurfacer, eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass
  (all posted), offside (121), popcorn (123), blackbox (124), velcro (131), dubaifountain (134), toothpaste (136), fanswitch (139)
  (posted) and hearingaid, highlighter, bathscale (145-147, post Sat Dec 5 13:30, 16:00, 18:30 PT) and tapexray, dashcam, shampoo
  (148-150, post Sun Dec 6 06:00, 08:30, 11:00 PT): 25. NOT free yet: bikechain, nightmirror, polarized (151-153, Sun Dec 6 13:30,
  16:00, 18:30 PT; 151 posts 13 minutes after the next run starts) and freezerburn, plasmaball, soapbubble (154-156, Mon Dec 7
  06:00-11:00 PT). Ideas still stand: the wind (taipei, petronas, eastgate, bahrainwtc), crossings (harbourbridge, akashi, chairlift),
  the factory (sodacan, floatglass, towercrane + one).
- Project doc claude/build-it-4-minute-show.md updated (status row 15, row 14's YouTube links from the ledger, the episode 15 format
  bullet, its shots and voice cost, stock counts).

## Dec 5 2026 (evening run, 18:37 PT): 157 the stud finder, 158 the car differential, 159 aerogel (STYLE v4, Saudi-dialect Arabic; post Mon Dec 7 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 157-159 cannot go on
  Buffer (the same wall as 131-156); nothing was dispatched to Buffer (no status, no metrics, no post run) and the post files
  went up with [skip ci]. How many builds went out today is not known (no Buffer reads).**
- TODAY Sat Dec 5 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 6), TOMORROW Sun Dec 6 PT is full (148-153: the
  midday run of Dec 4 took the first three slots, the evening run of Dec 4 the last three) and Monday Dec 7 PT's first three hold
  154-156 (the midday run of Dec 5), so 157-159 take MONDAY Dec 7 PT's last three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 7 /
  00:00Z / 02:30Z Dec 8), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 7), AR TikTok 09:30 / 12:30 / 15:30 PT
  (17:30Z / 20:30Z / 23:30Z Dec 7; 3 h after 156's 06:30 PT, then 3 h apart). Every at: turned back into PT with
  `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across posts/*.yml (no clash within 20 minutes). The
  owner message says why the builds are not on Sunday: it was full. YouTube verified: all three hold it with `studio: 1`; Arabic
  Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the midday run of Dec 6, builds 160-162; 159's line 10 promises 160, the rust-fighting spray): TUESDAY Dec 8 PT's
  first three (TODAY will be Sun Dec 6, and Monday Dec 7 is full with 154-159): EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z
  Dec 8), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 8), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z
  / 14:30Z Dec 8; 9 h after 159's 15:30 PT Mon). Verify every one with `TZ=America/Los_Angeles date -d` before writing it (done for
  these nine on Dec 5).
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads).
  claude/build-it-performance.md has the Dec 6 entry (no reads, nothing new to compare).
- LINEUP: 157-159 taken (pushed first). Nine entries ahead (160-168: the rust-fighting spray, cotton candy, the spam filter, the first
  webcam, camera autofocus, the Faraday cage, the green wave, sonar, the stiletto heel), so this run needed no top-up; the midday run of
  Dec 6 takes 160-162 and will find six ahead, so IT must append at least three (the open list in the Dec 5 midday entry: railway air
  brake, welded rail, Ethernet, the standard rail gauge, jackhammer, image stabilization, pile driver).
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`): EN 213 / 201 / 203 words (1,086 / 1,089 / 1,111 characters), AR 138 / 138 /
  144 words (802 / 788 / 771); check_plain OK; check_hook passes (below). Facts, all from the LINEUP lines and their care notes:
  157 the stud finder (the wall boards are nailed to wooden studs; the first boxes used a magnet that finds only the nails, and a nail
  can sit anywhere along a stud, so it cannot show where the wood ends; the next ones make a tiny electric field and wood changes it
  more than air does, so the box feels the edges and never sees the wood; walls differ, so the edge can be off by an inch or more:
  start on a spot with no wood, press the button, slide along, mark where it beeps; some boxes use radar, which finds pipes and live
  wires too; studs usually 16 or 24 inches apart; tag: the shelf still hangs crooked); 158 the car differential (one engine turns
  both wheels, small gears between them let the outer wheel, which rolls farther, spin faster; the push goes to the easiest wheel,
  so on ice one wheel takes it all; a limited slip links the wheels with clutch plates; a wheel in the air spins freely, so
  off-road cars lock the differential and split the push 50/50; locked wheels cannot differ, so on a road a tire would drag, which is
  why new cars brake the spinning wheel with sensors; in a quarter turn the outer wheel rolls over two meters farther, as tall as a
  door; tag: a simple differential is a group project, the laziest wheel gets all the effort); 159 aerogel (a real solid that is
  almost all empty space; drying crushes a gel, like jelly; in 1931 Samuel Kistler turned the liquid to gas with no surface, so
  nothing pulled the gel flat; it is as fragile as glass, so it goes where nothing pushes it, like insulation, because heat struggles
  to cross so much air; comet dust can fly six times as fast as a rifle bullet and a hard plate would wreck it, so a comet-dust probe
  held out frozen smoke that slowed each grain gently; scientists look for the carrot-shaped track a grain leaves and one probe brought
  home over ten thousand grains; up to 99.8 percent air and a thousand times lighter than glass; tag: a scientist carrying almost
  nothing very carefully).
- Voices (one voice run per kit at 02:55Z Dec 6, first takes kept except one; the voice job's own counts; the video is about 3.1 s
  longer than the voice): studfinder EN 70.73 s / AR 72.89 s, differential EN 71.40 / AR 74.41, aerogel EN 75.00 / AR 75.57 first take.
  ElevenLabs characters requested: EN 1,073 + 1,076 + 1,098 (3,247), AR 789 + 775 + 774 (2,338) plus 34 for the retake of aerogel's
  Arabic line 1 (run 47601222811, 03:02Z: 2,372 in all). Two things to know: (1) aerogel's English was 75.85 s at normal speed, over
  the `max: 75` of voices.yml, so the voice job sped it up by 1.1 percent (tempo 1.0114, 75.00 s, video about 78.1 s against the 78.5 s
  gate): write English scripts under about 1,100 characters / 205 words, or the next build breaks the gate; (2) aerogel's Arabic hook
  was 5.6 s on the first take (the rule is 5.5 s), so line 1 became "الدخان المتجمد جسم صلب أغلبه فراغ." (3.7 s) and only that line was
  re-voiced (voice run 47601222811; the rest are saved takes). No ElevenLabs usage figure was read this run (the previous reading
  was 343,423 of 613,234 characters on Dec 5 at 19:44Z; the plan resets Dec 22).
- Voice checks (Whisper small, sherpa-onnx): English studfinder 6/214 word differences (wallboards, "a" for "the", sixteen / twenty
  four as digits), differential 3/203 ("brake" heard as "break", fifty fifty as digits), aerogel 11/207 (mostly the word "aerogel"
  heard as "Aero Gel" and "Aerojail", plus "ten thousand" and "99.8" as digits); a word Whisper does not know is not a voice fault. Arabic: studfinder and differential no weak lines; aerogel one weak line, line 12 ("99.8%" heard as "39%": the digits,
  not the voice), the rest under 15 %. tools/check_ar_voice.py flagged only that line for that reason (39 %): the narrator read "99.8" fine.
- Hook check with the real voices (tools/check_hook.py, after the voices): all hook rules pass for all three kits in both languages.
  English hook 11 / 11 / 12 words spoken in 3.2 / 3.6 / 4.1 s (grade 2.6 / 3.7 / 4.8), first problem told by 7.0 / 8.4 / 8.9 s;
  Arabic hook 7 / 10 / 6 words in 3.4 / 4.5 / 3.7 s, first problem by 6.8 / 8.6 / 7.6 s (limit 10.0). The open loops read together:
  line 2 asks "how does a box know", "how can one spin faster", "how do you keep the space" and line 11 answers each.
- Scenes (LOOK = 3, every set names its light; all three are `class X(Mix, EpisodeV2)` from kit/episodes/b3mix.py, with STAT_XS,
  STAT_KEYS, STAT_W set). Anchors all found in both languages, sweeps clean (EN 148 / 150 / 157 frames, AR 152 / 156 / 154, slowest
  frame 0.47-0.64 s), save/restore balanced (studfinder 296 / 304 frames, differential 299 / 311, aerogel 313 / 308), covers inside
  the grid crop; EN covers "STUD FINDER", "CAR DIFFERENTIAL", "AEROGEL"; AR "كاشف الخشب", "دفرنس سيارة", "إيروجل":
  - studfinder.py (801 lines; sets wall, magnet, scan, calib, radar, stat, shelf; a made-up yellow box, wall, hand, shelf and level, no
    brand, no faces): wall = the box finds the wood inside the wall (hook), the wall looks blank (break1), the field is stronger over
    wood (reveal), cta, closer; magnet = nails light up under a magnet (fix1); scan = a magnet shows only the nail and the stud's
    ends are "?" (break2), then the field reading rises over the wood and shows both edges (fix2); calib = the box's edge is an inch
    off (break3), then start on a blank spot, press, slide, mark where it beeps (fix3); radar = an old cracked wall hides more than
    wood (break4), then radar waves show a pipe and a live wire (fix4); stat = one card "16 / 24" over INCHES BETWEEN STUDS (AR "16 / 24" over "إنش بين الأعمدة"; the `cards` override
    steps the card aside while the two chips take the top of the picture); shelf = the shelf still hangs crooked (tag).
  - differential.py (813 lines; sets car, gears, ice, air, lock, stat, lazy; a made-up car and gears, no brand, no faces): car = a car
    turns and the outer wheel spins faster (hook), one engine and one solid axle with a "?" (break1), the gears between the wheels
    spin, one gaining speed and one losing it (reveal), cta, closer; gears = the differential cut open (fix1); ice = the push goes to
    the wheel on ice (break2), then clutch plates link the wheels (fix2); air = a wheel lifted into the air spins and the car is
    stuck (break3), then the locking differential, 50/50 (fix3); lock = a locked axle makes the inner tyre drag in a turn (break4),
    then sensors and a brake on the spinning wheel (fix4); stat = a quarter turn, the outer wheel rolls two meters farther, as tall
    as a door (card "+2", AR "+2" over "متر أبعد في ربع لفة", and a door label); lazy = the laziest wheel gets all the effort (tag).
  - aerogel.py (949 lines; sets block, chamber, heat, comet, track, stat, carry; a made-up block, probe and hands, no brand, no faces):
    block = a hazy block and a lens on its mostly empty net (hook), a wet gel dries and is crushed (break1), the liquid leaves as gas
    and the net stays, then a crossfade to the block (reveal), cta, the block over a flame with a flower on top (closer); chamber =
    the liquid becomes gas with no surface (fix1); heat = a finger cracks the block (break2), then a flame below and a flower above
    (fix2); comet = a grain six times as fast as a bullet wrecks a hard plate (break3), then grains slow down in the probe's
    frozen-smoke tiles (fix3); track = a grain hides in the haze (break4), then the carrot-shaped tracks (fix4); stat = 500 dots,
    one of them solid, and a seesaw of glass against aerogel (cards "99.8% AIR" and "1,000× LIGHTER THAN GLASS", AR "99.8%" "هوا"
    and "1,000×" "أخف من الزجاج"); carry = hands carry a tray with almost nothing (tag).
- Produce: studfinder run 47604441866 (dispatched 03:40Z Dec 6, 32.4 min), differential 47604446900 (03:40Z, 28.9 min), aerogel
  47605005707 (03:47Z, 28.4 min), langs en,ar, no re-render; each run is plan (checkout, about 5 min) + make (about 21 min, the two videos
  of a kit rendered in 344-416 s each) + collect (3-6 min), and produce.yml has no concurrency group, so each kit was dispatched the moment
  its checks passed and the runs overlapped (the commits are 61f29095 at 04:12:36Z, 0b8fbe54 at 04:09:10Z and 1bafc315 at 04:15:38Z).
  Results (all `ok`, `issues: []`, `cover: true`, 1080x1920 at 30 fps):
  | build | EN s | AR s | LUFS | peaks EN / AR | Whisper small on the EN mix | issues |
  | 157 | 73.83 | 76.00 | -14.0 | -2.1 / -2.1 | 6/214 (wallboards, 16 / 24 as digits) | none |
  | 158 | 74.50 | 77.50 | -14.0 | -2.0 / -2.2 | 4/203 (50/50, "brake" heard as "break") | none |
  | 159 | 78.10 | 76.77 | -14.0 | -1.9 / -2.0 | 10/207 ("aerogel jelly" heard as "aergelly", 99.8% and 10,000 as digits) | none |
  Aerogel's English is 0.4 s under the 78.5 s gate (see the voice note: the voice job already sped it up by 1.1 percent). QA sheets
  and all six covers looked at; the stat beats of 157, 158 and 159 cut from the finished videos in both languages (every card shows,
  no empty box, no box in place of an Arabic letter; 157's card steps aside for the two chips, 158 shows "+2" and the door label, 159
  shows both cards and the Arabic dots label "500 نقطة: 499 هوا و1 صلبة" reads right to left).
- Pages: nothing retired (builds 131-153 stay in media/ until their English Instagram + TikTok are posted; with Buffer at 2 / 0 that is
  after Dec 10). media/ is 1,693,202,158 bytes (1.69 GB, 87 files) with 157-159. THE PAGES RUN 47607732221 ON COMMIT 0fffaf75 SUCCEEDED
  (04:20:31Z-04:30:15Z, 9.7 minutes) before the posts push; 0fffaf75 contains all three produce commits (61f29095, 0b8fbe54, 1bafc315),
  so the site carries 157-159. The runs on the produce commits themselves (47607324394 on 1bafc315, 47607068676 and 47607065427 on
  61f29095) were CANCELLED by other jobs' pushes (the yallah produce runs, the Higgsfield runner, a queue commit): normal, a Pages run
  needs a clean 7-16 minute window and a later run deploys the same tree; do not push anything of your own while you wait for one. The
  posts push (9340bdce, 04:31:16Z, [skip ci]) started one more Pages run (47608621525).
- Posts: posts/ep157-studfinder.yml, ep158-differential.yml, ep159-aerogel.yml (date 2026-12-07, `hold: [en.youtube, ar.youtube,
  ar.instagram, ar.tiktok]`, `studio: 1`, per-language at:, the Arabic text in the white dialect, the hashtags plain; the "next:"
  lines 157 "a car differential 🚗", 158 "frozen smoke 🌫️", 159 "a rust-fighting spray 🧴"). Line 10 of 157 promises 158, of 158 promises
  159, of 159 promises 160 (the rust-fighting spray, the first entry of the midday run of Dec 6). All 18 captions pass post.py's
  caption_for + check_post. No posting run started and no state/ep157-159.json exists: the English Instagram + TikTok of 157-159 are
  NOT on Buffer, like 131-156.
- Lessons of this run: (1) A chip at y 330 behind a stat card peeks out above it. In the stat beat the chips must end before the
  card pops (`T["s1"] - 0.25`), or be replaced by `lab()` labels inside the picture panel, or the card must step aside (a `cards`
  override as in studfinder.py). (2) `v2.stat_card` draws `big` in Poppins-Black, so Arabic letters in `big` come out as boxes: keep
  every Arabic big digits-only ("+2", "99.8%") and put the unit in the small text. (3) `tools/v2_check.py` takes explicit times as
  its first non-key=value argument (`... KIT lang=ar_sa 65.5 keep=1 out=DIR`), which looks at one frame without a sweep. (4) The
  English anchor key matches words that START with the key and the Arabic one is a SUBSTRING of the word, and KEYS["ar_sa"] uses the
  ENGLISH key name; a key that is not in the script ("YEAR" when the voice says "1931") gives "anchor not found": use the word
  the narrator really says. (5) Import every helper a scene uses (`from plasmaball import finger, flower, xmark`): a missing one is
  a NameError only in the set that draws it. (6) Keep AR hook lines short: Mansour read a 9-word first line in 5.6 s (limit 5.5 s); 6-7 words took 3.4-3.7 s. (7) Check the
  English script length against `max: 75` in voices.yml BEFORE the voice run (about 1,100 characters), or the voice is sped up and
  the video lands near the 78.5 s gate. (8) Never `git stash -u` while a check is running in the background: it removed the scene
  files from under a running sweep once. (9) Dispatch each kit's produce run as soon as its checks pass: the runs overlap and the
  whole job ends about 30 minutes after the last dispatch.

## Dec 6 2026 (midday run, 11:23 PT): 160 the rust-fighting spray, 161 cotton candy, 162 the spam filter (STYLE v4, Saudi-dialect Arabic; post Tue Dec 8 PT morning)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 160-162 cannot go on Buffer
  (the same wall as 131-159); nothing was dispatched to Buffer (no status, no metrics, no requeue, no post run) and the post files
  went up with [skip ci]. How many builds went out today is not known (no Buffer reads).**
- TODAY Sun Dec 6 PT (`TZ=America/Los_Angeles date`), TOMORROW Mon Dec 7 PT is full (154-159: the midday run of Dec 5 took 154-156,
  the evening run 157-159), so 160-162 take TUESDAY Dec 8 PT's first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 8),
  AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 8), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z
  Dec 8; 9 h after 159's 15:30 PT Mon). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every
  lane scanned across posts/*.yml (177 files, no clash within 20 minutes). The owner message says why the builds are not on Monday:
  it was full. YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the evening run of Dec 6, builds 163-165; 162's line 10 promises 163, the first webcam): TUESDAY Dec 8 PT's last
  three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 8 / 00:00Z / 02:30Z Dec 9), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z /
  23:00Z Dec 8), AR TikTok 09:30 / 12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 8). Verified with `TZ=America/Los_Angeles date -d`
  on Dec 6 (the evening run should verify them again).
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue (run again at 12:16 PT, same answer); nothing
  requeued (no Buffer reads); claude/build-it-performance.md not changed (no reads, nothing new to compare).
- LINEUP: 160-162 taken (pushed first, f6020de5). Nine entries ahead after this run (163-171: the first webcam, camera autofocus, the
  Faraday cage, the green wave, sonar, the stiletto heel, the range hood, the UPS, the tuning fork): this run appended 169-171 from the
  Higgsfield runner's entries FG, FI and FJ (each says: re-check with a search before you write). The evening run takes 163-165 and
  will find six ahead, so IT must append at least three.
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`): EN 204 / 204 / 208 words (1,040 / 1,070 / 1,085 characters), AR 139 / 139 / 140
  words (778 / 767 / 762); check_plain OK for all three. Facts, all from the LINEUP lines and their care notes:
  160 the rust-fighting spray (a company set out to make a rust fighter for planes and rockets; rust needs water, so a liquid that
  chases water away stops it; the mix was hard to get right and the fortieth try worked, and the name says it: water displacement,
  fortieth try; a tin of liquid is awkward at home, so it went into a spray can and reached store shelves in 1958; the recipe is a
  trade secret, yet a 2009 lab test of a can found light oils and mineral oil, the oil in baby oil; a thin oil spreads over the metal
  and pushes the water aside; no brand, no maker, no inventor named (the pages disagree), no "Convair" / "Atlas" / "fish oil", no uses
  list; tag: next time your plan fails, this spray needed forty tries); 161 cotton candy (a dentist helped invent it; sugar is hard
  little crystals, like sand; a spinning head melts the sugar with heaters and flings it out through tiny holes; slowly cooled melted
  sugar sets into crystals, so the threads fly into the open air and cool in a flash; the first machines shook themselves apart, a
  spring base came in 1949; sugar pulls water out of humid air and the candy turns to goo, so factories seal it in plastic bags; the
  head spins about 3,400 times a minute and at the 1904 world's fair the two inventors sold 68,655 boxes; the invention gets no year
  because the pages differ; tag: the dentist would still tell you to brush); 162 the spam filter (the first filters were rules and
  spammers beat each by changing one word; two piles of mail, good and junk, and a count of each word in each pile; one word alone
  is blunt, blocking "click" would block good mail; it weighs many words at once and treats losing a good mail as worse than letting
  junk through; spammers pad junk with random good words, so it looks only at the fifteen most telling ones; spammers change tricks,
  like swapping letters for numbers, so it keeps learning and marking a mail as junk grows the junk pile; Paul Graham tried one on his
  own mail and in one month only four of about 1,750 junk mails got through (the video says "years ago", the YouTube text says 2002);
  no Google / Gmail, no crude example word, a made-up inbox; tag: your uncle's good morning pictures still get through).
- Voices (ElevenLabs Miles / Mansour, voices.yml; one voice run per kit at 19:38Z, then two single-line Arabic re-voices; the voice
  job's own tempo stayed 1.0 for all six): rustspray EN 71.13 s / AR 71.82, cottoncandy EN 73.49 / AR 70.97, spamfilter EN 71.87 /
  AR 74.21 (final takes; the video is about 3 s longer than the voice). Two retakes, both Arabic, each by editing the line and running
  voice.yml with force=true (only the changed line is voiced again): (1) spamfilter line 2 was told by 10.3 s, over the 10.0 s hook
  rule, so "ويفلت" was dropped (now 9.6 s; run 47693514356, 67 characters); (2) cottoncandy line 8 said "sticky" before "pulls
  water" while the English says the water first, so the anchors could not follow both languages; the Arabic line was reordered
  (run 47694239844, 55 characters). Script characters sent: EN 3,195 (1,040 + 1,070 + 1,085), AR 2,307 (778 + 767 + 762) plus the
  122 of the two retakes. No ElevenLabs usage figure was read this run (calls to ElevenLabs stay in Actions; the last reading on
  record is 343,423 of 613,234 characters on Dec 5 at 19:44Z; the plan resets Dec 22).
- Voice checks (Whisper small, sherpa-onnx; this container had neither skia nor sherpa-onnx, so `pip install --break-system-packages
  skia-python uharfbuzz sherpa-onnx soundfile` and the Whisper small model from the k2-fsa release were done first): English
  rustspray 4/205 word differences (fortieth / forty heard as 40th / 40), cottoncandy 0/206, spamfilter 2/209 ("mail" heard as
  "male", fifteen as 15). Arabic: rustspray one weak line, line 12 (34 %: the narrator says "أربعين" and "ألف وتسعمية وثمانية وخمسين",
  Whisper wrote 40 and 1958), cottoncandy none (worst 30 %, line 7, the year 1949 as digits), spamfilter none (worst 17 %, line 12, 1750
  as digits). Digits against spelled numbers are not a voice fault.
- Hook check with the real voices (tools/check_hook.py): all hook rules pass for all three kits in both languages. English hook 12 /
  6 / 11 words spoken in 3.4 / 2.3 / 3.3 s (grade 3.8 / 6.4 / 3.7), first problem told by 9.1 / 8.4 / 9.5 s (limit 9.5); Arabic hook 8 /
  7 / 8 words in 3.8 / 3.3 / 3.3 s, first problem by 9.1 / 8.5 / 9.6 s (limit 10.0). The open loops read together: line 2 asks "how
  can a spray push water off metal", "how do you turn it into soft threads", "how can a filter learn what junk is" and line 11 answers
  each.
- Scenes (LOOK = 3, every set names its light; all three are `class X(Mix, EpisodeV2)` from kit/episodes/b3mix.py with STAT_XS, STAT_KEYS
  and STAT_W set). Anchors all found in both languages, sweeps clean (EN 149 / 154 / 150 frames, AR 150 / 149 / 155, slowest frame
  0.53-0.65 s), save/restore balanced (rustspray 297 / 300 frames, cottoncandy 307 / 297, spamfilter 300 / 310), covers inside the grid
  crop; EN covers "RUST-FIGHTING SPRAY", "COTTON CANDY", "SPAM FILTER"; AR "بخاخ يحارب الصدأ", "غزل البنات", "فلتر الرسائل المزعجة":
  - rustspray.py (855 lines; sets can, plate, tries, tin, safe, stat, tag; a made-up can, no brand, no faces): can = a can and a rocket
    (hook), steel with water beads and rust (break1), cta, closer; plate = planes and rockets, a bead on steel and an oil film that
    pushes it off (fix1), then the oil film sweeps three beads aside (reveal); tries = vials that failed (break2), a grid of forty tries
    where the last one works (fix2); tin = a messy tin and a brush (break3), the can and then a shelf, English with a "1958" sign and
    Arabic with the chip "أي أحد يستخدمه بسهولة" (fix3); safe = a locked safe (break4), a lab card with the two oils and a baby-oil
    bottle (fix4); stat = forty tally marks and a shelf (cards "40" over TRIES TO GET THE MIX RIGHT and "1958" over ON STORE SHELVES);
    tag = a failed plan and the number forty.
  - cottoncandy.py (786 lines; sets cone, machine, crystals, shake, humid, stat, tag; a made-up machine, cone, tooth and bag, no brand,
    no faces): cone = the candy and a tooth (hook), a sugar pile like sand (break1), cta, closer; machine = sugar, heaters, a spinning
    head and flung threads in a cut-away dish (fix1), then the hot threads cool before crystals form (reveal); crystals = syrup that
    cools slowly while crystals grow (break2), threads that fly through the air and cool in a flash (fix2); shake = a machine rattles
    apart (break3), then stands on a spring base with a "1949" sign (fix3); humid = the candy sags in damp air (break4), a sealed bag
    (fix4); stat = a spinner and boxes (cards "3,400" over SPINS A MINUTE and "68,655" over BOXES SOLD IN 1904; Arabic "3,400" over
    "لفة في الدقيقة" and "70,000" over "علبة تقريبًا انباعت", since the Arabic voice says about seventy thousand); tag = a tooth and a brush.
  - spamfilter.py (783 lines; sets inbox, piles, weigh, words, tricks, stat, tag; a made-up inbox, no brand, no faces): inbox = an
    inbox with one junk mail flagged (hook), a "block FREE" rule stops FREE but FR33 slips past (break1), cta (a webcam stands on the
    inbox), closer; piles = a good pile, a junk pile and a table of word counts (fix1), then a new mail whose words are weighed on a
    balance (reveal); weigh = a good mail blocked because of the word "click" (break2), then a balance with junk-word chips against
    one good mail (fix2); words = junk padded with 15 filler words (break3), the fifteen telling words light up (fix3); tricks =
    letters swapped for numbers (break4), a mail is marked as junk by a finger and the junk pile grows (fix4); stat = a funnel and four
    specks that get through (cards "4" over JUNK MAILS GOT THROUGH and "~1,750" over JUNK MAILS IN ONE MONTH); tag = a good-morning
    picture slides through the filter into the inbox. Every example word, mail subject and table row is drawn in the viewer's
    language (`tdraw` / `twidth` in spamfilter.py pick Poppins or Tajawal), only the letter-swap pairs (FREE to FR33) stay Latin.
- Produce (produce.yml, one run per slug, langs en,ar; no concurrency group, so the three overlapped on the runner pool): 160 run 47696757255
  (dispatched 20:17:58Z, done 20:48:17Z, collect commit d3442df7), 162 run 47697161888 (20:21:46Z, 20:49:51Z, 8d3a8799), 161 run 47697355931
  (20:23:35Z, 20:58:40Z, 87d1450f): 28-35 minutes each, all three success. report.json of all six videos: ok true, issues [], 1080x1920 at 30
  fps, LUFS -14.0, peaks -1.9 to -2.2 dB, cover true, 10.6-12.0 MB. Durations EN / AR: 160 74.23 / 74.93 s, 161 76.60 / 74.07 s, 162 74.97 /
  77.30 s (gate 78.5 s; the 162 Arabic one has 1.2 s to spare). The mix check (Whisper on the final mix) found English word differences
  160 5/205 (40th and 40 for fortieth and forty), 161 3/206 ("heaters" heard as "heater's", "flings" as "flames"), 162 5/209 ("mail" heard
  as "male" and "man", fifteen as 15): mishears and digits; the voice-only check had passed. I looked at all six QA sheets and all six
  covers, then cut frames at 58-68 s from every video: every stat card shows its number and its label in both languages (160 EN "40" then
  "1958 ON STORE SHELVES", AR "40" and "1958"; 161 EN "3,400" then "68,655", AR "3,400" then "70,000"; 162 "4" then "~1,750" in both),
  no empty box, no English left in an Arabic video, and at the swap into the closer the cards leave within about 0.4 s while a bottle or
  confetti crosses them for 2-3 frames (the kit's normal swap). One cover note: cotton candy's English cover has the cone tip touching the
  caption line (left as is; if it is redone, lift the cone about 30 px in make_cover).
- Pages: the three produce commits (d3442df7 20:48Z, 8d3a8799 20:49Z, 87d1450f 20:58Z) each started a "pages build and deployment" run, but
  other projects kept pushing (the Yallah posts bot at 20:58Z, the Higgsfield runner at 21:03:23Z and 21:04:34Z) and each push cancelled the
  run in progress (cancelled runs are normal). Run 47701585092 on 08260b3a, a later commit with all three produce commits inside it, started
  21:04:38Z and finished success at 21:12:54Z (8 min 16 s with no push in between). Only then were the posts pushed.
- Posts: b4655c4c at 21:15Z (13:15 PT), [skip ci], pushed after `git pull --rebase` said up to date: posts/ep160-rustspray.yml,
  ep161-cottoncandy.yml, ep162-spamfilter.yml. date 2026-12-08, `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`, `studio: 1`;
  every at: re-read with `TZ=America/Los_Angeles date -d` (EN Tue 06:00 / 08:30 / 11:00 PST, AR Instagram 00:00 / 03:00 / 06:00 PST, AR
  TikTok 00:30 / 03:30 / 06:30 PST); post.py caption_for + check_post: 18 of 18 captions pass (hashtag count, length, title); lane scan
  across all 177 posts/*.yml: no two posts within 20 minutes in the English, Arabic Instagram or Arabic TikTok lane. No Buffer run was
  started, so no state/ep160-162.json exists.
- Lessons of this run: (1) A scene's helper that draws text must handle both scripts: the first Arabic render of spamfilter still
  showed English mail subjects, word chips and table rows, because `word_chip` and `mail_card` called `text()` with Poppins. Route
  every string through one helper that picks the Arabic font and right-aligns Arabic (`tdraw`, `twidth`, spamfilter.py). (2) Size
  anything symmetric with a beam or a row (a balance, a table) against the screen edge, not the middle: a balance of size 1.2 put its
  right pan and its Arabic label 30 px from the edge; 1.05 fits. (3) When the Arabic words of a beat come in another order than the
  English ones (cottoncandy line 8), reorder the Arabic LINE and re-voice that one line (voice.yml force=true re-voices only changed
  lines) instead of clamping the anchors with `max()`. (4) `finger()` always sends its arm to the right, so keep that side of the
  frame free (the junk pile sits on the right, the button on the left, the finger at the button's right end). (5) Start `checks.sh`
  for a kit the moment its scene stops changing: on two CPUs a sweep is about 70 s but `save_check` is about 4-5 minutes per
  language, so two kits in parallel take about 20 minutes for the full set. (6) Commit and dispatch the first kit's produce run as
  soon as its checks pass: the runs overlap (three renders of about 30 minutes each, dispatched 20:17Z, 20:21Z and 20:23Z). (7) Other projects' pushes cancel the Pages run in progress: from
  the last produce commit (20:58Z) to a successful run (21:12:54Z) took 14 minutes with two cancellations; `git pull` while waiting, never push,
  and read `git fetch` plus the run list before every wait.

## Dec 6 2026 (show run, 13:17 PT): Survival Mode 16 "You vs Your Morning" (sm16) for Mon Dec 7; the sixth show episode made only of STYLE v4 builds
- TODAY Sun Dec 6 PT, TOMORROW Mon Dec 7 PT. Run 13:17-14:10 PT; hand-off done about 13:58 PT (main 8d6ade88 for the shorts, posts and
  texts; `show` branch replaced by handoff.py, beeb3e88).
- Step 0. A Tools status run (state commit 217a039d, 13:25 PT) refreshed state/*.json; state/buffer-quota.json is unchanged: English 2,
  Arabic 0 (seen Dec 1 21:39Z), resets about Dec 10 (06:33Z / 08:15Z); no Buffer request was spent. `yt_desk.py check` (read again at
  about 13:55 PT): nothing overdue. The ledger shows the main chat uploaded sm15 at 16:52 PT (Arabic) and 17:00 PT (English) on Dec 5
  (ids in the project doc). The only failed show targets are still the Arabic TikTok posts of sm03 and sm04 ("potential spam", Nov
  23-24): not requeued, Arabic has 0 requests. posts/sm11.yml to sm15.yml still hold all six targets. list_triggers (recurring false)
  at about 14:00 PT: the main chat's afternoon round is set for 00:45Z Dec 7 (16:45 PT today), its evening round for 05:30Z (21:30 PT).
- Pick: toothpaste (136), shampoo (150), bathscale (147), velcro (131): four STYLE v4 builds, Miles in English and Mansour in Arabic, one
  calm voice through each cut. Idea: FOUR SMALL THINGS THAT START YOUR DAY, "No toothpaste. No shampoo. No scale." (بدون معجون. بدون
  شامبو. بدون ميزان.). Order = the morning routine: the sink, the shower, the scale, the door. Worlds THE SINK / THE SHOWER / THE SCALE
  / THE DOOR (المغسلة / الدش / الميزان / الباب); bosses THE MIX / THE OIL / THE BEND / THE GRIP (الخلط / الدهن / الانحناء / المسكة);
  stamps STRIPES / OIL ON WATER / BARS BEND / A DOG (خطوط / دهن وموية / قطع تنحني / كلب); joke row `TIMES YOU SAID "FIVE MORE MINUTES"
  0` (كم مرة قلت: خمس دقايق بس؟); line 8 "you never asked for five more minutes. Not even on a Monday." (the joke only; the episode goes
  out on a Monday). The three "No ..." lines name the first three levels; Velcro's seed that stuck to a dog is the
  surprise of the final level. Chips only from the builds' scripts (0, 1, 1955; 1 hr, 2, 5; 4, 1, 1/12; 1955, 2, 1). The ribbon
  carries a sun (`ribbon_icon: sun`, not crossed out). THREE NEW ICONS in kit/show/layout.py, `icon_tube`, `icon_bubbles` and
  `icon_scale`, registered in ICON; each was looked at at cold-open size on a test sheet before the long render, and all three read
  clearly in the finished cold opens (4 fps strips). The builds were chosen because their media is still in media/.
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 760 characters / 150 words, AR 629 characters / 110 words. check_plain OK. Whisper
  small (sherpa-onnx, model fetched this run from the k2-fsa release into /home/claude/tts/asr): EN only the digits (6 of 150 words:
  one, two, three, four, five, two heard as 1, 2, 3, 4, 5, 2); AR weak lines none (0-7% a line). No retakes. Cost 1,389 voice
  characters (EN 760 + AR 629; closing lines reused), one voice run (commit acceb9f9, 21:35Z). ElevenLabs balance read before the job:
  354,962 of 613,234 used (57.9%), about 356,351 (58.1%) after; the period resets Dec 22. The first `fetch prep thumb` run, made before
  the voices existed, stopped at the plan with FileNotFoundError for series/voice/sm16.json, as the README says; the prep and the
  thumbnails it had written were good.
- Shots (flash + thumbnail), from contact sheets of both languages, each language with its own time where the builds differ:
  toothpaste 3.2 / still 3.7 (the striped tube and the split disc); shampoo EN 5.1 / 5.5, AR 5.6 / 6.0 (the glass with oil on the water;
  the Arabic build is about 0.5 s later); bathscale 3.6 / 4.0 (the scale on its bars; the sneaker lands behind the title in the
  thumbnail, kept); velcro 2.7 / 3.2 (the dog with the seed).
- Cuts (QA): English full 4:52.2 (-14.0 LUFS, true peak -1.9 dBFS; 87.5 MB from the mux, 81.3 MB after the copy re-encode at crf 22;
  chapters 0:00 0:12 1:17 2:26 3:31 4:30), short 1:27.7 (-14.0, -2.0; 26.5 MB at crf 21); Arabic full 5:04.9 (-14.0, -2.1; 85.6 MB from
  the mux, 79.4 MB at crf 22; chapters 0:00 0:13 1:19 2:27 3:37 4:42), short 1:31.1 (-14.0, -2.3; 26.2 MB). Looked at: the four stills
  sheets before the long renders (plus the four Arabic boss cards at 4x: "الانحناء" clears its sub line), then contact sheets pulled
  from the FINAL files (every 5 s from both full cuts tiled 270x480, every 3 s from both shorts, both cold opens at 4 fps, the level 4
  clear panels at 1 fps, the last frame of both full cuts, both thumbnails): words readable, nothing cut off, the right boss on each
  level, Arabic right to left, the YouTube card on both shorts, the subscribe pill on the last frame of the full cuts. Two things that
  look odd on a sheet and are not defects: the bathscale build's own scene clears for half a second between "How can a chip read it?"
  and the bridge (about 175 s in English, the same spot in Arabic), and a sampled frame that lands on a stamp's pop-in or a cross-fade
  shows it half drawn. No blemish found. Render on 2 CPUs, the four cuts overlapping (13:42-13:56 PT): frames of the full cuts 632 s
  (EN) and 645 s (AR), shorts 293 s (EN) and 312 s (AR). "Broken pipe / Error muxing a packet" at the end of the full renders is
  harmless.
- Fact check before the hand-off: every number and fact in the chips, the YouTube texts and the posts texts was found in the four
  builds' own scripts (series/<kit>_lines.txt and _lines_ar_sa.txt). One nuance: the Arabic toothpaste build says the striped-tube
  patent was "seventy years ago" where the English says 1955; the card shows 1955 in both languages (the same fact).
- Hand-off: media/sm16-en.mp4 + media/sm16-ar.mp4, posts/sm16.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm16.yml (date 2026-12-07), on main with [skip ci] (no posting run, no
  Buffer request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short 12:15
  on Mon Dec 7 (again "push negotiation failed; proceeding anyway", then pushed, with GitHub's size warning for the two full cuts).
  sheet.json, sm16.json, both full cuts, both thumbnails and both shorts answer 200 with the exact sizes (5,416 / 5,416 / 81,270,670 /
  79,381,828 / 154,926 / 143,194 / 26,499,203 / 26,171,113 bytes). The Arabic Instagram/TikTok text and the YouTube texts are in the
  narrator's easy dialect; the Arabic TikTok text has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm16's TikTok +
  Instagram shorts stay on hold in posts/sm16.yml (its header says so), like sm11's to sm15's; a release now would only spend the last 2
  requests. The owner's call: upgrade Buffer's API, or post media/sm11-*.mp4 to media/sm16-*.mp4 by hand (captions in posts/), or wait
  for the reset. YouTube is not affected. The next show run expects the same for sm17.
- Stock after sm16 (stock.py): the Mansour group lists 34 builds, 33 without hagiasophia. Free at the next run (Mon Dec 7, 13:17 PT):
  taipei, petronas, chairlift, resurfacer, eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass
  (all posted), offside (121), popcorn (123), blackbox (124), dubaifountain (134), fanswitch (139) (posted) and hearingaid, highlighter
  (145, 146: posted Sat Dec 5), tapexray, dashcam (148, 149: post Sun Dec 6 06:00, 08:30 PT), bikechain, nightmirror, polarized (151-153:
  post Sun Dec 6 13:30, 16:00, 18:30 PT) and freezerburn, plasmaball, soapbubble (154-156: post Mon Dec 7 06:00, 08:30, 11:00 PT): 27.
  NOT free yet: studfinder, differential, aerogel (157-159, Mon Dec 7 13:30, 16:00, 18:30 PT; 157 posts 13 minutes after the next run
  starts) and rustspray, cottoncandy, spamfilter (160-162, Tue Dec 8 06:00, 08:30, 11:00 PT). Ideas still stand: the wind (taipei,
  petronas, eastgate, bahrainwtc), crossings (harbourbridge, akashi, chairlift), the factory (sodacan, floatglass, towercrane + one);
  the newer free builds (bikechain, nightmirror, polarized, dashcam, tapexray, hearingaid, highlighter, freezerburn, plasmaball,
  soapbubble) can make another idea once their scripts are read.
- Project doc claude/build-it-4-minute-show.md updated (status row 16, row 15's YouTube links from the ledger, the episode 16 format
  bullet, its shots, icons and voice cost, stock counts).

## Dec 6 2026 (evening run, 18:37 PT): 163 the first webcam, 164 camera autofocus, 165 the Faraday cage (STYLE v4, Saudi-dialect Arabic; post Tue Dec 8 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 163-165 cannot go on
  Buffer (the same wall as 131-162); nothing was dispatched to Buffer (no status, no metrics, no post run) and the post files
  went up with [skip ci]. How many builds went out today is not known (no Buffer reads).**
- TODAY Sun Dec 6 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 7). The stored prompt says "tomorrow", but
  TOMORROW Mon Dec 7 PT is full (154-159: the midday run of Dec 5 took the first three slots, the evening run of Dec 5 the last
  three) and Tuesday Dec 8 PT's first three hold 160-162 (the midday run of Dec 6), so 163-165 take TUESDAY Dec 8 PT's last three:
  EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 8 / 00:00Z / 02:30Z Dec 9), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z /
  23:00Z Dec 8), AR TikTok 09:30 / 12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 8; 3 h after 162's 06:30 PT, then 3 h apart). Every
  at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across posts/*.yml (no clash
  within 2 hours except sm16's own slots on Mon Dec 7). The owner message says why the builds are on Tuesday and not Monday: Monday is
  full. YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held (allowance 0).
  NEXT FREE SLOTS (the midday run of Dec 7, builds 166-168; 165's line 10 promises 166, the green wave): WEDNESDAY Dec 9 PT's first
  three (TODAY will be Mon Dec 7, TOMORROW Tue Dec 8 is full with 160-165): EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z
  Dec 9), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 9), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z /
  14:30Z Dec 9; 9 h after 165's 15:30 PT Tue). Verify every one with `TZ=America/Los_Angeles date -d` before writing it (done for
  these nine on Dec 6).
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads).
  claude/build-it-performance.md has the Dec 7 entry (no reads, nothing new to compare).
- LINEUP: 163-165 taken (pushed first). 172 the swamp cooler, 173 the car battery, 174 the door closer and 175 the fluorescent tube
  appended; ten entries ahead (166-175: the green wave, sonar, the stiletto heel, the range hood, the UPS, the tuning fork and those four).
  The midday run of Dec 7 takes 166-168 and finds seven ahead, so IT must append at least two (nine ahead after it); the open list is
  in the Dec 5 midday entry (railway air brake, welded rail, Ethernet, the standard rail gauge, jackhammer, image stabilization, pile
  driver).
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`): EN 201 / 212 / 211 words (1,054 / 1,089 / 1,067 characters), AR 136 / 140 /
  133 words (808 / 786 / 766 characters); check_plain OK; check_hook passes (below). Facts, all from the LINEUP lines and their care notes:
  163 the first webcam (hook "One of the first webcams watched a coffee pot." — the care note says give the year with its page or say
  "one of the first", because Wikipedia says 1991 and the lab's own timeline says it became the first webcam when it reached the Web in
  1993; no date for the CommWeek piece, no camera model, no faces; people in a lab kept walking to the coffee room and finding the pot
  empty, so they pointed a camera at it; a computer turned the picture into numbers and a program showed it on anyone's screen; the picture
  was 128 by 128 grey dots and changed about three times a minute, which was fine because the coffee was grey too and a pot fills slowly;
  it stayed on the lab's network, so it could have been forgotten; two years later two colleagues put it on the Web; after almost ten
  years the camera was switched off and the machine was sold on eBay, a German news website bought it; people had loaded its picture more
  than a million times; the price was 3,350 pounds; tag: nobody watching ever got a cup of coffee); 164 camera autofocus (a camera sees a
  flat picture and cannot see distance; early cameras sent out a sound and timed the echo, like a bat, and glass bounces sound back, so
  through a window they focused on the glass; contrast focusing moves the lens until the gap between dark and light is biggest, but a
  blur gives no direction, so the lens hunts back and forth; phase focusing compares two views from opposite sides of the lens, and the gap
  says which way and how far; that needed a box of mirrors and one tiny error missed the cat; some cameras split each dot of the sensor in
  two so the sensor does it itself (Canon's Dual Pixel, 2013, not named); the first mass-produced autofocus camera came out in 1977 (the
  Konica C35 AF, not named; the care note says never name a "first autofocus SLR"); today some can focus anywhere in the picture; tag:
  it still focuses on the wall behind your cat); 165 the Faraday cage (the oven is a closed metal box, waves push on its charges and the
  charges push back; a solid door would be blind, so the door gets tiny holes, about 1 mm against a wave of about 120 mm, so the waves
  are about 120 times longer than the holes while light is about 2,000 times smaller; a car's metal body carries lightning around you and
  through the tires to the ground; a cage works both ways: a phone loses its signal in a metal elevator, and a hospital builds its MRI room
  as a cage; the care note: say it reduces the field, never "blocks everything", and leave out Franklin's cork; tag: holding your phone up
  to the ceiling will not help).
- Voices (ElevenLabs through voice.yml: miles for EN, Mansour for AR; the video is about 3.1 s longer than the voice): first batch 02:53Z
  Dec 7 (runs 47738577918, 47738579976, 47738583017), second batch 03:06Z (47740071036, 47740073522, 47740076290: shorter hooks and shorter
  Arabic scripts, force=true), one more run 03:14Z (47740965318: faradaycage English line 1 only). Final takes: webcam EN 69.36 s / AR 71.64
  s, autofocus EN 73.32 / AR 73.91, faradaycage EN 73.13 / AR 74.97 (video = voice + 3.1 s). Three things to know: (1) the Arabic
  autofocus and faradaycage took the `max: 77` of voices.yml on the first batch (tempo 1.0078 and 1.0447) and a voice at 77 s makes a video
  of 80.1 s, over the 80.0 s Arabic gate of scripts/produce.py: keep an Arabic script under about 780 characters (this run 808 / 786 / 766
  characters gave 71.6 / 73.9 / 75.0 s; the long-word scripts run about 0.098 s a character, the short-word ones 0.089), and the voices.yml
  `max` for Arabic should really be 76 or less; (2) the first-problem rule (`first problem told by` 9.5 s English / 10.0 s Arabic) failed
  for webcam (10.6 s English, 11.4 s Arabic) and faradaycage (9.8 s English): the fix is a SHORTER line 2, not a shorter line 1; (3) a comma
  in the English hook breaks the one-picture rule: faradaycage's "Your microwave door is full of holes, yet the waves stay in." became "...
  holes but the waves stay in." and only that line was re-voiced. ElevenLabs usage was not read this run.
- Voice checks (Whisper small, sherpa-onnx): English webcam 2/202 word differences ("grey" heard as "gray", "ten" as "10"), autofocus 0/213,
  faradaycage 1/212 ("blind" heard as "blinding": the narrator's energy envelope on that word has one syllable and Whisper's language model
  prefers "blinding" after "is", so it is a Whisper fault, not a voice fault). Arabic: no weak line in any of the three (numbers 1977, 120
  and 2000 read as digits by Whisper; the narrator said them in words).
- Hook check with the real voices (tools/check_hook.py): all hook rules pass for all three kits in both languages. English hook 9 / 11 /
  12 words spoken in 2.6 / 3.4 / 3.6 s (grade 2.3 / 4.8 / 2.9), first problem told by 9.4 / 8.0 / 8.9 s; Arabic hook 8 / 7 / 6 words in
  3.7 / 3.1 / 3.7 s, first problem by 9.5 / 8.0 / 8.8 s (limit 10.0).
- Scenes (LOOK = 3, every set names its light; all three are `class X(Mix, EpisodeV2)` from kit/episodes/b3mix.py): anchors all found in
  both languages, sweeps clean (EN 145 / 153 / 153 frames, AR 150 / 155 / 157, slowest frame 0.56-0.71 s), save/restore balanced (webcam
  290 / 299 frames, autofocus 306 / 309, faradaycage 305 / 313), covers inside the grid crop; EN covers "WEBCAM", "AUTOFOCUS", "FARADAY
  CAGE"; AR "كاميرا ويب", "التركيز التلقائي", "قفص فاراداي":
  - webcam.py (861 lines; sets room, wire, tiny, web, sold, stat, tag; a made-up drip machine with a glass pot, a tripod camera and
    screens, no brand, no faces): room = the pot and the camera watching it (hook), a desk, a walk to the coffee room and an empty pot with
    a "?" (break1), cta and closer; wire = the camera sees, numbers, a program window, three screens (fix1, reveal); tiny = a 128 x 128
    pixel picture that refreshes three times a minute (break2), then the real pot against its grey picture (fix2); web = a dashed lab
    network with a wall and a globe (break3), then two people push the picture out and the globe lights up (fix3); sold = ten year tiles
    and the camera going dark with an OFF stamp (break4), then a gavel and a SOLD sign and a news window (fix4); stat = a wall of 24 screens
    and the price (cards "1,000,000+" over TIMES ITS PICTURE LOADED and "3,350" over POUNDS: WHAT THE MACHINE SOLD FOR; AR the same
    digits with Arabic small text); tag = three screens, three people watching, cups with an X.
  - autofocus.py (870 lines; sets view, echo, edge, split, dots, stat, tag; a made-up camera and a cat, no brand, no faces): view = the
    camera and the cat (hook), the camera sees a flat picture (break1), cta, closer; echo = sound rings, the echo back, a stopwatch and a bat
    (fix1), then a glass pane that bounces the rings and the focus frame lands on the glass (break2); edge = a dark-light edge that
    sharpens while the lens moves and a sharpness bar (fix2), then a blur that hunts back and forth with "WHICH WAY?" (break3); split = two
    rays through the lens and two views that match (fix3, reveal), then a mirror box that misses the cat (break4); dots = a sensor grid
    with one dot zoomed into two halves (fix4); stat = a photo with one focus bracket, then a grid of brackets (cards "1977" over FIRST
    MASS-PRODUCED AUTOFOCUS CAMERA and "ANY SPOT" over TODAY SOME FOCUS ANYWHERE IN THE PICTURE; Arabic: only the first card, below); tag = a brick
    wall in focus and a blurred cat, the bracket on the wall. Arabic stat = ONE card ("1977" over the Arabic small text): the Arabic
    script has no line for the "anywhere in the picture" sentence, a `stat_card` draws `big` in a Latin face (Arabic letters in it
    come out as boxes), so in Arabic there is no grid, no ticks, no second pop and no second shake (`many = not self.rtl`).
  - faradaycage.py (879 lines; sets oven, cage, mesh, car, elevator, stat, tag; a made-up microwave, car, elevator and MRI room, no
    brand, no faces): oven = a microwave with a holed door (hook), the waves inside (break1), the solid door (break2: blind, an eye with a
    "?"), cta and closer; cage = the oven as a closed metal box, charges on the wall (fix1), the MRI room as a grid with a ring (fix4);
    mesh = a long wave bouncing off the screen while the fine ray passes (fix2, reveal); car = lightning on a car in a storm (break3), then
    a cage mesh around the car and the current running around the body to the tires (fix3); elevator = a tower, signal arcs and a phone
    with no bars (break4); stat = a long wave against a hole and a speck of light (cards "120x" over WAVES ARE LONGER THAN THE HOLES and
    "2,000x" over LIGHT IS SMALLER THAN THE HOLES; AR digits plus Arabic small text); tag = a phone raised to the ceiling with no bars.
- Produce (produce.yml, force, en + ar): run 47745258240 (webcam, autofocus, faradaycage; started 03:51Z, the make jobs finished about 04:14Z,
  collect commit 35e647db at 04:17Z) and run 47746722099 (autofocus only, force=true, on cab14e62; started 04:05Z, collect commit df6cc2af at
  04:35Z). The second run exists because the first run's autofocus still had the first Arabic stat beat (two cards, the second with Arabic
  letters in a Latin face); save_state.sh puts each run's files onto a fresh main, so the later run's autofocus files replaced the earlier
  ones (checked: media/ep164-autofocus-ar.mp4 changed from 11,045,569 to 10,911,052 bytes and its stat beat shows one card). Both runs ran
  at the same time without trouble.
- Reports (review/<slug>/report.json): all six ok, issues none, cover true, 1080x1920, 30 fps, -14.0 LUFS, true peaks -1.8 to -2.2 dBFS.
  Seconds EN / AR (megabytes): webcam 72.47 / 74.73 (11.0 / 10.9), autofocus 76.43 / 77.00 (11.7 / 10.9), faradaycage 76.23 / 78.07 (12.9 /
  12.7); gates EN 61.0-78.5, AR 60.5-80.0. Whisper on the final English mixes: webcam 3/202 (gray for grey, "fell" for "fills" under a
  sound effect, a pound sign for "pounds"), autofocus 0/213, faradaycage 1/212 (blind heard as "blondened"; the dry voice heard it as
  "blinding": the same Whisper habit with a short word before a full stop). media/ is 1,882,618,172 bytes (1.88 GB, 101 files) with 163-165 (1,693,202,158 bytes with 157-159); nothing can be retired while the
  English Instagram + TikTok posts are stuck behind the Buffer wall, so it grows about 140 MB a day; the Pages run on df6cc2af took 8.1 min.
- Viewed: the QA sheets of all six videos (the right picture under every beat), all six covers (titles inside the grid crop), and the
  stat beats cut from the final mp4s: webcam EN and AR (cards 1,000,000+ then 3,350 over the wall of 24 screens, a SOLD sign), autofocus
  EN (1977 then ANY SPOT with the grid of brackets) and AR (only the 1977 card, no grid, no boxes), faradaycage EN and AR (120x then
  2,000x). Left as they are: in faradaycage (both languages) the stat picture falls through the caption for about 0.2 s as the closer
  arrives; in all three builds the stat cards stay about 0.3 s over the closer's first frames (the same in the earlier builds).
- Pages: run 47750361212 on df6cc2af (later than both produce commits) success at 04:43:47Z; run 47748226446 on 35e647db success at 04:17Z
  earlier; the other pages runs of that hour were cancelled by newer pushes (other projects pushed at 04:10Z and 04:34Z). The posts went up
  after that: 99e52a17 at 04:44Z.
- Posts: posts/ep163-webcam.yml, ep164-autofocus.yml, ep165-faradaycage.yml (date 2026-12-08, `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]`, `studio: 1`, per-language at:, the Arabic text in the white dialect, plain hashtags; "next:" lines 163 "camera autofocus 📸",
  164 "a Faraday cage ⚡", 165 "the green wave 🚦"). All 18 captions pass post.py's caption_for + check_post (570-1,787 characters, 4-5
  hashtags). Every at: read back with `TZ=America/Los_Angeles date -d` (PST): EN 13:30 / 16:00 / 18:30, AR Instagram 09:00 / 12:00 / 15:00,
  AR TikTok 09:30 / 12:30 / 15:30, Tue Dec 8; a scan of all 181 files found no other post within two hours in any lane. No posting run
  started and no state/ep163-165.json exists: the English Instagram + TikTok of 163-165 are NOT on Buffer, like 131-162.
- Show run (Mon Dec 7, 13:17 PT): 163-165 post on Tue Dec 8 at 13:30 / 16:00 / 18:30 PT, so their voices are NOT free for it (webcam,
  autofocus, faradaycage join studfinder, differential, aerogel, rustspray, cottoncandy, spamfilter on the not-free list).
- Lessons for the next run: (1) a stat card's `big` is drawn in a Latin face, so Arabic letters in it come out as boxes: keep the Arabic
  `big` to digits, and when the Arabic script has no line for a card the English has (autofocus' "anywhere in the picture"), show only
  the cards the Arabic says (`many = not self.rtl` gates the grid, ticks, second pop and second shake); (2) `bik.sfx` has no `boom`: use
  `sfx.thud`, and run `v2_check ... sweep=0.5 nostills=1` because a plain nostills run does not call sfx_events; (3) an Arabic anchor is a
  `norm_ar` substring and the ل + ال merger hides the word ("للأرض" needs the key "ارض"); (4) key a prop to the FIRST word that names it
  (the glass pane came in 2.7 s late when keyed to "window"); (5) labels below y 1215 sit under the foot band, and a label on a bright
  picture needs a dark pill; (6) two produce runs can overlap (each saves its files onto a fresh main, the later commit wins), so a one-kit
  re-render can start while the others still run, but only push the post files after the LAST produce commit and its pages run;
  (7) a long Arabic script (over about 780 characters) pushes the voice to the 77 s cap and the video past the 80.0 s Arabic gate: write
  Arabic at 740-770 characters; (8) `git stash -u` to fast-forward past the produce commits only while nothing is rendering.

## Dec 7 2026 (midday run, 11:23 PT): 166 the green wave, 167 sonar, 168 the stiletto heel (STYLE v4, Saudi-dialect Arabic; post Wed Dec 9 PT morning)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 166-168 cannot go on Buffer (the
  same wall as 131-165); nothing was dispatched to Buffer (no status, no metrics, no requeue, no post run) and the post files went up with
  [skip ci]. How many builds went out today is not known (no Buffer reads).**
- TODAY Mon Dec 7 PT (`TZ=America/Los_Angeles date`; the run began 11:23 PT = 19:23Z). The stored prompt says "tomorrow", but TOMORROW Tue
  Dec 8 PT is full (160-162, the midday run of Dec 6, hold its first three slots and 163-165, the evening run of Dec 6, the last three),
  so 166-168 take WEDNESDAY Dec 9 PT's first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z), AR Instagram 00:00 / 03:00 /
  06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z; 9 h after 165's 15:30 PT Tue, then 3
  h apart). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push (all 18 land on Wed Dec 9 PST at the
  planned slot) and every lane scanned across posts/*.yml (184 files): no other post within two hours. The owner message says why the
  builds are on Wednesday and not Tuesday: Tuesday is full. YouTube verified: all three hold it with `studio: 1`; Arabic Instagram +
  TikTok held (allowance 0).
- NEXT FREE SLOTS (the evening run of Dec 7, builds 169-171; 168's line 10 promises 169, the range hood): WEDNESDAY Dec 9 PT's last three
  (TODAY will be Mon Dec 7, TOMORROW Tue Dec 8 is full, 166-168 hold Wednesday's first three): EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 9 /
  00:00Z / 02:30Z Dec 10), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 9), AR TikTok 09:30 / 12:30 / 15:30 PT
  (17:30Z / 20:30Z / 23:30Z Dec 9; 3 h after 168's 06:30 PT, then 3 h apart). Verify every one with `TZ=America/Los_Angeles date -d`
  before writing it (done for these nine on Dec 7).
- Step 0: state/buffer-quota.json read first (English 2, Arabic 0), so no tools.yml status, metrics, requeue or post run was dispatched
  (an account under 60 requests gets posts only: the Nov 29 rule); nothing could be requeued and how many builds went out today is not
  known.
- LINEUP: 166-168 taken (pushed first, before any scene work); 176 the shipping container, 177 the power line, 178 the computer mouse and
  179 the self-checkout appended (7ad388ec; their strings and care notes come from claude/build-it-power-line-and-self-checkout-dec-7.md,
  claude/build-it-computer-mouse-dec-7.md and higgsfield/ideas.md sections HA and HB; the mouse's soft Dec 9 peg passes, its entry says
  so). Eleven entries are ahead after this run: 169 the range hood, 170 the UPS, 171 the tuning fork, 172 the swamp cooler, 173 the car
  battery, 174 the door closer, 175 the fluorescent tube and those four. The evening run of Dec 7 takes 169-171, finds eight ahead
  (172-179) and must append at least one (nine ahead after it); the open list of the Dec 5 midday entry (railway air brake, welded rail,
  Ethernet, the standard rail gauge, jackhammer, image stabilization, pile driver) is untouched.
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`): EN 206 / 209 / 204 words (1,093 / 1,032 / 1,074 characters), AR 127 / 141 / 136
  words (755 / 765 / 759 characters, inside the 740-770 aim); check_plain OK (aim notes only, listed and not failed: greenwave EN 206 and
  sonar EN 209 words against the 180-205 aim, sonar AR 141 against 122-138; the voices still came out at 68-72 s); check_hook passes
  (below). WebSearch returned only lists of links this run (no page text) and there is no WebFetch, so every fact comes from the
  string-checked LINEUP lines and their care notes. Facts:
  - 166 the green wave (hook "Drive at the right speed and every light turns green."; lights that run alone stop every car, so the
    engineers put them on one clock; a car needs time to reach the next light, so each green starts later by distance divided by speed
    (our sum: 400 m at 50 km/h is 28.8 s, said as twenty-nine seconds); cars travel in a group and a short green lets only a few through,
    so engineers draw time against distance and find the widest green band, a good one about half the cycle (FHWA's 40-55% said as "about
    half"); bikes are slower than cars, so a car wave stops them at every light; one street in Copenhagen times its lights for bikes at 20
    km/h and its green wave runs 2.5 km (no street name, no 30,000 riders); the care notes: no first year or place, FHWA's left-turn "30-
    to 50-percent" figure never used, no cut-off for "close" signals, a made-up street and cars, no faces; tag: the only thing it cannot
    fix is the car that stops at a green light); 167 sonar (hook "A ship can hear an iceberg it cannot see."; fog hides ice until it is
    close; an inventor built a steel tube that sends sound through water and hears it come back; would ice send an echo at all? nobody
    knew until a ship tried; in 1914 a ship sent a sound at a tall iceberg and a little more than a second later the echo came back; a
    sound is not a number, so the ship halves the wait (there and back) and multiplies by the speed of sound (none given, per the care
    note); the same ping aimed down measures the sea floor and ships still use the idea today; the tests heard ice from half a mile to
    about two miles; the care notes: the Titanic is not said to have started the project, no war scenes, a cartoon cutter and berg, no
    real faces; tag: the iceberg just repeated everything you said); 168 the stiletto heel (hook "A stiletto heel can press harder than an
    elephant's foot."; pressure is weight divided by area and a heel puts your weight on a patch smaller than a coin; a thin wooden heel
    would snap because wood needs a wide heel, so makers hid a steel strip inside; a fifty-kilo woman on one heel gives about forty times
    the pressure of air (the Physics Factbook sum), so floors dent, and over fifteen times an elephant's foot ("more than 15 times", the
    page named in the care note); double the width and the pressure drops to a quarter; in the 1950s people wanted it thin, so designers
    kept the thin steel heel and the style spread; the care notes: no year for the first stiletto and nobody named for the first shaft,
    none of the Wikipedia sentences tagged [citation needed], no "up to 100 atm", shoes only; tag: the floor has never once forgiven a
    stiletto).
- Voices (ElevenLabs through voice.yml: Miles for EN, Mansour for AR; the video is about 3.1 s longer than the voice): ONE batch, 19:46Z =
  11:46 PT (runs 47903310162, 47903314300, 47903319613; commits e1d33035, aa11d178, 6381a627), no retakes. Final takes: greenwave EN 69.54
  s / AR 69.61 s, sonar EN 68.19 / AR 72.42, stiletto EN 71.16 / AR 70.57 (tempo 1.0 everywhere). The Arabic voice worked on the first
  batch (no credit failure, no English-only fallback) and none of the three came near the 77 s cap, so the 740-770 character aim of the
  Dec 6 lesson works.
- Voice checks (Whisper small, sherpa-onnx; the model was missing in this sandbox and came from the k2-fsa "asr-models" release, 639 MB in
  about 2 minutes, only the *int8* and *tokens* files extracted): English greenwave 8/208 word differences (all numbers: fifty, four
  hundred, twenty and twenty-nine written as digits), sonar 4/209 ("hears" heard as "here's", "ice" as "I", "wait" as "weight" on lines 7
  and 11), stiletto 7/205 (the opening "A" heard as "but", "hid" as "hit" on line 5, "floors" as "floor's", the numbers). "hid" / "hit"
  stays a doubt (this run cannot listen to the voice, and the final mix gives "hit" too); it was not re-voiced because a voice run plus a
  re-render costs about 45 minutes. Arabic: weak lines none in all three (0-21% a line; the 21% is stiletto line 12 with the digits 15 and
  40).
- Hook check with the real voices (tools/check_hook.py): all hook rules pass for all three kits in both languages. English hook 10 / 9 /
  10 words spoken in 3.1 / 2.8 / 3.3 s (grade 2.5 / 3.7 / 6.0, limit 7.0), first problem told by 8.4 / 7.9 / 8.5 s; Arabic hook 7 / 8 / 9
  words in 3.5 / 3.3 / 3.9 s, first problem by 8.3 / 8.8 / 8.9 s (limit 10.0). Listed, not failed: stiletto line 6 has 25 words; "iceberg"
  and "stiletto" stay as 3-syllable words.
- Scenes (LOOK = 3, every set names its light; all three are `class X(Mix, EpisodeV2)` from kit/episodes/b3mix.py): anchors all found in
  both languages, sweeps clean (EN 146 / 143 / 149 frames, AR 146 / 152 / 148, slowest frame 0.65-1.09 s, 101 / 86 / 99 sounds),
  save/restore balanced (greenwave 291 / 291 frames, sonar 286 / 303, stiletto 298 / 295 (EN / AR)), covers inside the grid crop; EN
  covers "GREEN WAVE", "SONAR", "STILETTO HEEL"; AR "موجة خضراء", "سونار", "كعب رفيع":
  - greenwave.py (891 lines; sets street, clock, delay, band, bike, stat, tag; a made-up street, cars and people, no brand): street = four
    lights that turn green one after another (hook), a car stopped at one red light with three lights waiting and a "?" (break1), cta (a
    sonar ping teaser) and closer (cruising on a green wave); clock = one clock wired to four lights that switch together (fix1) and the
    same clock with each green starting as a car arrives (reveal); delay = two lights go red together and the car reaches the second one
    on red (break2), then 29 s = 400 m / 50 km/h on a speed sign (fix2); band = a group of cars at a short green, three through (break3),
    then a time-distance diagram with the widest green band and a half cycle (fix3); bike = a car wave runs past and a slow bike meets red
    (break4), then lights timed for a bike, a Danish flag and a 20 sign (fix4); stat = a row of lights with a wave (cards "29 s" over THE
    GAP BETWEEN GREENS and "2.5 km" over COPENHAGEN'S BIKE WAVE; AR the digits "29" and "2.5" with Arabic small text); tag = a car stops
    at a green light and a queue honks.
  - sonar.py (875 lines; sets sea, tube, echo, calc, deep, range, tag; a cartoon cutter and iceberg, no war scenes, no faces except the
    iceberg's smile in the tag): sea = a ship, fog and a hidden iceberg the ship hears (hook), the ship sails into fog and the ice shows
    only when close (break1), cta (a ping and a stiletto teaser) and closer (ping out, echo back); tube = a steel tube in the hull sends
    sound and hears the echo (fix1); echo = "would ice answer?" with a "?" (break2), then 1914 and a stopwatch while the ping goes there
    and back (fix2), the same trip again for the reveal; calc = a sound is not a number (break3), then wait / 2 x speed of sound =
    distance (fix3); deep = how deep is the water (break4), then the ping aimed down at the sea floor (fix4); range = ice heard from half
    a mile to about two miles (cards "1+ s" over FOR THE FIRST ECHO and "0.5-2 mi" over WHERE TESTS HEARD ICE; the ARABIC video has ONE
    card, "0.5-2" over "ميل: من وين جاء الصدى", because the Arabic script has no sentence for the first echo's second); tag = the iceberg
    repeats a HELLO!.
  - stiletto.py (997 lines; sets press, area, wood, floor, style, stat, tag; shoes and legs only, the floor in the tag has a cartoon
    face): press = an elephant's foot and a stiletto press a wooden floor and the heel dents it more (hook), a seesaw where the elephant
    outweighs a person and a "?" (break1), cta (a range-hood teaser) and closer; area = PRESSURE = WEIGHT / AREA with a heel tip smaller
    than a coin (fix1), then a tiny patch against an elephant's wide foot (reveal); wood = a thin wooden heel snaps while a wide one holds
    (break2), then a steel strip slides inside the thin heel (fix2); floor = 50 kg on one heel, 40x the air, a dent with cracks (break3),
    then the heel twice as wide and four pressure blocks fall to one (fix3); style = a wide block heel with a no-sign and a "1950s" tag
    (break4), then the thin steel heel and a globe with pins (fix4); stat = three bars (heel, elephant's foot, air; cards "15x" over AN
    ELEPHANT'S FOOT and "40x" over THE AIR AROUND US; AR "15" over "ضعف رجل الفيل" and "40" over "ضعف ضغط الهواء"); tag = three stomps,
    dents and an angry floor face with "NOPE.". The Arabic names the parts in another order than the English, so those beats hang on
    independent events (dent0 = min(floors, dent), tend4 = max(wide4, thin4), fix2end = max(strong2, thin3)).
- Produce (produce.yml, force=true, en + ar, look 2; each dispatched as soon as that build's checks were done, the three runs overlapped):
  greenwave run 47912702226 (dispatched 12:33 PT, collect commit 54cb04c2 at 21:06Z = 13:06 PT), sonar run 47912898478 (12:34 PT, d8b250fd
  at 21:09Z) and stiletto run 47913453078 (12:37 PT, 51a7458d at 21:12Z). The make jobs took 8-15 minutes (video 402 s for greenwave and
  stiletto, 239 s for sonar), but every collect job then sat about 7 minutes in actions/checkout (the repository is large), so a produce
  run is about 35 minutes from dispatch to commit: do not poll for the commit sooner.
- Reports (review/<slug>/report.json): all six ok, issues none, cover true, 1080x1920, 30 fps, -14.0 LUFS, true peaks -1.9 to -2.2 dBFS.
  Seconds EN / AR (megabytes): greenwave 72.63 / 72.70 (11.5 / 11.2), sonar 71.30 / 75.53 (10.7 / 10.8), stiletto 74.27 / 73.67 (10.3 /
  9.9); gates EN 61.0-78.5, AR 60.5-80.0. Whisper on the final English mixes: greenwave 17/208 (all number and unit formats: "50 km/h",
  "400 m", "29 seconds", "2.5 km", "we're"), sonar 6/209 ("ice" heard as "I", "wait" as "weight" twice, "ping" as "pain" under the ping
  sound and "sea floor" as "seafloor"), stiletto 6/205 ("hid" as "hit", "floors" as "floor's", the numbers). media/ is 1,947,031,480 bytes
  (1.95 GB, 107 files) with 166-168 (1,882,618,172 bytes with 163-165): nothing can be retired while the English Instagram + TikTok posts
  sit behind the Buffer wall, so it grows about 64 MB per three builds (about 130 MB a day).
- Viewed: the QA sheets of all six videos (the right picture under every beat), all six covers (titles inside the grid crop), and the stat
  beats cut from the final mp4s with ffmpeg: greenwave EN ("29 s", then "2.5 km" beside it) and AR (29, then 2.5), sonar EN ("1+ s", then
  "0.5-2 mi" with the HALF A MILE / TWO MILES scale) and AR (only the 0.5-2 card), stiletto EN (15x, then 40x over the three bars) and AR
  (15, then 40). Left as they are: in the Arabic greenwave the cut into the closer shows the street panel empty with scan streaks for two
  frames (about 0.07 s, at 64.0 s), the usual set switch; in all three builds the stat cards stay about 0.3 s over the closer's first
  frames (the same in the earlier builds).
- Pages: run 47921260881 on e1d2d62a (the next commit after 51a7458d, the last produce commit: another project's push at 21:17:46Z)
  success at 21:26:28Z (started 21:17:51Z, 8.6 minutes). The two runs on 51a7458d (both created 21:13:02Z) were cancelled, one at once (a
  duplicate trigger) and one at 21:17:55Z by that newer push, and the runs on the earlier produce commits (54cb04c2, d8b250fd) were
  cancelled by newer pushes too. The posts went up after that, in one commit with this entry, at 13:31 PT (21:31Z, commit 311c9367).
- Posts: posts/ep166-greenwave.yml, ep167-sonar.yml, ep168-stiletto.yml (date 2026-12-09, `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]`, `studio: 1`, per-language at:, the Arabic text in the white dialect, plain hashtags; "next:" lines 166 "sonar 🚢", 167 "a
  stiletto heel 👠", 168 "a range hood 🍳"). All 18 captions pass post.py's caption_for + check_post (0 PROBLEM lines over the whole
  preview; the English captions are 738-744 characters with 5 hashtags). Every at: read back with `TZ=America/Los_Angeles date -d` (PST):
  EN 06:00 / 08:30 / 11:00, AR Instagram 00:00 / 03:00 / 06:00, AR TikTok 00:30 / 03:30 / 06:30, all Wed Dec 9; a scan of all 184 files
  found no other post within two hours in any lane. No posting run started and no state/ep166-168.json exists: the English Instagram +
  TikTok of 166-168 are NOT on Buffer, like 131-165 (the preview shows 166's two at 14:00Z and says "waits (10 posts already queued on
  this channel)" for 167 and 168; the last two English requests were left unspent, as on every run since Dec 1).
- Show run (Mon Dec 7, 13:17 PT, which falls while this run waits for the produce runs): 166-168 post on Wed Dec 9 at 06:00 / 08:30 /
  11:00 PT, so their voices are NOT free for it (greenwave, sonar, stiletto join webcam, autofocus, faradaycage, studfinder, differential,
  aerogel, rustspray, cottoncandy, spamfilter on the not-free list). `show/stock.py` lists a build as soon as episodes.yml has its entry
  and its Arabic voice exists (166-168 from 11:46 PT on) and never looks at post dates, so the show run has to check the posts/ dates
  itself; the post files of 166-168 went up only after the Pages gate, at 13:31 PT (21:31Z, commit 311c9367).
- Lessons for the next run: (1) a produce run takes about 35 minutes from dispatch to the collect commit (the collect job's checkout alone
  is about 7 minutes) and the Pages run about 8 more: dispatch each build as soon as its own checks pass and write the notes while the
  runs go; (2) another project's runner (the Higgsfield runner) pushes to main every few minutes and every push cancels the running "pages
  build and deployment" and starts a new one on the newest commit: wait for a Pages run on a commit that is a descendant of the LAST
  produce commit to end in success (mine on 51a7458d was cancelled at 21:17Z by e1d2d62a and rebuilt); (3) every episode file needs its
  own helpers: sonar.py crashed with `NameError: arrow` because `arrow` lives in greenwave.py and not in v2_base, `lerp_col` does not
  exist (use `mix(a, b, k)`), and a `person(...)` whose height is about 0 needs a guard; (4) when the Arabic names the parts in another
  order, hang the beats on independent events (`min` / `max` of the anchors) instead of moving the English anchors; (5) a stat card's
  `big` stays digits in Arabic, and when the Arabic has no line for an English card show only the cards the Arabic says (sonar: one card);
  (6) Whisper small is missing in a fresh sandbox: fetch sherpa-onnx-whisper-small from the k2-fsa "asr-models" release (639 MB, about 2
  minutes) and extract only the *int8* and *tokens* files into /home/claude/tts/asr/sherpa-onnx-whisper-small/; (7) `git pull --rebase` of
  the shared repository can take minutes: run it in the background with a timeout and a log (this run's three pulls took under a minute
  each); (8) `show/stock.py` does not look at post dates (see the show-run line above), so a show run must check the posts/ dates itself.

## Dec 7 2026 (show run, 13:17 PT): Survival Mode 17 "You vs the Road" (sm17) for Tue Dec 8; the seventh show episode made only of STYLE v4 builds
- TODAY Mon Dec 7 PT, TOMORROW Tue Dec 8 PT. Run 13:17-14:30 PT; hand-off done at 14:15 PT (main fd5f129e for the shorts, posts and
  texts; `show` branch replaced by handoff.py).
- Step 0. A Tools status run (state commit dc2f6c8d, 13:29 PT = 21:29Z) refreshed state/*.json; state/buffer-quota.json is unchanged:
  English 2, Arabic 0 (seen Dec 1 21:39Z), resets about Dec 10 (06:33Z / 08:15Z); no Buffer request was spent. `yt_desk.py check` (read
  again at 14:15 PT): nothing overdue. The ledger shows the main chat uploaded sm16 on Dec 6 at 17:33 PT (English) and 18:15 PT
  (Arabic) (ids in the project doc). The only failed show targets are still the Arabic TikTok posts of sm03 and sm04 ("potential
  spam"): not requeued, Arabic has 0 requests. posts/sm11.yml to sm16.yml still hold all six targets. list_triggers (enabled): the main
  chat's afternoon round is set for 00:45Z Dec 8 (16:45 PT today) and its evening round for 05:30Z (21:30 PT).
- Pick: differential (158), nightmirror (152), bikechain (151), dashcam (149): four STYLE v4 builds, Miles in English and Mansour in
  Arabic, one calm voice through each cut. Idea: FOUR SMALL THINGS ON THE ROAD, "No gears. No mirror. No chain." (بدون تروس. بدون
  مراية. بدون جنزير.). Order = the corner, the night road, the bike lane, the parking lot. Worlds THE CORNER / THE NIGHT ROAD / THE
  BIKE LANE / THE PARKING LOT (المنعطف / طريق الليل / مسار الدراجة / موقف السيارات); bosses THE SPIN / THE GLARE / THE SCRAPE / THE
  FULL CARD (الدوران / الوهج / الحك / الكرت المليان); cold-open stamps A TURN / TWO PICTURES / LEG POWER / SMALL CARD (لفّة / صورتين /
  قوة رجولك / كرت صغير); joke row `TIMES YOU TOOK A WRONG TURN 0` (كم لفّة غلط أخذت؟); line 8 "Four levels, and you never took a wrong
  turn. The dash cam has it all on video. ..." The three "No ..." lines name the first three levels; the dash cam that records over
  itself is the surprise of the final level. Chips only from the builds' scripts (2 m, 50/50, 1; 2, 4%, 1959; 98%, 13, 20; 4, 1,
  2013). The ribbon carries a road (`ribbon_icon: road`, not crossed out). THREE NEW ICONS in kit/show/layout.py, `icon_mirror`,
  `icon_chain` and `icon_road`, registered in ICON; looked at at cold-open size on a test sheet first (the first mirror, with an
  antenna stem and two eye-like headlights, read as a robot head and was redrawn: a mirror under a windshield arc with a road in it
  and far headlights, then more contrast). In the finished cold opens (4 fps strips) the gear, the mirror and the chain read clearly;
  the mirror is the least obvious at 200 px and "NO MIRROR" under it carries it. Rule for "free": differential posts Mon Dec 7 16:00
  PT, the day BEFORE the show goes public (the show's first piece is Tue Dec 8 09:00 PT), the same way sm14 used cabinlights (140,
  posting the evening before); nightmirror, bikechain and dashcam posted on Dec 6.
- Spec lessons (also in kit/show/README.md): an Arabic stamp must be words only (a digit inside it, "4 ساعات", is drawn on the wrong
  side of the word), so the stamps are كرت صغير / قوة رجولك and the English L3/L4 stamps were changed to LEG POWER / SMALL CARD so they
  do not repeat the numbers on screen; the Arabic boss is "الكرت المليان" (dialect) because "الممتلي" ends in a deep-tail letter and
  would meet the sub line; the four Arabic boss cards were zoomed 4x and clear their sub lines. Arabic line 8 was cut from 15 to 14
  words (check_plain max 14).
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 841 characters / 163 words, AR 696 characters / 118 words. check_plain OK. Whisper
  small (sherpa-onnx, model fetched this run from the k2-fsa release into /home/claude/tts/asr; the download was cut once at 145 MB
  and finished with `curl -C -`): EN only digit differences; AR weak lines none (the dialect spellings Whisper writes differently,
  "موقث" and "الجديم", score 2%). No retakes. Cost 1,537 voice characters (EN 841 + AR 696; closing lines reused), one voice run
  (commit bf1df15b, 21:47Z). ElevenLabs balance read before the job: 59.9% of 613,234 used; read again at 14:17 PT: 374,200 (61.0%);
  the account is shared, so the difference is more than this episode's; the period resets Dec 22. The first `fetch prep thumb` run,
  made before the voices existed, stopped at the plan with FileNotFoundError for series/voice/sm17.json, as the README says.
- Shots (flash + thumbnail), each language with its own time where the builds differ: differential 2.4 / still 2.9 (the blue car
  turning, from above); nightmirror EN 3.4 / 3.9, AR 4.3 / 4.8 (the mirror with the bright and dim headlights; the Arabic build is
  about 0.8 s later); bikechain 3.2 / 3.7 (the chain on its sprocket with the big 98%); dashcam EN 5.3 / 5.8, AR 7.3 / 7.8 (the SD
  card with its big 4 HOURS; the Arabic build is about 2 s later).
- Cuts (QA): English full 5:11.8 (-14.0 LUFS, true peak -2.0 dBFS; 87.7 MB from the mux, 80.5 MB after the copy re-encode at crf 22;
  chapters 0:00 0:11 1:22 2:31 3:40 4:49), short 1:32.7 (-14.0, -2.1; 28.6 MB from the mux, 28.2 MB at crf 21); Arabic full 5:24.3
  (-14.0, -2.1; 87.0 MB from the mux, 79.7 MB at crf 22; chapters 0:00 0:13 1:27 2:39 3:49 4:59), short 1:38.4 (-14.0, -1.9; 28.9 MB,
  28.6 MB). The cuts are longer than the earlier ones (the Arabic full is the longest so far) because each level runs 69-73 s;
  accepted. Looked at: the four stills sheets before the long renders, then frames pulled from the FINAL files: contact sheets every
  4 s from both full cuts (three pages each, 250 px tiles), every 3 s from both shorts, both cold opens at 4 fps, the three boss flashes
  of both shorts at 5 fps, the four level-clear panels of each language at full size (the frame 2 s into the beat, so all three chips
  are in), the last frame of both full cuts and both thumbnails: words readable, nothing cut off, the right boss on each level, Arabic
  right to left (including "خطوة = 10 إنشات", read from the right), the YouTube card on both shorts, the subscribe pill on the last
  frame. Things that look odd on a sheet and are not defects: a sampled frame that lands on a stamp's slide-in, a cross-fade or a clear
  panel whose chips are still popping in; frame 0 of every cut is the cover (title card) followed by two dark frames. No blemish
  found. Render on 2 CPUs, the four cuts overlapping (13:55-14:12 PT): frames of the full cuts 743 s (EN) and 761 s (AR), shorts 340 s
  (EN) and 361 s (AR). "Broken pipe / Error muxing a packet" at the end of the full renders is harmless.
- Fact check before the hand-off: every number and fact in the chips, the YouTube texts and the posts texts was found in the four
  builds' own scripts (series/<kit>_lines.txt and _lines_ar_sa.txt). "4% LIGHT OFF THE FRONT" is the nightmirror script's "the glass front
  reflects only about 4 percent of light"; "1959" its magnet; "13 GEARS: THINNER CHAIN" and "20 STEPS = 10 INCHES" the bikechain
  script's thirteen gears and twenty steps; "2013 METEOR OVER RUSSIA" the dashcam script's last fact.
- Hand-off: media/sm17-en.mp4 + media/sm17-ar.mp4, posts/sm17.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm17.yml (date 2026-12-08), on main with [skip ci] (no posting run,
  no Buffer request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short
  12:15 on Tue Dec 8 (again "push negotiation failed; proceeding anyway", then pushed, with GitHub's size warning for the two full
  cuts). sheet.json answers 200, and so do both full cuts, both thumbnails and both shorts, with the exact sizes (79,694,990 /
  80,487,842 / 142,993 / 146,563 / 28,617,416 / 28,227,560 bytes: Arabic full, English full, Arabic thumbnail, English thumbnail, Arabic
  short, English short). The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's easy dialect; the Arabic TikTok
  text has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm17's TikTok +
  Instagram shorts stay on hold in posts/sm17.yml (its header says so), like sm11's to sm16's; a release now would only spend the last
  2 requests. The owner's call: upgrade Buffer's API, or post media/sm11-*.mp4 to media/sm17-*.mp4 by hand (captions in posts/), or
  wait for the reset. YouTube is not affected. The next show run expects the same for sm18.
- Stock after sm17 (stock.py): the Mansour group lists 36 builds, 35 without hagiasophia. Free at the next run (Tue Dec 8, 13:17 PT),
  by the rule above (a build may join if it posts before the show goes public): taipei, petronas, chairlift, resurfacer, eastgate,
  bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all posted), offside (121), popcorn (123), blackbox
  (124), dubaifountain (134), fanswitch (139), hearingaid, highlighter (145, 146), tapexray (148), polarized (153), freezerburn,
  plasmaball, soapbubble (154-156), studfinder (157, posts today 13:30 PT), aerogel (159, today 18:30 PT), rustspray, cottoncandy,
  spamfilter (160-162, Tue Dec 8 06:00, 08:30, 11:00 PT) and webcam, autofocus, faradaycage (163-165, Tue Dec 8 13:30, 16:00, 18:30
  PT): 32. NOT free: greenwave, sonar, stiletto (166-168 post Wed Dec 9, the day sm18 posts). Ideas still stand: the wind (taipei,
  petronas, eastgate, bahrainwtc), crossings (harbourbridge, akashi, chairlift), the factory (sodacan, floatglass, towercrane + one);
  the newer free builds (polarized, tapexray, hearingaid, highlighter, freezerburn, plasmaball, soapbubble, studfinder, aerogel) can
  make another idea once their scripts are read.
- Project doc claude/build-it-4-minute-show.md updated (status row 17, row 16's YouTube links from the ledger, the episode 17 format
  bullet, its shots, icons and voice cost, stock counts).


## Dec 7 2026 (evening run, 18:37 PT): 169 the range hood, 170 the UPS, 171 the tuning fork (STYLE v4, Saudi-dialect Arabic; post Wed Dec 9 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 169-171 cannot go on Buffer
  (the same wall as 131-168); nothing was dispatched to Buffer (no status, no metrics, no requeue, no post run) and the post files
  went up with [skip ci]. How many builds went out today is not known (no Buffer reads).**
- TODAY Mon Dec 7 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 8, so never take the date from the UTC clock),
  TOMORROW Tue Dec 8 PT is full (160-165), and 166-168 (the midday run) hold Wednesday's first three slots, so 169-171 take WEDNESDAY
  Dec 9 PT's last three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 9 / 00:00Z / 02:30Z Dec 10), AR Instagram 09:00 / 12:00 / 15:00 PT
  (17:00Z / 20:00Z / 23:00Z Dec 9), AR TikTok 09:30 / 12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 9; 3 h after 168's 06:30 PT). Every
  at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push; every lane scanned across posts/*.yml (188 files): the
  nearest other post of the same language is 150 minutes away (169 after 168). The owner message says why the builds are on Wednesday
  and not Tuesday: Tuesday is full (160-165). YouTube verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held.
  NEXT FREE SLOTS: the midday run of Dec 8 (builds 172-174; 171's line 10 promises 172, a swamp cooler) takes THURSDAY Dec 10 PT's
  first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 10), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z /
  14:00Z Dec 10), AR TikTok 00:30 / 03:30 / 06:30 PT; the evening run of Dec 8 (175-177) takes Thursday's last three: EN 13:30 / 16:00 /
  18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT, AR TikTok 09:30 / 12:30 / 15:30 PT. Verify them with `TZ=America/Los_Angeles date -d`.
  Note for the show run: 169-171 carry post dates of Dec 9; `show/stock.py` does not look at post dates, so a show run must not use them
  before their English posts and Studio uploads exist (lesson 8 of the Dec 7 midday entry).
  After Dec 10 06:33Z the English allowance returns: the first run after that should read state/buffer-quota.json before assuming the wall.
- Step 0: no status or metrics dispatched (an account under 60 requests gets posts only: Nov 29 rule; English 2, Arabic 0);
  state/buffer-quota.json read before anything else; yt_desk check: nothing overdue; nothing requeued (no Buffer reads);
  claude/build-it-performance.md got a dated Dec 8 entry (no reads, nothing new to compare).
- LINEUP: 169-171 taken (pushed first, acb25e3b); this run appended 180 the lunar lander (a dated peg: Apollo 17 landed Dec 11, 1972; read
  its entry before taking it), 181 the chess clock, 182 the steady camera (image stabilization) and 183 the standard railway gauge. Twelve
  entries ahead after this run (172 the swamp cooler, 173 the car battery, 174 the door closer, 175 the fluorescent tube, 176 the shipping
  container, 177 the power line, 178 the computer mouse, 179 the self-checkout, 180-183); the midday run of Dec 8 takes 172-174 and finds
  nine ahead, the evening run takes 175-177 and finds six, so it must append at least three.
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`, committed 679387bb at 18:53 PT): EN 209 / 198 / 210 words (1,036 / 1,009 / 1,061
  characters), AR 132 / 132 / 132 words (739 / 752 / 756); check_plain OK for all three. Facts, all from the LINEUP lines and their care
  notes (claude/build-it-range-hood-dec-6.md, build-it-uninterruptible-power-supply-dec-6.md, build-it-tuning-fork-dec-6.md):
  169 the range hood (a hood over the stove and a fan pull up the smoke and steam; grease would clog the fan and pipes, so a metal mesh
  filter catches it and is washed; the air that gets through is still dirty, so a duct carries it through the ceiling and outside; some
  kitchens cannot run a duct, so a ductless hood passes the air through a charcoal filter and sends it back; charcoal cannot be washed and
  is replaced about every six months at most; the heat and steam stay in the kitchen; tag: a ductless hood does not get rid of your smoke,
  it gives it a bath and sends it back); 170 the UPS (a battery in a box between the wall and the computer; a battery pushes electricity one
  way and the wall pushes it back and forth, so an inverter turns battery power into wall power and a charger fills the battery; a slow switch
  to the battery lets the computer go dark first, so a switch watches the wall and moves the computer over the moment the power dies; even a
  fast switch leaves a tiny gap, so the best kind runs the computer from the battery all the time and the wall only keeps it full; a battery
  lasts minutes, up to about fifteen, enough to save and shut down; no brand, no price, no "double conversion" jargon; tag: a UPS cannot
  beat a blackout, it gives you time to hit save); 171 the tuning fork (almost silent until its stem touches a table; one steady note because
  steel rings the same note every time; two prongs swing apart and together and where they join it hardly moves, so you can hold it; a struck
  bar also rings higher notes that muddy the sound and in a fork they fade much faster; in open air the prongs push the air in opposite ways
  and cancel, so the stem goes on a table, a big flat thing that pushes much more air; the first higher note is about six times higher and
  fades fast; invented in 1711; tag: a tuning fork cannot play a song, it only tells the truth about one note).
- Voices (ElevenLabs Miles / Mansour, voices.yml; one voice run per kit, no retakes, no credit failure; ups 02:59:28Z, tuningfork 02:59:45Z,
  rangehood 03:04:13Z): rangehood EN 66.04 s / AR 67.38, ups EN 66.29 / AR 67.73, tuningfork EN 71.93 / AR 72.61 (the video is about 3.1 s
  longer than the voice; tuningfork's English is the longest at 75.03 s but inside the 78.5 s gate, so it was not re-voiced). Script characters
  sent: EN 3,106 (1,036 + 1,009 + 1,061), AR 2,247 (739 + 752 + 756). No ElevenLabs usage figure was read this run (calls to ElevenLabs stay
  in Actions; the last reading on record is 343,423 of 613,234 characters on Dec 5 at 19:44Z; the plan resets Dec 22).
- Voice checks: Arabic tools/check_ar_voice.py "weak lines: none" for all three. Hook check with the real voices (tools/check_hook.py): all
  hook rules pass for all three kits in both languages. English hook 11 / 10 / 12 words spoken in 3.1 / 3.1 / 4.1 s, first problem told by
  7.7 / 7.7 / 8.5 s (limit 9.5); Arabic hook 7 / 8 / 9 words in 3.8 / 3.1 / 4.4 s, first problem by 8.7 / 7.9 / 8.9 s (limit 10.0). The open
  loops: line 2 asks "where does the smoke go", "how does a computer not notice the power dying", "why is it shaped like a U" and line 11
  answers each.
- Scenes (LOOK = 3; all three are `class X(Mix, EpisodeV2)` from kit/episodes/b3mix.py with STAT_XS, STAT_KEYS and STAT_W set; a new shared
  helper file kit/episodes/b4util.py holds what the three scenes use (along, path_of, stream, beads, ramp_int, wave, curve, tile_wall, drop,
  duck, bubble_bath, face, cloud_blob, arrow, arrow_path, fork_icon, rings, hand, note_sym)). Anchors all found in both languages, sweeps clean
  (every frame drawn, slowest 0.52-0.58 s), save/restore balanced, covers inside the grid crop; EN covers "RANGE HOOD", "UPS", "TUNING FORK"
  (two lines); AR "شفّاط مطبخ", "يو بي إس", "شوكة رنانة":
  - rangehood.py (689 lines; sets kitchen, hood, mesh, duct, charcoal, stat, bath; a made-up kitchen, pot, stove and house, no brand, no faces
    except the cartoon cloud in the bath): kitchen = hook, break1, cta, closer; hood = fix1 and break2; mesh = fix2 and break3; duct = fix3 and
    break4; charcoal = fix4 and reveal (the charcoal pad is drawn inside a translucent canopy); stat = the six-month pad and the heat staying
    in (cards "6" over MONTHS AT MOST FOR CHARCOAL and "HEAT" over STAYS IN YOUR KITCHEN; Arabic "6" over "شهور: أقصى عمر للفحم" and "حرارة"
    over "تبقى في مطبخك"); bath = the smoke gets a bubble bath (tag).
  - ups.py (761 lines; sets desk, circuit, stat, tag; a made-up monitor, wall plate and UPS box, no brand): desk = hook, break1, cta, reveal and
    closer (a computer going dark, a clock, the box with its battery lit); circuit = fix1 to fix4 and their breaks on one dashed loop (the wall,
    the box with battery, charger and inverter, a switch and the monitor; a one-way and a two-way wave; a slow switch with an eye watching the
    wall; a fast switch with a tiny gap; the battery in the middle all the time); stat = a battery and a save button (cards "15" over MINUTES, AT
    MOST and "SAVE" over YOUR WORK, THEN SHUT DOWN; Arabic "15" over "دقيقة على الأكثر" and "حفظ" over "شغلك وبعدين تطفّي"); tag = a monitor with a
    save button.
  - tuningfork.py (616 lines; sets stage, steel, hold, waves, air, stat, tag; a made-up fork, table, bar and hand, no brand, no faces): stage =
    hook, break1, cta and closer (a fork on a table, rings of sound); steel = fix1 (a bar and a steady note line); hold = break2, fix2 and
    reveal (a hand on a bar, then a fork whose two prongs swing apart and together); waves = break3 and fix3 (a struck bar's wave with six
    higher notes that fade fast in a fork); air = break4 and fix4 (two prong waves that cancel in open air, then the stem on a table and a loud
    wave); stat = a note wave and a six-times-higher wave (cards "6x" over FIRST HIGHER NOTE, ABOUT and "1711" over THE FORK WAS INVENTED; the
    ARABIC video has one card, "6" over "مرات: أول نغمة أعلى", because its script has no sentence for the year, and the card sits in the middle
    because it is alone); tag = a staff of notes that settles into one gold note.
- Produce (produce.yml, force=true, en + ar, look 2; each dispatched as soon as that build's checks were done, the three runs overlapped):
  rangehood run 47977550890 (dispatched 19:16 PT, collect commit 6e7eb382 at 03:51Z = 19:51 PT), ups run 47978491787 (19:24 PT, ad06977d at
  03:55Z) and tuningfork run 47979401521 (19:31 PT, collect commit a626124f at 04:07Z = 20:07 PT). Each run: plan job 5.5 minutes (the checkout of the large repository), make
  job 20-24 minutes with the three overlapping (the "Make the videos" step itself 12 minutes; video 327 s for rangehood), collect job about 8
  minutes (its checkout again): about 35 minutes from dispatch to the commit, as in the midday run.
- Reports (review/<slug>/report.json): all six ok, issues none, cover true, 1080x1920, 30 fps, -14.0 LUFS, true peaks -2.0 to -2.2 dBFS.
  Seconds EN / AR (megabytes): rangehood 69.13 / 70.47 (10.7 / 10.5), ups 69.40 / 70.83 (12.6 / 12.2), tuningfork 75.03 / 75.70
  (12.5 / 12.3); gates EN 61.0-78.5, AR 60.5-80.0. The report now carries its own Whisper (base) check of the English mix (`mix_word_errors`,
  `mix_lines_off`): rangehood 2/209, ups 1/198, tuningfork 5/210 ("we're" for "we are", the letter U heard as "you", "seventeen eleven" as 1711). Whisper small on the final English mixes (new tool
  kit/tools/verify_mix_small.py, about 30 s a build): rangehood 3/209 ("grease" heard as "Greece" in line 4, "ductless" as "duckless" in lines 9
  and 14), ups 0/198, tuningfork 2/210 ("seventeen eleven" heard as 1711; not a voice fault). media/ is 2,074,657,175 (2.07 GB, 115 files) bytes with 169-171 (1,947,031,480 bytes with 166-168): nothing can be
  retired while the English Instagram + TikTok posts sit behind the Buffer wall, so it grows about 70 MB per three builds; .git is 4.7 GB.
- Viewed: the QA sheets of all six videos (the right picture under every beat), all six covers (titles inside the grid crop; tuning fork's
  English title is on two lines), and the stat beats cut from the final mp4s with ffmpeg: rangehood EN ("6", then "HEAT" beside it over wavy
  heat lines) and AR (6, then the heat card on the left), ups EN ("15", then "SAVE" over a save disk) and AR (15, then حفظ), tuningfork EN ("6x", then "1711" beside it over an old paper with a fork drawn on it) and AR (one "6" card, centred).
- Pages: the "pages build and deployment" run 47985764995 on cad1383c (a descendant of the last produce commit a626124f) ended in success at
  04:29:28Z (20:29 PT; it began at 04:20:15Z). Before it, the runs on a626124f, 936d2d22, d9acbe2e, e6138868, 06b1cc15, 0145c3fa and 44873e0f were each cancelled by the next push of
  the other runners (the Higgsfield runner, yallah, darija and scary push to main every few minutes), so the gate needed a quiet window of
  about nine minutes and opened 22 minutes after the last produce commit (04:07:48Z): do not push anything of your own while a Pages run is
  in progress, it cancels the run (a successful run takes 8.3-9.4 minutes, sometimes 12-14).
- Posts: posts/ep169-rangehood.yml, ep170-ups.yml, ep171-tuningfork.yml (date 2026-12-09, `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]`, `studio: 1`, per-language at:, the Arabic text in the white dialect, plain hashtags; "next:" lines 169 "a UPS 🔋" / "يو بي إس 🔋",
  170 "a tuning fork 🎵" / "شوكة رنانة 🎵", 171 "a swamp cooler ❄️" / "مكيّف صحراوي ❄️") went up with [skip ci] at 20:30 PT (04:30Z, commit 52cfbea6, one commit
  with this entry and the two new tools): EN 13:30 / 16:00 / 18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT, AR
  TikTok 09:30 / 12:30 / 15:30 PT, all Wed Dec 9, each converted back with `TZ=America/Los_Angeles date -d`. All 18 captions pass post.py's
  check_post and the whole `python3 scripts/post.py --preview` prints 0 PROBLEM lines. No posting run, no state/ep169-171.json.
- New tools (kit/tools): `verify_mix_small.py <kit> <english mp4>` (Whisper small on the final English mix, line by line, about 30 s; the
  produce report only runs Whisper base) and `check_all.sh <kit>` (sweeps, save checks and covers in both languages, one after another through
  the CPU slots, writing out/checks/<kit>_*.txt; run it in the background while you read the contact sheets).
- Lessons for the next run: (1) a produce run is about 35 minutes from dispatch to its commit (plan 5.5 minutes, make 20 with three runs
  overlapping, collect 8 with the same big checkout) and the Pages gate adds up to 10 more, so dispatch each build as soon as its checks pass
  and write the notes while the runs go; (2) commit the WHOLE shared helper file before the first scene that imports from it: kit/episodes/
  b4util.py got curve, rings, hand, note_sym and fork_icon after the rangehood commit, and the UPS commit had to carry them; (3) look 3 blooms
  bright fills: a pure white or pale lamp, pot or steel part turns into a white blob, so use steel greys around #CBD5E1 and a low-alpha glow;
  (4) the Arabic anchors match a NORMALISED SUBSTRING of the line, so a short key such as "يو" also hits "الكمبيوتر": use a longer word of the
  same line ("اسمه"); (5) when the Arabic script has no sentence for a second stat card, give TEXT["ar_sa"]["stat"] one pair, centre that card
  and its picture (STAT_XS second pair (540, ...), picture at x=540) and guard the second picture with `"s2" in T`; (6) Arabic labels inside
  pictures use Western digits ("ذراع 1"), as the cards and the build number do; (7) `save_check.py` finds a lost `self._end(c)` or an
  extra `c.restore()` that a sweep never shows: `_end` closes the panel clip AND the view, so a draw method must not restore after it;
  (8) run `tools/check_all.sh <kit>` in the background and read the sheets meanwhile; (9) the report's own `mix_word_errors` already covers the
  English mix, so Whisper small is a second look at what the base model got wrong ("grease" as "Greece", "ductless" as "duckless").

## Dec 8 2026 (midday run, 11:23 PT): 172 the swamp cooler, 173 the car battery, 174 the door closer (STYLE v4, Saudi-dialect Arabic; post Thu Dec 10 PT morning)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 172-174 cannot go on Buffer
  (the same wall as 131-171); nothing was dispatched to Buffer (no status, no metrics, no requeue, no post run) and the post files
  went up with [skip ci]. How many builds went out today is not known (no Buffer reads).** A tools.yml `status` run that was dispatched
  by mistake at the start was cancelled before it reached its Buffer step (no request was made).
- TODAY Tue Dec 8 PT (`TZ=America/Los_Angeles date`; the run began 11:23 PT), TOMORROW Wed Dec 9 PT is full (166-171: 166-168 at 06:00 /
  08:30 / 11:00 PT and 169-171 at 13:30 / 16:00 / 18:30 PT), so 172-174 take THURSDAY Dec 10 PT's first three, as the Dec 7 notes said:
  EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 10), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR
  TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z; 9 h after 171's 15:30 PT Wed, then 3 h apart, 4 h before the show's 10:30 PT).
  Every at: was turned back into PT with `TZ=America/Los_Angeles date -d` before the push (all land on Thu Dec 10 at their slot).
  NEXT FREE SLOTS: the evening run of Dec 8 (175-177) takes THURSDAY Dec 10 PT's last three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 10 /
  00:00Z Dec 11 / 02:30Z Dec 11), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 10), AR TikTok 09:30 / 12:30 / 15:30 PT
  (17:30Z / 20:30Z / 23:30Z Dec 10). YouTube is verified: all three hold it with `studio: 1`; Arabic Instagram + TikTok held as before.
  Buffer's Arabic allowance returns at Dec 10 08:15Z (00:15 PT), AFTER the 00:00 PT Arabic slot of 172, and the English one at Dec 10 06:32Z
  (Dec 9 22:32 PT): the first run after that (the midday run of Dec 9) must read state/buffer-quota.json, then give 166-174 fresh slots.
- Step 0: no status or metrics dispatched (English 2, Arabic 0: Nov 29 rule); `python3 scripts/yt_desk.py check`: nothing overdue; nothing
  requeued (no Buffer reads).
- LINEUP: 172-174 taken (pushed first, as the stored prompt says); nine entries ahead (175-183). The evening run takes 175-177 and finds six,
  so it must append at least three (the open list is in the Dec 5 midday entry).
- Scripts (`kit/series/<kit>_lines.txt` / `_ar_sa.txt`): EN 212 / 213 / 210 words (1,050 / 1,116 / 1,096 characters), AR 141 / 134 / 135 words
  (788 / 792 / 773 characters; the Arabic of 173 and 174 was cut once to fit the 77 s voice cap: commit 9bd5f264). Facts come from the LINEUP
  lines and their care notes plus higgsfield/ideas.md, sections FA (swamp cooler), FU (car battery), FY (door closer): swamp cooler (water that
  dries into air takes heat with it; a puddle touches little air, so a fan pulls hot air through a wet pad; the pad dries, so a pump and a
  tray; the wet air fills the room, so a window cracked open; far less electricity than an air conditioner (NO figure: see lesson 2);
  "swamp" may come from the algae smell of early units; tag: works best where nothing is swampy); car battery (two kinds of lead plate in
  acid; a cell gives about two volts, six cells in a row 12.6; a start turns both plates into lead sulfate, the alternator runs the reaction
  backwards; left flat the sulfate builds up and cracks the plates; a start takes under three percent of the charge; a motoring club: about
  a third weaker at freezing, more than half weaker at minus eighteen; tag: it can start an engine, not a cold morning); door closer (a
  spring stores your push; oil through small holes brakes it; the last few degrees get their own valve and speed so the latch clicks; a
  backcheck slows a door thrown open; a fire door held open by a magnet lets go when the alarm sounds; tag: it closes calmly, usually right
  after you remember your keys are inside).
- Voices (ElevenLabs Miles / Mansour, voices.yml; commits dff9a379 scripts, then d94f8528 / f2aac063 / 643befaf at 19:40-19:42Z and the
  re-voiced Arabic of carbattery and doorcloser at 19:49Z): swampcooler EN 69.61 s / AR 71.68, carbattery EN 72.62 / AR 73.80, doorcloser
  EN 70.39 / AR 75.61 (the video is about 3.1 s longer than the voice). Arabic `tools/check_ar_voice.py` on the FINAL voices: swampcooler and
  doorcloser "weak lines: none"; carbattery line 5 came back at 31 % ("ورا بعض" heard as "وربعظ"), so it was rewritten to "فيركّبون ست
  خلايا في صف واحد" (anchor "ورا" -> "صف", label "ست خلايا في صف"), commit 55df9efd, and the Arabic voice was made again with voice.yml
  `kit=carbattery langs=ar force=true` (only that line: 63 characters of ElevenLabs; run 48160334436, 74.02 s of voice, the line now 23 %,
  weak lines: none); sweep and save check of the Arabic scene clean again, then the Arabic video of 173 was made again (produce `only=
  ep173-carbattery langs=ar force=true`). English checked line by line with Whisper small on the final mixes (see Produce).
- Scenes (LOOK = 3, `class X(Room5, Mix, EpisodeV2)` / `Mix, EpisodeV2`; a new shared helper file kit/episodes/b5util.py; every anchor found in
  both languages, `sweep=0.5` clean in both languages, `save_check.py` balanced, covers "inside the grid crop"): swampcooler.py (a cutaway
  cooler, wet pad, pump and tray, a window, two bars and a thermometer for the stat beat, a cactus and a crossed-out swamp for the tag),
  carbattery.py (six cells of lead and lead-dioxide plates in acid, an alternator, a charge bar; a car on a snowy morning for the tag),
  doorcloser.py (a plan view of the door swinging on its hinge next to a hydraulic cutaway: spring, rack and pinion, piston with small holes,
  a magnifier on the latch for the last degrees, backcheck wedges; a fire door with a magnet, a wire, a bell, flames and smoke for the stat
  beat; a cartoon walker with a thought bubble holding a key for the tag). Covers EN "SWAMP COOLER", "CAR BATTERY", "DOOR CLOSER" (two
  lines); AR "مكيّف صحراوي", "بطارية سيارة", "ذراع باب هيدروليكي".
- Produce (one run per slug; each is about 35 minutes from dispatch to its commit): swampcooler (run 48159026868, commit 8a1e23b1 at 21:23Z; the first render, run 48153774568, was cancelled to change the stat card, and a second,
  48155707988, after 14 minutes stuck in the apt step) EN 72.70 s / AR 74.77, 12.7 / 12.6 MB; carbattery (first run 48153792499, commit
  2aa99cc8 at 20:53Z; the Arabic made again after the line-5 rewrite: run 48161456226, commit 88f21a6e at 21:25Z) EN 75.73 / AR 77.10, 11.3 / 11.2
  MB; doorcloser (run 48154529017, commit 616a681e at 20:52Z) EN 73.50 / AR 78.70, 13.0 / 13.2 MB; gates EN 61.0-78.5, AR 60.5-80.0. All six
  `ok: true`, `issues: []`, `cover: true`, LUFS -14.0, peak -2.0 to -2.2. Report Whisper base (`mix_word_errors`) 5/212, 8/213, 4/210 (numbers
  heard as digits, "swamp" as "Swap", "brake" as "break", "backcheck" as "back check", "we are" as "we're"); Whisper small on the final English
  mixes (tools/verify_mix_small.py): swampcooler 2/212 ("we're"), carbattery 4/213 ("12.6", "3%", "18", "in" heard as "and"), doorcloser 3/210
  ("brake" as "break", "backcheck" as "back check": not voice faults). Arabic stat cards of 169 and 170 re-made in run 48155112978 (commit
  8749fbd2 at 20:49Z; only the two Arabic mp4s changed).
- Viewed: the QA sheets of all six videos (the right picture under every beat), all six covers (titles inside the grid crop; "DOOR CLOSER" and
  "SWAMP COOLER", "CAR BATTERY" on two lines), the second stat card cut from the final mp4s with ffmpeg: swampcooler EN ("FAR LESS" beside
  "HUMID") and AR ("أقل بكثير" beside "رطب"), and the re-made Arabic of 169 ("حرارة" beside "6") and 170 ("حفظ" beside "15"); 174's Arabic
  contact sheet shows "مغناطيس" correctly.
- Pages: the "pages build and deployment" run 48167271770 on 7e6dda41 (a descendant of the last produce commit 88f21a6e and of 8a1e23b1) ended in
  success at 21:49:22Z (13:49 PT; it began 21:37:17Z). Before it the runs on 884ebe91 and 21f291d5 were cancelled by
  pushes of the show run (Survival Mode 18: spec, voices) and the status commits, so the gate opened 24 minutes after the last produce commit:
  do not push anything of your own while a Pages run is in progress. media/ is about 2.1 GB (121 files) and .git 4.7 GB.
- Posts: posts/ep172-swampcooler.yml, ep173-carbattery.yml, ep174-doorcloser.yml (date 2026-12-10, `hold: [en.youtube, ar.youtube,
  ar.instagram, ar.tiktok]`, `studio: 1`, "next:" lines 172 "a car battery 🔋" / "بطارية السيارة 🔋", 173 "a door closer 🚪" / "ذراع الباب
  الهيدروليكي 🚪", 174 "a fluorescent tube 💡" / "لمبة الفلورسنت 💡"; 171's lines promise "a swamp cooler ❄️") went up with [skip ci]: EN at 14:00Z / 16:30Z / 19:00Z, AR 08:00Z / 11:00Z / 14:00Z (+ TikTok 08:30Z / 11:30Z / 14:30Z), all Thu Dec 10, each converted back with
  `TZ=America/Los_Angeles date -d`. `python3 scripts/post.py --preview` prints 0 PROBLEM lines (172's English Instagram + TikTok show their text; 173
  and 174 say "waits (10 posts already queued on this channel)", which is fine behind the wall). No posting run, no state/ep172-174.json.
- NEW BUG FOUND AND FIXED (lesson 1): `v2.stat_card` drew the BIG word of a card in Poppins-Black, which has no Arabic letters, so an Arabic big
  word came out as empty boxes. Builds 169 ("حرارة") and 170 ("حفظ") had it in their Arabic videos (the Dec 7 evening entry says the stat beats
  were viewed and looked right: the boxes were not noticed in the small QA sheets, which show only the first card). Fixed in kit/bik/v2.py
  (an Arabic big word is drawn with Tajawal-Black through `text_ar`, shrunk to the card width), commit 3c694476; the Arabic videos of 169
  and 170 were made again with produce.yml `only=ep169-rangehood,ep170-ups langs=ar force=true` (their voices exist: no ElevenLabs
  credits; run 48155112978, commit 8749fbd2) and the second card was cut from the final mp4s and looked at: "حرارة" and "حفظ" now show.
  No other scene has an Arabic big word except 172 ("رطب", now also "أقل بكثير") and 174 ("مغناطيس", "الإنذار"); a scan of all 149 scene
  files found only 169, 170, 172 and 174.
- Lessons for the next run: (1) ALWAYS cut the second stat card from the final Arabic mp4 and look at it (ffmpeg -ss <s2 + 1.5>), the QA
  sheet shows only the first card; (2) read the LINEUP care note against every number on a card: the swamp cooler's card said "60-80%" while
  the care note says "far less, the figure has no test behind it"; it was changed to "FAR LESS" / "أقل بكثير" and 172 was made again (the
  first render was cancelled); (3) `python3 scripts/post.py --preview` WRITES empty state/epNN.json files and state/last-run.md in the
  working copy: run `git checkout -- state/last-run.md && git clean -fq state/` before `git pull --rebase` (it refuses with "unstaged
  changes"), and never commit them; (4) `grep -r` over kit/ hangs for minutes (media and out/ are huge): grep named files, or use
  `timeout`; (5) a make job can sit for 14 minutes in the "ffmpeg and the libraries Skia needs" step (apt): cancel the run
  (`gh api -X POST repos/Falak-Labs/test/actions/runs/<id>/cancel`) and dispatch the slug again; (6) in a scheduled run the Agent tool
  (web-fetch) is refused ("Do not start agents"), and WebSearch returns only links: take facts from the ideas.md sections of the LINEUP
  entry (their strings are checker-verified); (7) a stat beat's TEXT["ar_sa"]["stat"] big word may be Arabic now, keep it to one or two
  words so it fits the card (about 386 px wide); (8) .git is 4.7 GB locally (GitHub asks for under 5 GB): every produce adds about 70 MB, and the two
  Arabic re-makes added about 25 MB more; moving the videos to Releases can not wait much longer; (9) run check_ar_voice on the FINAL
  Arabic voice after a trim: the trim re-voiced lines and one came back weak (31 %); a rewrite costs one voice run (about 4 minutes) and
  one Arabic-only produce, and it fits inside the 35 minutes another build is rendering.

## Dec 8 2026 (show run, 13:17 PT): Survival Mode 18 "You vs the Noise" (sm18) for Wed Dec 9; the eighth show episode made only of STYLE v4 builds
- TODAY Tue Dec 8 PT, TOMORROW Wed Dec 9 PT. Run 13:17-14:20 PT; hand-off done at 14:09 PT (main 8703d956 for the shorts, posts and
  texts; `show` branch replaced by handoff.py).
- Step 0. A Tools status run (48164417429, 13:22 PT; state commit 884ebe91) refreshed state/*.json: nothing new for the show. The
  only failed show targets are still the Arabic TikTok posts of sm03 and sm04 ("potential spam"): not requeued, Arabic has 0 Buffer
  requests. posts/sm11.yml to sm17.yml still hold all six targets (no state files for them). state/buffer-quota.json unchanged:
  English 2, Arabic 0 (seen Dec 1 21:39Z), resets about Dec 10 (06:33Z / 08:15Z); no Buffer request was spent. `yt_desk.py check`
  (read again at 14:09 PT): nothing overdue. The ledger shows the main chat uploaded sm17 on Dec 7 at 17:22 PT (Arabic) and 17:43 /
  17:48 PT (English full / short) (ids in the project doc). list_triggers (enabled): the main chat's afternoon round is set for
  00:45Z Dec 9 (16:45 PT today) and its evening round for 05:30Z (21:30 PT).
- Pick: faradaycage (165), polarized (153), hearingaid (145), spamfilter (162): four STYLE v4 builds, Miles in English and Mansour
  in Arabic, one calm voice through each cut. Idea: FOUR KINDS OF NOISE AND THE FOUR FILTERS THAT KEEP THEM OUT, "No waves. No glare.
  No whistle." (بدون موجات. بدون لمعة. بدون صفير.). Order = the kitchen, the lake, the ear, the inbox. Worlds THE KITCHEN / THE LAKE /
  THE EAR / THE INBOX (المطبخ / البحيرة / الأذن / الإيميل); bosses THE WAVES / THE GLARE / THE WHISTLE / THE JUNK (الموجات / اللمعة /
  الصفير / المزعجة); cold-open stamps TINY HOLES / SIDEWAYS LIGHT / WEDDING MIC / JUNK MAIL (ثقوب صغيرة / ضوء للجنب / مايك العرس /
  رسالة مزعجة); joke row `NOISE LEFT 0` (كم إزعاج بقي؟); line 8 "Four levels, and no noise left. Well, almost. Your uncle's good
  morning pictures still get through." (the spam build's own last joke, said again). The three "No ..." lines name the first three
  levels; the spam filter that keeps learning is the surprise of the final level. The ribbon carries a shield and the cold open's
  crossed-out icons are the existing signal, sun and headphones: NO NEW ICON was drawn (all three read clearly in the finished cold
  opens at 4 fps). Chips only from the builds' own scripts (120x, 2,000x, 1; 90°, 1, 2; 1898, 6 V, 1; 15, 4, 2; the Arabic L3 chip
  "128 سنة: أول جهاز" is the Arabic script's own "قبل مية وثمان وعشرين سنة"). Rule for "free": 165 posts today Tue Dec 8 18:30 PT, 162
  today 11:00 PT, 153 and 145 posted Dec 6 and Dec 5; all before the show goes public (Wed Dec 9 09:00 PT).
- Spec lessons (also in kit/show/README.md and the project doc): (1) THE CACHED FLASH PICTURES ARE DRAWN FROM THE SPEC'S shot / still
  WHEN `prep` RUNS. I set the shots after the first `fetch prep thumb`, then judged the old cache against the new numbers, saw
  "mismatches" of 2.5 to 4 s and chased a time-axis theory for a quarter of an hour. There is none: `ep.draw_world(c, t)` is the same
  picture as the build's own video at t (checked side by side on polarized, 1 s steps), and the builds' durations equal their
  episodes' (76.23, 77.4, 72.13, 74.97 s in English). After any change of a shot run `fetch prep thumb` again. (2) Chip labels were
  measured against the label font before the render (EN labels over about 18 characters shrank to about 21 px, "DEGREES: THE TEST
  TURN" became "THE TEST TURN"); every chip now sits at 25 px or more. (3) The four Arabic boss cards were zoomed 4x: "المزعجة"
  (a ج) clears "عدّ الكلمات" by a hair; kept. (4) Arabic stamps are words only.
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 756 characters / 147 words, AR 593 characters / 100 words. check_plain OK. Whisper
  small (sherpa-onnx, model already in /home/claude/tts/asr): EN word differences 3/147, all "one/two/three" heard as digits; AR weak
  lines none (2% to 9%, the usual dialect spellings). No retakes. Cost 1,349 voice characters (EN 756 + AR 593; closing lines reused),
  one voice run (commit 7e6dda41, 21:37Z). ElevenLabs balance read before the job: 380,575 of 613,234 used (62.06%); the period
  resets Dec 22.
- Shots (flash + thumbnail), each language with its own time where the builds differ: faradaycage 4.6 / still 5.1 (the microwave with
  its grid and the waves inside); polarized 3.0 / 3.5 with `flash_dim: 0.25` (the lens with the stones showing through); hearingaid EN
  3.1 / 3.6, AR 3.9 / 4.4 (the wedding stage: the sparking microphone and the speaker; the Arabic build is about 0.8 s later);
  spamfilter 2.5 / 3.0 (the inbox with its red NEW row).
- Cuts (QA): English full 5:09.2 (-14.0 LUFS, true peak -2.1 dBFS; 92.0 MB from the mux, 84.9 MB after the copy re-encode at crf 22;
  chapters 0:00 0:11 1:21 2:32 3:39 4:47), short 1:31.4 (-14.0, -2.1; 27.2 MB at crf 21); Arabic full 5:11.4 (-14.0, -2.1; 87.8 MB from
  the mux, 81.4 MB at crf 22; chapters 0:00 0:13 1:24 2:31 3:39 4:48), short 1:35.9 (-14.0, -2.3; 27.4 MB). Looked at: the four stills
  sheets before the long render, then frames pulled from the FINAL files: contact sheets every 4 s from both full cuts (two pages each),
  every 3 s from both shorts, both cold opens at 4 fps, the three boss flashes of both shorts at 5 fps, the four level-clear panels of
  each language (the frame 2 s into the beat, chips and labels cropped in), the last frame of all four cuts and both thumbnails: words
  readable, nothing cut off, the right boss on each level, Arabic right to left (the thumbnail's four stamps read from the right: ثقوب
  صغيرة first, under the microwave), the YouTube card on both shorts, the subscribe pill on the last frames. Things that look odd on a
  sheet and are not defects: a sampled frame that lands on a stamp's slide-in or a cross-fade, and a clear panel whose chips are
  still popping in. No blemish found. Render on 2 CPUs, the four cuts overlapping (13:50-14:05 PT): frames of the full cuts 462 s (EN)
  and 469 s (AR), shorts 305 s (EN) and 316 s (AR). "Broken pipe / Error muxing a packet" at the end of the video step is harmless.
- Fact check before the hand-off: every number and fact in the chips, the YouTube texts and the posts texts was found in the four
  builds' own scripts: "about 120 times longer ... about 2,000 times smaller" (faradaycage lines 12), "90 degrees" (polarized 12),
  "around 1990", "1898", "six-volt" (hearingaid; the Arabic script says "من حوالي ست وثلاثين سنة" and "قبل مية وثمان وعشرين سنة"),
  "fifteen most telling words" and "only four of about 1,750 junk mails got through" (spamfilter 7 and 12).
- Hand-off: media/sm18-en.mp4 + media/sm18-ar.mp4, posts/sm18.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at
  18:30Z = 10:30 PT, both converted back to PT), kit/show/youtube/sm18.yml (date 2026-12-09), on main with [skip ci] (no posting run, no
  Buffer request). handoff.py printed the four videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short
  12:15 on Wed Dec 9 (again "push negotiation failed; proceeding anyway", then pushed, with GitHub's size warning for the two full
  cuts). sheet.json answers 200 (5,731 bytes), and so do both full cuts, both thumbnails and both shorts, with the exact sizes
  (84,902,782 / 81,399,192 / 152,667 / 147,794 / 27,244,484 / 27,367,782 bytes: English full, Arabic full, English thumbnail, Arabic
  thumbnail, English short, Arabic short). The Arabic Instagram/TikTok text and the YouTube texts are in the narrator's easy dialect;
  the Arabic TikTok text has no "يوتيوب".
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10. sm18's TikTok +
  Instagram shorts stay on hold in posts/sm18.yml (its header says so), like sm11's to sm17's; a release now would only spend the last
  2 requests. The owner's call: upgrade Buffer's API, or post media/sm11-*.mp4 to media/sm18-*.mp4 by hand (captions in posts/), or wait
  for the reset. YouTube is not affected. The next show run (sm19, posts Thu Dec 10) should read state/buffer-quota.json first: after
  Dec 10 06:33Z the English allowance returns.
- Stock after sm18 (stock.py): the Mansour group lists 38 builds, 37 without hagiasophia. Free at the next run (Wed Dec 9, 13:17 PT),
  by the rule above (a build may join if it posts before the show goes public): taipei, petronas, chairlift, resurfacer, eastgate,
  bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all posted), offside (121), popcorn (123), blackbox
  (124), dubaifountain (134), fanswitch (139), highlighter (146), tapexray (148), freezerburn, plasmaball, soapbubble (154-156),
  studfinder (157), aerogel (159), rustspray, cottoncandy (160, 161), webcam, autofocus (163, 164) and greenwave, sonar, stiletto
  (166-168), rangehood, ups, tuningfork (169-171) which post Wed Dec 9: 34. NOT free: swampcooler, carbattery, doorcloser (172-174 post
  Thu Dec 10, the day sm19 posts). Ideas still stand: the wind (taipei, petronas, eastgate, bahrainwtc), crossings (harbourbridge,
  akashi, chairlift), the factory (sodacan, floatglass, towercrane + one); the newer free builds (highlighter, tapexray, freezerburn,
  plasmaball, soapbubble, studfinder, aerogel, rustspray, cottoncandy, webcam, autofocus) can make another idea once their scripts are
  read.
- Project doc claude/build-it-4-minute-show.md updated (status row 18, row 17's YouTube links from the ledger, the episode 18 format
  bullet, its shots, icons and voice cost, the stale-cache lesson, stock counts).

## Dec 8 2026 (evening run, 18:37 PT): 175 the fluorescent tube, 176 the shipping container, 177 the power line (STYLE v4, Saudi-dialect Arabic; post Thu Dec 10 PT afternoon)
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z;
  state/buffer-quota.json read first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 175-177 cannot go on Buffer
  (the same wall as 131-174); nothing was dispatched to Buffer (no status, no metrics, no requeue, no post run) and the post files
  went up with [skip ci]. How many builds went out today is not known (no Buffer reads).**
- TODAY Tue Dec 8 PT (`TZ=America/Los_Angeles date`; the run began 18:37 PT = 02:37Z Dec 9, so never take the date from the UTC clock),
  TOMORROW Wed Dec 9 PT is full (166-171), and 172-174 (the midday run) hold Thursday's first three slots, so 175-177 take THURSDAY
  Dec 10 PT's last three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 10 / 00:00Z / 02:30Z Dec 11), AR Instagram 09:00 / 12:00 / 15:00 PT
  (17:00Z / 20:00Z / 23:00Z Dec 10), AR TikTok 09:30 / 12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 10; 3 h after 174's 06:30 PT).
  Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push; every lane scanned across posts/*.yml: the
  nearest other post of the same language is 150 minutes (EN) / 180 minutes (AR) away. The owner message says why the builds are on
  Thursday and not Wednesday: Wednesday is full (166-171). YouTube verified: all three hold it with `studio: 1`; Arabic Instagram +
  TikTok held.
  NEXT FREE SLOTS: the midday run of Dec 9 (builds 178-180; 177's line 10 promises 178, a computer mouse) finds Thursday full too,
  so it takes FRIDAY Dec 11 PT's first three: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 11), AR Instagram 00:00 / 03:00 /
  06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 11), AR TikTok 00:30 / 03:30 / 06:30 PT; the evening run of Dec 9 (181-183) takes Friday's last
  three: EN 13:30 / 16:00 / 18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT, AR TikTok 09:30 / 12:30 / 15:30 PT. Verify them with
  `TZ=America/Los_Angeles date -d`.
  Correction of the notes above: the English allowance returns Dec 9 22:33 PT (Dec 10 06:33Z) and the Arabic one Dec 10 00:15 PT
  (08:15Z), so the first run that can read state/buffer-quota.json after the reset is the midday run of Dec 10 (11:23 PT), not a run
  of Dec 9: the midday and evening runs of Dec 9 still meet the wall.
- Step 0: no status or metrics dispatched (an account under 60 gets posts only: Nov 29 rule; English 2, Arabic 0); state/buffer-quota.json
  read before anything else; `python3 scripts/yt_desk.py check`: nothing overdue; nothing requeued (no Buffer reads);
  claude/build-it-performance.md got a dated Dec 9 entry (no reads, nothing new to compare; written early, while the builds rendered).
- LINEUP: 175-177 taken (pushed first, d5d213b4); this run appended 184 the photo finish camera, 185 the phone signal from space and 186
  the engine valve (each entry ends "added by the evening run of 2026-12-08"). Nine entries ahead after this run (178 the computer
  mouse, 179 the self-checkout, 180 the lunar lander (a dated peg: Apollo 17 landed Dec 11, 1972; a post made by Fri Dec 11 may say
  "this week in 1972", read its entry first), 181 the chess clock, 182 the steady camera, 183 the standard railway gauge, 184-186); the
  midday run of Dec 9 takes 178-180 and finds six ahead, the evening run takes 181-183 and finds three, so each must append at least three.
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`, committed 9b08f50b at 18:53 PT): EN 201 / 203 / 205 words (1,105 / 1,085 /
  1,070 characters), AR 138 / 136 / 140 words; check_plain OK for all three. Facts, all from the LINEUP lines and their care notes:
  175 the fluorescent tube (the glow inside is not white: the current makes mercury atoms give off light we cannot see, and a white
  powder on the glass turns it into white light; the glow would run away, so a ballast holds the current down like a tap turned almost
  closed; a starter warms both ends and sends a pulse to strike the glow; the mercury is why countries that joined the UN treaty agreed
  end dates; first sold in 1938, the last end date for long ones is 2027), 176 the shipping container (cargo was loaded by hand into the
  1950s, crews of twenty; one box lifted whole; the international standard fixed the width at eight feet and the height at eight and a half;
  a twist lock in each corner turns a quarter turn; a refitted tanker carried 58 boxes in 1956; one page says hand loading cost $5.86 a ton
  and boxes cut it to $0.16), 177 the power line (a bird on one wire is fine because both feet share a voltage and current needs a
  difference; a big bird that touches two wires, or a wire and a grounded part of the pole, joins two voltages; wires are spaced for an
  eagle and covered where there is no room; perch guards are the second choice; the gap is at least 60 inches across and 40 up).
  Line 10 chain: 174 -> a fluorescent tube; 175 -> a shipping container; 176 -> a power line; 177 -> a computer mouse (178, first
  entry of LINEUP.md ahead).
- Voices (ElevenLabs, one voice.yml run per kit, commits 03cbee13 / 2b2f6e5c / ae17f62c at 18:57-18:58 PT): EN 68.40 / 72.40 / 69.10 s, AR 75.88 /
  75.16 / 67.92 s. check_hook passed for all three; check_ar_voice reported only digit-writing artefacts on the stat lines (no re-voice).
  English Whisper small (run on the three narrations, about 2.5 min each while the sweeps ran): only number formats differed
  ("nineteen thirty eight" -> 1938, "five dollars and eighty six cents" -> 5 86, "sixty" -> 60), no wrong word.
- Scenes (kit/episodes/fluorescent.py, container.py, powerline.py and the shared helpers kit/episodes/b6util.py: e_soft, kf, container_icon,
  pylon_icon, mouse_icon, eye_icon, flame_icon; committed with episodes.yml in 447de6f6): 175 sets tube, ballast, strike, mercury, stat
  (1938 -> 2027 timeline), tag; 176 sets dock, sizes, stack, ship, stat, tag; 177 sets wire, two, pole, perch, mouse, stat, tag (a bird
  with calm / worry / happy faces, an eagle with a wing of four capsule feathers, a cape for the tag shot). Checks: v2_check stills in
  both languages (anchors: all found), sweeps (EN 143 / 152 / 145 frames, AR 158 / 157 / 143, no errors, slowest frame 0.84 s), save/
  restore balanced, covers inside the grid crop. Durations from the sweeps: 175 EN 71.50 s / AR 78.98 s, 176 EN 75.50 s / AR 78.26 s,
  177 EN 72.20 s / AR 71.02 s (gates EN 61.0-78.5, AR 60.5-80.0).
- Produce: ONE dispatch for all three (`gh api -X POST repos/Falak-Labs/test/actions/workflows/produce.yml/dispatches -f ref=main -f
  "inputs[only]=ep175-fluorescent,ep176-container,ep177-powerline" -f "inputs[langs]=en,ar"`, run 48226410654 on 447de6f6 at 20:10 PT = 04:10Z):
  one plan job (2.7 min), three make jobs side by side (04:13Z to about 04:33Z, the checkout, the packages and the models took the first 7 minutes), one
  collect job; the produce commit dc999226 landed at 04:36:34Z (20:36 PT), 26 minutes after the dispatch. All six reports `ok`, `issues: []`, `cover:
  true`, 1080x1920 at 30 fps, -14.0 LUFS, peaks -1.9 to -2.1 dB. Videos EN / AR seconds (MB): fluorescent 71.50 / 78.97 (11.7 / 12.1), container 75.50 /
  78.27 (12.1 / 12.1), powerline 72.20 / 71.03 (12.0 / 11.3); gates EN 61.0-78.5, AR 60.5-80.0. Whisper on the final English mixes: 6/203, 22/206 and 2/205
  differences (numbers heard as digits: 1938, 1950s, 8.5, 1956, 58, $5.86, 60 and 40; "twistlock" as "twist lock", "handloading" as "hand loading": no
  voice faults).
- Viewed: the six QA sheets (the right picture under every beat in both languages), the six covers (fluorescent's title is on two lines in both
  languages; all titles inside the grid crop), and the stat beats cut from the final mp4s with ffmpeg: fluorescent EN ("1938" then "2027" with the
  timeline) and AR (the same cards mirrored), container EN ("$5.86" then "16¢" beside a tall bar and a small box) and AR (the second card is on screen
  only about 1.4 s, but it is there), powerline EN ("60" then "40" beside the arrows) and AR (mirrored). The fix4 chip of fluorescent EN is absent in
  the QA frame at 43.4 s only because that frame falls between two chips ("COUNTRIES JOINED A TREATY" -> "THEY AGREED END DATES", checked at nine times).
- Pages: the "pages build and deployment" run 48229762341 on dc999226 (the produce commit itself) ended in success at 04:43:18Z (20:43 PT; it began at
  04:36:35Z, 6.7 minutes), because no other project pushed in that window; the posts went up after it.
- Posts: posts/ep175-fluorescent.yml, ep176-container.yml, ep177-powerline.yml (date 2026-12-10, `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]`, `studio: 1`, per-language at:, the Arabic text in the white dialect, plain hashtags; "next:" lines 175 "a shipping container 📦" /
  "حاوية الشحن 📦", 176 "a power line ⚡" / "خط كهرباء ⚡", 177 "a computer mouse 🖱️" / "ماوس الكمبيوتر 🖱️") went up with [skip ci] (one commit with this entry): EN 13:30 /
  16:00 / 18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT, AR TikTok 09:30 / 12:30 / 15:30 PT, all Thu Dec 10, each converted back with
  `TZ=America/Los_Angeles date -d`. `python3 scripts/post.py --preview` prints 0 PROBLEM lines (176 and 177 English say "waits (10 posts already
  queued on this channel)", like 173 and 174). No posting run, no state/ep175-177.json.
- Repo size: GitHub's API says the repository is about 14.6 GB (15,275,225 KB at 20:13 PT); media/ grows by about 72 MB with these three builds. Nothing can
  be retired while the English Instagram + TikTok of 131-177 sit behind the Buffer wall: moving the videos to Releases is overdue.
- Lessons for the next run: (1) one dispatch with comma-separated slugs (`inputs[only]=a,b,c`) runs the three make jobs side by side and writes ONE produce
  commit, so it costs one Pages run instead of three cancelling each other; (2) the other projects (Darija lesson voice, Yallah Say production, the
  Higgsfield runner) pushed every 1-4 minutes from 03:34Z to 04:17Z and 20 Pages runs in a row were cancelled (the first success after that stretch was
  04:22:42Z); the scene push at 04:10Z was made after ten minutes of waiting for a quiet Pages window that did not come (nothing of ours was waiting for
  those runs, and my push cancelled a Darija run that the next Darija push would have cancelled anyway; the rule "do not push while a Pages run is in
  progress" is what matters for the pushes AFTER the produce commit, and from the produce commit on I pushed nothing until the run on it succeeded); (3) a Pages run on a quiet branch takes 6-7 minutes, so the posts went up 7 minutes after the produce commit when nobody else pushed;
  (4) the proxy refuses the artifact download (productionresultssa7.blob.core.windows.net), so the reports are only readable after the collect commit; do
  not retry it; (5) `git status` after `scripts/post.py --preview` showed no state/ changes this time, but run `git status --short` before every pull
  anyway; (6) the performance doc comes back inline from project_read with no local_file: its text is in the session transcript, so take the last
  project_read result from the JSONL (`message.content[].content` text, JSON with a `content` field), insert the entry before the "## Arabic voice A/B
  test log" header, copy the file INTO the working directory (project_write's local_path must be inside it) and write it; do not read it back afterwards
  (the full text costs about 25,000 tokens); the handoff doc comes back as a local_file, so `cat` it into a new file, insert the entry under the "##
  Daily production log" header, write it and `cmp` the read-back; (7) Whisper small was already in /home/claude/tts/asr/sherpa-onnx-whisper-small this
  time, and the English check takes about 2.5 minutes per kit while sweeps run on the two cores; (8) three `tools/check_all.sh` chains at once finished in
  about 10 minutes on 2 cores (BIK_SLOTS=3); (9) scene details: an eagle's wing as a fan of four capsule feathers reads as a wing (a rounded paddle or a
  cone looked like a witch hat), a cape must be drawn after the body or it is hidden, and an Arabic label that fits in English can clip at the panel edge
  (container's year label: x 800 and size 62 instead of 76 in Arabic).

## Dec 8 2026 (evening run, second firing, ~20:48 PT): 178 the computer mouse, 179 the self-checkout, 180 the lunar lander (STYLE v4, Saudi-dialect Arabic; post Fri Dec 11 PT morning)
- Why a second entry for the same evening: the stored prompt fired again at about 20:48 PT (04:48Z Dec 9), two hours after the 18:37 PT firing that made
  175-177 (entry above). It read the lineup from the repository, found 178-180 untaken at its head and took them; nothing of the first firing was touched.
  Commit trailers: the stored prompt names Opus 5.5 and an older session link, which look stale for this session, so every commit of this firing ends with
  the two lines the harness gave for it ("Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" and the "Claude-Session:" link of this session).
- **BUFFER WALL, said first in the owner message: English has 2 requests and Arabic 0 until Dec 10 (06:32:59Z / 08:15:09Z; state/buffer-quota.json read
  first, unchanged since Dec 1 21:39Z). The English Instagram + TikTok of 178-180 cannot go on Buffer (the same wall as 131-177); nothing was dispatched to
  Buffer (no status, no metrics, no requeue, no post run) and the post files went up with [skip ci]. How many builds went out today is not known (no
  Buffer reads). The wall holds through Dec 9; the first run that can read the allowance after the reset is the midday run of Dec 10 (11:23 PT).**
- TODAY Tue Dec 8 PT (`TZ=America/Los_Angeles date`; the run began 20:48 PT = 04:48Z Dec 9, so never take the date from the UTC clock). Wednesday Dec 9 PT
  is full (166-171) and Thursday Dec 10 PT is full (172-174 first three, 175-177 last three), so 178-180 take FRIDAY Dec 11 PT's first three: EN 06:00 /
  08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 11), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 11; the Riyadh clock is 11:00 /
  14:00 / 17:00), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z Dec 11). Every at: turned back into PT with `TZ=America/Los_Angeles date -d`
  before the push; every lane scanned across posts/*.yml: no other post of the same language within 150 minutes (EN) / 180 minutes (AR) of any of them.
  NEXT FREE SLOTS: the next run (the midday run of Dec 9, builds 181-183; 180's line 10 promises 181, a chess clock) takes FRIDAY Dec 11 PT's last three: EN
  13:30 / 16:00 / 18:30 PT (21:30Z Dec 11 / 00:00Z / 02:30Z Dec 12), AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 11), AR TikTok 09:30 /
  12:30 / 15:30 PT (17:30Z / 20:30Z / 23:30Z Dec 11); the run after that (the evening run of Dec 9, 184-186) takes SATURDAY Dec 12 PT's first three (EN 06:00 /
  08:30 / 11:00 PT, AR Instagram 00:00 / 03:00 / 06:00 PT, AR TikTok 00:30 / 03:30 / 06:30 PT) unless a show episode sits there: scan posts/*.yml first and
  verify every time with `TZ=America/Los_Angeles date -d`.
- Step 0: no status or metrics dispatched (an account under 60 gets posts only: Nov 29 rule; English 2, Arabic 0); state/buffer-quota.json read before
  anything else; `python3 scripts/yt_desk.py check`: nothing overdue; nothing requeued (no Buffer reads); claude/build-it-performance.md already had its Dec 9
  entry from the first firing (no reads, nothing new to compare), so this firing added nothing there.
- LINEUP: 178-180 taken (pushed first, ea492dcf); this run appended 187 the shop security gate, 188 adaptive cruise control and 189 the dolly zoom (each entry
  ends "added by the evening run of 2026-12-08"). Nine entries ahead after this run: 181 the chess clock, 182 the steady camera, 183 the standard railway gauge,
  184 the photo finish camera, 185 the phone signal from space, 186 the engine valve, 187-189. The next run takes 181-183 and finds six ahead, so it must
  append at least three.
- Scripts (`kit/series/<kit>_lines.txt` and `_ar_sa.txt`): EN 205 / 205 / 202 words (1,088 / 1,095 / 1,050 characters), AR 134 / 147 / 134 words; check_plain OK for all
  three. Facts, all from the LINEUP lines and their care notes: 178 the computer mouse (the computer cannot see the hand; the mouse turns the slide into two
  numbers, left-right and forward-back; the old ball pushes two rollers, each roller turns a slotted wheel that breaks a beam of light and the order of two
  beams gives the way; the rollers pick up dirt and lint and the pointer stutters; a tiny camera and a chip that works out how far each picture slid replace the
  ball; early ones needed a printed pad and their small light fails on polished stone and on glossy or clear surfaces, so some mice use a laser, "better on glossy
  surfaces"; a thousand pictures or more a second; no "first mouse", no person, company or place, no cleaning advice, no "works on glass", no DPI or polling
  rate), 179 the self-checkout (the machine weighs the bagging area and each scanned item has an expected weight; loose fruit has no barcode so you pick the kind and
  the scale weighs it; "a patent says weight measurement errors do occur", so a match only has to be close and the machine stops when the weights differ by more than
  a set amount (no number); "one article says light things, like bread or a thin fruit bag, can confuse the scale"; then a person comes to check; first machines
  reached shoppers in July 1986 and there were 191,000 by 2013; no brand, store, maker or person, no theft numbers, no flagged-shopper angle, never a shopper who
  did something wrong), 180 the lunar lander (almost no air, so no parachute; the engine fires all the way down; one fixed push fails, too weak crashes and too strong
  climbs away, so a throttle like a gas pedal; the computer gets swamped and "a programmer remembers an alarm on Apollo eleven" (never "NASA says"), so it restarted
  only the important jobs like steering the engine; the engine must shut off the moment the feet touch, so long probes under the feet light a lamp and the legs crumple a
  little; the crew could hover up to two minutes; "the last Apollo landing was in December nineteen seventy-two" (never "seventh landing" or "last people on the
  Moon"; no time zone, no probe count, no flag, no "space race"; cartoon landers, no faces). Line 10 chain: 177 -> a computer mouse; 178 -> a self-checkout; 179 -> a
  lunar lander; 180 -> a chess clock (181, first entry of LINEUP.md ahead).
- Voices (ElevenLabs, one voice.yml run per kit, commits 424f7c20 / 9a489cf0 / 658d9e29 at 21:10-21:11 PT): narration EN 71.84 / 68.70 / 67.18 s, AR 71.09 / 69.80 /
  72.84 s. check_hook passed for all three; check_ar_voice reported only digit-writing artefacts on the stat lines (no re-voice). English Whisper small on the three
  narrations (about 2.5 min each while the sweeps ran): 4/206, 10/209 and 4/203 differences, all number formats ("one thousand" -> 1,000, "nineteen eighty-six" ->
  1986, "twenty thirteen" -> 2013, "one hundred ninety-one thousand" -> 191,000, "eleven" -> 11, "nineteen seventy-two" -> 1972) or "we are" -> "we're": no wrong word.
- Scenes (kit/episodes/mouse.py, selfcheckout.py, moonlander.py and the shared helpers kit/episodes/b7util.py: hand_top, cursor_arrow, monitor_icon, ball_icon,
  roller_icon, slot_wheel, lens_cam, surface_dots, glossy_slab, eyes_look, desk_top, mouse_body, scope_traces, bag_paper, apple_icon, bread_icon, bag_thin, kiosk_icon,
  barcode_icon, pack_item, scale_pan, staff_icon, newspaper_icon, chess_clock_icon, moon_ground, lander_icon; committed with episodes.yml and LINEUP.md in 343ff3c6 after the
  rebase): 178 sets desk, ball, dirt, shine, selfcheckout (teaser), stat, tag; 179 sets front, fruit, gauge, bread, teaser, stat, tag; 180 sets moon, thrust, brain, touch,
  teaser (a chess clock with two pawns), stat (a hover timer ring and a calendar "DEC / 1972"), tag (the lander lifted on its probes beside a parking sign). Checks:
  v2_check stills in both languages (anchors: all found), sweeps (EN 150 / 144 / 141 frames, AR 149 / 146 / 152, no errors, slowest frame 0.68 s), save/restore balanced
  (EN 300 / 288 / 282, AR 297 / 292 / 304), covers inside the grid crop. Durations from the checks: 178 EN 74.94 s / AR 74.19 s, 179 EN 71.80 s / AR 72.90 s, 180 EN 70.28 s /
  AR 75.94 s (gates EN 61.0-78.5, AR 60.5-80.0).
- Produce: ONE dispatch for all three (`gh api -X POST repos/Falak-Labs/test/actions/workflows/produce.yml/dispatches -f ref=main -f
  "inputs[only]=ep178-mouse,ep179-selfcheckout,ep180-moonlander" -f "inputs[langs]=en,ar"`, run 48240731232 on 343ff3c6 at 22:03 PT = 06:03:45Z): one plan
  job, three make jobs side by side (the mouse job was done by 06:21Z, the self-checkout by 06:25Z, the lunar lander by 06:28Z), one collect job; the produce
  commit 271a5da2 landed at 06:31:22Z (22:31 PT), 27.6 minutes after the dispatch. All six reports `ok`, `issues: []`, `cover: true`, 1080x1920 at 30 fps,
  -14.0 LUFS, peaks -2.0 to -2.2 dB. Videos EN / AR seconds (MB): mouse 74.93 / 74.20 (11.2 / 10.5), self-checkout 71.80 / 72.90 (10.4 / 10.1), lunar lander
  70.27 / 75.93 (10.7 / 10.8); gates EN 61.0-78.5, AR 60.5-80.0. Whisper small on the final English mixes (the report's `mix_word_errors`): 3/206, 12/209 and
  7/203 differences: mouse "we're" for "we are" and "1,000" for "one thousand"; self-checkout "July 1986", "2013", "191,000" as digits and "self check out" for
  "self-checkout"; lunar lander "Two weak" for "too weak", "chest clock" for "chess clock" and "moonlander" for "moon lander" (homophones and a compound spelling
  heard through the music; the Whisper run on the bare narrations heard "Too weak", "chess clock" and "moon lander" correctly, so the voice files are fine).
- Viewed: the six QA sheets (the right picture under every beat in both languages; the Arabic self-checkout chip at 23.2 s is a chip mid-pop, checked at four times:
  it reads "والميزان يوزنها" from 23.7 s), the six covers (the titles of the mouse and the lander are on two lines, "SELF-CHECKOUT" on one; all inside the grid crop), and
  the stat beats cut from the final mp4s with ffmpeg at four times each: mouse EN ("1,000+ PICTURES" then "1 SECOND" beside the mouse) and AR (mirrored, "1,000+ صورة" /
  "1 ثانية"), self-checkout EN ("1986 REACHED SHOPPERS" with the July calendar, then "191,000 MACHINES BY 2013" beside the little kiosks) and AR (mirrored), lunar lander
  EN ("2 MIN MAX HOVER TIME" with the timer ring, then "DEC 1972 LAST APOLLO LANDING" with the calendar) and AR ("دقيقتين" / "1972 آخر هبوط لأبولو"). Every second card is
  on screen long enough to read.
- Pages: the "pages build and deployment" run 48244426066 on 271a5da2 (the produce commit itself) ran 06:31:33Z to 06:40:18Z (8.7 minutes) and ended in success because
  no other project pushed in that window; the posts went up after it (the previous Pages run, on the hourly runner's 02e3cf1d at 06:08Z, had also succeeded).
- Posts: posts/ep178-mouse.yml, ep179-selfcheckout.yml, ep180-moonlander.yml (date 2026-12-11, `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`, `studio: 1`,
  per-language at:, the Arabic text in the white dialect, plain hashtags; "next:" lines 178 "a self-checkout 🛒" / "الكاشير الذاتي 🛒", 179 "a lunar lander 🚀" / "مركبة هبوط على
  القمر 🚀", 180 "a chess clock ♟️" / "ساعة الشطرنج ♟️"; 180's header comment says to change "this week in 1972" to "in December 1972" if it is posted after Sun Dec 13) went up
  with [skip ci] (one commit with this entry): EN 06:00 / 08:30 / 11:00 PT, AR Instagram 00:00 / 03:00 / 06:00 PT, AR TikTok 00:30 / 03:30 / 06:30 PT, all Fri Dec 11,
  each converted back with `TZ=America/Los_Angeles date -d`, and every lane re-scanned across posts/*.yml with a script (nearest other post of the same language and
  channel: 150 minutes EN, 180 minutes AR; the nearest earlier ones are Thursday's 18:30 PT EN and 15:00 / 15:30 PT AR). `python3 scripts/post.py --preview` prints 0
  PROBLEM lines (all three English Instagram + TikTok say "waits (10 posts already queued on this channel)", every YouTube and Arabic line "on hold"). No posting run, no
  state/ep178-180.json.
- Repo size: GitHub's API says the repository is about 14.8 GB (15,482,519 KB at 22:41 PT, 207 MB more than the 15,275,225 KB measured at 20:13 PT); media/ grows by
  about 64 MB with these three. Nothing can be retired while the English Instagram + TikTok of 131-180 sit behind the Buffer wall: moving the videos to Releases is overdue.
- Stray files: two logs, /sweep_sc_en.log and /sweep_sc_ar.log, sit at the filesystem root of the cloud container (the second background chain of the self-checkout
  sweeps ran with `$SP` unset because the variable was assigned inside another background subshell, so the redirect went to /). They are harmless and not in the repository;
  the Claude Code safety check refused `rm -f` on them, and I did not work around it. They disappear with the container.
- Lessons for the next run: (1) one dispatch with comma-separated slugs (`inputs[only]=a,b,c`) is still the way: three make jobs in parallel, ONE produce commit, ONE Pages
  run on it (27.6 minutes from dispatch to the commit this time, 8.7 minutes for Pages); (2) the report.json already carries Whisper on the final mix (`mix_word_errors`,
  `mix_lines_off`), so there is no need to run a second Whisper on the downloaded mp4s: read the "off" lines, and if a word is off, compare it with the narration-only run
  (enwhisper) before calling it a voice fault; (3) assign `SP=...` at the top of EVERY Bash call (or use the absolute path) and never inside a `( ... &)` group, otherwise a
  redirect to `$SP/...` lands in `/`; (4) `kit/episodes/b7util.py` holds the helpers of 178-180 (including `chess_clock_icon(c,x,y,s,a,press,t)`, already drawn for 180's teaser, so
  181 the chess clock can reuse it, and `lander_icon`, `moon_ground`, `scale_pan`, `kiosk_icon`); (5) scene details that cost a fix: a parachute drawn above the lander is cut
  by the panel top unless the lander is lowered and the canopy shortened (lander at ly 962, canopy scaled 0.58); a side view of a gas pedal reads as a pipe, so draw the front of
  a ribbed pad on a plate; dark labels over an empty dark slot clip, so keep rows at least 62% filled and put the label left-aligned on the coloured bar; rings under the
  footpads read as wheels, so use gold touch ticks; a label on the grey ground cannot be read, so put it above the arrow; an Arabic label that fits in English can need a
  smaller size at the panel edge; (6) the chip of a beat pops in over about 0.4 s, so a QA frame taken at the beat start can show it tiny: check a second time before calling it
  missing; (7) the proxy still refuses the artifact download, so the reports are readable only after the collect commit, about 28 minutes after the dispatch.

## Dec 9 2026 (show run, 13:23 PT): Survival Mode 19 "You vs the Dark" (sm19) for Thu Dec 10; the ninth show episode made only of STYLE v4 builds
- TODAY Wed Dec 9 PT, TOMORROW Thu Dec 10 PT. The run started 6 minutes late (13:23 PT); hand-off done at about 14:20 PT (main ae3ff602 for the
  shorts, posts and texts; `show` branch replaced by handoff.py).
- Step 0. A Tools status run (completed 21:30Z, state commit cb5fa326) refreshed state/*.json: nothing new for the show. No state files exist for
  sm11 to sm18 (their TikTok and Instagram targets were never queued: on hold, as known); the older rows (sm06, sm07) show "scheduled (not re-read)"
  from Dec 1 and 2, no failed show target, so nothing was requeued. `yt_desk.py check`: "nothing overdue". The ledger shows the main chat
  uploaded sm18 on Dec 8: English full 17:13 PT, English short 17:21 PT, Arabic full 17:52 PT, Arabic short 18:02 PT (ids in the project doc).
  list_triggers (enabled, read at 14:19 PT): the main chat's afternoon round is set for 00:45Z Dec 10 (16:45 PT today), its evening round for
  05:30Z (21:30 PT), and this show task for 21:17Z Dec 10 (13:17 PT tomorrow).
- Pick: plasmaball (155), tapexray (148), highlighter (146), dubaifountain (134): four STYLE v4 builds with their media in media/, Miles in English
  and Mansour in Arabic, one calm voice through each cut. Idea: FOUR KINDS OF DARK AND WHAT LIGHTS THEM, "No lamp. No fire. No sun." (بدون لمبة. بدون نار.
  بدون شمس.). Order = the glass ball, the vacuum, the page, the lake. Worlds THE GLASS BALL / THE VACUUM / THE PAGE / THE LAKE (كرة الزجاج / الفراغ /
  الصفحة / البحيرة); bosses THE BLOB / THE PEEL / THE PALE INK / THE NIGHT (البقعة الحمرا / التقشير / الحبر الباهت / الليل); cold-open stamps THREADS OF
  LIGHT / X-RAY TAPE / BLACK LIGHT / DANCING WATER (خيوط ضوء / شريط أشعة / ضوء أسود / موية ترقص); joke row `TOES STUBBED 0` (كم مرة خبطت رجلك؟); line 8
  "Four levels, and nobody stubbed a toe. Not even the dancing fountain." The ribbon carries the bulb and the crossed-out icons are the existing bulb,
  flame and sun: NO NEW ICON was drawn. Chips only from the builds' own scripts (35,000, 2 gases, 1 hand; 1930, 1 finger, 1 vacuum chamber; 1963, 1 dye,
  0 shadow; 275 m, 80,000+, 30+). Rule for "free": 155 posted Dec 7, 148 Dec 6, 146 Dec 5, 134 Dec 3, all before the show goes public (Thu Dec 10
  09:00 PT). Builds 172 on post on Dec 10 or later and were left out; the retired builds 121, 123 and 124 have no media in the shallow clone and were
  not used.
- Spec lessons: (1) check_plain failed once: Arabic line 7 had a 17-word sentence (max 14); both languages' line 7 now has two sentences. (2) The tape
  level needs its own shot per language: the spark sits at 3.0 s in English and 3.5 s in Arabic (the default 3.0 s showed the Arabic spark only at the end
  of the window); `prep thumb` was run again after the change and the contact sheet showed the spark in both windows. (3) The highlighter's page is pale,
  so `flash_dim: 0.25`. (4) The four Arabic boss cards were zoomed 3x to 4x: all four clear their sub lines.
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 757 characters / 149 words, AR 642 characters / 109 words. Whisper small (model unpacked in
  /home/claude/tts/asr): EN word differences 4/152, all "one/two/three/thirty" heard as digits; AR weak lines none (1% to 11%, the usual dialect
  spellings). No retakes. Cost 1,399 voice characters, one voice run (48412428762, commit 2b14f2c4, 21:49Z). ElevenLabs: 406,715 of 613,234 used (66.3%)
  at 13:44 PT before the job, 413,018 (67.35%) at 14:17 PT after it; the period resets Dec 22 at 11:15 PT. The account used about 32,000 characters in
  the 24 hours to Dec 9 14:17 PT (the show needs about 1,400 a day; the rest is other chats): at that pace the 200,216 left run out about Dec 15.
- Cuts (QA): English full 4:59.8 (-14.0 LUFS, true peak -2.1 dBFS; 92.4 MB from the mux, 84.8 MB after the copy re-encode at crf 22; chapters 0:00 0:11 1:21
  2:29 3:33 4:39), short 1:31.5 (-14.0, -2.1; 30.7 MB, 30.5 MB at crf 21); Arabic full 5:09.1 (-14.0, -2.2; 91.3 MB, 83.2 MB at crf 22; chapters 0:00
  0:13 1:24 2:32 3:36 4:46), short 1:35.4 (-14.0, -2.4; 29.5 MB, 29.1 MB). Looked at: the four stills sheets before the long render (plus the chip rows
  and the Arabic boss cards zoomed), then frames pulled from the FINAL files: contact sheets every 4 s from both full cuts (two pages each), every 3 s
  from both shorts, both cold opens at 4 fps, the outros of both shorts at 5 fps, the four level-clear panels of each language (1.9 s into the beat), the
  last frame of all four cuts and both thumbnails: words readable, nothing cut off (the "DANCING WATER" stamp spans the width only while it slams in and
  settles with margins), the right boss on each level, Arabic right to left, the YouTube card on both shorts, the subscribe pill on the last frames. A
  sampled frame on a cross-fade (the highlighter caption just before its clear panel) is not a defect. No blemish found. Render on 2 CPUs, the four cuts
  overlapping (13:52-14:13 PT): frames of the full cuts 447 s (EN) and 498 s (AR), shorts 212 s (EN) and 188 s (AR). "Broken pipe / Error muxing a
  packet" at the end of the video step is harmless.
- Fact check before the hand-off: every number and fact in the chips, the YouTube texts and the posts texts was found in the four builds' own scripts:
  "about thirty-five thousand times every second", "a little argon makes the threads ... xenon adds flowers", "mostly salt water", "the easy way out"
  (plasmaball 5, 7, 12), "a billionth of a second", "1930", "an X-ray picture of a finger", "a vacuum, a chamber with the air pumped out" (tapexray 7, 9, 12),
  "a dye ... yellow", "black light", "1963" (highlighter 5, 7, 12), "thirty-floor tower", "275 meters", "more than eighty thousand liters", "thousands
  of lights" (dubaifountain 1, 9, 12); the Arabic lines say the same ("خمسة وثلاثين ألف مرة", "جزء من مليار", "ثلاثين دور", "ميتين وخمسة وسبعين", "ثمانين ألف لتر").
- Hand-off: media/sm19-en.mp4 + media/sm19-ar.mp4, posts/sm19.yml with ALL six targets on hold (English at 20:15Z = 12:15 PT, Arabic at 18:30Z = 10:30 PT, both
  converted back to PT), kit/show/youtube/sm19.yml (date 2026-12-10), on main with [skip ci] (no posting run, no Buffer request). handoff.py printed the four
  videos: Arabic full 09:00 PT, English full 10:00, Arabic short 10:30, English short 12:15 on Thu Dec 10 ("push negotiation failed; proceeding anyway", then
  pushed, with GitHub's size warning for the two full cuts). sheet.json answers 200 (6,262 bytes), and so do both full cuts, both thumbnails (the sheet names
  them sm19-en-thumb.jpg / sm19-ar-thumb.jpg) and both shorts on main, with the exact sizes (84,802,952 / 83,233,033 / 155,191 / 156,391 / 30,471,200 /
  29,148,787 bytes: English full, Arabic full, English thumbnail, Arabic thumbnail, English short, Arabic short).
- **BUFFER, for the main chat and the owner.** Unchanged since sm11: English 2 requests, Arabic 0 until about Dec 10 (06:33Z / 08:15Z). sm19's TikTok and
  Instagram shorts stay on hold in posts/sm19.yml (its header says so), like sm11's to sm18's. The owner's call: upgrade Buffer's API, or post
  media/sm11-*.mp4 to media/sm19-*.mp4 by hand (captions in posts/), or wait for the reset. YouTube is not affected. The next show run (sm20, posts Fri Dec 11)
  should read state/buffer-quota.json first.
- Stock after sm19 (stock.py): the Mansour group lists 43 builds, 42 without hagiasophia. Free at the next run (Thu Dec 10, 13:17 PT), by the rule above (a
  build may join if it posts before the show goes public, Fri Dec 11 09:00 PT): taipei, petronas, chairlift, resurfacer, eastgate, bahrainwtc,
  harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass (all posted), offside (121), popcorn (123), blackbox (124), fanswitch (139),
  freezerburn (154), soapbubble (156), studfinder (157), aerogel (159), rustspray, cottoncandy (160, 161), webcam, autofocus (163, 164), greenwave, sonar,
  stiletto, rangehood, ups, tuningfork (166 to 171) and swampcooler, carbattery, doorcloser, fluorescent, container, powerline (172 to 177, which post on
  Thu Dec 10). Builds 178 to 180 post on Fri Dec 11 and 181 to 183 have no post date yet: they wait. Themes the leftovers allow: a home set (fanswitch,
  rangehood, freezerburn, rustspray), a "weird everyday objects" set (stiletto, cottoncandy, soapbubble, aerogel), a noise/signal set (sonar, tuningfork, webcam,
  autofocus), a power set (ups, carbattery, powerline).

## Dec 9 2026 (midday run, 11:23 PT): 181 the chess clock, 182 the steady camera, 183 the standard railway gauge (STYLE v4, Saudi-dialect Arabic; post Fri Dec 11 PT afternoon)

- DATES: TODAY = Wed Dec 9 PT (the run began 11:23 PT = 19:23Z). Wednesday Dec 9 PT (166-171) and Thursday Dec 10 PT (172-177) are full and Friday Dec 11 PT's first
  three hold 178-180 (the evening run's second firing of Dec 8), so 181-183 take Friday's LAST three: EN 13:30 / 16:00 / 18:30 PT (21:30Z Dec 11 / 00:00Z / 02:30Z Dec 12),
  AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 11), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z Dec 11 / 02:30Z Dec 12: 6 h after 180's 06:30 PT,
  2 h after the show's Arabic TikTok at 10:30 PT, then 3 h apart). The runs since Dec 4 put the evening builds' Arabic TikTok at 09:30 / 12:30 / 15:30 PT (30 min after Instagram),
  which sits only 1 h before the show's 10:30 PT TikTok; the stored prompt says at least 2 h from it, so this run went back to 12:30 / 15:30 / 18:30 (every lane is on hold today
  anyway, so nothing is lost if the next run keeps either). Every at: turned back into PT with `TZ=America/Los_Angeles date -d` before the push, and every lane scanned across
  posts/*.yml with a script (nearest other post of the same language and channel: EN 150 min, AR 180 min; the nearest earlier ones are 180's Fri 11:00 PT EN and 06:00 / 06:30 PT AR).
  **NEXT FREE SLOTS (the evening run of Dec 9, builds 184-186; 183's line 10 promises 184, the photo finish camera): SATURDAY Dec 12 PT is empty (scanned), so its first three:
  EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z Dec 12), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z Dec 12), AR TikTok 00:30 / 03:30 / 06:30 PT
  (08:30Z / 11:30Z / 14:30Z Dec 12; 6 h after 183's 18:30 PT Fri); the run after takes Saturday's last three (EN 13:30 / 16:00 / 18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT,
  AR TikTok 12:30 / 15:30 / 18:30 PT). Scan posts/*.yml first (a show episode may sit there) and verify every time with `TZ=America/Los_Angeles date -d`.**
- Step 0: state/buffer-quota.json read first (English left 2, resets Dec 10 06:32:59Z; Arabic left 0, resets Dec 10 08:15:09Z; seen Dec 1), so no tools.yml status, metrics, requeue or
  post run was dispatched (Nov 29 rule); today's posts are therefore unknown and the owner is told first. `python3 scripts/yt_desk.py check`: "YouTube desk: nothing overdue."
  The first run that can read Buffer after the reset is the midday run of Dec 10 (11:23 PT). The English Instagram + TikTok of 181-183 cannot go on Buffer yet (preview says
  "waits (10 posts already queued on this channel)"); every YouTube target is held (desk.yml verified: true, `studio: 1`) and the Arabic Instagram + TikTok are held (allowance 0).
- LINEUP (kit/series/LINEUP.md, commit c3b20fcb): 181-183 marked taken and 190-192 appended (190 the center pivot, 191 the concrete mixer truck, 192 the popcorn bag), so nine
  entries stand ahead (184-192); the evening run takes 184-186 and finds six ahead, so it must append at least three. Line 10 chain: 180 -> a chess clock; 181 -> a steady
  camera; 182 -> a railway; 183 -> a photo finish camera (184, first entry ahead).
- Scripts (committed 30bbe6bd at 11:45 PT; check_plain and check_hook pass): EN 207 / 208 / 211 words, AR 140 / 138 / 139 words. Web-checked facts: 181 the first double-sided
  clock at a tournament in 1883 (no maker's name), sandglasses before it, "this year's world title match": two hours for the first forty moves, then thirty more minutes plus thirty
  seconds a move (FIDE's page; no player names, no date in the video); 182 a gyro chip senses turning, one lens piece floats on magnets and slides against the shake like a loudspeaker
  cone, it fixes tilts only, a second kind moves the sensor in up to five ways (even a twist), video also crops and slides the crop (narrower view), a tenth of a degree on a long
  lens slides the picture about a millimeter, tag: a waiter on a bumpy floor; 183 four feet eight and a half inches (1,435 mm), one early railway matched the horse wagons, half an
  inch of wheel room, a seven-foot rival line where goods were unloaded and loaded again, a law for the narrow width on new passenger lines, the Roman-chariot story called a myth
  (width came from mine wagons), about sixty percent of the world's lines, tag: toy tracks from different boxes never fit.
- Voices (ElevenLabs Miles + Mansour, one voice.yml run per kit, 11:50-11:52 PT; the Arabic chess clock was re-made once at 12:00 PT after "chessclock: Arabic line 2 shorter so the
  first problem is told by 10 s"): narration EN 73.54 / 70.48 / 71.93 s, AR 74.48 / 74.50 / 74.51 s. English Whisper small on the three bare narrations: only number formats and
  "we are" -> "we're", no wrong word; check_ar_voice on the Arabic: only digit-writing artefacts on the stat lines (railgauge line 12 is a false alarm on the numbers).
- Scenes (kit/episodes/chessclock.py, steadycamera.py, railgauge.py on v2_base + Room5 + Mix, shared helpers in the new kit/episodes/b8util.py: lcd, chess_clock, analog, sandglass,
  balance, board_flat, finger, phone_back, gyro, sensor_icon, lens_piece, speaker, crop_frame, rail_pair, wheelset, wagon_front, mine_cart, chariot, law_page, crate, globe, ring_pct,
  toy_piece, track_run, bar_magnet, landscape): 181 sets front, board, glass, both, rush, teaser, stat, tag; 182 sets front, sense, lens, sensor, crop, teaser, stat, tag; 183 sets
  front, odd, wheel, meet, chariot, teaser, stat, tag. Anchors all found in both languages, sweeps clean, save/restore balanced, covers inside the grid crop.
- Produce 1: ONE dispatch for all three (run 48400967768 on acbc5cf7, 20:43:41Z, `inputs[only]=ep181-chessclock,ep182-steadycamera,ep183-railgauge`), produce commit 63209d8c at
  21:15:09Z (31.5 min). All six reports ok, issues [], cover true; 181 EN 76.63 s / AR 77.57 s (final, 11.9 / 11.4 MB). Whisper on the 181 English mix: "chest clock" for "chess
  clock" (homophone through the music; the bare narration was heard right). Looking at the QA sheets and stills of 182 and 183 found real defects (next bullet), so those two were
  made again; 181 stays.
- Defects found by LOOKING at the produced sheets (the local sweep cannot see them): (1) 183 fix3: two width labels ("7 ft" and "4 ft 8.5 in") overlapped for about a second
  (removed the redundant "7 ft" branch in `_meet_fix`); (2) 182 crop beat: the "NARROWER VIEW" label and its gold arrow sat below y 1200, where the panel clip and the caption band
  hide everything, so the picture was moved up and shrunk (cx, cy 540, 800; 706 x 420 and 505 x 301; arrows at cy + OH / 2 + 36 / + 90, label at + 142); (3) 182 "SHAKE SIGNAL"
  label clipped by the chip, then covered by the lens piece (final spot 640, 772, size 26); (4) beats that began with an empty panel: 182 fix2 (the barrel and the lens piece now
  come in with the beat, not with the word, sfx moved to the beat start), 183 fix1 (the wagon comes in with the word "early", about 2.5 s earlier) and the tag (rails come in with
  the beat), and 183's reveal hugging the panel floor (gy 1040, sc 0.7, arrows and labels moved up). 181's fix2 still has about 1.25 s with a nearly empty panel before the pawns
  and clocks appear ("each", "clock"): a mild gap, left as produced to keep the repo equal to the video.
- NEW TOOL kit/tools/panel_check.py (`python3 -I tools/panel_check.py <kit> [lang=ar_sa] [step=0.25]`): walks the scene and reports (a) labels that overlap each other (both alpha above
  0.3, more than 8% of the smaller box), (b) labels touching the caption band y 1240-1420 or outside x 30-1050 (one-frame hits ignored: whip cuts), (c) save/restore balance, and as
  a warning (d) an empty panel (y 640-1160, x 90-990, spread of luminance under 20 for 0.7 s or more after 0.6 s). Exit 1 for (a)-(c). Run it on every new scene BEFORE producing:
  it caught the defects (1)-(3) locally. Lessons: v2_check sweeps only prove "no errors"; a label below y 1200 is invisible (panel clip + foot band, `_end`); every `draw_<set>` must
  call `self._end(c)`; RTL mirrors the stat pictures (first card on the right); GAUGE is about 400 px at s = 1; look at QA frames at several times in a beat, not only mid-beat.
- Produce 2 (the two re-made builds): ONE dispatch (run 48413417963 on 36f25101, 21:49:19Z = 13:49 PT, `inputs[only]=ep182-steadycamera,ep183-railgauge`, `langs=en,ar`, `force=true`;
  the voices are reused, so no ElevenLabs credits): two make jobs side by side (done by 22:16Z), produce commit e7f86616 at 22:20:03Z (30.7 min after the dispatch). All four
  reports ok, issues [], cover true, 1080x1920 at 30 fps, -14.0 LUFS, peaks -2.0 to -2.2 dB: 182 EN 73.57 s / AR 77.60 s (11.9 / 12.2 MB), 183 EN 75.03 s / AR 77.60 s (11.2 / 11.0 MB);
  the covers did not change. Whisper on the English mixes (`mix_word_errors`): 182 2/208 ("we're building" for "we are building"), 183 13/212 (number formats "4 feet 8.5 inches", "7 feet",
  "60%", "1,435", and "mine laggons" for "mine wagons" through the music; the bare narration heard "mine wagons" right). Viewed: the four QA sheets, the six covers, and stills cut from
  the FINAL mp4s at the fixed beats in both languages: 182 "SHAKE SIGNAL" (17.3-18.2 s), the start of the lens beat (19.6 s EN, 22.6 s AR), the crop beat with "NARROWER VIEW" /
  "زاوية أضيق" and both arrows inside the panel (46.5 s EN, 50.0 s AR); 183 fix1 (wagon on the rails at 9.4 s), fix3 with a single width label (32.4-34.0 s EN, 33.6-35.2 s AR), the reveal
  (55.5 s) and the tag ("NEVER FIT" on the toy tracks, 72.9-74.9 s; the red label touches the gravel dots under the rail but reads). Mild gaps left: 183's reveal has an empty top of
  the panel for about 1.2 s before "SAME WIDTH" arrives with its word.
- Pages (rule: post files only after a "pages build and deployment" run on the produce commit or a later one ended in success): the runs on the produce commit e7f86616 were cancelled by
  other projects' pushes (22:20-22:21Z); the run on b79ac7fd (the show run's notes, 22:21Z) built fine but its deploy sat in "syncing_files" until Pages' 10-minute limit (failure at
  22:38Z), the re-run of the failed job (attempt 2) did the same (failure at 22:49Z) and attempt 3 was cancelled by a push at 22:54Z; the runs on b6b04583 (22:53Z) and 27ffeeae (22:58Z)
  were cancelled by the next push too; the run 48426357440 on e9695946 (the hourly runner's run 376, 23:01Z, a descendant of the produce commit) built 23:01-23:08Z, deployed in about
  2 minutes and ended in SUCCESS at 23:10:22Z, so the final videos of 181-183 are on the site from then (not fetched: github.io is not reachable from here); until then it still served the first versions of 182 and 183 (deployed
  21:57Z). Pushes by the other projects that afternoon: 22:03Z (hourly runner), 22:11Z (yallah posts), 22:14Z, 22:20Z (the produce commit), 22:21Z, 22:53Z, 22:58Z (scary posts), 23:01Z
  (hourly runner); a clean window of 9-10 minutes decides everything, `rerun-failed-jobs` only helps when no push lands during it, and a deploy can time out in "syncing_files" (the tracked tree is
  5.7 GB: kit 2.4 GB, media 2.35 GB, review 570 MB). Poll `gh api "repos/Falak-Labs/test/actions/runs?per_page=6"` instead of waiting blind.
- Posts: posts/ep181-chessclock.yml, ep182-steadycamera.yml, ep183-railgauge.yml (date 2026-12-11, `hold: [en.youtube, ar.youtube, ar.instagram, ar.tiktok]`, `studio: 1`, per-language at:,
  Arabic in the white dialect; "next:" lines 181 "a steady camera 📸" / "كاميرا ثابتة 📸", 182 "a railway" / "سكة قطار", 183 "photo finish camera" / "كاميرا خط النهاية"): went up with [skip ci] after that success (one commit with this entry): EN 13:30 / 16:00 / 18:30 PT, AR Instagram 09:00 / 12:00 / 15:00 PT, AR TikTok 12:30 / 15:30 / 18:30 PT, all Fri
  Dec 11, each converted back with `TZ=America/Los_Angeles date -d`, and every lane re-scanned across posts/*.yml with a script (nearest other post of the same language and channel: 150
  minutes EN, 180 minutes AR). `python3 scripts/post.py --preview` prints 0 PROBLEM lines (all three English Instagram + TikTok say "waits (10 posts already queued on this channel)", every
  YouTube and Arabic line "on hold"). No posting run, no state/ep181-183.json. The show of Fri Dec 11 (sm20) cannot use 181-183 (they post after its 09:00 PT go-public); the show of Sat Dec 12 can.
- Repo size: GitHub's API says about 14.9 GB (15,582,879 KB at 13:52 PT); media/ is 2.3 GB (141 files). Nothing can be retired while the English Instagram + TikTok of 131-183 sit behind
  the Buffer wall; each produce adds about 11-12 MB per language video, and a re-made pair adds another 45 MB to history. Moving the videos to Releases is overdue.
- Lessons for the next run: (1) write the scene, then run panel_check.py BEFORE the first produce: a re-produce costs 30 minutes and about 45 MB of history; (2) a produce can run
  while the next scene is built (one slug per run is allowed), but one dispatch with comma-separated slugs is simpler; (3) Pages runs get cancelled by every push of the other projects;
  push the post files only when a Pages run on the produce commit or later has ended in success.

## Dec 9 2026 (evening run, 18:37 PT): 184 the photo finish camera, 185 the phone signal from space, 186 the engine valve (STYLE v4, Saudi-dialect Arabic; post Sat Dec 12 PT morning)

- DATES: TODAY = Wed Dec 9 PT (the run began 18:38 PT = 02:38Z Dec 10). Thursday Dec 10 PT (172-177) and Friday Dec 11 PT (178-183) are full, and a scan of every posts/*.yml (468 at: times)
  finds nothing on Saturday Dec 12 PT (the latest earlier post is 183's English and Arabic TikTok at 18:30 PT Fri Dec 11), so 184-186 take SATURDAY's first three slots: EN 06:00 / 08:30 / 11:00 PT
  (14:00Z / 16:30Z / 19:00Z Dec 12), AR Instagram 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z), AR TikTok 00:30 / 03:30 / 06:30 PT (08:30Z / 11:30Z / 14:30Z; 6 h after 183's 18:30 PT TikTok).
  Every at: turned back into PT with `TZ=America/Los_Angeles date -d`; EN gaps 150 min, AR gaps 180 min from the nearest post of the same language and channel; the owner is told at the top
  why the builds are for Dec 12 and not "tomorrow".
  **NEXT FREE SLOTS (the midday run of Dec 10, builds 187-189; 186's line 10 promises 187, the shop security gate): Saturday Dec 12 PT's LAST three: EN 13:30 / 16:00 / 18:30 PT (21:30Z / 00:00Z / 02:30Z),
  AR Instagram 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z), AR TikTok 12:30 / 15:30 / 18:30 PT (20:30Z / 23:30Z / 02:30Z Dec 13; 2 h after the show's 10:30 PT TikTok, the same as 181-183 used;
  the runs of Dec 4-8 used 09:30 / 12:30 / 15:30). Scan posts/*.yml first (a show episode, sm21, may sit there) and verify every time with `TZ=America/Los_Angeles date -d`.**
- Step 0: state/buffer-quota.json read first (English left 2, resets Dec 10 06:32:59Z = 22:33 PT tonight; Arabic left 0, resets Dec 10 08:15:09Z = 00:15 PT; seen Dec 1): no metrics run, requeue or post run; one
  tools.yml status at 02:46Z only re-stamped state/status.md (no Buffer request). Today's posts are therefore unknown and the owner is told first. `python3 scripts/yt_desk.py check`: "YouTube desk: nothing
  overdue." The English Instagram + TikTok of 184-186 cannot go on Buffer yet (preview says "waits (10 posts already queued on this channel)"); every YouTube target is held (`studio: 1`) and the Arabic Instagram +
  TikTok are held (allowance 0). The first run that can read Buffer after the reset is the midday run of Dec 10 (11:23 PT).
- LINEUP (kit/series/LINEUP.md): 184-186 marked taken at 18:43 PT (90c898ab) and 193-195 appended with the scene commit (b2a481f3): 193 the battery percentage ("How does your phone know how much battery it has
  left?", Saudi Year in Search "How To" list), 194 the shelf price tag ("How does a shelf price tag change by itself?", a 678K-view Short in a one-day US science chart), 195 the mirage ("Why does a hot road
  look wet?"); nine entries stand ahead (187-195), so the midday run takes 187-189 and finds six ahead: it must append at least three. Line 10 chain: 183 -> a photo finish camera; 184 -> a phone tower in space;
  185 -> an engine valve; 186 -> a shop security gate (187, first entry ahead; an anti-theft shop gate, not a rolling shutter).
- Scripts (6c109f6f at 18:53 PT; check_plain and check_hook pass): EN 213 / 205 / 202 words, AR 148 / 138 / 129 words. Facts as in the LINEUP entries (claude/build-it-photo-finish-and-shop-gate-dec-8.md,
  claude/build-it-phone-satellite-dec-8.md, claude/build-it-engine-valve-dec-8.md): 184 slices as thin as one dot laid side by side so sideways means time, a clock the starting device starts, a camera at a big
  final in 2024 with up to 40,000 slices a second and first and second 5 thousandths of a second apart, the first torso over the line wins, tag: the dog beats the kid to the last cookie by a nose; 185 a weak
  little phone radio, a giant antenna unfolded in orbit ("one company says nearly 2,400 square feet", our Arabic line says about 220 square meters), a satellite flying more than seven kilometers a second
  (ambulance-siren squeeze and stretch undone by the network), the late answer fixed too, the serving satellite changes every five to ten minutes, tag: you will still hold your phone up to the sky; 186
  two plugs (valves) on seats, a cam bump opens each, a coiled spring shuts it, a belt, chain or gears turn the cam shaft at half the crank's speed, tag: the held breath before a family photo. The English
  photofinish script got a clearer "using slices" and "The dog won, by a nose" (c41ca0c9).
- Voices (ElevenLabs Miles + Mansour, one voice.yml run per kit, 02:59-03:20Z): narration EN 74.61 / 69.88 / 70.25 s, AR 75.60 / 71.29 / 72.88 s. check_hook passes in both languages (hook 3.1-4.5 s, first
  problem told by 7.6-9.4 s). Two re-records needed `force=true` (voice.yml skips an existing voice): photofinish EN lines 3 and 14, enginevalve AR. The Arabic enginevalve script failed check_hook twice (first
  problem at 10.4 s, then still over) and was rewritten shorter each time (147 -> 139 -> 129 words; f05cdf95, 6fb534a0): write the Arabic problem line short from the start. Whisper small: photofinish EN 8 of 214 words
  differ (number formats, "time stamp", "won" for "one"), the Arabic checks list no weak line, the other English narrations pass.
- Scenes (kit/episodes/photofinish.py, spacesignal.py, enginevalve.py on v2_base + Room5 + Mix, shared helpers in the new kit/episodes/b9util.py: runner_side, finish_cam, photo_scene, kid_dog_cookie, phone_mast,
  phone_front, sat_icon, doppler_waves, ambulance_icon, ground_patch, tennis_court, beam, coil_v, valve_icon, cam_rho, cam_icon, cam_low, cyl_cut, planet, sine_line, person_phone, face_puff, pulley, belt):
  184 sets front, race, strip, fast, clock, teaser, stat, tag; 185 sets front, weak, shift, delay, pass, teaser, stat, tag; 186 sets front, chamber, cam, spring, half, teaser, stat, tag. Anchors all found in
  both languages (video lengths EN 77.71 / 72.98 / 73.35 s, AR 78.70 / 74.39 / 75.98 s from the local checks; the gates are EN 61.0-78.5 and AR 60.5-80.0, so photofinish is the tight one).
- Defects found by the LOCAL checks before the first produce (all fixed; this is the point of running them first): (1) 12 of the break/fix `draw_<set>` functions (spacesignal weak, shift, delay, pass, tag; enginevalve
  cam, spring, half; photofinish race, strip, fast, clock) never called `self._end(c)`: the sweeps and the stills passed, but save_check printed UNBALANCED, the foot band was not painted, and the HUD and
  badges were drawn inside the leftover camera and clip. Every `draw_<set>` must end with `self._end(c)`. (2) panel_check, photofinish stat: "SLICES / SEC" sat on "FIRST" and "SECOND", and "0.005 SEC" was below
  y 1200 (clipped); the stat picture was re-laid (photo 625-795, LCD 872, label 944, plates 974-1052, bracket label 1150). (3) Beats that opened on an empty panel until a late word: spacesignal and photofinish stat
  (2.5-3.2 s: a satellite / the finish camera now fills it until the number comes), photofinish reveal (1.2 s) and break2 (0.65 s), enginevalve reveal (0.75-1.0 s): the first picture now comes with the beat
  (`min(T[key], s(beat) + 0.2)`). After the fixes all six panel_check runs (three kits, both languages) print "no overlapping labels, none under the caption band, none outside the panel" and no empty-panel
  warning; sweeps clean (146-158 frames each, slowest 0.5 s), save/restore balanced, covers inside the grid crop.
- Produce: dispatched 04:16:42Z (20:16 PT) on b2a481f3 with `only=ep184-photofinish,ep185-spacesignal,ep186-enginevalve langs=en,ar` (run 48470738838, three make jobs in parallel), finished in success
  at 04:46:08Z (about 29 min); the produce commit 6bb4eb3e "produce: 2026-12-10T04:45Z [skip ci]" added media/ep18[456]-*-{en,ar}.mp4 and review/ep18[456]-*/ (report.json, qa_en.png, qa_ar.png, cover_en.jpg, cover_ar.jpg,
  log_*.txt). All six reports: `ok: true`, `issues: []`, `cover: true`, 1080x1920, 30 fps, -14.0 LUFS. 184 EN 77.7 s (11.8 MB, peak -1.4 dB, mix_word_errors 9/214) / AR 78.7 s (11.4 MB, peak -2.1);
  185 EN 73.0 s (11.1 MB, peak -1.9, 5/206) / AR 74.4 s (10.9 MB, peak -2.2); 186 EN 73.33 s (11.4 MB, peak -1.8, 4/203) / AR 75.97 s (11.7 MB, peak -2.1). The mix diffs are only number formats ("40,000", "2,400"),
  "camshaft", "watch is only" for "watches only" and "and space" for "in space" in 185's last line (the bare narrations were heard right). All six QA sheets and the six covers were looked at: HUD chips, labels,
  stat cards, the right-to-left mirror and the covers are in place, nothing overlaps, so no second produce was needed (the one white speck at the foot of 185's closer frame is a confetti piece).
- Pages (rule: post files only after a "pages build and deployment" run on the produce commit or a later one ended in success): run 48474436998 on the produce commit 6bb4eb3e started 04:46:05Z (the first Pages run for that commit, 48474436965, was cancelled by the next push at once); its build job spent about 8 min in "Upload artifact" (the media
  folder is big now) and the run ended in success at 04:56:01Z (build, deploy and report-build-status all success), so the post files were pushed after it, not before.
- Posts: posts/ep184-photofinish.yml, ep185-spacesignal.yml, ep186-enginevalve.yml pushed at 04:56Z as a129597f (`[skip ci]`, only those three files) after the Pages success; date 2026-12-12, `hold: [en.youtube, ar.youtube, ar.instagram,
  ar.tiktok]`, `studio: 1`; `python3 scripts/post.py --preview` prints 0 PROBLEM, the English Instagram + TikTok line "waits (10 posts already queued on this channel)" (no Buffer request; they go out on the first run that can read Buffer
  after the reset), every other line "on hold". at: EN 184 14:00Z / 185 16:30Z / 186 19:00Z (06:00 / 08:30 / 11:00 PT Sat Dec 12); AR Instagram 08:00Z / 11:00Z / 14:00Z (00:00 / 03:00 / 06:00 PT), AR TikTok 08:30Z / 11:30Z / 14:30Z
  (00:30 / 03:30 / 06:30 PT). "next:" lines: 184 a phone tower in space, 185 an engine valve, 186 a shop security gate (EN and AR). No posting run, no state file touched, nothing under media/sm* or posts/sm* touched.
- Lessons for the next run: (1) run `tools/save_check.py` and `tools/panel_check.py` on each new scene as soon as its first draft renders (they catch what the sweep and the stills cannot), and fix "empty" warnings: a beat's first
  picture must not wait for a word more than about 0.5 s into the beat; (2) `git fetch origin` (all refs) pulled multi-GB packs and hung; two killed fetches left 4.7 GB of `tmp_pack_*` garbage in .git/objects/pack (deleted,
  nothing referenced them); `git fetch origin main` and `git pull --rebase origin main` take seconds, so always name the branch and keep the background + timeout pattern; (3) the two-core box ran three `check_all.sh`
  chains, the stills and the panel checks for about 35 minutes: start one kit's checks at a time, stills and panel_check first; (4) a project doc read with `project_read` (the 78 KB performance log) can be
  recovered whole from the session transcript (`toolUseResult.content` of that record in /root/.claude/projects/.../<session>.jsonl), edited on disk and uploaded with `project_write` `local_path` (the file must sit inside the
  working directory; kit/out/ is git-ignored), instead of re-typing the whole text.

## Dec 10 08:45Z: TikTok catch-up after Buffer's reset (Instagram is direct now)
- Instagram no longer goes through Buffer (config `ig.direct`, scripts/ig.py, workflow ig.yml: one reel per account every 2 h, oldest first). Buffer only posts TikTok.
- Every unposted Build-It TikTok (131-186) got a fixed `tiktok:` time under its language's `at:`: EN every 2 h from 10:00Z Dec 10 (131, 132, 136, 137, 139, 142, then 143-186; last 186 at 12:00Z Dec 14), AR every 3 h from 09:30Z Dec 10 (131-186; last 186 at 06:30Z Dec 17; 3 h because of the spam flags). `ar.tiktok` was taken off every hold. The four EN TikToks that failed at TikTok on Dec 10 06:35Z (136, 137, 139, 142) had their state records reset so they are re-created.
- post.yml now also runs every 4 h (cron) so Buffer's 10-post queue refills as slots go out.
- RULE for new builds (187+): give each new file's TikTok time AFTER the last scheduled one of its language (EN 2 h after the latest en tiktok at:, AR 3 h after the latest ar tiktok at:), never a past time (a past time posts at once and caused the 06:35Z burst of 10).

## Dec 10 2026 (show run, 13:19 PT): Survival Mode 20 "You vs Almost Nothing" (sm20) for Fri Dec 11; the tenth show episode made only of STYLE v4 builds
- TODAY Thu Dec 10 PT, TOMORROW Fri Dec 11 PT. Started 13:19 PT; hand-off done at about 14:12 PT (main e37ceafa for the shorts, posts and texts; `show` branch replaced by handoff.py).
- Step 0. Tools status run 48650996696 (success 21:29Z) refreshed state/*.json: sm02 and sm06 to sm10 targets sent; sm11 to sm19 state files hold no targets (on hold, never queued); sm03 and sm04 `ar.tiktok` are
  still "error" (TikTok "potential spam", Nov 24 and 25; known, NOT requeued: TikTok refused them twice and they would only land in the spaced Arabic TikTok queue). `yt_desk.py check`: "nothing overdue"; the ledger
  lists all four sm19 videos (Arabic full + short 01:26Z Dec 10 = 17:26 PT Dec 9, English full + short 02:07Z = 18:07 PT). BUT posts/sm19.yml (today's episode) and sm11 to sm18 still have all six targets on hold:
  their TikTok and Instagram shorts were never released (first for the upload, then for Buffer's wall). Said so at the top of the owner's message; not repaired.
- Setup: pip packages installed (skia-python, soundfile, uharfbuzz, sherpa-onnx, pyloudnorm); Whisper small unpacked again in /home/claude/tts/asr (curl from the GitHub release worked); ffmpeg present; 2 CPUs.
- Pick: stiletto (168), cottoncandy (161), soapbubble (156), aerogel (159): four STYLE v4 builds with their media in media/, Miles in English and Mansour in Arabic, one calm voice through each cut. Idea: FOUR THINGS THAT ARE
  ALMOST NOTHING, "No weight. No bubbles. No smoke." (بدون وزن. بدون فقاعات. بدون دخان.). Order = the floor, the fair, the bubble, the lab. Worlds THE FLOOR / THE FAIR / THE BUBBLE / THE LAB (الأرضية / المعرض / الفقاعة /
  المختبر); bosses THE ELEPHANT / THE CRYSTALS / THE THIN SKIN / THE CRUSH (الفيل / الحبات الصلبة / الشفاف / الانكماش); cold-open stamps TINY HEEL / SPUN SUGAR / SWIRLING COLORS / FROZEN SMOKE (كعب صغير / خيوط سكر /
  كل الألوان / دخان متجمد); joke row `ELEPHANTS HARMED 0` (كم فيل تأذّى؟); line 8 "Four levels, and no elephant was harmed. Not even by a stiletto." The ribbon carries the bubbles icon and the crossed-out icons are the existing
  scale, bubbles and scent lines (they read as smoke): NO NEW ICON was drawn. Chips only from the builds' own scripts (15x an elephant's foot, 40x the air, 1950s; 3,400 a minute, 68,655 boxes, 1949; 3 layers, 2 bounces,
  1 sticky liquid; 99.8% air, 1,000x lighter than glass, 10,000+ grains). Rule for "free": 156, 159 and 161 posted Dec 7 to 9 and 168 on Dec 9, all before the show goes public (Fri Dec 11 09:00 PT); builds 178 to 186 post
  Dec 11 or later and were left out; 121, 123 and 124 have no media (see the stock below).
- Spec lessons: (1) the first cold-open shots were weak (a lone heel for the stiletto at 1.0 s, mid-drawing frames elsewhere): set from contact sheets of BOTH languages, one time fits both for every level: the elephant on
  the see-saw at 5.0 s (on screen 4.4 to 6.7 s in English, 4.9 to 7.0 s in Arabic; the level card's backdrop `still` stays 1.0), cotton candy 1.4, bubble 1.5, aerogel block with its magnifier 2.5; `prep thumb` was run
  again after the change (cache deleted first) and the windows and both thumbnails were looked at. (2) `stills()` samples only the FIRST and THIRD "No" icon of the cold open (frames 0, T0+14, third "no" + 0.4 s), so the
  bubbles icon never shows on the sheet: look at a 2 fps strip of the finished short's first 9 s (done, both languages: scale, bubbles, smoke, then the figure, then the four flashes). (3) The four Arabic boss cards were
  looked at full size from the finished Arabic full cut (frames at the card + 75 frames: 500, 2554, 4513, 6592): all four clear their sub lines.
- Lines (STYLE v4 + the Nov 30 Arabic rule): EN 755 characters / 146 words, AR 596 characters / 102 words; check_plain OK first time. Voice run 48652981067 (commit 0bcf0008, 21:40Z, about 6 minutes), no `model` input,
  langs en,ar. Whisper small: EN word differences 3/146 (only "one/two/three" heard as digits); AR weak lines none (0% to 5%; line 8 heard "ونفيل" for "ولا فيل", 2%, accepted). No retakes. Cost 1,351 voice
  characters. ElevenLabs: 416,384 of 613,234 used (67.9%) at about 13:30 PT before the job, 419,609 (68.4%) at about 14:10 PT after it (the period resets Dec 22 at 11:15 PT; about 6,600 characters in the 24 hours to
  Dec 10 14:10 PT, the show's 1,351 among them, so the pace is far slower than the week before; 193,625 left).
- Cuts (QA), built from 13:43 to 14:00 PT with the four overlapping on 2 CPUs (frames of the full cuts 582 s EN and 609 s AR, shorts 254 s and 263 s): English full 5:15.2 (-14.0 LUFS, true peak -2.0 dBFS; 86.2 MB from the
  mux, 79.9 MB after the copy re-encode at crf 22; chapters 0:00 0:12 1:22 2:29 3:38 4:54), short 1:33.0 (-14.0, -2.1; 24.8 MB, 24.9 MB at crf 21); Arabic full 5:12.0 (-14.0, -1.9; 81.4 MB, 75.0 MB at crf 22; chapters
  0:00 0:14 1:22 2:27 3:37 4:50), short 1:34.0 (-14.0, -2.3; 24.0 MB, 24.1 MB). Re-measured on the four final files with ffmpeg ebur128: -14.0 LUFS each; each file decodes end to end without an error (ffmpeg -f null);
  durations of video and audio match. Looked at: the four stills sheets, then frames pulled from the FINAL files: contact sheets every 8 s from both full cuts, every 3 s from both shorts (level 1 and the outro), both
  cold opens at 2 fps, strips every 0.5 s around the dark "scene reset" moments in both languages (a normal scene change of the builds, not a defect), the four Arabic boss cards at full size, the thumbnails of both
  languages (after the shots were set). Words readable, nothing cut off, Arabic right to left, the right boss on each level, the YouTube card and the subscribe pill on both shorts, "ELEPHANTS HARMED 0" on the results
  card. No blemish found. "Broken pipe / Error muxing a packet" at the end of the Arabic full video step is harmless (same as sm19).
- Fact check before the hand-off: every number and fact in the chips, the YouTube texts and the posts texts was found in the four builds' own scripts (stiletto 3 to 6, 8, 11; cottoncandy 3, 4, 7, 11; soapbubble 2, 3, 11,
  12; aerogel 3, 8, 9, 11; the Arabic lines say the same, e.g. "ثلاثة آلاف وأربعمية مرة في الدقيقة", "قرابة سبعين ألف علبة", "تسعة وتسعين فاصلة ثمانية بالمية هوا").
- Hand-off: media/sm20-en.mp4 + media/sm20-ar.mp4, posts/sm20.yml with ALL six targets on hold (English at 20:15Z = Fri 12:15 PT, Arabic at 18:30Z = Fri 10:30 PT, both converted back to PT with `date`-style checks),
  kit/show/youtube/sm20.yml (date 2026-12-11), on main with [skip ci] (no posting run, no Buffer request); `scripts/post.py` caption checks on all six targets: no PROBLEM. handoff.py printed the four videos: Arabic full 09:00 PT,
  English full 10:00, Arabic short 10:30, English short 12:15 on Fri Dec 11 ("fatal: expected 'acknowledgments', received 'packfile'" / "push negotiation failed; proceeding anyway", then pushed, with GitHub's size warning
  for the two full cuts). sheet.json, sm20.json, both full cuts, both thumbnails and both shorts on main answer 200 with the exact sizes (79,864,322 / 74,974,690 / 152,040 / 150,433 / 24,935,075 / 24,082,362 bytes:
  English full, Arabic full, English thumbnail, Arabic thumbnail, English short, Arabic short).
- **FINDING, for the main chat and the owner: the show's Instagram shorts have NO posting route since Instagram went direct (Dec 9).** `scripts/ig.py` reads only `posts/ep*.yml` (pending(), line 93) and `state/ep*.json`
  (line 81); `scripts/post.py` skips Instagram while `ig.direct` is true (line 323, config.yml line 36). So releasing a posts/sm*.yml sends its TikTok post to Buffer and its Instagram post nowhere. sm11 to sm20 are all on hold,
  so nothing is lost yet. Fix before releasing: teach `ig.py` about `sm*.yml` (a fixed `at:` per language, `date`, `hold`, media path), or post the Instagram shorts by hand from media/sm<N>-en.mp4 and -ar.mp4. posts/sm20.yml's
  header comment says so. Not changed by this run (outside the show's job).
- Buffer: state/buffer-quota.json (20:26Z Dec 10 = 12:26 PT): English 2,930 requests left, Arabic 2,944, next reset about Jan 9. So the TikTok shorts of sm11 to sm20 can go to Buffer once the main chat releases them; Buffer keeps
  at most ten posts queued per channel and the Dec 10 08:45Z catch-up (builds 131 to 186, spaced 2 h EN / 3 h AR) fills those slots first.
- Stock after sm20 (stock.py): the Mansour group lists 42 builds, 41 without hagiasophia. **stock.py does not check media**; the builder's `fetch` needs media/<slug>-<lang>.mp4 or a deleted copy in git history. With media in
  media/ (free at the next run, Fri Dec 11 13:17 PT): fanswitch (139), freezerburn (154), studfinder (157), rustspray (160), webcam (163), autofocus (164), greenwave (166), sonar (167), rangehood (169), ups (170),
  tuningfork (171), swampcooler (172), carbattery (173), doorcloser (174), fluorescent (175), container (176), powerline (177): 17 builds, all posted by Dec 10. The twelve older ones (taipei, petronas, chairlift, resurfacer,
  eastgate, bahrainwtc, harbourbridge, formularossa, sodacan, towercrane, akashi, floatglass: builds 68, 72, 107 to 110, 112 to 117) have no video in media/ any more (git history not tried); offside (121), popcorn (123) and
  blackbox (124) have none in media/ or in this clone's history (the old "36 free" counts included them). Builds 178 to 186 are not posted yet (178 to 180 post Fri Dec 11). Themes the leftovers allow: a home set
  (fanswitch, rangehood, freezerburn, rustspray), a noise/signal set (sonar, tuningfork, webcam, autofocus), a power set (ups, carbattery, powerline), a building set (studfinder, greenwave, swampcooler, doorcloser,
  fluorescent, container).
- Lessons for the next run: (1) `git pull --rebase` with no arguments hung twice on this huge repo (it fetches every ref): name the branch, `timeout 150 git pull --rebase origin main` takes about 1 s. The working copy
  started on a detached HEAD: `git checkout -B main <sha>` and `git update-ref refs/remotes/origin/main <sha>` fixed that. (2) Dispatch tools.yml and voice.yml with `gh api -X POST .../dispatches -f ref=main -f
  "inputs[k]=v"` and poll with `gh api .../runs/<id> --jq .status`; jq with a `;` fails, keep expressions simple. (3) Start the four builds together: the shorts finish in about 5 minutes while the full cuts take 10; the
  full cuts' stills sheets exist before their video step, so they can be read while the render runs.

## Dec 10 2026 (evening run, 18:38 PT): pause run, no builds and no voices (the evening builds are paused until Dec 22)
- DATES: TODAY = Thu Dec 10 PT (`TZ=America/Los_Angeles date "+%F %a %H:%M"` gave 2026-12-10 Thu 18:38 = 02:38Z Dec 11); TOMORROW = Fri Dec 11 PT. The dated PAUSE block of the prompt (Dec 10-21) applies: no new builds and
  no voices (the owner's "Yes, 3 builds a day" of Dec 9 23:49 PT, budgets/elevenlabs.yml until_reset.build_it). Done: step 0 in full, the reading of step 1, step 8 without its new-builds part. Not done on purpose: nothing taken
  from LINEUP.md, no script, no voice.yml or produce.yml dispatch, nothing in episodes.yml, no post files, nothing under media/sm* or posts/sm*, no retiring of old builds. The owner's message says the evening builds are
  paused until Dec 22 in one line and carries no videos or covers; from the run of Dec 22 the block can come out of the prompt.
- Step 0: tools.yml status (run 48699813200, 02:39-02:47Z; it waited about five minutes pending in the concurrency group "posting" behind the Post status / ig runs, so dispatch ONE tools.yml run at a time and check it was
  not cancelled by a newer pending one), tools.yml requeue (run 48701304643, 02:50-02:55Z) and tools.yml metrics (run 48701979828, 02:56-03:01Z); the clone was pulled after each.
  - Requeue: `ar tiktok ep132-manhole=2026-12-11T05:00:00Z ep134-dubaifountain=2026-12-11T11:00:00Z` (several slug=time pairs for one language and platform go in one dispatch). 132 was queued (scheduled for 05:00Z = 21:00 PT Thu);
    134 was refused: "Scheduled posts limit reached. You have 10 scheduled posts out of 10 allowed" (Buffer keeps ten per channel and the Arabic TikTok queue held the nine catch-up posts plus 132). The retry (run 48706913025, dispatched 03:35Z; it waited five minutes behind an Instagram direct run) queued 134 for 11:00Z at 03:46Z (status scheduled): 137's 03:30Z post had gone out and post.yml's 04:23Z cron had not yet refilled the queue.
  - The Arabic TikTok grid is 3 h (09:30Z, 12:30Z, ... from the Dec 10 08:45Z catch-up), so the prompt's "at least 2 h from any other Arabic TikTok" cannot hold inside it: the middle of a gap is 1.5 h from each neighbour. The requeues
    used the middle of a gap, at least 3 h after the refusal (the same as the main chat's moves of Dec 10: 133 to 08:00Z). Times checked back in PT with `TZ=America/Los_Angeles date -d`.
  - Left alone: sm03 and sm04 Arabic TikTok (errors of Nov 24-25, the show run's decision: never requeued), and 41 old errors from November with no media (31 Arabic TikTok, 5 Arabic YouTube, 5 English YouTube; the YouTube ones
    went up through Studio). yt_desk check: nothing overdue.
  - Posting of Thu Dec 10 PT (state files): Instagram direct EN 6, AR 6 (132-137); English TikTok 9 (131, 132, 136, 137, 139, 142-145) after the six posted together at 22:35 PT Wed (133-135, 138, 140, 141); Arabic TikTok 3 out
    (131, 135, 136) and 4 refused as "potential spam" (132 twice, 133, 134); YouTube (Studio, main chat): 172-177 live in both languages (12 of 12). Builds 172-177 are not on Instagram or TikTok yet because the catch-up of
    131-186 goes first (Instagram 49 per language at one per 2 h, so about Dec 13-14 PT; English TikTok 41 waiting, last Dec 14 12:00Z; Arabic TikTok 52 waiting, last Dec 17 06:30Z).
- Metrics (03:01Z; the first Buffer numbers since Nov 28-29, entry "Dec 11 2026" in claude/build-it-performance.md): total 290,544 views, +44,722 (EN Instagram 111,478, EN TikTok 35,490, EN YouTube 24,133, AR Instagram 71,154,
  AR TikTok 34,773, AR YouTube 13,516). Buffer's numbers leave out the Instagram reels posted directly and every Studio upload: the hub dashboard (`gh api "repos/Falak-Labs/test/contents/dashboard.json?ref=hub-status" -H "Accept:
  application/vnd.github.raw"`) has those (followers EN YouTube 69, AR YouTube 83, EN Instagram 215, AR Instagram 81, EN TikTok 288, AR TikTok 329; typical reel 175 / 191). Findings: English YouTube Shorts about 26 views each
  (mid-Nov's best five 1,250-1,566); English TikTok one post per 2 h gets 0-14 views against 105-119 for six posted together; Arabic TikTok flags 4 of 7; English Instagram's round manhole cover (132) 1,232 views in 18 h.
  The old numbers (Nov 28-29 snapshot) are in kit/out/metrics_old.json only for this run (kit/out is git-ignored).
- **The midday run of Dec 10 looks stalled**: it marked 187-189 taken in LINEUP.md at 11:31 PT (commit e3cfdda4) and nothing else was pushed (no scripts, voice.yml or produce.yml runs, no posts/ep187-189 files; the
  trigger shows last_run PENDING since 19:23Z). The owner is told. The midday run of Dec 11 should check git log and voice.yml runs before it takes 190-192.
- Lessons: (1) project_write refuses a doc whose text is not in your context: the first write of claude/build-it-performance.md came back with the doc's current text (about 80 KB inline) and the SAME call repeated with the same
  local_path went through. (2) project_read returns a 78 KB doc inline, not as a file; to edit a big doc without reading it, take the text from the session transcript JSONL or from a read-only local_file copy and write the whole
  new text with `local_path` (inside the working directory; kit/out/ is git-ignored). (3) Do the PT check on every time you write into a requeue. (4) Buffer's per-channel limit of 10 scheduled posts also refuses requeues: after a
  post goes out its slot is free until post.yml's next cron (`23 */4 * * *`) refills it.

## Dec 10 2026 (hub midday run, fired at 19:56 PT): 187 the shop security gate, 188 adaptive cruise control, 189 the dolly zoom (STYLE v4, Saudi-dialect Arabic; post Sat Dec 12 PT evening slots)
- Who: the hub project's midday task (prompt copied to the hub; HUB NOTES A-E on top). No Agent tool, no subagents. The old Dec 10 midday run had marked 187-189 taken and made nothing; they were re-marked "(taken: hub midday run of 2026-12-10)" (1c3049ad).
- DATES: TODAY = Thu Dec 10 PT (19:57 PT start). Fri Dec 11 is full (178-183), Sat Dec 12 morning holds 184-186, so 187-189 take Sat Dec 12's EVENING slots (HUB NOTE C): EN default 13:30 / 16:00 / 18:30 PT (21:30Z Dec 12 / 00:00Z / 02:30Z Dec 13), AR default 09:00 / 12:00 / 15:00 PT (17:00Z / 20:00Z / 23:00Z Dec 12). TikTok per the Dec 10 rule: EN 14:00Z / 16:00Z / 18:00Z Dec 14 (2 h after 186's 12:00Z), AR 09:30Z / 12:30Z / 15:30Z Dec 17 (3 h after 186's 06:30Z). Every time turned back with `TZ=America/Los_Angeles date -d`. Not a Dec 13-16 build, so no part of the English two-a-day Buffer test: all YouTube held, `studio: 1`.
  **NEXT FREE SLOTS (the midday run of Fri Dec 11, builds 190-192; 189's line 10 promises 190, the center pivot): Sunday Dec 13 PT is the first day with free slots. Its posts are part of the two-a-day English YouTube test (HUB NOTE D): the day's two strongest builds get English YouTube through Buffer at about 10:00 and 16:00 PT with hold [ar.youtube] and the studio line; the third stays off English YouTube. TikTok: EN after 189's 18:00Z Dec 14, AR after 189's 15:30Z Dec 17.**
- Step 0: tools status (run 48710769045): 42 old errors (Nov) as before plus ONE new: ep146-highlighter en.tiktok "error" at its 04:00Z Dec 11 slot (no message in the state). Requeued `en tiktok ep146-highlighter=2026-12-11T07:00:00Z` (23:00 PT, the middle of a 2 h gap): scheduled. Sent since Dec 10 00:00 PT: EN TikTok 9, AR TikTok 4, EN Instagram 7, AR Instagram 7. yt_desk check: nothing overdue.
- LINEUP: 196 the barcode, 197 the automatic door, 198 the forehead thermometer appended (d141ee47), so nine stand ahead (190-198).
- Scripts (check_plain + check_hook pass after two rounds): the first drafts were long (EN 220-245 words); hooks must have no comma before "congrats"-free line 1 (check_hook "one picture") and line 2 must end by 9.5 s EN / 10 s AR. Voices (Miles / Mansour): EN 70.3 / 69.3 / 72.7 s, AR 73.2 / 73.4 / 72.8 s. Whisper small: EN only homophones and number formats ("breaks" for "brakes", "two" for "too", "Galabel" for "the label"); check_ar_voice: no weak line.
- Scenes: kit/episodes/shopgate.py (reuses enginevalve's eas_gate + shopper; new rf_tag, box_item, wine_glass, till_pad, shirt, hard_tag, detacher), smartcruise.py (greenwave's car scaled by VK = 1.3, new lorry, road with a moving skyline, gap_band, radar_waves, pedal, speed_dial), dollyzoom.py (a real perspective hallway: a plane at depth z draws at f / (d + z); a dolly zoom keeps f = d, so the man stays and the back wall shrinks; framed pictures on the walls make the stretch readable). panel_check clean in all six after fixes (a label at x 28, empty openings of fix1 / fix3 / stat), save_check balanced, covers inside the grid crop.
- Setup lesson: this box needed `apt-get install libegl1 libgl1` before skia imports (ImportError libEGL.so.1).
- Produce: ONE dispatch (run 48715986053, 04:48Z, `only=ep187-shopgate,ep188-smartcruise,ep189-dollyzoom langs=en,ar`), done 05:22Z (34 min), produce commit 4d0817c8. All six reports ok, issues [], cover true, -14.0 LUFS: 187 EN 73.4 s / AR 76.3 s, 188 EN 72.4 s / AR 76.5 s, 189 EN 75.7 s / AR 75.9 s. Mix Whisper diffs only homophones and number formats ("trek" for "trick" in 189 line 4). The six QA sheets and covers were looked at. Pages run 48720209976 on 4d0817c8 ended in success at about 05:32Z; the post files went up after it.
- Posts: posts/ep187-shopgate.yml, ep188-smartcruise.yml, ep189-dollyzoom.yml (date 2026-12-12, `hold: [en.youtube, ar.youtube, ar.instagram]` (ig.yml ignores holds), `studio: 1`; next: 187 "a car that keeps its distance", 188 "a movie trick that makes you dizzy", 189 "the green circles in the Saudi desert"). post.py --preview: 0 PROBLEM; TikToks "waits (10 posts already queued)" until the catch-up queue drains. Videos and covers copied to the hub's project files (build-it/2026-12-12/).

## Dec 11 2026 (hub midday run, 11:23 PT): 190 the center pivot, 191 the concrete mixer truck, 192 the popcorn bag (STYLE v4, Saudi-dialect Arabic; post Sun Dec 13 PT midday slots; first day of the two-a-day English YouTube test)
- Who: the hub's midday task (HUB NOTES A-F). No subagents. DATES: TODAY = Fri Dec 11 PT (11:25 PT start); Dec 12 is full (184-189), so 190-192 take Sun Dec 13's midday slots: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z), AR 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z). TikTok: EN 20:00Z / 22:00Z Dec 14 / 00:00Z Dec 15 (2 h after 189's 18:00Z), AR 18:30Z / 21:30Z Dec 17 / 00:30Z Dec 18 (3 h after 189's 15:30Z). Every time turned back with `TZ=America/Los_Angeles date -d`.
- Step 0 (tools status run 48859929587; its checkout alone took ~20 min, the repo is big): 41 old November errors as before plus three new: ep141 and ep142 ar.tiktok "potential spam" (15:30Z, 18:30Z Dec 11), ep147 en.tiktok "daily posting limit for this channel has been reached" (06:00Z Dec 11). Requeued 141 -> 02:00Z Dec 12 (scheduled), 147 -> 09:00Z Dec 12 (scheduled); 142 -> 05:00Z Dec 12 was refused "Scheduled posts limit reached" (Buffer's 10) and is retried after the 21:30Z Arabic post leaves the queue (see the end of this entry). yt_desk check: nothing overdue.
- LINEUP: 190-192 re-marked "(taken: hub midday run of 2026-12-11)"; 199 ABS, 200 key finder tag, 201 high-speed hand dryer appended (nine ahead: 193-201). Kit 192 is `popbag` (build 123 already used `popcorn`).
- Scripts: check_plain + check_hook pass (EN 210-217 words; 191's Arabic hook was 5.6 s, rewritten shorter and only that language remade with force). Voices (Miles / Mansour): EN 71.9 / 68.1 / 69.7 s, AR 71.9 / ~68 / 73.8 s.
- Scenes: NEW kit/episodes/hubkit.py = dollyzoom.py's frame made generic (class Build4: ANCH per beat -> T "<beat>_<i>", KEYS, CAP chips, one pic(c, t, ph, a) per beat; sets front/p1-p4/teaser/stat/tag; generic badges, red, spans, shakes, sfx) plus shared drawings mixer_truck, popbag, micro_box, phone_batt (193 can use phone_batt). pivot.py, mixertruck.py, popbag.py are ~250-300 lines each on it. Anchors all found in both languages; panel_check clean (only an "empty" warning on pivot's cta, the truck on a bright sky); sweeps clean; save/restore balanced; covers inside the grid crop.
- Produce: ONE dispatch (run 48863772958, only=ep190-pivot,ep191-mixertruck,ep192-popbag), produce commit 69ff46a3. All six ok, issues [], cover true, -14 LUFS: 190 EN 75.0 / AR 75.0 s, 191 EN 71.2 / AR 70.5 s, 192 EN 72.8 / AR 76.9 s. Mix Whisper diffs only homophones/number formats ("suscepter", "shelled", "pipes"). QA sheets and covers looked at.
- YouTube (HUB NOTE D, test 1, Dec 13 is day 1): 190 and 192 are the day's two strongest: English YouTube through Buffer (youtube: 18:00Z = 10:00 PT and 00:00Z Dec 14 = 16:00 PT), `hold: [ar.youtube, ar.instagram]`, `studio: 1` (desk uploads only the Arabic). 191 is the third: `hold: [en.youtube, ar.youtube, ar.instagram]`, `studio: 1`, NEW `studio_skip: [en]` (scripts/yt_desk.py now drops a held language listed there), so it gets no English YouTube at all. Checked: yt_desk.build_entries() lists ep190-pivot-ar, ep190-pivot-q-ar, ep191-mixertruck-ar, ep192-popbag-ar and no English. The desk rounds must put NO English Studio Short up on Dec 13-16.
- Test 2 (Arabic one-question cut): NEW kit/tools/qcut.py cuts the produced Arabic video into beats (default fix1,fix2,fix3,fix4,reveal, each to the start of the next beat = a sentence end), opens with 0.8 s of the closer picture (the finished build working, no voice), puts the title question on a plate in the foot band for the whole cut, loudnorm -14. ep190-pivot-q-ar.mp4 = 31.4 s, -14.0 LUFS (commit 4f93aef9). posts/ep190-pivot-q.yml: Arabic only, IG 17:00Z Dec 13 (09:00 PT), TikTok 03:30Z Dec 18 (3 h after 192's), YouTube via the desk (hold ar.youtube, studio: 1).
- Test 7 (Instagram Trial Reels): the Meta API DOES allow it: IG User Media (POST /{ig-user-id}/media) takes optional `trial_params` with `graduation_strategy` MANUAL or SS_PERFORMANCE, only with media_type REELS, only on the standard (not resumable) upload (developers.facebook.com, Instagram Platform reference, IG User Media). Not built: for the hub to decide (scripts/ig.py publish() would add trial_params to the container call).
- Videos and covers copied to the hub's project files build-it/2026-12-13/.
- 142 retry (run 48879941525, dispatched 21:33Z after the 21:30Z Arabic TikTok left the queue): `ar tiktok ep142-stethoscope=2026-12-12T05:00:00Z` queued, status scheduled (21:00 PT Fri).

## Dec 11 2026 (hub show run, 13:17 PT): Survival Mode 21 "You vs the Current" (sm21) for Sat Dec 12; the eleventh show episode made only of STYLE v4 builds
- First run of the show task from the hub project ("we make Videos"); the project doc claude/build-it-4-minute-show.md is not reachable there, so this entry is the status row.
  TODAY Fri Dec 11 PT, TOMORROW Sat Dec 12 PT. Hand-off done about 14:05 PT.
- Step 0. Tools status run (21:27Z) refreshed state: no show target queued, nothing failed, nothing requeued. `yt_desk.py check`: nothing overdue; the ledger has all four sm20 uploads (Dec 10, 17:07 to
  18:09 PT). BUT posts/sm20.yml still holds all six targets: sm20's TikTok and Instagram shorts (due Fri Dec 11 10:30 / 12:15 PT) were never released, like sm11 to sm19. Not repaired here.
- TRAP: this run first wrote its files as sm20 because stock.py ran on a stale checkout; sm20 (You vs Almost Nothing) already existed, committed inside e287ddc7. Pull first, then `ls kit/show/specs`.
- Pick: powerline (177), ups (170), fluorescent (175), carbattery (173), all posted by Dec 10, media in media/. Idea: FOUR FIGHTS WITH ELECTRICITY, "No power. No spark. No help." (بدون كهرباء.
  بدون شرارة. بدون مساعدة.), icons bolt/flame/person (no new icon). Worlds THE WIRE / THE DESK / THE CEILING / THE CAR (السلك / المكتب / السقف / السيارة); bosses THE SHOCK / THE BLACKOUT /
  THE HIDDEN LIGHT / THE COLD START (الصدمة / الانقطاع / الضوء الخفي / البرد, short subs under each so no deep tail meets a sub); joke row SHOCKS TAKEN 0 (كم مرة انكهربت؟). Ribbon "أنت ضد التيار"
  is also the idiom "against the current". Shots: powerline 3.2/3.7, ups 3.0/4.5, fluorescent 3.0/6.0, carbattery 2.0/2.8 (same in both languages; from 2 fps strips of 1-7 s).
- Chips only from the builds' scripts: 60 in / 40 in / 2 wires (powerline 5, 12, 4); 15 minutes / 1 switch / 0 gap (ups 7, 9, 12); 1938 / 2027 / 1 ballast (fluorescent 5, 12); 6 cells / 12.6 V / <3%
  (carbattery 5, 9). YouTube and posts texts use the same facts.
- Voices: one voice.yml run (48879366763), no retakes. Whisper small: EN 3/145 word differences (one/two/three as digits); AR weak lines none.
- Cuts: EN full 4:59.7, AR full 5:10.8 (chapters EN 0:00 0:11 1:20 2:24 3:30 4:39, AR 0:00 0:13 1:20 2:26 3:38 4:48), EN short 1:30.7, AR short 1:31.7; all -14.0 LUFS.
  **NEW TRAP: the English full cut's QA said true peak +0.3 dBFS although mix.wav peaks at -2.2**: AAC overshoot on the "No power" slam at 0.397 s. Fixed by re-encoding only the audio of the final file
  (`-c:v copy`, mix.wav through `alimiter=limit=0.7:attack=1:release=50:level=0`, aac 192k, -aac_pns 0 -aac_tns 0): -14.0 LUFS, -2.4 dBFS. Check the QA line of every cut, not only the audio step's line.
  Looked at: four stills sheets, contact sheets every 6 s (full) and 3 s (short) of the final files, both thumbnails; all four decode end to end.
- Hand-off: media/sm21-en.mp4 + media/sm21-ar.mp4, posts/sm21.yml (ALL six targets on hold; EN at 20:15Z = 12:15 PT, AR at 18:30Z = 10:30 PT Sat Dec 12), kit/show/youtube/sm21.yml (date 2026-12-12).
  handoff.py: AR full 09:00, EN full 10:00, AR short 10:30, EN short 12:15 PT Sat Dec 12; `show` branch holds sheet.json 200 and the fixed EN full (56,133,830 bytes). YouTube: the hub's desk rounds (17:05, 21:50 PT).
- Next: runs of Dec 12 to 17 make NO episode (test 8, weekly week); the Dec 18 run makes one posting Sat Dec 19. Leftovers with media: fanswitch, freezerburn, studfinder, rustspray, webcam, autofocus,
  greenwave, sonar, rangehood, tuningfork, swampcooler, doorcloser, container, plus 178 to 185 once posted.

## Dec 12 2026 (hub midday run, 11:23 PT): 193 the battery gauge, 194 the shelf label, 195 the mirage (STYLE v4; post Mon Dec 14 PT midday slots; day 2 of the two-a-day English YouTube test)
- Who: the hub's midday task (HUB NOTES A-G). No subagents. DATES: TODAY = Sat Dec 12 PT (11:24 start). Sun Dec 13's evening slots are NOT free for a set of three: 190-q's Arabic Instagram holds 09:00 PT, so the first day with three free slots is Mon Dec 14 (midday slots): EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z), AR 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z). TikTok: EN 02:00Z / 04:00Z / 06:00Z Dec 15 (2 h after 192's); AR 15:30Z / 18:30Z / 21:30Z Dec 18, then 195-q at 00:30Z Dec 19. Every time turned back with `TZ=America/Los_Angeles date -d`.
- Step 0 (tools status run 49015952462, fast today): 41 old November errors as before plus three Arabic TikTok "potential spam" refusals: ep141 (its second, 02:00Z Dec 12), ep149 (15:30Z), ep150 (18:30Z). The Arabic TikTok grid is full every 3 h through 03:30Z Dec 18 (catch-up 151-189 + 190-192 + 190-q), so no 2-hour gap exists before that: requeued after it (run 49016692756): 149 -> 06:30Z Dec 18 (scheduled); 150 -> 09:30Z and 141 -> 12:30Z Dec 18 refused "Scheduled posts limit reached" (Buffer's 10), retried later (see the end of this entry). yt_desk check: nothing overdue.
- LINEUP: 193-195 marked "(taken: hub midday run of 2026-12-12)"; 202 induction stove, 203 tire pressure light, 204 QR code appended (nine ahead: 196-204).
- Scripts: check_plain + check_hook pass (EN 218-230 words; hooks with no comma). Voices (Miles / Mansour, one voice.yml run per kit, no retakes): EN 70.3 / 73.7 / 68.5 s, AR 73.9 / 74.2 / 71.0 s. Whisper small: EN only number formats and homophones ("a count" -> "account", "a ray" -> "an array"); AR weak lines none.
- Scenes on hubkit.Build4: battgauge.py (cell, chip, needle meter, laptop report bars; phone_batt), shelflabel.py (e-paper label with flip and address badge, shelf row, radio waves, store monitor), mirage.py (road in perspective, rippling sky puddle, side cut with the hot layer and a bent ray to an eye; car_side from carbattery). Anchors all found in both languages; sweeps clean; save/restore balanced; covers inside the grid crop (shelf label's closer is ONE bigger shelf: two shelves put tags on the lower boxes).
- TRAP: Arabic stat values with Arabic-Indic digits ("٣٢٦٤٠") render reversed; use Latin digits with Arabic words ("32 ألف", "55%") like the earlier builds.
- Produce: ONE dispatch (run 49020257357), collect commit 284e610f. All six ok, issues [], cover true, -14 LUFS: 193 EN 73.4 / AR 77.0 s, 194 EN 76.8 / AR 77.3 s, 195 EN 71.6 / AR 74.1 s. Media store steps (PR 9) green: six videos in release hub-media-build-it-2026-12. Mix Whisper: only number formats/homophones. QA sheets and covers looked at.
- YouTube (HUB NOTE D, test 1 day 2 = Dec 14): 193 and 195 are the two strongest: English YouTube through Buffer at 18:10Z (10:10 PT) and 00:10Z Dec 15 (16:10 PT), 10 min past 24 h after Dec 13's two; `hold: [ar.youtube, ar.instagram]`, `studio: 1`. 194 is the third: `hold: [en.youtube, ar.youtube, ar.instagram]`, `studio: 1`, `studio_skip: [en]`. Checked: yt_desk.build_entries() lists only the Arabic of 193-195 and 195-q.
- Test 2: qcut.py mirage ep195-mirage "ليش الشارع الحار يبان مبلول؟" -> media/ep195-mirage-q-ar.mp4, 31.5 s (fix1-4 + reveal). posts/ep195-mirage-q.yml: Arabic only, IG 17:00Z Dec 14 (09:00 PT), TikTok 00:30Z Dec 19, YouTube via the desk.
- Videos and covers copied to the hub's project files build-it/2026-12-14/.
- Requeue retry 21:32Z (after 151's 21:30Z Arabic TikTok left the queue): ep150 -> 09:30Z Dec 18 scheduled; ep141 (refused twice) still blocked by Buffer's 10-post queue: the next run retries it at 12:30Z Dec 18 or later.

## Dec 13 2026 (hub midday run, 11:23 PT): 196 the barcode, 197 the automatic door, 198 the forehead (infrared) thermometer (STYLE v4; post Tue Dec 15 PT midday slots; day 3 of the two-a-day English YouTube test)
- Who: the hub's midday task (HUB NOTES A-G). No subagents. DATES: TODAY = Sun Dec 13 PT (11:24 start). Mon Dec 14's evening slots are not free for a set of three (195-q's Arabic IG holds 09:00 PT), so 196-198 take Tue Dec 15's midday slots: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z), AR 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z). TikTok: EN 08:00Z / 10:00Z / 12:00Z Dec 15 (2 h after 195's); AR 09:30Z / 12:30Z / 15:30Z Dec 19, 197-q 18:30Z Dec 19 (03:30Z and 06:30Z Dec 19 are kept for the 157/158 requeues). Every time turned back with `TZ=America/Los_Angeles date -d`.
- Step 0 (status run 49153067432): everything due today sent (EN TikToks 171-177, AR TikToks 154-156, 190's English YouTube Short via Buffer at 10:03 PT). New Arabic TikTok "potential spam" refusals: ep157 (15:30Z) and ep158 (18:30Z). 141 requeued to 12:30Z Dec 18 (run 49153854472). 157/158: Buffer's Arabic queue was at 10, retried after 159's 21:30Z post left it (see the end of this entry). yt_desk check: nothing overdue.
- LINEUP: 196-198 marked "(taken: hub midday run of 2026-12-13)"; 205 parking sensor, 206 rice cooker, 207 step counter appended (nine ahead: 199-207).
- Scripts: check_plain + check_hook pass. FIRST DRAFTS RAN LONG: 229-237 "tool words" gave voices the job sped up to exactly 75.0 / 77.0 s (tempo x1.03-1.05, video ~78.1 / 80.1 s, Arabic over the 80 s gate). Cut autodoor/irthermo to 211/212 EN and 146/142 AR words and remade with force (only changed lines charged). Final voices EN 72.6 / 72.6 / 73.0 s, AR 75.3 / 72.5 / 74.7 s. Aim at about 215 EN words and 145 AR words (Miles ~2.9 w/s, Mansour ~1.95 w/s).
- Whisper small (local; the sherpa model had to be downloaded again to /home/claude/tts/asr, 639 MB from the k2-fsa release): EN only homophones/number formats; AR weak line 12 of barcode ("انقرا بالباركود" heard as "انطرق") rewritten "أول باركود قراه كاشير كان على علبة علك" and remade (30% after, the rest is the year in digits).
- Scenes on hubkit.Build4: barcode.py (real UPC-A modules from "012345678905", gum pack, scanner, light wave the sensor sees, module ruler, smudge + check digit, price list vs contacts), autodoor.py (shop front with sliding glass doors + sensor box, radio rings, infrared curtain, weight mat; walker, grandma from escalator.py, cat and bat from autofocus.py, flame from doorcloser.py), irthermo.py (forehead gun, face_puff head with heat rings, lens + detector cut, shiny vs dull blocks, distance circle, tea). TRAP: a Build4 subclass must not define a method named `bg` (base uses it with another signature): call it _bgr. Anchors all found in both languages; sweeps clean; save/restore balanced; panel_check clean after fixes; covers inside the grid crop.
- Produce: ONE dispatch (run 49157440895), collect commit 28b59ab0. All six ok, issues [], cover true, -14 LUFS: 196 EN 75.7 / AR 78.4 s, 197 EN 75.7 / AR 75.6 s, 198 EN 76.1 / AR 77.8 s. Media store steps green, 6 stored. QA sheets and covers looked at.
- YouTube (HUB NOTE D, test 1 day 3 = Dec 15): 196 barcode and 198 thermometer are the two strongest: English YouTube through Buffer at 18:20Z (10:20 PT) and 00:20Z Dec 16 (16:20 PT), 10 min past 24 h after Dec 14's two; `hold: [ar.youtube, ar.instagram]`, `studio: 1`. 197 is the third: `hold: [en.youtube, ar.youtube, ar.instagram]`, `studio: 1`, `studio_skip: [en]`.
- Test 2: qcut.py autodoor ep197-autodoor "كيف باب المحل يعرف إنك جاي؟" -> media/ep197-autodoor-q-ar.mp4, 31.3 s. posts/ep197-autodoor-q.yml: Arabic only, IG 17:00Z Dec 15 (09:00 PT), TikTok 18:30Z Dec 19, YouTube via the desk.
- Videos and covers copied to the hub's project files build-it/2026-12-15/.
- NEXT RUN (Mon Dec 14): builds 199-201 (198 promises 199 ABS). Tue Dec 15 evening is blocked by 197-q's IG at 09:00 PT, so the first free day is Wed Dec 16 (midday slots). Test 1 day 4 (last) = Dec 16. TikTok after EN 12:00Z Dec 15, AR 18:30Z Dec 19.
- 157 retry (run 49166835235, 21:35Z): refused "Scheduled posts limit reached" (the post runs keep the Arabic queue topped up at 10 with the catch-up 160-176). 157 and 158 stay "error": the next run requeues them at 03:30Z and 06:30Z Dec 19 (kept free) once the queue has room.

## Dec 14 2026 (hub midday run, 11:23 PT): 199 anti-lock brakes (ABS), 200 the key finder tag, 201 the jet hand dryer (STYLE v4; post Wed Dec 16 PT midday slots; day 4, the last, of the two-a-day English YouTube test)
- Who: the hub's midday task (HUB NOTES A-G). No subagents. DATES: TODAY = Mon Dec 14 PT (11:24 start). Tue Dec 15's evening is blocked by 197-q's Arabic IG at 09:00 PT, so 199-201 take Wed Dec 16's midday slots: EN 06:00 / 08:30 / 11:00 PT (14:00Z / 16:30Z / 19:00Z), AR 00:00 / 03:00 / 06:00 PT (08:00Z / 11:00Z / 14:00Z). TikTok: EN 14:00Z / 16:00Z / 18:00Z Dec 15 (2 h after 198's); AR 21:30Z Dec 19, 00:30Z / 03:30Z Dec 20, 200-q 06:30Z Dec 20. Every time turned back with `TZ=America/Los_Angeles date -d`.
- Step 0 (status run 49372307419): everything due today sent (19 posts since 00:00 PT; 193's English Short via Buffer at 10:11 PT, https://www.youtube.com/shorts/pubZx_VdiZo). New Arabic TikTok "error": ep165 (15:30Z) and ep166 (18:30Z Dec 14), plus 157/158 still waiting. Buffer's Arabic queue sat at 10 (catch-up 167-173 + 149/150/141). Plan: 157 -> 03:30Z Dec 19, 158 -> 06:30Z Dec 19 (kept free), 165 -> 09:30Z Dec 20, 166 -> 12:30Z Dec 20 (after 200-q). yt_desk check: see the end of this entry.
- LINEUP: 199-201 marked "(taken: hub midday run of 2026-12-14)"; 208 contactless card tap, 209 glow stick, 210 windshield rain sensor appended (nine ahead: 202-210).
- Facts (searched Dec 14): HowStuffWorks ABS (speed sensors, pump, valves, controller; "up to 15 times per second"; the pulsing comes from the valves); Chipolo guide (Bluetooth ~90 m, CR2032, ~1 year), Samsung Insights on UWB (time of flight, angle of arrival), arXiv 2106.00217 (crowdsourced finder networks); Wikipedia "Dyson Airblade" (a thin sheet of unheated air as a squeegee instead of heat; ~10 s), Mitsubishi Electric Canada (382 km/h, two sensors). No brands named on screen or in the scripts.
- Scripts: check_plain + check_hook pass (EN 218-224 words, AR 136-146). Voices (one voice.yml run per kit, no retakes): EN 70.5 / 67.9 / 72.8 s, AR 74.7 / 70.6 / 75.5 s. Whisper small: EN only homophones/number formats ("breaks" for "brakes", "keyfinder", "380"); check_ar_voice: no weak line.
- Scenes on hubkit.Build4: abs.py (wet road + carbattery.car_side, brake pedal with shoe that shakes, differential.car_top sliding with the lock, toothed wheel + sensor, four-light brake computer, brake-line diagram with valve gate, pump loop and gauge), keytag.py (sofa, keys + round tag, phone with finder arrow and distance, map card, timed blink, two antennas), handdryer.py (wall jet dryer with slot and two sensor lights, downward hands, warm-air dryer, air blade, window wiper, slit cut). TIP: setup on this box needed `apt-get update` before `apt-get install libegl1 libgl1`. v2_check works with a fake voice before the voices exist: scenes can be drawn and looked at while voice.yml runs. Anchors all found in both languages; save/restore balanced; covers inside the grid crop.
- Produce: ONE dispatch (run 49378509666), collect commit 33fc639a. All six ok, issues [], cover true, -14 LUFS: 199 EN 73.6 / AR 77.8 s, 200 EN 71.0 / AR 73.7 s, 201 EN 75.9 / AR 78.6 s. Media store steps 5 and 8 green. QA sheets and covers looked at.
- YouTube (HUB NOTE D, test 1 day 4 = Dec 16, the last day): 199 ABS and 200 key finder are the two strongest: English YouTube through Buffer at 18:30Z (10:30 PT) and 00:30Z Dec 17 (16:30 PT); `hold: [ar.youtube, ar.instagram]`, `studio: 1`. 201 is the third: `hold: [en.youtube, ar.youtube, ar.instagram]`, `studio: 1`, `studio_skip: [en]`. From the Dec 15 run on (builds posting Dec 17+) the test is over: back to all YouTube held + `studio: 1` (desk.yml verified: true) unless the hub says otherwise.
- Test 2: qcut.py keytag ep200-keytag "كيف قطعة صغيرة تلقى مفاتيحك؟" beats=fix1,fix2,break3,fix3,fix4,reveal -> 34.3 s (the default five beats gave 29.6 s, under the 30-35 s aim), -14.1 LUFS. posts/ep200-keytag-q.yml: Arabic only, IG 17:00Z Dec 16 (09:00 PT), TikTok 06:30Z Dec 20, YouTube via the desk. Committed by hand (079d02ee), so it is not in the media store.
- Videos and covers copied to the hub's project files build-it/2026-12-16/. Pages run 49402626413 on c1599352 (after the produce commit) ended in success at about 22:08Z; the post files went up after it. yt_desk check: nothing overdue; build_entries() lists only ep199-abs-ar, ep200-keytag-ar, ep200-keytag-q-ar, ep201-handdryer-ar.
- Requeues: 157 -> 03:30Z Dec 19 scheduled (run 49398054944, right after 167's 21:30Z post left the queue). 158 -> 06:30Z Dec 19 refused "Scheduled posts limit reached" (the post run refilled the queue to 10 within minutes). 158 (06:30Z Dec 19), 165 (09:30Z Dec 20) and 166 (12:30Z Dec 20) stay "error" with those slots kept free: the next run requeues them when the queue has room (the next Arabic post leaves at 00:30Z Dec 15).
- NEXT RUN (Tue Dec 15): builds 202-204 (201 promises 202 induction stove). Wed Dec 16 evening is blocked by 200-q's IG at 09:00 PT, so the first free day is Thu Dec 17 (midday slots). Arabic test 2 runs to builds posting Dec 19. TikTok after EN 18:00Z Dec 15, AR after 12:30Z Dec 20 (09:30Z and 12:30Z Dec 20 are kept for 165/166).

## Dec 18 2026 (hub show run, 13:22 PT): Survival Mode 22 "You vs the Supermarket" (sm22) for Sat Dec 19; the one episode of test 8's weekly week
- Status row (the project doc is not reachable from the hub). TODAY Fri Dec 18 PT, TOMORROW Sat Dec 19 PT. Hand-off done about 13:55 PT.
- Step 0: tools status run 50391701236. Failed show target: sm21 ar.tiktok (error, due 19:24Z Dec 16) -> requeued once to 06:30Z Dec 20 (22:30 PT Sat Dec 19; run 50392518296, scheduled).
  Old sm03/sm04 Arabic TikTok errors left alone as before. yt_desk check: nothing overdue. The Arabic TikTok queue holds 10 (09:30Z Dec 19 to 03:30Z Dec 20, 3 h grid).
- Pick: autodoor (197), shelflabel (194), barcode (196), shopgate (187), all posted by Dec 17. Idea: ONE SHOP, in at the door, along the shelf, pay at the till, out the gate.
  "No staff. No cables. No help." (بدون موظفين. بدون أسلاك. بدون مساعدة.), icons person/bolt/hand, ribbon icon card. Bosses THE CLOSED DOOR / THE OLD PRICE / THE SMUDGE / THE BEEP
  (الباب المسكّر / السعر القديم / الرقم الغلط / الصفارة); joke row WRONG PRICES 0 (كم سعر غلط؟). Shots 2.3 / 1.5 / 2.0 / 4.0 s. Other free shop build: selfcheckout (179).
- Chips from the builds' scripts only (2000 years doors by fire, 2 eyes, 1 mat; 32,000+ tags, 1 price typed once, 0 power to hold; 1974 gum, 1-4 steps, 1 check digit; 8M rings/s, 1964, 0 batteries).
- Voices: one voice.yml run (50391998923), no retakes. Whisper small: EN 4/169 (digits only), AR weak lines none.
- Cuts: EN full 5:13.0, AR full 5:20.2 (chapters EN 0:00 0:12 1:21 2:32 3:43 4:50, AR 0:00 0:14 1:22 2:33 3:45 4:57), EN short 1:32.0, AR short 1:34.1; all -14 LUFS, TP -2.1 to -2.5 dBFS.
  Looked at both stills sheets, contact sheets of the final files and both thumbnails; all four decode end to end.
- Hand-off: media/sm22-en.mp4 + media/sm22-ar.mp4, posts/sm22.yml (ALL six on hold; EN 20:15Z = 12:15 PT; AR 19:30Z = 11:30 PT, NOT 10:30, because ep197-autodoor-q's Arabic TikTok
  holds 18:30Z Dec 19 and level 1 is the same door build), kit/show/youtube/sm22.yml (date 2026-12-19). handoff.py: AR full 09:00, EN full 10:00, AR short 10:30, EN short 12:15 PT;
  `show` branch sheet.json 200, full cuts 200. YouTube: the hub's desk round 17:05 PT (21:50 PT backup).
- TRAPS: in this sparse clone `git pull` removes media/ files after the commit: copy the shorts back before handoff.py. Do not run scripts/post.py locally (it rewrites state/last-run.md).
- Next: the Dec 19 run goes back to daily unless the hub changes the show note. Build-It's daily style changed on Dec 17 (Ahmad dropped the races); the show still cuts the old v4 builds.
