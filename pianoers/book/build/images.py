"""Page previews, tune strips, feature image and pin for the Beginner Piano Book.
Usage: venv-python images.py path/to/free-beginner-piano-book-pianoers.pdf"""
import glob, os, subprocess, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
IMG = os.path.join(ROOT, 'theme/pianoers/assets/book'); PASTE = os.path.join(HERE, '..', 'paste')
F = 'file://' + os.path.abspath(os.path.join(ROOT, 'theme/pianoers/assets/fonts')) + '/'
PAGES = [1, 7, 9, 11, 16, 18, 27, 31, 35, 40, 42, 46, 51]
os.makedirs(IMG, exist_ok=True); T = tempfile.mkdtemp(); pdf = sys.argv[1]
def page(n, w):
    out = f'{T}/{n}-{w}'
    subprocess.run(['pdftoppm', '-f', str(n), '-l', str(n), '-png', '-scale-to-x', str(w), '-scale-to-y', '-1', '-singlefile', pdf, out], check=True)
    return Image.open(out + '.png').convert('RGB')
for n in PAGES:
    page(n, 760).save(f'{IMG}/page-{n:02d}.webp', quality=82, method=6)
page(1, 1000).save(f'{IMG}/cover.webp', quality=84, method=6)
# strips: (page, top, bottom) in 1000-wide units; Ode is padded with its own flat sky so all four match
for name, n, top, bot in [('mary', 27, 100, 390), ('ode', 35, 0, 208), ('jingle', 40, 20, 310), ('minuet', 46, 0, 290)]:
    im = page(n, 1400); s = 1.4; c = im.crop((0, round(top*s), 1400, round(bot*s)))
    o = Image.new('RGB', (1400, 406), im.getpixel((700, 6))); o.paste(c, (0, 406 - c.height)); o.save(f'{IMG}/tune-{name}.webp', quality=84, method=6)
for n in (1, 27, 35, 46, 16): page(n, 900).save(f'{T}/p{n}.png')
CSS = f'''@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2")}}
*{{margin:0;box-sizing:border-box}}body{{overflow:hidden;position:relative;font-family:S;color:#fff8ea}}
.pill{{display:inline-block;padding:8px 18px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:18px}}
h1{{font-weight:800;line-height:.95;letter-spacing:-.035em}}.sub{{font-family:L}}
.pg{{position:absolute;border-radius:5px;box-shadow:0 30px 60px -14px rgb(12 10 34/.75)}}'''
def sun(x, y, r): return f'radial-gradient(circle at {x}px {y}px,#f5b931 0 {r}px,#ee8638 {r+1}px {r*1.45}px,#d04a3c {r*1.45+1}px {r*1.95}px,#96385a {r*1.95+1}px {r*2.5}px,#55305c {r*2.5+1}px {r*3.1}px,#2b2d56 {r*3.1+1}px)'
def pg(n, l, t, w, rot): return f'<img class="pg" src="file://{T}/p{n}.png" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({rot}deg)">'
JOBS = {
 f'{PASTE}/feature-free-beginner-piano-book.jpg': (1200, 675, sun(880, 700, 200), '<div style="position:absolute;left:70px;top:120px;width:530px"><span class="pill">Free PDF</span><h1 style="font-size:88px;margin-top:22px">Beginner<br>Piano Book</h1><p class="sub" style="font-size:29px;line-height:1.4;margin-top:22px">52 pages, 20 pieces.<br>For children and adults.</p></div><div style="position:absolute;left:70px;bottom:52px;font-weight:800;font-size:22px">Pianoers.com</div>' + pg(27, 850, 120, 310, 8) + pg(1, 610, 60, 385, -4)),
 f'{IMG}/pin-free-beginner-piano-book.jpg': (1000, 1500, sun(500, 1330, 330), '<div style="position:absolute;left:64px;right:64px;top:64px;text-align:center"><span class="pill" style="font-size:26px">Free PDF, no sign-up</span><h1 style="font-size:122px;margin-top:26px">Beginner<br>Piano Book</h1><p class="sub" style="font-size:36px;margin-top:24px">52 pages and 20 pieces to play</p></div>' + pg(35, 56, 640, 400, -9) + pg(46, 544, 640, 400, 9) + pg(1, 255, 560, 490, 0) + '<div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;font-weight:800;font-size:34px;color:#1b1400">Pianoers.com</div>'),
}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for path, (w, h, bg, body) in JOBS.items():
        open(f'{T}/x.html', 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{body}')
        g = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2); g.goto(f'file://{T}/x.html'); g.wait_for_timeout(600); g.screenshot(path=f'{T}/x.png'); g.close()
        im = Image.open(f'{T}/x.png').convert('RGB')
        if 'pin-' in path: im = im.resize((w, h), Image.LANCZOS)
        im.save(path, 'JPEG', quality=87, optimize=True, progressive=True)
    b.close()
