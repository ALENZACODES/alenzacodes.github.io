"""Home, search, sitemap and 404 templates."""

KEY_DATES = [
    ("1 Jan 2027", "Colorado's ADMT law (SB 26-189) and New York's RAISE Act take effect; California's CCPA automated decision-making rules begin to apply.", "/world/colorado/"),
    ("Jan 2027", "South Korea's one-year enforcement grace period under the AI Basic Act is scheduled to wind down.", "/world/south-korea/"),
    ("2 Aug 2027", "EU AI Act: general-purpose AI models placed on the market before August 2025 must comply.", "/frameworks/eu-ai-act-timeline/"),
    ("2 Dec 2027", "EU AI Act: obligations for stand-alone (Annex III) high-risk AI systems apply, as amended by the AI Omnibus.", "/frameworks/eu-ai-act-high-risk/"),
    ("2 Aug 2028", "EU AI Act: obligations for high-risk AI embedded in regulated products (Annex I), including many medical devices.", "/healthcare/eu-ai-act-and-mdr/"),
]

def render(sections, head, footer, md, esc, card, reviewed):
    watch = sections["watch"]["pages"]
    latest = [p for p in watch if p.get("slug") not in ("calendar", "latest")][:6]
    counts = {k: len(s["pages"]) for k, s in sections.items()}
    total = sum(counts.values()) + len([s for s in sections.values() if not s.get("standalone")]) + 3
    explore = [
        ("World AI law", "/world/", f'{counts["world"]} jurisdictions', "Where each country, province and state stands on AI law, with official sources."),
        ("Frameworks & standards", "/frameworks/", f'{counts["frameworks"]} explainers', "EU AI Act, NIST AI RMF, ISO/IEC 42001, the TBS Directive and more, in plain language."),
        ("Healthcare AI compliance", "/healthcare/", f'{counts["healthcare"]} guides', "Health Canada, FDA, EU, PHIPA and HIPAA: what applies to clinical and health AI."),
        ("Researchers", "/researchers/", f'{counts["researchers"]} profiles', "The people whose work shaped modern AI, and AI accountability."),
        ("Governance guides", "/guides/", f'{counts["guides"]} playbooks', "Practical steps: inventories, risk tiers, incident response, board questions."),
        ("Glossary", "/glossary/", f'{counts["glossary"]} terms', "Clear definitions of the words regulators and engineers use."),
        ("AI risk briefs", "/risks/", f'{counts["risks"]} real incidents', "What went wrong in documented AI failures, and the controls that prevent them."),
        ("Assurance tool directory", "/tools/", f'{counts["tools"]} open-source tools', "Tools for testing, evaluating and monitoring AI, with data-handling notes."),
    ]
    dates = "".join(f'<li><b>{esc(d)}</b><span>{esc(t)} <a href="{u}" style="color:#f3c3a8">Details</a></span></li>' for d, t, u in KEY_DATES)
    org = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"ALENZA CODES","legalName":"2846352 Ontario Inc.","url":"https://alenza.dev/","logo":"https://alenza.dev/assets/logo.png","email":"john@alenza.dev","address":{"@type":"PostalAddress","addressLocality":"Toronto","addressRegion":"ON","addressCountry":"CA"}}</script>"""
    out = head("ALENZA CODES — Independent AI governance research and assessment", "Independent Canadian research and assessment on AI governance: world AI law, standards, healthcare AI compliance, researchers and practical guides, kept current.", "/", org)
    out += f"""<main id="main">
<section class="hero" aria-label="Introduction">
  <div class="photo" aria-hidden="true"></div><div class="shade" aria-hidden="true"></div>
  <div class="wrap copy">
    <p class="eyebrow">AI governance · Toronto, Canada</p>
    <h1>Keeping AI accountable in the information age.</h1>
    <p>ALENZA CODES tracks how the world governs artificial intelligence, publishes an open method for assessing AI systems, and tests AI systems with evidence anyone can check. Laws, standards, healthcare compliance and the researchers behind the field, kept current and sourced.</p>
    <a class="btn" href="/watch/">What changed this month</a><a class="btn ghost" href="/method/">See the open method</a>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="stats">
    <div class="stat"><b>{total}</b><span>pages of sourced guidance</span></div>
    <div class="stat"><b>{counts["world"]}</b><span>jurisdictions tracked</span></div>
    <div class="stat"><b>{counts["healthcare"]}</b><span>healthcare compliance guides</span></div>
    <div class="stat"><b>{counts["careers"]}</b><span>open positions</span></div>
    <div class="stat"><b>0</b><span>trackers or ads on this site</span></div>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>AI Watch: what changed</h2>
  <p class="lede">Short briefings on the legal and policy changes that matter, each linked to the official text. Reviewed {reviewed}.</p>
  <div class="grid">{"".join(card(p, None) for p in latest)}</div>
  <a class="btn line" href="/watch/">All briefings</a>
