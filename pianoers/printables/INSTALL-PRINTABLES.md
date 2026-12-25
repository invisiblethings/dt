# Free printables: how to publish

## 1. Upload the theme (1.11.0)
Settings → Design & branding → Change theme → Upload `pianoers.zip` → Overwrite → Activate.
All 26 PDFs and their images are inside the theme. You don't upload any PDFs yourself.

Quick check after activating: open https://pianoers.com/assets/printables/pdf/pianoers-treble-clef-notes-chart-letter.pdf. The chart should open.

## 2. Create the four pages
Publish in this order (each one links to the others):

| Folder in `paste/` | Create as | URL |
|---|---|---|
| `treble-clef-notes` | **Post** | /treble-clef-notes/ |
| `bass-clef-notes` | **Post** | /bass-clef-notes/ |
| `piano-notes-chart` | **Post** | /piano-notes-chart/ |
| `free-piano-printables` | **Page** | /free-piano-printables/ |

The three guides work best as posts, so they get your author box, date and table of contents like your other guides. The hub is a page.

For each one:
1. Title, URL slug, meta title and meta description: copy from `settings.txt`.
2. Add an **HTML card** and paste everything from `html-card.html`.
3. **Feature image:** upload the `feature-….jpg` in the same folder, with the alt text from `settings.txt`.
4. **Facebook card** and **X card**: upload the same feature image.
5. **Code injection → Post header** (or Page header): paste `code-injection-header.html` (the FAQ schema).
6. Author: Katarina. Suggested tag for the posts: your learning tag (for example "Lessons").
7. Publish.

## 3. Link to them (recommended)
- **Navigation:** add "Free printables" → `/free-piano-printables/` (Settings → Navigation, or the footer).
- A sentence with a link in these existing articles:
  - `/teach-yourself-piano/`, in the note-reading part: "Print my free treble clef and bass clef flashcards to practise."
  - `/piano-basics-a-beginners-guide-to-the-keyboard/`: link "piano notes chart" to `/piano-notes-chart/`.
  - `/piano-scales-for-beginners/`: link "blank keyboard templates" to `/piano-notes-chart/#templates`.

## 4. After publishing
- Search Console → URL Inspection → request indexing for all four URLs.
- Set up Pinterest (see `PINTEREST-SETUP.md`).

## Updating a printable later
Edit `printables/build/make.py`, run it, copy the new PDFs into `theme/pianoers/assets/printables/pdf/`, rebuild the theme and upload it.
