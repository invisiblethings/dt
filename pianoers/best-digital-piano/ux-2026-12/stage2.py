import re, html as H
c=open('stage1.html').read()
def fig_span(key):
    k=c.find(key); s=c.rfind('<figure',0,k); e=c.find('</figure>',k)+9; return s,e
def cut(s,e,new):
    global c; c=c[:s]+new+c[e:]

# Amazon / store link per pick
buy={}
for m in re.finditer(r'<section class="pz-pick[^"]*" id="([^"]+)"',c):
    j=c.find('pz-btn-buy',m.start()); a=c.rfind('<a ',0,j); e=c.find('</a>',j)+4
    buy[m.group(1)]=c[a:e]
ul_s=c.find('<ul>',c.find('id="under-500"')); ul_e=c.find('</ul>',ul_s)+5
ul=c[ul_s:ul_e]
items=re.findall(r'<li>(.*?)</li>',ul,re.S)
beg=[]
for it in items:
    name=re.search(r'<strong>(.*?):</strong>',it).group(1)
    a=re.search(r'<a class="pz-btn[^>]*>.*?</a>',it,re.S).group(0)
    text=re.sub(r'<div class="pz-buy">.*$','',it,flags=re.S)
    text=re.sub(r'^<strong>.*?</strong>\s*','',text).strip()
    beg.append((name,text,a))
    buy[{'Yamaha P-145BT':'p145','Roland FP-10':'fp10','Kawai ES60':'es60'}[name]]=a

def btn(a,label=None):
    a=re.sub(r'class="[^"]*"','class="pz-btn pz-btn-buy"',a,1)
    if label: a=re.sub(r'>[^<]*</a>',f'>{label}</a>',a)
    return a

# --- 1. quick picker replaces the two summary images
s1,_=fig_span('best-digital-piano-by-budget'); _,e2=fig_span('which-digital-piano-should-i-buy')
cols=[('Just starting out','bdp-g',[('Yamaha P-145BT','The safest first piano.','#yamaha-p-145bt'),('Roland FP-10','Best key feel at the price.','#roland-fp-10'),('Kawai ES60','Best piano sound at the price.','#kawai-es60')]),
('Want one that lasts','bdp-b',[('Roland FP-30X','My pick for most people.','#roland-fp-30x'),('Kawai ES920','For intermediate to advanced players.','#kawai-es920'),('Roland FP-90X','The best portable, with the best speakers.','#roland-fp-90x')]),
('It stays at home','bdp-t',[('Kawai KDP120','A real console under $2,000.','#kawai-kdp120'),('Yamaha CLP-835','The sweet spot of the Clavinova range.','#yamaha-clp-835'),('Yamaha CLP-885','If budget is no object.','#yamaha-clp-885')])]
pick='<div class="bdp-picker" id="which-should-you-buy"><p class="bdp-picker-title">Which digital piano should you buy?</p><div class="bdp-picker-cols">'
for t,cl,its in cols:
    pick+=f'<div class="bdp-picker-col"><p class="bdp-picker-q {cl}">{t}</p>'+''.join(f'<a class="bdp-picker-item" href="{h}"><b>{n}</b><span>{d}</span></a>' for n,d,h in its)+'</div>'
pick+='</div><p class="bdp-picker-foot"><b>Short on space?</b> <a href="#casio-px-s1100">Casio PX-S1100</a>: about 9 inches deep and 24.7 lb (11.2 kg).</p></div>\n'
cut(s1,e2,pick)

