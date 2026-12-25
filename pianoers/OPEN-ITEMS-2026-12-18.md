# Pianoers.com: everything planned but not done (checked live, 18 Dec 2026)

Each item was checked against the live site on 18 Dec 2026 unless it says "not checkable".

## A. Fixes already prepared but not on the live site

| Page | What's still live | Prepared in |
|---|---|---|
| /best-beginner-pianos/ | 24 × "lbs"; meta description still "$300 to $730"; non-canonical Amazon links | consistency-2026-12/paste/1-… |
| /best-digital-piano/ | Old FP-30X, PX-S1100 and P-145 Amazon links; stale $649.99 / $769.99 in the FAQ schema | consistency-2026-12/paste/3-… |
| /yamaha-p-145-review/ | 10.7" depth, "lbs", old comparison image, **no Product or FAQ schema** | consistency-2026-12/paste/5-… |
| /roland-fp-10-review/ | "$499.99 list" in 3 places (now $549.99), "27 lb 13 oz" in the verdict card, title "Best Key Feel Under $500?" | consistency-2026-12/paste/4-…, roland-fp-10-review/price-2026-12 |
| /black-friday-piano-deals/ | "28 lbs", old links (seasonal: until 31 Dec) | consistency-2026-12/paste/2-… |
| /pianoforall-review/ | `kg-video-card` still on the ebook video: Ghost's script throws a JS error on every page view | SITE-CHECK-2026-12-12.md |
| /best-piano-lessons-online/ | 3 UK spellings left (practise ×2, personalised) | v3/UPDATE-US-SPELLING.md |
| /simply-piano-review…/ | "the usual Black Friday discounts" | SITE-CHECK-2026-12-12.md |
| /lang-lang-the-biography/ | 3 broken in-page links (#career, #discography, #influence); facts not updated (Ravinia 1999, Telarc, age) | ACTION-PLAN #16 |
| /piano-humidifier/ | Link to /best-piano-courses-online/ (a page that doesn't exist) | ACTION-PLAN #19 |
| /privacy-policy/, /cookie-policy/ | No meta description | SITE-CHECK |
| tag/practice | Meta description says "practise" (UK spelling) | new |

## B. Analytics gap (my mistake)
The Piano Finder (`piano_finder`) and printables (`printable_download`) send events to the data layer, but the Tag Manager container I gave you (`theme/analytics/gtm-pianoers-events.json`) has no tags for them. Unless they were added by hand in Tag Manager, GA4 records none of these events.

## C. October audit action plan (pianoers.com-audit/ACTION-PLAN.md): still open
- #5 Ivory post: not rewritten (last modified Nov 2025; title still says "(2025)").
- #6 Author: Katarina has no surname on the site; one consistent bio and author schema still to do.
- #7 /pbp still redirects to an expired "bfcm-recovery" funnel. Ask Piano by Pictures for a permanent link.
- #9 One rating and price per product across round-ups and reviews: not checked in this pass.
- #14 Heading structure on 18 posts: not checked in this pass.
- #15 12 meta titles over 60 characters: flowkey, piano-dehumidifier, climate-control, piano-finder, yamaha-p-145, best-free-piano-learning-apps, piano-with-jonny, pianoforall, piano-basics, piano-humidifier, ivory, synthesia.
- #17 About 50 inline PNG images on 13 pages (heaviest: pianoforall 11, best-piano-lessons-online 6, piano books 6).
- #18 /how-hard-is-it-to-learn-piano-as-an-adult/ still returns 404 (it used to rank). Add a redirect.
- #22 Three humidity posts not merged.
- #23 Tags: "practice" still separate from "lessons" (the plan said merge).
- #24 Product/Course + Review schema missing on 6 reviews: open-studio-jazz, yamaha-p-145, piano-with-jonny, hdpiano, piano-career-academy, worship-music-academy.
- #25 Thin reviews: Flowkey (1,434 words), Piano With Jonny (991).
- #27 No affiliate disclosure page.
- #30 Security headers: only HSTS is set (no CSP, X-Content-Type-Options, Referrer-Policy, frame protection).
- Phase 4: AI-crawler policy in robots.txt not decided.
- Done since October: Stephen Ridley rewrite, tuning guide rewrite, privacy policy update, Claspo removed, GA4 loaded once, www redirect, US spelling and units on most pages, Pianoforall trial update, Alesis MKII, FP-30X link on Best Beginner, acoustic-vs-digital expanded, Pianote expanded, "How we test" page.

## D. Internal linking plan (pianoers.com-audit/INTERNAL-LINKING-PLAN.md)
54 of 120 planned links are live; 66 are missing (about 60 if links to since-removed posts are dropped). Most missing: best-piano-lessons-online (5), pianote-review (5), best-digital-piano (4), best-beginner-pianos (4), piano books (4).

## E. Topical map (topical-map/TOPICAL-MAP.md): 46 new posts planned, 3 written
Written: Roland FP-10 review, Piano Marvel review, Piano scales for beginners.
Still to write, P1 first:
- P1: Yamaha P-145 vs Roland FP-10; best keyboard for kids; do you need 88 keys; Playground Sessions review; Piano by Pictures review; Simply Piano vs Flowkey; Pianoforall vs Simply Piano; how long does it take to learn piano; how to read sheet music; piano chords for beginners; learning piano as an adult; piano tuning cost; types of pianos.
- P2 and P3: 30 more (budget lists, model reviews, vs posts, care, the instrument, pianists).
Site-level pieces still missing: affiliate disclosure page, "Start here" page, navigation by cluster, glossary.

## F. Best Digital Pianos content audit (11 Dec)
Still open: no picks under ~$450 (P-45, Korg B2 not on the page); wording gaps ("electronic piano", "under $1000", travel, seniors); no "prices checked" date; CLP-845 mentioned but not linked; thin CN301 and CLP-885 cards.

## G. Planned features, later phases
- Piano Finder phase 2 (teacher embed, "for teachers" page) and phase 3 ("What piano buyers want" data report).
- Printables phases 2–4 (practice plan PDF, care checklists, teacher kit) and later items (chord chart, scales chart, finger numbers, circle of fifths, "How to read sheet music").
- Brainstorm ideas: sound samples and blind listening test, key action database, tuning cost by state, chord pages with Hover Chords, learning-time data, app accuracy test, "Pianos I would NOT buy", size checker, starter kit builder, deal alerts, "Ask Katarina", ownership reports, "what changed" notes, student panels.
- Competitor analysis: short sound/action clips per model on YouTube; a linkable "every 88-key digital piano by weight and price" chart.

## H. Waiting on you or Katarina
- Katarina: Piano Finder ratings and texts (piano-finder/REVIEW-FOR-KATARINA.md); wording of the printables pages.
- Search Console: request indexing for /piano-finder/ and the four printables pages.
- Pinterest setup (printables/PINTEREST-SETUP.md).
- Facebook and X posts for the Piano Finder; Sharing Debugger re-scrape.
- Ranking-drop investigation (on hold).

## Not checkable from here
Whether the Tag Manager container was imported, GA4 key events and custom dimensions, Bing Webmaster Tools, Facebook page and YouTube channel settings, Hover Chords store listing details (the page links to the Chrome Web Store listing).
