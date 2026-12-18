# Pianoers theme: install and use

`pianoers.zip` is the theme. It's built on Ghost's Headline theme code and tested on Ghost 6.67. It passes gscan, Ghost's official theme checker, with no errors or warnings.

## What it changes

- **New design.** Your teal and amber, new fonts (hosted by the theme, not Google), a sticky header with a "Find your piano" button, and an optional dark mode.
- **Trust strip** under every post title: author, a one-line bio, the "Updated" date and reading time.
- **Contents list** built automatically from each post's H2 headings (or H2 and H3 headings, when a post has fewer than 3 H2s): a sidebar on desktop, a collapsible "On this page" box on phones.
- **Piano finder, verdict cards and Quick answer block** for buying guides, added with HTML cards (see "Writing buying guides").
- **Buy bar.** On posts with verdict cards, a slim bar keeps the top pick's button in reach once the reader scrolls past it. If the reader uses the finder, it shows their match instead.
- **Affiliate safety.** Every link to a domain in the "Affiliate domains" setting gets `rel="sponsored nofollow noopener"` automatically.
- **SEO built in:**
  - breadcrumbs with BreadcrumbList structured data
  - an automatic ItemList for pages with verdict cards
  - one H1 per page
  - a fixed image frame on every featured image, so the page doesn't jump
  - WebP images
  - a "load first" hint on the featured image
  - comments that load only when the reader scrolls near them
- **Featured images of any shape** sit whole inside a 16:9 frame on a soft blurred copy of themselves. Landscape images fill the frame. Nothing gets cropped.

Kept from your current setup: navigation, members and newsletter sign-up, Portal, search, comments, tag and author pages, pagination, all Ghost cards, the `custom-full-feature-image` template (5 posts use it), and your `llms.txt`, with its beginner-pianos entry corrected.

## New in 1.1: engagement features

| Feature | Where | What it does |
|---|---|---|
| Playable piano | Homepage hero, 404 page | Two octaves (one on phones) with a synthesized piano tone, amber key glow and floating notes. On computers, keys A–K play it too. |
| "Name that note" ear trainer | Homepage (and any post via snippet) | Plays a note, the reader taps the key. Streak and best score are saved in their browser. Black keys join after 5 in a row, then a message links to your lessons guide. |
| Singing finder | Buying guides | Each finder key plays a note, and the match arrives with a chord and a burst of notes. |
| Reading-progress keyboard | Top of every post | A row of piano keys under the header fills with amber as the reader scrolls. The contents list shows "N min left". |
| Continue reading | Homepage, posts | Returning readers get "Continue reading: …" on the homepage and "Pick up where you left off" on the post itself. |
| Read badges | All article cards | "42% read" or "Read ✓" on cards the reader has already opened. |
| Sortable tables | Any table in a post | Tap a column heading to sort by price, weight, polyphony and so on. |
| Share | Trust strip and after the article | Opens the phone's share sheet; on computers it copies the link. |
| Motion | Site-wide | Sections ease in as they scroll into view, and buttons press like keys. |
| Course-finder quiz (1.2.0) | Course guides | One question at a time, answers are piano keys. The result shows why it fits, a heads-up if it misses something you asked for, every course's score, a 12-month cost race and a budget option, and it survives a reload. Shareable result link. Scoring is in JSON inside the card. |
| Chord taste (1.2.0) | Any post | Readers play C, E, G and hear the chord. |

**Guardrails:**
- **Sound** plays only after the reader taps or presses a key, never on its own. Every piano has a "Sound on/off" switch, and the choice is remembered.
- **Motion** is skipped for anyone who has "reduce motion" turned on in their system.
- **No layout shift:** all of these features measure 0.
- **Privacy:** reading history and scores stay in the reader's own browser; nothing is sent anywhere.

New theme settings:
- **Site-wide:** Enable piano sounds, Enable animations.
- **Homepage:** Homepage ear game, Ear game link.
- **Post:** Show reading progress.

All are on by default.

To add the ear trainer to a post, use `snippets/ear-trainer.html`. It works like the other snippets.

