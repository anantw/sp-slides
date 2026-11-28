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

## Bulk content library (2,693 posts)
- `content/sopiva-posts.json`: 2,693 ready posts across 20 kinds (holidays, eating out, drinks, sweets, myths, label basics, wild facts, this vs that, relatable moments, the app and more). Each has an id (SP-0001…), slides, caption, hashtags and a share line.
- `content/sopiva-posts.csv`: the same posts, one row per slide, for Google Sheets.
- The tool loads `content/sopiva-posts.json` from the site by itself on first visit (or choose **Load the Sopiva post library**), so every laptop gets the same library. Pick a kind and choose **Make next 21**.
- Each browser remembers which posts it made. On another laptop, type the next post number under **Start from post number** to carry on where you stopped.
- To add or change posts, update `content/sopiva-posts.json` here; choose **Load the Sopiva post library** again to pick it up.
- Numbers come from USDA FoodData Central (via USDA-based listings, checked 28 Nov 2026), Texas A&M AgriLife Extension (corn tortilla) and Michigan Medicine (milk). Spot-check before posting.
- To rebuild or extend: edit `content/generator/*.py`, then run `python3 content/generator/gen.py --write` from the repo root.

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
