# Yamaha P-145 review: UX, facts and schema update

URL stays the same: `/yamaha-p-145-review/`. The text is the same as the live post, apart from the fact fixes and additions listed below.

## How to update the post
1. Upload the 3 images from `yamaha-p-145-review-images.zip`. The HTML expects them at `/content/images/2026/12/`.
2. In the editor, delete everything (all the HTML cards **and** the YouTube embed card; the video is now inside the HTML) and paste `article.html` into one HTML card.
3. **Code injection → Post header:** paste `code-injection-header.html` (Product + Review with pros and cons, and FAQPage with 9 questions). The old FAQ script inside the article body has been removed, so FAQ schema isn't duplicated.
4. **Meta description** (155 chars): The Yamaha P-145 and P-145BT are still my #1 beginner piano in 2026. Hands-on review after 3 years: feel, sound, specs, P-145 vs BT vs P-45, pros and cons.
   The old one said "after 2 years", but the article says three years.
5. Keep the title, feature image and slug.

## UX and conversion changes
- **Verdict card** under the intro (the theme's single-pick card). It automatically turns on:
  - the "My verdict" box at the top of the post
  - the "Top pick" box in the sidebar
  - the sticky buy bar on scroll
  - Amazon click tracking as `pick_card`
  It uses only the article's own words: the "no-drama king" line, the verdict, the specs plate, and pros and cons from "Who it's best for" and "Downsides".
- **Jump links** to every section under the intro. The existing anchor `#yamaha-p-145-specs-what-you-get` still works.
- **5 Amazon call-to-action boxes**: after the P-145 vs BT section, after the specs, after "Who it's for", in the verdict, and after the FAQ. Each has a product thumbnail and the price note. With the card and the sticky bar there are now 6 Amazon buttons on the page instead of 2. The buttons read "Check Current Deal on Amazon" until Dec 31, then "View on Amazon" (theme 1.7.9).
- **3 new images**:
  - P-145 vs P-145BT checklist
  - specs at a glance
  - "Is it right for you?" (a fit check)
- **P-45 comparison**: the 7 inline-styled boxes became one table with Winner badges. The text is the same.
- **Video**: moved next to the sound section ("Want to hear it?") as a fast-loading click-to-play preview.

## Fact check (sources: Yamaha product pages, Sweetwater, Adorama, Thomann, B&H)
Confirmed: GHC action, CFIIIS sample, 10 voices, 64-note polyphony, 2×7 W speakers, 24.5 lb (11.1 kg), damper resonance, 4 reverbs, Duo mode, USB audio and MIDI, LP-5A pedal unit, P-145BT launched in 2025, Bluetooth is audio only, UD-BT01 for wireless MIDI. P-45: GHS, 2×6 W, 25.3 lb.

Fixed:
- **Price:** the P-145BT's US list price is **$529.99**, not $499.99. Changed in all 8 places, and the table header now says "Price (Dec 2026)". $499.99 was a sale price.
- **Depth:** 10.6" → **10.7"** (271 mm).
- **UD-BT01:** added "for iPhone and iPad".

## Added
- "Yamaha P-145 Alternatives" section: Roland FP-10, Alesis Recital Pro MKII, Kawai ES60, Yamaha P-225
- 4 FAQs: price, Bluetooth MIDI, three pedals, tuning
- New internal links: /alesis-recital-pro-review/, /best-beginner-pianos/#3-kawai-es60, /teach-yourself-piano/, plus /roland-fp-10-review/, /best-digital-piano/ and /acoustic-vs-digital-piano/ again in the new sections

## Optional
The Alesis review shows a score (3.4/5) and Google can show review stars for it. This review has no score, so the Review schema has no rating. If Richard wants a score for the P-145BT, add it to the verdict card and I'll add the rating to the schema.

## P-45 update (Dec 7)
The old text said the P-45 is found "used or as leftover stock only". That's wrong for the US: it's still sold new, about $450 and often on sale for around $400 (Amazon $399.99 on Dec 2; Musician's Friend lists it at $449.99). Yamaha did replace it with the P-145 in 2023, and it's discontinued in some other countries.

Changed:
- P-45 section intro: still sold new in the US, about $450, often around $400
- Comparison table, Price row: "About $450 new, often on sale for around $400". Winner: "P-45 (cheaper)"
- Bottom Line: "budget stops at about $400 → P-45" and "can stretch to the P-145BT (usually about $100 more) → P-145BT", replacing the old "under $420" and "$50 gap" rules
- New Amazon button for the P-45 under the Bottom Line, using your link https://link.amazon/B0fnYYCIq (checked: goes to the P-45 listing, B00UJ9LNDK, with the pianoers-20 tag). The button starts with "Yamaha P-45:" so the theme doesn't relabel it and readers can tell it apart from the P-145BT buttons.
- Alternatives: new "Lowest price for a Yamaha?" entry for the P-45
- New FAQ "Is the Yamaha P-45 discontinued?" (FAQ schema now has 10 questions; paste the new code-injection-header.html)
