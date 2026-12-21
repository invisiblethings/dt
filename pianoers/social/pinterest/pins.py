import os, sys, glob
sys.path.insert(0, '/home/user/dt/pianoers/printables/build')
from music import Staff, keyboard, white_range, KID, INK, dia, parse, has_black_after
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
F = 'file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
BRAV = 'file:///home/user/dt/pianoers/printables/build/bravura.woff2'
W, H = 1000, 1500
TEAL, AMBER = '#2e6475', '#f6b31e'
THEMES = {
 'cream': ('#fbf5e6', '#15191c', '#2e6475', '#5a5446', '#ffffff'),
 'sky':   ('#e3f0f3', '#15191c', '#2e6475', '#43555c', '#ffffff'),
 'amber': ('#f6b31e', '#1b1400', '#1b1400', '#3b2c00', '#fffaf0'),
 'dark':  ('#122024', '#ffffff', '#f6b31e', '#b9cacf', '#ffffff'),
}
def css(t):
    bg, ink, acc, mute, card = THEMES[t]
    extra = 'background:radial-gradient(60% 40% at 95% 0%,rgb(246 179 30/.28),transparent 60%),radial-gradient(60% 45% at 0% 8%,rgb(46 100 117/.7),transparent 65%),linear-gradient(180deg,#10181b,#18262b);' if t == 'dark' else f'background:{bg};'
    return f'''@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2")}}
@font-face{{font-family:M;src:url({F}ibm-plex-mono-normal-500.woff2) format("woff2")}}
@font-face{{font-family:Bravura;src:url({BRAV}) format("woff2")}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:S;color:{ink};padding:70px 64px;{extra}}}
.kick{{display:inline-block;padding:9px 20px;border-radius:999px;background:{AMBER if t != 'amber' else '#1b1400'};color:{'#1b1400' if t != 'amber' else '#f6b31e'};font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;letter-spacing:-.035em;line-height:.96;margin-top:22px}} h1 em{{font-style:normal;color:{acc}}}
.sub{{font-family:L;font-size:32px;line-height:1.35;color:{mute};margin-top:16px}}
.card{{background:{card};color:#15191c;border-radius:30px;padding:26px 32px;box-shadow:0 2px 0 rgb(0 0 0/.06),0 24px 50px -24px rgb(0 0 0/.35)}}
.ct{{font-weight:800;font-size:34px}} .cs{{font-family:L;font-size:27px;color:#4a5960;margin-top:4px;line-height:1.35}}
.mn{{font-family:L;font-size:31px;color:#3d4a50;margin-top:6px}} .mn b{{font-family:S;font-weight:800;color:#15191c}}
.num{{flex:none;display:grid;place-items:center;width:62px;height:62px;border-radius:50%;background:{TEAL};color:#fff;font-weight:800;font-size:32px}}
.row{{display:flex;gap:22px;align-items:center}}
.foot{{position:absolute;left:64px;right:64px;bottom:54px;display:flex;justify-content:space-between;align-items:center}}
.brand{{font-weight:800;font-size:27px;letter-spacing:.18em;color:{acc if t != 'amber' else '#1b1400'}}}
.cta{{font-weight:800;font-size:25px;padding:12px 22px;border-radius:999px;background:{TEAL if t != 'dark' else AMBER};color:{'#fff' if t != 'dark' else '#1b1400'}}}
'''
def mn(text): return ' '.join(f'<b>{w[0]}</b>{w[1:]}' for w in text.split(' '))
def staff(clef, notes, w, s, colored=True, labels=True, numbers=False, top_room=1.6, bottom_room=4.4, label_size=1.5):
    yb = s * (top_room + 4)
    st = Staff(clef, 0, yb, w, s)
    x0 = s * 4.8; gap = (w - x0 - s * .6) / len(notes)
    svg = st.lines(sw=s * .09) + st.clef_glyph()
    for i, n in enumerate(notes):
        cx = x0 + gap * (i + .5); col = KID[n[0]] if colored else INK
        svg += st.note(n, cx, col)
        if labels:
            svg += f'<text x="{cx:.0f}" y="{yb + s * 3.5:.0f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{s * label_size:.0f}" fill="{col}">{n[0]}</text>'
        if numbers:
            svg += f'<circle cx="{cx:.0f}" cy="{yb + s * 3.3:.0f}" r="{s * .95:.0f}" fill="{TEAL}"/><text x="{cx:.0f}" y="{yb + s * 3.72:.0f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{s * 1.15:.0f}" fill="#fff">{numbers[i]}</text>'
    h = yb + s * bottom_room
    return f'<svg width="{w}" height="{h:.0f}" style="display:block;overflow:visible">{svg}</svg>'
