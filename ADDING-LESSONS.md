# Adding a new lesson (Lesson 18, 19, …)

The app builds its lesson list from one file: **`data/lessons.json`**. The audio sits in one folder per lesson
(`Lesson 1/`, `Lesson 2/` … ), and pictures sit in `images/`. Nothing else needs to change.

## The easy way (audio only, 2 minutes)

1. Make a folder called `Lesson 18` in the repo (next to `Lesson 17`) and put the five mp3 files in it.
   The names just need to contain these words:
   - `preview` → Preview
   - `scenario1`, `scenario2`, `scenario3` (or ending `-S1`, `-S2`, `-S3`) → Scenarios
   - `review` → Review
   (Your usual names like `l18_00_preview_COMBINED.mp3`, `l18_01_scenario1_COMBINED.mp3`, `l18_xx_review_COMBINED.mp3` all work.)
2. Optional picture for the lesson card: save a JPEG as `images/L18S1.jpg` (landscape, ~1200×800).
3. From the repo folder run:
   ```
   python3 tools/add_lesson.py 18 "When, This, That"
   ```
   This adds Lesson 18 to `data/lessons.json` (or updates it if it's already there).
4. Upload/commit the new folder and the changed `data/lessons.json` to GitHub. The site updates in about a minute.
   Refresh the page (on a phone, close and reopen the app).

A lesson added this way gets: an audio player with speed control, 5-second rewind, shadow mode, progress/XP/stars.

## The full treatment (words appearing in sync, picture slideshows, worksheets, flashcards)

Preview/Review "karaoke" words, scenario picture slideshows, the Workbook tab and the flashcards/quiz all come from extra fields on the
lesson's entry in `data/lessons.json`:
- `vocab` — list of `{"v":"Vietnamese","e":"English"}` → flashcards and quiz
- `groups` — worksheet sections → Workbook tab
- per track: `cues` (timed words, Preview/Review), `beats` (timed pictures, Scenarios), `lines` (the script), `gate`/`lq` (listening questions)

These are generated from the lesson scripts and audio (speech alignment + illustrations), so the simplest route is to ask Grok Bot:
"Do the full treatment for Lesson 18 in the Tiếng Việt web app" and give it the lesson folder (audio, scripts, worksheet).

## Notes
- Lesson numbers just need to be unique; the app sorts them. Missing tracks are fine (they're hidden).
- Progress (XP, streak, stars) is saved in each person's own browser, so your teacher's progress is separate from yours.
- Repo size: GitHub Pages is happy up to about 1 GB. Each lesson is roughly 15 MB, so there's room for dozens more.
