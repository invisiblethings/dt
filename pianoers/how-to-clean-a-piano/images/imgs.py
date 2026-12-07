import json
from page import page
from kb import keyboard, white_seq
imgs={}
T='#2e6475';A='#f6b31e';G='#2f9e5b';R='#c2412d';INK='#15191c';MU='#56666e';LINE='#d9e2e5'
SER='font-family:Lora,serif;color:#33424a'
def ic(ok,s=34): 
    c=G if ok else R
    p='<path d="M9 17l5 5 11-12" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>' if ok else '<path d="M11 11l12 12M23 11l-12 12" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>'
    return f'<svg width="{s}" height="{s}" viewBox="0 0 34 34" style="flex:none"><circle cx="17" cy="17" r="17" fill="{c}"/>{p}</svg>'
def row(ok,a,b): return f'<div style="display:flex;gap:14px;padding:12px 0;border-top:1px solid {LINE}">{ic(ok)}<div><b style="font-size:21px">{a}</b><div style="font-size:17px;{SER};line-height:1.38;margin-top:2px">{b}</div></div></div>'
do=[('Soft cotton cloths','Flannel or an old T-shirt. Keep a separate one for the black keys.'),('Water and a drop of mild soap','Wring the cloth until it&#39;s barely damp.'),('Back to front, a few keys at a time','Never side to side, so nothing runs between the keys.'),('Dry immediately','Follow right behind with a dry cloth.'),('Dust weekly, tune at least yearly','And leave the inside to your technician.')]
dont=[('Furniture polish, lemon oil or wax','Builds up a sticky film on the finish.'),('Aerosol or silicone sprays','Silicone soaks into the wood and ruins refinishing.'),('Alcohol, bleach or solvents','They can discolor and crack keys and finishes.'),('Disinfectant wipes','Too wet, and often alcohol- or bleach-based.'),('Spraying onto the piano','Always put the cleaner on the cloth.'),('Dusting or oiling inside','Strings, hammers and dampers damage easily.')]
body=f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px">
<div class="card" style="padding:18px 24px 8px"><div style="font-size:24px;font-weight:800;color:{G};letter-spacing:.06em">DO</div>{''.join(row(1,a,b) for a,b in do)}</div>
<div class="card" style="padding:18px 24px 8px"><div style="font-size:24px;font-weight:800;color:{R};letter-spacing:.06em">DON&#39;T</div>{''.join(row(0,a,b) for a,b in dont)}</div></div>'''
imgs['piano-cleaning-dos-and-donts']=(900,page(900,'Piano cleaning','How to clean a piano without damaging it',body,'Based on Piano Technicians Guild and Steinway guidance'))

def mini(kind):
    w=white_seq('C4','E5'); s,W=keyboard(w,0,30,30,110,stroke='#9aa9ae')
    extra=''
    if kind=='hands': extra=f'<rect x="120" y="4" width="70" height="40" rx="12" fill="#cfe5ee" stroke="{T}" stroke-width="3"/><text x="155" y="30" text-anchor="middle" font-size="15" font-weight="800" fill="{T}">soap</text>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#8fd0e8" stroke-width="2"/>' for x,y,r in [(108,12,7),(200,8,6),(214,26,4),(96,30,4)])
    if kind=='dust': extra=f'<line x1="250" y1="0" x2="160" y2="70" stroke="#8a6a46" stroke-width="6" stroke-linecap="round"/><ellipse cx="150" cy="80" rx="46" ry="20" fill="#e9dcc6" stroke="#b9a48a" stroke-width="2" transform="rotate(-30 150 80)"/>'
    if kind=='wring': extra=f'<path d="M60 4 h100 l-12 40 h-76z" fill="#cfe5ee" stroke="{T}" stroke-width="3"/><path d="M70 14 h80" stroke="#8fd0e8" stroke-width="5"/><rect x="176" y="8" width="70" height="34" rx="9" fill="#fff" stroke="{T}" stroke-width="3"/><path d="M186 20 h50 M186 30 h36" stroke="#c9d3d7" stroke-width="3"/><circle cx="210" cy="56" r="4" fill="#8fd0e8"/>'
    if kind=='wipe': extra=f'<rect x="93" y="34" width="54" height="100" rx="8" fill="{A}" opacity=".35"/><line x1="120" y1="44" x2="120" y2="118" stroke="{T}" stroke-width="6" stroke-linecap="round"/><polygon points="108,112 132,112 120,132" fill="{T}"/><text x="214" y="70" font-size="16" font-weight="800" fill="{T}">back</text><text x="214" y="128" font-size="16" font-weight="800" fill="{T}">front</text>'
    if kind=='dry': extra=f'<rect x="130" y="70" width="110" height="52" rx="12" fill="#fff" stroke="{T}" stroke-width="3"/><path d="M146 84 h78 M146 98 h78 M146 110 h60" stroke="#c9d3d7" stroke-width="3"/>'
    if kind=='black': extra=f'<rect x="60" y="0" width="80" height="44" rx="10" fill="#3a4449" stroke="{INK}" stroke-width="2"/><text x="100" y="28" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">cloth 2</text>'
    return f'<svg viewBox="-6 -6 {W+12} 160" width="100%">{s}{extra}</svg>'
