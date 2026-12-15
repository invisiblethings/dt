"""Builds every printable as Letter + A4 PDFs and PNG previews. Run with the venv python."""
import os, sys, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from music import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
FONTS = 'file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
BRAV = 'file://' + os.path.join(HERE, 'bravura.woff2')
SITE = 'pianoers.com'

CSS = f'''
@font-face{{font-family:S;src:url({FONTS}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({FONTS}lora-normal-400-600.woff2) format("woff2");font-weight:400 600}}
@font-face{{font-family:L;src:url({FONTS}lora-italic-400-600.woff2) format("woff2");font-style:italic;font-weight:400 600}}
@font-face{{font-family:M;src:url({FONTS}ibm-plex-mono-normal-500.woff2) format("woff2");font-weight:500}}
@font-face{{font-family:Bravura;src:url({BRAV}) format("woff2")}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#fff;color:{INK};font-family:S;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.sheet{{width:var(--pw);height:var(--ph);display:flex;align-items:center;justify-content:center;overflow:hidden;page-break-after:always;break-after:page}}
.sheet:last-child{{page-break-after:auto;break-after:auto}}
.c{{position:relative;width:var(--cw);height:var(--ch);display:flex;flex-direction:column}}
.eyebrow{{font:500 11px M;letter-spacing:.12em;text-transform:uppercase;color:{TEAL}}}
h1{{font-weight:800;font-size:40px;line-height:1.02;letter-spacing:-.025em;margin-top:6px}}
.kid h1{{font-size:46px}}
.dek{{font-family:L;font-size:15px;line-height:1.45;color:#3d4a50;margin-top:8px;max-width:600px}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:16px;padding-top:10px;border-top:1.5px solid #d9e2e5;font-size:10.5px;color:#56666e}}
.foot b{{color:{TEAL};letter-spacing:.14em;font-size:11px}}
.box{{border:1.5px solid #d9e2e5;border-radius:14px;padding:14px 16px}}
.h{{font-weight:800;font-size:17px}}
.kid .h{{font-size:19px}}
.mn{{font-family:L;font-size:15px;margin-top:4px;color:#3d4a50}}
.mn b{{font-family:S;font-weight:800;color:{INK}}}
.tip{{font-family:L;font-size:13.5px;line-height:1.45;color:#3d4a50}}
.tip b{{font-family:S;color:{INK}}}
svg{{display:block;overflow:visible}}
'''
SIZES = {
    'letter': {'p': ('8.5in', '11in'), 'l': ('11in', '8.5in')},
    'a4': {'p': ('210mm', '297mm'), 'l': ('297mm', '210mm')},
}
CONTENT = {'p': (720, 960), 'l': (960, 720)}


def doc(pages, orient, size):
    pw, ph = SIZES[size][orient]
    cw, ch = CONTENT[orient]
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}'
            f':root{{--pw:{pw};--ph:{ph};--cw:{cw}px;--ch:{ch}px}}@page{{size:{pw} {ph};margin:0}}</style></head><body>'
            + ''.join(f'<div class="sheet"><div class="c {cls}">{body}</div></div>' for cls, body in pages) + '</body></html>')


def foot(slug, extra=''):
    return (f'<div class="foot"><span>{extra}Free printable from <b style="letter-spacing:0;font-size:10.5px">{SITE}/{slug}/</b><br>'
            f'Free for personal, classroom and studio use. Please share the link, not the file.</span><b>PIANOERS.COM</b></div>')


def head(title, dek, eyebrow='Free printable'):
    return f'<div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p class="dek">{dek}</p>'


def kc(n, kid):
    return KID[n[0]] if kid else INK


# ---------------------------------------------------------------- clef charts
CLEFDATA = {
    'treble': {'range': ('C4', 'C6'), 'lines': ['E4', 'G4', 'B4', 'D5', 'F5'], 'spaces': ['F4', 'A4', 'C5', 'E5'],
               'lines_mn': ('Every Good Boy Does Fine', 'Elephants Got Big Dirty Feet'), 'spaces_mn': 'F-A-C-E spells FACE',
               'landmarks': ['C4', 'G4', 'C5', 'C6'], 'slug': 'treble-clef-notes', 'title': 'Treble Clef Notes',
               'hand': 'right hand', 'clefname': 'treble clef (G clef)'},
    'bass': {'range': ('C2', 'C4'), 'lines': ['G2', 'B2', 'D3', 'F3', 'A3'], 'spaces': ['A2', 'C3', 'E3', 'G3'],
             'lines_mn': ('Good Boys Do Fine Always', "Grizzly Bears Don't Fly Airplanes"), 'spaces_mn': 'All Cows Eat Grass',
             'landmarks': ['C2', 'C3', 'F3', 'C4'], 'slug': 'bass-clef-notes', 'title': 'Bass Clef Notes',
             'hand': 'left hand', 'clefname': 'bass clef (F clef)'},
}


