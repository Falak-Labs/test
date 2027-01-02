# Yallah Say on YouTube

YouTube goes up through YouTube Studio in the owner's Chrome (YOUTUBE_STUDIO_UPLOAD.md), not through Buffer.
Channels: Yallah Say MA @YallahSayMa (UC_c7QhlukkSAR-qHKeSvkPA), Yallah Say PS @YallahSay-Pa (UCXJLd8EVa_XOLnQwnfxtoxw).
- The owner renamed the Palestinian channel on Nov 21 2026 (evening, Pacific): it was "Yalla Say" with the handle
  @YallaSayPa. Its Instagram and TikTok are yallahsaypa, so YouTube now differs only by the hyphen.
- In Studio the two channels are now both called "Yallah Say" and differ only by the flag: tell them apart by the
  channel ID in the address or by the handle, never by the name alone.
- In captions write the YouTube handle without "@" (YallahSay-Pa): on Instagram "@YallahSay-Pa" would link another
  account. Episode 1's Palestinian captions on Instagram and TikTok went out with the old spelling, YallaSayPa.
- YouTube's link preview (oembed) still showed the old name and handle 90 minutes after the change.

## Uploads
- ep01 ma: public since 2026-11-22 02:42 UTC, https://youtube.com/shorts/N8ALrGF-4W0
  (Short, 1:34, category Education, language Arabic, not made for kids, AI question answered No; checks: no issues).
- ep01 pa: public since 2026-11-22 03:05 UTC, https://www.youtube.com/shorts/gwbWb56Hdfo. It went up through
  Buffer (the owner connected YouTube in the Palestinian Buffer account at about 02:50 UTC), because Studio refused the
  same file twice (02:39 and 02:51 UTC): "Daily upload limit reached. Upload more videos daily after a one-time
  verification or wait 24 hours." So on this channel Studio uploads wait for the owner's verification, while Buffer's
  upload worked. Buffer's free plan sends only a couple of YouTube posts a day and no long videos.

## Feature eligibility (Studio > Settings > Channel), read 2026-11-22
- Yallah Say MA: Standard, Intermediate and Advanced are all Enabled.
- Yallah Say PS: Standard Enabled; Intermediate and Advanced only "Eligible". Advanced is what gives "increased daily
  video uploads" and "eligibility to apply for monetization". Only the owner can do that verification.

## Nov 22 2026 uploads (all public, through Studio; uploaded private first, then made public after YouTube's checks)
- Shorts, lessons 4-6. ma: 8byi4cMX_e4 (ep04), U943H7A5JFE (ep05), ULaVuOqQkJA (ep06). pa: 8ieOrmdPHkc, X9VH1wgLALs, Od1RqWcZcvo.
- Long videos (about 4:30, 16:9, the three Shorts of the day joined over a blurred background): "day 1" = lessons 1-3, "day 2" = lessons 4-6.
  ma: ZDxMPceOSA0 is pa day 1; ma day 1 EhVkwfbWDjQ, ma day 2 -MKXTwc9m2k; pa day 1 ZDxMPceOSA0, pa day 2 6j380VBMtUs.
- Day 3 long videos (lessons 7-9) are on the yallah-media branch as yallah-say-ma-long3.mp4 and yallah-say-pa-long3.mp4, not uploaded yet.
- YouTube's checks take 5 to 10 minutes per video: publishing sooner gives a warning about limited visibility. Upload as private, switch to public later.
- Studio's /video/<id>/edit page works for either channel while the login holds both.
- post_due.py retries a YouTube target that failed on Buffer's 2-a-day limit: if the same Short was already uploaded through Studio, mark that target "sent" in yallah/state/<ep>.json first, or it is sent twice.

## Nov 23 2026 Studio uploads (public)
- Lesson 8 Shorts: ma OYWA0c4VJIE, pa Gooo8hf08RE. Day 3 long videos (lessons 7-9): ma uoOwQWs9dOs, pa hINsQYS3Sno.
- Views at 3:30 pm PT: ma Shorts 0-9 each (lesson 1 9, lesson 2 8), pa Shorts 0-7 (lesson 1 7); long videos 0-5. Too few to compare hooks yet.

## Scheduled in Studio on Nov 24 2026 (after midnight PT), all public at the time shown (Pacific)
- ma: lesson 11 Xb2Ew_9TTXY (Nov 24 10:30), Day 4 long p_2xLuhKQ-U (Nov 24 9:00), lesson 14 1BMdIM75PPM (Nov 25 10:30), Day 5 long SlgszQC2q7A (Nov 25 9:00)
- pa: lesson 11 OEIbGzEoxxs (Nov 24 8:00), Day 4 long ii59C4ub3yA (Nov 24 7:00), lesson 14 APHo-HcQ8iw (Nov 25 8:00), Day 5 long H5U64SJvQGY (Nov 25 7:00)
- Long videos from Day 4 on: the day's three Shorts, then a review round (the three quizzes), about 4:45, 16:9.
- How to schedule in Studio: Visibility step, expand "Schedule", set the date (date picker input, Enter, Escape) BEFORE the time
  (setting the date resets the time), wait for "Checks complete", then press Schedule; it may need a second press. Times are Pacific.

