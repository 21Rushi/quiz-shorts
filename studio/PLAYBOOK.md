# IamRushi Shorts — Daily Playbook

Channel: IamRushi (@I-mRushi). Goal: growth + YouTube Partner Program monetization.
Folder on Mac: ~/Downloads/IamRushi_Shorts  (engine/ = code, flow_clips/, final/, log.json)

## Schedule (from 2026-11-04)
Quizzes are automatic (GitHub Actions, schedule.json / questions.json). Claude does NOT make them.

| IST | Every day |
|---|---|
| 7:47 AM | Quiz #1 (automatic) |
| 1:47 PM | Quiz #2 (automatic) |
| 7:47 PM | Pre-made video slot (below) |
| Sun 8:47 PM | Weekly 40-question long video (automatic, weekly-challenge.yml) |

Pre-made video slot (7:47 PM IST):
- Mon, Wed, Fri: Facts Short made ONLY in Google Flow (3 realistic clips, one per fact) with Hindi voiceover, by the
  "IamRushi – Flow Facts (Mon/Wed/Fri)" scheduled task. Rushikesh did not like the photo version (2026-11-13): never
  post a photo or text-only Facts Short. If the Mac is off, he is notified to open it and run the task manually;
  GitHub Actions builds nothing for Facts on its own, so the slot waits for the Flow video.
- Sun: 1-min story, ALWAYS made in Google Flow (realistic). Topic = the "story" entry for that Sunday in studio/auto_shorts.json.
  Never a plain code-made story (src/build_auto.py skips story days). If the Mac is off, Rushikesh is notified to open
  it and run the "IamRushi – Sunday Flow story" scheduled task manually; that run uploads right away.
- Tue, Thu, Sat: no 7:47 PM Short.