## Before you install

1. **Back up:** Ghost Admin → **Settings → Advanced → Import/Export → Export**. Keep the file.
2. **Leave Headline installed.** Installing a new theme doesn't delete it, and it's your one-click way back.

## Install (about 2 minutes)

1. Ghost Admin → **Settings → Design & branding → Customize**, then **Change theme** (bottom left).
2. Click **Upload theme** and choose `pianoers.zip`.
3. Click **Activate**.

**To go back:** same screen, choose **Headline**, then **Activate**.

## Theme settings

In **Settings → Design & branding → Customize**, the **Site-wide**, **Homepage** and **Post** tabs have these settings:

| Setting | Default | Notes |
|---|---|---|
| Color scheme | Light | "Auto" follows the reader's phone or computer setting; "Dark" is always dark |
| Dark mode logo | — | Upload a light-coloured logo for dark mode. Without one, the theme brightens your normal logo. |
| Header button text / URL | Find your piano → `/best-beginner-pianos/#finder` | Clear the text to hide the button |
| Email signup title / text | Get beginner piano tips by email… | Shown in the footer and under posts, to non-members only |
| Footer text | — | Replaces "Pianoers.com © 2026" |
| Homepage heading | Learn piano and choose the right instrument, with honest advice from a real teacher | Ghost keeps the value you saved before, so change it here if you want the new wording |
| Affiliate disclosure | Some links on this page are affiliate links… | Shown under the title of posts tagged `#affiliate` |
| Affiliate domains | `amzn.to, amazon.com` | Add other stores you earn from, e.g. `sweetwater.com` |
| Table of contents / Sticky buy bar / Author box / Related posts | On | |

