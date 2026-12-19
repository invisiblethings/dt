import os, sys, glob
sys.path.insert(0, '/home/user/dt/pianoers/printables/build')
from music import Staff, keyboard, white_range, KID, INK
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
PV = '/home/user/dt/pianoers/printables/out/preview/'
F = 'file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
BRAV = 'file:///home/user/dt/pianoers/printables/build/bravura.woff2'
W, H = 1080, 1350
CSS = f'''@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2")}}
@font-face{{font-family:M;src:url({F}ibm-plex-mono-normal-500.woff2) format("woff2")}}
@font-face{{font-family:Bravura;src:url({BRAV}) format("woff2")}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:S;padding:80px}}
.dark{{color:#eef3f4;background:radial-gradient(60% 45% at 92% 4%,rgb(246 179 30/.30),transparent 62%),radial-gradient(60% 50% at 0% 12%,rgb(46 100 117/.65),transparent 66%),linear-gradient(180deg,#10181b,#18262b)}}
.light{{color:#15191c;background:#f3f6f7}}
.pill{{display:inline-block;padding:9px 22px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;letter-spacing:-.035em;line-height:.98}} .dark h1{{color:#fff}} h1 em{{font-style:normal;color:#f6b31e}} .light h1 em{{color:#2e6475}}
.sub{{font-family:L;line-height:1.4}} .dark .sub{{color:#b9cacf}} .light .sub{{color:#3d4a50}}
.brand{{position:absolute;left:80px;bottom:70px;font-weight:800;letter-spacing:.18em;font-size:26px}} .dark .brand{{color:#86c6d6}} .light .brand{{color:#2e6475}}
.url{{position:absolute;right:80px;bottom:66px;font:500 24px M}} .dark .url{{color:#c4d3d8}} .light .url{{color:#56666e}}
.paper{{position:absolute;background:#fff;border-radius:10px;box-shadow:0 40px 70px -22px rgb(0 0 0/.65)}} .paper img{{display:block;width:100%;border-radius:10px}}
.card{{background:#fff;border:2px solid #d9e2e5;border-radius:28px;padding:34px 40px}}
.mn{{font-family:L;font-size:32px;margin-top:6px;color:#3d4a50}} .mn b{{font-family:S;font-weight:800;color:#15191c}}
'''
def staff_svg(clef, notes, w, s, kid=True, labels=True, numbers=False, ledger_room=2.5):
    top = s * (1.6 + ledger_room); yb = top + s * 4
    st = Staff(clef, 0, yb, w, s)
    x0 = s * 4.6; gap = (w - x0 - s) / len(notes)
    svg = st.lines(sw=s * .09) + st.clef_glyph()
    for i, n in enumerate(notes):
        cx = x0 + gap * (i + .5)
        svg += st.note(n, cx, KID[n[0]] if kid else INK)
        if labels:
            svg += f'<text x="{cx:.0f}" y="{yb + s * 3.6:.0f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{s * 1.5:.0f}" fill="{KID[n[0]] if kid else INK}">{n[0]}</text>'
        if numbers:
            svg += f'<circle cx="{cx:.0f}" cy="{yb + s * 3.4:.0f}" r="{s * .95:.0f}" fill="#2e6475"/><text x="{cx:.0f}" y="{yb + s * 3.85:.0f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{s * 1.2:.0f}" fill="#fff">{i + 1}</text>'
    h = yb + s * 4.6
    return f'<svg width="{w}" height="{h:.0f}" style="display:block;overflow:visible">{svg}</svg>'
def mn(text): return ' '.join(f'<b>{w[0]}</b>{w[1:]}' for w in text.split(' '))
def kb_strip(w, h, lit=None):
    notes = white_range('C1', 'C8')
    kw = 24; svg, _ = keyboard(notes, 0, 0, kw, 118, stroke='#c9d3d7', radius=3)
    return f'<svg style="position:absolute;left:0;bottom:0" width="{w}" height="{h}" viewBox="{(len(notes)*kw-w*118/h)/2:.0f} 0 {w*118/h:.0f} 118" preserveAspectRatio="xMidYMax slice">{svg}</svg>'
