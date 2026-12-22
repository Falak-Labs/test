# Video Hub: full plan and starting brief

Written Dec 10, 2026 for Ahmad (also "Alex"), time zone America/Los_Angeles. This file is the starting brief for a new Claude project that designs and builds the hub. Upload it together with the three handoff docs from Dec 10:

- `HANDOFF-How-to-build-videos.md` (Build-It: Congrats Engineer / Kef Tenbeni)
- `HANDOFF-Scary-videos.md` (The Dark Told Me)
- `HANDOFF-Yallah-Say.md` (Yallah Say)

The handoffs hold the exact recipes, ids, voices, prompts and fixes for each project. This file holds the design, the rules and the build order. Where they disagree, this file wins for design and the handoff wins for how a project makes its videos.

No passwords, keys or codes are in this file. Secrets are named only.

---

## 0. Ahmad's goal, in his words

> "I wanna build one project, has the 3 projects I am working with. Each one has its own schedule and build and post and everything. I wanna have one Artifact to review everything live and what got posted and how is every account doing. And I wanna be able to talk to each orchestrator for each project. And it has its own agents working on my videos and stuff, and if we gonna change something. I wanna be able to expand and add more projects. Easy for me to use and add and talk to one chat and manage everything."

> "Use Google AI Pro (Gemini, NotebookLM) to generate pics, videos, whatever smart to use. We need to update our videos styles and speech, and change the way we present our contents. We are not doing great much. Use GitHub and trending videos to learn how to get in trend and get more attention."

> "Fable at max to have the best design and build. Then all the agents will run on Sonnet 5.5 medium. We need a smart plan to use ElevenLabs to have enough for the month; later we gonna add more accounts."

> "IG_SYSTEM_TOKEN was a wrong guess. The right one is IG_ACCOUNTS."

Standing preferences he has stated:
- Never ask him to check prices, availability or anything Claude can check itself.
- Posting: always try every method to post.
- Short mobile messages. Report what went live (links), what failed and why, what was done.

---

## 1. The decision in one paragraph

One hub chat talks to Ahmad. Each video project gets its own lead agent (orchestrator) in its own Claude channel, which owns that project's playbook, schedule and workers. Workers are scheduled routines that follow a written runbook in the repo. All Instagram and TikTok posting goes through one shared publisher in GitHub Actions; YouTube stays in YouTube Studio in Ahmad's Chrome, run by one uploader on one timetable. One dashboard page shows every project and account. Fable 5.2 at max effort designs and builds the hub once; every agent that runs afterwards uses Sonnet 5.5 at medium effort; plain scripts do everything that needs no judgment.

---

## 2. What exists today (Dec 10)

### Projects and accounts (18 accounts)

| Project | YouTube | Instagram | TikTok | Daily output |
|---|---|---|---|---|
| Build-It | @congratsengineer (EN, UCDkfxHa7q5Ea0OoiSSi8DHA), @kef.tenbeni (AR, UC8qDuZpMDQXRrowaNp29vow) | congratsengineer, kef.tenbeni | Congrats Engineer, Kef Tenbeni | 6 builds x 2 languages = 12 Shorts, plus the 4-minute show (2 long, 2 Shorts) |
| The Dark Told Me | @TheDarkToldMe (UCXm0SVD8jw0hv7dhL2KsjXA), @TheDarkToldMeAR (UCzwjwEz-9pso6UiPg9-6QSA) | thedarktoldme, thedarktoldmear | thedarktoldme, thedarktoldmear | 1 story: 2 long videos + 6 Shorts |
| Yallah Say | @YallahSayMa (UC_c7QhlukkSAR-qHKeSvkPA), @YallahSay-Pa (UCXJLd8EVa_XOLnQwnfxtoxw) | yallahsayma, yallahsaypa | yallah.say, yallahsaypa | 3 lessons x 2 dialects = 6 Shorts + 2 long videos |

About 32 YouTube uploads a day, all through Studio in Ahmad's Chrome on the computer "alex-EVO-X3". All six YouTube channels sit under one Google login.

### Who runs what today

