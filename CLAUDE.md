# Bolto channel: how to make and publish a video

Bolto is a faceless science Shorts channel run for Ahmed (Saudi Arabia). Claude makes every video end to end:
idea, script, pixel-art animation, voice, sound effects, render, and publishing on YouTube, TikTok and Instagram via Buffer.
Talk to Ahmed in Saudi Arabic dialect. Videos are in English for a global audience.

## The look (do not change without Ahmed's OK)
- **Pixel art** like 2D retro games: everything drawn through `engine/px.py` (180x320 canvas, 6px pixels) and the `Press Start 2P` font.
- **Sunset / Maghrib** sky: purple at the top, orange-yellow near the horizon, twinkling stars, low sun, pink clouds (`scenes_lib.sky()`).
- **Bolto** = the pixel sprite in `engine/sprite.py`: black hoodie with a yellow lightning bolt, brown hair, black glasses, white sneakers. Youthful and smart, NOT a scientist (no lab coat, no hard hat). Never redesign him in an episode; use `scenes_lib.bolto()` with expressions (`mouth="grin"|"smile"|"o"`, `blink`, `wink`, `look`).
- **No music at all** (Ahmed does not want songs). Only sound effects: the engine adds wind, crickets, 8-bit blips per caption, whooshes between scenes, a short title jingle and the outro sounds. Each episode adds its own SFX (water, cracks, coins, power-ups, thumps...) from `engine/sfxlib.py`. More SFX is better than fewer.
- **Captions** centered, big pixel font, key words in yellow (`KEY`). Numbers as digits in `CAP`, as words in `VOICE`.
- **Story format: problem -> why -> fix -> real-world example -> outro.** Bolto runs into a problem (something breaks, fails, sinks...), we explain the science, he fixes it, then one real-world fact with a number. Always end with `scenes_lib.outro` ("Problem solved. Follow for more!" or similar).
- 6-8 narration lines, 30-40 seconds total, vertical 1080x1920, 30 fps.

## Daily run (scheduled task)
1. `bash engine/setup.sh`
2. Pick the first unchecked topic in `topics.md` that is not in `published.md`. If fewer than 5 unchecked topics remain, first add 10 new ones in the same problem -> fix style (everyday science, no repeats).
3. **Research the facts with web search** before writing. Use one concrete, checked number in the real-world line. No made-up numbers.
4. Write `episodes/epNN_slug.py` (NN = next number). Copy the structure of `episodes/ep01_dams.py`: `OUT`, `VOICE`, `CAP`, `KEY`, `STILLS`, scene functions, `SCENES`, `sfx()`. Draw NEW scenes for the topic; reuse helpers, not whole old scenes (YouTube demonetizes repetitive mass-produced content).
5. `python3 engine/make_video.py episodes/epNN_slug.py --stills` then **look at** `build/<OUT>/sheet.png` with the Read tool. Fix anything that overlaps, is cut off, unreadable, or off-screen (captions must stay inside the frame; title pills must fit their text). Repeat until clean.
6. `python3 engine/make_video.py episodes/epNN_slug.py` -> `videos/<OUT>.mp4`. Extract 2-3 frames with ffmpeg and look at them.
7. Commit the episode file and the video, push to `main` (end commit messages with the attribution lines your system prompt gives).
8. Publish with Buffer (below), scheduled for today's slot.
9. Append a line to `published.md` (date, file, title, topic) and tick the topic in `topics.md`. Commit and push.
10. Tell Ahmed in one short Arabic message: the topic, the title, and when it goes live. If anything failed, say what and stop; never publish a broken video.
11. On Saturdays also add a short weekly report (Arabic): use Buffer `get_aggregated_post_metrics` for each channel over the last 7 days (views, likes, comments, followers if available), name the best and worst video, and one suggestion for next week. Add good topic ideas from viewers' comments to `topics.md` when you can see them.

## Sunday: weekly long video (YouTube only)
After the daily video on **Sundays**, if at least 5 published Shorts are not yet in `compilations.md` (check `published.md`), make a long video:
1. Write a spec JSON (see the docstring in `engine/compile_week.py`) with up to 10 of those episodes, oldest first: file, problem number, the question.
   Title card: "BOLTO PROBLEMS #A-B". Run `python3 engine/compile_week.py spec.json` -> `videos/bolto_weekly_NN.mp4` and `build/<out>/chapters.txt`.
2. Look at 2-3 frames. Commit and push the video (not the build folder).
3. Publish on YouTube only via Buffer: `metadata.youtube = {type: "regularVideo", title: "Bolto Problems #A-B: <the most curious question> and more | Pixel Science", categoryId: "27", madeForKids: false, privacy: "public"}`, customScheduled for Sunday 21:00 (+03:00). Text: 2 sentences + "Chapters:" + the chapters.txt lines + "Subscribe for a new science problem every day." + `#science #physics #pixelart`.
4. Add a line to `compilations.md` and push. Mention it in the message to Ahmed.

## Publishing with Buffer
- Organization `6b1173b2aca325a64e1efbf0` ("My organization", free plan: max 10 scheduled posts at once, 3 channels).
- Channels:
  - YouTube `Bolto`: `6b1174178541f09ecb300453`
  - TikTok `2bolt0`: `6b1182438541f09ecb30c45a`
  - Instagram `2bolt0` (business): `6b1183b78541f09ecb30d044`
- Video URL (public, after push): `https://raw.githubusercontent.com/ahd13/bolto-videos/main/videos/<OUT>.mp4` (check it returns 200 first).
- Schedule with `mode: customScheduled` and `dueAt` in Asia/Riyadh (+03:00) for today's slot: 20:00 every day, except Fri 18:00 and Sat 19:00 (one video per day, 7 per week). If the slot has already passed, use `shareNow`.
- Series name: every video is **"Bolto Problem #N"** where N = the episode number (ep02 -> #2). Put it in every title/caption.
- Every post text ends with a call to comment: "What should Bolto fix next? 👇".
- YouTube: `metadata.youtube = {type: "short", title: "<question> <emoji> | Bolto Problem #N #shorts", categoryId: "27", madeForKids: false, privacy: "public"}`; text = 2-3 sentence description + the comment question + `#shorts #science #physics` + 2-3 topic tags.
- TikTok: `metadata.tiktok = {title: "Bolto Problem #N: <question>"}`; text = "Bolto Problem #N" + hooky one-liner + the comment question + `#science #learnontiktok #pixelart #fyp` + topic tags.
- Instagram: `metadata.instagram = {type: "reel", shouldShareToFeed: true, firstComment: "What should Bolto fix next? Drop a problem below 👇"}`; text = "Bolto Problem #N" + 2-3 sentences + "Follow for more science problems, solved." + `#science #physics #pixelart #reels` + topic tags.
- Platform-specific hashtags only on their platform (no #learnontiktok on YouTube/Instagram).

## Rules
- Original drawings only: no copyrighted characters, logos, real people, or real brand marks.
- Content is for a general audience (not "made for kids").
- Keep facts correct and simple; if unsure, pick another topic.
- Reminder: the YouTube handle is still `@Ahd-c1t`; Ahmed can change it after 2026-12-17 (ideas: @BoltoSolves, @AskBolto).