## Nov 25 2026 (evening PT run)
- Buffer's YouTube posts for lesson 10 failed on both channels ("daily posting limit for this channel"): the Studio uploads made the
  night before counted toward YouTube's daily upload limit. Lesson 10 went up through Studio instead: ma Z5EjxPUwuyU, pa 2-12dPCn48E.
- From lesson 16 on, every YouTube Short and long video is scheduled in Studio; Buffer does Instagram and TikTok only.
- Scheduled for Nov 26: ma lesson 16 2fEgU6ZJKWY (5:00), 17 iA73cD7OqeI (10:30), 18 8jwfWuYlbpA (13:30), Day 6 long NqrdCmu1h3Q (9:00);
  pa lesson 16 ZDXLm0lbKWc (3:30), 17 7ZvMiqecuhA (8:00), 18 r2nvZojjI7M (11:00), Day 6 long NHjjokhxXI8 (7:00). Pacific times.
- Lessons 13 and 15 YouTube are still with Buffer (Nov 25); if they fail, upload them through Studio.

## Nov 25-26 2026 (night PT run): scheduled for Nov 27 in Studio (Pacific times)
- ma: lesson 19 co1yE2CXTLY (5:00), 20 TvjmxJv0ZSw (10:30), 21 Lpi-RYzudYM (13:30), Day 7 long DOmpvlih_EE (9:00)
- pa: lesson 19 Xh7cWEub-rs (3:30), 20 uzNLFwiglfY (8:00), 21 mRzfOgP9I6c (11:00), Day 7 long 47V5ZPDiwv0 (7:00)
- Lessons 13 and 15 went public through Buffer on both channels (checked in Studio), so no Studio re-upload was needed.
- Studio was left on The Dark Told Me AR.

## Nov 26 2026 (night PT run): scheduled for Nov 28 in Studio (Pacific times)
- ma: lesson 22 jbWW8pNj8Ho (5:00), 23 eZJo1WJ8ojI (10:30), 24 _PmE1buPxI4 (13:30), Day 8 long pmSaLfllJ0o (9:00)
- pa: lesson 22 AHoR31tvEtA (3:30), 23 lEvuQuKw80Q (8:00), 24 5C6FlPpzKdU (11:00), Day 8 long Pt1KuXO2bCs (7:00)
- Long videos are now built with yallah/kit/tools/mklong.py (same layout as Days 4-7).
- yallah/config.json buffer_limits.youtube is 0, so plan_day.py sends every YouTube post to Studio by itself.
- Studio was left on The Dark Told Me (where it was at the start of the run).

## Nov 27 2026 (night PT run): scheduled for Nov 29 in Studio (Pacific times)
- ma: lesson 25 EvS25CSdX8g (5:00), 26 s8iCf2JeRoA (10:30), 27 m72ngOlz2oQ (13:30), Day 9 long gwsuAgTITlE (9:00)
- pa: lesson 25 y16KtJsuLok (3:30), 26 AwURjZwmDzs (8:00), 27 durYvnau_Xc (11:00), Day 9 long Eb6TBvZnmRI (7:00)
- Lesson 27's hard word changed from Ambulance to Emergency: the Moroccan teacher voice could not say "Ambulance" even as a whole word.
- Studio was left on The Dark Told Me (where it was at the start of the run).

## Nov 28 2026 (night PT run): scheduled for Nov 30 in Studio (Pacific times)
- ma: lesson 28 Qe2kZ-nsGs8 (5:00), 29 uzWYriC8Nwc (10:30), 30 4lkQ6XXJg7g (13:30), Day 10 long sjQkld3s96A (9:00)
- pa: lesson 28 4ZxP-2YUny0 (3:30), 29 a64hgh06VQE (8:00), 30 -PH8GCixzJE (11:00), Day 10 long TDNrUDpxVWg (7:00)
- Lesson 28: both teachers said "Iceland" for Island, fixed with teacher_says "Eyeland".
- Studio was left on The Dark Told Me (where it was at the start of the run).

