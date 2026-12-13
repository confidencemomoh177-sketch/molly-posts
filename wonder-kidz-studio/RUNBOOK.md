# Wonder Kidz Studio — weekly autopilot runbook

Each Sunday's scheduled run follows this file from top to bottom. It builds and schedules the next **Monday–Sunday** week: 3 video slots a day × 4 platforms = 84 posts, **plus 4 carousel-style videos a week (Mon, Wed, Fri, Sun) on TikTok only** (since week 6; Instagram gave them 0 views) = 88 in total. It then sends Charlize a report.

## Fixed settings
- Metricool brand "Wonder Kidz Studio", blogId **7850012**. Networks: TikTok, Instagram (REEL), YouTube (short), Pinterest.
- Pinterest boardId **1140888586794329019** (board "Christmas Activities for Kids").
- Slots: **09:00, 13:00, 20:00 America/New_York** for the video posts, and **16:00** for the carousel videos (Mon/Wed/Fri/Sun, TikTok + Instagram only).
- Every post links to the website: `https://wonderkidzstudio.pages.dev`. The short link `https://tinyurl.com/wonderkidz01` goes to the same site.
  - Captions say "link in bio".
  - YouTube descriptions and the pinned comment use the short link.
  - The Pinterest pinLink is the matching **product page**, not the homepage: coloring pins → `/cozy-christmas-coloring-book-printable/`, activity pins → `/cozy-christmas-activity-book-printable/`, countdown/advent hooks → `/cozy-christmas-countdown/`, gift/bundle hooks → `/ultimate-christmas-activity-bundle/` (all on `https://wonderkidzstudio.pages.dev`). Exception: a pin whose text promises the free printables ("34 more … free") links to the homepage, where the free download is. No tracking parameters needed.
  - **Gumroad links never go in posts.** They go on the website only.
- Cloudinary cloud `u8nockph`. Upload by remote URL from `raw.githubusercontent.com/confidencemomoh177-sketch/molly-posts/<commit SHA>/...`, because the shell can't reach Cloudinary.

## Rules (from the project)
- Never mention any author name. The brand is "Wonder Kidz Studio".
- Use only facts stated in the books (`assets/books/coloring.txt`, `activity.txt`) or on the store page.
- Match every photo to its page by **looking at it**, never by page number alone.
- Music comes only from `make_music.py` tracks (in `assets/music`). No trending sounds. TikTok `autoAddMusic` false.
- Switch on the AI label everywhere:
  - TikTok `isAigc: true`
  - Instagram `isAiGenerated: true`
  - YouTube `isAiGeneratedContent: true`, `madeForKids: false`, category EDUCATION
  - Pinterest `isAiGenerated: true`
- TikTok needs `tiktokData.title` (use the hook).
- Coloring posts must never claim that a child colored the page.

## Week-6 format changes (approved 6 Dec)
- Hook slide shows the page clearly in the first second: build with `g_top=0.0, g_bottom=0.96, g_start=0.40, g_pow=0.5` (see `state/build_w6.py`).
- Instagram posts get a question in `firstCommentText` (item field `ig_first`) to start comments.
- From ~10 Dec, the 20:00 slots carry last-minute printable gift posts (Countdown, paper chain, 3-in-1 bundle) linking to the product pages.
- GitHub: Claude must be connected to the **confidencemomoh177-sketch** GitHub account (not handelstudio), or pushes fail with 403.

## Steps
1. **Restore the workspace.**
   - Attach the repo with push access and clone it to `/home/claude/molly-posts`.
   - Run `bash wonder-kidz-studio/setup.sh`.
   - `pip install python-docx --break-system-packages` if it's needed.
2. **Read the state.**
   - `state/posted.json` and `state/calendar.json` show what has been posted.
   - `assets/books/items.json` is the inventory of all 123 activity and coloring pages.
   - `colored_pages/status.json` shows which colored pages are `ready` and which are `used`.
3. **Plan 21 posts.**
   - Every coloring page with status `ready` becomes a **coloring-transformation post**. Use `state/color_post.py`; its item keys are in `assets/work/item_*.json` from earlier coloring posts.
   - Fill the remaining slots with **activity pages not used before**, using the `A` template in `state/items.py` and `state/build.py`.
   - Never repeat a page that has already been posted.
   - Alternate coloring and activity posts. Put the strongest gift and countdown hooks in the 20:00 slots and at the weekend.
   - Mid-December onward: lean on countdown, Christmas Eve and last-minute-gift angles.
