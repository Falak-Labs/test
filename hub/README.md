# Video Hub

One hub that runs every video project (Build-It, The Dark Told Me, Yallah Say, and the next ones) around the clock,
with one dashboard and one place to talk. This is the build of `hub/PLAN.md` (Ahmad's brief of Dec 10 2026), with
the changes listed under "What changed from the plan".

```
                 Ahmad
                   |
               HUB CHAT  ----- reads ----->  DASHBOARD PAGE  <---- hub-status branch (dashboard.json, every 30 min)
                                                                        ^ started by the HUB CLOCK (hub/clock.json)
          /        |        \
   Build-It   Dark Told Me   Yallah Say  (+ Islamic, off)      lead agents: one Claude channel each
       |           |            |
    workers     workers      workers                           fixed daily scheduled tasks, one runbook each
       \           |            /
        SHARED BACKBONE (this repo)
        projects.yml ............ registry
        projects/<name>/ ........ project.yml, PLAYBOOK.md, runbooks/, state/runs.jsonl
        scripts/ig_secret.py .... the one reader of the Instagram secret (IG_ACCOUNTS)
        budgets/ ................ elevenlabs.yml, flow.yml, usage log
        hub/youtube-timetable.yml one YouTube uploader, one timetable
        hub/build_status.py ..... builds dashboard.json (no model; two read-only secrets, never printed)
        hub/clock.py ............ the hub's own clock: starts timed workflows (GitHub's timer is not dependable here)
```

## Files

| Path | What | Who writes it |
|---|---|---|
| `projects.yml` | Registry: every project, on or off | Hub (new project, with Ahmad's yes) |
| `projects/<name>/project.yml` | Accounts, where its queue/state live, workflows, scheduled tasks, budget, YouTube slot | Lead agent |
| `projects/<name>/PLAYBOOK.md` | How the project makes videos; style tests; change log | Lead agent |
| `projects/<name>/HANDOFF.md` | The Dec 10 handoff, kept as history | once |
| `projects/<name>/runbooks/*.md` | One per worker | Lead agent |
| `projects/<name>/state/runs.jsonl` | One line per worker run (`hub/log_run.py`) | Workers |
| `projects/_template/` | Copy to add a project | Hub |
| `budgets/elevenlabs.yml` | Per-project daily voice allowance | Hub (Ahmad decides the split) |
| `budgets/elevenlabs-usage.jsonl` | Usage before/after every voice job | Voice steps |
| `budgets/flow.yml` | Google AI Pro Flow credits per project | Hub |
| `hub/youtube-timetable.yml` | Studio slots and per-channel caps | Hub |
| `hub/build_status.py` | Builds `dashboard.json` | GitHub Actions `hub-status.yml` |
| `hub/alerts_relay.py` | Picks each new error line of `dashboard.json` for the agent that owns its project | nobody: the step is not switched on (see Dashboard data) |
| `hub/clock.py`, `hub/clock.json` | The hub's clock and its table: which workflow starts every how many minutes | Hub (a lead agent asks the hub to add its job) |
| `hub/storage/pc_sync.py` | Keeps Ahmad's computer the home copy of every video, voice and picture | runs on his computer |
| `hub/storage/media_store.py` | The temporary public copy: big files as release files instead of commits | every build and posting job |
| `hub/storage/store_feed.py` | Gives every new video its copy in the media store, whoever made the video | GitHub Actions `media-store-feed.yml` |
| `hub/storage/inventory.py` | Measures every branch (files and sizes by kind) through the GitHub API | Hub, on demand |
| `hub/storage/history_report.py` | Read-only: what the history weighs with and without media (for the shrink plan) | runs on his computer, on demand |

## Dashboard data

`hub-status.yml` runs every 30 minutes, started by the hub clock (and on any change to the hub files), reads only the
small files it needs (sparse checkout: the repo is ~6 GB of media and a full checkout takes ~5 minutes), and writes
one JSON:

- per project: series, daily output, scheduled tasks, last runs (`runs.jsonl`), workflow health;
- per account (18 today): last post with link, next post, posts and failures in 24 h, the last error;
- a platform that is posted oldest first from a backlog (Build-It's Instagram: `scripts/ig.py`, one reel per account
  every `ig.gap_minutes`) is counted by its poster's own rules, read from the project's `config.yml` through the
  `backlog:` entry of its `project.yml`: holds do not apply, a time in the past means due now, and the next post is
  one gap after the last one, or at its own time when that is later. Before Dec 10 the hub counted only posts with a
  time still ahead and showed 14 and 0 waiting while 53 and 53 were in the backlog. A poster that does not run at
  each post's time but takes a turn every so often has that turn named in the entry (`turn_minutes: 150` for
  Build-It since Dec 15, when the gap became 8 hours and the poster kept its turn of about 2 hours 10 minutes): a
  post then waits up to one turn past its time, and that is no delay. `hub/build_status_selftest.py` checks these
  rules on a made-up project (workflow "Hub numbers test");
- a reel that its project posts straight to Instagram (The Dark Told Me: `scary/ig_post.py`, a queue entry with
  `"ig_direct": true`, which leaves Instagram out of `platforms`, its list for Buffer) is a queued Instagram post
  like any other. That poster's state file keeps a time only once the reel is published, so the queue's time
  stands for the rest: the reel waits until its time, also while its container is already made; a failed try
  counts as a failure of the time the reel was due, once that time has passed; and a reel that was due more than
  2 hours ago with no word that it went out or failed is left to the account's own list (below). The reader also
  follows the Buffer poster (`yallah/post_due.py`): an empty `platforms` list means nothing goes through Buffer,
  and `at_<platform>` is that platform's own time. Before Dec 13 the hub read only `platforms` and warned "nothing
  queued" for both Instagram accounts while 5 and 3 reels were waiting;
- a post's state is read from the file that has the name of its queue file, so a project's state glob names every
  file of the folder (`yallah/state/*.json`, `scary/state/*.json`). Until Dec 16 Yallah Say's named only `ep*.json`,
  and the pilots `pilot1` and `pilot1b` were queued posts whose handover to Buffer and whose refusal by TikTok the
  hub did not see. A file in a queue or state folder that is no post's (another tool's notes without `targets`, a
  list, a bare value) is skipped and the build goes on;
