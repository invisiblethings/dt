import json, html, os, sys
sys.path.insert(0, '/home/user/dt/pianoers/consistency-2026-12')
OUT = 'paste'
FAQ = [
 ("How does the Piano Finder choose a piano?",
  "It asks six questions about who will play, your budget, where the piano will live, what matters most, how you'll learn and what else you need. Each piano on my shortlist has ratings for key feel, sound, speakers, quiet practice, weight, looks, apps and room to grow. The finder weighs those ratings by your answers and only picks a piano that fits your budget and level."),
 ("Is the Piano Finder free?",
  "Yes. There's no sign-up and no email, and it doesn't ask for anything personal. I only see anonymous totals, such as which pianos it recommends most."),
 ("Which pianos can it recommend?",
  "Only pianos I recommend on Pianoers: portable digital pianos from about $350, home consoles, and stage pianos for gigs and church. It doesn't include toy keyboards or pianos without weighted keys."),
 ("Do affiliate links change the result?",
  "No. Some buttons are Amazon affiliate links, so I may earn a small commission if you buy. The recommendation comes only from your answers and my ratings; the store link is added after the piano is chosen."),
 ("How much should a beginner spend on a digital piano?",
  "Plan on about $450 to $650 for a beginner piano with fully weighted keys, plus about $110 to $260 for a stand, bench and headphones. Under $450 you can still get 88 weighted keys, but the key feel and sound are a clear step down."),
 ("Should I buy a portable or a console digital piano?",
  "Pick a portable if you need to move it, have little space or want the most piano for the money. Pick a console if it will stay in one room and you want it to look like furniture, with a built-in stand and three pedals."),
]
def faq_html():
    out=['<h2 id="faq">Piano Finder FAQ</h2>']
    for q,a in FAQ: out.append(f'<h3>{html.escape(q)}</h3>\n<p>{html.escape(a)}</p>')
    return '\n'.join(out)

TABLE = [
 ("Complete beginner, adult", "Fully weighted 88 keys, a simple layout, headphone jack", "$450–$650"),
 ("Child starting lessons", "Weighted keys a teacher will approve, an app connection if they like games", "$450–$650"),
 ("Coming back after years", "The best key feel you can afford; you'll notice it most", "$650–$1,000"),
 ("Intermediate player", "A better action with escapement, stronger speakers, room to grow", "$1,000–$2,500"),
 ("Advanced player at home", "Wooden or hybrid keys and a console cabinet", "$2,500 and up"),
 ("Gigs, band or church", "A stage piano with line outputs; budget for an amp or PA", "$1,300 and up"),
 ("Tight budget", "88 weighted keys and a sustain pedal, nothing else", "Under $450"),
]
def table_html():
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in TABLE)
    return ('<table class="pz-pf-guide"><thead><tr><th>Your situation</th><th>What to look for</th><th>Typical budget</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>')

card = f'''<p><strong>Not sure which digital piano to buy?</strong> Answer six quick questions and I'll match you with one piano from my shortlist, plus two alternatives, the full setup cost and a learning app that fits. It takes about a minute, and there's no sign-up.</p>

<div class="pz-pf" data-piano-finder>
<p class="pz-pf-noscript">The Piano Finder needs JavaScript. You can still use my <a href="/best-beginner-pianos/">best beginner pianos</a> and <a href="/best-digital-piano/">best digital pianos</a> guides.</p>
</div>

<h2 id="how-it-works">How the Piano Finder works</h2>
<p>I've taught piano since 2001, and these are the same questions I ask students before they buy. Every piano in the finder is one I recommend on this site. Each has ratings for key feel, sound, speakers, quiet practice, weight, looks, apps and room to grow. Your answers decide which of those matter most, and the finder only picks a piano that fits your budget and level.</p>
<p>The finder doesn't pick by price or commission. If nothing fits your budget, it tells you so and shows the closest choice.</p>

<h2 id="quick-guide">Quick guide: what to buy for your situation</h2>
<p>If you'd rather skip the questions, start here.</p>
{table_html()}
<p>Add about $110 to $260 for a stand, bench and headphones if you're buying a portable piano. Consoles have the stand and three pedals built in.</p>
<p>For the full reviews, see my <a href="/best-beginner-pianos/">best beginner pianos</a> and <a href="/best-digital-piano/">best digital pianos</a> guides.</p>

{faq_html()}
'''
open(os.path.join(OUT,'html-card.html'),'w').write('<!--kg-card-begin: html-->\n'+card+'<!--kg-card-end: html-->\n')

schema = [
 {"@context":"https://schema.org","@type":"WebApplication","name":"Piano Finder","url":"https://pianoers.com/piano-finder/",
  "applicationCategory":"ShoppingApplication","operatingSystem":"Any (web browser)","browserRequirements":"Requires JavaScript",
  "isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},
  "description":"Answer six questions and get one digital piano recommendation from a piano teacher's shortlist, with two alternatives and the full setup cost.",
  "author":{"@type":"Person","name":"Katarina","url":"https://pianoers.com/author/katarina/"},"publisher":{"@id":"https://pianoers.com/#organization"}},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
]
open(os.path.join(OUT,'code-injection-page-header.html'),'w').write(''.join(f'<script type="application/ld+json">\n{json.dumps(s,indent=1,ensure_ascii=False)}\n</script>\n' for s in schema))

cta = '''<!--kg-card-begin: html-->
<div class="pz-pf-cta"><p><b>Still not sure which one?</b><span>Answer six quick questions and get one piano matched to you.</span></p><a class="pz-btn" href="https://pianoers.com/piano-finder/">Try the Piano Finder</a></div>
<!--kg-card-end: html-->
'''
open(os.path.join(OUT,'cta-snippet.html'),'w').write(cta)
print('ok')
