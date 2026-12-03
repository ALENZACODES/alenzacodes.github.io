"""Home, search, sitemap and 404 templates."""

KEY_DATES = [
    ("1 Jan 2027", "Colorado's ADMT law (SB 26-189) and New York's RAISE Act take effect; California's CCPA automated decision-making rules begin to apply.", "/world/colorado/"),
    ("Jan 2027", "South Korea's one-year enforcement grace period under the AI Basic Act is scheduled to wind down.", "/world/south-korea/"),
    ("2 Aug 2027", "EU AI Act: general-purpose AI models placed on the market before August 2025 must comply.", "/frameworks/eu-ai-act-timeline/"),
    ("2 Dec 2027", "EU AI Act: obligations for stand-alone (Annex III) high-risk AI systems apply, as amended by the AI Omnibus.", "/frameworks/eu-ai-act-high-risk/"),
    ("2 Aug 2028", "EU AI Act: obligations for high-risk AI embedded in regulated products (Annex I), including many medical devices.", "/healthcare/eu-ai-act-and-mdr/"),
]

def render(sections, head, footer, md, esc, card, reviewed, chart_html=None, charts=None):
    watch = sections["watch"]["pages"]
    latest = [p for p in watch if p.get("slug") not in ("calendar", "latest")][:6]
    posts = sections["blog"]["pages"]
    deep = [p for p in posts if p.get("group") != "2026, month by month"]
    counts = {k: len(s["pages"]) for k, s in sections.items()}
    fm = charts["fr_monthly"]
    y25, y26 = (sum(v for v in s["values"] if v) for s in fm["series"])
    library = [
        ("World AI law", "/world/", f'{counts["world"]} jurisdictions', "Where each country, province and state stands, with the official text."),
        ("Frameworks and standards", "/frameworks/", f'{counts["frameworks"]} explainers', "The EU AI Act, NIST AI RMF, ISO/IEC 42001 and Canada's directive, in plain language."),
        ("Healthcare AI", "/healthcare/", f'{counts["healthcare"]} guides', "Health Canada, the FDA, the EU, PHIPA and HIPAA, and assistive AI."),
        ("Governance guides", "/guides/", f'{counts["guides"]} guides', "Inventories, risk tiers, incident response and the questions boards should ask."),
        ("AI risk briefs", "/risks/", f'{counts["risks"]} incidents', "Documented AI failures, what went wrong, and the controls that would have helped."),
        ("Researchers", "/researchers/", f'{counts["researchers"]} profiles', "The people whose work shaped modern AI and AI accountability."),
        ("Assurance tools", "/tools/", f'{counts["tools"]} tools', "Open-source tools for testing and monitoring AI, with data-handling notes."),
        ("Glossary", "/glossary/", f'{counts["glossary"]} terms', "The words regulators and engineers use, defined."),
    ]
    ledger = "".join(
        f'<li><span class="where">{esc(p.get("where") or p.get("tag") or "")}</span>'
        f'<div><h3><a href="{p["url"]}">{esc(p["title"])}</a></h3><p>{esc(p["summary"])}</p></div>'
        f'<span class="status">{esc(p.get("status") or "")}</span></li>' for p in latest)
    dates = "".join(f'<li><span class="when">{esc(d)}</span><div><p>{esc(t)} <a href="{u}">Details</a></p></div></li>' for d, t, u in KEY_DATES)
    lead = deep[0]
    side = "".join(f'<a class="row" href="{p["url"]}"><h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p></a>' for p in deep[1:4])
    tools = "".join(f'<a class="row" href="{p["url"]}"><h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p></a>' for p in sections["interactive"]["pages"])
    lib = "".join(f'<li><a href="{u}">{esc(t)}</a><span class="n">{esc(c)}</span><p>{esc(d)}</p></li>' for t, u, c, d in library)
    org = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"ALENZA CODES","legalName":"2846352 Ontario Inc.","url":"https://alenza.dev/","logo":"https://alenza.dev/assets/logo.png","email":"john@alenza.dev","address":{"@type":"PostalAddress","addressLocality":"Toronto","addressRegion":"ON","addressCountry":"CA"}}</script>"""
    out = head("ALENZA CODES: independent AI governance research and assessment", "Independent Canadian research and assessment on AI governance: world AI law, standards, healthcare AI, original data analysis and practical guides.", "/", org)
    out += f"""<main id="main">
<div class="wrap">
<section class="intro" aria-label="Introduction">
  <div>
    <h1>Keeping AI accountable in the information age.</h1>
    <p class="deck">ALENZA CODES is an independent studio in Toronto. We test AI systems and publish the evidence, so anyone can check our findings. We also track how governments around the world regulate AI.</p>
    <p class="actions"><a class="btn" href="/services/">Work with us</a><a class="btn line" href="/blog/">Read the analysis</a></p>
  </div>
  <div class="figure">
    <p class="label">US federal documents that mention artificial intelligence</p>
    <div class="big">{y26}<small>in 2026, against {y25} in all of 2025</small></div>
    {chart_html("fr_monthly")}
  </div>
</section>

<section class="sec">
  <div class="sechd"><div><h2>What changed</h2><p>Recent legal and policy changes, each linked to the official text.</p></div><a class="more" href="/watch/">All briefings</a></div>
  <ul class="ledger">{ledger}</ul>
