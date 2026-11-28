# Sopiva Slide Studio

Carousel maker for TikTok (1080 × 1920) and Instagram (1080 × 1350) in the Sopiva brand.
One self-contained page: open `index.html`, or turn on GitHub Pages for this repo.

## Use it
1. Paste or upload bulk content (text, CSV or JSON). `sopiva-sample-posts.txt` has 7 ready posts.
2. Choose **Make slides**. Tap any slide to edit words, graphic or order.
3. Fix anything the red wording check flags (claim words, banned words, numbers without a source).
4. Download a ZIP per post, or 21 posts at a time, with captions.

To get new content written, pick a kind of post, choose **Fill with ideas for this kind**, then
**Copy prompt for any AI chat** and paste the answer back into the content box.

## Post library (151 hand-written posts)
- `content/sopiva-posts.json`: 151 posts, each written one by one. Every post has 8 or 9 slides plus the closing slide: a hook, 6 or 7 content slides (big numbers with a source line, swaps, label close-ups, myths, checklists, tips) and a try-this slide. Ids run SV-0001 to SV-0151, ordered so any batch of 7 or 21 mixes kinds.
- Kinds: carb basics and food close-ups, swaps, myths, newly diagnosed, everyday life, holidays, eating out, drinks, sweets, breakfast, culture, budget, family, travel, caregivers, surprising facts, this vs that, relatable, label claims, and the app.
- `content/sopiva-posts.csv`: the same posts, one row per slide, for Google Sheets.
- The tool loads the library from the site on first visit, and on later visits it notices when the file on the site has changed and swaps in the new library (start number resets when the id prefix changes). **Load the Sopiva post library** reloads it by hand.
- Each browser remembers which posts it made. On another laptop, type the next post number under **Start from post number**.
- Numbers come from USDA FoodData Central (directly or via USDA-based listings), the FDA, CDC, the American Diabetes Association, Texas A&M AgriLife Extension, Michigan Medicine and Medtronic Diabetes' holiday carb list, checked 28 Nov 2026. Spot-check before posting.
- App posts state only the facts in the tool's "About the app" box.
- To add or change posts: edit `content/source/posts_*.py` (helpers in `lib.py`), then run `python3 content/source/build.py --write` from the repo root. The build refuses to write if any post breaks the rules (slide count, banned or claim words, unsourced numbers, long or repeated hooks).

## Videos
Each post has **Make video**: its slides become an MP4 (WebM in browsers without MP4 recording), 2 to 3.5 seconds per slide, with a slide, fade or zoom move and one of six generated music tracks. **Make 7 videos as ZIP** records several in a row. Recording is real time, so keep the tab in front.

## Content format
```
# Juice or the whole fruit
kicker: Carb basics
hook: Your morning juice has *more carbs* than the fruit. | Same orange. Very different glass.
stat: 26 g | carbs in 1 cup of orange juice | Source: USDA FoodData Central
try: Next breakfast, eat the orange and drink *water* with it.
send: Send this to someone who starts the day with juice.
caption: Juice and whole fruit can both fit. Which one is in your fridge?
hashtags: diabetes, type2diabetes, prediabetes
```
Slide types: hook, point, stat, swap, label, myth, list, try, line, app. The closing slide
(share line, app icon, name, button and small print) is added to every post.