def mnemonic(text):
    words = text.split(' ')
    if '-' in words[0]:
        return f'<span>{text}</span>'
    return ' '.join(f'<b>{w[0]}</b>{w[1:]}' for w in words)


def small_staff(clef, notes, w, kid, s=13, labels=True):
    st = Staff(clef, 0, s * 7 if labels else s * 7.6, w, s)
    x0 = s * 4.2
    gap = (w - x0 - s * 1.5) / len(notes)
    svg = st.lines() + st.clef_glyph()
    for i, n in enumerate(notes):
        cx = x0 + gap * (i + 0.5)
        svg += st.note(n, cx, kc(n, kid))
        if labels:
            svg += f'<text x="{cx:.1f}" y="{s * 10.2:.1f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{s * 1.35:.1f}" fill="{kc(n, kid)}">{n[0]}</text>'
    hh = s * 11 if labels else s * 10.6
    return f'<svg width="{w}" height="{hh}" viewBox="0 0 {w} {hh}">{svg}</svg>'


def clef_chart(clef, kid):
    d = CLEFDATA[clef]
    lo, hi = d['range']
    notes = white_range(lo, hi)
    mn_lines = d['lines_mn'][1 if kid else 0]
    title = d['title'] + (' for Kids' if kid else '')
    dek = (f'The notes on the {d["clefname"]}, two easy ways to remember them, and where each one is on the piano.' if not kid else
           f'Learn the {clef} clef notes, then find each one on the piano. Say the note, then play it!')
    # range staff + keyboard aligned
    W = 720
    s = 15
    clef_area = s * 4.4
    kw = (W - clef_area) / len(notes)
    st = Staff(clef, 0, s * 8, W, s)
    big = st.lines() + st.clef_glyph()
    KY = s * 11.2
    kb, centers = keyboard(notes, clef_area, KY, kw, 104,
                           label=lambda n: n[0], label_color=lambda n: kc(n, kid) if kid else INK,
                           fill=lambda n: ('#fff3d1' if n in d['landmarks'] else None))
    for n in notes:
        cx = centers[n]
        big += f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{st.y(n) + s * 0.9:.1f}" y2="{KY:.1f}" stroke="#c9d3d7" stroke-width="1" stroke-dasharray="2 3"/>'
        big += st.note(n, cx, kc(n, kid))
    for n in d['landmarks']:
        anchor, lx = ('end', centers[n] + kw / 2) if n == notes[-1] else ('start', centers[n] - kw / 2) if n == notes[0] else ('middle', centers[n])
        big += f'<text x="{lx:.1f}" y="{KY + 104 + 15:.1f}" text-anchor="{anchor}" font-family="S" font-weight="700" font-size="11" fill="{TEAL}">{LANDMARK[n]}</text>'
    bigsvg = f'<svg width="{W}" height="{KY + 122:.0f}">{big}{kb}</svg>'
    # landmark mini cards
    lm = ''
    for n in d['landmarks']:
        lm += (f'<div class="box" style="flex:1;padding:8px 10px 6px;text-align:center">{small_staff(clef, [n], 150, kid, s=10, labels=False)}'
               f'<div class="h" style="font-size:14px;margin-top:-2px">{LANDMARK[n]}</div><div style="font:500 11px M;color:#56666e">{n}</div></div>')
    howto = ('<b>How to use it:</b> learn the landmark notes first. Every other note is a step (line to space) or a skip (line to line) away from one of them. '
             'Read up and down from the nearest landmark instead of counting from the bottom line.') if not kid else \
            '<b>Play this game:</b> point to a note on the staff, say its name out loud, then find it on the piano and play it. Start with Middle C!'
    body = (head(title, dek) +
            f'<div style="display:flex;gap:16px;margin-top:14px">'
            f'<div class="box" style="flex:1"><div class="h">The lines</div>{small_staff(clef, d["lines"], 316, kid)}<div class="mn">{mnemonic(mn_lines)}</div></div>'
            f'<div class="box" style="flex:1"><div class="h">The spaces</div>{small_staff(clef, d["spaces"], 316, kid)}<div class="mn">{mnemonic(d["spaces_mn"])}</div></div></div>'
            f'<div class="h" style="margin-top:20px">Every note from {lo} to {hi}, and where it is on the piano</div>'
            f'<div style="margin-top:6px">{bigsvg}</div>'
            f'<div class="h" style="margin-top:10px">Landmark notes</div>'
            f'<div style="display:flex;gap:10px;margin-top:8px">{lm}</div>'
            f'<p class="tip" style="margin-top:10px">{howto}</p>' +
            foot(d['slug']))
    return [('kid' if kid else '', body)]


