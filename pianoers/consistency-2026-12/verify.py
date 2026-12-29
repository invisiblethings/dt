import glob,os,json,re,sys
from playwright.sync_api import sync_playwright
SA='/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/siteaudit/pages/'
def swap_single(live, new):
    h=open(live).read()
    old=re.findall(r'<!--kg-card-begin: html-->.*?<!--kg-card-end: html-->',h,re.S)
    n=open(new).read(); n=re.search(r'<!--kg-card-begin: html-->.*<!--kg-card-end: html-->',n,re.S).group(0) if 'kg-card-begin' in n else n
    return h.replace(old[0],n)
def swap_body(live,newbody):
    h=open(live).read()
    b=re.search(r'(<div class="gh-content pz-content">)(.*?)(<nav class="pz-readnext")',h,re.S)
    return h[:b.start(2)]+open(newbody).read()+h[b.end(2):]
def swap_ci(h,ci):
    # replace post code injection ld+json (non-Organization) with file
    if not ci: return h
    head,rest=h.split('</head>',1)
    for blk in re.findall(r'<script type="application/ld\+json">.*?</script>',head,re.S):
        if any(t in blk for t in ['"FAQPage"','"ItemList"','"Product"']): head=head.replace(blk,'')
    return head+open(ci).read()+'</head>'+rest
jobs={
 'best-beginner-pianos': (swap_body(SA+'p9.html','best-beginner-pianos/preview-body.html'),None),
 'black-friday-piano-deals': (swap_single(SA+'p40.html','black-friday-piano-deals/article.html'),None),
 'yamaha-p-145-review': (swap_ci(swap_single(SA+'p2.html','yamaha-p-145-review/article.html'),'yamaha-p-145-review/code-injection-header.html'),None),
 'best-digital-piano': (swap_ci(swap_single(SA+'p1.html','../best-digital-piano/ux-2026-12/article.html'),'../best-digital-piano/ux-2026-12/code-injection-header.html'),None),
 'roland-fp-10-review': (swap_ci(swap_single(SA+'p8.html','../roland-fp-10-review/price-2026-12/article.html'),'../roland-fp-10-review/price-2026-12/code-injection-header.html'),None),
}
exe=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
res={}
with sync_playwright() as p:
    kw={'executable_path':exe,'args':['--ignore-certificate-errors']}
    if os.environ.get('HTTPS_PROXY'): kw['proxy']={'server':os.environ['HTTPS_PROXY']}
    b=p.chromium.launch(**kw)
    for name,(html,_) in jobs.items():
        for vw in [(1366,900),(390,844)]:
            ctx=b.new_context(viewport={'width':vw[0],'height':vw[1]},ignore_https_errors=True)
            pg=ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e)[:150]))
            url=f'https://pianoers.com/{name}/'
            pg.route(url,lambda r,req,h=html: r.fulfill(status=200,content_type='text/html; charset=utf-8',body=h))
            pg.goto(url,wait_until='networkidle',timeout=60000)
            pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,50))}}")
            pg.wait_for_timeout(1200)
            r=pg.evaluate("""()=>{const c=document.querySelector('.gh-content');const ids=new Set([...document.querySelectorAll('[id]')].map(e=>e.id));
             const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{return JSON.parse(s.textContent)['@type']}catch(e){return 'INVALID'}});
             const faq=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{return JSON.parse(s.textContent)}catch(e){return {}}}).find(d=>d['@type']=='FAQPage');
             const txt=c.innerText.replace(/\\s+/g,' ');
             return {buyTables:document.querySelectorAll('table.pz-table-buy').length,
              badAnchors:[...c.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(h=>h&&!ids.has(decodeURIComponent(h))),
              brokenImgs:[...c.querySelectorAll('img')].filter(i=>i.complete&&i.naturalWidth===0).length,
              toppicks:(document.querySelector('.pz-toppicks')||{}).innerText||'', buybar:(document.querySelector('#pz-buybar')||{}).innerText||'',
              amazon:[...c.querySelectorAll('a[href*="amzn.to"],a[href*="link.amazon"]')].map(a=>a.href+' |rel='+a.rel+' |'+a.innerText.trim().slice(0,40)),
              ld, faqMissing: faq? faq.mainEntity.filter(q=>!txt.includes(q.acceptedAnswer.text.slice(0,60).replace(/\\s+/g,' '))).map(q=>q.name):'nofaq',
              lbs:(txt.match(/\\d lbs\\b/g)||[]).length, overflow: document.documentElement.scrollWidth>window.innerWidth}}""")
            r['errors']=errs; res[f'{name}@{vw[0]}']=r
            if vw[0]==1366: pg.screenshot(path=f'/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/cons/{name}.png',full_page=False)
            ctx.close()
    b.close()
json.dump(res,open('/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/cons/verify.json','w'),indent=1)
for k,r in res.items():
    print('##',k,'| buyTables',r['buyTables'],'| badAnchors',r['badAnchors'],'| brokenImgs',r['brokenImgs'],'| JS',r['errors'],'| ld',r['ld'],'| faqMissing',r['faqMissing'],'| lbs',r['lbs'],'| overflow',r['overflow'])
    if '@1366' in k: print('   toppicks:',r['toppicks'][:300].replace('\n',' · ')); print('   buybar:',r['buybar'][:120].replace('\n',' · '))
