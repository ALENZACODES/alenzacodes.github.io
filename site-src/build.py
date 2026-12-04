#!/usr/bin/env python3
"""Static site builder for alenza.dev.

Content lives in site-src/content/*.py. Each module defines SECTION (dict) and
PAGES (list of dicts). Run:  python3 site-src/build.py
Output is written to the repository root (served by GitHub Pages).
Requires: pip install markdown
"""
import html, importlib.util, json, os, re, shutil, sys
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(__file__).resolve().parent
SITE = "https://alenza.dev"
REVIEWED = "3 December 2026"
REVIEWED_ISO = "2026-12-03"

REVIEWED_FR = "3 décembre 2026"

EN_UI = {
    "skip": "Skip to content", "main": "Main", "menu": "Menu", "search": "Search", "nav": {},
    "more": [("Researchers", "/researchers/"), ("Method", "/method/"), ("Glossary", "/glossary/"), ("Institutes", "/institutes/"),
             ("Procurement", "/procurement/"), ("Risk briefs", "/risks/")],
    "foot": [("Track", [("Analysis", "/blog/"), ("Interactive tools", "/interactive/"), ("AI Watch", "/watch/"), ("Key dates", "/watch/calendar/"), ("World AI law", "/world/"), ("Frameworks", "/frameworks/")]),
             ("Sectors", [("Healthcare AI", "/healthcare/"), ("Governance guides", "/guides/"), ("Glossary", "/glossary/"), ("Risk briefs", "/risks/"), ("Tool directory", "/tools/"), ("Sources we follow", "/sources/")]),
             ("People", [("Researchers", "/researchers/"), ("Institutes", "/institutes/"), ("Founder's outlook", "/outlook/"), ("Careers", "/careers/")]),
             ("Work with us", [("Services", "/services/"), ("Open method", "/method/"), ("Capability statement", "/capability-statement/"), ("Procurement", "/procurement/"), ("Contact", "/contact/")])],
    "fine": "Information on this site is general and educational. It is not legal, medical, regulatory or financial advice. Every page links to its official sources; confirm against them before relying on it.",
    "legal": "Disclaimer &amp; privacy", "a11y": "Accessibility", "corr": "Corrections", "sitemap": "Site map",
    "company": "ALENZA CODES is a studio of 2846352 Ontario Inc., Toronto, Ontario, Canada. &copy; 2026",
}
FR_UI = {
    "skip": "Passer au contenu", "main": "Navigation principale", "menu": "Menu", "search": "Recherche",
    "nav": {"Analysis": "Analyses", "Watch": "Veille", "World": "Monde", "Frameworks": "Cadres", "Healthcare": "Santé",
            "Tools": "Outils", "Guides": "Guides", "Services": "Services", "Careers": "Carrières"},
    "more": [("Chercheurs", "/researchers/"), ("Méthode", "/method/"), ("Glossaire", "/glossary/"), ("Instituts", "/institutes/"),
             ("Approvisionnement", "/procurement/"), ("Fiches de risques", "/risks/")],
    "foot": [("Suivre", [("Analyses", "/blog/"), ("Outils interactifs", "/interactive/"), ("Veille IA", "/watch/"), ("Dates clés", "/watch/calendar/"), ("Lois sur l'IA dans le monde", "/world/"), ("Cadres", "/frameworks/")]),
             ("Secteurs", [("IA en santé", "/healthcare/"), ("Guides de gouvernance", "/guides/"), ("Glossaire", "/glossary/"), ("Fiches de risques", "/risks/"), ("Répertoire d'outils", "/tools/"), ("Nos sources", "/sources/")]),
             ("Personnes", [("Chercheurs", "/researchers/"), ("Instituts", "/institutes/"), ("Vision du fondateur", "/outlook/"), ("Carrières", "/careers/")]),
             ("Travailler avec nous", [("Services", "/services/"), ("Méthode ouverte", "/method/"), ("Fiche de capacités", "/capability-statement/"), ("Approvisionnement", "/procurement/"), ("Nous joindre", "/contact/")])],
    "fine": "L'information présentée sur ce site est générale et éducative. Elle ne constitue pas un avis juridique, médical, réglementaire ou financier. Chaque page renvoie à ses sources officielles; vérifiez-les avant de vous y fier.",
    "legal": "Avis et confidentialité", "a11y": "Accessibilité", "corr": "Corrections", "sitemap": "Plan du site",
    "company": "ALENZA CODES est un studio de 2846352 Ontario Inc., Toronto (Ontario), Canada. &copy; 2026",
}

ORDER = ["watch", "world", "frameworks", "healthcare", "researchers", "institutes",
         "guides", "glossary", "services", "method", "procurement", "work", "about-site"]

NAV = [("Analysis", "/blog/"), ("Watch", "/watch/"), ("World", "/world/"), ("Frameworks", "/frameworks/"),
       ("Healthcare", "/healthcare/"), ("Tools", "/interactive/"), ("Guides", "/guides/"), ("Services", "/services/"), ("Careers", "/careers/")]

MD = markdown.Markdown(extensions=["tables", "sane_lists", "attr_list"])

def md(text):
    MD.reset()
    # Tables scroll sideways on narrow screens, so keyboard users must be able to focus them.
    return MD.convert(text.strip()).replace("<table>", '<table tabindex="0">')

def esc(s):
    return html.escape(s, quote=True)

