import json
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@500;700;800&family=Lora:wght@500&display=swap" rel="stylesheet">'
weeks=[('Days 1&#8211;7','Find your way around','Every note name, your 5-finger position, Ode to Joy','#2f9e5b'),
('Days 8&#8211;14','Rhythm and reading','Treble and bass landmarks, your first chords: C, F, G','#3b6fd1'),
('Days 15&#8211;21','Chords and both hands','The 4-chord loop, hands together, the C major scale','#f6b31e'),
('Days 22&#8211;30','Make it music','Pedal, soft and loud, a song you love, then perform it','#e0664a')]
# keyboard strip
whites=''.join(f'<i style="left:{k*40}px"></i>' for k in range(28))
blacks=''.join(f'<b style="left:{k*40+28}px"></b>' for k in range(28) if k%7 in (0,1,3,4,5))
hl=''.join(f'<em style="left:{k*40}px"></em>' for k in (7,8,9,10,11))
cards=''.join(f'<div class="wk" style="border-color:{c}"><div class="wd" style="color:{c}">{d}</div><div class="wt">{t}</div><div class="ws">{s}</div></div>' for d,t,s,c in weeks)
html=f'''<!doctype html><html><head><meta charset="utf-8">{F}<style>
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:"Schibsted Grotesk",sans-serif;background:#173a45;color:#fff}}
body:before{{content:"";position:absolute;inset:0;background:radial-gradient(800px 520px at 100% 0%,#2e6475 0%,rgb(46 100 117/0) 70%),radial-gradient(600px 500px at 0% 100%,#0f2830 0%,rgb(15 40 48/0) 70%)}}
.top{{position:absolute;left:64px;right:64px;top:60px}}
.chip{{display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border-radius:999px;background:rgb(255 255 255/.12);border:1px solid rgb(255 255 255/.22);font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:18px;color:#e2eef1}}
.chip b{{width:9px;height:9px;border-radius:50%;background:#f6b31e}}
h1{{font-size:92px;line-height:.95;letter-spacing:-.03em;font-weight:800;margin-top:22px}}h1 span{{color:#f6b31e}}
.sub{{font-size:28px;color:#cfe1e6;margin-top:18px;font-weight:500;line-height:1.3}}
.kb{{position:absolute;left:-20px;top:450px;width:1140px;height:120px;transform:rotate(-2deg)}}
.kb i{{position:absolute;top:0;width:39px;height:120px;background:#fff;border-radius:0 0 6px 6px}}
.kb em{{position:absolute;top:0;width:39px;height:120px;background:#f6b31e;border-radius:0 0 6px 6px}}
.kb b{{position:absolute;top:0;width:24px;height:74px;background:#0b1114;border-radius:0 0 4px 4px}}
.grid{{position:absolute;left:64px;right:64px;top:620px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}
.wk{{background:#fff;color:#15191c;border-radius:18px;padding:20px 22px;border-left:10px solid}}
.wd{{font-size:19px;font-weight:800;letter-spacing:.06em;text-transform:uppercase}}
.wt{{font-size:30px;font-weight:800;margin-top:6px;line-height:1.1}}
.ws{{font-family:Lora,serif;font-size:19px;color:#33424a;margin-top:8px;line-height:1.35}}
.free{{position:absolute;left:64px;right:64px;top:1046px;display:flex;gap:12px;flex-wrap:wrap}}
.free span{{background:rgb(255 255 255/.1);border:1px solid rgb(255 255 255/.2);border-radius:12px;padding:10px 14px;font-size:20px;font-weight:700}}
.foot{{position:absolute;left:64px;right:64px;bottom:56px;display:flex;justify-content:space-between;align-items:center}}
.brand{{font-size:20px;font-weight:800;letter-spacing:.18em;color:#b8d3da}}.cta{{background:#f6b31e;color:#1b1400;border-radius:999px;font-weight:800;font-size:27px;padding:15px 28px}}
</style></head><body>
<div class="top"><span class="chip"><b></b>Free 30-day plan &#183; 20 min a day</span><h1>How to Learn to<br>Play Piano <span>in 30 Days</span></h1><p class="sub">A piano teacher&#39;s day-by-day plan. On day 30, you play a song with both hands.</p></div>
<div class="kb">{whites}{hl}{blacks}</div>
<div class="grid">{cards}</div>
<div class="free"><span>&#10003; Daily checklist</span><span>&#10003; Printable PDF</span><span>&#10003; Free metronome</span><span>&#10003; Progress tracker</span></div>
<div class="foot"><span class="brand">PIANOERS.COM</span><span class="cta">Start day 1 free &#8594;</span></div>
</body></html>'''
json.dump([{'name':'how-to-learn-piano-in-30-days-facebook-post','w':1080,'h':1350,'scale':2,'html':html}],open('/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/tsp-jobs.json','w'))