| Job | How | Model | Id |
|---|---|---|---|
| Build-It midday production (builds 1-3) | Routine, daily 11:23 PT | Sonnet 5.5 | trig_01ALubp472TNeQtwzvYgGG9A |
| Build-It evening production (builds 4-6 + numbers study) | Routine, daily 18:37 PT | Sonnet 5.5 | trig_018LnswgiUywWnrkauA1Ujhd |
| Build-It 4-minute show | Routine, daily 13:17 PT | Sonnet 5.5 | trig_018AnffWmT1851DDCqrhrSCz |
| Higgsfield runners | Routines, hourly at :08 and :44, use Ahmad's Chrome | Sonnet 5.5 | trig_016hZ7y3HSktsrgbo86WDWGP, trig_01NPjox2BW13X1wFiNq8vZ6Q |
| Build-It YouTube rounds | Self-re-arming reminders that wake the big "Build it" chat, 16:45 and 21:30 PT | the chat's model | trig_018CckioZqvc3L5ZHG2Uvinw, trig_01HTSbJVnu2AfXUTP9iqHwv9 |
| The Dark Told Me daily round | Self-re-arming reminder, 13:40 PT, bound to alex-EVO-X3 | the chat's model | trig_012QLGaxJPm4xUH2oa64njGZ |
| Yallah Say daily run | Self-re-arming reminder, 19:20 PT (03:20 UTC) | the chat's model | trig_01FfB2mvimGbjgT5EGCvwAWM |
| TikTok catch-up (one-shot) | Dec 10 08:30 UTC | | trig_01FAQGgT8F4hSjr8ZvVScPCo |
| Instagram (Build-It) | GitHub Actions `ig.yml`, `scripts/ig.py`, cron 11,41 | none | |
| Instagram (The Dark Told Me) | GitHub Actions `scary-ig.yml`, `scary/ig_post.py` | none | |
| Instagram + TikTok (Yallah Say) | GitHub Actions `yallah-post.yml`, `yallah/post_due.py` | none | |
| TikTok (Build-It) | `post.yml`, `scripts/post.py` via Buffer | none | |
| TikTok (The Dark Told Me) | `scary-post.yml` running `yallah/post_due.py` with `YALLAH_DIR=scary` | none | |

Also in the main channel: Morning brief and Heartbeat (leave them alone). "Daily social accounts check" (trig_01RmwqnF6rdRjprQQMV3FRop) was switched off on purpose on Nov 27; do not switch it back on unasked.

### Shared pieces
- **Repo** `Falak-Labs/test` (public). Folders `kit/`, `posts/`, `state/`, `youtube/`, `yallah/`, `darija/`, `scary/`, `higgsfield/`, `media/`, `scripts/`. Other chats push often: always fetch and rebase before pushing.
- **Secrets (names only):** `ELEVENLABS_API_KEY`, `BUFFER_KEY_EN`, `BUFFER_KEY_AR`, `BUFFER_KEY_MA`, `BUFFER_KEY_PA`, `BUFFER_KEY_SCARY_EN` (falls back to `SCARY`), `BUFFER_KEY_SCARY_AR` (falls back to `SCARYAR`), `MAROC`, `PAL`, `IG_ACCOUNTS`. Secrets cannot be listed or read from the sandbox.
- **ElevenLabs** Pro plan, 613,234 characters a month, resets on the 22nd (Dec 22 19:15 UTC). About 200,200 were left on Dec 9 at 15:50 PT.
- **Buffer** free plan for TikTok: 10 queued posts per channel; Arabic TikTok sometimes flagged "potential spam" (requeue 3+ hours later).
- **Meta app** "Falak Poster" (App ID 2528402744353242, portfolio Ultra Baaz 4319185338171002), one token for all 6 Instagram accounts, 50 posts per account per 24 h.
- **Higgsfield** Plus plan: free unlimited pictures on the website until Jan 13, 2027 (The Dark Told Me uses it for every picture); free Seedance video ended Nov 28; never spend Higgsfield credits; the sandbox (`sandbox_exec`) and storage (`media_upload`) are used by The Dark Told Me.
- **Video hosting is split three ways:** GitHub Pages `media/` (Build-It), branch `yallah-media` (Yallah Say), Higgsfield's storage (The Dark Told Me).
- **Queue formats are split three ways:** `posts/*.yml`, `yallah/queue/*.json`, `scary/queue/*.json`.
- **Google AI Pro** plan (see section 9).