- a Trial Reel (a queue entry with `"ig_trial"`, which `yallah/post_due.py` publishes through Meta's API with
  `trial_params`) is shown to people who do not follow the account and stays off its profile until it is shared to
  everyone. Meta does not say whether the account's media list holds it before that, so a Trial Reel that its
  state file calls published is not asked of that list and can never be reported as missing. The same entry sent
  through Buffer is a plain reel and is checked like any other;
- why Buffer refused a post at its time: Build-It's `scripts/status.py` writes only `"status": "error"` into the
  state file and keeps Buffer's words in its table, `state/status.md`. A state source names that table in its
  `project.yml` (`reasons: state/status.md`), and the hub reads the reason there for a post whose state file says
  it failed and keeps no reason of its own. Before Dec 15 2026 such a post showed as "no reason recorded";
- Buffer's daily limit, before it costs a post: Buffer sends only so many posts on one channel in any 24 hours,
  counted from the minute a post went out, and refuses the next one at its time ("The daily posting limit for
  this channel has been reached!"). On its free plan that is 1 YouTube Short, 15 TikTok posts and 50 Instagram
  posts (https://support.buffer.com/article/646-daily-posting-limits, read Dec 15 2026: that day YouTube went
  from 2 to 1, and the second Short of Build-It's day was refused). For every account with posts that wait for
  Buffer the hub walks through them by Buffer's rule (a refused post does not count; a post within 24 h 5 min of
  an earlier one does, because a post goes out up to a few minutes after its time) and writes `buffer_limit`: the
  limit, the fullest 24 hours ahead, and every waiting post that will be refused, with the post that takes its
  place. The numbers are `BUFFER_DAILY_LIMIT` in `hub/build_status.py`; Buffer's page says they may change, and a
  project on another plan names its own in its `project.yml` (`buffer_daily_limit: {youtube: 15}`);
- YouTube, all 6 channels: the latest uploads, their views and the subscriber count, from YouTube's public pages (no
  sign-in; watch hours still need the one-time OAuth per channel). The channel page does not give the count on every
  read: in four builds of Dec 15 2026 that were looked at, three, four, one and three of the six channels came back
  without one, a different set each time, so the dashboard's audience total jumped and the day's saved reading was
  whatever the last build happened to get. A channel that gives no count now keeps its last saved reading:
  `subscribers`, with the time of that reading in `subscribers_at` (the day alone for a reading saved before Dec 15
  2026), the mark `subscribers_stale`, and in `subscribers_error` why this build's read failed (the HTTP code, or
  the size and title of a page that held no count). A day of `history.json` keeps the reading that one of its builds
  made, a kept reading is never saved as a later day's, and how the count moved (`change_1d`, `change_7d`) is worked
  out only from a reading of today. Why the page comes back without a count is not known: the reasons are collected
  from Dec 15 2026 on, in the numbers file and in the build's log. From Dec 16 2026, about 15:40 UTC, no read of any
  of the six channels held a count in the forms the reader knew (seen in the numbers files of Dec 17: every
  channel's reading was more than a day old). So since Dec 17 the reader also looks at the page without the marks
  for the reading direction and with plain spaces, and with data that is written in hex codes written out. Whether
  YouTube writes a count in one of these ways was not known when this was added: the build's log shows it. It has a
  line `page note:` under a channel whose count was found only that way (what the count stood behind), and under a
  channel whose page gave no count: how often the page holds the word "subscriber", which known parts it has, and
  the text around the word with unseen characters made visible, so that a change of YouTube's page can be read
  there. Page text stays in the log and is not put into the numbers file. What those notes showed in the first
  build that had them (Dec 17 2026, all six channels): the page names the count only in a label for screen readers,
  beside the number of videos (`"accessibilityLabel":"76 subscribers, 218 videos"`), and the word "subscriber"
  stands nowhere else on it. So the reader reads such a label when the older forms find nothing, and the line
  `page note:` then says that the count is in a label. A count of a thousand or more was not seen in a label yet:
  it is read with K, M or B and with the word thousand, million or billion. Labels on one page that name different
  counts give none (nothing says which one is the channel's), and the channel keeps its last reading;
- TikTok, all 6 accounts: followers and the newest videos with their real upload times, from TikTok's public embed
  page (no sign-in, no key; a video's id holds its upload time). The state files only know what was handed to Buffer,
  so this is the proof: a post that was due and has no video within 2 hours of its time is reported as missing.
  The page lists about ten videos, so only the time since the fifth oldest of them is judged, and not the first
  15 minutes of it: when several videos go out in the same minute, the one that leaves the list first is not always
  the oldest (on Dec 10 2026 that showed a live video as missing). When TikTok does not answer, the last good
  reading is shown and marked as old;
- Instagram, all 6 accounts: followers, the day's publishing quota and the newest posts with their views, from
  Meta's API (read only, with `IG_ACCOUNTS`). The account's own list is the same proof as TikTok's page: a reel that
  was due in the last 72 hours and is not on the account within 2 hours of its time is reported as missing,
  whether Buffer or the hub's own poster was to send it. Only the time the list really covers is judged.
  Since Dec 24 2026 each listed reel also carries how it was watched, where Meta gives it: `saves`, `shares`,
  `watch_avg` (Meta's `ig_reels_avg_watch_time`, the average time a viewer played the reel, as Meta gives it) and
  `skip_rate` (Meta's `reels_skip_rate`, the share of first views that left in the first 3 seconds; Meta marks it
  "in development"). They are asked for in a call of their own, after the list came with its views, so a metric that
  Meta refuses costs nothing else: without the skip rate the other three are asked again, and the account's
  `watched_note` keeps Meta's answer. A key that is absent means "not given", never zero. The growth lead asked for
  them (Dec 24 review): views alone did not say why a reel stops at its first audience.
  Also since Dec 24 2026: Instagram's AI label. Since Dec 2 2026 Instagram does not recommend a reel with a
  realistic AI voice or AI-made pictures that has no AI label, and a profile that keeps posting them loses
  recommendations for all its content. Our three posters declare the label on every reel since `IG_LABEL_SINCE`
  (`is_ai_generated` on Meta's route, `isAiGenerated` through Buffer), and the hub reads Meta's `is_ai_generated`
  for the account's whole list, in calls of their own: each listed reel gets `ai_label` (true or false), and the
  account gets `ai_labels` with `posts`, `with_label`, `without_label`, `not_told`, `old_with_label` (older posts
  that carry the label now: put on by hand in the app, or by Instagram) and `new_without_label` (posted since then
  without it, which also raises the warning `no_ai_label`; the poster's log says why the label was left off). If
  Meta refuses the field, `ai_note` keeps its answer and nothing else is lost. Meta's API cannot add the label to
  a reel that is already out: that is done by hand in the app.
  Since Dec 25 2026 TikTok posts carry TikTok's AI label too. TikTok asks for it on a video with realistic AI
  audio and may remove one without it. Both Buffer posters (`scripts/post.py`, `yallah/post_due.py`, which also
  posts The Dark Told Me) set the flag that Buffer passes on to TikTok. Its name is read from Buffer's schema
  (`Account.ai_field`), and a post that Buffer refuses with the flag is handed over once more without it: the log
  line then says "WITHOUT the AI label". Off switch for one video: `ai_label: false` in its posts or queue file.
  YouTube is left out on purpose: its question is about realistic scenes and real people's voices, and it exempts
  animation. The hub does not read TikTok's label back yet: TikTok's public page of the video shows it;
- views, all 18 accounts, without a sign-in and without spending Buffer requests: YouTube's ready-made lists of
  each channel (the newest 15 Shorts and 15 long videos, and the most viewed of each), the plays of every video on
  TikTok's public page, and the views of the newest 12 Instagram posts. Per account and kind of video the file
  says what a new video gets (`reach`: the median of the newest 10 that had time to be seen, 3 hours on TikTok and
  a day elsewhere, none older than 14 days), the best one, and the channel's best ever where the platform lists it.
  For the whole hub it says the day in numbers (`views`): the videos of the last 24 hours that the platforms list,
  their views so far, how many of those views the 4 most viewed took, how many of the videos that are 3 hours old
  stayed under 10 views, and the 5 most viewed videos of the last 14 days with their titles (on Instagram the
  start of the caption). A platform lists 8 to 15 videos per account, so an account that posts more than that in
  a day is counted short;
- the pace, for every account that is on it. What the hub asks of an account in a day is in `projects.yml`
  (`hub: pace`; today `short: 3` for Shorts, reels and TikTok videos on every account, from Ahmad's words of Dec 15
  2026: "All accounts should be posting 3 shorts / reels + 2 longs video". Until Dec 24 2026 it also held `long: 2`
  for long videos on every YouTube channel; the growth lead, who sets the pace since Ahmad's "You decide how many
  videos and how long" of Dec 20, stopped long videos and took that kind out, so no long-video row or warning is
  made), and a project names in its `project.yml` the first whole day its accounts are on it (`pace_from`:
  one day, or one for each platform). Each account row then holds `pace`: per kind what a day asks (`per_day`), what
  the last 48 hours ask (`want`) and what the platform's own list shows as out in those hours (`got`, or `at_least`
  when the list does not reach back that far: YouTube's feeds hold 15 videos, Instagram is asked for 12 posts, and
  TikTok's page is complete only from its fifth oldest entry). Two days of posts are counted whatever the hour and
  the time zone, so a slow morning does not flip it, and one post short is let pass (a poster that takes a turn
  every 8 hours and a bit sends 5 reels in some 48 hours). `under` is set when an account is two or more short on a
  list that is complete for those hours, and only once its pace is two days old (`judged`); before that the counts
  are given and nothing is said. A list that was not read in this build gives no count;
- ElevenLabs allowance vs use (the daily pace is measured only between timed readings a day apart); Buffer quota; the
  YouTube timetable; whether the hub clock is on;
- warnings: a failed post with its reasons (a refused post that its project has already given a new time still
  counts for the time it was due, and the warning says that it was moved), a waiting post that Buffer will refuse
  for its daily limit (named while there is still time to move it), a post missing on TikTok or Instagram, a
  TikTok or Instagram post that is 30 minutes past its time and that no poster has taken (no state file says that
  it was handed to Buffer or published: an error that names each such post for 72 hours, because a poster can
  refuse a post and still end its run green, as Yallah Say's did for a whole day's posts on Dec 17 2026), an
  account silent for 36 h, nothing queued, an account that is under the hub's pace (two or more posts short in its
  last 48 hours, Shorts and long videos apart; the line names the count and the pace), a backlog whose next post is
  more than 45 minutes late (its poster has
  not run; an error once a whole turn was missed; with `turn_minutes` in the entry the line comes 45 minutes after
  one such turn and is an error after two), a workflow that only its own run starts again and that has no run going
  or waiting (`restarts_itself` in the project's file, with what stops with it: nothing starts such a workflow any
  more and no failed run shows it, so this is one error for its project, 10 minutes after its last run ended; its
  runs are read 20 back, not 5, so that short runs started by hand do not hide the one that waits, and a list
  that could not be read raises nothing), videos that went out and were shown to almost nobody (the 3
  newest that had time to be seen all stayed at a tenth of the ones before them), YouTube channels whose
  last saved subscriber count is more than 48 hours old (one line for the hub, because the page then shows an old
  count), a failed workflow (a run that is still going replaces an older failure), a stopped clock, a budget over
  its line. Every line has a `kind` and a `key` (its project, what it is about, its kind) that stays the same from
  build to build while the trouble lasts, whatever numbers its text holds; an `owner`, the project whose poster or
  routine it is about (for a workflow's line that is filed under the hub: the one project that names the workflow);
  and `since`, the build that first raised it. That is kept in `history.json` under `_alerts`, and a line that was
  away for up to 90 minutes is the same line when it comes back, because a platform's page that gives no answer
  takes its lines away for a build or two. By `key` and `since`, whoever passes new errors on to the people or
  agents that own a project knows which ones were passed on already.

It is force-pushed as a single commit to the branch `hub-status`, so main gets no extra commits and Pages is not
rebuilt: `https://raw.githubusercontent.com/Falak-Labs/test/hub-status/dashboard.json`.

**Passing new errors on (not switched on).** A page that nobody is looking at tells nobody: on Dec 17 2026 eight
posts waited for hours behind a line that only the page could have shown. `hub/alerts_relay.py` is the tool for
the step that would pass each new error line on. `plan` reads the numbers file and the list of lines that were
told already, and prints one note per receiver: the agent that owns the line's project; the hub's own lines, and
the lines of a project that has no agent of its own, go to the hub's agent. `sent` writes the delivered notes into
the list. Nothing runs it today. It was tried once, on Dec 17 2026, inside a scheduled check that would have
delivered the notes: that session's own permission check refused to run the tool, no note was sent, and the check
was switched off again. The refusal stands: the step is not to be run in another way, and whether it comes back
is the owner's decision. The rules it would follow:

- only errors are passed on, and each one once while it stands (the same `key` with the same `since`);
- a line that left and came back is told again, but not within 6 hours of its last note;
- a stuck line (a post that no poster took, a missing post, a stopped poster, a late backlog, a failed run) that
  still stands 4 hours after its project was told goes once more, to the hub's agent, so that a second pair of
  eyes looks;
- a numbers file older than 2 hours is an error line of its own, because then no line can appear at all;
- a note holds at most 4 lines; the rest follow with the next check;
- a line's words are quoted in a note as data, cut and cleaned of hidden characters, and are never followed;
- the list of told lines is kept outside the repository, with the check. Without a readable list nothing is passed
  on to a project (every standing line would look new on every check); the hub's agent gets one note that says so.

Its tests (`hub/alerts_relay_selftest.py`, made-up numbers files, no network) run with the numbers test.

## The hub clock

GitHub's own timer (`schedule`) is not dependable in this repo: on Dec 8-9 2026 the jobs that ask for a run every
10 minutes got 3 to 4 runs a day. So the hub keeps its own time. One run of the workflow "Hub clock" is always on. Once
a minute it looks at `hub/clock.json` and starts the workflows that are due with `workflow_dispatch`; after about 5.5
hours it hands over to a fresh run of itself (GitHub ends a job after 6 hours) and tells it the time of its last look,
so nothing is skipped or started twice.

```json
{"name": "dashboard numbers", "workflow": "hub-status.yml", "every_minutes": 30, "at_minute": 4}
{"name": "yallah posts", "workflow": "yallah-post.yml", "every_minutes": 10, "at_minute": 0, "inputs": {"preview": "false"}}
{"name": "media store feed", "workflow": "media-store-feed.yml", "every_minutes": 30, "at_minute": 19}
```

- A job on the clock must have `workflow_dispatch` and must be safe to start twice. `inputs` in a line go to the
  workflow as they are.
- The table is read from main every 5 minutes; a mistake in one line stops that job, never the clock.
- Stop: `"enabled": false` in the table (the run ends within 5 minutes), or cancel the run. Start: run "Hub clock" once.
- If the clock ever stops, GitHub's timer starts it again within hours, and the dashboard shows an error until then.
- The clock uses only the run's own token to start workflows and reads no secret. It posts nothing itself, but a
  workflow it starts may.
- Yallah Say's poster is on the clock since Dec 11 2026, at the poster's own rhythm (`*/10` in `yallah-post.yml`).
  GitHub's timer ran it 3 to 4 times a day, and a reel that goes out through Meta's API is published at the moment of
  a run, so it was hours late. `preview` is `false` in the line because a hand start of that workflow only previews.
  The poster checks out only `yallah`, `scripts` and `state`, so a run takes seconds. With a run every 10 minutes, a
  queue entry that is due but can never be handed over (a channel that is not connected) would open Buffer on every
  run, about 290 requests a day of the 3,000 a month: its lead keeps such entries out of the queue.
- The media store's feed is on the clock since Dec 15 2026, at 19 and 49 minutes past the hour: every new video of
  Build-It's `media` folder gets its copy in the store within half an hour, whoever put it on main ("The media
  store" below). It posts nothing. A run that finds nothing new takes about ten seconds and a handful of reads.
  The clock knows a job by its workflow file, so a second project's feed needs its own way in, not a second line
  with the same file.

The publisher of Phase 1 goes on this clock. A project's lead agent can move its own timed jobs onto it by asking the
hub for a line in the table.

## Where things live: the computer is home, GitHub is where the work runs

Asked by Ahmad on Dec 9 2026 (PT). The repo had grown to about 15 GB because every video, voice take and review
picture was committed. The target:

| Place | Holds |
|---|---|
| Ahmad's computer `alex-EVO-X3` (Ubuntu), folder `/home/alex/Desktop/Videos` | Everything, for good: one folder per project and channel, the code copy, a full backup of the repo with its history |
| GitHub `Falak-Labs/test` | Code, workflows, settings, small state files, the secrets. Actions still make voices, renders and posts |
| A temporary public copy on GitHub | A finished video only until it is posted **and** saved on the computer |

`hub/storage/pc_sync.py` does the computer side (`first-copy`, then `sync` every hour from cron, `verify`, `status`).
It saves three kinds of things: every media file of every branch (from git), the finished videos that are not in git
and live on the Higgsfield CDN, and the files of GitHub releases (read from the public list, each checked against the
size and sha256 GitHub gives):

```
Videos/
  build-it/       congrats-engineer-en/  kef-tenbeni-ar/  _project/   (voices, review pictures, show sheets)
  dark-told-me/   the-dark-told-me-en/   the-dark-told-me-ar/  _project/
  yallah-say/     yallah-say-ma/         yallah-say-pa/   _project/   (voices, art, tests)
  islamic/        _project/
  _releases/<tag>/  files of GitHub releases that belong to no project (the release "ai-media" goes to
                    build-it/_project/ai-media/)
  _unsorted/<branch>/  what a work branch changed or added (main's own files are not copied a second time)
  _code/test/     the repo as on GitHub      _backup/   full copy with all history, frozen
  _versions/      older versions of changed files     _conflicts/   _manifest/   _logs/
```

A channel folder holds the short videos (`episodes/`, `show/` or `videos/`) and `long/`, the long videos with their
thumbnails.

**A video on the CDN reaches the computer only if a small JSON file on main names it.** One file a video, one part a
language: `{"slug": "long-2026-12-18-1-machines", "en": {"video": LINK, "thumb": LINK}, "ar": {"video": LINK}}`. LINK
is a full https link, or a bare file name under the CDN folder that `scary/config.json` names (`raw_base`). Other
keys (`title`, `youtube`) are free. The file names the place: `<slug>.mp4` and `<slug>-thumb.jpg` in the channel's
folder. Nothing posts from these files and no workflow starts on them (the queue aside, which is the posting queue).

| Folder on main | Whose videos | Parts | Lands in |
|---|---|---|---|
| `scary/queue/*.json` | The Dark Told Me, short (the posting queue itself) | `en`, `ar` | `dark-told-me/<channel>/videos/` |
| `scary/long/*.json` | The Dark Told Me, long | `en`, `ar` | `dark-told-me/<channel>/long/` |
| `youtube/long/*.json` | Build-It, long | `en`, `ar` | `build-it/<channel>/long/` |
| `yallah/long/*.json` | Yallah Say, long, once they leave git | `ma`, `pa` | `yallah-say/<channel>/long/` |

A long video that no such file names exists only on the CDN. A remade video gets a new link in the same file: the
computer saves the new one in the same place and moves the old one to `_versions/`. Build-It's long videos are made
since Dec 17 2026 and were never in git. Yallah Say's are on branch `yallah-media` today and are copied from there;
its list folder is ready for the day they move to the CDN.

It never deletes or overwrites, checks every file against git's own id, needs no password or token and stores none.
The cron job runs a pinned copy of the tool (`_code/pc_sync.py`), so a push to this public repo cannot change what
runs on his computer. `hub/storage/pc_sync_selftest.py` proves the tool with no network: a made-up repo with
branches, a made-up video host, made-up releases and a made-up home folder, the real commands run on them, every
file compared byte for byte in its place, and nothing that was once saved may ever be gone ("Media store test" runs
it on two Python versions).

| Version | Since | What changed |
|---|---|---|
| 3 | Dec 10 2026 | Files of GitHub releases and of the media store |
| 4 | Dec 17 2026 | Long videos of Build-It and Yallah Say from their list folders. A work branch gives only what it changed or added (before, two of them were copied whole, 20,000 files each). A download that breaks off in the middle is a failed file, not the end of the run. Every run names the tool's version in its log, and so does `status` |

### The media store: the temporary public copy

`hub/storage/media_store.py` keeps finished videos (and any other big file a job must hand on) as files of a GitHub
release instead of committing them. A release file is outside git, has a public link at once, and can be removed
for good. One release a project a month: `hub-media-<project>-<year>-<month>`, its tag on the small `hub-status`
branch so that it never pins main's history.

```
python3 hub/storage/media_store.py put  --project build-it media/ep131-velcro-en.mp4     # store, print the link
python3 hub/storage/media_store.py url  --project build-it media/ep131-velcro-en.mp4     # the link, for a poster
python3 hub/storage/media_store.py url  --project build-it --fallback "$OLD_LINK" media/ep131-velcro-en.mp4
python3 hub/storage/media_store.py list --project build-it
python3 hub/storage/media_store.py cleanup --project build-it --receipts R.json --done done.txt [--apply]
```

- A file keeps its repo path as its name (`main__media__ep131-velcro-en.mp4`), so the computer files it exactly
  where the same file went when it came from git, and no poster has to learn a new naming.
- `put` checks what GitHub stored (size and sha256) and never replaces other bytes without `--replace`.
- A new version first waits next to the old one (`<name>.hub-part`, in the release that holds the old one) and
  takes its place only once it is stored and checked, so a failed upload never leaves the store without the file.
  A half-finished upload of a cancelled run is cleared away by the next `put`, and an upload whose answer got
  lost is recognised by its bytes.
- Every link carries `?v=<id of this version>`: right after a file is replaced the bare link can still give the old
  bytes for a while (seen on GitHub, Dec 10 2026).
- In a workflow: `permissions: contents: write` and `env: GH_TOKEN: ${{ github.token }}`. No other secret.
- The life of one video: built by Actions, `put`, posted from its public link, saved on the computer within the
  hour, then removed here by `cleanup`.
- Who can read such a link (it answers 302, then the bytes come as `application/octet-stream` from a signed
  address; a HEAD request on that address answers 401, a GET works): Instagram fetched a release link in every
  test run of Dec 10 2026, on both Build-It accounts ("Media link test", nothing published). A direct upload from
  the runner to Instagram, with no link at all, worked once that day and has answered HTTP 400 since (six runs,
  two videos, both accounts, request as Meta documents it), so nothing relies on it. The owner took that step out
  of the automatic check on Dec 10 2026; it runs only when "Media link test" is started by hand with "direct"
  switched on.
- Buffer reads such a link too (Dec 13 2026, Build-It's English key, "Media link test" with `buffer: draft`): a
  draft made with a store link inside the post came back within seconds with the file's true size (1080x1920) and
  length (69.3 s) and a cover picture made by Buffer, and the test removed the draft again. Nothing was sent.
  What the same test read from the posts that wait at Buffer (`buffer: posts`): Buffer looks into a file at the
  handover and goes on naming the link it was given as the file's address (an uploaded file gets an address at
  Buffer instead), and its own troubleshooting page says that a link which expires before a post is due makes
  that post fail. So count on Buffer reading the link again when it sends. Two rules follow. A poster hands
  Buffer the plain release address, never the short-lived signed address that it forwards to
  (`requests.head(..., allow_redirects=True).url`, as `scripts/post.py` does for a Pages link, would return
  exactly that one). And a file stays in the store until its post is out.
- A post was really sent from a store link on Dec 15 2026: the English TikTok of Build-It's build 201, the one
  post that `store-links.txt` named. The posting run of Dec 14 handed Buffer the store's link (`"media": "store"`
  in `state/ep201-handdryer.json`), Buffer showed the file as read the same day ("Media link test" with
  `buffer: posts`: ready, 1080x1920, 75.9 s, "a media store link"), sent it at its time, and TikTok's public page
  listed the video an hour later, with nothing missing on the account. Still to prove: a reel that Instagram
  fetches from a store link for a real post (`scripts/ig.py` keeps the old link), and a YouTube post through
  Buffer.
- Buffer's newer way needs no link at all: the file is uploaded ahead of the post and the post names the stored
  file (https://developers.buffer.com/guides/hosting-media). The same test asked for it (`buffer: link,bytes`):
  Buffer answers 403 "insufficient_scope" to the Build-It English key. It needs a key that was made with the
  `assets:write` right, and making keys is the owner's.
- Who cannot: a web page. A release link carries no `access-control-allow-origin` header (a raw link has `*`), and
  the YouTube Studio route downloads the video inside the Studio page (`youtube/desk_fast.js`). That route keeps
  its throwaway `uploads` branch until the YouTube uploader reads from the computer's own copy.
- `cleanup` removes a file only when three things hold: the computer's receipt lists the same sha256
  (`_manifest/saved-from-releases.json`), the project's own list says its posting is finished, and it is at least
  3 days old. Without `--apply` it only says what it would remove.
- The computer holds no GitHub token, so its receipt is carried to the repo by a short daily hub check-in.
- A project switches side by side: first `put` next to the old commit, then post from the store link with the old
  link as `--fallback`, then stop committing the file (ignore rule), and only then let `cleanup` run.
- Who puts a video in the store: the hub, not the job that made the video. `hub/storage/store_feed.py` (workflow
  "Media store feed", `media-store-feed.yml`) compares a project's video folder as it is now with the folder as it
  was 3 days ago, and stores every video that came or changed there and that the store does not hold with its
  size. The bytes are fetched from git by the file's id and checked against that id, stored by the same code as
  `put --replace` (the branch is the truth), and the new link is asked once without a sign-in. Which job, pull
  request or person put the video on the branch plays no part. That was the gap of Dec 15 2026: until then one
  step of `produce.yml` fed the store, the new POV builds no longer went through `produce.yml`, and twelve videos
  (builds 202 to 205 and three Arabic question cuts) had no copy while nothing noticed.
  `python3 hub/storage/store_feed.py plan --project build-it` says what a run would store and reads only. A run
  that finds the folder as it was costs four reads of the API, and a video that is already there costs no
  download. One run takes at most 40 files and 1,500 MB; the rest waits for the next run. A video that cannot be
  fetched, stored or reached by its link fails the run, and the dashboard then shows the failed run. A video of
  exactly the same size as the stored version is not noticed as new (a poster is safe all the same: it compares
  the sha256). Its self-test (`store_feed_selftest.py`, a made-up GitHub on the runner) runs when the tool
  changes on a hub/ branch and when the workflow is started with `plan_only`.
- A video that is remade while a post with its store link waits at Buffer: the new version takes the place of the
  stored file under the same name in the same release, also when the month has changed since, so the link that is
  already out keeps its address and leads to the new version. The `?v=` mark is no part of the address: GitHub
  gives the same file for the true mark, a made-up one and none (checked on a stored video, Dec 15 2026). One
  limit, measured in four runs of "Media store test" on Dec 15 2026: a link that was asked shortly before the swap
  is still answered the old way for a while. It gave nothing (HTTP 404) right after the swap in one run, and the
  old bytes for under 20 seconds in one and for a little over 2 minutes in two. Asking again did not keep that
  alive. A link that was never asked, or last asked 4 minutes or more before, gave the new version at once, and
  the test checks the first of these. What Buffer shows or sends when the bytes behind a waiting post's link
  change is not tested: a post that must carry the new version is handed over again. (Until Dec 15 2026 a new
  version that came in a later month moved to that month's release, and the old link then found nothing for
  good.)
- Which posts take the store link is the hub's own list, `hub/storage/store-links.txt`. One line names a project, a
  posts file and a target (`build-it ep131-velcro en.tiktok`; a star stands for every posts file or every target).
  A poster asks `store_links.pick(...)` for each post and gets the store's link only when a line names the post,
  the store holds a whole file with the size and the sha256 of the file in the checkout, and the link, asked
  without a sign-in, leads to a file of that size. In every other case it gets nothing and goes on with the link
  it always used: a rule can only add a second way, and a post that no line names costs no request. A change of
  the list starts no poster; the next posting run reads it. Build-It's `scripts/post.py` asks this way, and the
  state record of a post that went out by a store link carries `"media": "store"` (the store must keep that file
  until the post is out). `python3 hub/storage/store_links.py pick <project> <path> <posts file> <target>` shows
  what a poster would get.
- "Media store test" (`media-store-test.yml`) proves all of this on GitHub with made-up files, cuts one upload off
  in the middle on purpose, and removes its own test release again. Before that it runs
  `store_links_selftest.py`: whole posting runs of the real `scripts/post.py` against a made-up GitHub and a
  made-up Buffer on the runner (no rule, one rule, a star rule, a store that fails), with no network. A second job
  of the same workflow, with no token at all, runs the computer tool's own test (`pc_sync_selftest.py`).

Where each project builds its public link today, which is where a store link goes in:

| Project | Finished video lands | Link built by | Read by |
|---|---|---|---|
| Build-It | `media/*.mp4` on main, and a copy in the store: since Dec 11 2026 by `produce.yml` (job collect, then a Pages build) for the builds it makes, since Dec 15 2026 by "Media store feed" for every video, whoever committed it | `scripts/post.py` `media_url()`: the store's link for a post that `store-links.txt` names; else Pages, else raw. It needs the file in the checkout for its size and its sha256 | Buffer (`post.py`; `requeue.py` and `move_up.py` ask the old way), Instagram (`ig.py`, the old way), the YouTube sheet (`yt_meta.py`, raw link) |
| Yallah Say | branch `yallah-media` (`yallah/save_videos.sh`) | `yallah/post_due.py` `video_url()`: `raw_base` of `yallah/config.json`, or the full link a queue entry carries | Buffer and Instagram (`post_due.py`), the long videos (`yallah/kit/tools/mklong.py` reads the Shorts by raw link) |
| The Dark Told Me | Higgsfield CDN, never in git | `yallah/post_due.py` and `scary/ig_post.py` with `raw_base` of `scary/config.json` | Buffer, Instagram. Nothing to switch: the computer copies from the CDN |
| Islamic | branch `isl-out`, one commit, kept 4 days (`islamic-render.yml`) | `raw_base` of `islamic-post/config.json` | the YouTube Studio route. Already temporary |

Two things to mind at a switch. A queue entry of Yallah Say may already carry a full link, so a store link needs no
new code there, but "give scheduled posts a remade video" adds `?v=<tag>` to the link and a store link has its own
`?v=`. And a file that a later job still reads (a Short that a long video is cut from, a voice take that is reused)
is "finished" only after that job: the project's own list decides, not the posting date.

Order of the move, each step only after the one before is confirmed:
1. inventory (done); 2. first copy on the computer, checked (done Dec 9 2026 PT: 9,628 files, 16.5 GB, every file
read back, the count of every folder equal to GitHub's); 3. new flow per project, side by side with the old one;
4. ignore rules for big files, only once a project's builds no longer commit media; 5. shrinking the old history,
only with Ahmad's yes (it rewrites every branch). Small assets that renders need (fonts, brand art) stay in git.

The hourly job is in the crontab of user `alex` (minute 17, log in `_logs/cron.log`). The pinned tool is swapped
only with Ahmad's own yes: the hub then names the commit and the file's sha256, and the computer checks both before
it swaps the file (the older tool moves to `_versions/_code/`). A newer version on main changes nothing on the
computer by itself.
`_manifest/saved-from-releases.json` lists what the computer holds of each release: it is the "saved" half of the
receipt the new flow needs before a temporary GitHub copy may be deleted.

What the history weighs (measured on the backup, Dec 9 2026 PT, `_manifest/history-report.txt`): 15.2 GB in 3,062
commits on 14 branches; 9.2 GB is media that branches hold today, 5.9 GB is media that exists only in old history,
and code, text and state together are 36 MB. Ahmad approved the shrink "in place when ready" on Dec 10 2026: it runs
only after he has confirmed the copy, after 2 to 3 good days on the new flow, and after one more yes right before it.

## What changed from the plan (and why)

1. **Adapters, not a big move.** Each `project.yml` points at the project's existing queue and state files, so the
   hub and dashboard work today and nothing that posts has to move. A project moves to the shared layout only when its
   lead agent migrates it, side by side.
2. **The numbers are built without a model.** A script in GitHub Actions builds `dashboard.json` every 30 minutes.
   The dashboard page cannot fetch other sites, so one small scheduled task ("Video Hub dashboard: copy the numbers
   every 2 hours") copies that file into the page. Each run is a short thread of its own that resolves itself when
   the copy worked and stays open with one line when it failed. If the task ever stops, the page shows the age of
   its data and the raw file stays at the link above.
3. **YouTube numbers without sign-in.** The public channel feed lists every upload (Studio, Buffer or anything else)
   with its views, so the dashboard sees all 6 channels without OAuth or ledgers.
4. **One Instagram secret reader** (`scripts/ig_secret.py`) used by all three posters today and by the shared
   publisher later. It understands every shape the secret could take and prints only its shape.
5. **Watchdog instead of self-re-arming chains.** A silent account or a failed workflow shows on the dashboard within
   30 minutes, whatever caused it. Fixed daily scheduled tasks replace the reminder chains in Phase 3. A chain that
   is still in use is named in its project's file (`restarts_itself`), so the dashboard says when it has ended:
   Build-It's `ig.yml` starts itself and the TikTok refill again, and on Dec 15 a longer gap between reels would
   have ended it without a failed run (found the same evening and fixed before it stopped).
6. **One clock for the hub.** GitHub's timer cannot carry a 24/7 schedule in this repo, so the hub has its own clock
   with one table (see "The hub clock"). It replaces the per-project clock workflows and waiting chains over time.
7. **TikTok is checked on TikTok.** "Handed to Buffer" is not "posted". The dashboard reads each account's public
   page and names every due post that did not appear.
8. **"Posted" is not "seen".** A video can go out on time and be shown to nobody. On Dec 10 2026 five English
   Build-It TikToks in a row had 0 to 2 plays hours after they went out, and on four YouTube channels (The Dark
   Told Me in both languages, both Yallah Say channels) most Shorts of the last days had under ten views, while
   the Shorts of late November had about a thousand each on four of the six channels. So the hub reads the views
   of every account's newest videos on the platforms themselves and warns when new ones stop being seen. The
   weekly "What's working" study starts from these numbers.

## Build order (status)

| Phase | What | Status |
|---|---|---|
| urgent | Instagram posters read `IG_ACCOUNTS` | done: PR 1 merged, first direct reels live Dec 9 2026 (PT) |
| 0 | Registry, project files, playbooks, dashboard data | done; dashboard page and HANDOFFs to come |
| storage | The computer becomes home for all media | first copy done and checked (Dec 9 2026 PT), hourly job on; release files and long videos added Dec 10; new flow per project next |
| 1 | One publisher for Instagram + TikTok, one queue format, Instagram Stories | next |
| 2 | Budgets in every voice step; Instagram insights, TikTok views; first style tests | after 1 |
| 3 | One lead-agent channel per project; fixed daily scheduled tasks; one YouTube uploader | needs Ahmad's yes per task |
| 4 | Measure a week before/after; decide on the Higgsfield runners | |
| 5 | Add a project from `_template` (Islamic first) | |

## Rules for every agent

- Never print, log, commit or ask for a secret. Secrets live only in GitHub Actions.
- Never click "Verify", Cloudflare or YouTube human checks; never type a password or a code. Stop and tell Ahmad.
- Never spend Higgsfield credits. Never call an ElevenLabs generation twice for one take.
- Deleting live posts, spending money, secrets and sign-ins are Ahmad's.
- Change, pause or delete an existing scheduled task only after its replacement worked 2-3 days side by side, and with
  Ahmad's yes.
- Fetch and rebase before pushing; other chats push to this repo all the time.
- A commit on main that touches `posts/`, `media/`, `config.yml` or `scripts/post.py` starts the Buffer workflow, which
  hands every past-due post to Buffer at once. Keep such changes out of unrelated commits, or end the message with
  `[skip ci]`.
- Report in short lines: what went live (links), what failed and why, what was done.
- Models: Fable 5.2 (max) builds the hub; every running agent is Sonnet 5.5 (medium); scripts do the rest.