# ---------------------------------------------------------------- flashcards
def card_front(clef, n, kid, w=240, h=192):
    s = 13
    st = Staff(clef, 22, h / 2 + s * 2, w - 44, s)
    svg = st.lines() + st.clef_glyph() + st.note(n, w * 0.62, INK)   # never color-coded: the color would give the answer away
    return svg


def card_back(clef, n, kid, w=240, h=192):
    lo, hi = CLEFDATA[clef]['range']
    notes = white_range(lo, hi)
    col = kc(n, kid) if kid else INK
    svg = f'<text x="{w / 2}" y="{h * 0.5}" text-anchor="middle" font-family="S" font-weight="800" font-size="76" fill="{col}">{n[0]}</text>'
    sub = n + (f' · {LANDMARK[n]}' if n in LANDMARK else '')
    svg += f'<text x="{w / 2}" y="{h * 0.5 + 24}" text-anchor="middle" font-family="M" font-size="12.5" fill="#56666e">{sub}</text>'
    kw = (w - 40) / len(notes)
    kb, centers = keyboard(notes, 20, h - 52, kw, 34, fill=lambda m: (KID[m[0]] if kid else AMBER) if m == n else None, radius=1.5)
    svg += kb
    if 'C4' in centers and n != 'C4':
        svg += f'<circle cx="{centers["C4"]:.1f}" cy="{h - 23:.1f}" r="2.2" fill="{TEAL}"/>'
    return svg


