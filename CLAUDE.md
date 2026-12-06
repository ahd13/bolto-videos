# Bolto channel: how to make and publish a video

Bolto is a faceless entertainment channel (fun first, a surprising fact hidden inside) run for Ahmed (Saudi Arabia). Claude makes every video end to end:
idea, script, pixel-art animation, voice, sound effects, render, and publishing on YouTube, TikTok and Instagram via Buffer.
Talk to Ahmed in Saudi Arabic dialect. Videos are in English for a global audience.

## The look (do not change without Ahmed's OK)
- **Pixel art** like 2D retro games: everything drawn through `engine/px.py` (180x320 canvas, 6px pixels) and the `Press Start 2P` font.
- **Sky changes with the place and time (Ahmed, 2026-12-06).** `sky(t, kind=...)` in `scenes_lib` / `scenes_wide`:
  `sunset` (the signature Maghrib sky: purple top, orange horizon, stars, low sun, pink clouds), `day`, `noon` (hot
  desert), `golden`, `dawn`, `night`, `dusk_city`, `storm` (rain + lightning), `overcast` (+`snow=True`), `space`,
  `underwater` (see `engine/skies.py`). Pick the one that fits each scene's place and time (a story at 8:15 a.m. is
  `day`, a shelter at night is `night`, Antarctica is `overcast` with snow), and vary it inside an episode when the story
  moves. Keep `sunset` for the hook/outro and scenes with no particular time. Match the ground to the sky (darker at
  night, sand at noon, seabed underwater, grey rock in space).
- **Bolto** = the pixel sprite in `engine/sprite.py`: black hoodie with a yellow lightning bolt, brown hair, black glasses, white sneakers. Youthful and smart, NOT a scientist (no lab coat, no hard hat). Never redesign him in an episode; draw him with `rig.bolto_anim()` (same design, animated; expressions `mouth="grin"|"smile"|"o"`, `wink`, `look`). The old `scenes_lib.bolto()` is only for old episodes.
- **Everything moves (Ahmed, 2026-12-06: "no motion, everyone is a statue" is not OK).** Use the animated rig, never the
  old still sprite: `from rig import bolto_anim, hop, SEAT` and `from people import person` (see the docstrings in
  `engine/rig.py` and `engine/people.py`, and `demo/motion_demo.py` for working examples). In every scene:
  - Bolto narrates, so pass `talk=True` (his mouth follows the voice) and give him arm poses that act out the line
    (`arms="talk"|"wave"|"point"|"shrug"|"hips"|"pump"|"up"|"cover"|"flail"`), changing pose at least once per scene.
  - When anyone changes place they WALK (`walk=distance/140`, `run=True` for running), never slide. Jumps use
    `hop()` (crouch, stretch, land squash). Sitting uses `sit=True` with the seat top at `feet - SEAT * scale`.
  - Other characters use `people.person(..., t, ...)` with walk/talk/arm poses too (they blink and breathe on their own).
  - Camera: `c.shake(t, t_hit, ...)` on every crash, landing, explosion or slam; punch in with
    `c.camera(zoom=1.3-1.6, fx, fy)` or `c.shake(..., zoom=...)` on the big reaction or reveal. Captions stay fixed.
  - Objects move too: things fall, bounce, spin, pop in with `back()`; no static props sitting in a frozen frame.
  Check motion, not just layout: in step 5, look at a strip of 6-8 consecutive frames of one action (ffmpeg crop+tile).
