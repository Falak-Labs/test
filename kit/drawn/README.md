# Drawn video styles (approved by Ahmad, Dec 16 2026 03:21 UTC: "Great that's the new plan")

Rule from Ahmad (Dec 16 00:02 UTC): videos are DRAWN in code by Claude. No AI-generated pictures or AI video (no Higgsfield images/video). ElevenLabs voice is fine.
All scripts here: Python + PIL frames piped to ffmpeg (1080x1920, 30 fps, libx264 crf 19, aac). Fonts: /home/user/draw/fonts = repo fonts (Poppins-Black/Bold, Tajawal-ExtraBold/Bold). Pillow needs RAQM for Arabic. No scipy needed.
Check 5-7 stills (ffmpeg -ss T before -i) before posting. Each day must be NEW content (new story / new race / new situations): never repost the same pilot.

## 1. The Dark Told Me: chat horror (pilot pilot_dark_chat_ar_v2.mp4, 62 s)
- Script: dark_chat2.py + chat.py (phone chat renderer; supports voice-note bubbles: msg dict with vn=<seconds>).
- Ahmad: longer, better sound effects, NO "قصة خيالية" label. Keep 55-65 s.
- Recipe: a text conversation at night (mom/brother/friend), hook overlay 0-3.4 s ("رسالة من أمي الساعة 2:47 الفجر"), 15-20 messages, a twist every ~10 s, synthesized SFX timed to the story (footsteps, knocks, door handle rattle, creak, riser, boom+sting, heartbeats, wind + hum bed, clock ticks), 1-2 short ElevenLabs lines (Fahad YCN2uLvOoKxKJtRmeub3 AR / George JBFqnCBsd6RMkjVDRZzb EN), one as a voice note, one muffled through the door (ffmpeg lowpass+echo). Ending: glitch + end card "تبي الجزء الثاني؟ / اكتب 1 في التعليقات".
- Loudness: after render, ffmpeg -c:v copy -af "volume=10dB,alimiter=limit=0.89:attack=3:release=80:level=false" (about -18 LUFS).
- EN version: same renderer with rtl=False and an English story.

## 2. Build-It: "RED vs BLUE" ball race (pilot pilot_buildit_race.mp4, 53 s)
- Scripts: race_sim.py (physics), ball2.py (render + audio), race_pick.json (the chosen pair).
- Two balls each in 10 spinning rings (top RED, bottom BLUE); first to escape wins. Each bounce plays the next note of a public-domain melody (now Grieg "Hall of the Mountain King"; rotate other public-domain tunes), ring breaks shatter, a pulse speeds up, "X TAKES THE LEAD!" banners on lead changes, "LAST RING!", winner card, "Comment your color for round 2".
- Pick each race by searching random gaps/spins/seeds (race_search idea: run simulate for ~150 combos, pick winner escape 46-52 s, loser 1 ring away, most lead changes). Alternate which color wins; vary colors/rules (3 balls, shrinking gaps, etc.) so it never looks like a template. Handle text @congratsengineer (change per account). AR version: same video with Arabic text overlays.

## 3. Yallah Say: "Spin the wheel, answer in English in 3 seconds" (pilot pilot_yallah_wheel_ma.mp4, 41 s)
- Script: wheel.py. Wheel of 8 places (ريسطو مطار طاكسي أوطيل سبيطار حانوت بنك خدمة), 3 rounds of 12.6 s: spin 3 s with clicks -> ding -> Darija question card + Ghizlane (OfGMGmhShO8iL9jCkXy8) -> 3-2-1 countdown beeps -> green English answer + English voice (Joe Tx7VLgfksXHVnoY6jDGU) -> end "شحال جبتي من 3؟ كتبها فالكومنتير / YALLAH SAY".
- Voice: one take for the 3 Darija questions, one take for the 3 English answers, cut by the word times ElevenLabs returns.
- New situations every video; Palestine channel: same game with a Palestinian voice and Palestinian wording.

## Notes
- Dec 16 (hub midday run, builds 206-208): race.py is the general renderer (2 or 3 balls, any ring count, shrinking gaps via race_sim's new `gaps` list) and makes EN + AR from one config file; race_find.py searches a rule in parallel (160 sims take ~5 s, 600 for more lead changes). The configs used are logged in USED.txt.
- Layout traps: a 12-ring arena (r0 76, dr 24) reaches radius 340, so side labels must start ~20 px inside the arena's top (else the 2-ball banner at y 990 hits the lower label); Arabic labels sit on the LEFT too and the small "حلقات باقية" is 30 px, or it touches the outer ring. With 3 balls, banners go in the subtitle line under the title.
- One-pass loudnorm lands ~2 dB under target on these plucks: race.py uses I=-12 + alimiter 0.84, giving -14.3 to -15 LUFS, peak about -0.5 dBFS.
- post.py counts "#2" in "Race #2" as a hashtag (TikTok limit 5): write "Race 2" in text/next/seo; only the title keeps "Race #2". Check with post.caption_for + post.check_post before pushing.
- Dec 17 (hub midday run, builds 209-211): the build configs (b = race.py config, r = rule, p = race_find pick) are now kept in kit/drawn/builds/ so a race can be rendered again; race.py's "out" path is /home/user/draw/<slug>. Run from a folder holding race.py, race_sim.py and the three json files. 400 sims (~20 s) gave 49-70 possible winners for the 2-ball rules, 50 for 3 balls with 6 tiny-gap rings. Titles may name the LOSING color ("Can ORANGE escape 15 rings?") so the title does not give the winner away.
- Dec 18 (hub midday run, builds 212-214, HUB NOTE J): first day of the three rotating styles. kit/drawn/safe.py holds the helpers; its Txt() writer centres and shrinks every text inside the phone safe zone (x 96-908; below y 860 only x 96-750) so nothing lands under TikTok's buttons. Put scenes there too: bridge deck at y 845 so the right side below 860 stays empty, blueprint drawings mapped to x 115-700, size comparison centred at screen x 420. One script per build in kit/drawn/builds/ (python3 epNNN_x.py [en|ar] writes /home/user/draw/epNNN-x-<lang>.mp4, ~25 s each). Check stills with safe.safe_overlay (draws the zone lines).
- Loudness: safe.Audio.save gives -15.4 to -16 LUFS on these beds; a remux with volume +1.5 to 2 dB and alimiter (limit 0.75-0.89) brings them to about -14 (blueprint's ticks overshoot: use limit 0.75).
- Titles keep "#1"; text/next/seo write "Bridge Test 1" etc. (post.py counts "#1" as a hashtag).
