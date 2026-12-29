import re,html,json,sys
def faq_from_article(c,start_pat=r'<h2[^>]*id="faq"[^>]*>'):
    m=re.search(start_pat,c); seg=c[m.end():]
    seg=re.split(r'<h2\b|<!--kg-card-end',seg)[0]
    out=[]
    for q,body in re.findall(r'<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|$)',seg,re.S):
        txt=' '.join(html.unescape(re.sub(r'<[^>]+>','',p)).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>',body,re.S))
        out.append((re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',q))).strip(),re.sub(r'\s+',' ',txt).strip()))
    return out
def faq_from_schema(s):
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        d=json.loads(b)
        if d.get('@type')=='FAQPage':
            return [(q['name'],q['acceptedAnswer']['text']) for q in d['mainEntity']]
def faq_block(pairs):
    d={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in pairs]}
    return '<script type="application/ld+json">\n'+json.dumps(d,ensure_ascii=False,indent=2)+'\n</script>'
