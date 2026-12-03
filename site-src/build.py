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

ORDER = ["watch", "world", "frameworks", "healthcare", "researchers", "institutes",
         "guides", "glossary", "services", "method", "procurement", "work", "about-site"]

NAV = [("Blog", "/blog/"), ("Watch", "/watch/"), ("World", "/world/"), ("Frameworks", "/frameworks/"),
       ("Healthcare", "/healthcare/"), ("Tools", "/interactive/"), ("Guides", "/guides/"), ("Services", "/services/"), ("Careers", "/careers/")]

MD = markdown.Markdown(extensions=["tables", "sane_lists", "attr_list"])

def md(text):
    MD.reset()
    return MD.convert(text.strip())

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

def head(title, desc, path, extra=""):
    full = title if title.startswith("ALENZA") else f"{title} | ALENZA CODES"
    return f"""<!DOCTYPE html>
<html lang="en">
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
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="wrap bar-in">
  <a class="brand" href="/"><img src="/assets/logo.png" alt="" width="53" height="18">ALENZA CODES</a>
  <nav class="primary" aria-label="Main">{''.join(f'<a href="{u}"{" aria-current=page" if path.startswith(u) else ""}>{n}</a>' for n,u in NAV)}<a href="/search/" class="srch" aria-label="Search">Search</a></nav>
  <details class="mnav"><summary aria-label="Menu">Menu</summary><div>{''.join(f'<a href="{u}">{n}</a>' for n,u in NAV)}<a href="/researchers/">Researchers</a><a href="/method/">Method</a><a href="/glossary/">Glossary</a><a href="/institutes/">Institutes</a><a href="/procurement/">Procurement</a><a href="/risks/">Risk briefs</a><a href="/search/">Search</a></div></details>
</div></header>
"""

def footer():
    return f"""
<footer class="foot"><div class="wrap">
  <div class="fcols">
    <div><strong>Track</strong><a href="/blog/">Blog</a><a href="/interactive/">Interactive tools</a><a href="/watch/">AI Watch</a><a href="/watch/calendar/">Key dates</a><a href="/world/">World AI law</a><a href="/frameworks/">Frameworks</a></div>
    <div><strong>Sectors</strong><a href="/healthcare/">Healthcare AI</a><a href="/guides/">Governance guides</a><a href="/glossary/">Glossary</a><a href="/risks/">Risk briefs</a><a href="/tools/">Tool directory</a><a href="/sources/">Sources we follow</a></div>
    <div><strong>People</strong><a href="/researchers/">Researchers</a><a href="/institutes/">Institutes</a><a href="/outlook/">Founder's outlook</a><a href="/careers/">Careers</a></div>
    <div><strong>Work with us</strong><a href="/services/">Services</a><a href="/method/">Open method</a><a href="/capability-statement/">Capability statement</a><a href="/procurement/">Procurement</a><a href="/contact/">Contact</a></div>
  </div>
  <p class="fine">Information on this site is general and educational. It is not legal, medical, regulatory or financial advice; always confirm against the official source. Content reviewed {REVIEWED}. <a href="/legal/">Disclaimer &amp; privacy</a> · <a href="/sitemap/">Site map</a></p>
  <p class="fine">ALENZA CODES is a studio of 2846352 Ontario Inc., Toronto, Ontario, Canada. &copy; 2026</p>
</div></footer>
</body>
</html>
"""

def crumbs(items):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(parts) + '</nav>'

def words(text):
    return len(re.findall(r"\w+", text))

def card(p, sec, thumbs=False):
    tag = p.get("tag") or ""
    th = f'<img class="thumb" src="{p["hero"][0]}" alt="" loading="lazy">' if thumbs and p.get("hero") else ""
    return (f'<a class="card" href="{p["url"]}">' + th + (f'<span class="tag">{esc(tag)}</span>' if tag else "") +
            f'<h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p></a>')

CHARTS = {}
def chart_html(cid):
    c = CHARTS.get(cid)
    if not c:
        raise SystemExit(f"missing chart {cid}")
    note = f'<p class="chart-note">{esc(c["note"])}</p>' if c.get("note") else ""
    dl = f' · <a href="{c["csv"]}" download>Download data (CSV)</a>' if c.get("csv") else ""
    data = json.dumps({k: c[k] for k in ("type", "title", "x", "series")}, ensure_ascii=False).replace("</", "<\\/")
    return (f'<figure class="chart"><figcaption><strong>{esc(c["title"])}</strong></figcaption>'
            f'<div class="chart-legend"></div><div class="chart-canvas"></div><div class="chart-tip" role="status"></div>'
            f'<script type="application/json" class="chart-data">{data}</script>{note}'
            f'<p class="chart-src">Source: {esc(c["source"])}{dl} · <button type="button" class="tbl">Show data table</button></p>'
            f'<div class="chart-table" hidden></div></figure>')