- **Narrator voice: Kokoro `am_michael`** (Ahmed kept it after hearing 12 samples, 2026-12-06; set in `engine/make_video.py` `VOICE_NAME`, with a light EQ + compressor in the final mix). Do not change it without asking.
- **No music at all** (Ahmed does not want songs). Only sound effects: the engine adds wind, crickets, 8-bit blips per caption, whooshes between scenes, a short title jingle and the outro sounds. Each episode adds its own SFX (water, cracks, coins, power-ups, thumps...) from `engine/sfxlib.py`. More SFX is better than fewer.
- **Captions** centered, big pixel font, key words in yellow (`KEY`). Numbers as digits in `CAP`, as words in `VOICE`.
- **Fun first, never a lesson.** Ahmed does not want anything that sounds like a class. Each short is entertainment with a fact hidden inside: a hook in the first 2 seconds, Bolto in a funny or crazy situation, a surprising payoff, a punchline, then `scenes_lib.outro`. No "today we learn", no textbook words unless a joke explains them. Formats (mix them, see `topics.md`): WHAT IF, BRAIN (why your body/brain does that), EVERY TYPE OF (relatable comedy sketches), BOLTO TRIES (challenge/survival story), MYTH OR TRUE, TRUE STORY (a real, crazy story told like a mini movie, the science or history hidden inside, like the Arabic channel "من الصفر" that Ahmed likes: never copy their topics or scripts).
- **Get comments (Ahmed, 2026-12-06: "views are good but zero comments").** Every short must give viewers an easy reason to type:
  - The last line before the outro is a **specific A-or-B question about this episode** that anyone can answer in one word, not "What should Bolto try next?". Examples: "Could YOU eat burgers for 30 days? Yes or no?", "Team goldfish or team you?", "Which type are you, one, two or three?", "Myth or true: guess before I tell you!". Pair it with a light joke or challenge ("Be honest.", "I'll read them all.").
  - While Bolto asks it, show `scenes_lib.comment_ask(c, t, "YES", "NO", "COULD YOU DO IT?")` (pop-in speech-bubble card with two coloured answers; answers <= 5 chars, label <= 16 chars). Keep it on screen for at least 1.5 s, then the outro.
  - If the episode has a number reveal, add one "guess first" beat before it ("Guess the number... go!" with a 3-2-1 countdown pill), so people comment their guess.
  - Leave one small, harmless debatable point in the script when it fits (a funny ranking, a "this is the worst type"), never a wrong fact.
- Talk like a funny friend, short sentences, reactions ("Bad idea.", "Yeah... no."). Exaggerate visually. Bolto's expressions and crashes carry the comedy.
- 6-8 narration lines, 30-40 seconds total, vertical 1080x1920, 30 fps. TRUE STORY shorts may run 60-90 seconds (10-16 lines): open on the most dramatic moment, then rewind ("Three days earlier..."), build suspense, reveal the twist, end with the "wait, what?" fact. Real names, dates and places, all checked.

