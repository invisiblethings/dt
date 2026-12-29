"""Ghost HTML cards + code injection (FAQ schema) for the printables pages."""
import os, json, html
from PIL import Image
from music import Staff, white_range, LANDMARK

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, '..', 'out', 'web')
PASTE = os.path.join(HERE, '..', 'paste')
A = '/assets/printables'
E = html.escape


def img_tag(name, alt, cls='', lazy=True):
    im = Image.open(os.path.join(WEB, name))
    return (f'<img src="{A}/img/{name}" alt="{E(alt)}" width="{im.width}" height="{im.height}"'
            + (' loading="lazy"' if lazy else '') + (f' class="{cls}"' if cls else '') + ' decoding="async">')


def pdf(name, size):
    return f'{A}/pdf/{name}-{size}.pdf'


def dl(title, desc, base, preview, alt, kids=True, note=''):
    rows = (f'<div class="pz-dl-row"><span>{"Adult version" if kids else "PDF"}</span>'
            f'<a href="{pdf(base, "letter")}" target="_blank" rel="noopener">US Letter</a><a href="{pdf(base, "a4")}" target="_blank" rel="noopener">A4</a></div>')
    if kids:
        rows += (f'<div class="pz-dl-row"><span>Kids version</span>'
                 f'<a href="{pdf(base + "-kids", "letter")}" target="_blank" rel="noopener">US Letter</a><a href="{pdf(base + "-kids", "a4")}" target="_blank" rel="noopener">A4</a></div>')
    return (f'<div class="pz-dl"><a class="pz-dl-img" href="{pdf(base, "letter")}" target="_blank" rel="noopener">{img_tag(preview, alt)}</a>'
            f'<div><h3>{title}</h3><p>{desc}</p>{rows}' + (f'<p class="pz-dl-note">{note}</p>' if note else '') + '</div></div>')


LICENSE = ('<p class="pz-license"><strong>Free to use:</strong> print as many copies as you like for yourself, your family, your classroom or your piano studio. '
           'If you share them, please link to this page instead of uploading the PDF somewhere else. That way everyone gets the newest version.</p>')


def faq_html(faq):
    out = ['<div class="pz-pf-faq">']
    for i, (q, a) in enumerate(faq):
        out.append(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{a}</p></details>')
    out.append('</div>')
    return '\n'.join(out)


def strip(s):
    import re
    return re.sub(r'<[^>]+>', '', s)


def schema(faq):
    d = {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]}
    return '<script type="application/ld+json">\n' + json.dumps(d, indent=1, ensure_ascii=False) + '\n</script>\n'


def pin(name, alt, desc):
    return (f'<figure class="pz-pin">{img_tag(name, alt)}'
            f'<figcaption>Save this to Pinterest to find it again.</figcaption></figure>').replace('<img ', f'<img data-pin-description="{E(desc)}" ', 1)


POS_TEXT = {-4: 'Second ledger line below the staff', -3: 'Below the first ledger line', -2: 'First ledger line below the staff',
            -1: 'Space just below the staff', 0: 'Bottom line (line 1)', 1: 'Space 1', 2: 'Line 2', 3: 'Space 2', 4: 'Middle line (line 3)',
            5: 'Space 3', 6: 'Line 4', 7: 'Space 4', 8: 'Top line (line 5)', 9: 'Space just above the staff',
            10: 'First ledger line above the staff', 11: 'Above the first ledger line', 12: 'Second ledger line above the staff'}


def note_table(clef, lo, hi):
    from music import dia, parse
    st = Staff(clef, 0, 0, 0, 2)
    rows = ''
    for n in white_range(lo, hi):
        pos = dia(*parse(n)) - st.bottom
        rows += f'<tr><td><strong>{n}</strong></td><td>{POS_TEXT[pos]}</td><td>{LANDMARK.get(n, "")}</td></tr>'
    return f'<table><thead><tr><th>Note</th><th>Where it is on the staff</th><th>Landmark name</th></tr></thead><tbody>{rows}</tbody></table>'


PAGES = {}