# --- 2. comparison table -> responsive list
ts=c.find('<div class="pz-table-wrap">',c.find('id="comparison"')); te=c.find('</table></div>',ts)+14
rows=re.findall(r'<tr>(.*?)</tr>',c[ts:te],re.S)[1:]
idmap={'Yamaha P-145BT':'p145','Roland FP-10':'fp10','Kawai ES60':'es60'}
out='<div class="bdp-cmp" role="table" aria-label="Best digital pianos compared"><div class="bdp-cmp-row bdp-cmp-head" role="row"><span role="columnheader">Model</span><span role="columnheader">Price</span><span role="columnheader">Key action</span><span role="columnheader">Weight</span><span role="columnheader"><span class="pz-visually-hidden">Buy</span></span></div>'
for r in rows:
    td=re.findall(r'<td>(.*?)</td>',r,re.S)
    href=re.search(r'href="([^"]+)"',td[0]).group(1); name=re.sub('<[^>]+>','',td[0]).strip()
    pid=idmap.get(name,href.lstrip('#'))
    if href=='#under-500': href='#'+re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-')
    w=td[5]
    m=re.match(r'([\d.]+) kg',w)
    if m: kg=float(m.group(1)); w=f'{kg*2.20462:.1f} lb'.replace('.0 lb',' lb')+f' <small>({m.group(1)} kg)</small>'
    b=buy.get(pid)
    lab=('Price on Amazon' if 'link.amazon' in b else re.search(r'>([^<]*)</a>',b).group(1).replace('Check current price at','At')) if b else ''
    bb=re.sub(r'>[^<]*</a>',f'>{lab} &#8250;</a>',re.sub(r'class="[^"]*"','class="bdp-go"',b,1)) if b else ''
    out+=(f'<div class="bdp-cmp-row" role="row"><span role="cell" class="bdp-cmp-name"><a href="{href}">{name}</a><small>{td[6]}</small></span>'
          f'<span role="cell" data-l="Price">{td[1]}</span><span role="cell" data-l="Action">{td[2]}</span>'
          f'<span role="cell" data-l="Weight">{w}</span><span role="cell" class="bdp-cmp-buy">{bb}</span></div>')
out+='</div>'
cut(ts,te,out)
c=c.replace('Every model on this page side by side. Click a column heading to sort the table.','Every model on this page side by side. Tap a name to jump to my verdict.')

# --- 3. beginner list + gallery -> cards
ul_s=c.find('<ul>',c.find('id="under-500"')); ul_e=c.find('</ul>',ul_s)+5
gs,ge=fig_span('kg-gallery')
imgs=re.findall(r'<img src="([^"]+)"[^>]*alt="([^"]*)"',c[gs:ge])
cards='<div class="bdp-beg">'
for (name,text,a),(src,alt) in zip(beg,imgs):
    cards+=f'<div class="bdp-beg-card" id="{re.sub(r"[^a-z0-9]+","-",name.lower()).strip("-")}"><img src="{src.replace("/content/images/","/content/images/size/w600/")}" alt="{alt}" width="1024" height="1024" loading="lazy"><p class="bdp-beg-name">{name}</p><p class="bdp-beg-text">{text[:1].upper()+text[1:]}</p>{btn(a,"Check price on Amazon")}</div>'
cards+='</div>'
assert ul_e<gs
c=c[:ul_s]+cards+c[ul_e:gs]+c[ge:]

# --- 4. key actions image -> table
s,e=fig_span('digital-piano-weighted-key-actions')
acts=[('Yamaha','GHC (Graded Hammer Compact)','P-145BT, P-225','Entry'),('Yamaha','GrandTouch-S','CLP-835 (plastic keys), CLP-845 (wooden keys)','Step up'),('Yamaha','GrandTouch','CLP-885: the top Clavinova action','Flagship'),
('Roland','PHA-4 Standard','FP-10, FP-30X: escapement, Ivory Feel keytops','Entry'),('Roland','PHA-50','FP-90X: wood and plastic hybrid, escapement','Flagship'),
('Kawai','Responsive Hammer Lite (RHL)','ES60','Entry'),('Kawai','Responsive Hammer Compact (RHC / RHC II)','ES120, KDP120','Entry'),('Kawai','Responsive Hammer III (RHIII)','ES920, CN301: triple sensor, counterweights, let-off','Step up'),
('Casio','Smart Scaled Hammer Action','<a href="https://pianoers.com/best-digital-piano/#casio-px-s1100">PX-S1100</a>, <a href="https://link.amazon/B07BbDaDx" rel="sponsored nofollow noopener" target="_blank">PX-S3100</a>','Entry')]
lvl={'Entry':'bdp-lv-e','Step up':'bdp-lv-s','Flagship':'bdp-lv-f'}
tb='<div class="pz-table-wrap"><table class="bdp-acts"><thead><tr><th>Key action</th><th>Brand</th><th>In these models</th><th>Level</th></tr></thead><tbody>'+''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{m}</td><td><span class="bdp-lv {lvl[l]}">{l}</span></td></tr>' for b,a,m,l in acts)+'</tbody></table></div>'
cut(s,e,tb)