### What hurts today
1. Self-re-arming reminders break silently (the YouTube desk stopped Nov 26 to Nov 29).
2. The same work is built three times (three Instagram scripts written Dec 9-10).
3. Each daily round wakes a very long chat, which re-reads its whole history first.
4. Three chats share one Chrome, one Studio channel switcher and one Higgsfield account, on clashing times.
5. Nobody sees all accounts in one place; nobody reads subscriber or watch-hour numbers.
6. ElevenLabs credits run out before the monthly reset at today's pace (section 8).

---

## 3. Urgent before the hub exists: the Instagram secret

The real Instagram secret is **`IG_ACCOUNTS`** (Ahmad, Dec 10). `IG_SYSTEM_TOKEN` was a wrong guess and does not exist; Build-It's Instagram check on Dec 10 stopped with "IG_SYSTEM_TOKEN is not set".

All three Instagram scripts read the wrong name:
- `scripts/ig.py` + `.github/workflows/ig.yml` (Build-It)
- `scary/ig_post.py` + `.github/workflows/scary-ig.yml` (The Dark Told Me; also reads `IG_ACCOUNTS`, but as account ids)
- `yallah/post_due.py` `ig_post()` + `.github/workflows/yallah-post.yml` (Yallah Say)

The first direct Instagram posts are due Dec 11 (The Dark Told Me Chellah EN Shorts from 09:00 PT; Yallah Say lesson 61). They fail until the scripts read `IG_ACCOUNTS`.

What `IG_ACCOUNTS` holds is not known: it may be the token alone, or JSON with the token and account ids. The fix:
1. Add one workflow step that inspects the secret **without printing it**: report only its length, whether it parses as JSON, and if so its key names and how many entries. Never echo, log or commit the value.
2. Point every Instagram script at `IG_ACCOUNTS`, reading the token (and ids, if present) from it.
3. Run the existing account check (`python scripts/ig.py check` via `ig.yml` workflow_dispatch `cmd=check`) and confirm all 6 accounts answer. `@yallahsayma` comes through `/client_instagram_accounts`, the rest through `/owned_instagram_accounts`.

In the new hub, this becomes one shared Instagram publisher (Phase 1).

---

## 4. Architecture

```
            Ahmad
              |
          HUB CHAT  ---- reads ----> DASHBOARD PAGE (all projects, all accounts)
     /        |        \
Build-It   Dark Told Me   Yallah Say      <- lead agents, one Claude channel each
   |            |            |
 workers     workers      workers         <- routines with a fixed model, each runs one runbook
   \            |            /
    SHARED BACKBONE (repo Falak-Labs/test)
    - projects.yml (registry)
    - projects/<name>/ (settings, playbook, queue, state)
    - one publisher: Instagram (Meta API) + TikTok (Buffer)
    - one YouTube uploader (Studio in Ahmad's Chrome) on one timetable
    - budgets: ElevenLabs, Flow credits, Buffer, Meta, YouTube upload caps
    - status/dashboard.json (built by a script)
```

### Hub (the main chat)
- Answers "how are we doing", using the dashboard data.
- Passes changes to the right lead agent ("tell Yallah Say to try a new hook") and posts the answer back.
- Adds new projects (section 7).
- Raises warnings: a missed round, Chrome offline, a budget running low, a failed post.

### Lead agents (one channel per project)
- Own the project's `PLAYBOOK.md`, `project.yml` and routines.
- Ahmad can open the channel and talk to it directly, or go through the hub.
- Every agreed change is written into the playbook; workers follow it from their next run. The lead agent reports what it changed.
- Run on demand (when Ahmad talks or a weekly review is due), not all day.

### Workers (routines)
- One runbook each, short, in the repo: e.g. `projects/build-it/runbooks/produce.md`, `upload-youtube.md`.
- Fixed daily cron times (no self-re-arming chains). Model set explicitly on every routine.
- Never change the plan; they report problems to the lead agent and the dashboard.
- Each run writes a one-line result to `projects/<name>/state/runs.jsonl` (time, job, ok/failed, what, links).

### Shared backbone (repo layout to move toward)