def p(img): return 'file://' + PV + img + '.png'
POSTS = {}
POSTS['free-piano-printables'] = ('dark', f'''<span class="pill">New · free</span>
<h1 style="font-size:120px;margin-top:40px">Free piano<br><em>printables</em></h1>
<p class="sub" style="font-size:38px;margin-top:26px">Note charts, flashcards and keyboards.<br>Adult and kids versions. No sign-up.</p>
<div class="paper" style="left:70px;top:610px;width:430px;transform:rotate(-6deg)"><img src="{p('pianoers-treble-clef-notes-chart-kids-p1')}"></div>
<div class="paper" style="left:340px;top:640px;width:430px;transform:rotate(1deg);z-index:2"><img src="{p('pianoers-bass-clef-flashcards-kids-p3')}"></div>
<div class="paper" style="left:600px;top:600px;width:430px;transform:rotate(6deg)"><img src="{p('pianoers-bass-clef-notes-chart-p1')}"></div>
<div class="brand" style="z-index:3">PIANOERS.COM</div>''')
for clef, title, lines, spaces, mn_a, mn_k, sp_mn, slug in [
    ('treble', 'Treble clef', ['E4', 'G4', 'B4', 'D5', 'F5'], ['F4', 'A4', 'C5', 'E5'], 'Every Good Boy Does Fine', 'Elephants Got Big Dirty Feet', 'F-A-C-E spells <b>FACE</b>', 'treble-clef-notes'),
    ('bass', 'Bass clef', ['G2', 'B2', 'D3', 'F3', 'A3'], ['A2', 'C3', 'E3', 'G3'], 'Good Boys Do Fine Always', "Grizzly Bears Don't Fly Airplanes", mn('All Cows Eat Grass'), 'bass-clef-notes')]:
    POSTS[f'{clef}-clef-notes-cheat-sheet'] = ('light', f'''<span class="pill">Cheat sheet</span>
<h1 style="font-size:84px;margin-top:26px">{title} notes<br>in <em>30 seconds</em></h1>
<div class="card" style="margin-top:30px;padding:26px 40px"><div style="font-weight:800;font-size:34px">The lines</div>{staff_svg(clef, lines, 760, 23, ledger_room=0.2)}
<p class="mn">{mn(mn_a)}<br><span style="font-size:28px;color:#56666e">Kids' version: {mn_k}</span></p></div>
<div class="card" style="margin-top:20px;padding:26px 40px"><div style="font-weight:800;font-size:34px">The spaces</div>{staff_svg(clef, spaces, 760, 23, ledger_room=0.2)}<p class="mn">{sp_mn}</p></div>
<div class="brand">PIANOERS.COM</div>''')
POSTS['treble-clef-notes-quiz'] = ('light', f'''<span class="pill">Quick quiz</span>
<h1 style="font-size:104px;margin-top:34px">Can you name<br>these <em>3 notes?</em></h1>
<p class="sub" style="font-size:38px;margin-top:22px">Treble clef. Answer in the comments, no peeking!</p>
<div class="card" style="margin-top:44px;padding:36px 50px 34px">{staff_svg('treble', ['D5', 'A4', 'C4'], 820, 40, kid=False, labels=False, numbers=True, ledger_room=0.6)}</div>
<p class="sub" style="font-size:30px;margin-top:34px">Hint: the curl of the treble clef wraps around G.</p>
<div class="brand">PIANOERS.COM</div>''')
POSTS['piano-note-flashcards-printable'] = ('dark', f'''<span class="pill">Free printable</span>
<h1 style="font-size:104px;margin-top:34px">Note-reading<br><em>flashcards</em></h1>
<p class="sub" style="font-size:36px;margin-top:24px">Print, cut, play. The answer and the<br>piano key are on the back.</p>
<div class="paper" style="left:80px;top:640px;width:460px;transform:rotate(-5deg)"><img src="{p('pianoers-treble-clef-flashcards-kids-p2')}"></div>
<div class="paper" style="left:520px;top:660px;width:470px;transform:rotate(5deg)"><img src="{p('pianoers-treble-clef-flashcards-kids-p3')}"></div>
<div class="brand">PIANOERS.COM</div>''')
mc_notes = white_range('C3', 'B5'); kw = 836 / len(mc_notes)
mc_svg, cen = keyboard(mc_notes, 0, 0, kw, 260, fill=lambda n: '#f6b31e' if n == 'C4' else None, label=lambda n: 'C' if n[0] == 'C' else None, label_color=lambda n: '#1b1400' if n == 'C4' else '#56666e')
mc_svg += f'<text x="{cen["C4"]:.0f}" y="300" text-anchor="middle" font-family="S" font-weight="800" font-size="30" fill="#2e6475">Middle C</text>'
POSTS['where-is-middle-c-on-piano'] = ('light', f'''<span class="pill">Beginner tip</span>
<h1 style="font-size:100px;margin-top:34px">Where is<br><em>Middle C?</em></h1>
<p class="sub" style="font-size:36px;margin-top:22px">Every C sits just left of a group of<br><b style="font-family:S">two black keys</b>.</p>
<div class="card" style="margin-top:50px;padding:40px"><svg width="836" height="312">{mc_svg}</svg></div>
<p class="sub" style="font-size:34px;margin-top:34px">On a full <b style="font-family:S">88-key</b> piano, Middle C is the <b style="font-family:S">4th C</b> from the left. On most <b style="font-family:S">61-key</b> keyboards, it's the <b style="font-family:S">3rd</b>.</p>
<div class="brand">PIANOERS.COM</div>''')
POSTS['free-piano-printables-for-teachers'] = ('dark', f'''<span class="pill">For piano teachers</span>
<h1 style="font-size:104px;margin-top:34px">Free printables<br>for your <em>studio</em></h1>
<p class="sub" style="font-size:36px;margin-top:24px">Print as many copies as your students need.</p>
<div class="paper" style="left:60px;top:600px;width:620px;transform:rotate(-4deg)"><img src="{p('pianoers-grand-staff-keyboard-chart-p1')}"></div>
<div class="paper" style="left:420px;top:800px;width:590px;transform:rotate(4deg)"><img src="{p('pianoers-blank-piano-keyboard-templates-p2')}"></div>
<div class="brand">PIANOERS.COM</div>''')
exe = glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=exe)
    for name, (theme, body) in POSTS.items():
        path = os.path.join(HERE, '_t.html')
        open(path, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{theme}">{body}</body></html>')
        pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2); pg.goto('file://' + path); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
        over = pg.evaluate("()=>[...document.querySelectorAll('h1,p,.card,.pill')].filter(e=>e.getBoundingClientRect().bottom>innerHeight-110||e.getBoundingClientRect().right>innerWidth-40).map(e=>e.className||e.tagName)")
        notes = pg.evaluate("()=>[...document.querySelectorAll('[data-note]')].map(e=>e.dataset.note)")
        pg.screenshot(path=os.path.join(HERE, name + '.png')); pg.close()
        Image.open(os.path.join(HERE, name + '.png')).convert('RGB').save(os.path.join(HERE, name + '.jpg'), 'JPEG', quality=88, optimize=True, progressive=True)
        os.remove(os.path.join(HERE, name + '.png'))
        print(name, os.path.getsize(os.path.join(HERE, name + '.jpg')) // 1024, 'KB', 'notes:', notes, 'OVER' if over else '', over)
    b.close()
os.remove(os.path.join(HERE, '_t.html'))