# --- 5. weights image -> bars
s,e=fig_span('portable-digital-piano-weights')
wts=[('Kawai ES60',11.0),('Yamaha P-145BT',11.1),('Casio PX-S1100',11.2),('Yamaha P-225',11.5),('Kawai ES120',12.0),('Roland FP-10',12.6),('Roland FP-30X',14.8),('Kawai ES920',17.0),('Roland FP-90X',23.6)]
bars='<div class="bdp-bars" aria-label="Portable digital piano weights">'+''.join(f'<div class="bdp-bar"><span class="bdp-bar-n">{n}</span><span class="bdp-bar-t"><i style="width:{kg/23.6*100:.0f}%"></i></span><span class="bdp-bar-v">{kg*2.20462:.1f} lb</span></div>' for n,kg in wts)+'<p class="bdp-bars-note">Body weight only, from the makers&#39; spec sheets. A stand adds 13 to 22 lb (6 to 10 kg).</p></div>'
cut(s,e,bars)

# --- 6. jump links after quick answer
i=c.find('<div class="pz-answer"'); 
from_end=None
d=0;k=i
while True:
    o=c.find('<div',k); en=c.find('</div>',k)
    if o!=-1 and o<en: d+=1;k=o+4
    else:
        d-=1;k=en+6
        if d==0: break
jump='<nav class="bdp-jump" aria-label="Jump to a section">'+''.join(f'<a href="#{h}">{t}</a>' for h,t in [('comparison','Compare all'),('under-500','Under $500'),('under-1000','Under $1,000'),('under-2500','Intermediate &amp; advanced'),('consoles','Home consoles'),('weighted-keys','Key actions'),('portable','Portable'),('brands','Brands'),('buying-guide','How to choose'),('faq','FAQ')])+'</nav>'
c=c[:k]+'\n'+jump+c[k:]

qa={'Roland FP-30X':'roland-fp-30x','Yamaha P-145BT':'yamaha-p-145bt','Roland FP-10':'roland-fp-10','Kawai ES920':'kawai-es920','Kawai KDP120':'kawai-kdp120','Yamaha CLP-835':'yamaha-clp-835'}
qs=c.find('<div class="pz-answer"'); qe=c.find('</div>',qs)
blk=c[qs:qe]
blk=blk.replace('For most people, the Roland FP-30X (under $700)','For most people, the <a href="#roland-fp-30x">Roland FP-30X</a> (under $700)')
for n,i in qa.items():
    if n!='Roland FP-30X': blk=blk.replace(f'<strong>{n}</strong>',f'<strong><a href="#{i}">{n}</a></strong>',1)
c=c[:qs]+blk+c[qe:]

c=c.replace('It weighs 13.5 kg (<a','It weighs 29.8 lb, or 13.5 kg (<a')
# --- 7. stage pianos: Amazon links
for name,code,txt in [('Roland RD-88','B03fuB9wF','Check the RD-88 price on Amazon'),('Kawai MP11SE','B0gEzUaoA','Check the MP11SE price on Amazon'),('Yamaha CP88','B0dn4opYO','Check the CP88 price on Amazon')]:
    href=f'https://link.amazon/{code}'
    a=f'<a href="{href}" rel="sponsored nofollow noopener" target="_blank">'
    k=c.find('<strong>'+name,c.find('id="stage"'))
    assert k>0,name
    c=c[:k]+'<strong>'+a+name+'</a>'+c[k+len('<strong>'+name):]

NORD='https://link.amazon/B0cLddxTp'
c=c.replace(' and the Nord Piano 6</strong>',f' and the <a href="{NORD}" rel="sponsored nofollow noopener" target="_blank">Nord Piano 6</a></strong>',1)