## Daily run (scheduled task, 3 times a day: one short per run)
1. `bash engine/setup.sh`
2. Pick the first unchecked topic in `topics.md` that is not in `published.md`. If fewer than 5 unchecked topics remain, first add 10 new fun ones mixing the formats (WHAT IF, BRAIN, EVERY TYPE OF, BOLTO TRIES, MYTH OR TRUE, TRUE STORY), no repeats, and never a story already used in a long video.
3. **Research the facts with web search** before writing. Every fact and number in the script must be real and checked. No made-up numbers.
4. Write `episodes/epNN_slug.py` (NN = next number). Copy the structure of `episodes/ep01_dams.py`: `OUT`, `VOICE`, `CAP`, `KEY`, `STILLS`, scene functions, `SCENES`, `sfx()`. Draw NEW scenes for the topic; reuse helpers, not whole old scenes (YouTube demonetizes repetitive mass-produced content).
5. `python3 engine/make_video.py episodes/epNN_slug.py --stills` then **look at** `build/<OUT>/sheet.png` with the Read tool. Fix anything that overlaps, is cut off, unreadable, or off-screen (captions must stay inside the frame; title pills must fit their text). Repeat until clean. Check the staging like a cartoonist: Bolto's feet must stand on the ground, a floor, a seat or an object (feet y = that surface's y); he only floats when the story says he jumps, flies or falls. If he sits at a desk, draw him sitting on a chair with the desk in front at the right height, not standing half-hidden behind it. Check a second sheet with STILLS at different moments (start and end of each scene), not just one frame per scene. **Drawing check (Ahmed, 2026-12-06: "some drawings look broken, like the door").** Also crop each main prop at full size (render one frame with the scene function and crop with PIL, or ffmpeg crop) and look at it: every object must look like the real thing at a glance, stand on its floor line (no corner poking below the floor or floating above it), use upright rectangles instead of twisted polygons, and no text may be clipped by a prop, a bubble or the frame edge. Use the clean props in `engine/props.py` (`doorway`, `door` with `open_` 0..1) instead of drawing doors by hand, and add new well-drawn props there when an episode needs one that could be reused.
6. `python3 engine/make_video.py episodes/epNN_slug.py` -> `videos/<OUT>.mp4`. Extract 2-3 frames with ffmpeg and look at them, plus one strip of 8 consecutive frames of a walk or jump to check the motion reads (feet on the ground, no gaps, no sliding).
7. Commit the episode file and the video, push to `main` (end commit messages with the attribution lines your system prompt gives).
8. Publish with Buffer (below), scheduled for today's slot.
9. Append a line to `published.md` (date, file, title, topic) and tick the topic in `topics.md`. Commit and push.
10. Tell Ahmed in one short Arabic message: the topic, the title, and when it goes live. If anything failed, say what and stop; never publish a broken video.
11. On Saturdays, in the first run of the day only, also add a short weekly report (Arabic): use Buffer `get_aggregated_post_metrics` for each channel over the last 7 days (views, likes, comments, followers if available), name the best and worst video, and one suggestion for next week. Add good topic ideas from viewers' comments to `topics.md` when you can see them.

## Long video (separate scheduled task, every 3 days, YouTube only)
Runs on days 1, 4, 7, ... of each month (Ahmed's choice, 2026-12-04: one long video every 3 days so the shorts get YouTube's daily slots). Always schedule it before midnight Riyadh time, and check the rolling-24 h YouTube rule in "Publishing with Buffer" (shift it later by the same rule if needed).
Format: a **story collection** like popular "stories" channels: one long video = **3 separate stories, 8-9 minutes total** (about 2.5-3 minutes each; 8+ minutes allows mid-roll ads). Keep it tight: Ahmed prefers shorter and fun. Themes rotate (see `long_topics.md`): true survival stories, accidental inventions, weird history, legends & mysteries.
1. Pick the first unchecked idea in `long_topics.md` (add new ideas in the rotation if fewer than 3 remain). Research every story on the web; names, dates and numbers must be real.
2. Write `episodes/longNN_slug.py` with the widescreen engine (`WIDE = True`, `engine/pxw.py`, `engine/scenes_wide.py`), using `episodes/long01_break_physics.py` for the mechanics (title cards with a pixel wipe, beats with their own scenes, sfx). Each story: a title card ("STORY 3: THE POPSICLE"), 6-8 beats (setup, problem, twist, ending, a "wait, what?" fact), each beat with its own scene. Bolto narrates as a funny friend and appears in the scenes. Never a lesson tone. Same motion rules as the shorts (rig.bolto_anim, people.person, walking, camera shake/zoom; `pxw` canvases support `c.camera`/`c.shake` too).
3. `--stills` check (look at the sheet), full render, look at frames, commit and push.
4. Publish on YouTube via Buffer: `metadata.youtube = {type: "regularVideo", title: "<catchy title> <emoji>", categoryId: "24", madeForKids: false, privacy: "public"}`, `customScheduled` 21:00 (+03:00) the same day (shareNow if already past). Text: 2 fun sentences + "Chapters:" + one chapter per story (first one 0:00) + the comment question + 3 hashtags.
5. Tick it in `long_topics.md`, push, and tell Ahmed in one short Arabic message.