# ------------------------------------------------------------------ treble clef
faq_t = [
    ("What are the notes on the treble clef?",
     "The five lines, from bottom to top, are E, G, B, D and F. The four spaces are F, A, C and E. Notes above and below the staff use short extra lines called ledger lines: Middle C sits on one ledger line just below the treble staff."),
    ("What is the trick to remember treble clef notes?",
     "For the lines, use a sentence like \"Every Good Boy Does Fine\" (E G B D F). Many children prefer \"Elephants Got Big Dirty Feet\". The spaces spell the word FACE. The faster trick is to learn a few landmark notes, such as Middle C, Treble G and Treble C, and read up or down from the nearest one."),
    ("Is Middle C on the treble clef?",
     "Middle C sits on a ledger line just below the treble staff. The same note also sits on a ledger line just above the bass staff, which is why it connects the two clefs on the grand staff."),
    ("Why is the treble clef called the G clef?",
     "The curl of the treble clef wraps around the second line from the bottom, and that line is G (the G just above Middle C, also called G4). The clef tells you where G is, and every other note follows from it."),
    ("Which hand plays the treble clef?",
     "On piano music, the treble clef staff is usually played by the right hand and the bass clef staff by the left hand. Composers sometimes switch, so always check the clef at the start of each line."),
]
t = f'''<p class="pz-lead"><strong>Quick answer:</strong> the five lines of the treble clef, from bottom to top, are <strong>E, G, B, D and F</strong> ("Every Good Boy Does Fine"). The four spaces are <strong>F, A, C and E</strong>, which spell <strong>FACE</strong>. Middle C sits on a short ledger line just below the staff.</p>

<p>Below you'll find a free treble clef notes chart and a set of flashcards to print, in an adult version and a colorful kids version. They're the same tools I'd use with a new student, and they show every note on the staff right above its key on the piano.</p>

<div class="pz-dls">
{dl("Treble clef notes chart", "Lines, spaces, the landmark notes, and every note from Middle C to High C lined up with its piano key.", "pianoers-treble-clef-notes-chart", "pianoers-treble-clef-notes-chart-p1.webp", "Printable treble clef notes chart with lines, spaces, landmark notes and piano keys")}
{dl("Treble clef note flashcards", "15 cards from C4 to C6. The note is on the front; the name and its piano key are on the back. Print double-sided, then cut.", "pianoers-treble-clef-flashcards", "pianoers-treble-clef-flashcards-p3.webp", "Printable treble clef flashcards showing note names and piano keys")}
</div>
{LICENSE}

<h2 id="lines-and-spaces">Treble clef lines and spaces</h2>
<p>Every note on the staff sits either on a line or in a space. Count from the bottom up:</p>
<ul>
<li><strong>Lines: E, G, B, D, F.</strong> Remember them with "Every Good Boy Does Fine". For children, "Elephants Got Big Dirty Feet" usually sticks better.</li>
<li><strong>Spaces: F, A, C, E.</strong> They spell FACE, so they're the easiest to remember.</li>
</ul>
<p>The treble clef is also called the <strong>G clef</strong>, because its curl wraps around the second line, and that line is G.</p>
<figure class="pz-figure">{img_tag("pianoers-treble-clef-notes-chart-kids-p1.webp", "Treble clef notes chart for kids with color-coded notes")}<figcaption>The kids version uses a different color for each letter, on the staff and on the keys.</figcaption></figure>

<h2 id="landmark-notes">Landmark notes: read faster than counting</h2>
<p>Mnemonics help on day one, but counting up from the bottom line every time is slow. My advice: learn a few <strong>landmark notes</strong> by sight, then read every other note as a step or a skip from the nearest one.</p>
<ul>
<li><strong>Middle C (C4):</strong> on the first ledger line below the staff.</li>
<li><strong>Treble G (G4):</strong> on the second line, where the clef curls.</li>
<li><strong>Treble C (C5):</strong> in the third space.</li>
<li><strong>High C (C6):</strong> on the second ledger line above the staff.</li>
</ul>
<p>A <strong>step</strong> moves from a line to the next space (or a space to the next line), one letter up or down. A <strong>skip</strong> moves from a line to the next line (or a space to the next space), two letters. So if you know Treble G, the next line up is B, and the space just above G is A.</p>

<h2 id="every-note">Every treble clef note from Middle C to High C</h2>
{note_table("treble", "C4", "C6")}

<h2 id="flashcards">How to practice with the flashcards</h2>
<ul>
<li><strong>Name it fast:</strong> shuffle, flip a card and say the note name. Put the ones you miss in a separate pile and repeat them the next day.</li>
<li><strong>Play it:</strong> flip a card, find the note on the piano and play it. The back of each card shows exactly which key.</li>
<li><strong>Landmarks first:</strong> start with just the four landmark cards, then add the notes next to them, a few at a time.</li>
</ul>
<p>Five minutes a day works better than one long session a week. The first page of the PDF has a 7-day tracker so you can see your score go up.</p>

<h2 id="mistakes">Common mistakes</h2>
<ul>
<li><strong>Reading treble notes in the bass clef.</strong> The same line or space has a different name in each clef: the bottom line is E in treble clef but G in bass clef. Always check the clef first.</li>
<li><strong>Losing count on ledger lines.</strong> Count the short lines, not the notes. One ledger line below the treble staff is always Middle C.</li>
<li><strong>Only using the mnemonic.</strong> It's a starting point. Once you know the landmarks, stop spelling out the sentence.</li>
</ul>

<h2 id="next">Next steps</h2>
<p>Learn the other half of the grand staff with my <a href="/bass-clef-notes/">bass clef notes</a> chart and flashcards, see every key on the <a href="/piano-notes-chart/">piano notes chart</a>, or find all my <a href="/free-piano-printables/">free piano printables</a> in one place. If you're just starting out, my <a href="/teach-yourself-piano/">30-day plan for teaching yourself piano</a> shows what to practice each day.</p>

<h2 id="faq">Treble clef notes FAQ</h2>
{faq_html(faq_t)}

{pin("pin-treble-clef-notes.jpg", "Free printable treble clef notes chart and flashcards", "Free printable treble clef notes chart and flashcards for piano, with adult and kids versions. From a piano teacher at pianoers.com")}
'''
PAGES['treble-clef-notes'] = (t, faq_t, {
    'title': 'Treble Clef Notes: Free Chart, Flashcards and Easy Tricks',
    'meta': 'The treble clef lines are E G B D F and the spaces spell FACE. Get a free printable treble clef notes chart and flashcards, in adult and kids versions.',
    'feature': 'feature-treble-clef-notes.jpg', 'feature_alt': 'Treble clef notes: free printable chart and flashcards'})

