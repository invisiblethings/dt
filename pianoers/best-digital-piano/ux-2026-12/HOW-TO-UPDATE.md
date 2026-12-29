# Best Digital Pianos: Thomann removal and UX update (Dec 8)

Built from the live article as of 8 December 2026 (`live-content-2026-12-08.html`). Run `python3 transform.py && python3 stage2.py` to rebuild `article.html` from it.

## How to update
1. Open the post. Its content is one HTML card: replace everything in it with `article.html`. The file already includes the `kg-card` markers, which Ghost ignores inside the card.
2. No new images to upload. Code injection, title, meta and feature image stay as they are; none of them mention Thomann.

## Removed
- All 12 Thomann buttons (piano.al links) and the "US/Canada" and "EU/Your Country" labels. Each pick now has one button: Amazon, or Kawai / Guitar Center for the CN301 and CLP-885 as before.
- "In Europe, Thomann sells its successor, the Roland FP-40" (FP-30X card)
- "In Europe, Thomann stocks almost every model on this page…" (Where to buy)
- "Buttons to Amazon and Thomann are affiliate links" → "Buttons to Amazon are affiliate links"
- The CSS for the two-store button layout

## Readability and UX
- **Jump links** under the quick answer, to every main section
- **Comparison:** the 7-column table, which squeezed into a name and a cut-off button on phones, is now a list:
  - desktop: model and "best for", price, key action, weight, and a compact "Price on Amazon" button
  - phones: one card per piano, with price, action and weight side by side
  - sound and speakers are still listed on each piano's own card further down
- **Two summary images with tiny text** ("by budget" and "which should you buy") are replaced by one HTML "Which digital piano should you buy?" picker. It has real text, and each piano links to its verdict.
- **Under $500:** the bullet list with six stacked buttons, plus the separate image gallery, is now 3 cards with a photo, text, a review link and one Amazon button. On phones the photo sits beside the text.
- **Key actions image** → an HTML table with Entry / Step up / Flagship badges. Same data, readable on phones.
- **Weights image** → HTML bars with the weight in lb.

## Also fixed
- US spelling: practise → practice, colours → colors, favourite → favorite
- Weights now show lb first, e.g. "24.5 lb (11.1 kg)", in the text, the spec boxes and the comparison list

## Dec 10: Quick answer links
- Each piano in the Quick answer box links to its verdict on the page: FP-30X, P-145BT, FP-10, ES920, KDP120 and CLP-835.
- The 3 beginner cards now have their own anchors (`#yamaha-p-145bt`, `#roland-fp-10`, `#kawai-es60`). The picker and the comparison list link to these instead of the whole under-$500 section.
- Cards and pick boxes stop a little below the top of the screen, so the sticky header doesn't cover them.

## Dec 11: stage piano links
- Roland RD-88, Kawai MP11SE, Yamaha CP88 and Nord Piano 6 are linked from their names in "Best stage pianos" (no buttons in that section).
- RD-88 weight shown as "29.8 lb, or 13.5 kg".
- Link check:
  - MP11SE → Amazon B0DPBC3HB1, tag pianoers-20 ✓
  - CP88 → Amazon B07MV2B48Q, tag pianoers-20 ✓
  - RD-88 (link.amazon/B03fuB9wF) → amazon.com/clp/B0D7QKK7BG. That's not a normal product page, and I couldn't see the pianoers-20 tag. Open it yourself; if it isn't the RD-88 listing with your tag, make a new link.

## Dec 11: Nord Piano 6 and PX-S3100
- Nord Piano 6: name linked (B0DRDK2HX2, tag pianoers-20 ✓)
- Casio PX-S3100: linked in the key-action table (B0B5FG7V5Y, tag pianoers-20 ✓). The PX-S1100 in the same cell links to its pick card.

## Dec 12: removed the theme's buy buttons from the key-action table
The theme adds a "where to buy" column to any table whose first-column names match a pick, or whose rows link to a pick with "#". The brand names (Yamaha, Kawai…) matched, so every row got the same button. Fix: "Key action" is now the first column, and the PX-S1100 link in the table is an absolute URL. Checked with the live theme: no buy column on any table.

## Dec 12: applied to the live version (as pasted)
- Key-action table: "Key action" is the first column and the PX-S1100 link is absolute, so the theme no longer adds buy buttons (checked with the live theme: 0 buy columns)
- Trust box: removed "in the US, Canada and Europe" (Thomann is gone). "Some buttons are affiliate links (marked below)" → "Buttons to Amazon are affiliate links" (the note it pointed to isn't on the live page)
- Yamaha P-225 Amazon links: rel="nofollow" → rel="sponsored nofollow", like every other Amazon link
- KDP120 price note: "Under $2,000 · Mainly sold in North America."
- Kept your removal of the Amazon Associates paragraph at the end of the page

## Dec 13: Roland FP-10 link and prices
- FP-10 links (comparison list and beginner card) → https://link.amazon/B0669Sidg (Amazon B07MH391ZF, the standard black FP-10, tag pianoers-20). The old link went to a different listing (B08XN5GLWY).
- Comparison prices: FP-10 "Under $500" → "$420–$550" ($419.99 on sale, $549.99 list). P-145BT "Under $500" → "$500–$530"
- Quick answer and FAQ: "both under $500" → "both around $500"
- Tested with the live theme: no JS errors, no table buy columns, 2 FP-10 links
