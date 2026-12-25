# Site-wide check of all changes (12 Dec 2026)

All 47 sitemap pages loaded with the live theme (desktop). Checked:
- the buy columns the theme adds to tables
- broken images
- in-page anchors (including ids the theme adds)
- JS errors and the H1 count
- JSON-LD validity
- 337 internal links and images
- all 33 Amazon short links (destination ASIN and the pianoers-20 tag)
- leftover wording (Thomann, €/£, UK spellings, Black Friday)

## Mistakes in my own work
| Page | Problem | Fix |
|---|---|---|
| /pianoforall-review/ | The ebook video used Ghost's `kg-video-card` class without Ghost's inner structure. Ghost's card script then threw a JS error on every page view. | Class changed to `kg-card pz-video` in `pianoforall-review/article.html`. Tested: no error, and the video still shows at full width. One find-and-replace on the live post. |
| /best-digital-piano/ | Key-action table got the theme's buy buttons (fixed 12 Dec) | Fixed and verified |

## Fixes delivered but not live
| Page | Problem |
|---|---|
| /best-beginner-pianos/ | The Roland FP-30X button still uses `amzn.to/49rJq4G`, which goes to ASIN B08Z7P8TS7, the white bundle. The corrected link (`link.amazon/B0iYSOiJW`, standard black FP-30X) has been in `best-beginner-pianos/mkii-update/article.html` since 2 Dec. |

## Facts that are out of date (known, not yet fixed)
- /roland-fp-10-review/ says "Price $499.99 list in the US". Amazon showed $549.99 list on 2 Dec.
- /best-beginner-pianos/: Casio PX-S1100 "about $730" (now about $600), Kawai ES60 "$450–$550" (now $449), excerpt "from $300 to $730"
- /black-friday-piano-deals/ and the homepage deals block show discounts checked on 2 Dec

## Needs your check
- /best-digital-piano/ RD-88 link (`link.amazon/B03fuB9wF`) goes to amazon.com/clp/B0D7QKK7BG, not a normal product page
- Two different Roland FP-10 listings are linked: B07MH391ZF (FP-10 review, beginner pianos, deals) and B08XN5GLWY (best digital pianos). Check that both are the standard FP-10.
- `/pbp` (Piano by Pictures) redirects to a page named "…bfcm-recovery…" (a Black Friday / Cyber Monday offer). It may have expired.

## Problems that were already there (not from my changes)
- /lang-lang-the-biography/: 3 broken in-page links (#career, #discography, #influence)
- /simply-piano-review…/: "the usual Black Friday discounts"
- /cookie-policy/ and /privacy-policy/: no meta description

## Checked and fine
- No other page gets theme buy columns, except /best-piano-lessons-online/, which is intended: each course row links to its own course.
- No broken images, no duplicate FAQ schema, and all JSON-LD is valid.
- Exactly one H1 on every page.
- The old site-wide banner is gone, and the homepage deals block shows (theme 1.8.0 is live).
- All Amazon links go to an Amazon product with the pianoers-20 tag (apart from RD-88).
- The theme adds rel="sponsored" to every Amazon link, including the ones written without it.
- No Thomann or piano.al links are left anywhere.