# ------------------------------------------------------------------ bass clef
faq_b = [
    ("What are the notes on the bass clef?",
     "The five lines, from bottom to top, are G, B, D, F and A. The four spaces are A, C, E and G. Middle C sits on one ledger line just above the bass staff."),
    ("What is the rhyme to remember the bass clef notes?",
     "For the lines, use \"Good Boys Do Fine Always\" (G B D F A); children often like \"Grizzly Bears Don't Fly Airplanes\". For the spaces, use \"All Cows Eat Grass\" (A C E G)."),
    ("What is the trick to reading bass clef?",
     "Learn a few landmark notes by sight: Middle C on the ledger line above the staff, Bass F on the fourth line between the clef's two dots, and Bass C in the second space. Then read every other note as a step or a skip from the nearest landmark. Another quick check: a note in the bass clef is two letter names higher than the same line or space in the treble clef."),
    ("Why is the bass clef called the F clef?",
     "The two dots of the bass clef sit on either side of the fourth line, and that line is F (the F below Middle C, also called F3). The clef marks where F is, and the other notes follow from it."),
    ("Which hand plays the bass clef?",
     "On piano music, the left hand usually plays the bass clef staff and the right hand plays the treble clef staff. Sometimes both hands play in the same clef, so check the clef at the start of each line."),
]
b = f'''<p class="pz-lead"><strong>Quick answer:</strong> the five lines of the bass clef, from bottom to top, are <strong>G, B, D, F and A</strong> ("Good Boys Do Fine Always"). The four spaces are <strong>A, C, E and G</strong> ("All Cows Eat Grass"). Middle C sits on a short ledger line just above the staff.</p>

<p>Most beginners find the bass clef harder than the treble clef, simply because they see it less. The free chart and flashcards below fix that: every note is shown on the staff and right above its key on the piano, in an adult version and a colorful kids version.</p>

<div class="pz-dls">
{dl("Bass clef notes chart", "Lines, spaces, the landmark notes, and every note from Low C to Middle C lined up with its piano key.", "pianoers-bass-clef-notes-chart", "pianoers-bass-clef-notes-chart-p1.webp", "Printable bass clef notes chart with lines, spaces, landmark notes and piano keys")}
{dl("Bass clef note flashcards", "15 cards from C2 to C4. The note is on the front; the name and its piano key are on the back. Print double-sided, then cut.", "pianoers-bass-clef-flashcards", "pianoers-bass-clef-flashcards-p3.webp", "Printable bass clef flashcards showing note names and piano keys")}
</div>
{LICENSE}

<h2 id="lines-and-spaces">Bass clef lines and spaces</h2>
<ul>
<li><strong>Lines: G, B, D, F, A.</strong> "Good Boys Do Fine Always", or for children, "Grizzly Bears Don't Fly Airplanes".</li>
<li><strong>Spaces: A, C, E, G.</strong> "All Cows Eat Grass".</li>
</ul>
<p>The bass clef is also called the <strong>F clef</strong>: its two dots sit on either side of the fourth line, and that line is F.</p>
<figure class="pz-figure">{img_tag("pianoers-bass-clef-notes-chart-kids-p1.webp", "Bass clef notes chart for kids with color-coded notes")}<figcaption>The kids version uses a different color for each letter, on the staff and on the keys.</figcaption></figure>

<h2 id="landmark-notes">Landmark notes: read faster than counting</h2>
<p>My advice is the same as for the treble clef: learn a few landmark notes by sight, then read up or down from the nearest one.</p>
<ul>
<li><strong>Middle C (C4):</strong> on the first ledger line above the staff.</li>
<li><strong>Bass F (F3):</strong> on the fourth line, between the clef's two dots.</li>
<li><strong>Bass C (C3):</strong> in the second space.</li>
<li><strong>Low C (C2):</strong> on the second ledger line below the staff.</li>
</ul>
<p>A <strong>step</strong> goes from a line to the next space, one letter. A <strong>skip</strong> goes from a line to the next line, two letters. From Bass F, the space above is G and the line above is A.</p>

<h2 id="every-note">Every bass clef note from Low C to Middle C</h2>
{note_table("bass", "C2", "C4")}

<h2 id="treble-vs-bass">The quick way to switch between clefs</h2>
<p>If you already read treble clef, here's a shortcut: a note in the bass clef is <strong>two letter names higher</strong> than the same line or space in the treble clef. The bottom line is E in treble clef and G in bass clef; the bottom space is F in treble and A in bass. Use it as a check while you learn, then let the landmarks take over.</p>

<h2 id="flashcards">How to practice with the flashcards</h2>
<ul>
<li><strong>Name it fast:</strong> shuffle, flip a card and say the note name. Repeat the ones you miss the next day.</li>
<li><strong>Play it:</strong> flip a card, then find and play the note with your left hand.</li>
<li><strong>Landmarks first:</strong> start with Low C, Bass C, Bass F and Middle C, then add their neighbors.</li>
</ul>

<h2 id="next">Next steps</h2>
<p>Pair this with my <a href="/treble-clef-notes/">treble clef notes</a> chart and flashcards, see where every note sits on the <a href="/piano-notes-chart/">piano notes chart</a>, or browse all my <a href="/free-piano-printables/">free piano printables</a>. Just starting? My <a href="/teach-yourself-piano/">30-day plan for teaching yourself piano</a> shows what to practice each day.</p>

<h2 id="faq">Bass clef notes FAQ</h2>
{faq_html(faq_b)}

{pin("pin-bass-clef-notes.jpg", "Free printable bass clef notes chart and flashcards", "Free printable bass clef notes chart and flashcards for piano, with adult and kids versions. From a piano teacher at pianoers.com")}
'''
PAGES['bass-clef-notes'] = (b, faq_b, {
    'title': 'Bass Clef Notes: Free Chart, Flashcards and Easy Tricks',
    'meta': 'The bass clef lines are G B D F A and the spaces are A C E G. Get a free printable bass clef notes chart and flashcards, in adult and kids versions.',
    'feature': 'feature-bass-clef-notes.jpg', 'feature_alt': 'Bass clef notes: free printable chart and flashcards'})