## Nov 29 2026 (night PT run): scheduled for Dec 1 in Studio (Pacific times)
- New: every video now opens with the hook card (the question, the word with its trap marked, "stay to the end"): lessons 31-33 are the first. The owner said on Nov 29 to go back to this classroom style, better, with a hook.
- ma: lesson 31 tBA2l6asCUo (5:00), 32 dHNkz5p_Y0Y (10:30), 33 Bv4MWp3IVIA (13:30), Day 11 long P9syEp25ehY (9:00)
- pa: lesson 31 0uBLq_NGfQw (3:30), 32 qfKTuizuoOk (8:00), 33 bSmbFToXtM8 (11:00), Day 11 long V1lX3hXO7Tg (7:00)
- Studio shows each as Scheduled for Dec 1. To schedule a date later than tomorrow: set the date in the picker (input, Enter, Escape) before the time; the first press of Schedule shows "still checking" - click "Got it" and press Schedule again.
- Studio was switched back to The Dark Told Me (UCXm0SVD8jw0hv7dhL2KsjXA).

## Dec 1 2026 (night PT run): scheduled for Dec 2 in Studio (Pacific times)
- Lessons 34 Stomach, 35 Chocolate, 36 Receipt; hook styles varied (a letter that is not said; syllables on paper vs said).
- ma: lesson 34 z02jlQyUg4s (5:00), 35 _FofC0XtzIw (10:30), 36 boHpUh99t94 (13:30), Day 12 long dkXzHhudhnA (9:00)
- pa: lesson 34 xOYMDl6F7Qo (3:30), 35 lo_N36QTrGI (8:00), 36 smUSxRac-yI (11:00), Day 12 long fRm6tt86dws (7:00)
- Lessons 34 and 36 needed accept_takes (short kid takes under the ding; heard whole). Lesson 35 parts fixed to Choco+late (board had shown "Choclate").
- gh workflow run fails (GraphQL blocked): dispatch with gh api -X POST repos/Falak-Labs/test/actions/workflows/<file>/dispatches -f ref=main -f inputs[...]=...
- In Studio batches: wait 1 s after opening the date picker and after typing "Arabic" in the language list, or the date/language does not take.
- Studio was switched back to The Dark Told Me (UCXm0SVD8jw0hv7dhL2KsjXA).

## Dec 3 (Day 13, lessons 37-39: Wednesday, Salmon, Answer) - scheduled Dec 2
- ma: 37 8m4y_42YiWw (5:00), 38 qFcBK5qTJbc (10:30), 39 DooWQoRXwGY (13:30), long IsfXSP952O4 (9:00)
- pa: 37 xuOXMNZSTac (3:30), 38 csrQTJQT8XI (8:00), 39 PDOmdK2Q8_c (11:00), long HSpUa6r5fqM (7:00). Pacific times.
- Dec 1 videos (ma and pa) confirmed public. Day 13 long titles use the "🇲🇦/🇵🇸 الدرس 37-39 | ..." form.

## Day 14 (Dec 4) — scheduled, lessons 40–42 (Island / Vegetable / Business)
- ma: 40 Bub2IIj7ha0 (5:00), 41 sDWJNaHbkdk (10:30), 42 eeXdH3d6zgw (13:30), long e4FyccolMs4 (9:00)
- pa: 40 B0zeofu48jI (3:30), 41 tKNgQoaTpjA (8:00), 42 k-DbtZPybXs (11:00), long q8CFZ-YKzA0 (7:00)
- Dec 2 videos verified Public on both channels (Shorts + longs).
- Note: pa40 teacher whole word fixed via word.teacher_says "Eyeland".

## Day 15 (Dec 5) — scheduled, lessons 43–45 (Castle / Biscuit / Guitar)
- ma: 43 mSeGkdAfOw0 (5:00), 44 okOtnygxuQc (10:30), 45 pgsOuoC7O0M (13:30), long weoOvLT-EA0 (9:00)
- pa: 43 RRkroMo5bys (3:30), 44 P0zkXLpS82g (8:00), 45 JHM4nx_GL3s (11:00), long RfVq1_dYc9g (7:00)
- Dec 3 videos verified Public on both channels (Shorts + longs).
- Notes: ep44 phrases changed (Is it hot? / I love it!) after the produce check failed on kids takes; produce jobs sometimes hang in "Tools and fonts" (cancel and re-dispatch that dialect only). Studio window may be wide (1512x811): date (430,560), time (584,560), heading click (384,218).

