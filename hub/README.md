# Video Hub

One hub that runs every video project (Build-It, The Dark Told Me, Yallah Say, and the next ones) around the clock,
with one dashboard and one place to talk. This is the build of `hub/PLAN.md` (Ahmad's brief of Dec 10 2026), with
the changes listed under "What changed from the plan".

```
                 Ahmad
                   |
               HUB CHAT  ----- reads ----->  DASHBOARD PAGE  <---- hub-status branch (dashboard.json, every 30 min)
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
        hub/build_status.py ..... builds dashboard.json (no model, no secrets)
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

## Dashboard data

`hub-status.yml` runs every 30 minutes (and on any change to the hub files), reads only the small files it needs
(sparse checkout: the repo is ~6 GB of media and a full checkout takes ~5 minutes), and writes one JSON:

- per project: series, daily output, scheduled tasks, last runs (`runs.jsonl`), workflow health;
- per account (18 today): last post with link, next post, posts and failures in 24 h, the last error;
- YouTube, all 6 channels: the latest uploads, their views and the subscriber count, from YouTube's public pages
  (no sign-in; watch hours still need the one-time OAuth per channel);
- ElevenLabs allowance vs use; Buffer quota; the YouTube timetable;
- warnings: a failed post, an account silent for 36 h, nothing queued, a failed workflow, a budget over its line.

It is force-pushed as a single commit to the branch `hub-status`, so main gets no extra commits and Pages is not
rebuilt: `https://raw.githubusercontent.com/Falak-Labs/test/hub-status/dashboard.json`.

## What changed from the plan (and why)

1. **Adapters, not a big move.** Each `project.yml` points at the project's existing queue and state files, so the
   hub and dashboard work today and nothing that posts has to move. A project moves to the shared layout only when its
   lead agent migrates it, side by side.
2. **No copy routine for the dashboard.** The page reads the JSON straight from the `hub-status` branch. One less
   model run every 30 minutes, nothing to break, and the data is fresher.
3. **YouTube numbers without sign-in.** The public channel feed lists every upload (Studio, Buffer or anything else)
   with its views, so the dashboard sees all 6 channels without OAuth or ledgers.
4. **One Instagram secret reader** (`scripts/ig_secret.py`) used by all three posters today and by the shared
   publisher later. It understands every shape the secret could take and prints only its shape.
5. **Watchdog instead of self-re-arming chains.** A silent account or a failed workflow shows on the dashboard within
   30 minutes, whatever caused it. Fixed daily scheduled tasks replace the reminder chains in Phase 3.

## Build order (status)

| Phase | What | Status |
|---|---|---|
| urgent | Instagram posters read `IG_ACCOUNTS` | done (branch `fix/ig-accounts-secret`) |
| 0 | Registry, project files, playbooks, dashboard data, dashboard page | done; HANDOFFs to save |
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
- Report in short lines: what went live (links), what failed and why, what was done.
- Models: Fable 5.2 (max) builds the hub; every running agent is Sonnet 5.5 (medium); scripts do the rest.