steps=[('hands','Wash your hands','Unplug a digital piano first.'),('dust','Dust the keys','Feather duster or dry cloth, before any water.'),('wring','Dampen and wring','A drop of mild soap in warm water. Barely damp.'),('wipe','Wipe back to front','Two or three keys at a time, never side to side.'),('dry','Dry right away','A second, dry cloth right behind the damp one.'),('black','Black keys: new cloth','Painted sharps can stain the white keys.')]
cards=''.join(f'<div class="card" style="padding:16px 18px"><div style="display:flex;gap:10px;align-items:center"><span style="width:34px;height:34px;border-radius:50%;background:{T};color:#fff;display:grid;place-items:center;font-weight:800;font-size:19px;flex:none">{i+1}</span><b style="font-size:22px">{a}</b></div><div style="margin:10px 0 6px">{mini(k)}</div><div style="font-size:17px;{SER};line-height:1.38">{b}</div></div>' for i,(k,a,b) in enumerate(steps))
body=f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{cards}</div>'
imgs['how-to-clean-piano-keys']=(840,page(840,'Step by step','How to clean piano keys in 6 steps',body,'Works for plastic keys on acoustic and digital pianos'))

def key(ivory):
    base='#f3e6c8' if ivory else '#fbfcfc'
    grain=''.join(f'<path d="M{30+i*13} 20 q 6 120 -2 300" fill="none" stroke="#e0cfa6" stroke-width="1.4"/>' for i in range(10)) if ivory else ''
    seam=f'<line x1="18" y1="200" x2="162" y2="200" stroke="#b9a274" stroke-width="2.4"/><text x="180" y="206" font-size="18" font-weight="800" fill="{INK}">seam</text>' if ivory else f'<path d="M30 40 q 20 -14 40 0" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/>'
    return f'<svg viewBox="0 0 260 360" width="100%"><rect x="18" y="10" width="144" height="330" rx="10" fill="{base}" stroke="#9aa9ae" stroke-width="2"/>{grain}{seam}<rect x="136" y="10" width="64" height="176" rx="8" fill="#1c2226"/></svg>'
def col(ivory,title,pts):
    return f'<div class="card" style="padding:18px 22px;display:grid;grid-template-columns:200px minmax(0,1fr);gap:18px;align-items:center"><div>{key(ivory)}</div><div><div style="font-size:28px;font-weight:800;color:{T if not ivory else "#8a6a2a"}">{title}</div>'+''.join(f'<div style="font-size:18px;{SER};line-height:1.4;padding:8px 0;border-top:1px solid {LINE};margin-top:6px">{p}</div>' for p in pts)+'</div></div>'
body='<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px">'+col(1,'Ivory',['A thin seam across the key, just in front of the black keys','Fine grain, like a fingerprint','Slightly uneven cream color','Clean with as little water as possible'])+col(0,'Plastic',['One smooth piece, no seam','No grain','Even white color all along the keyboard','Almost every piano from the last 40 years'])+'</div>'
imgs['ivory-vs-plastic-piano-keys']=(640,page(640,'Before you clean','Ivory or plastic piano keys? How to tell',body,'If you&#39;re still unsure, ask your technician at the next tuning'))

