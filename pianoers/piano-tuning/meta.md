# Piano tuning: publishing notes

**A full rewrite of an existing post. Keep the URL slug:** `piano-tuning-when-and-why-its-needed`

## Do not change the feature image
The current feature image, `/content/images/2024/05/Tuning-a-Piano.webp`, ranks #1 in Google Images for "piano tuning" (about 12,900 impressions in 28 days in Search Console). **Don't delete, re-upload, rename or replace it.** A re-upload gets a new URL and the image ranking starts over.

Only change its **alt text**, in the feature image settings:
> Piano tuning: a technician turns a tuning pin with a tuning lever inside a grand piano, with red felt mutes between the strings

Keep it as the Facebook and X image too (leave those image fields empty, or set them to the same file).

| Field | Value |
|---|---|
| Post title (H1) | Piano Tuning: Cost, How Often & Signs Your Piano Needs It |
| Meta title (57 chars) | Piano Tuning: Cost, How Often & Signs Your Piano Needs It |
| Meta description (149 chars) | Piano tuning costs about $120 to $230 in the US. How often to tune, 6 signs your piano needs it, pitch raises, and how to find a good tuner near you. |
| Excerpt | What piano tuning costs in the US, how often each piano maker says to tune, the signs your piano needs it, and how to find a Registered Piano Technician. |
| Tags | Care (primary), as now |
| Author | Katarina, as now |
| Code injection → Post header | Paste `code-injection-header.html`: FAQPage with 10 questions |
| Publish date | Keep the original |

The title still starts with "Piano Tuning", which is what Google shows under the image.

## How to replace the content
1. Open the post. Don't touch the feature image except its alt text.
2. Select everything in the editor, delete it, add an **HTML card** and paste all of `article.html`.
3. Update the title, excerpt, meta and social text from the table above, and paste the code injection.
4. Upload the 4 images from `piano-tuning-images.zip`. The HTML expects them at `/content/images/2026/12/`. If Ghost puts them elsewhere, find and replace `2026/12` in `article.html`.

## New images
| File | Where |
|---|---|
| piano-tuning-cost.webp | "How much does piano tuning cost?" |
| how-often-to-tune-a-piano.webp | "How often should a piano be tuned?" |
| signs-your-piano-needs-tuning.webp | "Signs your piano needs tuning" |
| piano-tuning-regulation-voicing.webp | "Tuning vs regulation vs voicing" |

## Keywords (US monthly searches, DataForSEO, Dec 2026)
| Keyword | Where it's targeted |
|---|---|
| piano tuning (18,100) | title, H1, first sentence, "What is piano tuning?" H2, image alt |
| piano tuners (18,100), piano tuner/tuning near me (22,200 each, mostly local) | "How to find a good piano tuner near you" H2, RPT FAQ. The map pack takes most of these clicks; the section is there so the page fits the search |
| how much does it cost to tune a piano (3,600), piano tuning cost (2,400), piano tuning price (1,000) | title, meta description, quick answer, cost H2, cost table and image, first FAQ |
| how often to tune a piano (390), how often should a piano be tuned (320) | title, how-often H2, maker table image, FAQ |
| Signs the piano needs tuning, pitch raise, regulation, voicing | own H2s |

The DIY guide (`/how-to-tune-a-piano-a-simple-guide/`) targets "how to tune a piano". This post links to it 3 times and it already links back here, so the two posts don't compete.

## Sources
- Prices: ThePricer (updated Oct 2026), which collects Thumbtack and HomeGuide data. HomeGuide, Angi and Thumbtack blocked direct reading, so prices are given as ranges with "get local quotes"
- Tuning frequency by maker: Piano Technicians Guild "How often" page, Kawai's FAQ
- A439–A441 rule, regulation and voicing not included in tuning, reconditioning: PTG Piano Care
- Price spread, RPT prices, spring and fall, voicing every 3–5 years: Consumers' Checkbook
- Technician finder: PTG

## Fixed from the old post
- The old post had no prices at all, though cost questions are the most-searched part of this topic
- Replaced long generic sections ("A Symphony of Clarity", "A Stitch in Time Saves Nine") with direct answers
- Added the maker-by-maker tuning frequency, pitch raise, regulation vs voicing, finding a tuner, DIY and digital piano sections, and a 10-question FAQ

## Internal links (9)
/how-to-tune-a-piano-a-simple-guide/ (3×, including #pitch-raise), /climate-control-and-your-piano/, /piano-humidifier/, /piano-dehumidifier-101-why-it-is-important/, /acoustic-vs-digital-piano/, /best-digital-piano/, /how-to-clean-and-maintain-your-piano/

## After publishing
Watch the page in Search Console for 2–4 weeks with both search types, Web and Image. Image impressions should stay about the same; the goal is more clicks from the new title and better text positions for the cost and frequency queries.
