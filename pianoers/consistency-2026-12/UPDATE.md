# Site-wide consistency update (13 Dec 2026)

Every piano now uses **one Amazon link** and the **same price and weight** on every page.

## The reference sheet

| Piano | Amazon link (everywhere) | Price wording | Weight |
|---|---|---|---|
| Yamaha P-145BT | link.amazon/B03YWGgFD | $529.99 list, about $500–$530 | 24.5 lb (11.1 kg) |
| Roland FP-10 | link.amazon/B0669Sidg | $549.99 list, about $420–$550 | 27.8 lb (12.6 kg) |
| Kawai ES60 | link.amazon/B02vkVv9n | about $450–$550 | 24.3 lb (11 kg) |
| Roland FP-30X | link.amazon/B0iYSOiJW | about $650–$700 (under $700) | 32.6 lb (14.8 kg) |
| Yamaha P-225 | link.amazon/B08WTSQ0x | under $800 | 25.4 lb (11.5 kg) |
| Casio PX-S1100 | amzn.to/4fE3MKP (the PX-S1100BK listing) | about $730 (under $750) | 24.7 lb (11.2 kg) |
| Alesis Recital Pro MKII | link.amazon/B05fyH297 | about $350 | 23.2 lb (10.5 kg) |
| Korg B2 | amzn.to/491v9LV | about $500 | 25.1 lb (11.4 kg, Korg spec page) |
| Yamaha P-45 | link.amazon/B0fnYYCIq | about $400–$450 | 25.3 lb |

Every link was resolved: each goes to the right product with the tag pianoers-20.

## What to paste, page by page

### 1. Best Beginner Pianos (`/best-beginner-pianos/`)
This post has 11 HTML cards with normal text between them.

**A. HTML cards.** Replace cards 1 to 10, counted from the top, with `best-beginner-pianos/cards/card-01.html` … `card-10.html`. Card 11 is unchanged.
- Card 1, intro: FP-10 "(about $499)" → "(about $420–$550)". "Last updated November 25, 2026. Prices checked October 6, 2026." → "Last updated December 13, 2026."
- Card 2, quiz: "only 24 lbs" → "only 24.5 lb"
- Card 3, comparison table:
  - removed the pasted Times New Roman styling
  - caption no longer says "checked October 6"
  - P-145BT ~$500–$530, FP-10 ~$420–$550
  - exact weights
- Cards 4–10, the seven pick boxes:
  - exact weights
  - "checked Oct 6, 2026" removed from the price notes
  - P-145BT: "about $500–$530 ($529.99 list)"
  - FP-10: "about $420–$550 ($549.99 list)"
  - P-145BT and ES60 buttons moved to the site-wide links

**B. Text in the editor, outside the cards.** Find each one with Ctrl/Cmd+F:
1. "Just 24 lbs" → "Just 24.5 lb" (P-145BT)
2. "23 lbs" → "23.2 lb" (Alesis)
3. "24 lbs" → "24.3 lb" (ES60 list)
4. "At just 24 lbs, it's also" → "At just 24.3 lb, it's also" (ES60)
5. "(which costs about $150 more)" → "(which usually costs $100 to $250 more)" (FP-10; matches the FP-10 review)
6. "28 lbs" → "27.8 lb" (FP-10)
7. "25 lbs" → "25.1 lb" (Korg B2)
8. "33 lbs" → "32.6 lb" (FP-30X list)
9. "It's also 33 lbs" → "It's also 32.6 lb" (FP-30X downsides)
10. "25 lbs" → "24.7 lb" (PX-S1100)
11. "weighs about 10 lbs" → "weighs about 10 lb" (Casiotone CT-S1)

**C. Post settings.** Excerpt and meta description: "from $300 to $730" → "from $350 to $730". The cheapest pick is the Alesis at about $350.

### 2. Holiday deals (`/black-friday-piano-deals/`)
Replace the one HTML card with `black-friday-piano-deals/article.html`.
- FP-10, P-145BT, ES60 and P-225 buttons now use the site-wide links
- FP-10 weight "28 lbs" → "27.8 lb"

### 3. Best Digital Pianos (`/best-digital-piano/`)
- Replace the HTML card with `../best-digital-piano/ux-2026-12/article.html`. This includes the 13 Dec FP-10 fixes and step 10:
  - P-145BT, FP-30X and PX-S1100 links unified
  - ES60 price "Around $500" → "$450–$550"
- **Code injection, Post header:** replace it with `../best-digital-piano/ux-2026-12/code-injection-header.html`. The live FAQ schema still says "At $649.99", "P-225 ($769.99)", "ES120 ($899 to $999)" and "both about $500", which don't match the page. The new one is generated from the page's FAQ. The ItemList is unchanged.

### 4. Roland FP-10 review (`/roland-fp-10-review/`)
Same files as before: `../roland-fp-10-review/price-2026-12/article.html` and its `code-injection-header.html`. One extra fix: the spec box weight "27 lb 13 oz" → "27.8 lb".

### 5. Yamaha P-145 review (`/yamaha-p-145-review/`)
- Replace the HTML card with `yamaha-p-145-review/article.html` ("24.5 lbs" / "25.3 lbs" → "lb", 3 places).
- **Code injection, Post header:** paste `yamaha-p-145-review/code-injection-header.html`. The live page has **no** review or FAQ schema; this file was made with the UX update but isn't live yet. Its 10 FAQ answers match the live page word for word.

## Checked
Every page was rendered with the live theme, desktop and phone, with the new content and code injection in place:
- 0 JS errors
- 0 theme-added buy columns
- 0 broken anchors or images
- no sideways scroll on phones
- every FAQ schema answer is on the page
- every Amazon link has rel="sponsored"

Top boxes and sticky bars now read:
- P-145BT (beginner page): "about $500–$530"
- P-145 review: "$529.99 list, often on sale"
- FP-10 review: "$549.99 list, often on sale"

Site-wide, each Amazon product now has exactly one link.

## Left as is
- PX-S1100: Best Digital Pianos linked a second listing (B0BQCS8BVJ). I couldn't open Amazon to confirm what it is, so every page now uses the link that resolves to the "PX-S1100BK" product page.
- RD-88 link (link.amazon/B03fuB9wF) still opens an Amazon /clp/ page with no visible tag. Please check it in your Associates dashboard.
- "Best key feel under $500" for the FP-10 is still in post titles, on the deals page and on Best Beginner Pianos. It's true at the usual sale price, and every price line now says "$549.99 list".