</section>

<section class="sec">
  <div class="sechd"><div><h2>Analysis</h2><p>Original work built on public records and open data. Every chart can be explored and downloaded.</p></div><a class="more" href="/blog/">All analysis</a></div>
  <div class="split">
    <a class="lead" style="grid-template-columns:1fr;gap:18px;margin:20px 0 0" href="{lead["url"]}"><img src="{lead["hero"][0]}" alt="{esc(lead["hero"][1])}"><div><h3>{esc(lead["title"])}</h3><p>{esc(lead["summary"])}</p></div></a>
    <div class="rows one" style="margin-top:8px">{side}</div>
  </div>
</section>

<section class="sec split">
  <div><h2>Tools</h2><p style="color:var(--ink-2);max-width:44ch">Free tools that run in your browser. What you type stays on your device.</p><div class="rows one">{tools}</div></div>
  <div><h2>Dates ahead</h2><p style="color:var(--ink-2);max-width:44ch">Deadlines already fixed in law. <a href="/watch/calendar/">Full calendar</a></p><ol class="timeline">{dates}</ol></div>
</section>

<section class="sec">
  <div class="sechd"><div><h2>The library</h2><p>Reference pages on law, standards and practice. Each one links to its official sources.</p></div><a class="more" href="/sitemap/">Every page</a></div>
  <ul class="index">{lib}</ul>
</section>

<section class="sec split">
  <div>
    <p class="quote">AI should earn trust the way good information always has: by showing its sources, admitting its limits, and staying open to inspection.</p>
    <p style="color:var(--ink-2);max-width:52ch">Our founder is deeply interested in the future of artificial intelligence, and in keeping AI accountable, open and useful to people as the information age matures.</p>
    <a class="more" href="/outlook/">Read the founder's outlook</a>
  </div>
  <div class="hire" style="grid-template-columns:1fr;gap:20px">
    <img src="/assets/team-workshop.jpg" alt="A team, including a colleague who uses a wheelchair, working together in a Toronto studio" loading="lazy">
    <div><h2 style="margin:0 0 8px">We're hiring</h2><p style="color:var(--ink-2)">{counts["careers"]} roles in AI research, assurance, accessibility, engineering and public-sector partnerships. Remote across Canada. A person reads every application.</p><a class="btn" href="/careers/">See open roles</a></div>
  </div>
</section>
</div>
</main>"""
    if 'class="chart"' in out:
        out += '<script src="/assets/charts.js" defer></script>'
    return out + footer()

def render_search(head, footer):
    out = head("Search", "Search every page on alenza.dev.", "/search/")
    out += """<main id="main" class="wrap page"><div class="prose wide">
<h1>Search the library</h1>
<label for="q" class="deck" style="display:block">Find laws, standards, researchers and terms.</label>
<input id="q" type="search" placeholder="Try: PCCP, Ontario, ISO 42001, Bengio" autocomplete="off" autofocus>
<p id="count" class="meta"></p><div id="results"></div></div>
<script>
let idx=[];const q=document.getElementById('q'),r=document.getElementById('results'),c=document.getElementById('count');
const e=s=>s.replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
function run(){const t=q.value.trim().toLowerCase();if(!t){r.innerHTML='';c.textContent=idx.length+' pages indexed.';return}
const terms=t.split(/\\s+/);const hits=idx.map(p=>{const h=(p.t+' '+p.k).toLowerCase(),b=(p.d+' '+p.s).toLowerCase();let sc=0;for(const w of terms){if(h.includes(w))sc+=3;else if(b.includes(w))sc+=1;else return null}return [sc,p]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,40);
c.textContent=hits.length+' result'+(hits.length==1?'':'s');r.innerHTML=hits.map(([s,p])=>'<a class="row" href="'+p.u+'"><p class="label">'+e(p.s)+'</p><h3>'+e(p.t)+'</h3><p>'+e(p.d)+'</p></a>').join('');
history.replaceState(null,'','?q='+encodeURIComponent(q.value))}
fetch('/assets/search-index.json').then(x=>x.json()).then(d=>{idx=d;const u=new URLSearchParams(location.search).get('q');if(u)q.value=u;run()});
q.addEventListener('input',run);
</script></main>"""
    return out + footer()

def render_sitemap(sections, head, footer, esc):
    out = head("Site map", "Every page on alenza.dev, by section.", "/sitemap/")
    body = ""
    for s in sections.values():
        body += f'<h2>{esc(s["title"])}</h2><ul>' + "".join(f'<li><a href="{p["url"]}">{esc(p["title"])}</a></li>' for p in s["pages"]) + "</ul>"
    out += f'<main id="main" class="wrap page"><div class="prose wide"><h1>Site map</h1>{body}</div></main>'
    return out + footer()

def render_404(head, footer):
    out = head("Page not found", "This page does not exist.", "/404.html")
    out += '<main id="main" class="wrap page"><div class="prose"><h1>That page isn&#39;t here.</h1><p class="deck">It may have moved. Try the search, or start from the home page.</p><p><a class="btn" href="/search/">Search</a> <a class="btn line" href="/">Home</a></p></div></main>'
    return out + footer()
