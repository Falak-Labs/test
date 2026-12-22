# Islamic channel: posting

Prepared on Nov 29 2026 and **switched off** (`"enabled": false` in `config.json`). Nothing is sent until the owner has
made the accounts, saved the Buffer key and said go.

- Shorts (vertical, up to about 2 minutes): `queue/<slug>.json` holds the schedule, the same format as `yallah/queue/`
  with the account key `sa`. The workflow "Islamic posts" runs `yallah/post_due.py` with `YALLAH_DIR=islamic-post`.
- Long videos (16:9, about 10 minutes): YouTube Studio in the owner's Chrome, see `/YOUTUBE_STUDIO_UPLOAD.md`. The
  page can fetch them from the raw link on `isl-out` (every file there is under 90 MB).
- Videos: the workflow "Islamic render" puts them on the orphan branch `isl-out` and drops files older than 4 days,
  so a queue entry must go out within 4 days of its render (or render again).
- Buffer key: Actions secret `BUFFER_KEY_ISLAMIC` (never in a file or a message).
- Plan, format rules and the script approval steps live in the Claude project "islamice videos"
  (`claude/production-workflow.md`).
