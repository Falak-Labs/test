# Yallah Say playbook

How this project makes and posts its videos. The lead agent owns this file: every change Ahmad agrees to is written
here, and workers follow it from their next run. Bigger changes (series format, channel voice, videos per day) wait
for Ahmad's yes.

> Status: run by the Video Hub project since Dec 11 2026 (Ahmad, Dec 10 7:41 PM PT: "take over all the accounts from
> today"). The old "Edu" chat finished Dec 11 and its next run is off. The recipe lives in:
> - `yallah/README.md`, `darija/README.md`, `yallah/state/youtube.md` (one section per day)
> - the daily run: one scheduled task in the hub's Yallah Say thread, 5:20 PM PT, makes the next day and schedules itself

## Settings
Accounts, schedule, budget and routines: `projects/yallah-say/project.yml`. Voice budget: `budgets/elevenlabs.yml`.
YouTube slot: `hub/youtube-timetable.yml`.

## Recipe (one day, made the evening before)
1. Three new hard words (never one already in `yallah/lessons/*.json`); `yallah/lessons/NN.json` shaped like the last one.
2. `python3 yallah/lines.py NN --write`; commit the lesson and `darija/lines/*` to main with `[skip ci]`.
3. Credits check (Yallah Say line 6,000 a day, `budgets/elevenlabs.yml`); voices only through `darija-voice.yml`
   (`episode=maNN,paNN,kidsNN`). Voices (eleven_v4): teacher ma Ghizlane, teacher pa Sara, Adam, Lina, in
   `darija/voices_ma.json`, `voices_pa.json`, `voices_kids.json`.
4. Hear every voice's hard word (Whisper). A kids word take that fails twice: pick another word.
5. `yallah-produce.yml` dest=media; read `yallah/episodes/<d>NN/report.json`; `check_final2.py` one file at a time.
6. `yallah/queue/epNN.json` (copy the last; no @ in the Morocco TikTok caption; max 5 hashtags) and
   `python3 yallah/plan_day.py <date> epA epB epC --write`; push. Instagram goes out through Meta's API, TikTok through
   Buffer (`yallah-post.yml`).
7. Long video: `yallah/kit/tools/mklong.py` (weekly from Dec 13, see the change log).
8. YouTube: Studio in Ahmad's Chrome per `YOUTUBE_STUDIO_UPLOAD.md`, scheduled times (Pacific) ma 5:00 / 10:30 / 13:30,
   pa 3:30 / 8:00 / 11:00; never switch the channel during Build-It's desk rounds; leave Studio on The Dark Told Me.
9. Append the day to `yallah/state/youtube.md`; report to Ahmad in short lines with links.

## What's working
- 2026-12-10, trend study 1: `projects/yallah-say/whats-working/2026-12-10.md`. Findings and proposed tests only:
  nothing in it changes the recipe until Ahmad says yes and the test is entered under "Style tests".

## Style tests
| Started | Change | Videos | Result after 7 days | Kept? |
|---|---|---|---|---|
| Dec 13 | Test 5, situation phrase (lesson `"kind": "situation"`, example lessons/69.json; gen2.build_situation): in both dialects one of the 3 daily lessons is one English phrase for one real situation (the bill, directions, "I didn't understand"), 25-35 s, said slowly then twice at speed, one polite and one casual variant, the reply you hear back; title = the situation as a question in the dialect, no lesson number. Judge: 2x the Instagram + TikTok views of the other lessons of the same days | 1 a day per dialect, Dec 13-19 | | |
| Dec 13 | Test 4 (config `youtube_per_day: 1`), YouTube one Short a day per dialect, same slot (the first slot: ma 5:00, pa 3:30 PT). The other lessons still go to Instagram and TikTok. Judge: 700 views on 2 of 7 days | 1 a day per dialect, Dec 13-19 | | |
| Dec 13 | Test 6 (config ma `platform_slots.tiktok`, 22:15 Casablanca; queue key `at_tiktok`), Morocco TikTok's 13:00 UTC post moves to late evening. Judge: zero "potential spam" refusals in 7 days. The 14 refused old lessons are not resent | Morocco TikTok, Dec 13-19 | | |
| Dec 13 | Test 7, Instagram Trial Reels with two openings, only if the Meta API allows it (checked Dec 12: it does, `trial_params` on the reel container since Dec 2025; queue key `"ig_trial": "MANUAL"` or `"SS_PERFORMANCE"` on a dialect posted through meta-api, so Palestine only while Morocco Instagram goes through Buffer) | Dec 13-19 | | |
| Dec 24 | Test 11, quiz opening (script `"open": "quiz"`, gen2.opening; drawn by `QO` in yallah/kit/page/main.js): a situation lesson with an odd number opens on a big card in place of the caption card: the phrase in the dialect, "how do you say it in English?", the answer as blank boxes and a 3-2-1 ring. The English appears when the hook's sentence ends, with a ding, and stays until the pupil says it. Even numbers keep the English on the board from the first frame (the control). A lesson file may say `"open": "quiz"` or `"board"` itself. Judge: YouTube "stayed to watch" and Instagram views, odd against even, in both dialects | lessons 97 on, from Dec 24 | | |

Rules for every test: winners switch on by themselves on Dec 20 with one message to Ahmad; a test stops by itself if
views halve three days in a row.

## Change log
| Date | Change | Agreed by |
|---|---|---|
| Dec 10 2026 | Yallah Say moves from the Edu chat to the Video Hub project; first day made here: Dec 12 | Ahmad (card Dec 10 2:59 PM PT, message 7:41 PM PT) |
| Dec 10 2026 | Video Upgrade Plan (https://claude.ai/artifact/XDyW4bsnXwFHTPtyxvGr67): tests 4-7 above from Dec 13; the daily long video becomes one weekly compilation per dialect | Ahmad, card "Yes, all as recommended", Dec 10 9:47 PM PT |
