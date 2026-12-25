import re
from PIL import Image
Y='2026/12'; B='https://pianoers.com/content/images'
AMZ='https://link.amazon/B03YWGgFD'
def fig(name,alt,cap):
    w,h=Image.open(f'images/{name}.webp').size
    return (f'<figure class="kg-card kg-image-card kg-card-hascaption"><img src="{B}/{Y}/{name}.webp" class="kg-image" alt="{alt}" loading="lazy" width="{w}" height="{h}" '
            f'srcset="{B}/size/w600/{Y}/{name}.webp 600w, {B}/size/w1000/{Y}/{name}.webp 1000w, {B}/size/w1600/{Y}/{name}.webp 1600w, {B}/{Y}/{name}.webp {w}w" sizes="(min-width: 720px) 720px, 100vw">'
            f'<figcaption><span>{cap}</span></figcaption></figure>')
def yt(vid,title,cap):
    return (f'<figure class="kg-card kg-embed-card kg-card-hascaption pz-yt-card"><a class="pz-yt" href="https://www.youtube.com/watch?v={vid}" data-yt="{vid}" target="_blank" rel="noopener">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="Video: {title}" width="480" height="360" loading="lazy" decoding="async">'
            f'<span class="pz-yt-play" aria-hidden="true"></span><span class="pz-visually-hidden">Play video: {title} (YouTube)</span></a>'
            f'<figcaption><span>{cap}</span></figcaption></figure>')
def cta(t,s):
    return (f'<div class="p145-cta"><img src="{B}/size/w300/2025/05/Yamaha-P-145-Reviewed.jpg" alt="" width="1024" height="1024" loading="lazy">'
            f'<div class="p145-cta-text"><b>{t}</b><span>{s}</span></div>'
            f'<a class="pz-btn pz-btn-buy" href="{AMZ}" rel="sponsored nofollow noopener" target="_blank">Check the P-145BT price on Amazon</a></div>')
html=open('article.src.html').read()
html=re.sub(r'\{\{fig:([^|]+)\|([^|]+)\|([^}]+)\}\}',lambda m:fig(m[1],m[2],m[3]),html)
html=re.sub(r'\{\{yt:([^|]+)\|([^|]+)\|([^}]+)\}\}',lambda m:yt(m[1],m[2],m[3]),html)
html=re.sub(r'\{\{cta:([^|]+)\|([^}]+)\}\}',lambda m:cta(m[1],m[2]),html)
assert '{{' not in html
html=re.sub(r'\n\s*\n','\n',html).strip()+'\n'
open('article.html','w').write(html)
print('amazon links',html.count(AMZ),'figs',html.count('kg-image-card'))
import json, html as H
st=lambda t:H.unescape(re.sub(r'<[^>]+>','',t)).strip()
faq=html.split('id="yamaha-p-145-faq"')[1]
qs=re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>',faq,flags=re.S)
pros=[st(x) for x in re.findall(r'<li>(.*?)</li>',html.split('pz-pros')[1].split('</ul>')[0])]
cons=[st(x) for x in re.findall(r'<li>(.*?)</li>',html.split('pz-cons')[1].split('</ul>')[0])]
il=lambda xs:{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":x} for i,x in enumerate(xs)]}
prod={"@context":"https://schema.org","@type":"Product","name":"Yamaha P-145BT","brand":{"@type":"Brand","name":"Yamaha"},"model":"P-145BT",
 "image":["https://pianoers.com/content/images/2025/11/Yamaha-p-145-review-pianoers.jpg","https://pianoers.com/content/images/2025/11/Yamaha-p-145-testing.jpg","https://pianoers.com/content/images/2025/11/Yamaha-p-145-from-above.jpg"],
 "description":"88-key portable digital piano with Graded Hammer Compact (GHC) action, Yamaha CFIIIS grand piano sound, 10 voices, 64-note polyphony, 2 x 7 W speakers, USB audio and MIDI, and Bluetooth audio.",
 "review":{"@type":"Review","name":"Yamaha P-145 / P-145BT review","author":{"@type":"Person","@id":"https://pianoers.com/#richard-abraham","name":"Richard J. Abraham"},"publisher":{"@id":"https://pianoers.com/#organization"},
  "reviewBody":"The safe, no-drama king of beginner digital pianos: quiet, properly graded GHC keys, a clean CFIIIS grand piano sound and a 24.5 lb body. The P-145BT adds Bluetooth audio. My #1 pick for beginners.",
  "positiveNotes":il(pros),"negativeNotes":il(cons)}}
faqld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":st(q),"acceptedAnswer":{"@type":"Answer","text":st(x)}} for q,x in qs]}
open('code-injection-header.html','w').write(''.join('<script type="application/ld+json">\n'+json.dumps(o,ensure_ascii=False,indent=1)+'\n</script>\n' for o in (prod,faqld)))
print('faqs',len(qs),'pros',len(pros),'cons',len(cons))
