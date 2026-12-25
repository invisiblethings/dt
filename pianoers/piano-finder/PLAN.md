# Piano Finder: plan (15 Dec 2026)

## 1. What the research says

**Search demand (Google US, DataForSEO, Dec 2026)**

| Query | Monthly searches | CPC |
|---|---|---|
| best piano for beginners | 4,400 | $1.82 |
| best keyboard for beginners | 1,900 | $1.69 |
| best digital piano for advanced players | 390 | $2.32 |
| piano finder | 140 (mostly Yamaha's own tool and piano shops) | $0.02 |
| piano quiz | 90 | $2.84 |
| piano buying guide | 70 | $4.41 |
| what piano / keyboard should I buy | 30 + 40 | $0.91–$2.10 |
| which digital piano should I buy, digital piano quiz, best digital piano for me | 0–10 each | – |

**Conclusion:** people search for "best X", not for a quiz. So the finder will **not** be a traffic page on its own. Its job:
1. Turn the visitors you already get (Best Digital Pianos, Best Beginner Pianos, reviews) into confident Amazon clicks.
2. Be the thing people **share** ("I got the FP-30X, what did you get?") and teachers **link to** ("send this to your students' parents").
3. Give you **original data** later: "What 5,000 piano buyers want" is a data story.

The page itself still targets "which digital piano should I buy / what piano should I buy / piano buying guide". There's little volume, but high buying intent and a high CPC.

**Competitors**
- **Yamaha Piano Finder** (yamaha.com/yamahapianofinder): Yamaha models only.
- **Roland "Find your piano"** (roland.com/…/learning-piano/find-your-piano): Roland only.
- **Thomann "Online Expert" / Yamaha Hub "Which digital piano is right for me"**: static articles, no quiz. The Yamaha article is from 2020 and has no prices.
- **Pianodreamers**: big buying guides, but no finder or quiz.
- **Sweetwater**: a phone call with a sales engineer.

**The gap:** no **independent, cross-brand** finder written by a **teacher** that explains *why* a piano fits you, what you give up, and what the whole setup costs. That's what we build.

## 2. What makes ours better

1. **Cross-brand and honest.** Yamaha, Roland, Kawai, Casio, Alesis and Korg. It can also say "you don't need to spend that much".
2. **A teacher's reasoning, not a product list.** Each result has:
   - "Why it fits you": 2–3 sentences built from your answers
   - "What you give up": one honest trade-off
   - "Katarina's note": one line from the review
3. **It connects buying to learning.** Ask how you'll learn (app, teacher, self-taught) and pair the piano with the right app or course from your reviews. Gear-only sites can't do this, and it adds a second affiliate path.
4. **Whole-setup cost.** "FP-10 + stand + bench + headphones ≈ $X." Many buyers forget the stand.
5. **Shareable result.** Each result has its own link, a "Share my match" button and a "send to a parent / partner" option.
6. **Free embed for teachers.** One line of code to put the finder on a teacher's studio site, with a credit link. This is the main way to earn links.

## 3. The questions (6 steps, one per screen, about 30 seconds)

| # | Question | Answers | Used for |
|---|---|---|---|
| 1 | Who is the piano for? | Me, new to piano · Me, coming back after years · Me, I play already · My child · Just trying it out | level, kid mode, "trying it out" allows lighter options |
| 2 | Budget for the piano itself? | Up to $400 · $400–$600 · $600–$900 · $900–$1,500 · $1,500+ · Not sure, show me | hard filter (+10% leeway); "Not sure" shows the best value per level |
| 3 | Where will it live? | Small apartment · I'll move it around · One spot at home, looks matter · Gigs / band | portable, console or stage; depth and weight |
| 4 | What matters most? (pick 2) | Real piano feel · Beautiful sound · Bluetooth & apps · Quiet for neighbors · Light & slim · Looks like furniture | weighting of the scores |
| 5 | How will you learn? | With an app · With a teacher · Self-taught (books / YouTube) · I already play | learning pairing; app needs Bluetooth MIDI or USB |
| 6 | Need a stand, pedal and bench? | Yes, I need everything · I have a stand · Not sure | whole-setup cost |

The results appear straight after step 6, with no email wall. "Change an answer" lets visitors tweak any step without starting over.

## 4. Results screen

- **Your best match** (one piano):
  - photo, name, price band ("$549.99 list, often on sale")
  - "Why it fits you" and "What you give up"
  - Katarina's note
  - **Check Current Deal on Amazon** and **Read my review**
- **Two alternatives**, each with a one-line reason: "Spend less", "Better sound", "Stretch pick" and so on.
- **Your setup cost.** Piano plus the accessories they said they need, shown as a range.
- **Learn with it.** The app or course that fits their answer to Q5, with a link to its review.
- **Why not…?** A short note on one or two popular models it didn't pick. Example: "Alesis: too light for daily practice". This builds trust.
- **Share / save:**
  - copy link, Facebook, X, WhatsApp, "send to someone"
  - optional "Email me my result" (Ghost members, if enabled; see decisions)

## 5. Catalog (single source of truth)

The finder runs on one data file, `pianos.json`, with about 20 pianos. Each entry has:
- name, image, review URL, Amazon link
- price band
- weight and depth
- action
- polyphony
- Bluetooth (audio / MIDI)
- console, portable or stage
- **ratings from 1 to 5**: key feel, sound, speakers, quietness, portability, looks, room to grow
- level range
- trade-off line
- Katarina's note

The links, prices and weights are exactly the ones we just made consistent across the site. **Bonus:** later, the pick boxes on other pages can read from the same file. Then a price or link changes in one place, and the site can't drift out of sync again.

**Proposed catalog**
- **Beginner:** P-145BT, FP-10, ES60, Alesis Recital Pro MKII, P-45, Korg B2 (sold out on Korg's own US store; maybe leave it out)
- **Step up:** FP-30X, P-225, PX-S1100, ES120
- **Advanced / portable:** ES920, FP-90X
- **Console:** KDP120, CLP-835, CN301, CLP-885
- **Stage:** RD-88, MP11SE, CP88, Nord Piano 6
- **"Just trying it out" / kids:** CT-S1, NP-15, Korg Liano (light keys, flagged clearly)

## 6. How the matching works (transparent, testable)

1. **Hard filters:** budget (+10%), setting (a stage answer shows only stage pianos; furniture shows consoles first), and 88 weighted keys unless "just trying it out".
2. **Score** = Σ (rating × weight). The two "matters most" answers get triple weight, the level adjusts "room to grow", and an app learner needs Bluetooth or USB MIDI.
3. **Tie-breakers:** better value, then the pick from your guides.
4. The alternatives are always *different kinds* of choice (cheaper / better at their #1 priority / stretch), never three similar pianos.
5. **Tested exhaustively:**
   - every possible answer combination (about 2,000) runs automatically
   - each gives 3 results within budget, with no discontinued piano and no empty screen
   - a sheet of 25 typical buyers ("adult beginner, $500, apartment, apps") goes to Katarina to sign off

## 7. Page and SEO

- **URL:** `/piano-finder/`
- **Title:** "Piano Finder: Which Digital Piano Should You Buy? (Teacher's Quiz)"
- Below the tool, a short **answer-first buying guide** in plain HTML that Google and AI tools can read:
  - "If you're a beginner on $500 → P-145BT or FP-10…" as a decision table
  - budget tiers
  - what matters
  - an FAQ
- **Schema:** FAQPage and WebApplication. Shared result links get noindex and a canonical to the main page, so there's no thin or duplicate content.
- **Entry points:**
  - a menu item
  - the homepage hero button
  - a compact "Find yours in 30 seconds" box near the top of Best Digital Pianos and Best Beginner Pianos (it replaces the current 2-question finder there)
  - the end of every piano review ("Not sure this is the one?")

## 8. Build (technical)

- A **theme feature** (theme 1.9.0), not code pasted into a post. The engine lives in `main.js`, the styles in `screen.css` and the catalog in theme assets. That makes it fast and cached, and it updates in one place.
- Plain JavaScript, no framework, about 15 KB. It works on phones, can be used by keyboard and screen reader, and has a no-JavaScript fallback (the decision table).
- **Analytics** (dataLayer, as with the deals block): step viewed, answer chosen, completed, result shown, Amazon click, share and embed. This tells us where people drop off and gives the anonymous answer data for a future report.
- **Amazon rules:** no live or stored Amazon prices, only the list-price bands we already use. Buttons say "Check Current Deal on Amazon", with an affiliate disclosure next to them.
- **Verification before delivery:**
  - the scoring tests above
  - Playwright run on desktop and phone (JS errors, layout, every link resolves to the right ASIN with the pianoers-20 tag)
  - gscan theme check

## 9. Phases

| Phase | What | Effort |
|---|---|---|
| **1. Launch** | catalog, engine, 6 questions, results, share link, guide text, analytics, entry points | main build |
| **2. Grow** | "email me my result", teacher embed code and "for teachers" page, setup-cost accessory links | after launch data |
| **3. Data story** | after a few months: "What piano buyers want" report from the anonymous answers, for links and press | later |

## 10. Decisions needed from you

1. **Catalog:** OK with the list in §5? Keep the Korg B2 (sold out) and the stage pianos? Include the light kids' keyboards?
2. **Ratings:** I'll draft the 1–5 ratings for each piano from your reviews and tests, and you or Katarina check them. Fine?
3. **Email:** are Ghost members / newsletter turned on, and do you want "email me my result"?
4. **Accessories:** do you have Amazon links for a stand, bench and headphones you recommend? If not, phase 1 shows the setup cost as a range without accessory links.
5. **Name and URL:** "Piano Finder" at `/piano-finder/`, or something more branded ("Katarina's Piano Matchmaker")?

Sources:
- [Yamaha Piano Finder](https://yamaha.com/yamahapianofinder)
- [Roland: Find your piano](https://www.roland.com/ca/learning-piano/find-your-piano)
- [Yamaha Hub: Which digital piano is right for me](https://hub.yamaha.com/pianos/p-digital/which-digital-piano-is-right-for-me/)
- [Thomann: Digital pianos Quick Questions](https://www.thomann.co.uk/onlineexpert_page_digital_pianos_quick_questions.html)
- [Pianodreamers](https://www.pianodreamers.com/)
- keyword data: DataForSEO Google Ads search volume, US, Dec 2026
