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

<nav class="doors" aria-label="Start here">
  <a href="/services/"><strong>I run an AI system</strong><span>Independent testing and assessment, at a fixed price.</span></a>
  <a href="/procurement/"><strong>I buy for government</strong><span>Open AI tenders, the federal AI Source List and other routes in.</span></a>
  <a href="/watch/"><strong>I follow AI law</strong><span>Dated briefings, the world law map and the deadline calendar.</span></a>
</nav>

<section class="sec worked" aria-labelledby="worked-h">
  <h2 id="worked-h">Where our team has worked</h2>
  <ul class="cos"><li>Google</li><li>Intel</li><li>Boeing</li><li>Disney</li><li>Meta</li><li>Siemens</li><li>Accenture</li><li>Tesla</li><li>IBM</li><li>Johnson &amp; Johnson</li></ul>
  <p>Our people bring experience from engineering, health and technology companies.</p>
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
  <div class="sechd"><div><h2>The library</h2><p>{sum(counts.values())} pages on law, standards and practice, in one library. Each one links to its official sources.</p></div><a class="more" href="/sitemap/">Every page</a></div>
  <ul class="index">{lib}</ul>
</section>

<section class="sec split">
  <div>
    <p class="quote">AI should earn trust the way good information always has: by showing its sources, admitting its limits, and staying open to inspection.</p>
    <p class="sig"><strong>John Khan</strong>, founder of ALENZA CODES</p>
    <p style="color:var(--ink-2);max-width:52ch">John leads every engagement himself. He brings graduate training in data science and artificial intelligence, a long career in business and finance, the CIM designation, and years on accessibility and disability boards in Ontario.</p>
    <p class="actions" style="margin-top:14px"><a class="btn line" href="mailto:john@alenza.dev">Email John</a><a class="more" href="/outlook/">Read the founder's outlook</a></p>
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

KEY_DATES_FR = [
    ("1er janv. 2027", "La loi du Colorado sur l'ADMT (SB 26-189) et la loi RAISE de New York entrent en vigueur; les règles de la CCPA californienne sur la prise de décision automatisée commencent à s'appliquer.", "/world/colorado/"),
    ("Janv. 2027", "La période de grâce d'un an prévue par la loi-cadre sud-coréenne sur l'IA doit prendre fin.", "/world/south-korea/"),
    ("2 août 2027", "Règlement européen sur l'IA : les modèles d'IA à usage général mis sur le marché avant août 2025 doivent se conformer.", "/frameworks/eu-ai-act-timeline/"),
    ("2 déc. 2027", "Règlement européen sur l'IA : les obligations visant les systèmes autonomes à haut risque (annexe III) s'appliquent, selon les modifications de l'omnibus.", "/frameworks/eu-ai-act-high-risk/"),
    ("2 août 2028", "Règlement européen sur l'IA : les obligations visant l'IA à haut risque intégrée à des produits réglementés (annexe I), dont de nombreux dispositifs médicaux.", "/healthcare/eu-ai-act-and-mdr/"),
]

