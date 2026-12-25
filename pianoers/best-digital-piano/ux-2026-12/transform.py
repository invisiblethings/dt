import re, html as H
src=open('live-content-2026-12-08.html').read()
a=src.index('<!--kg-card-begin: html-->')+len('<!--kg-card-begin: html-->'); b=src.rindex('<!--kg-card-end: html-->')
c=src[a:b].strip()

def block_end(s,i):
    """index after the </div> that closes the <div at i"""
    d=0; k=i
    while True:
        o=s.find('<div',k); e=s.find('</div>',k)
        if o!=-1 and o<e: d+=1; k=o+4
        else:
            d-=1; k=e+6
            if d==0: return k

# 1. old split-button style block
c=re.sub(r'<style>\s*\.pz-buy-split.*?</style>\s*','',c,count=1,flags=re.S)

# 2. collapse every split buy block into a single-store pz-buy
amz={}
while '<div class="pz-buy pz-buy-split">' in c:
    i=c.index('<div class="pz-buy pz-buy-split">'); j=block_end(c,i); blk=c[i:j]
    anchors=[x for x in re.findall(r'<a [^>]*>.*?</a>',blk,re.S) if 'piano.al' not in x and 'thomann' not in x.lower()]
    note=re.search(r'<span class="pz-price-note">(.*?)</span>',blk,re.S)
    n=''
    if note:
        n=re.sub(r'\s*·?\s*In Europe, Thomann[^<]*','',note.group(1)).strip(' ·')
        n=n.replace(' ·','').strip()
    new='<div class="pz-buy">'+''.join(anchors)+(f'<span class="pz-price-note">{n}</span>' if n else '')+'</div>'
    c=c[:i]+new+c[j:]
assert 'piano.al' not in c, re.findall(r'.{80}piano\.al.{40}',c)

# 3. Thomann text
c=c.replace(' In Europe, Thomann stocks almost every model on this page and ships to most countries.','')
c=c.replace('Buttons to Amazon and Thomann are affiliate links','Buttons to Amazon are affiliate links')
c=re.sub(r'[^.>]*Thomann[^.<]*\.\s?','',c)
assert 'thomann' not in c.lower(), re.findall(r'.{80}[Tt]homann.{40}',c)

# 4. US spelling
for x,y in [('practise','practice'),('colours','colors'),('favourite','favorite')]: c=c.replace(x,y)

# 5. weights: lb first
c=re.sub(r'(\d+(?:\.\d+)?) kg \((\d+(?:\.\d+)?) lb\)',r'\2 lb (\1 kg)',c)
def lb(m):
    kg=float(m.group(1)); return f'{kg*2.20462:.1f} lb ({m.group(1)} kg)'.replace('.0 lb',' lb')
c=re.sub(r'(?<![\d.(])(\d+(?:\.\d+)?) kg(?! \()(?!</td>)',lb,c)
c=c.replace('more than 3 lb (3 kg)','more than 6.6 lb (3 kg)') if 'more than 3' in c else c

open('stage1.html','w').write(c)
print('ok', c.count('link.amazon'), 'amazon links')