4. **Write the items.**
   - Write a new `state/items_weekN.py`, or extend `ITEMS`, using the same fields as week 1: `tt`, `ig`, `tags`, `yt`, `ytd`, `pt`, `pd`, `pin_title`/`pin_sub`, hook and `sub`.
   - For coloring posts: `hook`, `sub` = "Page N of 50 · swipe to watch it fill in", `half_title` "Halfway there…", `full_title` "All colored in!", `full_sub` "+ 34 free printables inside".
5. **Build.**
   - Activity posts: `python3 state/build.py <keys>`.
   - Coloring posts: `python3 state/color_post.py item.json`.
   - Make a contact sheet of every post's slides and the pin, then **open it and check it**: right picture, no clipped text, no author name.
5b. **Voiceover (since week 5, approved by Charlize).** Every video (the 21 posts and the 4 carousel videos) gets an American woman's voiceover over soft music.
   - Run `state/voiceover.py`: `voiceover(video_in, lines, video_out, music_vol=0.22)`. Lines come from each item's `vo` list: [hook, middle, CTA]. CTA for activity pages: "Grab thirty-four free Christmas printables. Link in bio!"; for countdown pages: "It's from our Cozy Christmas Countdown. Link in bio!"
   - Voice: Coqui TTS VITS LJSpeech model (`pip install coqui-tts[codec] --break-system-packages`, `apt-get install espeak-ng`; huggingface is blocked, so load the model from the GitHub Coqui release into `/home/claude/wk/tts`). Keep lines short so each fits a ~15 s video at normal speed.
   - Listen-check one video, then publish the voiced `video.mp4` (keep the music-only file out of the repo).
6. **Publish.**
   - Copy each `video.mp4` and `pin.jpg` (converted from PNG) to `posts_wN/NN_key/`.
   - Commit and push. Metricool accepts the raw GitHub URLs pinned to the commit SHA directly (it re-hosts them), so Cloudinary is only a fallback if Metricool rejects a URL.
7. **Schedule.**
   - Create one Metricool post per platform for each post, 84 in total. `state/mc.py` shows the JSON shape.
   - Check with `getScheduledPosts` across the week: 84 video posts plus the 8 carousel videos from step 7b (92), none missing, no duplicates.
7b. **Carousel videos (TikTok + Instagram, 4 a week: Mon, Wed, Fri, Sun).**
   - Why videos: in week 2 the silent photo carousels got almost no reach, while videos got FYP/Reels reach. Since week 3 each carousel is rendered as slides **and** a ~14 s music video.
   - Copy `state/carousels_w3.py` to `state/carousels_wN.py` and edit the `CAROUSELS` list (4 dicts `{key, date, music, slides:[...]}`). Slide fields: `kicker`, `title`, `body`, `img`, `covers`, `bg`, `foot`, `tsize`, `bsize`. Running the file builds the slides (`build()`), strips the "swipe" buttons and renders `video.mp4` from the `tt_` slides with the chosen `make_music.py` track.
   - 5 slides each: a hook slide (favour **challenge and quiz hooks**), 3 content slides, and a closing "link in bio" slide (`CTA_ACT`, `CTA_COL`, or a product slide).
   - Images: `page(ACT, pdf_page)` for activity pages, `C("key")` for colored pages, `split(lines, colored)` for before/after, paperback covers from `site/img/`.
   - Text only from the books or the store page; no author names. Vary the themes; don't reuse one from the last 2 weeks.
   - Open the slides and check them (no clipped text, no missing-glyph boxes: Poppins/Lora lack "→" and "♡", so use words).
   - Commit and push, then schedule `video.mp4` from its raw GitHub URL pinned to the commit SHA (Metricool re-hosts it): TikTok `tiktokData {privacyOption PUBLIC_TO_EVERYONE, autoAddMusic false, isAigc true, title}`; Instagram `instagramData {type "REEL", showReelOnFeed true, isAiGenerated true}`.
   - Verify: 8 carousel videos at 16:00.