# --- 8. Dec 12 fixes on the live version
c=c.replace('Prices change every week, so I give approximate US price ranges and link to the current price in the US, Canada and Europe.','Prices change every week, so I give approximate US price ranges and link to the current price.')
c=c.replace('Some buttons are affiliate links (marked below), which never change what I recommend.','Buttons to Amazon are affiliate links, which never change what I recommend.')
c=c.replace('href="https://link.amazon/B08WTSQ0x" rel="nofollow noopener"','href="https://link.amazon/B08WTSQ0x" rel="sponsored nofollow noopener"')
c=c.replace('Under $2,000 Mainly sold in North America.','Under $2,000 · Mainly sold in North America.')
c=re.sub(r'<p><em>Buttons to Amazon are affiliate links:.*?</em></p>\s*','',c,flags=re.S)

# --- 9. Dec 13: correct Roland FP-10 link and price wording
c=c.replace('https://link.amazon/B0giERnjS','https://link.amazon/B0669Sidg')
c=c.replace('(both under $500).','(both around $500).')
c=c.replace('The Yamaha P-145BT or the Roland FP-10, both under $500.','The Yamaha P-145BT or the Roland FP-10, both around $500.')
c=c.replace('<a href="#roland-fp-10">Roland FP-10</a><small>Best feel on a budget</small></span><span role="cell" data-l="Price">Under $500</span>','<a href="#roland-fp-10">Roland FP-10</a><small>Best feel on a budget</small></span><span role="cell" data-l="Price">$420–$550</span>')
c=c.replace('<a href="#yamaha-p-145bt">Yamaha P-145BT</a><small>Beginners</small></span><span role="cell" data-l="Price">Under $500</span>','<a href="#yamaha-p-145bt">Yamaha P-145BT</a><small>Beginners</small></span><span role="cell" data-l="Price">$500–$530</span>')

