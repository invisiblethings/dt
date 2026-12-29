import json
from page import page
imgs={}
T='#2e6475';A='#f6b31e';G='#2f9e5b';R='#c2412d';INK='#15191c';MU='#56666e';LINE='#d9e2e5'
SER='font-family:Lora,serif;color:#33424a'
rows=[('Standard tuning',120,230,'most pay $150&#8211;200',T),('Pitch raise (add-on)',30,130,'on top of the tuning',A),('Neglected piano',175,300,'big pitch correction',A),('Voicing',100,500,'evens out the tone','#7a8f96'),('Minor regulation',200,550,'evens out the key feel','#7a8f96'),('Inspection of a used piano',50,200,'before you buy','#7a8f96'),('Broken string',20,80,'per string','#7a8f96')]
X0,W,MAX=330,660,600
sx=lambda v:X0+v/MAX*W
bars=''
for i,(n,a,b,note,c) in enumerate(rows):
    y=40+i*66
    bars+=f'<text x="0" y="{y+22}" font-size="21" font-weight="800" fill="{INK}">{n}</text><text x="0" y="{y+44}" font-size="15" fill="{MU}">{note}</text>'
    bars+=f'<rect x="{sx(a):.0f}" y="{y+6}" width="{sx(b)-sx(a):.0f}" height="30" rx="15" fill="{c}"/><text x="{sx(b)+12:.0f}" y="{y+28}" font-size="19" font-weight="800" fill="{INK}">${a}&#8211;${b}{"+" if "Neglected" in n else ""}</text>'
grid=''.join(f'<line x1="{sx(v):.0f}" y1="30" x2="{sx(v):.0f}" y2="{40+len(rows)*66}" stroke="{LINE}" stroke-width="1.5"/><text x="{sx(v):.0f}" y="{62+len(rows)*66}" text-anchor="middle" font-size="16" fill="{MU}">${v}</text>' for v in range(0,601,100))
body=f'<div class="card" style="padding:18px 26px"><svg viewBox="0 0 1110 {80+len(rows)*66}" width="100%">{grid}{bars}</svg></div>'
imgs['piano-tuning-cost']=(760,page(760,'Piano tuning cost','How much does piano tuning cost in the US?',body,'Source: ThePricer roundup of Thumbtack and HomeGuide data, Oct 2026. Get local quotes.'))

br=[('Yamaha','At least 4','At least 2'),('Kawai','At least 4','At least 2'),('Baldwin','4','At least 2'),('Pearl River','4','2'),('Samick','2 to 3','At least 2'),('Young Chang','2 to 4','At least 1'),('Steinway','3 to 4','3 to 4')]
th=f'style="text-align:left;font-size:15px;letter-spacing:.1em;color:{MU};padding:12px 16px;border-bottom:2px solid {LINE}"'
def pill(t,c): return f'<span style="display:inline-block;background:{c};border-radius:999px;padding:6px 14px;font-weight:800;font-size:19px">{t}</span>'
tr=''.join(f'<tr><td style="padding:12px 16px;border-top:1px solid {LINE};font-size:22px;font-weight:800">{b}</td><td style="padding:12px 16px;border-top:1px solid {LINE}">{pill(f,"#fff3d1")}</td><td style="padding:12px 16px;border-top:1px solid {LINE}">{pill(a,"#e2eef1")}</td></tr>' for b,f,a in br)
body=f'''<div style="display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.65fr);gap:18px"><div class="card" style="padding:8px 12px"><table style="width:100%;border-collapse:collapse"><tr><th {th}>MAKER</th><th {th}>FIRST YEAR</th><th {th}>EVERY YEAR AFTER</th></tr>{tr}</table></div>
<div style="display:flex;flex-direction:column;gap:14px"><div class="card" style="padding:20px 22px;background:{T};color:#fff;border-color:{T}"><div style="font-size:16px;font-weight:800;letter-spacing:.12em;color:#cfe3ea">RULE OF THUMB</div><div style="font-size:34px;font-weight:800;line-height:1.1;margin:8px 0">1&#8211;2 times a year</div><div style="font-size:18px;line-height:1.4;color:#e2eef1">About 4 times in a new piano&#39;s first year.</div></div>
<div class="card" style="padding:18px 22px"><div style="font-size:20px;font-weight:800">Tune more often if</div><div style="font-size:17px;{SER};line-height:1.5;margin-top:6px">it&#39;s played daily, used for lessons or performances, or the room has big seasonal swings.</div></div></div></div>'''
imgs['how-often-to-tune-a-piano']=(740,page(740,'How often','How often should a piano be tuned?',body,'Manufacturer guidance as collected by the Piano Technicians Guild'))

