import sys,glob
sys.argv=['x']; exec(open('make.py').read().split("if __name__ == '__main__':")[0])
from playwright.sync_api import sync_playwright
exe=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe)
    for nm,o,fn in DOCS:
        if not any(k in nm for k in ['treble-clef-notes-chart','bass-clef-notes-chart','treble-clef-flashcards']): continue
        open('/tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/d.html','w').write(doc(fn(),o,'letter'))
        pg=b.new_page(); pg.goto('file:///tmp/claude-0/-home-user-dt/264ebcbd-ccda-5595-866c-f65d1d0f3d43/scratchpad/d.html'); pg.wait_for_timeout(400)
        print(nm, pg.evaluate('''()=>[...document.querySelectorAll('.c')].map((c,i)=>{const r=c.getBoundingClientRect();
          return [...c.querySelectorAll('*')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&(q.bottom>r.bottom+1||q.right>r.right+1||q.left<r.left-1)}).slice(0,3).map(e=>{const q=e.getBoundingClientRect();return e.tagName+' '+(e.textContent||'').slice(0,12)+' b+'+Math.round(q.bottom-r.bottom)+' r+'+Math.round(q.right-r.right)+' l'+Math.round(q.left-r.left)})})'''))
