import os, glob
from playwright.sync_api import sync_playwright
from PIL import Image
F='file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
HERE=os.path.dirname(os.path.abspath(__file__))
CUT='file://'+HERE+'/p145-cutout.png'
def keyboard(w, h, lit_start_oct, y):
    # whites 24u, octave 168u, scaled
    s=h/118; oct=168*s; n=int(w/oct)+2; out=[]
    off=(w - oct*n)/2 + 0  # center
    for o in range(n):
        for i in range(7):
            x=off+o*oct+i*24*s
            lit = (o==lit_start_oct and i<6)
            out.append(f'<rect x="{x+0.7*s:.1f}" y="{y}" width="{22.6*s:.1f}" height="{h}" rx="{3*s:.1f}" fill="{"#f6b31e" if lit else "#f4f1ea"}"/>')
            if lit: out.append(f'<text x="{x+12*s:.1f}" y="{y+h-12*s:.1f}" font-size="{12*s:.1f}" text-anchor="middle" fill="#1b1400" font-family="IBM Plex Mono" font-weight="500">{"CDEFGA"[i]}</text>')
        for b in [14,42,86,114,142]:
            out.append(f'<rect x="{off+o*oct+b*s:.1f}" y="{y}" width="{14*s:.1f}" height="{72*s:.1f}" rx="{2.2*s:.1f}" fill="#0b1113"/>')
    return ''.join(out)