## Formats
**Quiz** — engine.py spec type "quiz" (see engine/specs/*_quiz.json): q_en, q_hi, 4 options (en+hi), answer, fact_en, fact_hi. Reveal at 25s. Rotate categories: Space, Animals, India GK, Science, History, Geography, Tech, Human body.

**Facts (visual)** — planned in studio/auto_shorts.json (kind "facts": hook + 3 facts, 36s, en + hi captions, Hindi "vo" lines).
Built by `python src/build_auto.py --date YYYY-MM-DD --dir <folder>`:
- Always pass `--clips c1.mp4 c2.mp4 c3.mp4` (one 8-10s Google Flow clip per fact, in order). The hook is a
  montage of the clips; meta.json gets "synthetic": true (YouTube AI label). Flow clip prompt:
  "Photorealistic vertical cinematic shot: <scene that SHOWS the fact, with clear motion>. Dramatic lighting, slow
  camera move. No narration, no speech, no subtitles, no on-screen text, no people's faces close-up." (the Hindi voice
  and captions are added by the pipeline, so clips must be silent of speech). Settings (Rushikesh, 2026-12-09, after
  Omni 1.1 Flash was removed from Flow): Omni 1.2 Flash, 9:16, 360p, 10s, x1 = 10 credits each, 30 total. Download each
  clip with right-click > Download > "720p Upscaled" (free), so the final video is still 720p.
- LAYOUT (Rushikesh, 2026-11-19, replaces the 2026-11-16 bottom panel; he sent a reference screenshot): the clip
  FILLS THE WHOLE SCREEN. NO channel name / handle on the video (Rushikesh, 2026-11-19). Words sit at the bottom over a
  dark fade: a yellow line
  across the screen with the yellow "DID YOU KNOW?" pill + outlined "#1/#2/#3" badge -> English caption in white with
  key words (names, places, numbers, "Comment!") in YELLOW -> Hindi caption in a dark rounded box with a yellow border
  (first line yellow, rest white). Code: studio/engine.py sc_media. Optional per-beat "hl": ["word", ...] in
  studio/auto_shorts.json forces extra yellow words.
- VOICE IN THE FILE (2026-11-16): build_auto.py now speaks the Hindi "vo" lines into video.mp4 itself (edge-tts), so
  the copy saved on the Mac has the voice too; meta.json then has "voice_in_video": true. Only if TTS is unreachable:
- VOICEOVER: build_auto.py writes "voiceover" into meta.json from the "vo" lines; GitHub Actions (src/voiceover.py,
  edge-tts, hi-IN-MadhurNeural) speaks it over the music at upload time.
Topics rotate: Human body, Space, Animals, India, History, Money (Hindi), Ocean, Technology.

**Flow story** — ONE complete story in ONE Short (no parts). 6 clips x 10s, Google Flow model "Omni 1.1 Flash", 9:16, 720p, 10s, x1 (15 credits each, 90 total). If Omni voice is poor, use Veo 3.1 Fast 8s (20 credits) x 5.
Structure: 1 Hook (shocking question) → 2 Setup (key fact) → 3 Build → 4 Twist → 5 Climax → 6 Ending (real answer + "Follow for more").
Every clip prompt: "Photorealistic vertical cinematic shot: <scene>. The same deep, calm male Hindi documentary narrator speaks in clear Hindi: \"<line>\". Epic orchestral music. No people's faces close-up, no subtitles, no on-screen text."
Assemble: assemble.py spec.json out.mp4 clip1..clip6 (captions en + hi, tag pill, CTA).
Topic queue (alternate What if / History-mystery): What if the Moon disappeared?; Roopkund skeleton lake mystery; What if the Sun went out for a day?; Iron Pillar of Delhi that never rusts; What if you fell into a black hole?; How the Kohinoor left India; What if all ice melted?; Nalanda library fire.

## Google Flow credit budget (Rushikesh, 2026-11-13: about 1000 credits, Claude must manage them)
The 1000 credits REFILL EVERY MONTH. A month needs about 945-1080 (13-14 Facts + 4-5 stories), so there is almost
no spare: avoid regenerations early in the month, and if the balance runs short before the refill, notify him
instead of making a cheaper or partial video.
Weekly plan: 3 Flow Facts (Mon/Wed/Fri, 3 clips x 10 = 30 each, 90/week) + 1 Sunday story (story costs need re-checking: Omni 1.1 Flash is gone).
Every Flow run must:
1. Read the credit balance shown in Google Flow BEFORE generating. If it cannot cover the whole video (30 Facts /
   90 story), generate nothing (no half-made videos) and tell him: balance, what is needed, and to top up or wait.
2. Spend carefully: Facts = Omni 1.2 Flash 360p 10s x1 only (download as 720p Upscaled); write a careful prompt first; regenerate at most ONE clip per video,
   and only if it is clearly unusable. Never use a dearer model or x2/x4 outputs unless he asks.
3. End the message to him with: "Flow credits: used <n>, left <m> (~<m/225, one decimal> weeks of videos)".
4. If the balance after the run is under 225, add: "⚠️ Flow credits low - less than one week left."

## Growth rules (Rushikesh, 2026-11-13: "be creative, get trending topics, most-viewed videos, bring subscribers, follow all monetization policy")
- Trending first: each week the "IamRushi – weekly trend planner" task replaces the coming week's Facts / story topics in
  studio/auto_shorts.json with topics people are searching for that week (festivals, space/science news, sports events,
  anniversaries, viral questions) when a good one exists. Keep an evergreen topic if nothing trending fits.
- Every topic must be true and checkable (2 reliable sources for anything new), surprising, and visual (easy to SHOW in a
  Flow clip). No politics, tragedy, medical claims, celebrity gossip, rumours, brands, or anything not advertiser-friendly.
- Hook = the most shocking fact as a question or bold claim in the first 2 seconds; titles <= 60 chars, curiosity without lying.
- NO REPEATS (Rushikesh, 2026-12-20, after "What if Earth stopped spinning?" was posted twice): never repeat a topic,
  a story or a single fact that is already on the channel - not in a Short, not in a quiz answer or quiz fact line.
  The record of everything posted is studio/posted.json (every non-quiz Short: date, title, topic, facts, YouTube id)
  plus questions.json / hard_questions.json. ~/Downloads/IamRushi_Shorts/log.json on the Mac is only a local copy.
  * Trend planner: after editing studio/auto_shorts.json run `python3 studio/check_repeats.py` and fix EVERY hit
    (replace the fact / topic with a new verified one) until it prints "0 with repeats". Also keep the Sunday stories
    alternating "What if" / true story-mystery, and never two Earth-from-space stories in a row.
  * Every Flow Facts / Sunday story run: first run `python3 studio/check_repeats.py --date <that date>`. If it reports
    a repeat, replace that entry with a fresh verified topic (and push the fix) BEFORE spending any Flow credits.
  * A hit that is clearly a false alarm (e.g. only a number matches) may be silenced by adding a substring of the hit
    to that entry's "repeat_ok" list - only after reading it.
  * After every upload: append a record to studio/posted.json (studio/check_repeats.py add_posted()) and push to main.
  * Upload guard: src/post_premade.py refuses (exit 4, run fails) a video whose title is nearly the same as one in
    studio/posted.json. Only set "allow_repeat": true in meta.json if Rushikesh asks for a repeat.
- Each video must look different from the last one (new scenes, angles, colours) - YouTube demonetizes repetitive,
  mass-produced content. Always keep the AI label on Flow videos.

## Reach + monetization rules (YouTube policies)
1. Original value every time: own script, accurate facts (verify numbers with a web search), never reuse others' clips/music.
2. No repetitive mass-produced feel: vary topics, wording, colors/themes; never upload near-duplicates.
3. AI disclosure: Flow (realistic) videos → tick "Altered or synthetic content: Yes". Code-animated quiz/facts → No.
4. Not made for kids → "No, it's not made for kids".
5. Title ≤ 60 chars, hook first, Hindi + English mix, 2-3 hashtags incl. #shorts. Description: 2 lines + question + 3-5 hashtags. 5-8 tags.
6. No misleading/clickbait claims, no scary/violent gore, no real people, no copyrighted characters/music.
7. Retention: hook in first 2 seconds, Shorts under 60s, loop-friendly endings, ask a comment question.
8. Consistency: same times daily (7:47 AM, 1:47 PM, 7:47 PM IST), same branding (@I-mRushi, yellow pill).
9. Engagement: pin a comment with the question; reply to early comments.

## Output
Save finals to ~/Downloads/IamRushi_Shorts/final as YYYY-MM-DD_<type>_<slug>.mp4 (+ an upload copy under 10 MB) and a YYYY-MM-DD_upload.txt with title/description/tags/AI-label per video. Append to log.json {date, type, topic, title} AND to studio/posted.json in the repo (the record the repeat check uses).
Upload (automatic): push the evening video to the `premade` branch of github.com/21Rushi/quiz-shorts as
`<YYYY-MM-DD>/evening/video.mp4` (the <10 MB upload copy) + `meta.json`:
{"title","description","tags":[...],"synthetic": true for Flow (story or Flow Facts) / false for photo Facts,"language":"hi"|"en","type","topic",
 "title_language":"en","localizations":{"hi":{"title":"<Hindi title>","description":"<Hindi description>"}}}
English + Hindi viewers: "title"/"description" are ENGLISH (shown to US/Europe and other non-Hindi viewers);
"localizations.hi" holds the HINDI title/description (shown to viewers whose YouTube language is Hindi).
"language" = the spoken voice language (Hindi). Both titles ≤60 chars with a hook; both descriptions keep the
comment question, subscribe line and hashtags.
Force-push an orphan commit holding only today's and future dates (keeps the repo small). GitHub Actions
(daily-quiz.yml, 13:17 UTC = 6:47 PM IST, slot "premade") uploads it and YouTube publishes at 7:47 PM IST with
the AI label. To upload right away, dispatch: gh api -X POST repos/21Rushi/quiz-shorts/actions/workflows/daily-quiz.yml/dispatches
-f ref=main -f 'inputs[slot]=premade' -f 'inputs[date]=<YYYY-MM-DD>' -F 'inputs[dry_run]=false' -f 'inputs[privacy]=public'.
Must be pushed before 6:30 PM IST. If nothing is pushed, the 7:47 PM slot stays empty (both quizzes still post).
Also keep a copy in ~/Downloads/IamRushi_Shorts/final.

## Setup in a fresh session (cloud workspace)
1. Engine lives in the repo at studio/ (engine.py, assemble.py, PLAYBOOK.md); also mirrored in ~/Downloads/IamRushi_Shorts/engine. Copy to /home/claude/shorts.
2. Fonts: mkdir -p ~/fonts && cd ~/fonts && npm pack -s @expo-google-fonts/noto-sans-devanagari @expo-google-fonts/montserrat && for f in *.tgz; do tar xzf $f; done
3. Render: python3 engine.py spec.json out.mp4   (preview frames: python3 engine.py spec.json prefix 2 10 26)
4. Upload copy <10MB: ffmpeg -i in.mp4 -c:v libx264 -preset slow -b:v 2600k -maxrate 3000k -bufsize 5000k -c:a aac -b:a 128k -movflags +faststart upload_x.mp4
5. Commit finals to ~/Downloads/IamRushi_Shorts/final via device_commit_files.