# ------------------------------------------------------------------ piano notes chart
faq_p = [
    ("What are the 12 piano notes?",
     "C, C♯/D♭, D, D♯/E♭, E, F, F♯/G♭, G, G♯/A♭, A, A♯/B♭ and B. Seven are white keys and five are black keys. After B, the pattern starts again on the next C."),
    ("What is the order of notes on a piano?",
     "From left to right the white keys go A, B, C, D, E, F, G and then repeat. Musicians usually count from C: C, D, E, F, G, A, B, C."),
    ("How do I memorize piano notes?",
     "Use the black keys. C is the white key just left of each group of two black keys, and F is the white key just left of each group of three. Find those two first, then the others are their neighbors. A labeled chart on your music stand for the first few weeks helps too."),
    ("Where is Middle C on the piano?",
     "On a full 88-key piano, Middle C (C4) is the fourth C from the left, near the middle of the keyboard. On most 61-key keyboards it's the third C from the left."),
    ("How many keys does a piano have?",
     "A full-size piano has 88 keys: 52 white and 36 black, from A0 at the bottom to C8 at the top. Many beginner keyboards have 61 or 76 keys."),
]
pc = f'''<p class="pz-lead"><strong>Quick answer:</strong> the white keys of a piano use just seven letters, <strong>A to G</strong>, repeated across the keyboard. <strong>C</strong> is always the white key just left of a group of two black keys. A full piano has <strong>88 keys</strong> (52 white, 36 black), from A0 to C8, and <strong>Middle C is C4</strong>.</p>

<p>Below are three free printables: a chart with all 88 keys labeled, a grand staff chart that lines up every note with its key, and blank keyboard templates for quizzes and coloring. The charts come in an adult version and a colorful kids version.</p>

<div class="pz-dls">
{dl("Piano notes chart: all 88 keys", "Every key labeled with its note name and octave number, including the sharp and flat names of the black keys. Landscape.", "pianoers-piano-notes-chart-88-keys", "pianoers-piano-notes-chart-88-keys-p1.webp", "Printable piano notes chart with all 88 keys labeled")}
{dl("Grand staff and piano keyboard chart", "Every note from C2 to C6 on the grand staff, right above the key you play. Landscape.", "pianoers-grand-staff-keyboard-chart", "pianoers-grand-staff-keyboard-chart-p1.webp", "Printable grand staff chart with every note above its piano key")}
{dl("Blank piano keyboard templates", "Three pages: one octave (large), two octaves, and the full 88 keys, with boxes to write note names. Landscape.", "pianoers-blank-piano-keyboard-templates", "pianoers-blank-piano-keyboard-templates-p1.webp", "Printable blank piano keyboard templates", kids=False)}
</div>
{LICENSE}

<h2 id="find-any-note">How to find any note on the piano</h2>
<p>The black keys come in groups of two and three, and that pattern is your map:</p>
<ul>
<li><strong>C</strong> is the white key just left of the <strong>two</strong> black keys.</li>
<li><strong>F</strong> is the white key just left of the <strong>three</strong> black keys.</li>
<li>From C, the white keys go <strong>C D E F G A B</strong>, then start again on the next C.</li>
</ul>
<p>Two places have no black key between the white keys: <strong>E and F</strong>, and <strong>B and C</strong>. Everywhere else, a black key sits in between.</p>

<h2 id="octaves">What the numbers mean</h2>
<p>The number after a letter is the <strong>octave</strong>. It goes up by one at every C, so the notes run A0, B0, C1, D1 and so on up to C8. <strong>Middle C is C4</strong>: the fourth C from the left on a full 88-key piano. On most 61-key keyboards, it's the third C.</p>
<p>Sheet music doesn't print these numbers, but teachers, apps and tuning guides use them, so it's worth knowing that C4 and Middle C are the same key.</p>

<h2 id="black-keys">The black keys: sharps and flats</h2>
<p>Each black key has two names. It's the <strong>sharp</strong> (♯) of the white key on its left and the <strong>flat</strong> (♭) of the white key on its right. The black key between C and D is both <strong>C♯</strong> and <strong>D♭</strong>. Which name you use depends on the key of the piece.</p>
<p>That gives the 12 notes that repeat across the whole keyboard: C, C♯/D♭, D, D♯/E♭, E, F, F♯/G♭, G, G♯/A♭, A, A♯/B♭, B.</p>
<figure class="pz-figure">{img_tag("pianoers-piano-notes-chart-88-keys-kids-p1.webp", "Kids piano notes chart with color-coded letters on all 88 keys")}<figcaption>The kids version: one color per letter, the same colors as my treble and bass clef charts.</figcaption></figure>

<h2 id="staff-to-keys">From the staff to the keys</h2>
<p>The grand staff chart shows how written notes connect to the keyboard. The treble clef (top) covers Middle C and up, and the bass clef (bottom) covers Middle C and down. Each note sits right above its key, so you can trace a note straight down to where you play it. For more detail on each clef, see my <a href="/treble-clef-notes/">treble clef notes</a> and <a href="/bass-clef-notes/">bass clef notes</a> guides, each with flashcards.</p>

<h2 id="templates">Ideas for the blank keyboard templates</h2>
<ul>
<li>Write in the note names from memory, then check them against the chart.</li>
<li>Color the keys of a scale or a chord, such as C major (C, E, G).</li>
<li>Mark where each hand starts in a new piece.</li>
<li>Teachers: use them for quick note-finding quizzes at the start of a lesson.</li>
</ul>

<h2 id="next">Next steps</h2>
<p>Find all my <a href="/free-piano-printables/">free piano printables</a> in one place. New to the instrument? <a href="/piano-basics-a-beginners-guide-to-the-keyboard/">Piano basics: a beginner's guide to the keyboard</a> walks you through your first steps, and my <a href="/teach-yourself-piano/">30-day plan</a> shows what to practice each day.</p>

<h2 id="faq">Piano notes FAQ</h2>
{faq_html(faq_p)}

{pin("pin-piano-notes-chart.jpg", "Free printable piano notes chart with all 88 keys labeled", "Free printable piano notes chart with all 88 keys labeled, plus a grand staff chart and blank keyboard templates. From a piano teacher at pianoers.com")}
'''
PAGES['piano-notes-chart'] = (pc, faq_p, {
    'title': 'Piano Notes Chart: All 88 Keys Labeled (Free Printable)',
    'meta': 'A free printable piano notes chart with all 88 keys labeled, a grand staff chart and blank keyboard templates. Adult and kids versions, US Letter and A4.',
    'feature': 'feature-piano-notes-chart.jpg', 'feature_alt': 'Piano notes chart: all 88 keys labeled, free printable'})