def render_page(p, sec, allpages):
    body = md(p["body"])
    body = re.sub(r"<p>\[\[chart:([\w-]+)\]\]</p>", lambda m: chart_html(m.group(1)), body)
    if p.get("html"):
        body += p["html"]
    has_chart = "class=\"chart\"" in body
    if p.get("covers"):
        p.setdefault("_meta_extra", f'Covers {p["covers"]} · ')
    sources = p.get("sources") or []
    src_html = ""
    if sources:
        src_html = '<section class="sources"><h2>Official sources &amp; further reading</h2><ul>' + "".join(
            f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a></li>' for n, u in sources) + "</ul></section>"
    rel = []
    for r in p.get("related") or []:
        if r in allpages:
            rel.append(allpages[r])
    if not rel:
        sib = [q for q in sec["pages"] if q["url"] != p["url"]]
        i = next((k for k, q in enumerate(sec["pages"]) if q["url"] == p["url"]), 0)
        rel = (sib[i:] + sib[:i])[:3]
    rel_html = '<section class="related"><h2>Related</h2><div class="grid sm">' + "".join(card(q, sec) for q in rel[:4]) + "</div></section>"
    side = '<aside class="side"><strong><a href="' + sec["url"] + '">' + esc(sec["title"]) + '</a></strong><ul>' + "".join(
        f'<li><a href="{q["url"]}"' + (' aria-current="page"' if q["url"] == p["url"] else "") + f'>{esc(q.get("short") or q["title"])}</a></li>'
        for q in sec["pages"]) + "</ul></aside>"
    mins = max(1, round(words(p["body"]) / 220))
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
<div class="layout"><article class="prose">
<p class="kicker">{esc(p.get("tag") or sec["title"])}</p>
<h1>{esc(p["title"])}</h1>
<p class="deck">{esc(p["summary"])}</p>
<p class="meta">{p.get("_meta_extra","")}{"Published" if p.get("covers") else "Reviewed"} {REVIEWED} · {mins} min read</p>
{f'<img class="sechero" src="{p["hero"][0]}" alt="{esc(p["hero"][1])}">' if p.get("hero") and p.get("section") != "interactive" else ""}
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
    intro = md(sec.get("intro", ""))
    groups = sec.get("groups")
    if groups:
        blocks = ""
        for g in groups:
            ps = [p for p in sec["pages"] if p.get("group") == g]
            if ps:
                t = all(p.get("hero") and p.get("thumb", True) for p in ps)
                blocks += f'<h2 class="gh">{esc(g)}</h2><div class="grid">' + "".join(card(p, sec, t) for p in ps) + "</div>"
    else:
        t = all(p.get("hero") and p.get("thumb", True) for p in sec["pages"])
        blocks = '<div class="grid">' + "".join(card(p, sec, t) for p in sec["pages"]) + "</div>"
    hero = f'<img class="sechero{" whole" if "whiteboard" in sec["hero"][0] or sec["hero"][0].endswith(".png") else ""}" src="{sec["hero"][0]}" alt="{esc(sec["hero"][1])}" loading="eager">' if sec.get("hero") else ""
    out = head(sec["title"], sec["summary"], sec["url"])
    out += f"""<main id="main" class="wrap page">
{crumbs([(sec["title"], None)])}
<header class="sechead"><p class="kicker">{len(sec["pages"])} {sec.get("count_label", "pages")} · reviewed {REVIEWED}</p><h1>{esc(sec["title"])}</h1><p class="deck">{esc(sec["summary"])}</p></header>
{hero}<div class="prose wide">{intro}</div>
{blocks}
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
    urls = []
    for key, sec in sections.items():
        if not sec.get("standalone"):
            write(sec["url"], render_section(sec)); urls.append(sec["url"])
        for p in sec["pages"]:
            write(p["url"], render_page(p, sec, allpages)); urls.append(p["url"])

    # home, search, sitemap, 404
    import home
    write("/", home.render(sections, head, footer, md, esc, card, REVIEWED)); urls.insert(0, "/")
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

if __name__ == "__main__":
    sys.path.insert(0, str(SRC))
    main()
