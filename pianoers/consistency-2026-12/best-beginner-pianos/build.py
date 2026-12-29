import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
h=open('live-page-2026-12-13.html').read()
body=re.search(r'<div class="gh-content pz-content">(.*?)<nav class="pz-readnext"',h,re.S).group(1)
cards=re.findall(r'<!--kg-card-begin: html-->.*?<!--kg-card-end: html-->',body,re.S)
assert len(cards)==11
def R(c,a,b,n=1):
    k=c.count(a); assert k==n,(a,k); return c.replace(a,b)
out=[]
for i,c in enumerate(cards,1):
    o=c
    if 'So you wanna learn piano' in c:
        c=R(c,'Last updated November 25, 2026. Prices checked October 6, 2026.','Last updated December 13, 2026.')
        c=R(c,'</a> (about $499) has','</a> (about $420–$550) has')
    if 'class="pz-finder"' in c:
        c=R(c,'Compact body and only 24 lbs.','Compact body and only 24.5 lb.')
    if '<caption>Approximate US street prices' in c:
        c=re.sub(r'<table style="[^"]*">','<table>',c)
        c=R(c,'Approximate US street prices, checked October 6, 2026. Prices change often.','Approximate US street prices. Prices change often.')
        for a,b in [('<td>~$500</td><td>88 weighted (GHC)</td><td>64</td><td>Audio</td><td>24 lbs</td>','<td>~$500–$530</td><td>88 weighted (GHC)</td><td>64</td><td>Audio</td><td>24.5 lb</td>'),
                    ('<td>23 lbs</td>','<td>23.2 lb</td>'),
                    ('<td>192</td><td>No</td><td>24 lbs</td>','<td>192</td><td>No</td><td>24.3 lb</td>'),
                    ('<td>~$499</td><td>88 weighted (PHA-4)</td><td>96</td><td>MIDI only</td><td>28 lbs</td>','<td>~$420–$550</td><td>88 weighted (PHA-4)</td><td>96</td><td>MIDI only</td><td>27.8 lb</td>'),
                    ('<td>120</td><td>No</td><td>25 lbs</td>','<td>120</td><td>No</td><td>25.1 lb</td>'),
                    ('<td>33 lbs</td>','<td>32.6 lb</td>'),
                    ('<td>Audio + MIDI (included adapter)</td><td>25 lbs</td>','<td>Audio + MIDI (included adapter)</td><td>24.7 lb</td>')]:
            c=R(c,a,b)
    pid=re.search(r'<section class="pz-pick" id="([^"]+)"',c)
    pid=pid.group(1) if pid else ''
    W={'1-yamaha-p-145bt':'24.5 lb','2-alesis-recital-pro':'23.2 lb','3-kawai-es60':'24.3 lb','4-roland-fp-10':'27.8 lb','6-roland-fp-30x-stretch-pick':'32.6 lb','7-casio-privia-px-s1100-stretch-pick':'24.7 lb'}
    if pid:
        c=re.sub(r', checked (Oct 6, 2026|Nov 2026)</span>','</span>',c)
        m=re.search(r'<dt>Weight</dt><dd>([^<]+)</dd>',c)
        if pid.startswith('5-'): c=R(c,'<dt>Weight</dt><dd>25 lbs</dd>','<dt>Weight</dt><dd>25.1 lb</dd>')
        elif pid in W and m: c=R(c,f'<dt>Weight</dt><dd>{m.group(1)}</dd>',f'<dt>Weight</dt><dd>{W[pid]}</dd>')
        elif pid not in W: raise SystemExit('unknown pick '+pid)
        if not m: print('no weight plate in',pid)
    if pid=='1-yamaha-p-145bt':
        c=R(c,'data-price="about $500"','data-price="about $500–$530"')
        c=R(c,'Street price about $500</span>','Street price about $500–$530 ($529.99 list)</span>')
        c=R(c,'https://amzn.to/4oClMcI','https://link.amazon/B03YWGgFD')
    if pid=='3-kawai-es60':
        c=R(c,'https://amzn.to/4bGtJJC','https://link.amazon/B02vkVv9n')
    if pid=='4-roland-fp-10':
        c=R(c,'data-price="about $499"','data-price="about $420–$550"')
        c=R(c,'Street price about $499</span>','Street price about $420–$550 ($549.99 list)</span>')
    if pid.startswith('7-'):
        c=R(c,'About 9 inches deep and 25 lbs','About 9 inches deep and 24.7 lb')
    out.append((i,pid,o,c))
os.makedirs('cards',exist_ok=True)
for f in os.listdir('cards'): os.remove('cards/'+f)
changed=[]
for i,pid,o,c in out:
    if o!=c:
        open(f'cards/card-{i:02d}.html','w').write(c); changed.append((i,pid))
print('changed',changed)
newbody=body
for i,pid,o,c in out: newbody=newbody.replace(o,c)
open('preview-body.html','w').write(newbody)
print('left lbs in cards:',sum(len(re.findall(r'\d lbs\b',c)) for *_,c in out))