8. **Next ChatGPT round.**
   - Pick the next 6–7 unused coloring pages. In the coloring PDF, page N of 50 = PDF page `2N+7`.
   - Render them at 200 dpi and crop `(120,110,1580,1830)`.
   - Build the Word file with `assets/work/chatgpt_doc_template.js`, which already has the prompt, the character colors and the reference image.
   - Send the file to Charlize. When she uploads ChatGPT's file back, a live session extracts the images, adds them to `colored_pages/` and marks them `ready`.
9. **Update the state and report.**
   - Update `posted.json`, `calendar.json` and `colored_pages/status.json` (newly used pages become `used`), then commit.
   - Send Charlize a short report:
     - what was scheduled each day;
     - a slides contact sheet, and one for the 4 carousel videos;
     - the ChatGPT Word file;
     - Metricool analytics for last week's posts, if available (top posts by views or saves);
     - **a ready-to-send newsletter** (subject, preview text, body) for the MailerLite "Website sign-ups" group: this week's new free coloring page (link `https://wonderkidzstudio.pages.dev/free/free-coloring-page-of-the-week.pdf`) plus ONE product with its product-page link (rotate: bundle → Countdown → coloring → activity). Warm, short, no author names, no Gumroad links (link product pages on the site). She pastes it into MailerLite and sends it herself;
     - anything she needs to do.
   - If a step fails, still send the report and say exactly what failed.

## Website hosting
- Live site: https://wonderkidzstudio.pages.dev (Cloudflare Pages project "wonderkidzstudio", account handelglobalgm@gmail.com; auto-deploys from `main`, output dir `wonder-kidz-studio/site`, no build command). Moved from Netlify on 2026-11-08 because Netlify free credits ran out; the old address wonderkidzstudio.netlify.app still serves the Nov 5 version and will redirect here once Netlify deploys again (credits reset Dec 4; redirect is in /netlify.toml).
- The site is GENERATED: edit `site_src/` (products.json for products, home_body.html for homepage text, head_styles.html for styles), then run `python3 site_src/build_site.py`, commit and push to `main`; Cloudflare Pages publishes within about a minute. Never hand-edit files in `site/` except images in `site/img/`.
- New product: add a square ~1000px cover as `site/img/<slug>.jpg` and an entry in `site_src/products.json`; the build makes its card, its own page at /<slug>/, the sitemap entry and Pinterest/Google tags.
- Product pages can be used as Pinterest pin links (e.g. https://wonderkidzstudio.pages.dev/cozy-christmas-countdown/).

## Weekly free coloring page (website)
Every Sunday run, after scheduling: pick a coloring page (1–50) that is NOT in `site_src/free_pages.json` (sample, weekly or history) and preferably not one being posted this week, then run
`python3 site_src/rotate_free_page.py <num> "<Short title>"` and `python3 site_src/build_site.py`, look at `site/img/free-coloring-page-of-the-week.jpg`, commit and push. Mention the new free page in the report.
Never give away more than one page a week; the sample page (page 1) stays fixed.

## Email list (MailerLite)
- The site's green "Snuggle Woods Story Club" section (#signup) posts to MailerLite form 203277074897568908 (account 2770709). Double opt-in is on.
- Confirmed sign-ups join the group "Website sign-ups (free coloring page)". The automation "Welcome – free coloring page" then sends the welcome email with both free PDFs.
- The welcome email links to the stable PDF URLs, so the weekly free-page rotation needs no MailerLite change. Don't touch the form or the automation unless Charlize asks.

## Week 7 changes (Dec 14–20, approved Dec 13)
- Instagram: 1 reel a day only, at 13:00 (reach was ~0; Account status check pending with Charlize). TikTok/YouTube/Pinterest stay at 3 a day.
- No carousel videos. "Find golden star #N" format dropped.
- 20:00 slot = one gift post a day ("print it tonight"), rotating countdown / activity / coloring / bundle product pages.
- More tracing/writing and draw-your-own prompts (tracing was the best TikTok format in week 6).
- Activity-book gift posts: don't append the extra "Free printables in bio." line (caption already says "link in bio").
- Page supply: A52 was the last unused tracing page; countdown pages almost all used. Unused coloring pages remain (≈32–35, 38, 42–44, 46, 47, 49, 50 — verify against posted.json).