def render_fr(sections, fr_pages, head, footer, esc, chart_html, charts, fr_typo):
    T = lambda u: fr_pages[u]
    watch = [p for p in sections["watch"]["pages"] if p.get("slug") not in ("calendar", "latest") and p["url"] in fr_pages][:6]
    deep = [p for p in sections["blog"]["pages"] if p.get("group") != "2026, month by month" and p["url"] in fr_pages]
    counts = {k: len(s["pages"]) for k, s in sections.items()}
    fm = charts["fr_monthly"]
    y25, y26 = (sum(v for v in s["values"] if v) for s in fm["series"])
    library = [
        ("Les lois sur l'IA dans le monde", "/world/", f'{counts["world"]} territoires', "Où en est chaque pays, province et État, avec le texte officiel."),
        ("Cadres et normes", "/frameworks/", f'{counts["frameworks"]} fiches', "Le règlement européen sur l'IA, le NIST AI RMF, l'ISO/IEC 42001 et la directive canadienne, en langage clair."),
        ("L'IA en santé", "/healthcare/", f'{counts["healthcare"]} guides', "Santé Canada, la FDA, l'Union européenne, la LPRPS et la HIPAA, et l'IA d'assistance."),
        ("Guides de gouvernance", "/guides/", f'{counts["guides"]} guides', "Inventaires, niveaux de risque, réponse aux incidents et questions à poser au conseil."),
        ("Fiches de risques", "/risks/", f'{counts["risks"]} incidents', "Des défaillances documentées de l'IA, ce qui a mal tourné et les contrôles qui auraient aidé."),
        ("Chercheurs", "/researchers/", f'{counts["researchers"]} profils', "Les personnes dont les travaux ont façonné l'IA moderne et sa reddition de comptes."),
        ("Outils d'assurance", "/tools/", f'{counts["tools"]} outils', "Des outils libres pour tester et surveiller l'IA, avec des notes sur le traitement des données."),
        ("Glossaire", "/glossary/", f'{counts["glossary"]} termes', "Les mots qu'emploient les organismes de réglementation et les ingénieurs, définis."),
    ]
    ledger = "".join(
        f'<li><span class="where">{esc(T(p["url"]).get("where") or "")}</span>'
        f'<div><h3><a href="{p["url"]}">{esc(fr_typo(T(p["url"])["title"]))}</a></h3><p>{esc(fr_typo(T(p["url"])["summary"]))}</p></div>'
        f'<span class="status">{esc(fr_typo(T(p["url"]).get("status") or ""))}</span></li>' for p in watch)
    dates = "".join(f'<li><span class="when">{esc(d)}</span><div><p>{esc(fr_typo(t))} <a href="{u}">Détails</a></p></div></li>' for d, t, u in KEY_DATES_FR)
    lead = deep[0]
    side = "".join(f'<a class="row" href="{p["url"]}"><h3>{esc(fr_typo(T(p["url"])["title"]))}</h3><p>{esc(fr_typo(T(p["url"])["summary"]))}</p></a>' for p in deep[1:4])
    tools = "".join(f'<a class="row" href="{p["url"]}"><h3>{esc(fr_typo(T(p["url"])["title"]))}</h3><p>{esc(fr_typo(T(p["url"])["summary"]))}</p></a>'
                    for p in sections["interactive"]["pages"] if p["url"] in fr_pages)
    lib = "".join(f'<li><a href="{u}">{esc(t)}</a><span class="n">{esc(c)}</span><p>{esc(d)}</p></li>' for t, u, c, d in library)
    out = head("ALENZA CODES : recherche et évaluation indépendantes en gouvernance de l'IA", "Recherche et évaluation canadiennes indépendantes en gouvernance de l'IA : lois sur l'IA dans le monde, normes, IA en santé, analyses de données originales et guides pratiques.", "/fr/", lang="fr")
    out += f"""<main id="main">
<div class="wrap">
<section class="intro" aria-label="Introduction">
  <div>
    <h1>Une IA responsable, à l'ère de l'information.</h1>
    <p class="deck">ALENZA CODES est un studio indépendant établi à Toronto. Nous mettons à l'essai des systèmes d'IA et publions les preuves, afin que chacun puisse vérifier nos constats. Nous suivons aussi la façon dont les gouvernements du monde encadrent l'IA.</p>
    <p class="actions"><a class="btn" href="/services/">Travailler avec nous</a><a class="btn line" href="/blog/">Lire les analyses</a></p>
  </div>
  <div class="figure">
    <p class="label">Documents fédéraux américains qui mentionnent l'intelligence artificielle</p>
    <div class="big">{y26}<small>en 2026, contre {y25} en 2025</small></div>
    {chart_html("fr_monthly")}
    <p class="label" style="margin-top:6px">Graphique en anglais pour le moment.</p>
  </div>
</section>

<nav class="doors" aria-label="Par où commencer">
  <a href="/services/"><strong>J'exploite un système d'IA</strong><span>Des essais et des évaluations indépendants, à prix fixe.</span></a>
  <a href="/procurement/"><strong>J'achète pour le secteur public</strong><span>Les appels d'offres ouverts en IA, la liste fédérale de fournisseurs en IA et les autres voies d'accès.</span></a>
  <a href="/watch/"><strong>Je suis le droit de l'IA</strong><span>Des notes datées, la carte des lois et le calendrier des échéances.</span></a>
</nav>

<section class="sec worked" aria-labelledby="worked-h">
  <h2 id="worked-h">Là où notre équipe a travaillé</h2>
  <ul class="cos"><li>Google</li><li>Intel</li><li>Boeing</li><li>Disney</li><li>Meta</li><li>Siemens</li><li>Accenture</li><li>Tesla</li><li>IBM</li><li>Johnson &amp; Johnson</li></ul>
  <p>Notre équipe apporte une expérience acquise dans des entreprises d'ingénierie, de santé et de technologie.</p>
</section>

<section class="sec">
  <div class="sechd"><div><h2>Ce qui a changé</h2><p>Les récents changements juridiques et politiques, chacun avec un lien vers le texte officiel.</p></div><a class="more" href="/watch/">Toutes les notes</a></div>
  <ul class="ledger">{ledger}</ul>
</section>

<section class="sec">
  <div class="sechd"><div><h2>Analyses</h2><p>Des travaux originaux fondés sur des registres publics et des données ouvertes. Chaque graphique peut être exploré et téléchargé.</p></div><a class="more" href="/blog/">Toutes les analyses</a></div>
  <div class="split">
    <a class="lead" style="grid-template-columns:1fr;gap:18px;margin:20px 0 0" href="{lead["url"]}"><img src="{lead["hero"][0]}" alt="Aperçu du graphique : {esc(T(lead["url"])["title"])}"><div><h3>{esc(fr_typo(T(lead["url"])["title"]))}</h3><p>{esc(fr_typo(T(lead["url"])["summary"]))}</p></div></a>
    <div class="rows one" style="margin-top:8px">{side}</div>
  </div>
</section>

<section class="sec split">
  <div><h2>Outils</h2><p style="color:var(--ink-2);max-width:44ch">Des outils gratuits qui fonctionnent dans votre navigateur. Ce que vous saisissez reste sur votre appareil.</p><div class="rows one">{tools}</div></div>
  <div><h2>Dates à venir</h2><p style="color:var(--ink-2);max-width:44ch">Des échéances déjà fixées par la loi. <a href="/watch/calendar/">Calendrier complet</a></p><ol class="timeline">{dates}</ol></div>
</section>

<section class="sec">
  <div class="sechd"><div><h2>La bibliothèque</h2><p>{sum(counts.values())} pages sur le droit, les normes et la pratique, réunies dans une seule bibliothèque. Chacune renvoie à ses sources officielles.</p></div></div>
  <ul class="index">{lib}</ul>
</section>

<section class="sec split">
  <div>
    <p class="quote">L'IA devrait gagner la confiance comme l'a toujours fait une bonne information : en montrant ses sources, en reconnaissant ses limites et en restant ouverte à l'examen.</p>
    <p class="sig"><strong>John Khan</strong>, fondateur d'ALENZA CODES</p>
    <p style="color:var(--ink-2);max-width:52ch">John dirige lui-même chaque mandat. Il possède une formation de cycle supérieur en science des données et en intelligence artificielle, une longue carrière en affaires et en finance, le titre CIM, et plusieurs années d'engagement au sein de conseils voués à l'accessibilité et au handicap en Ontario.</p>
    <p class="actions" style="margin-top:14px"><a class="btn line" href="mailto:john@alenza.dev">Écrire à John</a><a class="more" href="/outlook/">Lire la vision du fondateur</a></p>
  </div>
  <div class="hire" style="grid-template-columns:1fr;gap:20px">
    <img src="/assets/team-workshop.jpg" alt="Une équipe, dont une collègue en fauteuil roulant, travaille ensemble dans un studio de Toronto" loading="lazy">
    <div><h2 style="margin:0 0 8px">Nous embauchons</h2><p style="color:var(--ink-2)">{counts["careers"]} postes en recherche sur l'IA, en assurance, en accessibilité, en ingénierie et en partenariats avec le secteur public. En télétravail partout au Canada. Une personne lit chaque candidature. Nous répondons en français ou en anglais.</p><a class="btn" href="/careers/">Voir les postes</a></div>
  </div>
</section>
</div>
</main>"""
    out += '<script src="/assets/charts.js" defer></script>'
    return out + footer("fr")