```
projects.yml                      # registry: name, channel, accounts, enabled
projects/_template/               # copy to add a project
projects/<name>/project.yml       # accounts, schedule, models, budgets, voices
projects/<name>/PLAYBOOK.md       # how this project makes videos (from its HANDOFF)
projects/<name>/HANDOFF.md        # the Dec 10 handoff, kept as history
projects/<name>/runbooks/*.md     # one per worker
projects/<name>/queue/            # posts waiting, one shared format
projects/<name>/state/            # per-post status, runs.jsonl
publisher/                        # one Instagram + TikTok publisher, one limits file
budgets/                          # elevenlabs.yml, flow.yml, usage logs
youtube/                          # uploader runbook, timetable, ledger
status/dashboard.json             # built by a script for the dashboard
```

Move one project at a time; keep old paths working until a project has moved.

### One queue format (proposal)
```yaml
id: <project>-<slug>-<lang>
project: build-it
lang: en | ar | ma | pa
type: short | long
video_url: https://...        # one host per project is fine; the publisher only needs a public URL
thumb_url: https://...         # long videos
title: ...
caption: ...
hashtags: [..]                 # max 5 for Instagram/TikTok
at:                            # UTC per platform
  youtube: 2026-12-11T14:00:00Z
  instagram: ...
  tiktok: ...
hold: [youtube]                # platforms not to post automatically
```

### One publisher
- Instagram: Meta Graph API with `IG_ACCOUNTS`; flow = create REELS container, poll `status_code` once a minute up to 5, publish, save id and link; plan for 50 posts per account per 24 h (Meta's page now says 100, an older line says 50), stories included; space posts.
- TikTok: Buffer with the existing keys; one quota file across all projects (10 queued per channel); Arabic "potential spam" = requeue 3+ hours later, 45 min away from the account's other TikToks.
- Writes `state/` per post: `status`, `link`, `error`, `via`.
- Runs on GitHub Actions cron plus a trigger on queue pushes (crons on this repo run late; pushes are reliable).

### One YouTube uploader
- Studio in Ahmad's Chrome via the Claude in Chrome extension, reusing the proven page scripts (`youtube/desk_fast.js` for Build-It, `scary/studio_runner.js` for The Dark Told Me, Yallah Say's procedure in its handoff section 6.6).
- One timetable so the channel switcher is never used by two jobs at once. Proposed (PT):

| Slot | Channels |
|---|---|
| 13:45-15:15 | The Dark Told Me EN, then AR |
| 16:45-17:45 | Congrats Engineer, then Kef Tenbeni |
| 19:30-20:30 | Yallah Say Ma, then Pa |
| 21:30-22:00 | Build-It checks and fixes |

- Each upload must show "Upload complete"/"Checks complete" before switching channel. Never click "Verify", type a password or a code.
- Upload caps: The Dark Told Me saw "Daily upload limit reached" after about 6 per channel per 24 h; Build-It runs 8 per channel per day on verified channels. Keep a per-channel count in the ledger and stop before the cap.
- Leave Studio on The Dark Told Me EN at the end (what the other chats expect today).

---

## 5. Dashboard

One Claude page (artifact) with its own database.

**Data flow:** a GitHub Actions job (no model) runs every 30 minutes, reads `projects.yml`, every project's `state/`, the YouTube ledgers, Buffer metrics, Instagram insights and YouTube public counts, and writes `status/dashboard.json`. A small routine (Sonnet 5.5 medium) copies it into the page's database. "Live" means up to about an hour old. Confirm in the build that a routine can write to the page's database; if not, the page reads the JSON from a public URL.

**Shows:**
- Per project: today's rounds (ran, missed, failed), next round, anything waiting on Ahmad.
- Per account (18 rows, grouped by project): last post with link, next post, failures in 24 h.
- Growth per YouTube channel: subscribers, views, watch hours, against YouTube's bar: 1,000 subscribers and 4,000 watch hours until Feb 1, 2027; after that, new applicants need 8,000 watch hours in 365 days or 20 million Shorts views in 90 days (YouTube's own announcement). Channels that qualify and apply before Feb 1, 2027 join under today's rules.
- Instagram views and followers (insights); TikTok views per post (Buffer).
- Budgets: ElevenLabs used vs allowance per project; Flow credits; Buffer queue; Meta 50/day.
- Warnings: a missed round, Chrome offline, a budget over its daily line, a failed post.

**Can't show yet:** TikTok followers (Buffer gives post views only); YouTube watch hours need a one-time sign-in per channel with Ahmad's Google Cloud OAuth app "Yallah Live" (subscriber and view counts need no sign-in).

---