# --- 10. Dec 13: one Amazon link per piano across the site, ES60 price as on Best Beginner Pianos
c=c.replace('https://link.amazon/B0fJSoW3q','https://link.amazon/B03YWGgFD')
c=c.replace('https://link.amazon/B01zO1iLv','https://link.amazon/B0iYSOiJW')
c=c.replace('https://link.amazon/B08qh5Q8f','https://amzn.to/4fE3MKP')
c=c.replace('<a href="#kawai-es60">Kawai ES60</a><small>Best sound on a budget</small></span><span role="cell" data-l="Price">Around $500</span>','<a href="#kawai-es60">Kawai ES60</a><small>Best sound on a budget</small></span><span role="cell" data-l="Price">$450–$550</span>')
CSS='''<style>
.bdp-jump{display:flex;flex-wrap:wrap;gap:8px;margin:1.4em 0}
.bdp-jump a{padding:7px 13px;border:1px solid var(--line,#d9e2e5);border-radius:999px;font-size:.86rem;font-weight:700;text-decoration:none;color:var(--ink,#15191c);background:var(--surface,#fff)}
.bdp-jump a:hover{border-color:var(--teal,#2e6475);color:var(--teal,#2e6475)}
.bdp-picker{margin:1.6em 0;padding:18px;border-radius:16px;background:var(--teal-soft,#e2eef1)}
.bdp-picker-title{margin:0 0 12px!important;font-weight:800;font-size:1.15rem}
.bdp-picker-cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.bdp-picker-col{display:flex;flex-direction:column;gap:8px}
.bdp-picker-q{margin:0!important;padding:8px 10px;border-radius:10px;color:#fff;font-weight:800;font-size:.9rem;text-align:center}
.bdp-g{background:#2f9e5b}.bdp-b{background:#3b6fd1}.bdp-t{background:#2e6475}
.bdp-picker-item{display:block;padding:10px 12px;border-radius:10px;background:var(--surface,#fff);text-decoration:none;color:var(--ink,#15191c);border:1px solid var(--line,#d9e2e5)}
.bdp-picker-item:hover{border-color:var(--teal,#2e6475)}
.bdp-picker-item b{display:block;font-size:.98rem}
.bdp-picker-item span{display:block;font-size:.85rem;opacity:.8;margin-top:2px}
.bdp-picker-foot{margin:12px 0 0!important;font-size:.92rem}
.bdp-cmp{margin:1.2em 0;border:1px solid var(--line,#d9e2e5);border-radius:14px;overflow:hidden;font-size:.9rem}
.bdp-cmp-row{display:grid;grid-template-columns:1.7fr .9fr 1.4fr .9fr 1.1fr;gap:10px;align-items:center;padding:12px 14px;border-top:1px solid var(--line,#d9e2e5)}
.bdp-beg-card,.pz-pick{scroll-margin-top:90px}
.bdp-cmp-head{border-top:0;background:var(--teal-soft,#e2eef1);font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.bdp-cmp-name a{font-weight:800}
.bdp-cmp-name small{display:block;opacity:.75;margin-top:2px}
.bdp-cmp small{font-size:.78rem}
.bdp-go{display:block;padding:9px 10px;border-radius:10px;background:#f6b31e!important;color:#1b1400!important;border:0!important;font-weight:800;font-size:.82rem;text-align:center;text-decoration:none;white-space:nowrap;box-shadow:0 2px 0 #c88f0f}
.bdp-go:hover{background:#ffc53d!important}
.bdp-cmp span[data-l="Weight"] small{display:block;opacity:.7}
.bdp-beg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:1.4em 0}
.bdp-beg-card{display:flex;flex-direction:column;padding:12px;border:1px solid var(--line,#d9e2e5);border-radius:14px;background:var(--surface,#fff)}
.bdp-beg-card img{width:100%;height:auto;border-radius:10px;margin:0 0 10px}
.bdp-beg-name{margin:0 0 4px!important;font-weight:800;font-size:1.05rem}
.bdp-beg-text{margin:0 0 12px!important;font-size:.9rem;line-height:1.45;flex:1}
.bdp-beg-card .pz-btn{text-align:center}
.bdp-lv{display:inline-block;padding:2px 9px;border-radius:999px;font-size:.78rem;font-weight:800;white-space:nowrap}
.bdp-lv-e{background:#dcfce7;color:#166534}.bdp-lv-s{background:#fef3c7;color:#92400e}.bdp-lv-f{background:#fee2e2;color:#b91c1c}
.bdp-bars{margin:1.4em 0;padding:16px;border:1px solid var(--line,#d9e2e5);border-radius:14px}
.bdp-bar{display:grid;grid-template-columns:130px 1fr 64px;gap:10px;align-items:center;margin:6px 0;font-size:.88rem}
.bdp-bar-n{font-weight:700}
.bdp-bar-t{height:12px;border-radius:999px;background:var(--line,#e5ecee);overflow:hidden}
.bdp-bar-t i{display:block;height:100%;border-radius:999px;background:var(--teal,#2e6475)}
.bdp-bar-v{text-align:right;font-weight:700}
.bdp-bars-note{margin:10px 0 0!important;font-size:.8rem;opacity:.75}
@media (max-width:720px){
.bdp-picker-cols,.bdp-beg{grid-template-columns:1fr}
.bdp-beg-card{display:grid;grid-template-columns:96px 1fr;gap:4px 12px;align-items:start}
.bdp-beg-card img{grid-row:span 2;margin:0}
.bdp-beg-card .pz-btn{grid-column:1/-1;margin-top:6px}
.bdp-cmp-head{display:none}
.bdp-cmp-row{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px 10px;padding:12px}
.bdp-cmp-row span[data-l]{font-size:.84rem}
.bdp-cmp-name{grid-column:1/-1;font-size:1rem}
.bdp-cmp-row span[data-l]::before{content:attr(data-l);display:block;font-size:.68rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;opacity:.6}
.bdp-cmp-buy{grid-column:1/-1}
.bdp-bar{grid-template-columns:110px 1fr 58px}
}
</style>
'''
c=CSS+c
open('article.html','w').write('<!--kg-card-begin: html-->\n'+c.strip()+'\n<!--kg-card-end: html-->\n')
t=re.sub(r'<style.*?</style>','',c,flags=re.S)
print('amazon',c.count('link.amazon'),'figures',c.count('<figure'),'thomann',c.lower().count('thomann')+c.count('piano.al'))
