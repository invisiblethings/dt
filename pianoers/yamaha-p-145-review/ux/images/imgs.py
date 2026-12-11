import json
from page import page
imgs={}
T='#2e6475';A='#f6b31e';G='#2f9e5b';R='#c2412d';INK='#15191c';MU='#56666e';LINE='#d9e2e5'
SER='font-family:Lora,serif;color:#33424a'
CUT='file:///home/user/dt/pianoers/yamaha-p-145-review/ux/images/p145-cutout.png'
def ic(ok,s=30):
    c=G if ok else R
    p='<path d="M9 17l5 5 11-12" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>' if ok else '<path d="M11 11l12 12M23 11l-12 12" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>'
    return f'<svg width="{s}" height="{s}" viewBox="0 0 34 34" style="flex:none"><circle cx="17" cy="17" r="17" fill="{c}"/>{p}</svg>'
specs=[('88','weighted GHC keys','Graded: heavier bass, lighter treble'),('64','note polyphony','Plenty for beginners'),('CFIIIS','grand piano sound','+ 9 other voices'),('2&#215;7 W','speakers','Loud enough for a bedroom'),('24.5 lb','11.1 kg','Easy to move'),('USB','audio + MIDI','One cable to GarageBand'),('LP-5A','3-pedal unit','Optional'),('BT','Bluetooth audio','P-145BT only')]
tiles=''.join(f'<div class="card" style="padding:16px 18px"><div style="font-size:34px;font-weight:800;color:{T if k!="BT" else "#a86f00"};line-height:1">{a}</div><div style="font-size:18px;font-weight:800;margin-top:6px">{b}</div><div style="font-size:15px;{SER};margin-top:4px;line-height:1.35">{c}</div></div>' for k,(a,b,c) in enumerate(specs) for k in [a])
body=f'''<div style="display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:18px;align-items:center">
<div class="card" style="padding:22px;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(#fff,#f1f5f6)"><img src="{CUT}" style="width:100%;filter:drop-shadow(0 14px 14px rgb(0 0 0/.18))"><div style="margin-top:14px;font-size:24px;font-weight:800">Yamaha P-145 / P-145BT</div><div style="font-size:17px;{SER};margin-top:4px">Same piano. The BT adds Bluetooth audio.</div></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">{tiles}</div></div>'''
imgs['yamaha-p-145-specs-at-a-glance']=(820,page(820,'Specs','Yamaha P-145 specs at a glance',body,'Runs on the included AC adaptor. No battery option.'))

same=['88 weighted GHC keys','CFIIIS grand piano sound','2&#215;7 W speakers','64-note polyphony','24.5 lb, 10.7&#8243; deep','USB audio + MIDI']
rows=''.join(f'<tr><td style="padding:11px 16px;border-top:1px solid {LINE};font-size:19px;font-weight:700">{x}</td><td style="padding:11px 16px;border-top:1px solid {LINE};text-align:center">{ic(1,26)}</td><td style="padding:11px 16px;border-top:1px solid {LINE};text-align:center">{ic(1,26)}</td></tr>' for x in same)
rows+=f'<tr style="background:#fff3d1"><td style="padding:14px 16px;font-size:21px;font-weight:800">Bluetooth audio from your phone</td><td style="padding:14px 16px;text-align:center">{ic(0,30)}</td><td style="padding:14px 16px;text-align:center">{ic(1,30)}</td></tr>'
th=f'style="padding:14px 16px;font-size:22px;font-weight:800;text-align:center"'
body=f'''<div style="display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr);gap:18px;align-items:start">
<div class="card" style="padding:6px 8px;overflow:hidden"><table style="width:100%;border-collapse:collapse"><tr><th style="text-align:left;padding:14px 16px;font-size:15px;letter-spacing:.1em;color:{MU}">FEATURE</th><th {th}>P-145</th><th {th}>P-145BT</th></tr>{rows}</table></div>
<div style="display:flex;flex-direction:column;gap:14px"><div class="card" style="padding:20px 22px;background:{T};border-color:{T};color:#fff"><div style="font-size:15px;font-weight:800;letter-spacing:.12em;color:#cfe3ea">BUYING NEW?</div><div style="font-size:32px;font-weight:800;line-height:1.1;margin-top:6px">Get the P-145BT</div><div style="font-size:17px;line-height:1.4;margin-top:8px;color:#e2eef1">Yamaha USA now lists only the BT version.</div></div>
<div class="card" style="padding:16px 20px;font-size:16px;{SER};line-height:1.45"><b style="font-family:Schibsted Grotesk;color:{INK}">Good to know:</b> it&#39;s Bluetooth <i>audio</i>. Smart Pianist still connects with a USB cable.</div></div></div>'''
imgs['yamaha-p-145-vs-p-145bt']=(700,page(700,'P-145 vs P-145BT','One difference, and it&#39;s the one you&#39;ll use daily',body,'Keys, sound, speakers and weight are identical'))

yes=[('Total beginners','who want forgiving, quiet keys'),('Adults returning to piano','no childish lights or 600 sounds'),('Small apartments and dorms','24.5 lb, easy to move'),('Headphone practice and play-along','the P-145BT shines here')]
no=[('You need battery power','it runs on the AC adaptor only'),('You play to a big room','the speakers are good, not amazing'),('You want the heaviest &#8220;acoustic&#8221; feel','try the Roland FP-10')]
li=lambda xs,ok:''.join(f'<div style="display:flex;gap:14px;padding:12px 0;border-top:1px solid {LINE}">{ic(ok)}<div><b style="font-size:21px">{a}</b><div style="font-size:17px;{SER};line-height:1.38">{b}</div></div></div>' for a,b in xs)
body=f'''<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px">
<div class="card" style="padding:18px 24px 8px"><div style="font-size:22px;font-weight:800;color:{G};letter-spacing:.06em">GREAT FIT IF</div>{li(yes,1)}</div>
<div class="card" style="padding:18px 24px 8px"><div style="font-size:22px;font-weight:800;color:{R};letter-spacing:.06em">LOOK ELSEWHERE IF</div>{li(no,0)}</div></div>'''
imgs['is-the-yamaha-p-145-right-for-you']=(700,page(700,'Who it&#39;s for','Is the Yamaha P-145 right for you?',body,'Based on this review&#39;s &#8220;Best for&#8221; and &#8220;Downsides&#8221; sections'))
json.dump(imgs,open('imgs.json','w'))
