import json
D='file:///home/user/dt/pianoers/social/beginner-pianos/src/cut-'
P=[('1','Best all-around','Yamaha P-145BT','Yamaha-P-145-Reviewed.png'),('2','Best on a budget','Alesis Recital Pro MKII','Alesis-Recital-Pro-MKII-Reviewed.png'),('3','Best sound','Kawai ES60','Kawai-ES60-Reviewed.png'),('4','Best key feel','Roland FP-10','Roland-FP10-Reviewed.png'),('5','Simplest','Korg B2','Korg-B2-Reviewed.png'),('6','Best for growth','Roland FP-30X','Roland-FP-30X-Reviewed.png'),('7','Best for small spaces','Casio PX-S1100','Casio-Privia-PX-S1100-Reviewed.png')]
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@500;700;800&display=swap" rel="stylesheet">'
CSS='''*{margin:0;box-sizing:border-box}body{overflow:hidden;position:relative;font-family:"Schibsted Grotesk",sans-serif;color:#fff;background:#173a45}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(800px 520px at 100% 0%,#2e6475 0%,rgb(46 100 117/0) 70%),radial-gradient(700px 500px at 0% 100%,#0f2830 0%,rgb(15 40 48/0) 70%)}
.kb{position:absolute;left:0;right:0;display:flex;opacity:.08}.kb i{flex:1;border-right:2px solid #fff;position:relative}.kb i:nth-child(7n+1):after,.kb i:nth-child(7n+2):after,.kb i:nth-child(7n+4):after,.kb i:nth-child(7n+5):after,.kb i:nth-child(7n+6):after{content:"";position:absolute;right:-30%;top:0;width:60%;height:60%;background:#fff;z-index:1}
.chip{display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border-radius:999px;background:rgb(255 255 255/.12);border:1px solid rgb(255 255 255/.22);font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#e2eef1}
.chip b{width:9px;height:9px;border-radius:50%;background:#f6b31e}
h1{font-weight:800;line-height:.94;letter-spacing:-.03em;position:relative}h1 span{color:#f6b31e}
.sub{color:#cfe1e6;font-weight:500;line-height:1.3;position:relative}
.card{position:relative;background:#fff;color:#15191c;border-radius:20px;box-shadow:0 18px 40px rgb(0 0 0/.35);overflow:hidden}
.ph{display:flex;align-items:center;justify-content:center;background:linear-gradient(#fff,#f1f5f6)}.ph img{max-width:92%;max-height:88%;object-fit:contain;filter:drop-shadow(0 10px 10px rgb(0 0 0/.18))}
.rk{position:absolute;display:grid;place-items:center;border-radius:50%;background:#2e6475;color:#fff;font-weight:800;z-index:2}
.lb{color:#2e6475;font-weight:800;text-transform:uppercase;letter-spacing:.08em}.nm{font-weight:800;line-height:1.1;white-space:nowrap}
.top1 .rk{background:#f6b31e;color:#1b1400}.top1 .lb{color:#a86f00}
.grid{position:absolute;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.foot{position:absolute;display:flex;justify-content:space-between;align-items:center;font-weight:800}
.brand{letter-spacing:.18em;color:#b8d3da}.cta{display:inline-flex;align-items:center;gap:10px;background:#f6b31e;color:#1b1400;border-radius:999px;font-weight:800}'''
def kb(top,h): return f'<div class="kb" style="top:{top}px;height:{h}px">'+'<i></i>'*28+'</div>'
def top1(s):
    r,l,n,f=P[0]
    return f'<div class="card top1" style="position:absolute;{s["pos"]};height:{s["h"]}px;display:flex"><span class="rk" style="left:18px;top:18px;width:{s["r"]}px;height:{s["r"]}px;font-size:{s["r"]*.5:.0f}px">1</span><div class="ph" style="width:56%"><img src="{D}{f}"></div><div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 30px 0 10px"><div class="lb" style="font-size:{s["lb"]}px">#1 · {l}</div><div class="nm" style="font-size:{s["nm"]}px;margin-top:8px">{n}</div><div style="color:#56666e;font-weight:600;font-size:{s["lb"]+2}px;margin-top:10px;line-height:1.3">{s["why"]}</div></div></div>'
def tiles(s):
    return ''.join(f'<div class="card"><span class="rk" style="left:10px;top:10px;width:{s["r"]}px;height:{s["r"]}px;font-size:{s["r"]*.5:.0f}px">{r}</span><div class="ph" style="height:{s["ph"]}px"><img src="{D}{f}"></div><div style="padding:{s["pad"]}px"><div class="lb" style="font-size:{s["lb"]}px">{l}</div><div class="nm" style="font-size:{s["nm"]}px;margin-top:4px">{n}</div></div></div>' for r,l,n,f in P[1:])
fb=f'''<!doctype html><html><head><meta charset="utf-8">{F}<style>{CSS}
body{{width:1080px;height:1350px}}.hd{{position:absolute;left:64px;right:64px;top:60px}}.chip{{font-size:18px}}h1{{font-size:96px;margin-top:22px}}.sub{{font-size:28px;margin-top:18px}}
.grid{{left:64px;right:64px;top:730px;gap:16px}}.foot{{left:64px;right:64px;bottom:54px}}.cta{{font-size:27px;padding:15px 28px}}.brand{{font-size:20px}}</style></head><body>
{kb(1250,100)}
<div class="hd"><span class="chip"><b></b>Picked by a piano teacher</span><h1>7 Best Beginner<br><span>Digital Pianos</span></h1><p class="sub">88 weighted keys only. One for every budget and goal.</p></div>
{top1(dict(pos="left:64px;right:64px;top:440px",h=270,r=52,lb=18,nm=46,why="Reliable weighted keys, a clean piano tone and Bluetooth audio."))}
<div class="grid">{tiles(dict(r=40,ph=150,pad=14,lb=14,nm=22))}</div>
<div class="foot"><span class="brand">PIANOERS.COM</span><span class="cta">See all 7 picks →</span></div></body></html>'''
x=f'''<!doctype html><html><head><meta charset="utf-8">{F}<style>{CSS}
body{{width:1600px;height:900px}}.hd{{position:absolute;left:76px;top:80px;width:600px}}.chip{{font-size:17px}}h1{{font-size:92px;margin-top:24px}}.sub{{font-size:27px;margin-top:22px}}
.grid{{left:730px;right:64px;top:318px;gap:14px}}.foot{{left:76px;bottom:72px;gap:24px}}.cta{{font-size:26px;padding:15px 26px}}.brand{{font-size:19px}}</style></head><body>
{kb(820,80)}
<div class="hd"><span class="chip"><b></b>Picked by a piano teacher</span><h1>7 Best<br>Beginner<br><span>Digital Pianos</span></h1><p class="sub">88 weighted keys only. One for every budget and goal.</p></div>
{top1(dict(pos="left:730px;right:64px;top:64px",h=236,r=46,lb=16,nm=40,why="Reliable keys, clean tone, Bluetooth audio."))}
<div class="grid">{tiles(dict(r=34,ph=136,pad=12,lb=13,nm=20))}</div>
<div class="foot"><span class="cta">See all 7 picks → pianoers.com</span></div></body></html>'''
json.dump([{'name':'best-beginner-pianos-facebook-post','w':1080,'h':1350,'scale':2,'html':fb},{'name':'best-beginner-pianos-x-post','w':1600,'h':900,'scale':1.5,'html':x}],open('/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/bp-jobs.json','w'))