SEC_IMG = {'watch': ('watch-hero.jpg', 'Illustration: a desk at dawn with a newspaper, a tablet showing line charts and a coffee cup'), 'world': ('world-hero.jpg', 'Illustration: a globe drawn in glowing lines with orange nodes across the continents'), 'frameworks': ('frameworks-hero.jpg', 'Illustration: interlocking navy and orange architectural blocks forming a stable structure'), 'researchers': ('researchers-hero.jpg', 'Illustration: a university library reading room with green lamps and stacked journals'), 'glossary': ('glossary-hero.jpg', 'Illustration: an open dictionary whose pages turn into glowing network diagrams'), 'risks': ('risks-hero.jpg', 'Illustration: a warning triangle cast as a shadow on a wall of circuit patterns'), 'tools': ('tools-hero.jpg', 'Illustration: a toolbox holding a magnifying glass, a gauge, a shield and a checklist'), 'sources': ('sources-hero.jpg', 'Illustration: documents, maps and photos spread around an open notebook'), 'procurement': ('procurement-hero.jpg', 'Illustration: a government building with document and handshake icons'), 'studio': ('studio-hero.jpg', 'Illustration: a studio desk with a laptop and notebooks, Toronto skyline at golden hour'), 'method': ('method-banner.jpg', 'Illustration: a winding mountain path with glowing waypoints at dawn')}
PAGE_IMG = {'/healthcare/ai-scribes/': ('health-scribe.jpg', 'Illustration: a clinician and patient talking in an exam room, a tablet on the desk'), '/healthcare/health-canada-mlmd/': ('health-devices.jpg', 'Illustration: a medical device on a clean surface with a soft orange glow'), '/healthcare/fda-ai-enabled-devices/': ('health-devices.jpg', 'Illustration: a medical device on a clean surface with a soft orange glow'), '/healthcare/phipa-and-ai/': ('health-privacy.jpg', 'Illustration: a medical records folder secured with a glowing padlock'), '/healthcare/hipaa-and-ai/': ('health-privacy.jpg', 'Illustration: a medical records folder secured with a glowing padlock'), '/healthcare/clinical-validation/': ('health-validation.jpg', 'Illustration: a clinician reviewing performance charts on a screen in a hospital corridor'), '/healthcare/bias-and-health-equity/': ('health-equity.jpg', 'Illustration: hands of people of different ages and skin tones resting together on a table'), '/healthcare/mental-health-ai/': ('health-mental.jpg', 'Illustration: a calm room with plants and a phone showing a chat icon'), '/services/ai-exposure-review/': ('svc-exposure.jpg', 'Illustration: a magnifying glass over an office floor plan dotted with AI chip icons'), '/services/single-system-assessment/': ('svc-assessment.jpg', 'Illustration: a laptop showing a table of test results with green and orange rows'), '/services/ongoing-oversight/': ('svc-oversight.jpg', 'Illustration: a monitoring dashboard with a heartbeat-style line over time'), '/services/testing-specialties/': ('svc-testing.jpg', 'Illustration: a chess board whose pieces are chat bubbles, one tipped over'), '/services/how-to-buy/': ('svc-how-to-buy.jpg', 'Illustration: a handshake over a short document with a checklist'), '/services/why-alenza/': ('svc-why.jpg', 'Illustration: a glass box with visible gears inside, symbolising openness'), '/guides/ai-governance-in-90-days/': ('guide-90-days.jpg', 'Illustration: a three-month wall calendar with dates ticked off in orange'), '/guides/build-an-ai-inventory/': ('guide-inventory.jpg', 'Illustration: labelled boxes on shelves, each marked with a chip icon'), '/guides/risk-tiering/': ('guide-risk-tier.jpg', 'Illustration: three stacked tiers coloured green, amber and red for lower, medium and higher risk'), '/guides/ai-incident-response/': ('guide-incident.jpg', 'Illustration: a team responding calmly to an alert in a control room'), '/guides/board-oversight-questions/': ('guide-board.jpg', 'Illustration: a boardroom table with an agenda and a city view'), '/guides/ai-literacy-program/': ('guide-literacy.jpg', 'Illustration: an instructor presents an introduction to AI to a seated group'), '/careers/accessibility-research-lead/': ('careers-accessibility.jpg', 'Illustration: a person using a screen reader with headphones and a braille display'), '/careers/visiting-research-fellow/': ('careers-fellowship.jpg', 'Illustration: a speaker presenting to a small seminar group'), '/careers/research-co-op-students/': ('careers-mentoring.jpg', 'Illustration: a mentor and a student reviewing code together on a laptop'), '/careers/llm-red-team-specialist/': ('careers-redteam.jpg', 'Illustration: a focused person at two monitors of code in a dim room'), '/careers/ai-assurance-research-scientist/': ('careers-research.jpg', 'Illustration: a researcher writing charts on a whiteboard beside a world map')}
REGION_IMG = {'North America': ('region-north-america.jpg', 'Illustration: a map of North America in points of light with Canada highlighted'), 'Europe': ('region-europe.jpg', 'Illustration: a map of Europe with glowing connecting lines'), 'Asia-Pacific': ('region-asia-pacific.jpg', 'Illustration: a map of the Asia-Pacific with glowing city nodes'), 'Latin America': ('region-latam.jpg', 'Illustration: a map of Latin America in navy with orange accents'), 'Middle East and Africa': ('region-africa-me.jpg', 'Illustration: a map of Africa and the Middle East beside people in conversation')}
IMG = "/assets/img/"

def apply_images(sections):
    for k, s in sections.items():
        if k in SEC_IMG:
            s["hero"] = (IMG + SEC_IMG[k][0], SEC_IMG[k][1])
        for p in s["pages"]:
            if p["url"] in PAGE_IMG:
                f, a = PAGE_IMG[p["url"]]; p["hero"] = (IMG + f, a)
            elif k == "world" and p.get("group") in REGION_IMG:
                f, a = REGION_IMG[p["group"]]; p["hero"] = (IMG + f, a); p["thumb"] = False