rows=[('High-gloss polyester','Mirror shine, &#8220;polished ebony&#8221;. Most modern pianos.','Dust, damp cloth, dry soft cloth. Fine restorer for haze.','Circles, rough cloths, wax'),
('Satin polyester','Soft, low sheen. Common on modern uprights.','Keep it clean: damp cloth, then dry.','Gloss polishes (they leave shiny patches)'),
('Lacquer','Older American pianos. Satin, semi-gloss or gloss.','Damp cloth, always in line with the sheen or grain.','Lemon oil, furniture polish, sprays'),
('Antique finishes','Shellac, French polish, old varnish.','Dust only. Test anything else on a hidden spot.','Water, polish, home refinishing')]
th=f'style="text-align:left;font-size:15px;letter-spacing:.1em;color:{MU};padding:12px 14px;border-bottom:2px solid {LINE}"'
tr=''.join(f'<tr><td style="padding:16px 14px;border-top:1px solid {LINE};font-size:21px;font-weight:800;width:22%">{a}</td><td style="padding:16px 14px;border-top:1px solid {LINE};font-size:17px;{SER};line-height:1.38">{b}</td><td style="padding:16px 14px;border-top:1px solid {LINE};font-size:17px;line-height:1.38;color:{G};font-weight:700">{c}</td><td style="padding:16px 14px;border-top:1px solid {LINE};font-size:17px;line-height:1.38;color:{R};font-weight:700">{d}</td></tr>' for a,b,c,d in rows)
body=f'<div class="card" style="padding:8px 12px"><table style="width:100%;border-collapse:collapse"><tr><th {th}>FINISH</th><th {th}>HOW TO RECOGNIZE IT</th><th {th}>CLEAN WITH</th><th {th}>AVOID</th></tr>{tr}</table></div>'
imgs['piano-finish-cleaning-guide']=(720,page(720,'The case','How to clean a piano by finish type',body,'Based on Piano Technicians Guild guidance'))

def bad(x,y): return f'<g transform="translate({x-17} {y-17})">{ic(0)}</g>'
room=f'''<svg viewBox="0 0 700 520" width="100%">
<rect x="20" y="20" width="660" height="480" rx="6" fill="#fbfaf6" stroke="{INK}" stroke-width="8"/>
<rect x="160" y="12" width="200" height="16" fill="#cfe5ee" stroke="{INK}" stroke-width="3"/><text x="260" y="58" text-anchor="middle" font-size="18" font-weight="800" fill="{MU}">window</text>
<circle cx="120" cy="-6" r="0"/><path d="M180 30 L130 150 L390 150 L340 30z" fill="{A}" opacity=".22"/><text x="260" y="122" text-anchor="middle" font-size="17" font-weight="800" fill="#a86f00">direct sun</text>
<rect x="12" y="200" width="16" height="120" fill="{R}" opacity=".85"/><text x="44" y="266" font-size="17" font-weight="800" fill="{MU}">heater</text>
<rect x="540" y="12" width="110" height="16" fill="#c9d3d7" stroke="{INK}" stroke-width="2"/><text x="595" y="56" text-anchor="middle" font-size="17" font-weight="800" fill="{MU}">AC vent</text>
<path d="M672 380 v100" stroke="#fbfaf6" stroke-width="12"/><path d="M672 380 a100 100 0 0 0 -100 100" fill="none" stroke="{MU}" stroke-width="2" stroke-dasharray="6 6"/><text x="560" y="372" text-anchor="middle" font-size="17" font-weight="800" fill="{MU}">outside door</text>
<rect x="150" y="424" width="300" height="64" rx="6" fill="{INK}"/><rect x="164" y="424" width="272" height="20" fill="#fff"/>{''.join(f'<line x1="{164+i*17}" y1="424" x2="{164+i*17}" y2="444" stroke="#9aa9ae"/>' for i in range(17))}
<text x="300" y="474" text-anchor="middle" font-size="19" font-weight="800" fill="#fff">piano on an inside wall</text>
<rect x="490" y="440" width="40" height="40" rx="20" fill="#fff" stroke="{T}" stroke-width="4"/><path d="M510 460 l10 -10" stroke="{T}" stroke-width="3"/><text x="510" y="420" text-anchor="middle" font-size="16" font-weight="800" fill="{T}">hygrometer</text>
{bad(400,80)}{bad(80,320)}{bad(640,80)}{bad(560,330)}
<g transform="translate(118 410)">{ic(1)}</g></svg>'''
tips=[('Inside wall','Exterior walls get colder and damper.'),('Out of direct sun','It fades the finish and heats the case.'),('Away from heaters and AC vents','Fast swings in temperature and humidity are the enemy.'),('Away from doors and windows you open','Drafts bring in outside air.'),('A hygrometer nearby','Aim for steady, moderate humidity.')]
tl=''.join(f'<div style="padding:12px 0;border-top:1px solid {LINE}"><b style="font-size:21px">{a}</b><div style="font-size:17px;{SER};line-height:1.38">{b}</div></div>' for a,b in tips)
body=f'<div style="display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:18px"><div class="card" style="padding:18px">{room}</div><div class="card" style="padding:8px 24px">{tl}</div></div>'
imgs['where-to-put-a-piano']=(780,page(780,'Placement','Where to put a piano in your home',body,'Spots to avoid follow Piano Technicians Guild guidance'))