</div></section>

<section class="band"><div class="wrap">
  <h2>From the blog</h2>
  <p class="lede">Data-driven writing on AI governance, built on open data you can download. Every chart is interactive.</p>
  <div class="grid">{"".join(card(p, None, True) for p in sections["blog"]["pages"][:4])}</div>
  <a class="btn line" href="/blog/">All 25 posts</a>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Interactive tools</h2>
  <p class="lede">Free tools that run in your browser. Nothing you enter leaves the page.</p>
  <div class="grid">{"".join(card(p, None, True) for p in sections["interactive"]["pages"])}</div>
</div></section>

<section class="band dark"><div class="wrap two">
  <div><h2>Key dates ahead</h2><p class="lede">The compliance clock does not stop. These dates are fixed in law today.</p><a class="btn" href="/watch/calendar/">Full calendar</a></div>
  <ul class="dates">{dates}</ul>
</div></section>

<section class="band"><div class="wrap">
  <h2>Explore the library</h2>
  <p class="lede">Every page states when it was reviewed and links to the official source, so you can check us.</p>
  <div class="grid">{"".join(f'<a class="card" href="{u}"><img class="thumb" src="{sections[u.strip("/")]["hero"][0]}" alt=""><span class="tag">{esc(c)}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for t,u,c,d in explore)}</div>
</div></section>

<section class="band alt"><div class="wrap two">
  <div>
    <p class="kicker">Founder's outlook</p>
    <p class="quote">AI should earn trust the way good information always has: by showing its sources, admitting its limits, and staying open to inspection.</p>
    <p>Our founder is deeply interested in the future of artificial intelligence, and in keeping AI accountable, open and useful to people as the information age matures. That conviction shapes everything here.</p>
    <a class="btn line" href="/outlook/">Read the outlook</a>
  </div>
  <div>
    <p class="kicker">Work with us</p>
    <h3 style="font-size:24px;margin:0 0 8px">AI governance that you can verify</h3>
    <p>Assessments, AI inventories, compliance mapping, and accessibility review of AI systems. Every engagement uses our published method, so nothing about how we reach a finding is secret.</p>
    <a class="btn" href="/services/">Services</a><a class="btn line" href="/capability-statement/">Capability statement</a>
  </div>
</div></section>

<section class="band"><div class="wrap two">
  <div><img class="sechero" src="/assets/team-workshop.jpg" alt="Illustration: a diverse team, including a colleague who uses a wheelchair, working together in a Toronto studio"></div>
  <div><p class="kicker">Careers</p><h2>We're hiring</h2>
  <p class="lede">{counts["careers"]} open positions in AI research, assurance, accessibility, engineering and public-sector partnerships. Remote across Canada, Toronto-based. A person reads every application.</p>
  <a class="btn" href="/careers/">See open positions</a></div>
</div></section>
</main>"""
    return out + footer()

def render_search(head, footer):
    out = head("Search", "Search every page on alenza.dev.", "/search/")
    out += """<main id="main" class="wrap page"><div class="prose wide">
<p class="kicker">Search</p><h1>Search the library</h1>
<label for="q" class="deck" style="display:block">Find laws, standards, researchers and terms.</label>
<input id="q" type="search" placeholder="Try: PCCP, Ontario, ISO 42001, Bengio" autocomplete="off" autofocus>
<p id="count" class="meta"></p><div id="results"></div></div>
<script>
let idx=[];const q=document.getElementById('q'),r=document.getElementById('results'),c=document.getElementById('count');
const e=s=>s.replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
function run(){const t=q.value.trim().toLowerCase();if(!t){r.innerHTML='';c.textContent=idx.length+' pages indexed.';return}
const terms=t.split(/\\s+/);const hits=idx.map(p=>{const h=(p.t+' '+p.k).toLowerCase(),b=(p.d+' '+p.s).toLowerCase();let sc=0;for(const w of terms){if(h.includes(w))sc+=3;else if(b.includes(w))sc+=1;else return null}return [sc,p]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,40);
c.textContent=hits.length+' result'+(hits.length==1?'':'s');r.innerHTML=hits.map(([s,p])=>'<a class="card" href="'+p.u+'"><span class="tag">'+e(p.s)+'</span><h3>'+e(p.t)+'</h3><p>'+e(p.d)+'</p></a>').join('');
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
    out += f'<main id="main" class="wrap page"><div class="prose wide"><p class="kicker">Index</p><h1>Site map</h1>{body}</div></main>'
    return out + footer()

def render_404(head, footer):
    out = head("Page not found", "This page does not exist.", "/404.html")
    out += '<main id="main" class="wrap page"><div class="prose"><p class="kicker">404</p><h1>That page isn&#39;t here.</h1><p class="deck">It may have moved. Try the search, or start from the home page.</p><p><a class="btn" href="/search/">Search</a> <a class="btn line" href="/">Home</a></p></div></main>'
    return out + footer()
