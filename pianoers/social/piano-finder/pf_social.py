import os, glob
from playwright.sync_api import sync_playwright
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
F='file:///home/user/dt/pianoers/theme/pianoers/assets/fonts/'
CUT='file://'+HERE+'/p145-cutout.png'
def keyboard(w,h,lit_oct=None,labels=True):
    s=h/118; o=168*s; n=int(w/o)+2; off=(w-o*n)/2; out=[]
    for k in range(n):
        for i in range(7):
            x=off+k*o+i*24*s; lit=(k==lit_oct and i<6)
            out.append(f'<rect x="{x+.7*s:.1f}" y="0" width="{22.6*s:.1f}" height="{h}" rx="{3*s:.1f}" fill="{"#f6b31e" if lit else "#f4f1ea"}"/>')
            if lit and labels: out.append(f'<text x="{x+12*s:.1f}" y="{h-12*s:.1f}" font-size="{13*s:.1f}" text-anchor="middle" fill="#1b1400" font-family="M">{"CDEFGA"[i]}</text>')
        for b in [14,42,86,114,142]: out.append(f'<rect x="{off+k*o+b*s:.1f}" y="0" width="{14*s:.1f}" height="{72*s:.1f}" rx="{2.2*s:.1f}" fill="#0b1113"/>')
    return f'<svg class="kb" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(out)}</svg>'