## 6. Talking to the lead agents

- In the hub: "Tell The Dark Told Me to make stories 3 minutes long." The hub sends it to that channel and posts the answer back.
- In the channel: open it and talk as today.
- Every change lands in the playbook; workers follow it from their next run.
- Bigger changes (new series format, new channel voice, more videos per day) wait for Ahmad's yes.

---

## 7. Adding a project

1. Ahmad tells the hub the idea (the Islamic videos are the first planned test).
2. The hub opens a channel for it (with his yes).
3. The new lead agent copies `projects/_template`, fills in accounts, schedule, voices and an ElevenLabs allowance, and makes one trial video for him to judge.
4. On approval it writes the playbook and runbooks and sets its routines. The dashboard picks it up from `projects.yml`.

Each new project needs its own ElevenLabs allowance (section 8).

---

## 8. ElevenLabs: a budget that lasts the month

### Where the credits go today (from the handoffs)
| Project | Per day today | Source |
|---|---|---|
| Yallah Say | about 10,000 | Yallah handoff ("~10,000 credits per day for the 3x2 plan", ~825 per Short per dialect plus kids lines and re-records) |
| The Dark Told Me | 5,000-5,900 | Scary handoff (per-story counts: 4,761 to 5,866) |
| Build-It | about 13,200 | Build-It handoff (about 1,300 EN + 900 AR per build, older estimate) x 6 builds; the show is extra unless it reuses build takes |
| Other chats | spikes (about 20,000 extra on Dec 8-9) | Scary handoff |
| **Total** | **about 29,000** | about 870,000 a month against 613,234 |

### Monthly budget (613,234 a month, resets on the 22nd)
| Project | Allowance per day | Per month | How it fits |
|---|---|---|---|
| The Dark Told Me | 5,500 | 165,000 | No change: one story a day. Long videos count toward watch hours. |
| Yallah Say | 6,000 | 180,000 | Record fixed lines once and reuse them (intro, quiz frame, "good job", follow line, end card); record only new words and sentences; force a re-record only after the pronunciation check fails. If it still runs over: 2 lessons per dialect per day. |
| Build-It | 6,600 | 198,000 | 3 builds a day in both languages (about 2,200 each). The show reuses that day's build takes. Write scripts to length before voicing (count characters against each voice's speed), so nothing is voiced twice. |
| Reserve | about 2,300 | 70,000 | Re-records, voice tests for the style upgrade, a trial of a new project. |
| **Total** | **about 20,400** | **613,000** | |

The trade-off is Build-It going from 6 builds a day to 3. Ahmad decides; the other way to keep 6 is a bigger plan.

### Rules every voice step follows
1. One budget file `budgets/elevenlabs.yml` with each project's daily and monthly allowance and the reset day (22nd).
2. Before and after every voice job, read the account usage (ElevenLabs connector `account_get_usage`, or `darija/tools/credits.py` in Actions) and append to `budgets/elevenlabs-usage.jsonl` (time, project, characters).
3. A project over its daily line stops voicing for the day, builds what it can, and reports. Under 15,000 left in the month: tell Ahmad before recording anything.
4. Never call a generation twice for one take (it charges twice); reuse saved takes; respell names in the voice text only.
5. Only the hub's projects use the key. Other chats that burn credits (the Dec 8-9 spike) should move into the hub or stop voicing.

### Adding more accounts later
- Each new project like these needs about 5,000-6,000 a day (about 165,000 a month).
- ElevenLabs' pricing page (checked Dec 10): Pro $99/month for 600k credits; Scale $299/month for 1.8M credits; Business $990/month for 6M. Scale covers today's full pace (about 870,000) plus about five more projects.
- Cheaper voices to test (not proven for Arabic dialects): Gemini's text-to-speech through the Gemini API (Ahmad's Google AI Pro includes $10 a month of Google Cloud credits; quality and cost not yet checked), and the free "Easton" voice Build-It used before Nov 23 for English. Flow (Veo) clips come with their own sound, good for effects, not for a steady narrator.

---

## 9. Google AI Pro (from Google's own pages, Dec 10)

