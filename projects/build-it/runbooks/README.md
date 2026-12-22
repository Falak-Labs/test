# Runbooks

One short file per worker (scheduled task). A worker starts fresh, reads only its runbook and the playbook, does the
job, and ends with `python hub/log_run.py <project> <job> ok|failed "what" [links]`.

Every runbook has the same five parts:

1. **When**: the fixed cron time (America/Los_Angeles). No self-re-arming reminders.
2. **Model**: claude-sonnet-5-5 at medium effort (set on the scheduled task itself).
3. **Needs**: Chrome on alex-EVO-X3, or cloud only.
4. **Steps**: numbered, checkable. Scripts do everything that needs no judgment.
5. **Stop and report when**: a human check (Verify, Cloudflare, password, code), a budget line reached, a failure
   twice in a row. Workers never change the plan; they report to the lead agent and the dashboard.

Rules for every worker: never print, log or commit a secret; never spend Higgsfield credits; never call an ElevenLabs
generation twice for one take; deleting posts, spending money and sign-ins are Ahmad's.
