# How to clean and maintain your piano: publishing notes

**A full rewrite of an existing post. Keep the URL slug:** `how-to-clean-and-maintain-your-piano`

| Field | Value |
|---|---|
| Post title (H1) | How to Clean a Piano and Its Keys Without Damaging It |
| Meta title (53 chars) | How to Clean Piano Keys & Your Piano (Without Damage) |
| Meta description (157 chars) | How to clean piano keys (plastic and ivory), disinfect them safely and clean the case by finish type, plus a simple piano care schedule from a piano teacher. |
| Excerpt | How to clean piano keys and your piano without damaging it: the right cloths, what never to use, ivory keys, digital pianos and a care schedule. |
| Tags | Care (primary), as now |
| Author | Katarina, as now. The text is in first person by a piano teacher |
| Feature image | `how-to-clean-a-piano-featured.webp`. Alt: How to clean and care for a piano, a soft cloth wiping piano keys from back to front |
| Facebook / X image | `how-to-clean-a-piano-social.webp`, with the same title and description as above |
| Code injection → Post header | Paste `code-injection-header.html`: HowTo (6 steps for cleaning piano keys) and an FAQPage with 12 questions |
| Publish date | Keep the original. Ghost updates "Updated" on save |

## How to replace the content
1. Open the post, select everything in the editor and delete it.
2. Add an **HTML card** and paste all of `article.html`.
3. Replace the feature image (delete the Unsplash photo and its "Photo by Markus Gjengaar" caption).
4. Update title, excerpt, meta and social fields from the table above, and paste the code injection.

## Images
Upload all 8 files from `how-to-clean-a-piano-images.zip`. The article HTML expects them at `/content/images/2026/12/`. If Ghost puts them in another folder, find and replace `2026/12` in `article.html`.

| File | Where |
|---|---|
| piano-cleaning-dos-and-donts.webp | after the quick answer |
| how-to-clean-piano-keys.webp | "How to clean piano keys step by step" |
| ivory-vs-plastic-piano-keys.webp | ivory section |
| piano-finish-cleaning-guide.webp | "How do you clean a piano's case?" |
| where-to-put-a-piano.webp | "Where should you put your piano?" |
| piano-maintenance-schedule.webp | "Piano maintenance schedule" |
| how-to-clean-a-piano-featured.webp | feature image |
| how-to-clean-a-piano-social.webp | Facebook and X cards |

The old post's 4 Unsplash photos are no longer used.

## Keywords (US monthly searches, DataForSEO, Dec 2026)
| Keyword | Where it's targeted |
|---|---|
| how to clean piano keys (880), cleaning piano keys (320), piano key cleaner (320) | meta title, quick answer, step-by-step H2, HowTo schema, FAQ |
| how to clean a piano / how to clean piano (260 each) | H1, quick answer H2, intro |
| how to clean ivory piano keys (260), how to whiten piano keys (40), yellowed keys (30) | ivory H3, ivory image, two FAQs |
| piano care (320), piano maintenance (320) | schedule H2, schedule image, H1 "maintain" in slug |
| piano polish (210), cory piano polish (140), how to polish a piano (30) | case section, "Should I polish my piano?" FAQ |
| piano cover (1,600, mostly shopping intent) | "Should you cover a piano?" paragraph and FAQ |
| how to disinfect piano keys (20) and the People Also Ask questions "Can I use Murphy's oil soap on my piano?" and "Can I use 70% isopropyl alcohol to clean my keyboard?" | disinfect H3 and FAQs |
| piano humidity (70) | placement H2, linking to the climate control post so the two don't compete |

## GEO / AEO structure
- Quick-answer box under the intro; each H2 and H3 answers its question in the first bolded sentence
- Question-style headings that match real searches, 12-question FAQ with FAQPage schema
- HowTo schema from the six key-cleaning steps, each with an anchor (`#step-1` to `#step-6`)
- Claims tied to named sources: Piano Technicians Guild (two pages), Steinway, Piano Buyer, and the Roland, Yamaha and Casio owner's manuals

## Fixed from the old post
- Removed the "concert pianist with a Steinway" story, which didn't match the author (a piano teacher)
- Removed the advice to dust the soundboard, vacuum inside and wipe the strings yourself; the PTG advises owners not to clean inside the piano
- Removed "use mothballs": the PTG says not to use moth or insect repellents inside a piano
- Removed "condition the leather" and the "distilled water" requirement, which no source supports
- Added what the old post was missing: ivory keys, disinfecting, digital pianos, polish and Murphy's Oil Soap, a care schedule, and when to call a technician
- Replaced 4 hotlinked Unsplash photos with 8 original images

## Links
Internal (8): /are-piano-keys-still-made-of-ivory/, /best-digital-piano/, /best-beginner-pianos/, /climate-control-and-your-piano/, /piano-humidifier/, /piano-dehumidifier-101-why-it-is-important/, /piano-tuning-when-and-why-its-needed/, /how-to-tune-a-piano-a-simple-guide/

External (5): PTG cleaning & finish care, PTG basic rules, PTG technician finder, Steinway cleaning guide, Piano Buyer

The tuning guide already links here ("how to clean and maintain your piano"). Consider adding a link from `/climate-control-and-your-piano/` and `/are-piano-keys-still-made-of-ivory/` with the anchor "how to clean piano keys".
