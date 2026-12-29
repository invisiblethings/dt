"""Web previews (WebP) and Pinterest pins (1000x1500) from the rendered printables."""
import os, glob
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','out')
PV=os.path.join(OUT,'preview'); WEB=os.path.join(OUT,'web'); os.makedirs(WEB,exist_ok=True)
F='file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
# 1) web previews: page 1 of each printable, 1200px wide, with a thin border
for f in sorted(glob.glob(os.path.join(PV,'*-p1.png')))+sorted(glob.glob(os.path.join(PV,'*flashcards-p2.png')))+sorted(glob.glob(os.path.join(PV,'*flashcards-p3.png'))):
    im=Image.open(f).convert('RGB'); w=1200; im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    name=os.path.basename(f).replace('.png','')
    im.save(os.path.join(WEB,name+'.webp'),'WEBP',quality=86)
PINS={
 'pin-treble-clef-notes':('Treble Clef Notes','Free printable chart + flashcards',['pianoers-treble-clef-notes-chart-p1','pianoers-treble-clef-notes-chart-kids-p1'],'Adult & kids versions · US Letter & A4'),
 'pin-bass-clef-notes':('Bass Clef Notes','Free printable chart + flashcards',['pianoers-bass-clef-notes-chart-p1','pianoers-bass-clef-notes-chart-kids-p1'],'Adult & kids versions · US Letter & A4'),
 'pin-note-flashcards':('Note-Reading Flashcards','Treble & bass clef · free printable PDF',['pianoers-treble-clef-flashcards-p2','pianoers-bass-clef-flashcards-kids-p3'],'Double-sided · answers on the back'),
 'pin-piano-notes-chart':('Piano Notes Chart','All 88 keys labeled · free printable',['pianoers-piano-notes-chart-88-keys-p1','pianoers-grand-staff-keyboard-chart-kids-p1'],'+ grand staff chart & blank keyboards'),
 'pin-free-piano-printables':('Free Piano Printables','Charts, flashcards & keyboards',['pianoers-treble-clef-notes-chart-kids-p1','pianoers-piano-notes-chart-88-keys-kids-p1'],'No sign-up · print at home'),
}
CSS=f'''@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2")}}
*{{margin:0;box-sizing:border-box}}body{{width:1000px;height:1500px;overflow:hidden;position:relative;font-family:S;color:#fff;
background:radial-gradient(60% 40% at 90% 2%,rgb(246 179 30/.35),transparent 62%),radial-gradient(60% 40% at 0% 10%,rgb(46 100 117/.7),transparent 66%),linear-gradient(180deg,#10181b,#18262b)}}
.pill{{display:inline-block;padding:10px 22px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;font-size:96px;line-height:.98;letter-spacing:-.035em;margin-top:28px}}
.sub{{font-family:L;font-size:38px;color:#c4d3d8;margin-top:18px;line-height:1.3}}
.paper{{position:absolute;background:#fff;border-radius:10px;box-shadow:0 40px 70px -20px rgb(0 0 0/.7)}}
.paper img{{display:block;width:100%;border-radius:10px}}
.foot{{position:absolute;left:70px;right:70px;bottom:60px;display:flex;justify-content:space-between;align-items:center}}
.foot b{{font-size:30px;letter-spacing:.16em;color:#86c6d6}}
.foot span{{font-size:26px;font-weight:700;color:#fff;background:rgb(255 255 255/.1);border:1.5px solid rgb(255 255 255/.25);padding:10px 20px;border-radius:999px}}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for name,(t,sub,imgs,note) in PINS.items():
        a,c=[('file://'+os.path.join(PV,i+'.png')) for i in imgs]
        land=[Image.open(os.path.join(PV,i+'.png')).width>Image.open(os.path.join(PV,i+'.png')).height for i in imgs]
        def pos(i):
            if land[i]:
                return 'left:50px;top:360px;width:800px;transform:rotate(-3deg)' if i==0 else 'right:40px;top:720px;width:780px;transform:rotate(2.5deg)'
            return 'left:40px;top:430px;width:600px;transform:rotate(-4deg)' if i==0 else 'right:40px;top:480px;width:580px;transform:rotate(4deg)'
        html=(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div style="padding:80px 70px 0">'
              f'<span class="pill">Free printable</span><h1>{t}</h1><p class="sub">{sub}</p></div>'
              f'<div class="paper" style="{pos(0)}"><img src="{a}"></div><div class="paper" style="{pos(1)}"><img src="{c}"></div>'
              f'<div class="foot"><b>PIANOERS.COM</b><span>{note}</span></div></body></html>')
        path=os.path.join(OUT,'_pin.html'); open(path,'w').write(html)
        pg=b.new_page(viewport={'width':1000,'height':1500}); pg.goto('file://'+path); pg.wait_for_timeout(700)
        pg.screenshot(path=os.path.join(OUT,'_pin.png')); pg.close()
        Image.open(os.path.join(OUT,'_pin.png')).convert('RGB').save(os.path.join(WEB,name+'.jpg'),'JPEG',quality=86,optimize=True,progressive=True)
    b.close()
for f in ['_pin.html','_pin.png']:
    if os.path.exists(os.path.join(OUT,f)): os.remove(os.path.join(OUT,f))
for f in sorted(os.listdir(WEB)): print(f, os.path.getsize(os.path.join(WEB,f))//1024,'KB')
