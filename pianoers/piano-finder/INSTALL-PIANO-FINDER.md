# Piano Finder: how to publish the redesign

## 1. Upload the theme (1.10.0)
Settings → Design & branding → Change theme → Upload theme → `pianoers.zip` → Overwrite → Activate.

This does three things by itself:
- The `/piano-finder/` page gets its new design. Ghost picks the new page template automatically because of the page URL.
- The **Find your piano** button in the header now goes to `/piano-finder/`.
- The homepage **Find your piano in 1 minute** button and the **Piano finder** tool card now go to `/piano-finder/`.

## 2. Update the page (Pages → Piano Finder)
1. **Replace the HTML card.** Select all of its contents, delete them, and paste everything from `paste/html-card.html`. The finder itself is now part of the template, so the card holds only the guide and the FAQ.
2. **Featured image.** Click "Add feature image" (above the title) and upload `images/piano-finder-featured.jpg`. Alt text: `Piano Finder: six questions, one digital piano that fits you`.
3. **Settings → Facebook card**: upload `images/piano-finder-social.jpg`.
4. **Settings → X card**: upload `images/piano-finder-social.jpg`.
5. **Settings → Excerpt** (optional): leave it empty to use the built-in subtitle.
6. Click **Update**.

The code injection (schema), title, meta description and URL stay as they are.

## 3. Check
- Open `/piano-finder/` on your phone and on a computer, answer the questions, tap "Copy link" and open the link in a private window.
- Click "Find your piano" in the header; it should open the Piano Finder.
- Facebook Sharing Debugger (developers.facebook.com/tools/debug): paste the page URL and click "Scrape Again" so Facebook shows the new image.

## Optional
- `paste/cta-snippet.html` is a "Try the Piano Finder" box you can paste as an HTML card into any article.
- To change pianos, prices or ratings later: edit `src/finder/pianos.json` in the theme, run `sh build.sh`, upload the new `pianoers.zip`.