sg=[('Notes sound wavy','A single note wobbles or sounds &#8220;honky-tonk&#8221;.','<path d="M10 40 q10 -20 20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="#2e6475" stroke-width="6" stroke-linecap="round"/>'),
('Octaves clash','C and the C above it don&#39;t blend into one sound.','<rect x="14" y="10" width="24" height="60" rx="4" fill="#fff" stroke="#15191c" stroke-width="3"/><rect x="74" y="10" width="24" height="60" rx="4" fill="#fff" stroke="#15191c" stroke-width="3"/><path d="M26 -2 q30 -16 60 0" fill="none" stroke="#c2412d" stroke-width="4"/><text x="56" y="50" text-anchor="middle" font-size="26" font-weight="800" fill="#c2412d">&#8800;</text>'),
('Doesn&#39;t match recordings','Playing along with songs, apps or a violin sounds off.','<rect x="16" y="8" width="56" height="64" rx="10" fill="#15191c"/><circle cx="44" cy="44" r="12" fill="#f6b31e"/><text x="80" y="48" font-size="20" font-weight="800" fill="#c2412d">440?</text>'),
('Over a year since the last tuning','It has drifted, even if your ears got used to it.','<rect x="16" y="10" width="72" height="62" rx="8" fill="#fff" stroke="#15191c" stroke-width="3"/><rect x="16" y="10" width="72" height="16" fill="#2e6475"/><text x="52" y="60" text-anchor="middle" font-size="24" font-weight="800" fill="#15191c">12+</text>'),
('The piano was moved','Even to another room. Wait a few weeks, then tune.','<rect x="14" y="20" width="70" height="44" rx="6" fill="#15191c"/><circle cx="28" cy="70" r="7" fill="#9aa9ae"/><circle cx="72" cy="70" r="7" fill="#9aa9ae"/><path d="M92 42 h28 m-10 -10 l10 10 l-10 10" fill="none" stroke="#f6b31e" stroke-width="5" stroke-linecap="round"/>'),
('The seasons changed','Heating or AC switched on or off for the year.','<circle cx="34" cy="38" r="16" fill="#f6b31e"/><path d="M84 18 l0 44 M66 28 l36 24 M66 52 l36 -24" stroke="#2e6475" stroke-width="5" stroke-linecap="round"/>')]
cards=''.join(f'<div class="card" style="padding:18px 20px;display:flex;gap:16px;align-items:center"><svg viewBox="0 -14 130 96" width="120" style="flex:none">{svg}</svg><div><b style="font-size:22px;line-height:1.15">{a}</b><div style="font-size:17px;{SER};line-height:1.4;margin-top:4px">{b}</div></div></div>' for a,b,svg in sg)
body=f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px">{cards}</div><div class="card" style="margin-top:16px;padding:14px 22px;font-size:18px;{SER};line-height:1.4"><b style="font-family:Schibsted Grotesk;color:{INK}">Not a tuning problem:</b> sticky keys, uneven touch, buzzing or a squeaky pedal. Those need repair or regulation, so mention them when you book.</div>'
imgs['signs-your-piano-needs-tuning']=(760,page(760,'Signs','6 signs your piano needs tuning',body,'Two or more? Book a tuning.'))

cols=[('Tuning','Pitch','Turns the tuning pins to set each string&#39;s tension, so every note is at the right pitch and in tune with the others.','Once or twice a year',T,'#e2eef1'),
('Regulation','Touch','Adjusts the action: keys, hammers and dampers, so every key feels even and repeats well.','Every few years, as needed','#8a6a2a','#fff3d1'),
('Voicing','Tone','Adjusts the hammer felt so the tone is even, not too bright or too dull. Done after a fresh tuning.','Every 3 to 5 years',G,'#e7f3ea')]
cc=''.join(f'<div class="card" style="padding:0;overflow:hidden"><div style="background:{bg};padding:20px 22px"><div style="font-size:15px;font-weight:800;letter-spacing:.12em;color:{c}">FIXES THE {k.upper()}</div><div style="font-size:34px;font-weight:800;margin-top:4px">{n}</div></div><div style="padding:16px 22px"><div style="font-size:18px;{SER};line-height:1.45;min-height:108px">{d}</div><div style="margin-top:12px;padding-top:12px;border-top:1px solid {LINE};font-size:17px;font-weight:800;color:{c}">{f}</div></div></div>' for n,k,d,f,c,bg in cols)
body=f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{cc}</div><div class="card" style="margin-top:16px;padding:14px 22px;font-size:18px;{SER};line-height:1.4">Regulation and voicing <b style="font-family:Schibsted Grotesk;color:{INK}">aren&#39;t part of a normal tuning</b>. Ask for them when you book.</div>'
imgs['piano-tuning-regulation-voicing']=(620,page(620,'Three different jobs','Piano tuning vs regulation vs voicing',body,'Based on Piano Technicians Guild and Consumers&#39; Checkbook guidance'))
json.dump(imgs,open('imgs.json','w'))