| Tool | What Pro gives | Use |
|---|---|---|
| Flow (Veo 3.1 / Omni Flash video) | 1,000 Flow credits a month | B-roll, scene clips, story visuals (replaces the free Higgsfield video that ended Nov 28) |
| Nano Banana images (Gemini, AI Studio) | Expanded limits | Thumbnails, story frames, characters that stay the same; replaces Higgsfield's free pictures after Jan 13, 2027 |
| Gemini (Gemini 4 Neon, 1M-token context) | Expanded limits | Watching competitor videos, script review, second-opinion checks on Arabic and Darija |
| Gemini Notebook (NotebookLM) | Up to 300 sources per notebook, more Audio/Video Overviews | One notebook per project: playbook, best videos, weekly trend reports |
| Flow Music | 10,000 credits a month | Series music and stings |
| Google Developer Program | $10 Google Cloud credits a month | Light Gemini API use from scripts |

How agents reach it:
- **Main way: Ahmad's Chrome**, signed in to the Google account that holds AI Pro, the same way the Higgsfield runners work today. Uses the plan's limits, costs nothing extra.
- **API (small):** Google says plan benefits apply on its own pages; API keys are billed separately. The $10 credit covers light use. Heavy Veo by API costs money and waits for Ahmad's yes.
- **Budget:** `budgets/flow.yml` splits the 1,000 Flow credits a month between projects.
- Mark AI-made realistic content as altered/synthetic in YouTube Studio where YouTube's rules require it (The Dark Told Me already discloses).

---

## 10. Upgrading the videos

Ahmad: "We are not doing great much." The channels have never had their numbers read. The upgrade runs beside the build.

