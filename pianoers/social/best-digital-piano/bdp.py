import json
D='file:///home/user/dt/pianoers/social/beginner-pianos/src/cut-'
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@500;700;800&display=swap" rel="stylesheet">'
tiers=[('Beginners','#2f9e5b',['Yamaha P-145BT','Roland FP-10','Kawai ES60']),
('Best value','#3b6fd1',['Roland FP-30X','Yamaha P-225','Kawai ES120','Casio PX-S1100']),
('Serious players','#f6b31e',['Kawai ES920','Roland FP-90X','Kawai KDP120']),
('Home consoles','#e0664a',['Yamaha CLP-835','Kawai CN301','Yamaha CLP-885'])]
CSS='''*{margin:0;box-sizing:border-box}body{overflow:hidden;position:relative;font-family:"Schibsted Grotesk",sans-serif;color:#15191c;background:#f3f6f7}
.top{background:#173a45;color:#fff;position:absolute;left:0;right:0;top:0}
.top:after{content:"";position:absolute;inset:0;background:radial-gradient(700px 400px at 100% 0%,#2e6475 0%,rgb(46 100 117/0) 70%)}
.chip{position:relative;display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border-radius:999px;background:rgb(255 255 255/.12);border:1px solid rgb(255 255 255/.22);font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#e2eef1}
.chip b{width:9px;height:9px;border-radius:50%;background:#f6b31e}
h1{position:relative;font-weight:800;line-height:.95;letter-spacing:-.03em}h1 span{color:#f6b31e}
.sub{position:relative;color:#cfe1e6;font-weight:500;line-height:1.3}
.hero{position:absolute;background:#fff;border-radius:22px;box-shadow:0 18px 40px rgb(0 0 0/.25);display:flex;align-items:center;overflow:hidden}
.hero img{object-fit:contain;filter:drop-shadow(0 12px 12px rgb(0 0 0/.2))}
.badge{display:inline-block;background:#f6b31e;color:#1b1400;border-radius:999px;font-weight:800;padding:6px 14px}
.hn{font-weight:800;line-height:1.05;white-space:nowrap}.hw{color:#56666e;font-weight:600;line-height:1.3}
.tiers{position:absolute;display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.tier{background:#fff;border-radius:16px;border-top:8px solid;box-shadow:0 6px 18px rgb(21 25 28/.08)}
.tier ul{padding:0;margin:0}.tier p{font-weight:800}.tier li{list-style:none;font-weight:700;border-top:1px solid #d9e2e5}
.tier li.star{color:#2e6475}
.foot{position:absolute;display:flex;justify-content:space-between;align-items:center;font-weight:800}
.brand{letter-spacing:.18em;color:#2e6475}.cta{background:#f6b31e;color:#1b1400;border-radius:999px;font-weight:800}'''
def tierhtml(fs,ls,pad):
    return ''.join(f'<div class="tier" style="border-color:{c};padding:{pad}px"><p style="font-size:{fs}px;margin-bottom:6px">{t}</p><ul>'+''.join(f'<li class="{"star" if n=="Roland FP-30X" else ""}" style="font-size:{ls}px;padding:{ls*0.45:.0f}px 0">{"&#9733; " if n=="Roland FP-30X" else ""}{n}</li>' for n in ms)+'</ul></div>' for t,c,ms in tiers)
fb=f'''<!doctype html><html><head><meta charset="utf-8">{F}<style>{CSS}
body{{width:1080px;height:1350px}}.top{{height:560px;padding:58px 64px}}.chip{{font-size:18px}}h1{{font-size:98px;margin-top:22px}}.sub{{font-size:28px;margin-top:16px}}
.hero{{left:64px;right:64px;top:470px;height:300px;padding:0 34px 0 10px;gap:24px}}.hero img{{width:560px;height:280px}}.badge{{font-size:18px}}.hn{{font-size:46px;margin:12px 0 10px}}.hw{{font-size:21px}}
.tiers{{left:64px;right:64px;top:810px;gap:14px}}.foot{{left:64px;right:64px;bottom:52px}}.brand{{font-size:20px}}.cta{{font-size:27px;padding:15px 28px}}</style></head><body>
<div class="top"><span class="chip"><b></b>A piano teacher&#39;s picks &#183; 2026</span><h1>Best Digital<br><span>Pianos 2026</span></h1><p class="sub">13 weighted-key pianos for every budget, from first piano to home console.</p></div>
<div class="hero"><img src="{D}Roland-FP-30X-Reviewed.png"><div><span class="badge">#1 for most people</span><div class="hn">Roland FP-30X</div><div class="hw">Great hammer action, 256-note polyphony, Bluetooth audio and MIDI.</div></div></div>
<div class="tiers">{tierhtml(25,21,18)}</div>
<div class="foot"><span class="brand">PIANOERS.COM</span><span class="cta">See all 13 picks &#8594;</span></div></body></html>'''
x=f'''<!doctype html><html><head><meta charset="utf-8">{F}<style>{CSS}
body{{width:1600px;height:900px}}.top{{width:700px;right:auto;bottom:0;padding:80px 64px}}.chip{{font-size:17px}}h1{{font-size:96px;margin-top:26px}}.sub{{font-size:27px;margin-top:22px}}
.hero{{left:760px;right:60px;top:56px;height:330px;padding:0 30px 0 6px;gap:18px}}.hero img{{width:430px;height:290px}}.badge{{font-size:17px}}.hn{{font-size:42px;margin:12px 0 10px}}.hw{{font-size:20px}}
.tiers{{left:760px;right:60px;top:414px;gap:12px}}.foot{{left:64px;bottom:70px;gap:20px}}.cta{{font-size:25px;padding:14px 26px;position:relative}}</style></head><body>
<div class="top"><span class="chip"><b></b>A piano teacher&#39;s picks</span><h1>Best Digital<br><span>Pianos<br>2026</span></h1><p class="sub">13 weighted-key pianos for every budget.</p></div>
<div class="hero"><img src="{D}Roland-FP-30X-Reviewed.png"><div><span class="badge">#1 for most people</span><div class="hn">Roland FP-30X</div><div class="hw">Great action, 256-note polyphony, Bluetooth.</div></div></div>
<div class="tiers">{tierhtml(19,16,12)}</div>
<div class="foot"><span class="cta">See all 13 picks &#8594; pianoers.com</span></div></body></html>'''
json.dump([{'name':'best-digital-pianos-facebook-post','w':1080,'h':1350,'scale':2,'html':fb},{'name':'best-digital-pianos-x-post','w':1600,'h':900,'scale':1.5,'html':x}],open('/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/bdp-jobs.json','w'))