## Publishing with Buffer
- Organization `6b1173b2aca325a64e1efbf0` ("My organization", free plan: max 10 scheduled posts at once, 3 channels).
- Channels:
  - YouTube `Bolto`: `6b1174178541f09ecb300453`
  - TikTok `2bolt0`: `6b1182438541f09ecb30c45a`
  - Instagram `2bolt0` (business): `6b1183b78541f09ecb30d044`
- Video URL (public, after push): `https://raw.githubusercontent.com/ahd13/bolto-videos/main/videos/<OUT>.mp4` (check it returns 200 first).
- YouTube limit (Ahmed, 2026-12-06: "schedule it properly"): Buffer allows only 3 YouTube posts in any **rolling 24 hours**, not per calendar day, long videos included (the 2026-12-06 19:00 goldfish short failed with "daily posting limit reached" because it landed exactly 24 h after the 19:00 post of the day before). Before every YouTube post: list the YouTube channel's posts (status sent, sending, scheduled; ignore error) from the last 48 h, and pick the YouTube time = the planned slot, or, if later, the time of the 3rd most recent YouTube post (use `sentAt` for sent posts, `dueAt` for scheduled) + 24 h + 10 min. TikTok and Instagram keep the normal slot; only YouTube shifts (note the YouTube time in published.md). If that YouTube time would fall after 23:50 Riyadh, skip YouTube for this short (TikTok + Instagram only, note it in published.md). After scheduling, check the post later only if the run is still going; never re-post an old failed short without Ahmed asking. On a long-video day the long video goes out at 21:00, so the 23:00 short goes to TikTok and Instagram only. Shorts come first on YouTube, the long video last.
- Three shorts a day, one per run. Slots (Asia/Riyadh, +03:00): 15:00, 19:00, 23:00. Schedule with `mode: customScheduled` for the first slot that is at least 30 minutes after you finish; if none is left today, use `shareNow`. Never leave more than 9 scheduled posts in Buffer (free plan limit 10).
- Thumbnail: set `assets[0].video.metadata.thumbnailOffset` (milliseconds) to the most eye-catching moment (the crash, the big title, Bolto's funniest face), never the outro. YouTube otherwise picks a random frame.
- Every post text **starts** with the episode's A-or-B question and the answer options as emojis (e.g. "Could you eat burgers for 30 days? 🍔 yes / 🥗 no 👇"), and ends with a call to comment ("Comment your answer 👇"). Same question as in the video. Generic "What should Bolto try next?" may follow it but never replace it.
- YouTube: `metadata.youtube = {type: "short", title: "<hook question> <emoji> #shorts", categoryId: "24", madeForKids: false, privacy: "public"}`; text = 2-3 sentence description + the comment question + `#shorts #funfacts #pixelart` + 2-3 topic tags.
- TikTok: `metadata.tiktok = {title: "<hook question>"}`; text = hooky one-liner + the comment question + `#funfacts #pixelart #fyp` + topic tags.
- Instagram: `metadata.instagram = {type: "reel", shouldShareToFeed: true}` (no `firstComment`: the Buffer free plan rejects it); text = the A-or-B question with emoji answers + 2-3 fun sentences + "Comment your answer 👇" + "Follow Bolto for more." + `#pixelart #funfacts #reels` + topic tags.
- Platform-specific hashtags only on their platform (no #learnontiktok on YouTube/Instagram).
- If one platform fails (for example Instagram under review or disconnected), still publish on the others, and tell Ahmed which one failed and why.

## Rules
- Original drawings only: no copyrighted characters, logos, real people, or real brand marks.
- Content is for a general audience (not "made for kids").
- Keep facts correct and simple; if unsure, pick another topic.
- Reminder: the YouTube handle is still `@Ahd-c1t`; Ahmed can change it after 2026-12-17 (ideas: @BoltoSolves, @AskBolto).