CSS=f'''
@font-face{{font-family:"S";src:url({F}schibsted-grotesk-normal-500-800.woff2) format("woff2");font-weight:500 800}}
@font-face{{font-family:"L";src:url({F}lora-normal-400-600.woff2) format("woff2");font-weight:400 600}}
@font-face{{font-family:"L";src:url({F}lora-italic-400-600.woff2) format("woff2");font-style:italic;font-weight:400 600}}
@font-face{{font-family:"M";src:url({F}ibm-plex-mono-normal-500.woff2) format("woff2");font-weight:500}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{position:relative;overflow:hidden;font-family:S;color:#eef3f4;padding:84px 80px;
 background:radial-gradient(60% 45% at 92% 4%,rgb(246 179 30/.30),transparent 62%),radial-gradient(60% 50% at 0% 12%,rgb(46 100 117/.65),transparent 66%),linear-gradient(180deg,#10181b,#18262b)}}
.kb{{position:absolute;left:0;bottom:0}}
.eye{{display:inline-flex;align-items:center;gap:14px;padding:10px 22px;border-radius:999px;border:1.5px solid rgb(255 255 255/.18);background:rgb(255 255 255/.06);font-size:24px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#dfe8ea}}
.eye i{{width:12px;height:12px;border-radius:50%;background:#f6b31e}}
.pill{{display:inline-block;padding:9px 22px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase}}
h1{{font-weight:800;letter-spacing:-.035em;line-height:.98;color:#fff}}
h1 em{{font-style:normal;color:#f6b31e}}
h2{{font-weight:800;letter-spacing:-.03em;line-height:1.02;color:#fff;font-size:76px}}
.sub{{font-family:L;color:#b9cacf;line-height:1.4}}
.brand{{position:absolute;left:80px;font-weight:800;letter-spacing:.18em;color:#86c6d6;font-size:26px}}
.n{{position:absolute;right:80px;font:500 24px M;color:#86c6d6}}
.card{{background:#fff;color:#15191c;border-radius:30px;box-shadow:0 40px 80px -24px rgb(0 0 0/.6)}}
.btn{{display:inline-flex;align-items:center;gap:14px;padding:24px 40px;border-radius:999px;background:#f6b31e;color:#1b1400;font-weight:800;font-size:38px;box-shadow:inset 0 -5px 0 rgb(0 0 0/.15)}}
.qrow{{display:flex;align-items:center;gap:24px;padding:16px 24px;border-radius:22px;background:rgb(255 255 255/.06);border:1.5px solid rgb(255 255 255/.12);font-size:38px;font-weight:700;color:#fff}}
.key{{flex:none;display:grid;place-items:end center;width:54px;height:76px;padding-bottom:10px;border-radius:4px 4px 10px 10px;background:#f6b31e;color:#1b1400;font:500 24px M;box-shadow:inset 0 -6px 0 rgb(0 0 0/.15)}}
.per{{padding:24px 30px;border-radius:26px;background:#fff;color:#15191c;box-shadow:0 30px 60px -24px rgb(0 0 0/.6)}}
.chips{{display:flex;flex-wrap:wrap;gap:10px}}
.chips span{{padding:8px 16px;border-radius:999px;background:#e2eef1;color:#2e6475;font-size:24px;font-weight:700}}
.arrow{{display:flex;align-items:center;gap:16px;margin-top:16px;font-size:42px;font-weight:800;letter-spacing:-.02em}}
.arrow b{{display:grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#f6b31e;color:#1b1400;font-size:30px}}
.big .per{{padding:28px 34px}} .big .chips span{{font-size:28px;padding:10px 18px}} .big .arrow{{font-size:58px;margin-top:22px}} .big .arrow b{{width:62px;height:62px;font-size:36px}}
.xw .chips span{{font-size:22px;padding:7px 14px}} .xw .arrow{{font-size:40px}}
.bar{{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;height:30px}} .bar i{{background:#2e6475;border-radius:3px 3px 7px 7px}} .bar i.off{{background:#eef2f3;border:1.5px solid #d9e2e5}}
.lab{{font-size:26px;font-weight:700;margin:20px 0 10px}}
.chk{{display:flex;gap:18px;align-items:flex-start;font-family:L;font-size:30px;line-height:1.38;color:#15191c;margin-top:18px}}
.chk b{{flex:none;display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:#1f7a4d;color:#fff;font:800 22px S;margin-top:2px}}
.rc li{{display:flex;justify-content:space-between;padding:22px 0;border-bottom:2px dashed #d9e2e5;font-size:34px;font-weight:600;list-style:none}}
.rc li span:last-child{{font:500 32px M}}
'''
def bars(v): return '<div class="bar">'+''.join('<i></i>' if i<v else '<i class="off"></i>' for i in range(5))+'</div>'
def doc(w,h,body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style></head><body>{body}</body></html>'
def foot(n=None,bottom=150): return f'<div class="brand" style="bottom:{bottom}px">PIANOERS.COM</div>'+(f'<div class="n" style="bottom:{bottom}px">{n}</div>' if n else '')
QS=['Who is the piano for?','What\'s your budget?','Where will it live?','What matters most to you?','How will you learn?','Do you need a stand and bench?']
PERS=[(['Adult beginner','$450–$650','Small apartment','Apps + quiet'],'Yamaha P-145BT'),
      (['Child starting lessons','$450–$650','Real piano feel'],'Roland FP-10'),
      (['Coming back to piano','Up to $1,000','Feel + sound'],'Roland FP-30X')]
def persona_cards(gap=24,big=False):
    return f'<div style="display:grid;gap:{gap}px" class="{"big" if big else ""}">'+''.join(f'<div class="per"><div class="chips">{"".join(f"<span>{c}</span>" for c in ch)}</div><div class="arrow"><b>→</b>{p}</div></div>' for ch,p in PERS)+'</div>'
W,H=1080,1350
S={}
# --- Facebook launch post
S['piano-finder-facebook-post']=(W,H,
 '<span class="eye"><i></i>New · free tool</span>'
 '<h1 style="font-size:100px;margin-top:34px">Which piano<br>should <em>you</em> buy?</h1>'
 '<p class="sub" style="font-size:34px;margin-top:22px">Answer 6 questions. Get one piano that fits you, from a teacher\'s shortlist.</p>'
 '<div style="margin-top:40px">'+persona_cards(16)+'</div>'
 '<div style="position:absolute;left:80px;right:80px;bottom:160px;display:flex;justify-content:space-between;align-items:center"><span style="font-weight:800;letter-spacing:.18em;color:#86c6d6;font-size:26px">PIANOERS.COM</span><span class="btn" style="font-size:34px;padding:20px 34px">Try the Piano Finder →</span></div>'
 +keyboard(W,120,2))
# --- Instagram carousel
S['facebook-examples']=(W,H,
 '<span class="eye"><i></i>Real results</span>'
 '<h2 style="margin-top:36px">Same 6 questions.<br>Three different pianos.</h2>'
 '<div style="margin-top:40px">'+persona_cards(22,True)+'</div>'
 '<p class="sub" style="font-size:30px;margin-top:40px">There\'s no single "best" piano. There\'s the best one for you.</p>'
 +foot(None,70))
S['facebook-setup-cost']=(W,H,
 '<span class="eye"><i></i>No surprises</span>'
 '<h2 style="margin-top:36px">It adds up the<br>full setup cost too</h2>'
 '<div class="card" style="margin-top:50px;padding:40px 48px;background:#f3f6f7;border:3px dashed #c9d3d7">'
 '<div style="font-weight:800;font-size:40px">Your setup cost</div><ul class="rc" style="margin-top:14px">'
 '<li><span>Yamaha P-145BT</span><span>$500–$530</span></li><li><span>Keyboard stand</span><span>$30–$60</span></li>'
 '<li><span>Adjustable piano bench</span><span>$40–$100</span></li><li><span>Closed-back headphones</span><span>$40–$100</span></li></ul>'
 '<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:30px"><span style="font-size:28px;font-weight:800;letter-spacing:.08em;color:#56666e">ABOUT</span><span style="font-size:84px;font-weight:800;letter-spacing:-.03em">$610–$790</span></div></div>'
 '<p class="sub" style="font-size:32px;margin-top:40px">Plus two alternatives, the honest trade-offs, and a learning app that suits how you\'ll practice.</p>'
 +foot(None,70))
S['piano-finder-x-post']=(1600,900,
 '<span class="eye"><i></i>New · free tool</span>'
 '<h1 style="font-size:100px;margin-top:34px">Which piano<br>should <em>you</em><br>buy?</h1>'
 '<p class="sub" style="font-size:32px;margin-top:24px;width:600px">Answer 6 questions. Get one piano that fits you, from a teacher\'s shortlist.</p>'
 '<div style="position:absolute;left:80px;bottom:180px;display:flex;gap:28px;align-items:center"><span class="btn" style="font-size:30px;padding:18px 30px">Try the Piano Finder →</span></div>'
 '<div class="xw" style="position:absolute;right:80px;top:84px;width:680px">'+persona_cards(16)+'</div>'
 '<div class="brand" style="bottom:110px">PIANOERS.COM</div>'+keyboard(1600,84,4,False))
exe=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe)
    for name,(w,h,body) in S.items():
        path=os.path.join(HERE,name+'.html'); open(path,'w').write(doc(w,h,body))
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2); pg.goto('file://'+path); pg.wait_for_timeout(600)
        over=pg.evaluate("()=>[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return !e.closest('svg')&&(r.right>innerWidth+1||r.bottom>innerHeight+1)}).map(e=>e.className||e.tagName).slice(0,4)")
        pg.screenshot(path=os.path.join(HERE,name+'.png')); Image.open(os.path.join(HERE,name+'.png')).convert('RGB').save(os.path.join(HERE,name+'.jpg'),'JPEG',quality=90,optimize=True,progressive=True)
        os.remove(os.path.join(HERE,name+'.png')); os.remove(path)
        print(name, os.path.getsize(os.path.join(HERE,name+'.jpg'))//1024,'KB', 'OVERFLOW' if over else '', over)