def load_sections():
    sections = {}
    for f in sorted((SRC / "content").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        s = mod.SECTION
        s["pages"] = mod.PAGES
        sections[s["key"]] = s
    return sections

CSS = (SRC / "style.css").read_text()

FR_URLS = set()

def lang_links(path, lang):
    """hreflang alternates and the visible language switch for a page."""
    en = path[3:] if lang == "fr" else path
    has_fr = en in FR_URLS
    alt = ""
    if has_fr:
        alt = (f'<link rel="alternate" hreflang="en-CA" href="{SITE}{en}">'
               f'<link rel="alternate" hreflang="fr-CA" href="{SITE}/fr{en}">'
               f'<link rel="alternate" hreflang="x-default" href="{SITE}{en}">')
    if lang == "fr":
        sw = f'<a class="lang" data-keep href="{en}" hreflang="en" lang="en">English</a>'
    else:
        sw = f'<a class="lang" data-keep href="/fr{en if has_fr else "/"}" hreflang="fr" lang="fr">Français</a>'
    return alt, sw

def head(title, desc, path, extra="", lang="en"):
    full = title if title.startswith("ALENZA") else f"{title} | ALENZA CODES"
    alt, sw = lang_links(path, lang)
    T = FR_UI if lang == "fr" else EN_UI
    return f"""<!DOCTYPE html>
<html lang="{"fr-CA" if lang == "fr" else "en-CA"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/assets/favicon.png">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/assets/og-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/site.css">
{alt}
{extra}
</head>
<body>
<a class="skip" href="#main">{T["skip"]}</a>
<header class="bar"><div class="wrap bar-in">
  <a class="brand" href="/"><img src="/assets/logo.png" alt="" width="53" height="18">ALENZA CODES</a>
  <nav class="primary" aria-label="{T["main"]}">{''.join(f'<a href="{u}"{" aria-current=page" if path.removeprefix("/fr").startswith(u) else ""}>{T["nav"].get(n, n)}</a>' for n,u in NAV)}<a href="/search/" class="srch">{T["search"]}</a>{sw}</nav>
  <details class="mnav"><summary>{T["menu"]}</summary><div>{''.join(f'<a href="{u}">{T["nav"].get(n, n)}</a>' for n,u in NAV)}{''.join(f'<a href="{u}">{n}</a>' for n,u in T["more"])}<a href="/search/">{T["search"]}</a>{sw}</div></details>
</div></header>
"""

def footer(lang="en"):
    T = FR_UI if lang == "fr" else EN_UI
    cols = "".join(f'<div><strong>{h}</strong>' + "".join(f'<a href="{u}">{n}</a>' for n, u in links) + '</div>' for h, links in T["foot"])
    return f"""
<footer class="foot"><div class="wrap">
  <div class="fcols">{cols}</div>
  <p class="fine">{T["fine"]} <a href="/legal/">{T["legal"]}</a> · <a href="/accessibility/">{T["a11y"]}</a> · <a href="/corrections/">{T["corr"]}</a> · <a href="/sitemap/">{T["sitemap"]}</a></p>
  <p class="fine">{T["company"]}</p>
</div></footer>
</body>
</html>
"""

def crumbs(items, lang="en"):
    parts = [f'<a href="/">{"Accueil" if lang == "fr" else "Home"}</a>'] + [f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(parts) + '</nav>'

def words(text):
    return len(re.findall(r"\w+", text))

def card(p, sec, thumbs=False):
    tag = p.get("tag") or ""
    th = f'<img class="thumb" src="{p["hero"][0]}" alt="" loading="lazy">' if thumbs and p.get("hero") else ""
    return (f'<a class="card" href="{p["url"]}">' + th + (f'<span class="tag">{esc(tag)}</span>' if tag else "") +
            f'<h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p></a>')

def row(p, label=None):
    lab = f'<p class="label">{esc(label)}</p>' if label else ""
    return f'<a class="row" href="{p["url"]}">{lab}<h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p></a>'

def tile(p, label=None):
    lab = f'<p class="label">{esc(label)}</p>' if label else ""
    img = f'<img src="{p["hero"][0]}" alt="" loading="lazy">' if p.get("hero") else ""
    return f'<a class="tile" href="{p["url"]}">{img}{lab}<h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p></a>'

def render_blog(sec):
    posts = sec["pages"]
    deep = [p for p in posts if p.get("group") != "2026, month by month"]
    months = [p for p in posts if p.get("group") == "2026, month by month"]
    lead, rest = deep[0], deep[1:]
    tl = "".join(f'<li><span class="when">{esc(p["covers"].split()[0][:3])}</span><div><h3><a href="{p["url"]}">{esc(p["title"].split(": ", 1)[-1][:1].upper() + p["title"].split(": ", 1)[-1][1:])}</a></h3><p>{esc(p["summary"])}</p></div></li>' for p in months)
    out = head(sec["title"], sec["summary"], sec["url"])
    out += f"""<main id="main" class="wrap page">
{crumbs([(sec["title"], None)])}
<header class="sechead"><h1>Analysis and commentary</h1><p class="deck">Original analysis of AI governance, built on public records and open data, written by John Khan, founder of ALENZA CODES. Every chart can be explored, and its data downloaded.</p></header>
<a class="lead" href="{lead["url"]}"><img src="{lead["hero"][0]}" alt="{esc(lead["hero"][1])}"><div><h3>{esc(lead["title"])}</h3><p>{esc(lead["summary"])}</p></div></a>
<h2 class="gh">Analysis</h2>
<div class="tiles">{"".join(tile(p) for p in rest)}</div>
<h2 class="gh">2026, month by month</h2>
<p class="glede">One review for each month of the year: the laws that took effect, the guidance that changed, and what the US federal record shows.</p>
<ol class="timeline">{tl}</ol>
</main>"""
    return out + footer()

CHARTS = {}
def chart_html(cid):
    c = CHARTS.get(cid)
    if not c:
        raise SystemExit(f"missing chart {cid}")
    note = f'<p class="chart-note">{esc(c["note"])}</p>' if c.get("note") else ""
    dl = f' · <a href="{c["csv"]}" download>Download data (CSV)</a>' if c.get("csv") else ""
    data = json.dumps({k: c[k] for k in ("type", "title", "x", "series", "colors", "h") if k in c}, ensure_ascii=False).replace("</", "<\\/")
    return (f'<figure class="chart"><figcaption><strong>{esc(c["title"])}</strong></figcaption>'
            f'<div class="chart-legend"></div><div class="chart-canvas"></div><div class="chart-tip" role="status"></div>'
            f'<script type="application/json" class="chart-data">{data}</script>{note}'
            f'<p class="chart-src">Source: {esc(c["source"])}{dl} · <button type="button" class="tbl">Show data table</button></p>'
            f'<div class="chart-table" hidden></div></figure>')

AUTHOR_EN = ('<aside class="author"><p><strong>John Khan</strong> founded ALENZA CODES in 2024 and writes its analysis. '
             'He brings graduate training in data science and artificial intelligence, a long career in business and finance, '
             'and years of service on accessibility and disability boards in Ontario. '
             '<a href="/capability-statement/#founder">More about the founder</a> · <a href="mailto:john@alenza.dev">john@alenza.dev</a></p></aside>')
AUTHOR_FR = ('<aside class="author"><p><strong>John Khan</strong> a fondé ALENZA CODES en 2024 et rédige ses analyses. '
             "Il possède une formation de cycle supérieur en science des données et en intelligence artificielle, une longue carrière en affaires et en finance, "
             "et plusieurs années d'engagement au sein de conseils voués à l'accessibilité et au handicap en Ontario. "
             '<a href="/capability-statement/#fondateur">En savoir plus sur le fondateur</a> · <a href="mailto:john@alenza.dev">john@alenza.dev</a></p></aside>')

def about_analysis(p, body):
    """Method, data, code, citation and corrections for an analysis piece."""
    import methods
    method = methods.METHODS.get(p["slug"]) or (methods.MONTHLY if p["slug"].startswith("2026-") else "")
    ids = re.findall(r'class="chart-data">', body)
    data = []
    for cid in re.findall(r"\[\[chart:([\w-]+)\]\]", p["body"]):
        c = CHARTS.get(cid, {})
        if c.get("csv"):
            data.append(f'<li>{esc(c["title"])}. {esc(c["source"])}. <a href="{c["csv"]}" download>CSV</a></li>')
    cite = (f'ALENZA CODES. ({REVIEWED_ISO[:4]}, December 3). <cite>{esc(p["title"])}</cite>. '
            f'https://alenza.dev{p["url"]}')
    return f"""<section class="about"><h2>About this analysis</h2>
<dl>
{f'<dt>Method</dt><dd>{esc(method)}</dd>' if method else ''}
{f'<dt>Data</dt><dd><ul>{"".join(data)}</ul></dd>' if data else ''}
<dt>Reproduce</dt><dd>Every chart's data can be downloaded above. The code that produced them is published as <a href="/assets/blog/code/alenza-analysis-2026-12.py">alenza-analysis-2026-12.py</a> (CC BY 4.0).</dd>
<dt>Cite</dt><dd>{cite}</dd>
<dt>Corrections</dt><dd>If you find an error, email <a href="mailto:john@alenza.dev">john@alenza.dev</a> with the source. We correct promptly and note substantive changes at the end of the piece.</dd>
</dl></section>"""

def render_page(p, sec, allpages):
    body = md(p["body"])
    body = re.sub(r"<p>\[\[chart:([\w-]+)\]\]</p>", lambda m: chart_html(m.group(1)), body)
    if p.get("html"):
        body += p["html"]
    has_chart = "class=\"chart\"" in body
    sources = p.get("sources") or []
    src_html = ""
    if sources:
        src_html = '<section class="sources"><h2>Sources</h2><ol>' + "".join(
            f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a></li>' for n, u in sources) + "</ol></section>"
    if p.get("section") == "blog":
        src_html = AUTHOR_EN + about_analysis(p, body) + src_html
    rel = []
    for r in p.get("related") or []:
        if r in allpages:
            rel.append(allpages[r])
    if not rel:
        sib = [q for q in sec["pages"] if q["url"] != p["url"]]
        i = next((k for k, q in enumerate(sec["pages"]) if q["url"] == p["url"]), 0)
        rel = (sib[i:] + sib[:i])[:3]
    rel_html = '<section class="related"><h2>Read next</h2><div class="rows">' + "".join(row(q) for q in rel[:4]) + "</div></section>"
    side = '<aside class="side"><strong><a href="' + sec["url"] + '">' + esc(sec["title"]) + '</a></strong><ul>' + "".join(
        f'<li><a href="{q["url"]}"' + (' aria-current="page"' if q["url"] == p["url"] else "") + f'>{esc(q.get("short") or q["title"])}</a></li>'
        for q in sec["pages"]) + "</ul></aside>"
    mins = max(1, round(words(p["body"]) / 230 + body.count('class="chart"') * 0.4))
    note = ""
    facts = [(k, p[f]) for k, f in (("Jurisdiction", "where"), ("Status", "status"), ("Who it affects", "affects"),
             ("Date checked", "checked")) if p.get(f)]
    if facts:
        if p.get("sources"):
            facts.insert(3, ("Primary source", f'<a href="{esc(p["sources"][0][1])}">{esc(p["sources"][0][0])}</a>'))
        note += '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v if k=='Primary source' else esc(v)}</dd></div>" for k, v in facts) + "</dl>"
    if sec.get("disclaimer"):
        note = f'<p class="note">{esc(sec["disclaimer"])}</p>'
    out = head(p["title"], p["summary"], p["url"])
    out += f"""<main id="main" class="wrap page">
{crumbs([(sec["title"], sec["url"]), (p.get("short") or p["title"], None)])}
<div class="layout"><article class="prose{" app" if p.get("section") == "interactive" else ""}">
<h1>{esc(p["title"])}</h1>
<p class="deck">{esc(p["summary"])}</p>
{f'<p class="meta">By <a href="/capability-statement/#founder">John Khan</a>. Published {REVIEWED}. {mins}-minute read.</p>' if p.get("section") == "blog" else ""}
{f'<img class="sechero" src="{p["hero"][0]}" alt="{esc(p["hero"][1])}">' if p.get("hero") and not p.get("fig_only") and p.get("section") != "interactive" else ""}
{note}
{body}
{src_html}
</article>{side}</div>
{rel_html}
</main>"""
    if has_chart:
        out += '<script src="/assets/charts.js" defer></script>'
    out += footer()
    return out

def render_section(sec):
    if sec["url"] == "/blog/":
        return render_blog(sec)
    intro = md(sec.get("intro", ""))
    groups = sec.get("groups")
    if groups:
        blocks = ""
        for g in groups:
            ps = [p for p in sec["pages"] if p.get("group") == g]
            if ps:
                t = len(ps) > 1 and all(p.get("hero") and p.get("thumb", True) for p in ps)
                blocks += f'<h2 class="gh">{esc(g)}</h2>' + (f'<div class="tiles">{"".join(tile(p) for p in ps)}</div>' if t else f'<div class="rows">{"".join(row(p) for p in ps)}</div>')
    else:
        t = all(p.get("hero") and p.get("thumb", True) for p in sec["pages"])
        blocks = f'<div class="tiles">{"".join(tile(p) for p in sec["pages"])}</div>' if t else f'<div class="rows">{"".join(row(p) for p in sec["pages"])}</div>'
    hero = f'<img class="sechero{" whole" if "whiteboard" in sec["hero"][0] or sec["hero"][0].endswith(".png") else ""}" src="{sec["hero"][0]}" alt="{esc(sec["hero"][1])}" loading="eager">' if sec.get("hero") else ""
    import glance
    if sec["url"] == "/world/":
        hero += glance.world_matrix(sec)
    elif sec["url"] == "/frameworks/":
        hero += glance.frameworks_table()
    out = head(sec["title"], sec["summary"], sec["url"])
    out += f"""<main id="main" class="wrap page">
{crumbs([(sec["title"], None)])}
<header class="sechead"><h1>{esc(sec["title"])}</h1><p class="deck">{esc(sec["summary"])}</p></header>
<div class="prose wide secintro">{intro}</div>{hero}
{blocks}
{f'<div class="prose wide secoutro">{md(sec["outro"])}</div>' if sec.get("outro") else ""}
</main>"""
    return out + footer()

def write(path, content):
    f = ROOT / path.lstrip("/")
    if path.endswith("/"):
        f = f / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content)

def fmt_date(d):
    from datetime import date
    try:
        return date.fromisoformat(d).strftime("%-d %b %Y")
    except Exception:
        return d or "n.d."

def add_generated(sections):
    """The official-sources feed and the tender watch (data from site-src/pipeline/collect.py)."""
    data = SRC / "data"
    watch = sections["watch"]
    lf = data / "latest.json"
    if lf.exists():
        L = json.loads(lf.read_text())
        rows = "\n".join(f'| {fmt_date(i["date"])} | {i["where"]} | [{i["title"].replace("|", "/")}]({i["link"]}) |'
                         for i in L["items"] if i["kind"] == "regulation")
        res = "\n".join(f'- [{i["title"]}]({i["link"]}) ({fmt_date(i["date"])})' for i in L["items"] if i["kind"] == "research")
        feeds = ", ".join(sorted({i["source"] for i in L["items"]}))
        watch["pages"].insert(1, dict(slug="latest", title="Latest from official sources", short="Latest (auto-updated)", tag="Live feed",
            summary=f"AI-related notices from governments and standards bodies, collected automatically. Last checked {fmt_date(L['checked'])}.",
            keywords=["latest", "news", "this week", "updates"],
            body=f"""
This page is refreshed by our collection pipeline each week. It lists new AI-related items from official sources, newest first, with a link to the original. Items here are **not yet reviewed**: the briefings in [AI Watch](/watch/) are the ones we have read, checked and explained.

## Government and regulator notices

| Date | Jurisdiction | Item |
|---|---|---|
{rows}

## New research on AI governance (arXiv preprints, not peer reviewed)

{res}

Sources checked: {feeds}. Last checked {fmt_date(L['checked'])}. Briefings in AI Watch are written and checked by our team.
"""))
    tf = data / "tenders.json"
    if tf.exists() and "procurement" in sections:
        T = json.loads(tf.read_text())
        rows = "\n".join(f'| {fmt_date(t["closes"])} | [{t["title"].replace("|", "/")}]({t["url"]}) | {t["buyer"]} | {t["type"] or t["method"]} | {t["number"]} |'
                         for t in T["items"])
        sections["procurement"]["pages"].insert(0, dict(slug="tender-watch", title="AI Tender Watch: open Canadian public-sector opportunities", short="Tender Watch (auto-updated)", tag="Live feed",
            summary=f"Open CanadaBuys notices that mention AI, machine learning or related work, collected automatically. Last checked {fmt_date(T['checked'])}.",
            keywords=["tenders", "CanadaBuys", "RFP", "procurement", "opportunities", "bids"],
            body=f"""
We scan every open tender notice published on CanadaBuys each week and list the ones that mention AI, machine learning, chatbots, automated decisions or data science. Matching is by keyword, so some notices are only loosely related. **Always read the full notice and its amendments on the official site: closing dates and terms change.**

| Closes | Notice | Buyer | Type | Number |
|---|---|---|---|---|
{rows}

{len(T["items"])} open notices matched on {fmt_date(T['checked'])}.

## Other places to look

- [CanadaBuys](https://canadabuys.canada.ca/) for federal opportunities, and provincial portals such as Ontario's [Tenders Portal](https://ontariotenders.app.jaggaer.com/).
- [Innovative Solutions Canada](https://ised-isde.canada.ca/site/innovative-solutions-canada/en) challenges, where government buys R&D. See our [guide](/procurement/innovative-solutions-canada/).
- [SAM.gov](https://sam.gov/) (US federal), [Tenders Electronic Daily](https://ted.europa.eu/) (EU) and [Find a Tender](https://www.find-tender.service.gov.uk/) (UK).

*Contains information licensed under the [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada).*
"""))

def main():
    cf = SRC / "blogdata" / "charts.json"
    if cf.exists():
        CHARTS.update(json.loads(cf.read_text()))
    sections = load_sections()
    add_generated(sections)
    for key, sec in sections.items():
        sec.setdefault("url", f"/{key}/")
    # clean generated folders
    for key in [k for k, s in sections.items() if not s.get("standalone")] + ["search", "sitemap"]:
        d = ROOT / (sections[key]["url"].strip("/") if key in sections else key)
        if d.exists() and d.is_dir() and d.name not in ("assets", "site-src", ".git", ".github", ""):
            shutil.rmtree(d)
    allpages = {}
    for key, sec in sections.items():
        sec.setdefault("url", f"/{key}/")
        for p in sec["pages"]:
            p["url"] = p.get("url") or f'{sec["url"]}{p["slug"]}/'
            p["section"] = key
            allpages[p["url"]] = p
    apply_images(sections)
    # Every section and page keeps its illustration. Analysis pieces without one fall back to a
    # preview figure drawn from their own data.
    import figures
    figs = figures.write_figures(sections["blog"]["pages"], CHARTS, ROOT / "assets" / "blog" / "fig")
    for p in sections["blog"]["pages"]:
        if not p.get("hero") and p["url"] in figs:
            p["hero"] = (figs[p["url"]], "Chart preview: " + p["title"])
    write_ics(sections)
    fsecs, fpages = load_fr()
    fpages.update(generated_fr())
    FR_URLS.update(fpages); FR_URLS.update(fsecs); FR_URLS.add("/")
    urls = []
    for key, sec in sections.items():
        if not sec.get("standalone"):
            write(sec["url"], render_section(sec)); urls.append(sec["url"])
        for p in sec["pages"]:
            write(p["url"], render_page(p, sec, allpages)); urls.append(p["url"])

    build_fr(sections, allpages, urls)

    # home, search, sitemap, 404
    import home
    write("/", home.render(sections, head, footer, md, esc, card, REVIEWED, chart_html=chart_html, charts=CHARTS)); urls.insert(0, "/")
    idx = [{"t": p["title"], "u": p["url"], "s": sections[p["section"]]["title"], "d": p["summary"],
            "k": " ".join(p.get("keywords", []))} for p in allpages.values()]
    idx += [{"t": s["title"], "u": s["url"], "s": "Section", "d": s["summary"], "k": ""} for s in sections.values() if not s.get("standalone")]
    (ROOT / "assets" / "search-index.json").write_text(json.dumps(idx, ensure_ascii=False))
    write("/search/", home.render_search(head, footer)); urls.append("/search/")
    write("/sitemap/", home.render_sitemap(sections, head, footer, esc)); urls.append("/sitemap/")
    (ROOT / "404.html").write_text(home.render_404(head, footer))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{REVIEWED_ISO}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm)
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    (ROOT / "assets" / "site.css").write_text(CSS)
    (ROOT / "assets" / "charts.js").write_text((SRC / "charts.js").read_text())
    print(f"Built {len(urls)} pages ({len(allpages)} articles in {len(sections)} sections).")


# ---------- French edition ----------
MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juill.", "août", "sept.", "oct.", "nov.", "déc."]
def fmt_date_fr(d):
    from datetime import date, datetime
    for f in ("%d %B %Y", "%d %b %Y"):
        try:
            d = datetime.strptime(d, f).date().isoformat(); break
        except Exception:
            pass
    try:
        x = date.fromisoformat(d)
        return f"{'1er' if x.day == 1 else x.day} {MOIS[x.month-1]} {x.year}"
    except Exception:
        return d or "s.d."

def generated_fr():
    """French versions of the two weekly pages. Item titles stay in the language of the source."""
    out, data = {}, SRC / "data"
    lf = data / "latest.json"
    if lf.exists():
        L = json.loads(lf.read_text())
        rows = "\n".join(f'| {fmt_date_fr(i["date"])} | {i["where"]} | [{i["title"].replace("|", "/")}]({i["link"]}) |'
                         for i in L["items"] if i["kind"] == "regulation")
        res = "\n".join(f'- [{i["title"]}]({i["link"]}) ({fmt_date_fr(i["date"])})' for i in L["items"] if i["kind"] == "research")
        feeds = ", ".join(sorted({i["source"] for i in L["items"]}))
        out["/watch/latest/"] = dict(title="Les dernières nouvelles des sources officielles", short="Dernières nouvelles (mise à jour automatique)",
            summary=f"Des avis liés à l'IA publiés par des gouvernements et des organismes de normalisation, recueillis automatiquement. Dernière vérification : {fmt_date_fr(L['checked'])}.",
            body=f"""
Notre chaîne de collecte met cette page à jour chaque semaine. Elle répertorie les nouveaux éléments liés à l'IA publiés par des sources officielles, du plus récent au plus ancien, avec un lien vers l'original. Les titres sont donnés dans la langue de la source. Les éléments de cette page **n'ont pas encore été examinés** : les notes de la [Veille IA](/watch/) sont celles que nous avons lues, vérifiées et expliquées.

## Avis des gouvernements et des organismes de réglementation

| Date | Territoire | Élément |
|---|---|---|
{rows}

## Nouvelles recherches sur la gouvernance de l'IA (prépublications arXiv, non évaluées par les pairs)

{res}

Sources vérifiées : {feeds}. Dernière vérification : {fmt_date_fr(L['checked'])}. Les notes de la Veille IA sont rédigées et vérifiées par notre équipe.
""")
    tf = data / "tenders.json"
    if tf.exists():
        T = json.loads(tf.read_text())
        rows = "\n".join(f'| {fmt_date_fr(t["closes"])} | [{t["title"].replace("|", "/")}]({t["url"]}) | {t["buyer"]} | {t["type"] or t["method"]} | {t["number"]} |'
                         for t in T["items"])
        out["/procurement/tender-watch/"] = dict(title="Veille des appels d'offres en IA : occasions ouvertes dans le secteur public canadien", short="Veille des appels d'offres (mise à jour automatique)",
            summary=f"Les avis ouverts sur CanadaBuys qui mentionnent l'IA, l'apprentissage automatique ou des travaux connexes, recueillis automatiquement. Dernière vérification : {fmt_date_fr(T['checked'])}.",
            body=f"""
Chaque semaine, nous parcourons tous les avis d'appel d'offres ouverts publiés sur CanadaBuys et retenons ceux qui mentionnent l'IA, l'apprentissage automatique, les agents conversationnels, les décisions automatisées ou la science des données. La sélection se fait par mots-clés; certains avis n'ont donc qu'un lien ténu. Les titres sont donnés tels qu'ils sont publiés. **Lisez toujours l'avis complet et ses modifications sur le site officiel : les dates de clôture et les conditions changent.**

| Clôture | Avis | Acheteur | Type | Numéro |
|---|---|---|---|---|
{rows}

{len(T["items"])} avis ouverts retenus le {fmt_date_fr(T['checked'])}.

## Autres endroits où chercher

- [AchatsCanada](https://achatscanada.canada.ca/) pour les occasions fédérales, et les portails provinciaux comme le [portail des appels d'offres de l'Ontario](https://ontariotenders.app.jaggaer.com/).
- Les défis de [Solutions innovatrices Canada](https://ised-isde.canada.ca/site/solutions-innovatrices-canada/fr), où le gouvernement achète de la R-D. Voir notre [guide](/procurement/innovative-solutions-canada/).
- [SAM.gov](https://sam.gov/) (gouvernement fédéral américain), [Tenders Electronic Daily](https://ted.europa.eu/) (Union européenne) et [Find a Tender](https://www.find-tender.service.gov.uk/) (Royaume-Uni).

*Contient des renseignements visés par la [Licence du gouvernement ouvert – Canada](https://ouvert.canada.ca/fr/licence-du-gouvernement-ouvert-canada).*
""")
    return out

def write_ics(sections):
    """Subscribable feed of the dated rows in the compliance calendar."""
    from datetime import datetime, timedelta
    cal = next(p for p in sections["watch"]["pages"] if p.get("slug") == "calendar")
    ev = []
    for line in cal["body"].splitlines():
        m = re.match(r"\|\s*(\d{1,2} \w{3} \d{4})\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if not m:
            continue
        d = datetime.strptime(m.group(1), "%d %b %Y").date()
        link = re.search(r"\]\((/[^)]+)\)", m.group(3))
        text = re.sub(r"\s*\[Details\]\([^)]+\)", "", m.group(3)).replace("*", "")
        url = "https://alenza.dev" + (link.group(1) if link else "/watch/calendar/")
        esc_ = lambda t: t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
        uid = f"{d:%Y%m%d}-{re.sub(r'[^a-z0-9]+', '-', m.group(2).lower()).strip('-')}@alenza.dev"
        ev.append("\r\n".join([
            "BEGIN:VEVENT", f"UID:{uid}", "DTSTAMP:20261204T000000Z",
            f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{d + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{esc_(m.group(2) + ': ' + text)[:220]}", f"DESCRIPTION:{esc_(text)} Details: {url}", f"URL:{url}",
            "TRANSP:TRANSPARENT", "END:VEVENT"]))
    body = "\r\n".join(["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ALENZA CODES//AI compliance calendar//EN",
                         "CALSCALE:GREGORIAN", "X-WR-CALNAME:AI compliance dates (ALENZA CODES)", *ev, "END:VCALENDAR"]) + "\r\n"
    def fold(line):  # RFC 5545: lines longer than 75 octets continue with a leading space
        out, cur = [], ""
        for ch in line:
            if len((cur + ch).encode()) > 74:
                out.append(cur); cur = " "
            cur += ch
        return "\r\n".join(out + [cur])
    body = "\r\n".join(fold(l) for l in body.split("\r\n"))
    (ROOT / "assets" / "alenza-ai-deadlines.ics").write_text(body, newline="")
    return len(ev)

def load_fr():
    import importlib.util
    secs, pages = {}, {}
    for f in sorted((SRC / "content_fr").glob("lot*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        secs.update(getattr(m, "SECTIONS", {})); pages.update(m.PAGES)
    return secs, pages

HREF = re.compile(r'(<a\b[^>]*?)href="(/[^"#?]*)([^"]*)"')
def localize(html):
    """Point internal links at the French page when one exists; leave the rest in English."""
    def sub(m):
        pre, path, rest = m.groups()
        if "data-keep" in pre or path.startswith(("/assets/", "/fr/")):
            return m.group(0)
        if path == "/" or path in FR_URLS:
            return f'{pre}href="/fr{path}{rest}"'
        return m.group(0)
    html = HREF.sub(sub, html)
    return html.replace(" data-keep", "")

def en_marker(html):
    """Mark links to pages that are only in English, for screen readers and sighted readers."""
    def sub(m):
        a = m.group(0)
        path = re.search(r'href="(/[^"#?]*)', a)
        if not path or path.group(1).startswith(("/fr/", "/assets/")) or "class=" in a:
            return a
        return a.replace("<a ", '<a hreflang="en" ', 1)
    return re.sub(r'<a\b[^>]*>', sub, html)

def fr_typo(t):
    """French spacing: a non-breaking space before colons and inside guillemets."""
    return t.replace(" : ", "\u00a0: ").replace(" :**", "\u00a0:**").replace("« ", "«\u00a0").replace(" »", "\u00a0»")

def render_page_fr(p, fp, sec, fsec):
    fp = {k: fr_typo(v) if isinstance(v, str) else v for k, v in fp.items()}
    body = md(fp["body"])
    body = re.sub(r"<p>\[\[chart:([\w-]+)\]\]</p>", lambda m: chart_html(m.group(1)), body)
    if p.get("html"):
        body += '<p class="note">L\'outil ci-dessous est offert en anglais pour le moment.</p>' + p["html"]
    sources = p.get("sources") or []
    src_html = ""
    if sources:
        src_html = '<section class="sources"><h2>Sources</h2><ol>' + "".join(
            f'<li><a href="{esc(u)}" rel="noopener" hreflang="en">{esc(n)}</a></li>' for n, u in sources) + "</ol></section>"
    sib = [q for q in sec["pages"] if q["url"] in FR_URLS]
    side = ('<aside class="side"><strong><a href="' + sec["url"] + '">' + esc(fsec["title"] if fsec else FR_SECTION_NAMES.get(p["section"], sec["title"])) + '</a></strong><ul>' + "".join(
        f'<li><a href="{q["url"]}"' + (' aria-current="page"' if q["url"] == p["url"] else "") + f'>{esc(FR_PAGES[q["url"]].get("short") or FR_PAGES[q["url"]]["title"])}</a></li>'
        for q in sib) + "</ul></aside>")
    rel = [q for q in sib if q["url"] != p["url"]][:3]
    rel_html = ('<section class="related"><h2>À lire aussi</h2><div class="rows">' + "".join(
        f'<a class="row" href="{q["url"]}"><h3>{esc(FR_PAGES[q["url"]]["title"])}</h3><p>{esc(FR_PAGES[q["url"]]["summary"])}</p></a>'
        for q in rel) + "</div></section>") if rel else ""
    mins = max(1, round(words(fp["body"]) / 200))
    note = f'<p class="note">{esc(fp["disclaimer"])}</p>' if fp.get("disclaimer") else ""
    facts = [(k, fp[f]) for k, f in (("Territoire", "where"), ("Statut", "status"), ("Personnes visées", "affects")) if fp.get(f)]
    if facts:
        if p.get("sources"):
            facts.append(("Source principale", f'<a href="{esc(p["sources"][0][1])}" lang="en">{esc(p["sources"][0][0])}</a>'))
        if p.get("checked"):
            facts.append(("Date de vérification", esc(fmt_date_fr(p["checked"]))))
        note += '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v if k in ('Source principale', 'Date de vérification') else esc(fr_typo(v))}</dd></div>" for k, v in facts) + "</dl>"
    hero = ""
    if p.get("hero") and p.get("section") != "interactive":
        hero = f'<img class="sechero" src="{p["hero"][0]}" alt="{esc(fp.get("hero_alt") or p["hero"][1])}">'
    kicker = fsec["title"] if fsec else FR_SECTION_NAMES.get(p["section"], sec["title"])
    fr_url = "/fr" + p["url"]
    out = head(fp["title"], fp["summary"], fr_url, lang="fr")
    out += f"""<main id="main" class="wrap page">
{crumbs([(fsec["title"] if fsec else FR_SECTION_NAMES.get(p["section"], sec["title"]), sec["url"]), (fp.get("short") or fp["title"], None)], "fr")}
<div class="layout"><article class="prose{" app" if p.get("section") == "interactive" else ""}">
<h1>{esc(fp["title"])}</h1>
<p class="deck">{esc(fp["summary"])}</p>
<p class="meta">{'Par <a href="/capability-statement/#fondateur">John Khan</a>. Publié le 3 déc. 2026. ' + str(mins) + ' minutes de lecture. ' if p.get("section") == "blog" else ""}<a href="{p["url"]}" data-keep hreflang="en" lang="en">English version</a></p>
{hero}
{note}
{body}
{AUTHOR_FR if p.get("section") == "blog" else ""}
{src_html}
<p class="trnote">Cette page est une traduction de la version anglaise. En cas d'écart, la version anglaise fait foi. Les liens marqués « en anglais » mènent à des pages qui ne sont pas encore traduites.</p>
</article>{side}</div>
{rel_html}
</main>"""
    if 'class="chart"' in out:
        out += '<script src="/assets/charts.js" defer></script>'
    out += footer("fr")
    return en_marker(localize(out))

def render_section_fr(sec, fsec):
    def item(q):
        f = FR_PAGES[q["url"]]
        img = f'<img src="{q["hero"][0]}" alt="" loading="lazy">' if q.get("hero") else ""
        return f'<a class="{"tile" if img else "row"}" href="{q["url"]}">{img}<h3>{esc(f["title"])}</h3><p>{esc(f["summary"])}</p></a>'
    def block(ps):
        if not ps:
            return ""
        t = len(ps) > 1 and all(q.get("hero") for q in ps)
        return f'<div class="{"tiles" if t else "rows"}">' + "".join(item(q) for q in ps) + "</div>"
    done = [q for q in sec["pages"] if q["url"] in FR_URLS]
    gmap = fsec.get("groups") or {}
    blocks = ""
    if gmap and sec.get("groups"):
        for g in sec["groups"]:
            ps = [q for q in done if q.get("group") == g]
            if ps:
                blocks += f'<h2 class="gh">{esc(gmap.get(g, g))}</h2>' + block(ps)
    else:
        blocks = block(done)
    rest = [q for q in sec["pages"] if q["url"] not in FR_URLS]
    more = ""
    if rest:
        more = '<h2 class="gh">En anglais pour le moment</h2><ul class="enlist">' + "".join(
            f'<li><a href="{q["url"]}" lang="en">{esc(q["title"])}</a></li>' for q in rest) + "</ul>"
    hero = f'<img class="sechero" src="{sec["hero"][0]}" alt="">' if sec.get("hero") else ""
    import glance
    glance_fr = ""
    if sec["url"] == "/world/":
        glance_fr = glance.world_matrix_fr(sec, FR_PAGES, fsec.get("groups", {}))
    elif sec["url"] == "/frameworks/":
        glance_fr = glance.frameworks_table_fr()
    out = head(fsec["title"], fsec["summary"], "/fr" + sec["url"], lang="fr")
    out += f"""<main id="main" class="wrap page">
{crumbs([(fsec["title"], None)], "fr")}
<header class="sechead"><h1>{esc(fsec["title"])}</h1><p class="deck">{esc(fsec["summary"])}</p></header>
{hero}<div class="prose wide secintro">{md(fr_typo(fsec.get("intro", "")))}</div>{glance_fr}
{blocks}
{f'<div class="prose wide secoutro">{md(fr_typo(fsec["outro"]))}</div>' if fsec.get("outro") else ""}
{more}
</main>"""
    return en_marker(localize(out + footer("fr")))

def render_home_fr(sections, allpages):
    import home
    return en_marker(localize(home.render_fr(sections, FR_PAGES, head, footer, esc, chart_html, CHARTS, fr_typo)))

FR_SECTION_NAMES = {"healthcare": "Conformité de l'IA en santé", "studio": "Studio", "services": "Services", "careers": "Carrières", "method": "Méthode ouverte", "watch": "Veille IA", "world": "Lois sur l'IA dans le monde", "frameworks": "Cadres et normes", "guides": "Guides de gouvernance", "glossary": "Glossaire", "risks": "Fiches de risques", "tools": "Répertoire d'outils", "researchers": "Chercheurs", "institutes": "Instituts", "procurement": "Approvisionnement", "sources": "Nos sources", "interactive": "Outils interactifs", "blog": "Analyses"}
FR_SECTIONS, FR_PAGES = {}, {}

def build_fr(sections, allpages, urls):
    FR_SECTIONS.update(load_fr()[0]); FR_PAGES.update(load_fr()[1]); FR_PAGES.update(generated_fr())
    missing = [u for u in FR_PAGES if u not in allpages]
    if missing:
        raise SystemExit(f"French pages with no English original: {missing}")
    if (ROOT / "fr").exists():
        shutil.rmtree(ROOT / "fr")
    for u, fp in FR_PAGES.items():
        p = allpages[u]; sec = sections[p["section"]]
        write("/fr" + u, render_page_fr(p, fp, sec, FR_SECTIONS.get(sec["url"]))); urls.append("/fr" + u)
    for su, fsec in FR_SECTIONS.items():
        sec = next(s for s in sections.values() if s["url"] == su)
        write("/fr" + su, render_section_fr(sec, fsec)); urls.append("/fr" + su)
    write("/fr/", render_home_fr(sections, allpages)); urls.append("/fr/")

if __name__ == "__main__":
    sys.path.insert(0, str(SRC))
    main()