def foot(cta): return f'<div class="foot"><span class="brand">PIANOERS.COM</span><span class="cta">{cta}</span></div>'
P = {}
# 1 treble cheat sheet
P['pin-treble-clef-notes-cheat-sheet'] = ('cream', f'''<span class="kick">Save this cheat sheet</span>
<h1 style="font-size:100px">Treble Clef<br><em>Notes</em></h1>
<p class="sub">The lines, the spaces and the trick to remember them.</p>
<div class="card" style="margin-top:36px"><div class="ct">The lines</div>{staff('treble', ['E4','G4','B4','D5','F5'], 808, 26, top_room=.9)}<p class="mn">{mn('Every Good Boy Does Fine')}</p></div>
<div class="card" style="margin-top:22px"><div class="ct">The spaces</div>{staff('treble', ['F4','A4','C5','E5'], 808, 26, top_room=.9)}<p class="mn">F-A-C-E spells <b>FACE</b></p></div>
<div class="card" style="margin-top:22px;padding:20px 32px"><div class="ct" style="font-size:30px">Kids' version for the lines</div><p class="mn">{mn('Elephants Got Big Dirty Feet')}</p></div>
{foot('Free chart + flashcards')}''')
# 2 bass cheat sheet
P['pin-bass-clef-notes-cheat-sheet'] = ('sky', f'''<span class="kick">Save this cheat sheet</span>
<h1 style="font-size:100px">Bass Clef<br><em>Notes</em></h1>
<p class="sub">The lines, the spaces and the trick to remember them.</p>
<div class="card" style="margin-top:36px"><div class="ct">The lines</div>{staff('bass', ['G2','B2','D3','F3','A3'], 808, 26, top_room=.9)}<p class="mn">{mn('Good Boys Do Fine Always')}</p></div>
<div class="card" style="margin-top:22px"><div class="ct">The spaces</div>{staff('bass', ['A2','C3','E3','G3'], 808, 26, top_room=.9)}<p class="mn">{mn('All Cows Eat Grass')}</p></div>
<div class="card" style="margin-top:22px;padding:20px 32px"><div class="ct" style="font-size:30px">Kids' version for the lines</div><p class="mn">{mn("Grizzly Bears Don't Fly Airplanes")}</p></div>
{foot('Free chart + flashcards')}''')
# 3 landmark notes on the grand staff
def grand(notes_marks, w=812, s=24):
    tre = Staff('treble', 0, s * 7.5, w, s); bas = Staff('bass', 0, tre.yb + s * 9, w, s)
    svg = tre.lines(sw=s*.09) + bas.lines(sw=s*.09) + tre.clef_glyph() + bas.clef_glyph() + f'<line x1="0" x2="0" y1="{tre.yb-4*s}" y2="{bas.yb}" stroke="#15191c" stroke-width="4"/>'
    x0 = s * 4.6; gap = (w - x0) / len(notes_marks)
    ly = bas.yb + s * 4.6
    for i, (n, name, which) in enumerate(notes_marks):
        st = tre if which == 't' else bas; cx = x0 + gap * (i + .5)
        svg += f'<line x1="{cx:.0f}" x2="{cx:.0f}" y1="{st.y(n) + s*.9:.0f}" y2="{ly - s*1.3:.0f}" stroke="#d3dcdf" stroke-width="2" stroke-dasharray="3 5"/>'
        svg += st.note(n, cx, KID[n[0]])
        for j, part in enumerate(name.split(' ')):
            svg += f'<text x="{cx:.0f}" y="{ly + j*s*1.05:.0f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{s*.95:.0f}" fill="{KID[n[0]]}">{part}</text>'
        svg += f'<text x="{cx:.0f}" y="{ly + s*2.3:.0f}" text-anchor="middle" font-family="M" font-size="{s*.75:.0f}" fill="#56666e">{n}</text>'
    return f'<svg width="{w}" height="{ly + s*2.8:.0f}" style="display:block;overflow:visible">{svg}</svg>'
