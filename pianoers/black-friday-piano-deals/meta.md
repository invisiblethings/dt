# Black Friday piano deals: publishing notes

**Page** (Pages). URL slug stays `black-friday-piano-deals` for Cyber Monday: changing it would break the links you've already shared. The slug has no year, so you can update the same page next November and keep its rankings.

| Field | Value |
|---|---|
| Page title | Holiday Piano Deals 2026: Up to 24% Off Roland & Yamaha (Still On After Cyber Monday) |
| Meta title (56 chars) | Holiday Piano Deals: Up to 24% Off Roland FP-10 & Yamaha |
| Meta description (152 chars) | Cyber Monday is over, but these piano deals aren't: Roland FP-10 24% off, Yamaha P-225 16% off, P-45 11% off. Re-checked by a piano teacher on Dec 2. |
| Excerpt | Some piano deals outlasted Cyber Monday: Roland FP-10 24% off, Yamaha P-225 16% off, Yamaha P-45 11% off, and the Roland FP-90X at a 12-month low. |
| Author | Katarina |
| Feature image | `piano-deals-featured.webp`. It's used for search and share previews only (see step 3). Alt: Black Friday piano deals 2026 |
| Facebook / X image | `piano-deals-social.webp` |
| Code injection → Page header | `code-injection-header.html` (ItemList of the 6 pianos + FAQPage, 7 questions, matching the visible FAQ word for word) |

## How to publish
1. **Images:** upload the 3 images from `black-friday-piano-deals-images.zip` this month.
2. **Content:** paste `article.html` into **one** HTML card. It contains:
   - the dark hero, with the page's H1, a live countdown to the end of Cyber Monday and two buttons
   - the affiliate disclosure (pages don't show the theme's automatic one)
   - the deal checker
   - the piano finder
   - the target price table
   - the 6 verdict cards
   - the checklist, the FAQ and the small scripts that run the countdown and checker
3. **Page settings → turn OFF "Show title and feature image".** The hero already has the title. Leaving it on shows the title twice.
4. Fill in the meta and social fields, paste the code injection and publish.
5. Install theme **1.7.6**, so the site banner links here until Cyber Monday ends.
6. Request indexing in Search Console straight away.

## Discounts (checked November 27)
The page shows **percentages only, no dollar prices**. It covers all **14 digital pianos** your site recommends, grouped by budget, with a switcher under the hero.

| Budget | On sale | No deal |
|---|---|---|
| Under $500 | Roland FP-10 −24%, Donner DEP-20 −22%, Alesis Recital Pro MKII −19%, Yamaha P-45 −11% | Yamaha P-145BT, Kawai ES60 (usual price, $449) |
| Under $1,000 | Casio PX-S1100 −18%, Yamaha P-225 −16% | Roland FP-30X, Kawai ES120 |
| $1,000 and up | (none) | Kawai ES920, Roland FP-90X, Kawai KDP120, Yamaha CLP-835 |

- **Full verdict cards:** the 3 teacher picks on sale (FP-10, Alesis MKII, PX-S1100). The hero tiles are those 3 plus the Yamaha P-225.
- **Compact cards:** the other 10. Each has a "Get the deal" button (on sale) or "View on Amazon" (no deal), plus a link to its review or its section in Best Digital Pianos.
- **Left out:** Kawai CN301 and Yamaha CLP-885 (no Amazon link yet), the Korg B2 (sold out) and the Loog (kids).

**Keep it accurate:** check the discounts daily until Cyber Monday, and send me changes; the percentages live in `all.json`. Amazon expects price and discount claims to be current.

## Links in
- **Homepage:** a card or link near the top until Cyber Monday.
- **/best-beginner-pianos/:** one line under the quick answer, "Shopping this weekend? See this year's **Black Friday piano deals**."
- **/yamaha-p-145-review/, /roland-fp-10-review/, /alesis-recital-pro-review/:** "Black Friday price check: see what counts as a good deal."

## After Cyber Monday
The countdown switches to "Deals have ended" on its own. Change the title to "Best Time to Buy a Digital Piano (and What's a Good Price)" and the hero line to match. The deal checker and target prices stay useful all year, and you can switch the title back next November.

## December 2 update
- **Still on:** Roland FP-10 −24%, Yamaha P-225 −16%, Yamaha P-45 −11%, Casio PX-S1100 ~18% below its usual $730, Roland FP-90X "365-day low price" (shown as "Lowest price in a year", no %).
- **Ended:** Alesis Recital Pro MKII ($349) and Donner DEP-20 ($498.99), both marked "No deal".
- **Page changes:** retitled "Holiday Piano Deals", countdown removed (Amazon gives no end date), FAQ rewritten for after Cyber Monday.
- **Fixed:** the Roland FP-30X link is now `link.amazon/B0iYSOiJW` (standard black FP-30X, B08SBZW46G, $649.99, no deal). It replaces `amzn.to/49rJq4G`, which went to a white bundle. Also replaced on /best-beginner-pianos/.
- **Yamaha P-145BT:** −6% ($499.99, typical $529.99). ES920 and CLP-835 were not re-checked and are still marked "No deal".

## Image file names (December 2)
Renamed to evergreen names that work for any sale and the year-round version: `piano-deals-featured.webp`, `piano-deals-social.webp` and `piano-deal-checklist.webp`. Upload them in December; the article loads the checklist from `/content/images/2026/12/`. The old `black-friday-…` files can stay in Ghost, because nothing links to them any more.