CSS=f'''
@font-face{{font-family:"Schibsted Grotesk";src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:"Lora";src:url({F}lora-normal-400-600.woff2) format("woff2");font-weight:400 600}}
@font-face{{font-family:"Lora";src:url({F}lora-italic-400-600.woff2) format("woff2");font-style:italic;font-weight:400 600}}
@font-face{{font-family:"IBM Plex Mono";src:url({F}ibm-plex-mono-normal-500.woff2) format("woff2");font-weight:500}}
*{{box-sizing:border-box;margin:0}}
body{{position:relative;overflow:hidden;font-family:"Schibsted Grotesk";color:#eef3f4;
 background:radial-gradient(55% 80% at 88% 8%,rgb(246 179 30/.30),transparent 62%),radial-gradient(55% 85% at 0% 15%,rgb(46 100 117/.65),transparent 66%),linear-gradient(180deg,#10181b,#18262b)}}
.pill{{display:inline-block;padding:7px 18px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;letter-spacing:-.035em;line-height:.95;color:#fff}}
.sub{{font-family:Lora;color:#b9cacf;line-height:1.35}}
.by{{display:flex;align-items:center;gap:12px;color:#dfe8ea;font-weight:600}}
.dot{{width:10px;height:10px;border-radius:50%;background:#f6b31e}}
.brand{{font-weight:800;letter-spacing:.16em;color:#86c6d6}}
.card{{position:absolute;background:#fff;color:#15191c;border-radius:26px;box-shadow:0 40px 80px -20px rgb(0 0 0/.6),0 2px 6px rgb(0 0 0/.2)}}
.q{{font-weight:800;letter-spacing:-.02em}}
.tile{{display:flex;align-items:center;gap:14px;border:2px solid #d9e2e5;border-radius:16px;padding:12px 14px;font-weight:700;box-shadow:0 4px 0 #d9e2e5}}
.tile.on{{border-color:#f6b31e;background:#fff3d1;box-shadow:0 1px 0 #f6b31e}}
.ico{{width:40px;height:40px;border-radius:12px;background:#e2eef1;display:grid;place-items:center;color:#2e6475}}
.on .ico{{background:#f6b31e;color:#1b1400}}
.mini{{display:grid;grid-template-columns:repeat(6,1fr);gap:2px;position:relative;width:216px;height:44px;border:2px solid #c9d3d7;background:#c9d3d7;border-radius:5px}}
.mini i{{background:#2e6475;border-radius:0 0 4px 4px}}
.mini b{{position:absolute;top:-2px;width:13%;height:56%;background:#1a2226;border-radius:0 0 3px 3px}}
.bar{{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;height:18px}} .bar i{{background:#2e6475;border-radius:2px 2px 4px 4px}} .bar i.off{{background:#eef2f3;border:1px solid #d9e2e5}}
.lab{{font-size:15px;font-weight:700;margin:12px 0 6px;color:#15191c}}
.kick{{display:inline-block;padding:5px 13px;border-radius:999px;background:#f6b31e;color:#1b1400;font-size:14px;font-weight:800;letter-spacing:.08em}}
.mus{{position:absolute;color:rgb(246 179 30/.8);font-family:serif}}
'''
SV=lambda d:f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I_APPS='<path d="M7 7.5 17 16.5 12 20.5V3.5l5 4L7 16.5"/>'; I_Q='<path d="M4 15v-2.5a8 8 0 0 1 16 0V15"/><rect x="3" y="14" width="4.5" height="6.5" rx="1.6"/><rect x="16.5" y="14" width="4.5" height="6.5" rx="1.6"/>'
I_FEEL='<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M7.5 5v14M12 5v14M16.5 5v14"/>'; I_SND='<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6"/>'
def mini(): return '<div class="mini">'+'<i></i>'*3+'<i style="background:#f6b31e"></i>'+'<i style="background:#fff"></i>'*2+''.join(f'<b style="left:calc({x}*100%/6 - 6.5%)"></b>' for x in [1,2,4,5])+'</div>'
def bars(v): return '<div class="bar">'+''.join('<i></i>' if i<v else '<i class="off"></i>' for i in range(5))+'</div>'
def scene(W,H,kb_h):
    s=H/675
    qcard=(f'<div class="card" style="left:{W-560*s:.0f}px;top:{70*s:.0f}px;width:{400*s:.0f}px;padding:{24*s:.0f}px;transform:rotate(-5deg);transform-origin:top left;zoom:{s:.3f}">'
        +mini()+'<div style="font:700 13px IBM Plex Mono;letter-spacing:.08em;color:#2e6475;margin-top:18px">QUESTION 4 OF 6</div>'
        '<div class="q" style="font-size:27px;margin:4px 0 14px">What matters most to you?</div>'
        '<div style="display:grid;gap:10px">'
        f'<div class="tile">'+f'<span class="ico">{SV(I_FEEL)}</span>Real piano feel</div>'
        f'<div class="tile on"><span class="ico">{SV(I_APPS)}</span>Bluetooth &amp; apps</div>'
        f'<div class="tile on"><span class="ico">{SV(I_Q)}</span>Quiet for others</div>'
        f'<div class="tile"><span class="ico">{SV(I_SND)}</span>Beautiful sound</div></div></div>')
    rcard=(f'<div class="card" style="left:{W-330*s:.0f}px;top:{150*s:.0f}px;width:{300*s:.0f}px;padding:{20*s:.0f}px;transform:rotate(4deg);zoom:{s:.3f};overflow:hidden">'
        '<div style="margin:-20px -20px 0;padding:20px;background:radial-gradient(70% 80% at 30% 50%,rgb(246 179 30/.35),transparent 70%),linear-gradient(160deg,#10181b,#1b2a30);border-radius:26px 26px 0 0">'
        '<span class="kick">YOUR BEST MATCH</span>'
        f'<img src="{CUT}" style="display:block;width:100%;margin:10px 0 0;filter:drop-shadow(0 16px 16px rgb(0 0 0/.5))">'
        '<div style="color:#fff;font-weight:800;font-size:28px;letter-spacing:-.02em;margin-top:6px">Yamaha P-145BT</div></div>'
        '<div class="lab">Bluetooth &amp; apps</div>'+bars(4)+'<div class="lab">Quiet practice</div>'+bars(4)+'<div class="lab">Light &amp; slim</div>'+bars(5)+'</div>')
    notes=''.join(f'<span class="mus" style="left:{W-(600-i*70)*s:.0f}px;top:{(40+((i*53)%120))*s:.0f}px;font-size:{(26+i*4)*s:.0f}px;opacity:{.35+.1*(i%4)}">{"♪♫♩♬♪♫"[i]}</span>' for i in range(6))
    left=(f'<div style="position:absolute;left:{72*s:.0f}px;top:{78*s:.0f}px;width:{560*s:.0f}px">'
        f'<span class="pill" style="font-size:{17*s:.0f}px">Free tool</span>'
        f'<h1 style="font-size:{118*s:.0f}px;margin-top:{26*s:.0f}px">Piano<br>Finder</h1>'
        f'<p class="sub" style="font-size:{31*s:.0f}px;margin-top:{24*s:.0f}px">Six questions. One digital piano that fits you.</p>'
        f'<div class="by" style="font-size:{20*s:.0f}px;margin-top:{30*s:.0f}px"><span class="dot"></span>By a piano teacher since 2001</div></div>'
        f'<div class="brand" style="position:absolute;left:{72*s:.0f}px;bottom:{kb_h+24*s:.0f}px;font-size:{19*s:.0f}px">PIANOERS.COM</div>')
    kb=f'<svg style="position:absolute;left:0;bottom:0" width="{W}" height="{kb_h}" viewBox="0 0 {W} {kb_h}">{keyboard(W,kb_h,3,0)}</svg>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{width:{W}px;height:{H}px}}</style></head><body>{notes}{left}{qcard}{rcard}{kb}</body></html>'
exe=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe)
    for name,W,H,kb in [('piano-finder-featured',1200,675,92),('piano-finder-social',1200,630,80)]:
        open(name+'.html','w').write(scene(W,H,kb))
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2)
        pg.goto('file://'+HERE+'/'+name+'.html'); pg.wait_for_timeout(800)
        pg.screenshot(path=name+'.png')
        Image.open(name+'.png').convert('RGB').save(name+'.jpg','JPEG',quality=88,optimize=True,progressive=True); os.remove(name+'.png')
        print(name, os.path.getsize(name+'.jpg'))