P['pin-landmark-notes-grand-staff'] = ('dark', f'''<span class="kick">Read music faster</span>
<h1 style="font-size:92px">Stop counting<br>lines. Learn these<br><em>7 landmark notes</em></h1>
<p class="sub">Every other note is a step or a skip away from one of them.</p>
<div class="card" style="margin-top:36px;padding:26px 30px 20px">{grand([('C6','High C','t'),('C5','Treble C','t'),('G4','Treble G','t'),('C4','Middle C','t'),('F3','Bass F','b'),('C3','Bass C','b'),('C2','Low C','b')][::-1])}</div>
<div style="margin-top:28px"><p class="sub" style="margin:0;color:#dfe8ea"><b style="font-family:S">Step</b> = line to space (next letter). <b style="font-family:S">Skip</b> = line to line (two letters).</p></div>
{foot('Free grand staff chart')}''')
# 4 find any note: C and F
notes = white_range('C3', 'B4'); kw = 808 / len(notes)
kb, cen = keyboard(notes, 0, 40, kw, 330, fill=lambda n: '#ffd9d9' if n[0]=='C' else ('#d6f0d9' if n[0]=='F' else None),
                   label=lambda n: n[0], label_color=lambda n: KID['C'] if n[0]=='C' else (KID['F'] if n[0]=='F' else '#8a979c'))
br = ''
for o in (3, 4):
    a = cen[f'C{o}'] + kw*.5 - kw*.3; b = cen[f'D{o}'] + kw*.5 + kw*.3
    br += f'<path d="M{a:.0f} 30 L{a:.0f} 18 L{b:.0f} 18 L{b:.0f} 30" fill="none" stroke="{KID["C"]}" stroke-width="4"/><text x="{(a+b)/2:.0f}" y="10" text-anchor="middle" font-family="S" font-weight="800" font-size="20" fill="{KID["C"]}">2</text>'
    a = cen[f'F{o}'] + kw*.5 - kw*.3; b = cen[f'A{o}'] + kw*.5 + kw*.3
    br += f'<path d="M{a:.0f} 30 L{a:.0f} 18 L{b:.0f} 18 L{b:.0f} 30" fill="none" stroke="{KID["F"]}" stroke-width="4"/><text x="{(a+b)/2:.0f}" y="10" text-anchor="middle" font-family="S" font-weight="800" font-size="20" fill="{KID["F"]}">3</text>'
P['pin-find-any-note-on-piano'] = ('amber', f'''<span class="kick">Beginner piano hack</span>
<h1 style="font-size:96px">How to find<br>any note on<br>the piano</h1>
<div class="card" style="margin-top:40px;padding:34px 32px 26px"><svg width="808" height="372" style="display:block;overflow:visible">{br}{kb}</svg></div>
<div class="card" style="margin-top:24px;padding:22px 30px">
<div class="row"><div class="num" style="background:{KID['C']}">C</div><p class="cs" style="margin:0;font-size:29px"><b style="font-family:S;color:#15191c">C</b> is just left of every group of <b style="font-family:S;color:#15191c">two</b> black keys.</p></div>
<div class="row" style="margin-top:16px"><div class="num" style="background:{KID['F']}">F</div><p class="cs" style="margin:0;font-size:29px"><b style="font-family:S;color:#15191c">F</b> is just left of every group of <b style="font-family:S;color:#15191c">three</b> black keys.</p></div>
<div class="row" style="margin-top:16px"><div class="num">→</div><p class="cs" style="margin:0;font-size:29px">From C, the white keys go <b style="font-family:S;color:#15191c">C D E F G A B</b>, then repeat.</p></div></div>
{foot('Free 88-key chart')}''')
# 5 where is middle C
full = white_range('A0', 'C8'); kwf = 806 / len(full)
kbf, cf = keyboard(full, 0, 0, kwf, 150, fill=lambda n: AMBER if n=='C4' else ('#e3f0f3' if n[0]=='C' else None), stroke='#7c8a90', radius=1.5)
cs = ''.join(f'<text x="{cf[f"C{o}"]:.0f}" y="178" text-anchor="middle" font-family="S" font-weight="800" font-size="{22 if o!=4 else 26}" fill="{"#c07c00" if o==4 else TEAL}">{o}</text>' for o in range(1, 9))
k61 = white_range('C2', 'C7'); kw6 = 806 / len(k61)
kb6, c6 = keyboard(k61, 0, 0, kw6, 150, fill=lambda n: AMBER if n=='C4' else ('#e3f0f3' if n[0]=='C' else None), stroke='#7c8a90', radius=2)
cs6 = ''.join(f'<text x="{c6[f"C{o}"]:.0f}" y="178" text-anchor="middle" font-family="S" font-weight="800" font-size="{22 if o!=4 else 26}" fill="{"#c07c00" if o==4 else TEAL}">{o-1}</text>' for o in range(2, 8))
P['pin-where-is-middle-c'] = ('cream', f'''<span class="kick">Every beginner asks this</span>
<h1 style="font-size:104px">Where is<br><em>Middle C?</em></h1>
<p class="sub">Count the Cs from the left. Every C sits just left of two black keys.</p>
<div class="card" style="margin-top:36px"><div class="ct">88-key piano: the <em style="font-style:normal;color:#c07c00">4th</em> C</div><svg width="806" height="190" style="display:block;margin-top:16px;overflow:visible">{kbf}{cs}</svg></div>
<div class="card" style="margin-top:22px"><div class="ct">61-key keyboard: usually the <em style="font-style:normal;color:#c07c00">3rd</em> C</div><svg width="806" height="190" style="display:block;margin-top:16px;overflow:visible">{kb6}{cs6}</svg></div>
<p class="sub" style="margin-top:26px">Middle C is also called <b style="font-family:S;color:#15191c">C4</b>.</p>
{foot('Free piano notes chart')}''')
# 6 the 12 notes
oc = white_range('C4', 'B4'); kw12 = 816 / 7
kb12, c12 = keyboard(oc, 0, 0, kw12, 600, label=lambda n: n[0], label_color=lambda n: KID[n[0]], radius=8)
blk = ''
for i, n in enumerate(oc):
    if has_black_after(n[0]):
        x = (i + 1) * kw12
        blk += (f'<text x="{x:.0f}" y="190" text-anchor="middle" font-family="S" font-weight="800" font-size="30" fill="#fff">{n[0]}♯</text>'
                f'<text x="{x:.0f}" y="230" text-anchor="middle" font-family="S" font-weight="800" font-size="30" fill="#fff">{oc[i+1][0]}♭</text>')
