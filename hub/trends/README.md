# Trend studies

Plan section 10, part 1: what works for other channels in each project's niche, read from public numbers. One folder
per study. The findings go to `projects/<name>/whats-working/<date>.md`, one short report per project. A report holds
findings and proposed tests only: a test starts when Ahmad says yes and the lead agent enters it in its `PLAYBOOK.md`.

## 2026-12-10 (study 1)

| File | What it holds |
|---|---|
| `2026-12-10/hashtags.tsv` | 19 of YouTube's public topic lists: the tag, how many videos and channels YouTube counts under it, and the views of the 36 Shorts it lists (rounded as YouTube shows them; `?` marks a value that was not saved) |
| `2026-12-10/shorts.tsv` | 51 Shorts opened one by one: length, views, publish date, channel. `group` is the niche; `ours` are five of our own for comparison |
| `2026-12-10/feeds.tsv` | The newest 15 Shorts of 16 reference channels as `MM-DD/views` |
| `2026-12-10/about.tsv` | Start date, subscribers, total views, video count and country of 14 reference channels |

How it was read:

- YouTube's public pages without a sign-in: a tag's Shorts list (`/hashtag/<tag>/shorts`), a Short's page, a
  channel's Shorts feed (`/feeds/videos.xml?playlist_id=UUSH…`) and its About page. They were read from the owner's
  Chrome with the sign-in left out, about one page a second, because the hub's own machine cannot reach YouTube. No
  search was made and no video was played.
- Channel histories (uploads of 28 days with length and views) from vidIQ's public channel pages.
- Our own numbers from the dashboard data (`hub/build_status.py`) and YouTube Studio.
- Open-source projects from GitHub's repository search (stars, last push, licence).

How to read the numbers:

- A topic list shows what YouTube chose to show, so it holds winners only. Channels that tried the same and failed
  are not visible.
- A view counts each time a Short starts playing, so loops of 6 to 7 seconds collect views faster.
- Lengths were measured on the 46 reference Shorts in `shorts.tsv`, not on all 650 listed.
- A pattern in these numbers is not proof of a cause.

Not done in study 1:

- Nobody watched the videos (the plan gives that to Gemini), so first seconds, pace, captions and voices are not
  described.
- TikTok's public trend pages were not read.
- Captions could not be read: YouTube returned none without a sign-in and blocks most cloud machines.

A weekly version needs three things from Ahmad: a YouTube Data API key that he creates (free), so a job can read these
numbers without his browser; a Gemini key if the top videos should be watched; and his yes to a weekly task. None of
this is set up.
