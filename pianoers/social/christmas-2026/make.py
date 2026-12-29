"""Christmas 2026 images. Usage: venv-python make.py beginner-piano-book.pdf"""
import glob, os, random, subprocess, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); T = tempfile.mkdtemp()
F = 'file://' + os.path.abspath(os.path.join(H, '../../theme/pianoers/assets/fonts')) + '/'
subprocess.run(['pdftoppm', '-r', '300', '-f', '40', '-l', '40', '-png', '-singlefile', sys.argv[1], T+'/p'], check=True)
im = Image.open(T+'/p.png').convert('RGB').crop((150, 0, 2355, 796)); im.save(T+'/s.png')   # clef and six bells
hx = lambda p: '#%02x%02x%02x' % im.getpixel(p)
SKY, LOW = hx((1100, 3)), hx((1100, 790)); R = im.height/im.width
BX = [(3*x-150)/2205 for x in (181.5, 275, 368.5, 555.5, 648.5, 742)]
def keys(w, h):
    k = w/10; s = ''
    for i, n in enumerate('CDEFGABCDE'):
        on = i == 2
        s += f'<rect x="{i*k+1:.1f}" y="-12" width="{k-2:.1f}" height="{h+12}" rx="9" fill="{"#d04a3c" if on else "#fff8ea"}"/>'
        if on: s += f'<text x="{(i+.5)*k:.1f}" y="{h-h*.13:.0f}" text-anchor="middle" font-family="S" font-weight="800" font-size="{min(k*.62, h*.42):.0f}" fill="#fff8ea">E</text>'
    for i in (0, 1, 3, 4, 5, 7, 8): s += f'<rect x="{(i+1)*k-k*.29:.1f}" y="-12" width="{k*.58:.1f}" height="{h*.6+12:.0f}" rx="7" fill="#0c2229"/>'
    return f'<svg width="{w}" height="{h}" style="position:absolute;left:0;bottom:0;display:block;overflow:hidden">{s}</svg>'
def snow(w, h, n, clear, seed=4):
    r = random.Random(seed); out = ''   # clear = (top, bottom) band kept empty around the headline
    for _ in range(n):
        x, y, d = r.uniform(0, w), r.uniform(0, h), r.choice([4, 5, 6, 9])
        if clear[0] < y < clear[1] and .07*w < x < .93*w: continue
        out += f'<i style="left:{x:.0f}px;top:{y:.0f}px;width:{d}px;height:{d}px"></i>'
    return out
CSS = f'''@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2");font-weight:400 600}}
*{{margin:0;box-sizing:border-box}}body{{position:relative;overflow:hidden;background:{LOW};font-family:S;color:#fff8ea;text-align:center}}i{{position:absolute;border-radius:50%;background:#fff;opacity:.85}}
h1{{position:absolute;left:0;right:0;font-weight:800;letter-spacing:-.035em;line-height:.94}}.l{{position:absolute;transform:translateX(-50%);font-weight:800;color:#f5b931}}p{{position:absolute;left:0;right:0;font-family:L;line-height:1.35}}.b{{position:absolute;left:0;right:0;font-weight:800}}'''
def card(w, h, hs, ht, st, ls, ps, kh, bs, title='Merry<br>Christmas'):
    sh = w*R; base = st+sh
    return (f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{st+2}px;background:{SKY}"></div>{snow(w, st, int(w*st/9000), (ht*.3, ht+hs*2.05))}<img src="file://{T}/s.png" style="position:absolute;left:0;top:{st}px;width:{w}px">'
      f'<div class="b" style="top:{ht*.42:.0f}px;font-size:{bs}px">Pianoers.com</div><h1 style="top:{ht}px;font-size:{hs}px">{title}</h1>'
      + ''.join(f'<span class="l" style="left:{x*w:.0f}px;top:{base-ls*1.35:.0f}px;font-size:{ls}px">E</span>' for x in BX)
      + f'<p style="top:{base+ps*.55:.0f}px;font-size:{ps}px">Six bells, one key. Press E and play Jingle Bells.</p>' + keys(w, kh))
JOBS = {'christmas-facebook': (1080, 1350, dict(hs=178, ht=120, st=474, ls=54, ps=42, kh=330, bs=30)),
        'christmas-youtube': (1080, 1080, dict(hs=124, ht=92, st=334, ls=50, ps=40, kh=232, bs=26)),
        'christmas-pinterest': (1000, 1500, dict(hs=172, ht=136, st=520, ls=52, ps=39, kh=450, bs=32))}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    todo = {n: (w, h, card(w, h, **o)) for n, (w, h, o) in JOBS.items()}
    # X is wide: text left, bells right
    w, h, sw = 1600, 900, 1600; st = 190
    todo['christmas-x'] = (w, h, f'<div style="position:absolute;inset:0 0 auto;height:{st+2}px;background:{SKY}"></div>{snow(w, st, 40, (50, 215))}<img src="file://{T}/s.png" style="position:absolute;left:0;top:{st}px;width:{w}px">'
      f'<h1 style="top:62px;font-size:150px">Merry Christmas</h1>' + ''.join(f'<span class="l" style="left:{x*w:.0f}px;top:{st+w*R-92:.0f}px;font-size:66px">E</span>' for x in BX) + keys(w, 128))
    for n, (w, h, body) in todo.items():
        open(T+'/x.html', 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}body{{width:{w}px;height:{h}px}}</style>{body}')
        g = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2); g.goto(f'file://{T}/x.html'); g.wait_for_timeout(400); g.screenshot(path=T+'/o.png'); g.close()
        o = Image.open(T+'/o.png').convert('RGB')
        if n == 'christmas-x': o = o.resize((w, h), Image.LANCZOS)
        o.save(f'{H}/{n}.jpg', quality=90, optimize=True, progressive=True)
    b.close()
