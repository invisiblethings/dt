import re, json, html as H
from PIL import Image
Y='2026/12'; B='https://pianoers.com/content/images'
def fig(name,alt,cap):
    w,h=Image.open(f'images/{name}.webp').size
    return (f'<figure class="kg-card kg-image-card kg-card-hascaption"><img src="{B}/{Y}/{name}.webp" class="kg-image" alt="{alt}" loading="lazy" width="{w}" height="{h}" '
            f'srcset="{B}/size/w600/{Y}/{name}.webp 600w, {B}/size/w1000/{Y}/{name}.webp 1000w, {B}/size/w1600/{Y}/{name}.webp 1600w, {B}/{Y}/{name}.webp {w}w" sizes="(min-width: 720px) 720px, 100vw">'
            f'<figcaption><span>{cap}</span></figcaption></figure>')
html=open('article.src.html').read()
html=re.sub(r'\{\{fig:([^|]+)\|([^|]+)\|([^}]+)\}\}',lambda m:fig(m[1],m[2],m[3]),html)
html=re.sub(r'\n\s*\n','\n',html).strip()+'\n'
assert '<!--' not in html and '{{' not in html
open('article.html','w').write(html)
st=lambda t:H.unescape(re.sub(r'<[^>]+>','',t)).strip()
faq=html.split('id="faq"')[1]
qs=re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>',faq,flags=re.S)
steps=re.findall(r'<h3 id="step-\d">\d\. (.*?)</h3>\s*<p>(.*?)</p>',html,flags=re.S)
url='https://pianoers.com/how-to-clean-and-maintain-your-piano/'
howto={"@context":"https://schema.org","@type":"HowTo","name":"How to clean piano keys","description":"Clean the keys of an acoustic or digital piano safely with a damp cloth and mild soap.",
 "image":f"{B}/{Y}/how-to-clean-piano-keys.webp","totalTime":"PT15M",
 "supply":[{"@type":"HowToSupply","name":n} for n in ["Warm water","Mild dish soap"]],
 "tool":[{"@type":"HowToTool","name":n} for n in ["Two or three soft cotton cloths","Feather duster"]],
 "step":[{"@type":"HowToStep","position":i+1,"name":st(a),"text":st(b),"url":f"{url}#step-{i+1}"} for i,(a,b) in enumerate(steps)]}
faqld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":st(q),"acceptedAnswer":{"@type":"Answer","text":st(x)}} for q,x in qs]}
open('code-injection-header.html','w').write('<script type="application/ld+json">\n'+json.dumps(howto,ensure_ascii=False,indent=1)+'\n</script>\n<script type="application/ld+json">\n'+json.dumps(faqld,ensure_ascii=False,indent=1)+'\n</script>\n')
txt=re.sub(r'<[^>]+>',' ',html)
print('words',len(txt.split()),'internal',len(re.findall(r'href="/[a-z0-9]',html)),'figs',html.count('kg-image-card'),'faqs',len(qs),'steps',len(steps))