sch=[('Weekly','#e2eef1',['Dust the case','Dust the keys']),('Monthly','#e2eef1',['Wipe the keys with a damp cloth','Dry them right away']),('Every season','#fff3d1',['Check the hygrometer','Adjust humidifier or dehumidifier']),('1&#8211;2&#215; a year','#fff3d1',['Professional tuning','Ask for a vacuum and a check-up']),('Every few years','#e7f3ea',['Regulation (even key feel)','Voicing (even tone)'])]
cols=''.join(f'<div class="card" style="padding:0;overflow:hidden"><div style="background:{c};padding:16px 18px;font-size:23px;font-weight:800">{t}</div><div style="padding:6px 18px 14px">'+''.join(f'<div style="display:flex;gap:10px;padding:10px 0;border-top:{"0" if j==0 else "1px solid "+LINE};font-size:18px;{SER};line-height:1.35">{ic(1,24)}<span>{x}</span></div>' for j,x in enumerate(items))+'</div></div>' for t,c,items in sch)
body=f'<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px">{cols}</div><div class="card" style="margin-top:16px;padding:16px 22px;font-size:18px;{SER};line-height:1.4"><b style="font-family:Schibsted Grotesk;color:{INK}">New piano?</b> Plan on three or four tunings in the first year while the strings settle. <b style="font-family:Schibsted Grotesk;color:{INK}">Digital piano?</b> No tuning ever: just dust, cover and wipe the keys.</div>'
imgs['piano-maintenance-schedule']=(620,page(620,'Routine','Piano maintenance schedule',body,'Tuning frequency based on Piano Buyer; your technician may suggest more'))

ft='''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@500;700;800&display=swap" rel="stylesheet"><style>*{margin:0;box-sizing:border-box}body{width:1200px;height:HHpx;background:radial-gradient(circle at 80% 20%,#2a5a6b,#10222a 72%);font-family:"Schibsted Grotesk",Arial,sans-serif;color:#fff;overflow:hidden;position:relative}</style></head><body>
<div style="position:absolute;left:64px;top:T1px;width:600px"><div style="font-size:22px;font-weight:800;letter-spacing:.16em;color:#f6b31e">A PIANO TEACHER&#39;S GUIDE</div><div style="font-size:84px;font-weight:800;line-height:.96;margin:12px 0 18px">How to Clean &amp; Care for a Piano</div><div style="font-size:27px;font-weight:500;line-height:1.3;color:#cfe3ea">Keys, case and care schedule, without damaging the finish</div>
<div style="display:flex;gap:10px;margin-top:24px;flex-wrap:wrap">TILES</div></div>
<div style="position:absolute;right:40px;top:T2px;width:500px">HERO</div>
<div style="position:absolute;left:64px;bottom:34px;font-size:20px;font-weight:800;letter-spacing:.14em;color:#8fd0a8">PIANOERS.COM</div></body></html>'''
w=white_seq('C4','D5'); kbs,KW=keyboard(w,0,0,52,260,stroke='#9aa9ae')
hero=f'''<svg viewBox="-30 -40 {KW+60} 400" width="100%"><rect x="-16" y="-16" width="{KW+32}" height="292" rx="18" fill="#0b1114"/>{kbs}
<rect x="144" y="0" width="72" height="260" rx="6" fill="#f6b31e" opacity=".28"/>
<g transform="rotate(-8 300 210)"><rect x="200" y="150" width="190" height="110" rx="18" fill="#2e6475" stroke="#86c6d6" stroke-width="4"/><path d="M220 180 h150 M220 205 h150 M220 230 h110" stroke="#86c6d6" stroke-width="4" stroke-linecap="round"/></g>
<line x1="180" y1="20" x2="180" y2="200" stroke="#f6b31e" stroke-width="9" stroke-linecap="round"/><polygon points="162,194 198,194 180,230" fill="#f6b31e"/>
</svg>'''
tiles=''.join(f'<span style="background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:8px 12px;font-size:19px;font-weight:700">{t}</span>' for t in ['Keys','Ivory','Case &amp; finish','Digital pianos','Schedule'])
ft=ft.replace('HERO',hero).replace('TILES',tiles)
imgs['how-to-clean-a-piano-featured']=(675,ft.replace('HH','675').replace('T1','110').replace('T2','40'))
imgs['how-to-clean-a-piano-social']=(630,ft.replace('HH','630').replace('T1','86').replace('T2','20'))
json.dump(imgs,open('imgs.json','w'))
