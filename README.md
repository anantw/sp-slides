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

## Post library (1,000 posts)
- `content/sopiva-posts.json`: 1,000 posts, each written for its own topic (no templates). Every post has 8 or 9 slides plus the closing slide: a hook, 6 or 7 content slides (big numbers with a source line, swaps, label close-ups, myths, checklists, tips) and a try-this slide.
- Ids run SV-0001 to SV-1000. SV-0001 to SV-0151 are the first batch and never change; each later batch is appended, mixed by kind so any run of 7 or 21 posts varies.
- Kinds (20): carb basics and food close-ups, swaps, myths, newly diagnosed, everyday life, holidays, eating out, drinks, sweets, breakfast, culture, budget, family, travel, caregivers, surprising facts, this vs that, relatable, label claims, and the app.
- `content/sopiva-posts.csv`: the same posts, one row per slide, for Google Sheets.
- The tool loads the library from the site on first visit, and on later visits it notices when the file on the site has changed and swaps in the new library (start number resets when the id prefix changes). **Load the Sopiva post library** reloads it by hand.
- Each browser remembers which posts it made. On another laptop, type the next post number under **Start from post number**.
- Numbers come from USDA FoodData Central (directly or via USDA-based listings), the FDA (label rules and the raw fruit and vegetable posters), CDC carb choices, the American Diabetes Association, UCSF, UMass Memorial (alcohol), Texas A&M AgriLife, Michigan Medicine, Michigan State and Nebraska Extension, and Medtronic Diabetes' holiday carb list, checked November 2026. Spot-check before posting.
- App posts state only the facts in the tool's "About the app" box.
- Source files: `content/source/posts_*.py` (batch 1) and `content/source/batches/` (later batches; `.txt` in a compact one-line-per-slide format described in `lib.py`, `.py` for food close-ups). Run `python3 content/source/build.py --write` from the repo root. The build refuses to write if any post breaks the rules (slide count, banned or claim words, unsourced numbers, long or repeated hooks, repeated topics).

## Graphics
66 drawn graphics (foods, drinks, desserts, plates and bowls, label, barcode, phone, cart, scale, calendar, clock, sneaker, plane, gift and more), all drawn in code so they stay sharp at any size and follow the theme colors. Each slide picks its graphic from its own words (pizza gets the pizza, a walk gets the sneaker), and no graphic repeats within a post. Leave `art` out of your content to let the tool choose, or set it to any graphic name to force one.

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