def card_sheet(svgs, w=240, h=192):
    out = ''
    for i, s in enumerate(svgs):
        x, y = (i % 3) * w, (i // 3) * h
        out += f'<g transform="translate({x},{y})">{s}</g>'
    grid = ''.join(f'<line x1="{i * w}" x2="{i * w}" y1="0" y2="{5 * h}" stroke="#b9c6cb" stroke-width="1" stroke-dasharray="5 4"/>' for i in range(4))
    grid += ''.join(f'<line x1="0" x2="{3 * w}" y1="{j * h}" y2="{j * h}" stroke="#b9c6cb" stroke-width="1" stroke-dasharray="5 4"/>' for j in range(6))
    return f'<svg width="{3 * w}" height="{5 * h}">{grid}{out}</svg>'


def flashcards(clef, kid):
    d = CLEFDATA[clef]
    lo, hi = d['range']
    notes = white_range(lo, hi)
    assert len(notes) == 15
    fronts = [card_front(clef, n, kid) for n in notes]
    backs = [card_back(clef, n, kid) for n in notes]
    mirrored = []          # long-edge duplex: each row's columns are reversed
    for r in range(5):
        mirrored += backs[r * 3:(r + 1) * 3][::-1]
    title = f'{d["title"][:-6]} Note Flashcards' + (' for Kids' if kid else '')
    games = (['<b>Name it fast:</b> shuffle, flip a card, say the note name. Put the ones you miss in a separate pile and repeat them tomorrow.',
              '<b>Play it:</b> flip a card, find the note on the piano and play it. The back shows exactly which key.',
              '<b>Landmarks first:</b> start with only the landmark cards (' + ', '.join(LANDMARK[n] for n in d['landmarks']) + '), then add the notes next to them.']
             if not kid else
             ['<b>Snap:</b> flip a card and say the note name before your partner does.',
              '<b>Treasure hunt:</b> flip a card, then find that note on the piano and play it.',
              '<b>Beat your score:</b> how many cards can you name in one minute? Try to beat it tomorrow.'])
    intro = (head(title, f'15 cards with every {clef} clef note from {lo} to {hi}. The front shows the note on the staff; the back shows its name and where it is on the piano.') +
             '<div style="display:flex;gap:16px;margin-top:22px">'
             f'<div class="box" style="flex:1"><div class="h">How to print</div><p class="tip" style="margin-top:6px">Print <b>pages 2 and 3 double-sided</b>, flipping on the <b>long edge</b>. Each answer lands on the back of its card. Card stock works best. Then cut along the dashed lines.</p>'
             '<p class="tip" style="margin-top:6px">Single-sided printer? Print page 2, put the printed sheet back in the paper tray (check which way your printer feeds it) and print page 3 on the other side.</p></div>'
             f'<div class="box" style="flex:1"><div class="h">How to practice</div>' + ''.join(f'<p class="tip" style="margin-top:6px">{g}</p>' for g in games) + '</div></div>'
             '<div class="h" style="margin-top:22px">What the cards look like</div>'
             f'<div style="display:flex;gap:18px;margin-top:10px">'
             f'<svg width="240" height="192" style="border:1.5px dashed #b9c6cb;border-radius:8px">{card_front(clef, d["landmarks"][1], kid)}</svg>'
             f'<svg width="240" height="192" style="border:1.5px dashed #b9c6cb;border-radius:8px">{card_back(clef, d["landmarks"][1], kid)}</svg></div>'
             '<p class="tip" style="margin-top:8px">Front (left) and back (right). The small teal dot on the keyboard marks Middle C.</p>'
             + ('<div class="h" style="margin-top:24px">' + ('My 7-day note challenge' if kid else 'Track your progress') + '</div>'
                '<p class="tip" style="margin-top:4px">' + ('How many cards can you name in one minute? Write your score each day.' if kid else 'Once a day, time yourself through all 15 cards. Write down how many you named correctly in one minute.') + '</p>'
                '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px;margin-top:10px">' + ''.join(f'<div class="box" style="padding:8px;text-align:center"><div style="font:500 11px M;color:#56666e">DAY {i}</div><div style="height:38px"></div><div style="font-size:13px;color:#56666e;border-top:1.5px solid #d9e2e5;padding-top:4px">/ 15</div></div>' for i in range(1, 8)) + '</div>')
             + foot(d['slug']))
    return [('kid' if kid else '', intro), ('', card_sheet(fronts)), ('', card_sheet(mirrored))]


# ---------------------------------------------------------------- grand staff + keyboard
def grand_staff_chart(kid):
    notes = white_range('C2', 'C6')
    W = 960
    s = 13
    left = s * 4.6
    kw = (W - left) / len(notes)
    tre = Staff('treble', 0, 4 * s + s * 4 + s * 3, W, s)          # room above for ledger notes
    bas = Staff('bass', 0, tre.yb + s * 10, W, s)
    kb_y = bas.yb + s * 5.2
    svg = tre.lines() + bas.lines() + tre.clef_glyph() + bas.clef_glyph()
    svg += f'<line x1="0" x2="0" y1="{tre.yb - 4 * s:.1f}" y2="{bas.yb:.1f}" stroke="{INK}" stroke-width="2.5"/>'
    kb, centers = keyboard(notes, left, kb_y, kw, 128, label=lambda n: n[0],
                           label_color=lambda n: kc(n, kid), fill=lambda n: '#fff3d1' if n == 'C4' else None)
    for n in notes:
        st = tre if dia(*parse(n)) >= dia('C', 4) else bas
        cx = centers[n]
        svg += f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{st.y(n) + s * 0.9:.1f}" y2="{kb_y:.1f}" stroke="#d3dcdf" stroke-width="1" stroke-dasharray="2 3"/>'
        svg += st.note(n, cx, kc(n, kid))
        svg += f'<text x="{cx:.1f}" y="{kb_y + 128 + 15:.1f}" text-anchor="middle" font-family="M" font-size="9.5" fill="#56666e">{n}</text>'
    mc = centers['C4']
    svg += f'<text x="{mc:.1f}" y="{kb_y + 128 + 31:.1f}" text-anchor="middle" font-family="S" font-weight="800" font-size="12" fill="{TEAL}">Middle C</text>'
    full = f'<svg width="{W}" height="{kb_y + 128 + 40:.0f}">{svg}{kb}</svg>'
    title = 'Grand Staff and Piano Keyboard' + (' for Kids' if kid else '')
    dek = ('Every note from C2 to C6 on the grand staff, lined up above the key you play. Treble clef on top (usually the right hand), bass clef below (usually the left hand).'
           if not kid else 'Each note on the staff sits right above its key on the piano. Treble clef is on top, bass clef is below, and Middle C is in the middle!')
    body = head(title, dek) + f'<div style="margin-top:14px">{full}</div>' + foot('piano-notes-chart')
    return [('kid' if kid else '', body)]


# ---------------------------------------------------------------- 88-key chart
def full_chart(kid):
    rows = full_keyboard_rows()
    assert sum(len(r) for r in rows) == 52
    kw = 960 / 21
    parts = ''
    heads = ['The lowest keys: A0 to B2', 'The middle: C3 to B5 (Middle C is C4)', 'The highest keys: C6 to C8']
    for r, notes in enumerate(rows):
        kb, centers = keyboard(notes, 0, 0, kw, 122, black_label=not kid,
                               label=(lambda n: n) if not kid else (lambda n: n[0]),
                               label_color=lambda n: kc(n, kid), fill=lambda n: '#fff3d1' if n == 'C4' else None)
        extra = ''
        if 'C4' in centers:
            extra = f'<text x="{centers["C4"]:.1f}" y="138" text-anchor="middle" font-family="S" font-weight="800" font-size="12" fill="{TEAL}">Middle C</text>'
        parts += f'<div class="h" style="margin-top:{8 if r else 12}px;font-size:15px">{heads[r]}</div><svg width="{len(notes) * kw:.0f}" height="{142 if r == 1 else 126}" style="margin-top:5px">{kb}{extra}</svg>'
    title = 'All 88 Piano Keys for Kids' if kid else 'Piano Notes Chart: All 88 Keys'
    dek = ('A full piano has 88 keys: 52 white and 36 black. The white keys repeat A B C D E F G; the number is the octave. Each black key has two names: a sharp (♯) of the key on its left and a flat (♭) of the key on its right.'
           if not kid else 'A piano has 88 keys. The white keys use just seven letters, A B C D E F G, over and over. Every C sits just left of a group of two black keys.')
    body = head(title, dek) + parts + foot('piano-notes-chart')
    return [('kid' if kid else '', body)]


# ---------------------------------------------------------------- blank templates
def templates():
    pages = []
    one = white_range('C4', 'C5')
    two = white_range('C3', 'C5')
    kw1 = 860 / len(one)
    def blank_row(notes, kw, kh):
        kb, _ = keyboard(notes, 0, 0, kw, kh)
        boxes = ''.join(f'<rect x="{i * kw + kw * 0.15:.1f}" y="{kh + 10}" width="{kw * 0.7:.1f}" height="{kw * 0.5:.1f}" rx="4" fill="none" stroke="#b9c6cb" stroke-dasharray="3 3"/>' for i in range(len(notes)))
        return f'<svg width="{len(notes) * kw:.0f}" height="{kh + 16 + kw * 0.5:.0f}">{kb}{boxes}</svg>'
    pages.append(('', head('Blank Piano Keyboard: 1 Octave', 'Write the note names in the boxes, color the keys, or use it to plan fingering. One octave plus the next C, large enough for young students.', 'Free printable · blank template')
                  + f'<div style="margin-top:20px;display:grid;gap:26px;justify-items:center">{blank_row(one, kw1, 190)}{blank_row(one, kw1, 190)}</div>' + foot('piano-notes-chart')))
    kw2 = 940 / len(two)
    pages.append(('', head('Blank Piano Keyboard: 2 Octaves', 'Two octaves plus the next C. Good for chords, scales and note-finding quizzes.', 'Free printable · blank template')
                  + f'<div style="margin-top:16px;display:grid;gap:16px;justify-items:center">{blank_row(two, kw2, 120)}{blank_row(two, kw2, 120)}{blank_row(two, kw2, 120)}</div>' + foot('piano-notes-chart')))
    rows = full_keyboard_rows()
    kw3 = 960 / 21
    p3 = ''.join(f'<svg width="{len(r) * kw3:.0f}" height="160" style="margin-top:14px">{keyboard(r, 0, 0, kw3, 150)[0]}</svg>' for r in rows)
    pages.append(('', head('Blank Piano Keyboard: All 88 Keys', 'The full keyboard in three rows, from A0 at the bottom to C8 at the top. Label it, color it or quiz yourself.', 'Free printable · blank template') + p3 + foot('piano-notes-chart')))
    return pages


DOCS = [
    ('pianoers-treble-clef-notes-chart', 'p', lambda: clef_chart('treble', False)),
    ('pianoers-treble-clef-notes-chart-kids', 'p', lambda: clef_chart('treble', True)),
    ('pianoers-bass-clef-notes-chart', 'p', lambda: clef_chart('bass', False)),
    ('pianoers-bass-clef-notes-chart-kids', 'p', lambda: clef_chart('bass', True)),
    ('pianoers-treble-clef-flashcards', 'p', lambda: flashcards('treble', False)),
    ('pianoers-treble-clef-flashcards-kids', 'p', lambda: flashcards('treble', True)),
    ('pianoers-bass-clef-flashcards', 'p', lambda: flashcards('bass', False)),
    ('pianoers-bass-clef-flashcards-kids', 'p', lambda: flashcards('bass', True)),
    ('pianoers-grand-staff-keyboard-chart', 'l', lambda: grand_staff_chart(False)),
    ('pianoers-grand-staff-keyboard-chart-kids', 'l', lambda: grand_staff_chart(True)),
    ('pianoers-piano-notes-chart-88-keys', 'l', lambda: full_chart(False)),
    ('pianoers-piano-notes-chart-88-keys-kids', 'l', lambda: full_chart(True)),
    ('pianoers-blank-piano-keyboard-templates', 'l', templates),
]

if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    only = sys.argv[1:] or None
    os.makedirs(os.path.join(OUT, 'pdf'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'preview'), exist_ok=True)
    exe = glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe)
        for name, orient, fn in DOCS:
            if only and not any(o in name for o in only):
                continue
            pages = fn()
            for size in ('letter', 'a4'):
                pretty = name.replace('pianoers-', '').replace('-kids', '').replace('-', ' ').title().replace('88 Keys', '(88 Keys)') + (' (Kids)' if '-kids' in name else '')
                html = doc(pages, orient, size).replace('<head>', f'<head><title>{pretty} · Pianoers.com</title>', 1)
                path = os.path.join(OUT, f'_tmp.html')
                open(path, 'w').write(html)
                pg = b.new_page()
                pg.goto('file://' + path)
                pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(400)
                # overflow check: content taller/wider than its box
                over = pg.evaluate('''()=>[...document.querySelectorAll('.c')].map((c,i)=>{const r=c.getBoundingClientRect();
                    const bad=[...c.querySelectorAll('*')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&(q.bottom>r.bottom+1||q.right>r.right+1||q.left<r.left-1)}).length;
                    return bad})''')
                fonts = pg.evaluate("()=>[...document.fonts].filter(f=>f.status!=='loaded').map(f=>f.family)")
                pdf = os.path.join(OUT, 'pdf', f'{name}-{size}.pdf')
                pg.pdf(path=pdf, prefer_css_page_size=True, print_background=True)
                report[f'{name}-{size}'] = {'pages': len(pages), 'overflow': over, 'fonts_not_loaded': fonts, 'kb': os.path.getsize(pdf) // 1024}
                if size == 'letter':
                    w, h = (816, 1056) if orient == 'p' else (1056, 816)
                    for i in range(len(pages)):
                        sp = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
                        sp.goto('file://' + path)
                        sp.evaluate('document.fonts.ready'); sp.wait_for_timeout(300)
                        sp.evaluate(f"window.scrollTo(0, document.querySelectorAll('.sheet')[{i}].offsetTop)")
                        sp.screenshot(path=os.path.join(OUT, 'preview', f'{name}-p{i + 1}.png'))
                        sp.close()
                pg.close()
        b.close()
    os.remove(os.path.join(OUT, '_tmp.html'))
    for k, v in report.items():
        print(k, v)
