import json
from page import page
imgs={}
T='#2e6475';A='#f6b31e';G='#2f9e5b';R='#c2412d';INK='#15191c';MU='#56666e';LINE='#d9e2e5'
SER='font-family:Lora,serif;color:#33424a'
def ic(ok,s=30):
    c=G if ok else R
    p='<path d="M9 17l5 5 11-12" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>' if ok else '<path d="M11 11l12 12M23 11l-12 12" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>'
    return f'<svg width="{s}" height="{s}" viewBox="0 0 34 34" style="flex:none"><circle cx="17" cy="17" r="17" fill="{c}"/>{p}</svg>'
facts=[('Price','$47 a month or $470 a year'),('Levels','Beginner to advanced'),('Music','Classical repertoire'),('Approach','Russian piano school'),('Teacher','Ilinca Vartic, concert pianist'),('Trial / refunds','No trial, no refunds, 50+ free samples')]
fl=''.join(f'<div style="display:grid;grid-template-columns:190px minmax(0,1fr);padding:12px 0;border-top:1px solid {LINE}"><span style="font-size:16px;font-weight:800;letter-spacing:.08em;color:{MU};text-transform:uppercase">{a}</span><span style="font-size:21px;font-weight:700">{b}</span></div>' for a,b in facts)
good=['Adults serious about classical piano','Returning players rebuilding technique','Self-taught players stuck on a plateau']
bad=['Pop songs, chords or improvising','Young children','Quick, game-like lessons']
li=lambda xs,ok:''.join(f'<div style="display:flex;gap:10px;padding:8px 0;font-size:18px;{SER};line-height:1.35">{ic(ok,26)}<span>{x}</span></div>' for x in xs)
body=f'''<div style="display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:18px;align-items:start">
<div class="card" style="padding:14px 26px 6px">{fl}</div>
<div style="display:flex;flex-direction:column;gap:14px"><div class="card" style="padding:18px 22px;background:{T};border-color:{T};color:#fff"><div style="font-size:15px;font-weight:800;letter-spacing:.12em;color:#cfe3ea">VERDICT</div><div style="font-size:30px;font-weight:800;line-height:1.12;margin-top:6px">Excellent for serious classical learners</div></div>
<div class="card" style="padding:14px 20px"><div style="font-size:19px;font-weight:800;color:{G}">Best for</div>{li(good,1)}</div>
<div class="card" style="padding:14px 20px"><div style="font-size:19px;font-weight:800;color:{R}">Not for</div>{li(bad,0)}</div></div></div>'''
imgs['piano-career-academy-review-at-a-glance']=(860,page(860,'At a glance','Piano Career Academy review',body,'Prices and terms checked on pianocareeracademy.com, December 2026'))
inc=[('Tutorial library','Close to 1,000 videos on pieces, technique and practice, new ones weekly'),('Step-by-step courses','Beginner, Intermediate, Scale &amp; Arpeggio, Sight-Reading'),('Scores and charts','Downloadable sheet music and fingering charts'),('Teacher feedback','On recordings you submit'),('Community','Member concerts and email support')]
exc=[('Live 1-on-1 lessons','Not offered'),('Downloadable videos','Stream only, while you&#39;re a member'),('Free trial','None; watch the free samples instead'),('Refunds','None; cancel 2 days before renewal')]
row=lambda a,b,ok:f'<div style="display:flex;gap:14px;padding:12px 0;border-top:1px solid {LINE}">{ic(ok)}<div><b style="font-size:21px">{a}</b><div style="font-size:17px;{SER};line-height:1.38">{b}</div></div></div>'
body=f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px">
<div class="card" style="padding:18px 24px 8px"><div style="font-size:22px;font-weight:800;color:{G};letter-spacing:.06em">INCLUDED</div>{''.join(row(a,b,1) for a,b in inc)}</div>
<div class="card" style="padding:18px 24px 8px"><div style="font-size:22px;font-weight:800;color:{R};letter-spacing:.06em">NOT INCLUDED</div>{''.join(row(a,b,0) for a,b in exc)}</div></div>'''
imgs['piano-career-academy-whats-included']=(760,page(760,'Membership','What Piano Career Academy includes',body,'Both plans include the same things'))
alts=[('Serious classical technique','Piano Career Academy',T,'Video tutorials, Russian school, scores included'),('Reading and graded repertoire','Piano Marvel','#3b6fd1','Listens to you play and scores accuracy'),('Contemporary songs and chords','Pianote','#8a6a2a','Video lessons for modern styles'),('Adult beginner, chords first','Pianoforall','#a86f00','One-time price, play by chords quickly'),('Pop song tutorials','HDpiano','#7a8f96','Song-by-song lessons'),('Personal feedback every week','A live online teacher',G,'Closest to a conservatory lesson')]
cards=''.join(f'<div class="card" style="padding:18px 20px;border-top:6px solid {c}"><div style="font-size:15px;font-weight:800;letter-spacing:.1em;color:{MU};text-transform:uppercase">If you want</div><div style="font-size:21px;font-weight:800;margin:4px 0 10px;line-height:1.2">{g}</div><div style="font-size:26px;font-weight:800;color:{c}">{n}</div><div style="font-size:16px;{SER};line-height:1.35;margin-top:6px">{d}</div></div>' for g,n,c,d in alts)
body=f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{cards}</div>'
imgs['piano-career-academy-alternatives']=(720,page(720,'Alternatives','Piano Career Academy alternatives by goal',body,'Full comparisons in my best online piano lessons guide'))
json.dump(imgs,open('imgs.json','w'))
