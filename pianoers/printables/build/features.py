import os, glob
from PIL import Image
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','out'); PV=os.path.join(OUT,'preview'); WEB=os.path.join(OUT,'web')
F='file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
FE={
 'feature-treble-clef-notes':('Treble Clef<br>Notes','Free chart, flashcards and easy tricks',['pianoers-treble-clef-notes-chart-p1','pianoers-treble-clef-flashcards-p3']),
 'feature-bass-clef-notes':('Bass Clef<br>Notes','Free chart, flashcards and easy tricks',['pianoers-bass-clef-notes-chart-p1','pianoers-bass-clef-flashcards-p3']),
 'feature-piano-notes-chart':('Piano Notes<br>Chart','All 88 keys labeled, free to print',['pianoers-piano-notes-chart-88-keys-p1','pianoers-grand-staff-keyboard-chart-kids-p1']),
 'feature-free-piano-printables':('Free Piano<br>Printables','Charts, flashcards and keyboards',['pianoers-treble-clef-notes-chart-kids-p1','pianoers-piano-notes-chart-88-keys-kids-p1']),
}
CSS=f'''@font-face{{font-family:S;src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:L;src:url({F}lora-normal-400-600.woff2) format("woff2")}}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:675px;overflow:hidden;position:relative;font-family:S;color:#fff;
background:radial-gradient(55% 80% at 92% 0%,rgb(246 179 30/.32),transparent 62%),radial-gradient(55% 85% at 0% 20%,rgb(46 100 117/.65),transparent 66%),linear-gradient(180deg,#10181b,#18262b)}}
.pill{{display:inline-block;padding:8px 18px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:18px;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;font-size:86px;line-height:.95;letter-spacing:-.035em;margin-top:24px}}
.sub{{font-family:L;font-size:28px;color:#c4d3d8;margin-top:20px}}
.brand{{position:absolute;left:72px;bottom:56px;font-weight:800;font-size:20px;letter-spacing:.16em;color:#86c6d6}}
.paper{{position:absolute;background:#fff;border-radius:8px;box-shadow:0 30px 60px -18px rgb(0 0 0/.7)}}.paper img{{display:block;width:100%;border-radius:8px}}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for name,(t,sub,imgs) in FE.items():
        land=[Image.open(os.path.join(PV,i+'.png')).width>Image.open(os.path.join(PV,i+'.png')).height for i in imgs]
        def pos(i):
            if land[i]: return 'left:650px;top:70px;width:490px;transform:rotate(-3deg)' if i==0 else 'left:690px;top:280px;width:460px;transform:rotate(3deg)'
            return 'left:640px;top:60px;width:330px;transform:rotate(-5deg)' if i==0 else 'left:830px;top:110px;width:320px;transform:rotate(5deg)'
        html=(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div style="position:absolute;left:72px;top:96px;width:560px">'
              f'<span class="pill">Free printable</span><h1>{t}</h1><p class="sub">{sub}</p></div><div class="brand">PIANOERS.COM</div>'
              + ''.join(f'<div class="paper" style="{pos(i)}"><img src="file://{os.path.join(PV,im+".png")}"></div>' for i,im in enumerate(imgs)) + '</body></html>')
        path=os.path.join(OUT,'_f.html'); open(path,'w').write(html)
        pg=b.new_page(viewport={'width':1200,'height':675},device_scale_factor=2); pg.goto('file://'+path); pg.wait_for_timeout(700)
        pg.screenshot(path=os.path.join(OUT,'_f.png')); pg.close()
        Image.open(os.path.join(OUT,'_f.png')).convert('RGB').save(os.path.join(OUT,name+'.jpg'),'JPEG',quality=86,optimize=True,progressive=True)
        print(name, os.path.getsize(os.path.join(OUT,name+'.jpg'))//1024,'KB')
    b.close()
os.remove(os.path.join(OUT,'_f.html')); os.remove(os.path.join(OUT,'_f.png'))
