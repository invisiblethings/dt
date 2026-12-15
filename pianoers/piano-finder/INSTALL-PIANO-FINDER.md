# Piano Finder: how to publish it

## 1. Upload the theme (1.9.0)
Ghost Admin → Settings → Design → Change theme → Upload theme → `pianoers.zip` → Activate.
Nothing changes on existing pages. The finder only appears where you paste it (step 2).

## 2. Create the page
1. Ghost Admin → Pages → New page.
2. Title: **Piano Finder**
3. URL (Page settings → Page URL): `piano-finder`
4. Add an **HTML card** and paste everything from `paste/html-card.html`.
5. Page settings → **Meta data**:
   - Meta title: `Piano Finder: Which Digital Piano Should You Buy? (Teacher's Quiz)`
   - Meta description: `Answer six quick questions and a piano teacher's quiz matches you with one digital piano, two alternatives and the full setup cost. Free, no sign-up.`
6. Page settings → **Code injection → Page header**: paste everything from `paste/code-injection-page-header.html`.
7. Author: Katarina. Publish.

## 3. Link to it (optional, you choose where)
`paste/cta-snippet.html` is a small "Try the Piano Finder" box. Paste it as an HTML card wherever you want it. Good places:
- Best Beginner Pianos: in place of the old "Find your piano in two taps" card, or just below it.
- Best Digital Pianos: after the comparison table.
- The end of each piano review.

Navigation: Settings → Navigation → add `Piano Finder` → `/piano-finder/`.

## 4. Check after publishing
- Open `/piano-finder/` on your phone, answer the questions and check that the result appears.
- Click "Copy link" and open the link in a private window. The same result should load.
- Google Rich Results Test on the page URL: FAQ and WebApplication should be found.

## Changing pianos, prices or ratings later
The piano list lives in the theme at `src/finder/pianos.json`. After changing it, run `sh build.sh` and upload the new `pianoers.zip`.
