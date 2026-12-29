import os, glob, sys
sys.path.insert(0, '/home/user/dt/pianoers/printables/build')
from music import keyboard, white_range
from playwright.sync_api import sync_playwright
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); PV='file:///home/user/dt/pianoers/printables/out/preview/'
F='file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
W,H=1920,1080
notes=white_range('C1','C8'); kw=W/len(notes)*1.0
kb,_=keyboard(notes,0,0,kw,150,stroke='#c9d3d7',radius=3)
lit=''.join(f'<rect x="{(i)*kw+0.7:.1f}" y="0" width="{kw-1.4:.1f}" height="150" rx="3" fill="#f6b31e"/>' for i in range(21,27))
blacks=kb[kb.find('<rect',kb.find('fill="#1a2226"')-120):] if False else ''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2")}}
*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:S;color:#fff;
background:radial-gradient(50% 70% at 88% 0%,rgb(246 179 30/.30),transparent 62%),radial-gradient(50% 75% at 5% 15%,rgb(46 100 117/.65),transparent 66%),linear-gradient(180deg,#10181b,#18262b)}}
.txt{{position:absolute;left:330px;top:250px;width:640px}}
.pill{{display:inline-block;padding:10px 24px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;font-size:96px;line-height:.98;letter-spacing:-.035em;margin-top:30px}} h1 em{{font-style:normal;color:#f6b31e}}
p{{font-family:L;font-size:34px;line-height:1.4;color:#c4d3d8;margin-top:26px}}
.brand{{margin-top:34px;font-weight:800;font-size:28px;letter-spacing:.18em;color:#86c6d6}}
.paper{{position:absolute;background:#fff;border-radius:10px;box-shadow:0 40px 70px -22px rgb(0 0 0/.7)}}.paper img{{display:block;width:100%;border-radius:10px}}
</style></head><body>
<div class="txt"><span class="pill">Free printables</span><h1>Piano made<br><em>easier</em></h1>
<p>Note charts, flashcards and honest piano advice from a piano teacher since 2001.</p><div class="brand">PIANOERS.COM</div></div>
<div class="paper" style="left:1010px;top:200px;width:330px;transform:rotate(-6deg)"><img src="{PV}pianoers-treble-clef-notes-chart-kids-p1.png"></div>
<div class="paper" style="left:1250px;top:170px;width:330px;transform:rotate(3deg);z-index:2"><img src="{PV}pianoers-bass-clef-flashcards-kids-p3.png"></div>
<div class="paper" style="left:1150px;top:470px;width:420px;transform:rotate(-2deg);z-index:3"><img src="{PV}pianoers-piano-notes-chart-88-keys-kids-p1.png"></div>
<svg style="position:absolute;left:0;bottom:0;z-index:4" width="{W}" height="150"><g>{kb}</g></svg>
</body></html>'''
open(os.path.join(HERE,'_c.html'),'w').write(html)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    pg=b.new_page(viewport={'width':W,'height':H}); pg.goto('file://'+os.path.join(HERE,'_c.html')); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(800)
    pg.screenshot(path=os.path.join(HERE,'_c.png')); b.close()
Image.open(os.path.join(HERE,'_c.png')).convert('RGB').save(os.path.join(HERE,'pianoers-pinterest-cover.jpg'),'JPEG',quality=90,optimize=True,progressive=True)
os.remove(os.path.join(HERE,'_c.png')); os.remove(os.path.join(HERE,'_c.html'))
print(os.path.getsize(os.path.join(HERE,'pianoers-pinterest-cover.jpg'))//1024,'KB')
