# Build-It "POV: you're a ___" (the series' style from the builds made Dec 15 2026 on)

Ahmad approved this style on Dec 15 2026, 6:54 AM PT ("Approve build it new style"), after the pilot ep202-suitcase.
It replaces the "Congrats, you just built X" 62-71 s animation for every NEW build. Old builds already made keep posting.

## One build
- A thing rides through a real machine or system, first person: a suitcase through an airport, a letter through a
  sorting centre, a coin in a vending machine, a car in a car wash, a plate in a dishwasher, a can in a recycling plant,
  a package on a delivery route, a credit card in a payment, a grain of wheat to bread, a drop of water through a
  treatment plant... One real system per build, never repeated (check kit/pov/USED.txt and add yours).
- 28-34 s, 9:16. Six pictures, five steps: picture 1 = the hook ("POV: you're a ___. And the next N minutes are wild."),
  pictures 2-6 = steps; a "STEP n · NAME" label on top during each step (Arabic: "الخطوة n · الاسم", Arabic digits).
- Word captions, 3 words a chunk, the key words yellow. A whoosh on each cut. Last 1.7 s: end card
  "TOMORROW:" / "POV: YOU'RE A <next build>" (Arabic: "بكرة:" / "تخيّل انك <...>").
- Script: ~75 English words, plain, one surprising true number or fact per step, no "congrats" line. The last line lands
  the trip ("Door closed. See you in Dubai."). Check every fact on the web before you write it.

## Pictures (Higgsfield, Unlimited only; never spend credits)
- In Chrome: higgsfield.ai/ai/image?model=gpt-image-2-6-sunburst, 9:16, 2K. The Unlimited switch is OFF on every page
  open: open the arrow next to the settings, switch Unlimited on, and generate only when the button reads "UNLIMITED".
- Prompts start "Ultra realistic photo, vertical, first-person POV from a <thing> ..." (GoPro look, wide angle, real
  place, real machines, natural light, no text, no logos). Prefix each prompt with a tag ("p203-1: ...") and find the
  result's URL with the Higgsfield show_generations tool; download them into the sandbox as b1.png ... b6.png.
- The same six pictures serve both languages.

## Voices (ElevenLabs MCP creative_generate_speech, eleven_v4, generations_count 1, one take, never a retry)
- English: Timothy lfBVYbXnblkOddWFfEIg. Arabic: Mansour 5HAezIQAaoSgJypcI0NP in his white Saudi dialect with easy
  words, no fusha (voices.yml, Nov 30 rule); the Arabic says "تخيّل انك ..." aloud for "POV".
- creative_get_flow_run_status returns the take's word times (media[0].words): save them as [[word,start,end],...]
  in v.words.json. Only when they are missing: python3 pov.py words v.mp3 en|ar.
- About 200 credits a voice, ~1,200 a day for 3 builds in 2 languages (budgets/elevenlabs.yml Build-It line 6,600).

## Render (Higgsfield sandbox, mcp__Higgsfield__sandbox_exec)
    mkdir -p ~/pov/fonts && cd ~/pov
    for f in pov.py fonts/Montserrat-ExtraBold.ttf fonts/Tajawal-ExtraBold.ttf; do
      curl -sfL -o $f https://raw.githubusercontent.com/Falak-Labs/test/main/kit/pov/$f; done
    mkdir ep203-en && cd ep203-en   # b1..b6.png, v.mp3, v.words.json, spec.json here
    python3 ~/pov/pov.py render spec.json      # ~1 min; run it with background:true and poll
- spec.json: see the docstring of pov.py. Cuts: picture 1 from 0 to the start of step 1's first word, then one cut
  per step at the first word of that step (+ offset 0.3), the last picture to the end; total = last word end + 2.3 s.
  Zoom 1.0->1.2 or 1.15->1.0, shake 4 on two of the cuts. Steps run from their cut to the next cut.
- Check 4 stills (ffmpeg -ss T -i out.mp4 -frames:v 1) with image_paths before you upload: captions inside the frame,
  Arabic joined and right to left, labels readable.
- Get it to GitHub: media_upload -> PUT with -H "If-None-Match: *" (412 = already there, compare the size) ->
  media_confirm. Then start .github/workflows/fetch-media.yml (items "ep203-<slug>-en.mp4=<cdn url> ..."), which keeps
  them in the release ai-media; download them into media/ with curl -sfL https://github.com/Falak-Labs/test/releases/download/ai-media/<name>
  and commit them with the posts file. The Claude container cannot reach the CDN itself.

## Posts file (posts/epNNN-<slug>.yml, the same shape as ep201-handdryer.yml)
- video: en/ar media/epNNN-<slug>-<lang>.mp4; hold: [en.youtube, ar.youtube, ar.instagram]; studio: 1 (the desk
  uploads both languages to Studio). title "POV: You're a Suitcase at the Airport 🧳" (Arabic "تخيّل انك شنطة سفر في
  المطار 🧳"); text = the script as plain sentences + one question to the viewer; next = the next build's thing;
  seo = one plain sentence of keywords; max 4-5 hashtags.
- Times and slots exactly as HUB NOTE C of the midday task (EN 06:00/08:30/11:00 PT, AR 00:00/03:00/06:00 PT, evening
  slots when the midday ones are taken; English TikTok 2 h after the previous English TikTok, Arabic TikTok 3 h after
  the previous Arabic one). Commit with "[skip ci]", then dispatch post.yml.

## Notes
- Dec 15 2026 (hub midday run, 203-205): queuing many prompts fast on higgsfield.ai drops some. Clicking Generate
  only 2 s apart while 4 were already running lost 4 of 18 (no job was made, nothing charged). Wait ~8 s between
  clicks, then check show_generations for every "pNNN-k" tag before rendering; redo the missing ones.
- The Unlimited switch stayed on for all 18 generations in one page visit; it is off again after a reload.
- sandbox_exec refuses a base64 blob in the command; write specs and word lists into the sandbox as plain JSON
  heredocs instead (about 4 KB each is fine).
- Render takes ~1 min a language; two background jobs can run at once.