P['pin-12-notes-on-the-piano'] = ('dark', f'''<span class="kick">Music theory in one picture</span>
<h1 style="font-size:98px">The <em>12 notes</em><br>on the piano</h1>
<p class="sub">7 white keys, 5 black keys. Then the pattern repeats across all 88 keys.</p>
<div class="card" style="margin-top:40px;padding:28px"><svg width="816" height="600" style="display:block">{kb12}{blk}</svg></div>
<p class="sub" style="margin-top:28px">Each black key has two names: the <b style="font-family:S;color:#fff">sharp (♯)</b> of the key on its left and the <b style="font-family:S;color:#fff">flat (♭)</b> of the key on its right.</p>
{foot('Free 88-key chart')}''')
# 7 kids mnemonics
def mcard(col, title, text, clef, notes_):
    return f'<div class="card" style="margin-top:24px;padding:26px 30px;border-left:14px solid {col}"><div class="ct" style="font-size:30px;color:{col}">{title}</div><p class="mn" style="font-size:40px;margin-top:8px">{mn(text) if "-" not in text else text}</p></div>'
P['pin-kids-music-reading-tricks'] = ('cream', f'''<span class="kick">For kids learning piano</span>
<h1 style="font-size:94px">4 silly sentences<br>that teach kids<br><em>to read music</em></h1>
{mcard(KID['E'], 'Treble clef lines: E G B D F', 'Elephants Got Big Dirty Feet', 'treble', [])}
{mcard(KID['F'], 'Treble clef spaces: F A C E', 'F-A-C-E spells <b>FACE</b>!', 'treble', [])}
{mcard(KID['G'], 'Bass clef lines: G B D F A', "Grizzly Bears Don't Fly Airplanes", 'bass', [])}
{mcard(KID['A'], 'Bass clef spaces: A C E G', 'All Cows Eat Grass', 'bass', [])}
<p class="sub" style="margin-top:24px">Then play a game: point to a note, say its name, find it on the piano.</p>
{foot('Free kids printables')}''')
# 8 quiz
P['pin-name-these-notes-quiz'] = ('amber', f'''<span class="kick">Quiz time</span>
<h1 style="font-size:100px;line-height:1.08">Can you name<br>all <span style="background:#1b1400;color:#f6b31e;padding:0 16px 6px;border-radius:16px">6 notes?</span></h1>
<p class="sub">3 in treble clef, 3 in bass clef. No peeking!</p>
<div class="card" style="margin-top:34px;padding:24px 30px 10px"><div class="ct" style="font-size:28px">Treble clef</div>{staff('treble', ['G4','E5','C4'], 812, 30, colored=False, labels=False, numbers=['1','2','3'], top_room=.9)}</div>
<div class="card" style="margin-top:20px;padding:24px 30px 10px"><div class="ct" style="font-size:28px">Bass clef</div>{staff('bass', ['F3','A2','C3'], 812, 30, colored=False, labels=False, numbers=['4','5','6'], top_room=.9)}</div>
<p style="margin-top:22px;font:500 22px M;color:#3b2c00;transform:rotate(180deg);text-align:center">Answers: 1 G · 2 E · 3 Middle C · 4 F · 5 A · 6 C</p>
{foot('Free note charts')}''')
# 9 5-minute routine
steps = [('1 min', 'Landmarks first', 'Say Middle C, Treble G and Bass F out loud, then find them on the piano.'),
         ('2 min', 'Name it fast', 'Flip flashcards and say each note. Put the misses in a separate pile.'),
         ('1 min', 'Play it', 'Flip a card, then find and play the note on the piano.'),
         ('1 min', 'Beat your score', 'Count the cards you can name in one minute. Write it down.')]