1. **Weekly trend study (read only, Sonnet 5.5 medium).** Gathers:
   - each account's best and worst videos from the dashboard data;
   - the most viewed recent videos in each niche (Arabic horror stories, English-for-Arabs lessons, how-it's-built explainers) from YouTube's public lists and TikTok's public trend pages;
   - open-source projects on GitHub for captions, editing and video automation that could improve the build.
   Gemini watches the top videos and notes the first 3 seconds, pacing, captions, voice and thumbnail. Output: one short "What's working" report per project, saved to the repo and that project's Notebook.
2. **Style tests, one change at a time.** The lead agent picks one change (hook style, voice, pace, caption size, thumbnail, a recurring character), runs it on a few videos beside the current style, and compares views and watch time after 7 days on the dashboard.
3. **Ahmad approves what sticks.** Winners go into the playbook.

First things to refresh:
- **Long videos first:** they count toward watch hours before the Feb 1, 2027 change.
- **Voices and speech:** test new voices and speaking speed within the reserve budget.
- **Visuals:** Flow clips and Nano Banana frames in place of stills, with one look per series.
- **Presentation:** a stronger first line, captions, a clear series name and number, a thumbnail per long video.
- **Topics:** from the trend study.
- **Variety:** The Dark Told Me's handoff notes YouTube removed large AI story-narration channels in Jan 2026 for identical structure and voice; keep structure varied, sources real, AI use disclosed.

---

## 11. Live streams and daily stories

Ahmad, Dec 10: "Can we set a plan to have my accounts go live and use the videos we have for each account to run in a loop? For more videos and record hours. Check the limits for IG, TK, YT and keep going live and end it then go again. Post stories every day? Running from my PC?"

### What the platforms say (checked Dec 10 on their own pages)

| | YouTube | Instagram | TikTok |
|---|---|---|---|
| Can it go live from his PC? | Yes. OBS (free) on alex-EVO-X3 with each channel's stream key. Needs a verified channel and no live restriction in the past 90 days; up to 10 active streams per channel, 3 per stream key. | Only through **Live Producer** on instagram.com, which Instagram says is "limited access". The stream key changes every time, so each live must be started by hand in the browser; it cannot run unattended. | Only with **LIVE Studio** or a stream key that TikTok grants. Needs age 18+ and usually 1,000+ followers; TikTok decides who gets PC access, and third-party guides say it now favours gaming streams. |
| Do live hours count toward monetization? | Only after the stream ends and stays **public as a video** (YouTube: unlisted, deleted or "not converted to VOD" streams don't count). So a stream counts the same way an uploaded long video does. | No watch-hour bar. | No watch-hour bar. |
| Is a loop of old videos allowed? | YouTube's monetization policy covers live streams. It refuses to pay for "repetitive or mass-produced" content and channels that feel repetitive "after watching several videos in a row", applied to the channel as a whole. A 24/7 loop of the same videos is the clearest example and could cost the whole channel its monetization, not just the stream. | Not banned outright, but a loop gets almost no live viewers. | TikTok stops recommending a LIVE that shares content not fit for the For You feed, and puts temporary limits on repeat cases. A loop of reposted Shorts is likely to be treated that way. |
| Daily stories | YouTube Stories ended June 26, 2023. The nearest thing is a Community post. | **Yes, by API.** The Instagram publishing API takes `media_type=STORIES`; Meta's page says 100 API posts per account per 24 h (an older line on the same page says 50). | Stories exist in the TikTok app; Buffer and TikTok's posting API have no stories option we can confirm. |

### The safe version I recommend

1. **YouTube, from his PC (the main win for watch hours).** Once a week per long-video channel, go live with a **curated marathon**, not a loop: for example "All 7 Chellah stories, back to back" on The Dark Told Me, or "1 hour of Darija lessons 1-20" on Yallah Say. Each marathon is a new 30-90 minute program with a fresh intro, chapter cards and a live chat moderator note. After it ends, keep it **public** so its hours count. Start and stop are automated with OBS on alex-EVO-X3 (OBS has a scheduler and a command line), on the same timetable as the YouTube uploader so they never clash.
2. **Even safer and cheaper: compilation long videos and Premieres.** Stitch the week's Shorts or episodes into one 15-30 minute long video with new connecting narration, and publish it as a Premiere. It counts as a public long video, uses almost no new ElevenLabs credits, and needs no live machine.
3. **Instagram live:** skip for now. It needs a hand start every time and access Instagram gives only to some accounts. If Ahmad wants it, it's his to start from instagram.com once a week.
4. **TikTok LIVE:** skip until an account passes 1,000 followers and TikTok offers it LIVE Studio; a loop there risks reach limits.
5. **Daily stories:** add Instagram Stories to the shared publisher (Phase 1): each day, one story per account made from that day's Short (a 15-second cut with a "new video" sticker line). No voice cost. Watch the 24 h post limit together with Reels.
6. **Never** a 24/7 stream of the same videos, never on a channel that is close to applying for monetization.

Check before the first live: are all six YouTube channels verified and free of live restrictions (the Yallah Say channels were not verified as of Dec 10)? The Yallah Say handoff mentions earlier looped live streams; the hub should check whether those streams are still public and how much they added.

Sources: YouTube monetization policy (support.google.com/youtube/answer/1311392), YouTube Partner Program eligibility (support.google.com/youtube/answer/72851), Get started with live streaming (support.google.com/youtube/answer/2474026), Instagram Live Producer (about.instagram.com), Instagram content publishing API (developers.facebook.com), TikTok community guidelines, accounts and features (tiktok.com/community-guidelines).

---

## 12. Models

| Job | Model |
|---|---|
| Designing and building the hub (this new project) | Fable 5.2 at max effort |
| Every running agent: hub, lead agents, production workers, script writing, Arabic and Darija, YouTube uploads, Higgsfield/Flow browser work, trend study, dashboard copy | Sonnet 5.5 at medium effort |
| Posting, stats pulls, dashboard JSON, voices (ElevenLabs calls from Actions), renders | No model: GitHub Actions scripts |

- Set the model (and effort, where the routine settings allow it) on every routine; today the self-re-arming reminders run on whatever model the big chat uses.
- All three handoffs agree on the split: research, scripts, Arabic dialects, looking at frames and fixing failures need judgment; uploads, workflow dispatch, queue files, ledgers and cleanup are checklist work. With one model for all, the saving comes from:
  1. short runbooks in place of long chats (each run starts fresh and reads only its runbook);
  2. scripts doing all deterministic work;
  3. the two hourly Higgsfield runners: their video source (free Seedance) ended Nov 28; if they no longer produce anything used, pausing them saves the most (Ahmad decides);
  4. fewer re-records and no repeated generations.

---

## 13. Ahmad's computer vs the cloud

| Needs alex-EVO-X3 on, Chrome open with Claude in Chrome, signed in | Runs in the cloud |
|---|---|
| YouTube Studio uploads for all 6 channels | Hub and lead agents |
| Higgsfield pictures (until Jan 13, 2027) and Flow / Gemini / Nano Banana in the browser | Scripts, voices (Actions), renders (Actions, Higgsfield sandbox) |
| Anything needing his own sign-ins | Instagram and TikTok posting, stats, dashboard |

Later: YouTube uploads through YouTube's API need Google's audit of the API project (videos from unaudited projects stay private) and a higher daily quota.

---

## 14. Rules for every agent

- Never print, log, commit or ask for any secret. Use secrets only inside GitHub Actions.
- Never click "Verify", Cloudflare or YouTube human checks; never type a password or a code. Stop and tell Ahmad.
- Never spend Higgsfield credits (use only free Unlimited, the sandbox and storage). Never call an ElevenLabs generation twice for one take.
- Deleting live posts or videos, spending money, changing secrets and sign-ins are Ahmad's.
- Change, pause or delete an existing routine only after the replacement has worked for 2-3 days side by side, and with Ahmad's yes. Keep the old chats for a week as backup.
- Always fetch and rebase before pushing; commits carry the session trailers.
- Report in short lines: what went live (links), what failed and why, what was done. Never ask Ahmad to check what an agent can check.

---

## 15. Build order

Each phase ends with a check that must pass before the next starts.

**Phase 0: registry, dashboard, trend report (read only)**
- Save the three handoffs as `projects/<name>/HANDOFF.md`; write `projects.yml`.
- Script that builds `status/dashboard.json` from existing state files, ledgers and the routines list; publish the dashboard page.
- First weekly trend study and "What's working" reports.
- Check: the page shows all 18 accounts with last post and next post; nothing that runs today changed.

**Phase 1: one publisher and the Instagram secret**
- Inspect `IG_ACCOUNTS` safely (section 3); one Instagram publisher reading it; TikTok via Buffer in the same publisher; one limits file; one queue format.
- Move each project's Instagram/TikTok to it, one at a time, side by side for 2-3 days.
- Check: every account posted through the publisher for 3 days with no double posts.

**Phase 2: budgets and growth numbers**
- `budgets/elevenlabs.yml` and the usage log in every voice step; Flow budget.
- Instagram insights, YouTube subscribers/views (and watch hours after OAuth), TikTok views on the dashboard.
- First style tests (section 10).
- Instagram Stories in the publisher (section 11); first weekly YouTube marathon or compilation Premiere on one channel.
- Check: the dashboard shows each project's ElevenLabs use against its allowance.

**Phase 3: lead agents and fixed routines**
- One channel per project: Yallah Say first (one daily run), then The Dark Told Me, then Build-It.
- Turn each self-re-arming reminder into a fixed daily routine with Sonnet 5.5 medium; one YouTube uploader on the timetable in section 4.
- Check: a full week with no missed round and no channel-switch clash.

**Phase 4: measure and tune**
- Compare a week of usage and results before and after; decide on the Higgsfield runners.
- Check: Ahmad sees the comparison on the dashboard.

**Phase 5: add a project**
- `projects/_template`; the Islamic videos as the first test.

**Later:** YouTube uploads by API after Google's audit; a computer that stays on for Chrome work.

---

## 16. Open questions for Ahmad (from the three handoffs and this plan)

1. **Instagram:** what format is `IG_ACCOUNTS` (token only, or token plus account ids)? The build can check its shape without showing it.
2. **ElevenLabs:** accept the budget (Build-It down to 3 builds a day), or move to a bigger plan?
3. **YouTube uploads:** keep them in Chrome on alex-EVO-X3, move to a computer that stays on, or YouTube's API later?
4. **More or longer videos:** Yallah Say at 5 Shorts + 2 long a day; The Dark Told Me long videos of 8+ minutes (more watch hours, about 60% more voice)?
5. **Hook cards:** keep Yallah Say's; test one on The Dark Told Me?
6. **Targets:** subscriber and watch-hour goals with dates per channel.
7. **Higgsfield runners:** still making anything used since Nov 28?
8. **Live streams:** start with weekly YouTube marathons and compilation Premieres (section 11), or skip live for now? Which channel first?
9. **Smaller ones:** delete the 4 "Processing abandoned" drafts on Kef Tenbeni; start Buffer's trial with Arabic Kef Tenbeni; leave the Arabic Chellah Instagram posts on Buffer; verify the two Yallah Say channels to lift the upload limit; save every picture prompt per story; which Google account holds AI Pro and is it the one in Chrome on alex-EVO-X3.