## Day 16 (Dec 6) — scheduled, lessons 46–48 (Muscle / Often / Neighbour)
- ma: 46 cZ-hn7HixN4 (5:00), 47 TPnBIos6TwE (10:30), 48 WfkcZyVawvY (13:30), long oUlVDnC09sw (9:00)
- pa: 46 3CnTcDyXZB0 (3:30), 47 oEaNCPLENhI (8:00), 48 nLtQcw5e4iI (11:00), long eEM8SlZBg4o (7:00)
- Dec 4 videos verified Public on both channels (Shorts + longs).
- Notes: Cupboard replaced by Often (kids' voice said "Covered"); ma/pa produce jobs finished in ~9 min this time; use /tmp/gen16.py as the lesson generator template.

## Day 17 (Dec 7) — scheduled, lessons 49–51 (Sandwich / Autumn / Machine)
- ma: 49 Lb0z9NirdXM (5:00), 50 s5cb8827rk0 (10:30), 51 Cuml9SJ0kg0 (13:30), long _wSkZ0HFzSI (9:00)
- pa: 49 e8YAD76OErs (3:30), 50 cyw1L72-p7c (8:00), 51 P_hBYkZ1Wkg (11:00), long aTGbdyJSNaA (7:00)
- Dec 5 videos verified Public on both channels (Shorts + longs).
- Notes: Studio calendar picker works better than typing the date: click date field, then click the day cell (Dec 7 at (408,349) in upload dialog for Shorts). Long videos show "Set as Premiere" so the layout shifts; upload them, then fix date/time on the /video/<id>/edit page (visibility box). Window height varies (813 or 757): screenshot before clicking. Disk /tmp is tight (~1 GB free); delete /tmp/dl* after use. Produce run can get cancelled on a triple dispatch: re-dispatch the missing lesson. Generator template: /tmp/gen17.py.

## Day 18 (Dec 8) — scheduled, lessons 52–54 (Library / Scissors / Listen)
- ma: 52 8TbnlOD7IgU (5:00), 53 LyZomyzI_78 (10:30), 54 VrRwNhnqWPc (13:30), long svZSaLmj-gE (9:00)
- pa: 52 folG1BubNmM (3:30), 53 PTaUOHMw7qA (8:00), 54 ouA8Z3ma2jI (11:00), long PUo8MH2I9sQ (7:00)
- Dec 6 videos verified Public on both channels (Shorts + longs).
- Notes: calendar cell click works for Shorts in the upload dialog: click date field (430,562), then the day cell (Dec 8 at (446,350) when Studio's today is Dec 6; screenshot first). Longs: upload, then fix date/time on /video/<id>/edit (date (1020,546), calendar day cell, time (1175,546), Done (1470,705), Save (1272,99)). Disk was full once: deleted old /tmp/mb clone; keep /tmp/v2t and /tmp/sherpa-onnx-whisper-files-0. Produce run for 53 got cancelled again (re-dispatch alone). Generator template: /tmp/gen18.py.

## Day 19 (Dec 9) — scheduled, lessons 55–57 (Garage / Giraffe / Pizza)
- ma: 55 w-7ECSrfFwU (5:00), 56 HQKIoZqdWYs (10:30), 57 ccvjwVAg0YA (13:30), long AgVFhpw36M4 (9:00)
- pa: 55/56/57 uploaded 3:30 / 8:00 / 11:00 (ids not recorded), long vAP_ezqAcp8 (7:00)
- Dec 7 videos verified Public on both channels.
- Notes: kids phrase tweaks (55 "It is very big.", 57 "Yummy!") after take-not-intact failures. Window now 1568x765 frame: Shorts dialog date (515,458), time (645,458), heading click (800,180), Dec 9 cell (558,286) when Studio's today is Dec 7/8 (screenshot first). Edit page (longs / fixes): date field (912,575) or (912,608), Dec 9 cell (956,402) or (956,435), time (1040,575/608), Done (1279,705), Save (1038,81). A calendar click can miss: always verify "will be set to" text; ma-56 and ma-57 needed fixing on the edit page. Studio may briefly say "no permission": wait and retry. pa channel id is UCXJLd8EVa_XOLnQwnfxtoxw. Generator template: /tmp/gen19.py.

## Day 20 (Dec 10) — scheduled, lessons 58–60 (Chocolate / Wednesday / Honest)
- ma: Shorts 58/59/60 at 5:00 / 10:30 / 13:30 PT, long RM7l2rVv10U (9:00); pa: Shorts 3:30 / 8:00 / 11:00, long w-ua9EuBMPQ (7:00). All verified Scheduled for Dec 10.
- Dec 8 videos verified Public. Lesson 60 was Receipt: its kids take of the word failed twice (even forced), so it became Honest. Lesson 58 kids phrase 3 changed to "It is very good."
- Studio's "today" was Dec 9, so the upload dialog's default date is already Dec 10: only the time needs typing (new window frame 1516x784: time field (624,442), heading click (470,172)); longs: fix time on the edit page (time field (1040,575), Done (1279,705), Save (1038,81)).
- The run was held up ~24 h by a full disk (needed to delete old local folders /home/claude/test, tts, work with the owner's OK); the old worktree /home/claude/yw was re-cloned fresh (sparse: yallah, darija, .github).
- Instagram now posts through Meta's API (owner's rule Dec 9): yallah/post_due.py ig_post(), secret IG_SYSTEM_TOKEN only in the Actions workflow, ig_user_id in yallah/config.json (ma 17841429946052297, pa 17841468522473274). Posts already handed to Buffer for Dec 9/10 (ep55–60) stay there; the API route starts with ep61. TikTok stays on Buffer.

## Day 21 (Dec 11) — scheduled, lessons 61–63 (Sugar / Whistle / Knife)
- ma: 61 DjniPQk0kgs (5:00), 62 u6pXpgkGjWM (10:30), 63 laHvK1BDxSk (13:30), long -8zZVXwVhdE (9:00)
- pa: 61 Tq2blRxcsHU (3:30), 62 WUXIWeQTY-s (8:00), 63 EU1ltR7HFOI (11:00), long ngRcCFEWIL8 (7:00)
- Dec 9 and Dec 10 videos verified Public on both channels. All 8 Dec 11 videos verified Scheduled.
- Notes: Studio's today was Dec 10, so the dialog's default date was already Dec 11 (only the time typed, frame 1516x784: time field (624,442), heading (470,172)); the long also defaults to Dec 11 and 9:00/7:00 could be typed in the upload dialog, no edit-page fix needed. Details JS must fetch the sheet itself (window state may be lost).
- hear.py's English model (deleted /home/claude/tts) now uses the turbo model in /home/claude/models. Running 6 check_final2 jobs at once got killed for memory: run them one at a time.
- Queue ep61–63: ma TikTok caption no longer has "@" (hub finding: ma TikToks flagged potential spam); post_due.py keeps 800 chars of Buffer error text. Instagram of ep61–63 should go via Meta API (first live test Dec 11 13:00 UTC).

## Day 22 (Dec 12) — scheduled by the Video Hub project, lessons 64–66 (Handsome / Friend / Bread)
- ma: 64 euRaFBTFX6w (5:00), 65 vInzAUw_wPM (10:30), 66 P5vyBCbs09Q (13:30), long eMMt7iktKeo (9:00)
- pa: 64 zrktkIZ5Xzo (3:30), 65 uE__K_0tpbc (8:00), 66 0MYPGruxGMc (11:00), long Ck4nlHbbOzg (7:00)
- Dec 11 pa videos verified Public. All 8 Dec 12 videos scheduled at the times above.
- Studio change (Dec 11 evening PT): typing the time (insertText) no longer sticks, every ma upload landed at 12:00 AM; fixed on /video/<id>/edit. What works: click the time input, wait, click the tp-yt-paper-item whose text is the time (a list of 96 quarter hours); retry once if the list is not open yet. Same list in the edit page's visibility popup (#save-button, then ytcp-button#save).
- Uploads took ~8 min per Short ("processing is taking longer than expected").

## Day 23 (Dec 13) — first test day (tests 4-6), lessons 67–69 (Kitchen / Water / "Can I have a coffee, please?" situation lesson)
- Test 4: one Short a day per channel. ma 67 53dEX5wH5aY (5:00 PT); pa 67 KawKHP-ecwQ (3:30 PT). Both scheduled at the right time on the first pass (time picked from Studio's list, retried).
- Lessons 68 and 69 go to Instagram and TikTok only. No long video (weekly from now on).

## Day 24 (Dec 14) — lessons 70–72 (Purple / Seven / "Sorry, I didn't understand." situation lesson)
- Test 4: ma 70 cBBJbEbcKbk (5:00 PT); pa 70 hCv_UcMBXrk (3:30 PT). Both scheduled right on the first pass.
- Lessons 71 and 72 go to Instagram and TikTok only. ma TikTok slots now 22:15 / 23:00 / 21:30 UTC (18:30 was refused as spam on Dec 13).

## Day 25 (Dec 15) — lessons 73–75 (Pepper / River / "Excuse me, where is the station?" situation lesson)
- Test 4: ma 73 tqEq0O0sd68 (5:00 PT); pa 73 luR2x1mQ0ek (3:30 PT). Both at the right time.
- Lessons 74 and 75 go to Instagram and TikTok only. Dec 14 read-back: ma TikTok 21:30 passed, 22:15 and 23:00 refused as potential spam.

## Day 26 (Dec 16) — lessons 76–78 (Happy / Heavy / "How much is this, please?" situation lesson)
- Test 4: ma 76 aBRywa3Vzg8 (5:00 PT); pa 76 Qe-yuXS9hwI (3:30 PT). Both at the right time.
- Lessons 77 and 78 go to Instagram and TikTok only. Dec 15 read-back: ma TikTok 21:30 passed (4th day running), 22:15 and 23:00 refused.

## Day 27 — Thu Dec 17 2026 (first wheel day: 3 Shorts + 2 longs per channel)
- ma-79 wMnbkTMkyVc 5:00 AM PT · ma-80 Kzl-CBF41bc 10:30 AM · ma-81 RpN_9o19-bk 1:30 PM · ma-long23 MM1bXgeLanQ 9:00 AM · ma-long24 KS0Ga12mvt8 4:00 PM
- pa-79 1EySA05Bf7o 3:30 AM PT · pa-80 O67xCvkJJGk 8:00 AM · pa-81 QSky58duPEs 11:00 AM · pa-long23 ZCsVSsVUAYk 7:00 AM · pa-long24 PL7bCH_8mZ0 2:00 PM
- All 10 confirmed "will be set to public on December 17, 2026 at <time>". A broken first try of pa-81 left one private, unfinished draft on Yallah Say 🇵🇸 (never public).

## Day 28 — Fri Dec 18 2026 (wheel #4-6, longs 25-26)
- ma-82 YMOdYxMmNGo 5:00 AM PT · ma-83 A1_XhtjmI-s 10:30 AM · ma-84 DxrkBGA_wNk 1:30 PM · ma-long25 ClzgC-AXec8 9:00 AM · ma-long26 b1VFCseGhBs 4:00 PM
- pa-82 pxNi9xbESA4 3:30 AM PT · pa-83 sbFoCFCD5GY 8:00 AM · pa-84 aPjZfuenJF0 11:00 AM · pa-long25 MuOIpyFwkLc 7:00 AM · pa-long26 7c6uS2YKZmE 2:00 PM
- All 10 confirmed "will be set to public on December 18, 2026 at <time>".

## Day 29 — Sat Dec 19 2026 (back to the old style: 85 Paper, 86 help phrase, 87 Very; longs 27-28)
- ma-85 ZpTudT1lWQ0 5:00 AM PT · ma-86 4gmg1dFA0go 10:30 AM · ma-87 y1kWtehc_kM 1:30 PM · ma-long27 OTAiGFVyAgs 9:00 AM · ma-long28 c6hgR8j3T78 4:00 PM
- pa-85 cpsa8Kpu758 3:30 AM PT · pa-86 HV5s8f15bQ8 8:00 AM · pa-87 LHpY_dcFPY8 11:00 AM · pa-long27 USmpxCfnGV0 7:00 AM · pa-long28 0HwDpUGY_-s 2:00 PM
- All 10 confirmed "will be set to public on December 19, 2026 at <time>".

## Day 30 — Sun Dec 20 2026 (88 Pencil, 89 "What time is it, please?", 90 Visit; longs 29-30)
- ma-88 ttc44L7yAuc · ma-89 HNViFWm50Y8 (finished from its draft) · ma-90 BphMK2_5Dx4 · ma-long29 e0Elypm6_QU · ma-long30 P1w2F_vszIM
- pa-88 q9dSV1shWVQ · pa-89 l_WD0OwXi8s (Dec 20 6:00 PM PT, late: PC Chrome stopped drawing) · pa-90 NNn0aqypUBU (Dec 20 9:00 PM PT)
- pa-long29 Mrd5teCs8f0 = private unfinished draft (left as is, growth thread's call); pa-long30 not uploaded (no more longs from Day 31).

## Day 31 — Mon Dec 21 2026 (series "How do you say ___ please?" #1-#3: 91 bathroom, 92 the bill, 93 I'm lost; Shorts only)
- pa-91 uGVi6czNWok 3:30 AM PT · pa-92 ZQyTgTGkAdg 8:00 AM · pa-93 ykz6zJWy9eg 11:00 AM
- ma-91 U8YCsuuFeyU 5:00 AM PT
- ma-92 IIEEGC0OgMA 10:30 AM · ma-93 m6VhormCAwU 1:30 PM
- All 6 confirmed "will be set to public on December 21, 2026 at <time>". No long videos from today (growth thread's decision).

## Day 32 — Tue Dec 22 2026 (series #4-#6: 94 pharmacy, 95 card, 96 taxi), uploaded on Dec 23 by the growth thread
- pa-94 shWSi059Qz0 Dec 23 11:45 AM PT · pa-95 huZ8Sx62Xps Dec 23 11:30 PM · pa-96 hLhK3H6KRZE Dec 24 1:30 AM
- ma-94 bW26S5eKsSU Dec 23 11:45 AM PT · ma-95 2DEYyf2pAsc Dec 24 1:00 AM · ma-96 OXdXCxasgg8 Dec 24 3:00 AM
- All 6 confirmed "will be set to public on <date> at <time>". The Dec 22 run could not upload them (Studio did not answer). Do not upload them again.
- Dec 23 itself has no lessons: the daily run slipped a day. From Dec 24 the run is one fixed daily task (5:07 PM PT).

## Day 33 — Thu Dec 24 2026 (series #7-#9: receipt 97, exit 98, slower 99; Shorts only)
- ma-97 Rtw1dv3gySI 5:00 AM PT · ma-98 O_1TRa07hzY 10:30 AM · ma-99 gMrPTexIYP4 1:30 PM
- pa-97 8MQZKXFSpX8 3:30 AM PT · pa-98 N3Fb-SEXuVc 8:00 AM · pa-99 TPwl1DPk76A 11:00 AM
- All 6 confirmed for Dec 24 at the planned times. Dec 22 (lessons 94-96) Studio ids are logged above in the Dec 23 section.
- ma-99 was replaced on Dec 23, 8:42 PM PT (growth lead): the card showed a Palestinian phrase ("ممكن تحكي أبطأ؟") on the Morocco
  channel. The corrected video ("ممكن تهضر بشوية؟", same voice) is gMrPTexIYP4, scheduled Dec 24 1:30 PM PT. The first upload
  9Lguko1HoJk is set to Private and has no schedule (not deleted; do not publish it).

## Day 34 — Fri Dec 25 2026 (series #10-#12: table for two 100, is this seat free 101, SIM card 102; Shorts only), uploaded on Dec 25 by the growth thread
- ma-100 fUjAnqd2UGg 5:30 AM PT (planned 5:00) · ma-101 VA61A5yvC1E 10:30 AM · ma-102 bayJq87KHb8 1:30 PM
- pa-100 AWwUsL3INdM 5:45 AM PT (planned 3:30) · pa-101 WpDTg2TJ9CY 8:00 AM · pa-102 X8XG3quPUuM 11:00 AM
- All 6 confirmed by Studio's own "will be set to public on December 25, 2026 at <time>" line. Do NOT upload lessons 100-102 again.
- Why late and by another thread: the PC was offline through the night of Dec 24, so the evening run could not upload, and after it came
  back its Chrome drew no frames (Studio's upload dialog and account menu stayed hidden). The uploads went through anyway with the
  frame timer replaced by a plain timer: `youtube/desk_fast.js` does that by itself now, `youtube/desk_switch.js` changes the channel
  without the account menu, and `YOUTUBE_STUDIO_UPLOAD.md` ("When Chrome draws nothing") has the four steps. No browser restart needed.
- The two first Shorts went out 30 min and 2 h 15 min after their usual hour: do not read lesson 100's YouTube numbers as a format result.

## Day 35 — Sat Dec 26 2026 (series #13-#15: pay by card 103, menu 104, hotel room 105; Shorts only), uploaded Dec 25 evening PT
- Morocco (Yallah Say 🇲🇦, UC_c7QhlukkSAR-qHKeSvkPA): ma-103 VKOBODwuQfo (Dec 26 5:00 AM PT), ma-104 N_PgUe6OmiQ (10:30 AM), ma-105 eJRYjQW50QQ (1:30 PM).
- Palestine (Yallah Say 🇵🇸, UCXJLd8EVa_XOLnQwnfxtoxw): pa-103 wKfJtlR-Kcc (Dec 26 3:30 AM PT), pa-104 WRJeqeYoN-8 (8:00 AM), pa-105 9OmA4A_whuI (11:00 AM).
- Test 11 openings: 103 and 105 quiz (odd), 104 control (even). Sheet: uploads commit e156ed2e.

## Day 36 — Sun Dec 27 2026 (series #16-#18: Wi-Fi password 106, sit here 107, photo 108; Shorts only), uploaded Dec 26 evening PT
- Morocco (Yallah Say 🇲🇦, UC_c7QhlukkSAR-qHKeSvkPA): ma-106 Gq12hOX-Il4 (Dec 27 5:00 AM PT), ma-107 4ixjMyX6rvM (10:30 AM), ma-108 5-ZtjPbyULk (1:30 PM).
- Palestine (Yallah Say 🇵🇸, UCXJLd8EVa_XOLnQwnfxtoxw): pa-106 3xYw4R8mStQ (Dec 27 3:30 AM PT), pa-107 0h0HWSslKv8 (8:00 AM), pa-108 T_MOfFf-Q84 (11:00 AM).
- Test 11 openings: 107 quiz (odd), 106 and 108 control (even). 108's card names #19, the first trap of test 13.

## Day 37 — Mon Dec 28 2026 (series #19-#21: I'm bored 109 (first trap of test 13), try this on 110, bigger size 111; Shorts only), uploaded Dec 27 evening PT
- Morocco (Yallah Say 🇲🇦, UC_c7QhlukkSAR-qHKeSvkPA): ma-109 tf6wPrivtHs (Dec 28 5:00 AM PT), ma-110 8zL1o679RUA (10:30 AM), ma-111 wNrJFhrxUQ8 (1:30 PM).
- Palestine (Yallah Say 🇵🇸, UCXJLd8EVa_XOLnQwnfxtoxw): pa-109 U9BIpgo89Mw (Dec 28 3:30 AM PT), pa-110 yIqxMGaoDfw (8:00 AM), pa-111 XF36ZH5ROXI (11:00 AM).
- Quiz opening on all three (rule from 109); the send line is on the closing card. 111's card names #22 "I have a reservation".
- Hashtags on the 12 Shorts of Day 35 and Day 36 were uploaded spaced out letter by letter (a join on a string in the sheet build); fixed in Studio Dec 27 evening PT. When building a sheet, q['tags']['youtube'] is already a string.

## Day 38 — Tue Dec 29 2026 (series #22-#24: reservation 112, turn on the light 113 (trap 2 of test 13), some water 114; Shorts only), uploaded Dec 28 evening PT
- Morocco (Yallah Say 🇲🇦, UC_c7QhlukkSAR-qHKeSvkPA): ma-112 99t9CQkVzM8 (Dec 29 5:00 AM PT), ma-113 KXHo0ffy9xA (10:30 AM), ma-114 XbOtHaeUc6c (1:30 PM).
- Palestine (Yallah Say 🇵🇸, UCXJLd8EVa_XOLnQwnfxtoxw): pa-112 gPKDKJXqsZo (Dec 29 3:30 AM PT), pa-113 TsdZS1pWWoE (8:00 AM), pa-114 R_c4a1cxV0w (11:00 AM).

## Day 39 — Wed Dec 30 2026 (series #25-#27: lend me twenty 115 (trap 3 of test 13), what time do you close 116, charge my phone 117; Shorts only), uploaded Dec 29 evening PT
- Morocco (Yallah Say 🇲🇦, UC_c7QhlukkSAR-qHKeSvkPA): ma-115 S2FVJKTxJpg (Dec 30 5:00 AM PT), ma-116 e-6HIMkUH-g (10:30 AM), ma-117 yUcmy3iKVfs (1:30 PM).
- Palestine (Yallah Say 🇵🇸, UCXJLd8EVa_XOLnQwnfxtoxw): pa-115 7fLewA5qDT8 (Dec 30 3:30 AM PT), pa-116 vQKeBf6UUuU (8:00 AM), pa-117 ao8mv9iYuVs (11:00 AM).

## Day 40 — Thu Dec 31 2026 (series #28-#30: need a doctor 118, I agree 119 (trap 4 of test 13), breakfast included 120; Shorts only), uploaded Dec 30 evening PT
- Morocco (Yallah Say 🇲🇦, UC_c7QhlukkSAR-qHKeSvkPA): ma-118 QYRxun5O590 (Dec 31 5:00 AM PT), ma-119 XgQMvXqvEOU (10:30 AM), ma-120 PjDS_o5cTFU (1:30 PM).
- Palestine (Yallah Say 🇵🇸, UCXJLd8EVa_XOLnQwnfxtoxw): pa-118 nrTrSH8zzvc (Dec 31 3:30 AM PT), pa-119 yE4mzRs7h50 (8:00 AM), pa-120 B-jC9Zctank (11:00 AM).
- Chrome drew no frames. The upload window sat at "Creating link..." until the Studio page was also told it is hidden (document.visibilityState = 'hidden' + a visibilitychange event) before desk_fast ran.

## Day 41 — Fri Jan 1 2027 (series #31-#33: repeat that, remind me tomorrow [trap], refund)
Uploaded Thu Dec 31 evening PT with youtube/desk_fast.js (sheet_d41.json). Times PT on Jan 1.
| | #31 | #32 | #33 |
|---|---|---|---|
| ma | nZePB20LlRA 5:00 AM | KLsGcd_sZr8 10:30 AM | c2lsCgB-eHk 1:30 PM |
| pa | v0rIeMqK-0A 3:30 AM | 3JtbhSoreDk 8:00 AM | GqKMj5NtoAI 11:00 AM |

ma c2lsCgB-eHk first landed at 12:00 AM; fixed on the edit page to 1:30 PM (checked, scheduledTimeSeconds 1798839000).

## Day 42 — Sat Jan 2 2027 (series #34-#36: explain it [trap], which bus, nearest ATM)
Uploaded Fri Jan 1 evening PT with youtube/desk_fast.js (sheet_d42.json). Times PT on Jan 2.
| | #34 | #35 | #36 |
|---|---|---|---|
| ma | k5AjvkKT_0Y 5:00 AM | PnQDaMYRD70 10:30 AM | V1QmOZZSD_0 1:30 PM |
| pa | 4UGLAW1_SCc 3:30 AM | lPonIKDgyOI 8:00 AM | h1t1hZFtztg 11:00 AM |