st_html = ''.join(f'<div class="card" style="margin-top:20px;padding:22px 28px"><div class="row" style="align-items:flex-start"><div class="num" style="width:96px;height:62px;border-radius:18px;font-size:26px">{t}</div><div><div class="ct" style="font-size:32px">{a}</div><p class="cs">{c}</p></div></div></div>' for t, a, c in steps)
P['pin-5-minute-note-reading-routine'] = ('sky', f'''<span class="kick">Do this every day</span>
<h1 style="font-size:96px">The 5-minute<br><em>note-reading</em><br>routine</h1>
<p class="sub">Five minutes a day beats one long session a week.</p>
{st_html}
{foot('Free flashcards')}''')
# 10 treble vs bass two-letter trick
pairs = list(zip(['E4','G4','B4','D5','F5'], ['G2','B2','D3','F3','A3']))
P['pin-treble-vs-bass-clef-trick'] = ('dark', f'''<span class="kick">The trick nobody tells you</span>
<h1 style="font-size:92px">Read bass clef<br>if you know <em>treble</em></h1>
<p class="sub">Same line or space, two letter names higher in bass clef.</p>
<div class="card" style="margin-top:34px;padding:22px 30px 6px"><div class="ct" style="font-size:28px">Treble clef lines</div>{staff('treble', [a for a,_ in pairs], 812, 26, top_room=.9)}</div>
<div style="text-align:center;font-weight:800;font-size:40px;color:#f6b31e;margin:14px 0">↓ &nbsp;+2 letters&nbsp; ↓</div>
<div class="card" style="padding:22px 30px 6px"><div class="ct" style="font-size:28px">Bass clef lines</div>{staff('bass', [b for _,b in pairs], 812, 26, top_room=.9)}</div>
<p class="sub" style="margin-top:22px">E becomes G, G becomes B, B becomes D. Same for the spaces: F A C E becomes A C E G.</p>
{foot('Free bass clef chart')}''')
exe = glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
only = sys.argv[1:]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=exe)
    for name, (t, body) in P.items():
        if only and name not in only: continue
        path = os.path.join(HERE, '_p.html')
        open(path, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css(t)}</style></head><body>{body}</body></html>')
        pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2); pg.goto('file://' + path); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
        over = pg.evaluate("()=>{const f=document.querySelector('.foot').getBoundingClientRect();return [...document.querySelectorAll('body > *:not(.foot)')].filter(e=>{const r=e.getBoundingClientRect();return r.bottom>f.top-6||r.right>innerWidth-30}).map(e=>e.className||e.tagName)}")
        notes_ = pg.evaluate("()=>[...document.querySelectorAll('[data-note]')].map(e=>e.dataset.note).join(' ')")
        pg.screenshot(path=os.path.join(HERE, '_p.png')); pg.close()
        Image.open(os.path.join(HERE, '_p.png')).convert('RGB').save(os.path.join(HERE, name + '.jpg'), 'JPEG', quality=88, optimize=True, progressive=True)
        print(name, os.path.getsize(os.path.join(HERE, name + '.jpg')) // 1024, 'KB |', notes_, '| OVERLAP' if over else '', over or '')
    b.close()
for f in ['_p.html', '_p.png']:
    if os.path.exists(os.path.join(HERE, f)): os.remove(os.path.join(HERE, f))