**Internal tags** (type them in a post's Tags field, including the `#`):
- `#affiliate` shows the disclosure line under the title. If you use it, delete any disclosure paragraph inside the post, so it isn't there twice.
- `#verified` adds a "Specs checked with manufacturers" chip to the trust strip.

## Homepage sections

Since 1.4.0 the homepage no longer groups posts by tag (every post carries the Lessons, Pianos and Courses tags, which made the same posts repeat). Each post is placed in exactly one spot:

- **Where are you on your piano journey?** Four tabs, three guides each: beginner, buying a piano, choosing lessons, owning a piano.
- **Topic sections:** course and app reviews, practice and methods, pianos and how they work, care, and famous pianists.
- **New on Pianoers** shows up to three posts that aren't in any list yet. A post you publish appears there automatically, and the section hides itself when it's empty.

To move a post or add a new one to a section, edit the lists at the top of `tools/build_home.py`, then run `python3 tools/build_home.py` and `sh build.sh`. The script stops with an error if the same slug is in two lists. Don't edit `home.hbs` by hand, because the script overwrites it.

## Five-minute check after activating

Open each of these on your phone and on a computer:

1. **Homepage:** the hero, "Start here" (your 3 featured posts), Latest, and the Pianos / Courses / Care sections.
2. **/best-beginner-pianos/:** the trust strip, the contents list, and the buy bar after scrolling past pick #1.
3. **A full-image post,** e.g. /piano-diy-repair-guide/, with its image spanning the full width.
4. **/tag/pianos/** and **/author/katarina/.**
5. **Search, Sign in, Subscribe,** and comments at the bottom of a post.

## Update the beginner-pianos article to the new cards

The article works as it is, but switching it to the cards turns on the finder, the verdict cards and the buy bar. The ready-made cards are in `content/best-beginner-pianos-cards/`. They're built from your live article and keep your wording and corrected facts.

1. **Quick answer.** Delete the 🎹 "Quick answer" callout. In its place, type `/html` and paste `00-quick-answer.html`.
2. **Finder.** Right below it, add another HTML card with `01-piano-finder.html`.
3. **Each of the 7 products.** Delete these, in order:
   1. the "N. Name" heading
   2. the 💬 quote
   3. the "Verdict:" paragraph
   4. the product image
   5. the "Current Price on Amazon" button

   Insert one HTML card with the matching file (`02-…` for #1 through `08-…` for #7). Leave "Why I Recommend It", "What It Has", "Best For", "Downsides?" and "My Take" as they are, below the card.
4. **Post settings → Code injection:**
   - **Post header:** delete the whole `<style>…</style>` block and the `BreadcrumbList` script, because the theme now handles both. Keep the `ItemList` and `Person` scripts.
   - **Post footer:** delete the script, because the theme now adds `rel="sponsored"` itself.
5. Click **Update**.

**Check the "Why it's here / Watch out for" points.** I wrote them by condensing Katarina's own text from each section. She should still read them and adjust anything that isn't how she'd put it.

**Product images** in the cards use your existing uploads; Ghost serves them as small WebP files automatically. You no longer need to upload the WebP files from the earlier kit.

`content/best-beginner-pianos.html` is the whole article with the cards in place, if you'd rather paste everything at once.

## Writing buying guides with the snippets

Save each file in `snippets/` as a Ghost snippet once, then reuse it in any post:

1. In any draft, type `/html` and paste the snippet file's contents.
2. Hover the card, click the **snippet** icon (the bookmark in the card toolbar) and name it, e.g. "Pianoers: verdict card".
3. From then on, type `/` plus the snippet name in any post to insert it, and edit the text.

| Snippet | Use |
|---|---|
| `quick-answer.html` | 2–3 sentence answer near the top of a guide |
| `pick-card.html` | One per product. Give each a unique `id` and its `data-rank`. |
| `piano-finder.html` | Optional. Map each answer combination to a card `id` (instructions are inside the file). |
| `ear-trainer.html` | The "Name that note" game, for lesson or practice posts |
| `course-quiz.html` | 1.2.0: the course-finder quiz (data-driven; see `best-piano-lessons-online/QUIZ.md`) |
| `chord-taste.html` | 1.2.0: the 30-second "play a C chord" mini-lesson |

## Measured results (local copy of your site, same content, same scripts)

| Lighthouse | Headline (current) | Pianoers theme |
|---|---|---|
| Desktop performance | 76 | **95** |
| Desktop layout shift | 0.331 (poor) | **0.014** (good) |
| Phone performance | 38–48 | **50** |
| Accessibility | 91 | **100** |
| SEO | 100 | 100 |

Every page type was also checked in a browser at phone and desktop widths: no sideways scrolling, one H1 per page, no images without alt text, and no script errors from the theme.

**About the phone score:** most of what's left is JavaScript the theme doesn't control: Ghost's own Portal (members) and search apps, plus the Google Tag Manager and Claspo scripts in **Settings → Code injection → Site header**. In the actual phone trace, the article title renders after about 1.3 seconds; Lighthouse's lower score comes from its simulation charging those scripts to page load. Options to consider:
- remove Claspo if its pop-ups aren't earning their keep
- trim GTM to the tags you actually use

Real-visitor numbers (Core Web Vitals) appear in Search Console about four weeks after launch.

## Folder contents

| Path | What it is |
|---|---|
| `pianoers.zip` | The theme to upload |
| `pianoers/` | The theme's source, for future edits (re-zip the folder contents to upload changes) |
| `content/` | The converted beginner-pianos article and its cards |
| `snippets/` | Reusable Quick answer, verdict card and finder snippets |
| `design-preview-template.html` | The approved design preview |

## Changelog

- **1.11.1** (18 Dec 2026). The header "Find your piano" button, the homepage "Find your piano in 30 seconds" button and the homepage "Piano finder" tool card link to the quiz on Best Beginner Pianos (`/best-beginner-pianos/#finder`) again, as before 1.10.0. The header button follows Settings → Design → Header button URL.
- **1.11.0** (15 Dec 2026). Free printables: 26 PDFs (treble and bass clef charts and flashcards, grand staff chart, 88-key chart, blank keyboards; adult and kids versions; US Letter and A4) and their preview and Pinterest images are served from `assets/printables/`. New styles for download cards (`.pz-dl`), the license note and the Pinterest image. PDF downloads are sent to Tag Manager as `printable_download` with the file name. Built by `printables/build/` (`make.py`, `images.py`, `pages.py`).
- **1.10.4** (15 Dec 2026). Piano Finder result links (`/piano-finder/?pf=...`) now tell search engines `noindex, follow`. The `/piano-finder/` page itself stays indexable.
- **1.10.3** (15 Dec 2026). Removed the "Holiday piano deals" block from the homepage, along with its setting (Show seasonal banner) and styles. The Holiday Piano Deals article itself is unchanged.
- **1.10.2** (15 Dec 2026). The "Try the Piano Finder" box now shows its button in amber (it showed as plain text). Boxes already in articles update by themselves.
- **1.10.1** (15 Dec 2026). Fix: browsers that had visited the Piano Finder before kept showing the old finder, because its script address didn't change. The script address now includes a fingerprint of the file (`finder.js?h=...`, added by `build.sh`), so every update reaches every visitor at once.
- **1.10.0** (15 Dec 2026). Piano Finder redesign. New page template `page-piano-finder.hbs` (Ghost uses it automatically for the page with the URL `piano-finder`): a dark stage hero with an animated keyboard, the finder card, then the page content. The finder has a six-key progress keyboard, icon answer tiles, 1–6 keyboard shortcuts, optional piano sounds (off by default), a spotlight result with rating bars, a setup-cost receipt and a banner on shared results. The header button and the homepage "Find your piano" buttons now go to `/piano-finder/` (a header button still set to `/best-beginner-pianos/#finder` is redirected there automatically).
- **1.9.0** (15 Dec 2026). Adds the **Piano Finder**: a six-question quiz that recommends one piano plus two alternatives, the setup cost and a learning app. It runs only on a page that contains `<div class="pz-pf" data-piano-finder>`; no other page loads its script (`assets/js/finder.js`), and the theme never adds it anywhere by itself. The piano list and ratings are in `src/finder/pianos.json` (run `sh build.sh` after changing it). Results can be shared with a link (`?pf=...`). Tag Manager receives `piano_finder` events with `pf_action` = start, answer, complete, shared_view, buy_click, review_click, share, restart. New style for the optional `.pz-pf-cta` snippet. Page content and setup steps: `pianoers/piano-finder/INSTALL-PIANO-FINDER.md`.
- **1.8.0** (9 Dec 2026). The site-wide banner above the header is gone. In its place, the **homepage only** shows a "Holiday piano deals" block under the hero: up to 24% off, three deal tiles (Roland FP-10 24%, Casio PX-S1100 18%, Yamaha P-225 16%) and a "See all holiday deals" button to `/black-friday-piano-deals/`. It hides itself on January 1 in the visitor's time zone. Turn it off under **Settings → Design → Site-wide → Show seasonal banner**. The block lives in `partials/home-deals.hbs`. Clicks are sent to Tag Manager as `promo_click` (`home-holiday-deals-2026`). The homepage care section now says "explained by a piano teacher" instead of "a concert pianist".
- **1.7.9** (2 Dec 2026). Holiday deals. Until December 31 (Pacific time) every Amazon button says **"Check Current Deal on Amazon"**; it switches back to "View on Amazon" on its own on January 1. The site banner now says "Holiday piano deals are still on: up to 24% off the pianos we tested" with a "See the deals" button to `/black-friday-piano-deals/`, until December 31 in the visitor's time zone. The banner no longer shows on the page it links to.
- **1.7.8** (29 Nov 2026). Cyber Monday. From November 29 (Pacific time) the Amazon buttons say **"Cyber Monday Deal on Amazon"** instead of "Black Friday Deal on Amazon"; they still switch back to "View on Amazon" on December 1. The site banner shows "Cyber Monday piano deals are live" on Sunday and "Cyber Monday: last day for deals" on Monday, both linking to the deals page.
- **1.7.7** (27 Nov 2026). Fix: pages with verdict cards (such as the Black Friday deals page) showed the page title squeezed into a narrow column. The two-column header with the feature image beside the title now applies to posts only.
- **1.7.6** (27 Nov 2026). The Black Friday and Cyber Monday banners now link to the new **Black Friday piano deals** page (`/black-friday-piano-deals/`), with the button "See the deals". Publish that page before installing this version.
- **1.7.5** (26 Nov 2026). Seasonal banner. A slim autumn-colored bar above the header, on every page, changes on its own: on Thanksgiving it says "Happy Thanksgiving from Pianoers!" with a "Black Friday piano picks" button; Friday to Sunday it switches to "Black Friday piano deals"; on Cyber Monday it says "last day for deals". It goes away on December 1, in the visitor's own time zone. All buttons go to /best-beginner-pianos/. Visitors can close it, and it stays closed for that message. Clicks are sent to Tag Manager as `promo_click`. Turn it off any time under **Settings → Design → Site-wide → Show seasonal banner**. The messages and dates live in `partials/promo-banner.hbs` and can be reused for future holidays.
- **1.7.4** (25 Nov 2026). Black Friday buttons. Until midnight Pacific time on November 30 (the end of Cyber Monday), every Amazon button says **"Black Friday Deal on Amazon"** instead of "View on Amazon": the top picks box, verdict cards, comparison tables, sidebar and buy bar. It switches back to "View on Amazon" on its own on December 1, so nothing needs undoing. Amazon buttons outside verdict cards (such as "Check current price on Amazon") now get the same label; buttons for other stores keep their own text. On phones the buy-bar button wraps onto two lines, so the product name still fits.
- **1.7.3** (25 Nov 2026). Updated `llms.txt` and a new `robots.txt`, both served from the theme.
  - **llms.txt** is rebuilt from the live site. It lists all 37 posts and the site's pages with their current titles and plain one-line descriptions, grouped as: main guides, digital pianos, learning piano, courses and apps, piano care, pianists, free tools, about. The four removed posts are gone: two return 404 (Ahmad Jamal, Cole Lam) and two redirect (How the piano works, Piano SOS). The new posts are added: Piano Scales for Beginners, the Roland FP-10 and Piano Marvel reviews, How we test and Hover Chords. The outdated Stephen Ridley description is replaced.
  - **robots.txt** keeps Ghost's default rules and also keeps crawlers out of private post previews (`/p/`), unsubscribe links (`/unsubscribe/`) and the affiliate redirect links `/PFA`, `/pianoforall` and `/pbp`. Those rules match the exact paths only, so `/pianoforall-review/` stays crawlable. All AI and search crawlers are still allowed, as before.
- **1.7.2** (24 Nov 2026). In-page links land in the right place. On phones, links such as "the hybrid plan" on /best-piano-lessons-online/ stopped up to about 4,300 px short of their target. Three causes, all fixed:
  - **Placeholder heights on verdict cards.** `content-visibility: auto` drew off-screen verdict cards as 780 px placeholders, but they're 973–1,467 px tall. The page grew during the scroll and the scroll ended far above the target. The rule is removed from `.pz-pick`; it stays on the homepage sections, comments and footer, which no in-page link scrolls past.
  - **Header offset applied twice.** `scroll-margin-top` on headings, verdict cards and the quiz was added on top of the page-wide `scroll-padding-top`, so targets stopped about 168 px down instead of 84 px. Only the page-wide padding remains.
  - **Scroll-in animation.** Elements that are link targets (anything with an `id`, such as verdict cards) now fade in without the 18 px slide. The slide made card links land 18 px too high.

  Checked at 390×844 and on desktop, on /best-piano-lessons-online/ and /best-digital-piano/. These all land 84 px from the top, just under the header, with no jump after the scroll stops: the hybrid plan, best picks by goal, the quiz, quick-answer links, top-picks names, comparison-table links, and the "On this page" menus on phone and desktop.
- **1.7.1** (20 Nov 2026). Alt text on every image the theme adds. Bing Webmaster Tools reported "Alt attribute for images is missing" (4 instances on /teach-yourself-piano/): the "Keep reading" thumbnails and the "Related guide" card had an empty `alt`. They now use the post's feature-image alt text, or its title. The top picks box, sidebar pick, buy bar and piano-finder result now use the product name. Nothing else changed.
- **1.7.0** (15 Nov 2026). Keeping readers on the site. Your GA4 data for 8–14 Nov showed about 1.3 views per visitor on the top posts (most people read one page and left) and 0 key events on every page. This release:
  - **"Keep reading" right after the article**, before the share row, author box, sign-up and comments: 3 posts from the same main tag, with images. It replaces the old "Read next" section, which sat below the comments (about 44 phone screens down on /best-digital-piano/). It still follows the "Show related posts" setting.
  - **A "Related guide" card part-way through long posts** (900+ words): one card at a section break about 40% through the text. It picks a related post the article doesn't already link to.
  - **"On this page" bar on phones and tablets**: once the reader scrolls past the contents box, a slim bar under the header shows the current section. Tap it to jump to any section. Hidden on desktop, where the sidebar already does this.
  - **Events for Google Tag Manager**: `affiliate_click` (with placement and product), `read_next_click`, `article_read` (75%), alongside the existing quiz events. Import `analytics/gtm-pianoers-events.json` into Tag Manager and follow `analytics/ANALYTICS-SETUP.md`, so GA4 counts affiliate clicks as key events.
  - The phone buy bar fits long names and the "View on Amazon" button on small phones.

  Checked on copies of 7 live posts on desktop, iPhone 13 and iPhone SE: events fire with the right details, no sideways scrolling, no new console errors, gscan passes.
- **1.6.0** (14 Nov 2026). Post structure for buying guides and reviews. Before this, the first buy button on /best-digital-piano/ sat 6.6 phone screens down (9.9 on /best-beginner-pianos/), and on desktop the sidebar's top pick was hidden below a 24-item contents list. Now, on any post with verdict cards (`pz-pick`):
  - **Top picks box** at the top of the article, built automatically from the verdict cards: rank, photo, "best for", price and a button for the first 3 cards (or a "My verdict" box on a single-product review). Measured: first buy button at 0.8 screens on desktop and about 1 screen on phones. To choose which cards appear, add `data-top="1"`, `data-top="2"`, `data-top="3"` to the cards; otherwise it takes the first three by `data-rank`.
  - **Compact header**: on desktop the title sits beside a smaller feature image; on phones the feature image is hidden on these posts and the header is tighter, so the picks start sooner.
  - **Sidebar**: the top-pick card now sits above the contents list and stays in view; the floating buy bar is hidden on desktop because the sidebar already shows the pick. The contents list skips the individual verdict-card headings on posts with 3 or more cards.
  - **Comparison tables**: every row gets a buy button right after the model name: from the verdict card the row links to, or, for models without a card, from the bullet or paragraph that starts with the model's name and holds its affiliate link. The model name column stays put while the table scrolls sideways.
  - **Button labels name the store, not "Check price"**, since the price is already shown next to them: "View on Amazon", "View at Sweetwater", "View at Guitar Center", "View at Yamaha" (Kawai, Roland, Casio too), or "See the deal" when the store can't be told from the link. Existing "Check … price on Amazon" and "See … at …" buttons in verdict cards are relabelled the same way, so no post needs editing. Course buttons keep their own text ("Try free for 7 days"), and `data-bar-label` still overrides it.
  - **Featured images without blurry bars**: every featured image now shows whole at its own shape, centred on the page background, with no blurred backdrop and no cropping. Full-width featured images (the `custom-full-feature-image` template) fill the width.
  - **Product photos** in verdict cards link to the card's buy button.
  - **Phone buy bar** appears as soon as the top picks box scrolls away.
  - **Affiliate disclosure** now also shows on posts without the `#affiliate` tag whenever the article contains a sponsored link (/best-digital-piano/ and /best-beginner-pianos/ had lost the tag and showed none).
  - The default **Affiliate domains** now include `link.amazon` and `sovrn.co`. On an existing install, paste `amzn.to, link.amazon, amazon.com, sovrn.co, sjv.io, clickbank.net, /PFA, /pianoforall, /pbp` into Settings → Design & branding → Customize → Post → Affiliate domains.

  Posts without verdict cards look exactly as before. Checked on copies of 10 live posts on desktop and iPhone: no sideways scrolling, no new console errors, gscan passes.
- **1.5.4** (4 Nov 2026). A "Follow Pianoers.com on Facebook" link in the footer. It appears automatically once a Facebook page is set in Settings → General → Social accounts, and is hidden until then.
- **1.5.3** (4 Nov 2026). "Add Pianoers as a preferred source on Google" button at the end of every post and a compact version in the footer. It uses Google's documented link (`google.com/preferences/source?q=pianoers.com`), so no Google script is loaded. Readers who add the site see it more often in Top Stories and can see it marked as preferred in AI Overviews and AI Mode.
- **1.5.2** (4 Nov 2026). Feature images are no longer cropped. A feature image now fills its frame only when its shape matches; otherwise the whole image shows on the blurred backdrop, for example a 3:2 image in the 16:9 frame. The frame size is unchanged, so there is no layout shift. Post-card images are unchanged.
- **1.5.1** (31 Oct 2026). Cleaner text for AI search and screen readers. Quiz questions and answers now carry hidden separators, so their plain text reads "Question 1 of 7. Sound on. What do you most want to play? Choose one: Pop songs by chords: ballads, sing-alongs." instead of running together. Spec plates (`.pz-plate`) get a hidden ": " after each label and ". " after each value on every post. YouTube embeds load as a light thumbnail and only start the player on click, which speeds pages up and stops crawlers from reading YouTube's "An error occurred" message as page headings.
- **1.5.0** (31 Oct 2026). Image lightbox. Every image in an article can now be clicked or tapped to open full screen at full resolution (the largest size Ghost has). Zoom by clicking the image, using the zoom button, the mouse wheel, + and − keys, pinching or double-tapping, then drag to look around. Arrow keys, the side buttons or a swipe move between the article's images; Esc, the close button, a tap outside the image or a swipe down closes it. Works with the keyboard (Tab, Enter) and screen readers, and needs no change to any post. Linked images, author photos, post cards and the quiz and piano widgets are left alone.
- **1.4.0** (30 Oct 2026). Homepage rebuild. Each of the 39 posts now appears exactly once (the old homepage showed 18 cards but only 11 different posts; Best Digital Piano and Best Beginner Pianos appeared three times each). New sections:
  - **Hero:** a site search bar, a "Start learning free" button and three trust points next to the playable piano.
  - **Journey tabs:** four tabs, which work by keyboard and screen reader.
  - **New on Pianoers:** fills itself with new posts.
  - **Free piano tools:** links to the finder, course quiz, first-song keyboard, metronome, learning-time calculator and chord tool.
  - **Ear trainer and 30-day challenge:** the ear trainer now sits next to a 30-day challenge card.
  - **Five topic sections:** compact cards showing the update date and reading time.
  - **Meet your teacher:** a block for the site's main author.

  The "Homepage sections" setting is gone, because sections are now set in `tools/build_home.py` (see "Homepage sections"). Checked on a local copy of the site: 39 cards, 39 unique, no console errors, no sideways scrolling on phones, light and dark mode.
- **1.3.2** (19 Oct 2026). Fix: wide and full-width images (Ghost's "wide" and "full" image sizes) were pushed half off the screen on phones and tablets once their scroll-in animation ran. They're now centred with `translate`, which the animation doesn't touch. Nothing else changed.
- **1.3.1** (19 Oct 2026). Verdict cards accept two optional attributes: `data-bar-label` sets the sticky bar's button text (for example `data-bar-label="Try for free"`; the default is still "Check price"), and `data-name` sets a short product name for the bar and the sidebar pick when the card heading is long. Nothing else changed.
- **1.3.0** (12 Oct 2026). Speed release. Measured with local Lighthouse (mobile, Ghost's own third-party scripts allowed): home page score 56 to 90, LCP 10.0 s to 1.8 s, first-load weight 1628 KB to 797 KB, requests 47 to 26. What changed: (1) **Portal loads when needed.** Ghost's sign-in/sign-up script (about 2.5 MB raw) now loads on the first scroll, tap or key press, or at once for `#/portal` links and `?action=` links. A sign-up form submitted before it is ready is held and sent when it is. New setting **Load Portal when needed** (on by default; turn it off if you ever see sign-up misbehave). It replaces the **ear game link** setting, which is now fixed to /best-piano-lessons-online/ (Ghost allows 20 settings). If Ghost changes its Portal version a lot, update `PORTAL_SRC` in `src/main.js`, run `sh build.sh`. (2) Lighter logo (small WebP), one font preload instead of two, no blurred backdrop images behind card thumbnails. (3) Off-screen sections skip rendering until near the screen (`content-visibility`). (4) Pages you are likely to open next are prefetched on hover or tap, and page changes cross-fade in browsers that support it (off when the visitor prefers reduced motion). (5) Readable sources are now in `src/`, and `build.sh` minifies them into `assets/` and rebuilds the zip. 20 pages were compared before and after on desktop and phone: same content, no console errors, no layout shift, no overflow. The remaining slow part is Google Tag Manager; see `snippets/delay-gtm.html`.
- **1.2.0** (11 Oct 2026). New course-finder quiz (`[data-pz-quiz]`, snippet `course-quiz.html`) and chord taste (`[data-pz-taste]`, snippet `chord-taste.html`), built for /best-piano-lessons-online/. Both use the existing piano sound (silent until a tap, "Sound on/off" respected, off when "Enable piano sounds" is off), work by keyboard and screen reader, respect reduced motion and dark mode, and measured layout shift 0. The quiz pushes `quiz_complete` and `quiz_cta_click` to `dataLayer` only if Google Tag Manager is present. Also: the buy bar keeps a card button's own `rel` (vendor links that aren't affiliate links no longer get `sponsored`), and the share code is shared with the quiz. No other component changed.

- **1.1.3** (7 Oct 2026). Fixes from the full-site audit:
  - **Affiliate domains** now also accepts your own redirect paths, so links to `/PFA`, `/pianoforall` and `/pbp` get `rel="sponsored"`. The new default is `amzn.to, amazon.com, sjv.io, clickbank.net, /PFA, /pianoforall, /pbp`. On an existing install, paste that into Settings → Design & branding → Customize → Post → Affiliate domains, because Ghost keeps your saved value.
  - The "Continue reading" pill stays on one line on phones and hides while the menu or the buy bar is open.
  - On tag, author and paginated pages, the first post card's image loads immediately instead of lazily, since it's the main image on those pages.
  - `llms.txt` was rebuilt from the live site: all 38 posts with current titles, proper Markdown links, no dead links, no image URLs.

- **1.1.2** (7 Oct 2026). Fixed two display bugs. An empty "top pick" box showed in the desktop sidebar on posts without verdict cards, and on desktop the buy bar peeked about 17px above the bottom edge before it was meant to appear. Elements marked hidden now always stay hidden, and the bar waits fully off-screen.

- **1.1.1** (7 Oct 2026). The contents list now also works on posts whose sections use H3 headings. If a post has fewer than 3 H2s, the list is built from its H2 and H3 headings instead (e.g. /yamaha-p-145-review/ now shows 9 entries). Posts with 3 or more H2s are unchanged.

- **1.1.0** (6 Oct 2026). Engagement features: playable piano, ear trainer, singing finder, reading-progress keyboard, Continue reading and resume, read badges, sortable tables, share buttons, scroll reveal and key-press buttons. Five new settings. Measured locally: layout shift 0 on all 18 page and device checks; Lighthouse desktop performance 100 (was 95); accessibility and SEO still 100.

- **1.0.1** (6 Oct 2026). Fixed the font preload: the fonts were being downloaded twice, and the late second copy made text jump on slow connections (live About page on phones: layout shift 0.278). Each font now downloads once, early. Also added size-matched fallback fonts, so text keeps its place while fonts load. Measured: layout shift 0 on About, beginner-pianos, tag and full-width pages, even with slowed requests.
- **1.0.0** (6 Oct 2026). First release.
