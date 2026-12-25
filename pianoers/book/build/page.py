"""Writes the Ghost paste files for /free-beginner-piano-book/."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'paste')
PDF = '/content/media/free-beginner-piano-book-pianoers.pdf'; U = 'https://pianoers.com'; I = '/assets/book'
def tune(name, cap, alt, notes, y0=0):
    d = ';'.join(f'{m},{b:g},{x/10:.1f},{(y-y0)/2.9:.1f}' for m, b, x, y in notes)
    return f'<figure class="pz-tune" data-tune="{d}"><div class="pz-tune-pic"><img src="{I}/tune-{name}.webp" alt="{alt}" width="1400" height="406" loading="lazy" decoding="async"></div><figcaption>{cap}</figcaption></figure>'
TUNES = '\n'.join([
 tune('mary', 'Mary Had a Little Lamb', 'Seven sheep standing on a music staff', zip([64,62,60,62,64,64,64], [1,1,1,1,1,1,2], [222,338,452,565,678,791,905], [302,305,312,288,283,303,303]), 100),
 tune('ode', 'Ode to Joy', 'Eight flowers growing on a music staff', zip([64,64,65,67,67,65,64,62], [1]*7+[2], [220,317,413,510,607,704,801,898], [945,938,923,915,923,941,954,960]), 718),
 tune('jingle', 'Jingle Bells', 'Six bells hanging on a music staff', zip([64]*6, [1,1,2,1,1,2], [220,332,446,672,785,898], [1417,1412,1403,1397,1407,1417]), 1220),
 tune('minuet', 'Minuet in G', 'Six paper fans resting on a music staff', zip([74,67,69,71,72,74], [1,.5,.5,.5,.5,2], [220,396,521,647,772,898], [1703,1770,1768,1752,1727,1703]), 1600)])
PEEK = [(1,'Cover','Cover of the Beginner Piano Book'),(9,'Finding your way around the keys','Book page about finding C and F on the piano'),(11,'First tunes, no note reading','Book page with two tunes on the black keys'),(16,'Every note has its own key','Book page linking each note on the grand staff to its piano key'),(18,'Secret words','Book page with a note-reading word puzzle'),(27,'Mary Had a Little Lamb','Book page with the sheet music for Mary Had a Little Lamb'),(31,'Old MacDonald Had a Farm','Book page with Middle C position and Old MacDonald'),(35,'Ode to Joy, hands together','Book page with two versions of Ode to Joy'),(42,'Scales','Book page with the C major and G major scales'),(46,'Minuet in G','Book page with a simplified Minuet in G'),(51,'Certificate','Certificate of achievement on page 51 of the book')]
peek = '\n'.join(f'<a href="{PDF}#page={n}" target="_blank" rel="noopener"><img src="{I}/page-{n:02d}.webp" alt="{a}" width="760" height="1075" loading="lazy" decoding="async">Page {n}: {t}</a>' for n, t, a in PEEK)
FAQ = [
 ('Is the piano book really free?', f'Yes. There is no sign-up and no email. <a href="{PDF}" target="_blank" rel="noopener">Open the PDF</a>, then save it or print it.'),
 ('Is this book for children or adults?', 'Both. The pictures and games suit children, and the explanations are short and clear enough for adults who want to start from zero. Page 5 is written for parents and teachers.'),
 ('Do I need to read music before I start?', 'No. The first two tunes, on page 11, use only black keys and finger numbers. Reading music starts on page 13, and you play your first piece from written notes on page 25.'),
 ('Can I use the book with a 61-key keyboard?', 'Yes. The pieces stay near the middle of the keyboard, so 61 keys are enough. Two of the exploring games ask you to go from the lowest key to the highest, so just use the keys you have.'),
 ('How long does it take to finish the book?', 'It depends on how often you practice. The book suggests 10 to 15 minutes a day, and it includes a 12-week practice log. Move to the next page when you can play a piece slowly and steadily without stopping.'),
 ('Which paper size is the book?', 'A4. To print it on US Letter paper, choose "Fit" or "Fit to page" in the print window.'),
]
CARD = f'''<!--kg-card-begin: html-->
<p class="pz-lead">This free beginner piano book is a <strong>52-page PDF</strong> for children and adults. It starts with how to sit and where the keys are, teaches you to read music, and takes you through <strong>20 pieces</strong>, from Hot Cross Buns on the black keys to a simplified Minuet in G.</p>

<h2 id="hear-it">Every picture is a tune</h2>
<p>A full-size piano has 52 white keys, and the book has 52 pages, one for each key. The pictures hide something too. When sheep, flowers or bells sit on a staff, they are real notes you can play. Press Play to hear how four of them start.</p>
<div class="pz-tunes">
{TUNES}
</div>
<p>Gold always means <a href="/piano-notes-chart/">Middle C</a>, which is why one of the sheep is gold. The cover and five full-page pictures also hide one famous song, line by line. We won't tell you which one.</p>

<h2 id="look-inside">Look inside the book</h2>
<p>Scroll sideways through a few pages. Choose one to open it in the PDF.</p>
<div class="pz-peek" tabindex="0" role="region" aria-label="Pages from the book">
{peek}
</div>

<h2 id="contents">What you will learn</h2>
<ul>
<li><strong>Getting started (pages 6–12):</strong> posture, hand shape, finger numbers, finding C and F, two black-key tunes, how to practice</li>
<li><strong>Reading music (pages 13–23):</strong> treble and bass clef, the grand staff, steps and skips, note values, time signatures, rests</li>
<li><strong>Let's play (pages 24–32):</strong> right hand, left hand, then both hands sharing a tune in Middle C position</li>
<li><strong>Making music (pages 33–37):</strong> legato and staccato, ties, loud and soft, playing with both hands together</li>
<li><strong>Moving on (pages 38–46):</strong> eighth notes, ledger lines, sharps and flats, four scales, broken chords, longer pieces</li>
<li><strong>Extras (pages 47–51):</strong> musical terms, a self-test, answers, a 12-week practice log and a certificate</li>
</ul>

<h2 id="pieces">The 20 pieces in the book</h2>
<p><strong>Tunes you may already know:</strong> Hot Cross Buns, Mary Had a Little Lamb, When the Saints Go Marching In, Old MacDonald Had a Farm, Au Clair de la Lune, Ode to Joy, Jingle Bells and Minuet in G.</p>
<p><strong>New pieces written for the book:</strong> Night Owl, Step Up Step Down, Steady Walk, Bear Steps, Echo Valley, Ping Pong, Ladybird Waltz, Sleepy Cat, Raindrops, Rocket Countdown, Study in Waltz Time and Country Dance.</p>
<p>Hot Cross Buns appears twice, first on the black keys and later in written notes. Ode to Joy has a right-hand version and a version for both hands.</p>

<h2 id="how-to-use">How to use it</h2>
<ol>
<li><strong>Go in order.</strong> Each page builds on the one before it.</li>
<li><strong>Play 10 to 15 minutes a day.</strong> That works better than one long session a week. Next to most pieces there is a tiny keyboard with seven keys, so you can color in one key for each day you practice.</li>
<li><strong>Move on when it feels steady.</strong> You're ready for the next page when you can play the piece slowly without stopping and name the notes.</li>
<li><strong>Learn each hand alone first.</strong> Then put them together, very slowly.</li>
</ol>
<p>Want a day-by-day plan to go with it? Use the <a href="/teach-yourself-piano/">30-day teach yourself piano plan</a>.</p>

<h2 id="note-names">British and American note names</h2>
<p>The book uses the British names for note lengths. If you learned the American names, keep this list next to you. It's also on page 19.</p>
<table>
<thead><tr><th>In the book</th><th>American name</th><th>Beats</th></tr></thead>
<tbody>
<tr><td>Semibreve</td><td>Whole note</td><td>4</td></tr>
<tr><td>Dotted minim</td><td>Dotted half note</td><td>3</td></tr>
<tr><td>Minim</td><td>Half note</td><td>2</td></tr>
<tr><td>Crotchet</td><td>Quarter note</td><td>1</td></tr>
<tr><td>Quaver</td><td>Eighth note</td><td>½</td></tr>
</tbody>
</table>
<p>Two more words to know: a <strong>stave</strong> is a staff, and a <strong>bar</strong> is a measure.</p>

<h2 id="printing">Printing the book</h2>
<ul>
<li>The pages are A4. On US Letter paper, choose "Fit" or "Fit to page".</li>
<li>To save ink, print only the pages you need. The cover and five other pages (6, 13, 24, 33 and 38) are full-page color pictures.</li>
<li>You can also skip printing and put a tablet on the music stand. Print page 50 for the practice log.</li>
</ul>

<h2 id="teachers">For parents and piano teachers</h2>
<p>You don't need to play the piano to help a beginner. Page 5 tells you what to look for and when to move on. Page 51 is a certificate you can sign when the book is finished.</p>
<p class="pz-license"><strong>Free to use:</strong> print copies for yourself, your family, your classroom or your piano studio. If you share the book online, please link to this page instead of uploading the PDF somewhere else, so everyone gets the newest version.</p>

<div class="pz-pf-cta"><p><b>Ready to play page 11?</b><span>You can play your first tune before you read a single note.</span></p><a class="pz-btn" href="{PDF}" target="_blank" rel="noopener">Get the free PDF</a></div>

<h2 id="next">What to use with the book</h2>
<ul>
<li><strong>To learn the notes faster:</strong> print the flashcards on the <a href="/treble-clef-notes/">treble clef</a> and <a href="/bass-clef-notes/">bass clef</a> pages, or see <a href="/free-piano-printables/">all the free piano printables</a>.</li>
<li><strong>To practice scales:</strong> the <a href="/piano-scales-for-beginners/">first 9 piano scales</a>, with fingerings and a scale player.</li>
<li><strong>When you want a longer method:</strong> compare the <a href="/best-piano-books-for-adult-beginners/">best piano books for adult beginners</a>.</li>
<li><strong>If you don't have a piano yet:</strong> the <a href="/piano-finder/">Piano Finder</a> asks six questions and suggests one.</li>
</ul>

<h2 id="faq">Free beginner piano book FAQ</h2>
<div class="pz-pf-faq">
''' + '\n'.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ)) + f'''
</div>

<figure class="pz-pin"><img data-pin-description="Free beginner piano book PDF: 52 pages and 20 pieces for children and adults, from finger numbers and note reading to Ode to Joy and Minuet in G. pianoers.com" src="{I}/pin-free-beginner-piano-book.jpg" alt="Free beginner piano book PDF with 52 pages and 20 pieces" width="1000" height="1500" loading="lazy" decoding="async"><figcaption>Save this to Pinterest to find it again.</figcaption></figure>
<!--kg-card-end: html-->
'''
strip = lambda s: re.sub(r'<[^>]+>', '', s)
G = {"@context": "https://schema.org", "@graph": [
 {"@type": "Book", "@id": U+"/free-beginner-piano-book/#book", "name": "Beginner Piano Book: Book One", "url": U+"/free-beginner-piano-book/", "image": U+I+"/cover.webp",
  "description": "A free 52-page beginner piano book for children and adults: posture, finger numbers, note reading, rhythm, scales and 20 pieces.",
  "author": {"@id": U+"/#organization"}, "publisher": {"@id": U+"/#organization"}, "copyrightYear": 2026, "numberOfPages": 52, "bookFormat": "https://schema.org/EBook", "inLanguage": "en-GB", "isAccessibleForFree": True,
  "about": ["Learning piano", "Reading music"], "encoding": {"@type": "MediaObject", "contentUrl": U+PDF, "encodingFormat": "application/pdf"}},
 {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}]}
SET = f'''Create as: PAGE (not a post)
Title: Free Beginner Piano Book (PDF)
URL slug: free-beginner-piano-book        <- must be exactly this, or the special design won't load
Excerpt: Learn to find the keys, read music and play 20 pieces, one page at a time. For children and adults.
Meta title: Free Beginner Piano Book PDF: 52 Pages, 20 Easy Pieces
Meta description: Download a free beginner piano book for kids and adults: 52 pages on finger numbers, reading music and scales, with 20 pieces to play. No sign-up.
Feature image: feature-free-beginner-piano-book.jpg (also for the Facebook and X cards)
Feature image alt text: Free Beginner Piano Book PDF from Pianoers.com, with the cover and a page of sheet music
Author: the person who should be shown as responsible for the page
'''
def box(b, s, t): return f'<div class="pz-pf-cta"><p><b>{b}</b><span>{s}</span></p><a class="pz-btn" href="/free-beginner-piano-book/">{t}</a></div>'
L = '<a href="/free-beginner-piano-book/">'
SNIP = f'''# Where to link to the book page

Publish the book page first. Then add these. "HTML card" means paste the code into an HTML card. For the one-sentence links, paste the text and link the words in **bold** to `/free-beginner-piano-book/`.

## 1. /free-piano-printables/ (HTML card, before the "Note reading" heading)
If the whole page is one HTML card, paste it right above `<h2 id="note-reading">`.
```html
<div class="pz-dls"><div class="pz-dl"><a class="pz-dl-img" href="/free-beginner-piano-book/"><img src="{I}/page-01.webp" alt="Cover of the free Beginner Piano Book" width="760" height="1075" loading="lazy" decoding="async"></a><div><h3>New: the Beginner Piano Book</h3><p>A 52-page book for children and adults, with 20 pieces to play. It takes you from finger numbers to a simplified Minuet in G.</p><p class="pz-dl-note">{L}See the book and get the free PDF</a></p></div></div></div>
```

## 2. /best-piano-books-for-adult-beginners/ (HTML card, right after "Quick Picks")
```html
{box('Want to try a free book first?', 'We made our own 52-page beginner book. It is a free PDF with 20 pieces and no sign-up.', 'See the free book')}
```

## 3. /teach-yourself-piano/ (two places)
- End of **Step 8: Read music**: "For easy music to read, use our **free beginner piano book**. It has 20 pieces, from single-hand tunes to playing with both hands."
- FAQ **Can I learn piano for free?**, add at the end: "Our **free beginner piano book** gives you 52 pages in a clear order."

## 4. /piano-basics-a-beginners-guide-to-the-keyboard/ (HTML card, near the end)
```html
{box('Practice these basics in order', 'Our free 52-page beginner piano book has 20 pieces that use what you just learned.', 'Get the free book')}
```

## 5. One sentence each
- **/treble-clef-notes/, /bass-clef-notes/, /piano-notes-chart/** in "Next steps": "Then use the notes in real pieces with our **free beginner piano book**."
- **/piano-scales-for-beginners/**: "The C, G, F major and A minor scales are also in our **free beginner piano book**, with pieces to play after them."
- **/5-best-piano-methods-to-learn-quickly/**: "Not ready to buy a method yet? Start with our **free beginner piano book (PDF)**."
- **/bastien-piano-method-is-it-the-right-one-for-you/**: "If you want to try a book before you pay for one, our **beginner piano book** is free."

## 6. Menu
Ghost Admin > Settings > Navigation > Secondary (footer): label `Free piano book`, URL `/free-beginner-piano-book/`.
'''
for n, c in {'html-card.html': CARD, 'code-injection-header.html': '<script type="application/ld+json">\n'+json.dumps(G, indent=1, ensure_ascii=False)+'\n</script>\n', 'settings.txt': SET, 'LINKS-TO-ADD.md': SNIP}.items(): open(os.path.join(P, n), 'w').write(c)