# ------------------------------------------------------------------ hub
faq_h = [
    ("Are these piano printables really free?",
     "Yes. There's no sign-up and no email. Open the PDF and print it."),
    ("Can I use them with my students?",
     "Yes. Print as many copies as you need for your family, classroom or piano studio. If you share them online, please link to this page instead of uploading the PDF, so everyone gets the newest version."),
    ("Which paper size should I choose?",
     "Choose US Letter in the US and Canada, and A4 almost everywhere else. Both versions have the same content."),
    ("How do I print the flashcards double-sided?",
     "Print pages 2 and 3 double-sided and choose \"flip on long edge\". Each answer lands on the back of its card. On a single-sided printer, print page 2, put the sheet back in the paper tray and print page 3 on the other side."),
]
hub = f'''<p class="pz-lead">Free piano printables for learners and teachers: note-reading charts, flashcards and keyboard charts, each in an adult version and a colorful kids version. Every one comes as a <strong>US Letter</strong> and an <strong>A4</strong> PDF, with no sign-up.</p>

<h2 id="note-reading">Note reading</h2>
<div class="pz-dls">
{dl("Treble clef notes chart", "Lines, spaces, landmark notes and every note from Middle C to High C above its piano key.", "pianoers-treble-clef-notes-chart", "pianoers-treble-clef-notes-chart-p1.webp", "Printable treble clef notes chart", note='Guide: <a href="/treble-clef-notes/">treble clef notes</a>')}
{dl("Bass clef notes chart", "Lines, spaces, landmark notes and every note from Low C to Middle C above its piano key.", "pianoers-bass-clef-notes-chart", "pianoers-bass-clef-notes-chart-p1.webp", "Printable bass clef notes chart", note='Guide: <a href="/bass-clef-notes/">bass clef notes</a>')}
{dl("Treble clef note flashcards", "15 double-sided cards, C4 to C6, with a 7-day progress tracker.", "pianoers-treble-clef-flashcards", "pianoers-treble-clef-flashcards-p3.webp", "Printable treble clef flashcards")}
{dl("Bass clef note flashcards", "15 double-sided cards, C2 to C4, with a 7-day progress tracker.", "pianoers-bass-clef-flashcards", "pianoers-bass-clef-flashcards-p3.webp", "Printable bass clef flashcards")}
{dl("Grand staff and piano keyboard chart", "Every note from C2 to C6 on the grand staff, right above its key.", "pianoers-grand-staff-keyboard-chart", "pianoers-grand-staff-keyboard-chart-p1.webp", "Printable grand staff and keyboard chart")}
</div>

<h2 id="keyboard">The keyboard</h2>
<div class="pz-dls">
{dl("Piano notes chart: all 88 keys", "Every key labeled, including the sharp and flat names of the black keys.", "pianoers-piano-notes-chart-88-keys", "pianoers-piano-notes-chart-88-keys-p1.webp", "Printable piano notes chart with all 88 keys", note='Guide: <a href="/piano-notes-chart/">piano notes chart</a>')}
{dl("Blank piano keyboard templates", "One octave, two octaves and all 88 keys, with boxes for note names.", "pianoers-blank-piano-keyboard-templates", "pianoers-blank-piano-keyboard-templates-p1.webp", "Printable blank piano keyboard templates", kids=False)}
</div>

<h2 id="teachers">For piano teachers</h2>
<p>You're welcome to use every printable in your studio and to hand out copies to students. If you keep a resources page for your students, a link to this page keeps them pointed to the newest versions. The adult versions work for teens and adult beginners; the kids versions use one color per letter, the same colors across every chart.</p>
{LICENSE}

<h2 id="printing">Printing tips</h2>
<ul>
<li>Print at <strong>100% / actual size</strong>, not "fit to page", so the cards line up when printed double-sided.</li>
<li>Card stock (around 65–110 lb / 176–300 gsm) makes flashcards last much longer.</li>
<li>The charts are mostly line art, so they print well in black and white too. The kids versions look best in color.</li>
</ul>

<h2 id="faq">Free piano printables FAQ</h2>
{faq_html(faq_h)}

{pin("pin-free-piano-printables.jpg", "Free piano printables: charts, flashcards and keyboards", "Free piano printables from a piano teacher: treble and bass clef charts, note flashcards, an 88-key piano notes chart and blank keyboard templates. pianoers.com")}
'''
PAGES['free-piano-printables'] = (hub, faq_h, {
    'title': 'Free Piano Printables: Note Charts, Flashcards and Keyboards',
    'meta': 'Free piano printables from a piano teacher: treble and bass clef charts, note flashcards, an 88-key notes chart and blank keyboards. No sign-up, Letter and A4.',
    'feature': 'feature-free-piano-printables.jpg', 'feature_alt': 'Free piano printables: charts, flashcards and keyboards'})

if __name__ == '__main__':
    os.makedirs(PASTE, exist_ok=True)
    for slug, (body, faq, meta) in PAGES.items():
        d = os.path.join(PASTE, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'html-card.html'), 'w').write('<!--kg-card-begin: html-->\n' + body.strip() + '\n<!--kg-card-end: html-->\n')
        open(os.path.join(d, 'code-injection-header.html'), 'w').write(schema(faq))
        open(os.path.join(d, 'settings.txt'), 'w').write(
            f"URL slug: {slug}\nTitle: {meta['title']}\nMeta title: {meta['title']}\nMeta description: {meta['meta']}\n"
            f"Feature image: {meta['feature']}\nFeature image alt text: {meta['feature_alt']}\nFacebook and X card image: {meta['feature']}\nAuthor: Katarina\n")
        print(slug, len(body), 'chars; meta desc', len(meta['meta']), '; title', len(meta['title']))
