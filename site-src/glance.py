"""At-a-glance summaries for section hubs."""
from html import escape

# How each jurisdiction governs AI, sorted into the five approaches used in our analysis.
# Source: the World pages on this site; see /blog/where-ai-laws-stand/ for definitions.
APPROACH = [
    ("Comprehensive AI law", "One statute that sorts AI by risk and sets duties for each tier.",
     ["european-union", "south-korea", "vietnam", "france", "germany", "italy", "spain"]),
    ("Framework or promotion law", "A law that sets national direction and coordination, with few hard duties.",
     ["japan", "taiwan"]),
    ("Targeted AI rules", "Rules for one slice of AI: hiring tools, frontier models, deepfakes, public-sector use.",
     ["ontario", "quebec", "california", "colorado", "new-york", "texas", "illinois", "china", "switzerland"]),
    ("Existing law and guidance", "Privacy, consumer, human-rights and sector law applied to AI, plus guidance.",
     ["canada", "british-columbia", "alberta", "united-states", "united-kingdom", "india", "singapore", "australia",
      "united-arab-emirates", "saudi-arabia", "israel", "africa"]),
    ("Comprehensive bill pending", "A risk-based AI bill that has not yet become law.", ["brazil"]),
]
NOTE = {"france": "via the EU AI Act", "germany": "via the EU AI Act", "italy": "EU AI Act plus a national law",
        "spain": "via the EU AI Act", "china": "layered administrative measures", "switzerland": "sector amendments"}

def world_matrix(sec):
    pages = {p["slug"]: p for p in sec["pages"]}
    regions = []
    for p in sec["pages"]:
        if p.get("group") and p["group"] not in regions:
            regions.append(p["group"])
    head = "".join(f'<th scope="col">{escape(r)}</th>' for r in regions)
    body = ""
    for name, desc, ids in APPROACH:
        cells = ""
        for r in regions:
            items = [pages[i] for i in ids if i in pages and pages[i].get("group") == r]
            cells += "<td>" + "".join(
                f'<a href="{q["url"]}">{escape(q.get("short") or q["title"])}</a>'
                + (f'<span class="nb">{escape(NOTE[q["slug"]])}</span>' if q["slug"] in NOTE else "")
                for q in items) + "</td>"
        body += f'<tr><th scope="row"><strong>{escape(name)}</strong><span>{escape(desc)}</span><em>{len(ids)}</em></th>{cells}</tr>'
    total = sum(len(i) for _, _, i in APPROACH)
    return (f'<figure class="glance"><figcaption><strong>How {total} jurisdictions govern AI</strong> '
            f'Each name links to its page. Approaches are defined in <a href="/blog/where-ai-laws-stand/">our analysis</a>; '
            f'download the <a href="/assets/interactive/ai-law-tracker.csv">data (CSV)</a>.</figcaption>'
            f'<div class="glance-scroll"><table><thead><tr><th scope="col">Approach</th>{head}</tr></thead><tbody>{body}</tbody></table></div></figure>')

FRAMEWORKS = [
    ("EU AI Act", "/frameworks/eu-ai-act-overview/", "European Union, 2024", "Law (regulation)", "Yes, for AI placed on or used in the EU market", "Conformity assessment for high-risk systems"),
    ("NIST AI RMF 1.0", "/frameworks/nist-ai-rmf/", "NIST (US), 2023", "Voluntary framework", "No", "No"),
    ("ISO/IEC 42001", "/frameworks/iso-iec-42001/", "ISO and IEC, 2023", "Management-system standard", "No, unless required by contract", "Yes, third-party certification"),
    ("ISO/IEC 23894", "/frameworks/iso-iec-23894/", "ISO and IEC, 2023", "Guidance standard", "No", "No"),
    ("ISO/IEC 42005", "/frameworks/iso-iec-42005/", "ISO and IEC, 2025", "Guidance standard", "No", "No"),
    ("Directive on Automated Decision-Making", "/frameworks/canada-directive-adm/", "Treasury Board of Canada", "Policy directive", "Yes, for federal institutions", "No; the impact assessment is mandatory"),
    ("Framework Convention on AI", "/frameworks/council-of-europe-convention/", "Council of Europe, 2024", "International treaty", "Yes, for states that ratify", "No"),
    ("OECD AI Principles", "/frameworks/oecd-ai-principles/", "OECD, 2019, updated 2024", "Intergovernmental recommendation", "No", "No"),
    ("OWASP Top 10 for LLM Applications", "/frameworks/owasp-llm-top-10/", "OWASP", "Security guidance", "No", "No"),
]

def frameworks_table():
    rows = "".join(
        f'<tr><th scope="row"><a href="{u}">{escape(n)}</a></th><td>{escape(by)}</td><td>{escape(kind)}</td><td>{escape(bind)}</td><td>{escape(cert)}</td></tr>'
        for n, u, by, kind, bind, cert in FRAMEWORKS)
    return ('<figure class="glance"><figcaption><strong>The main instruments, side by side</strong> '
            'Whether each one binds you, and whether you can be certified against it.</figcaption>'
            '<div class="glance-scroll"><table><thead><tr><th scope="col">Instrument</th><th scope="col">From</th>'
            '<th scope="col">Type</th><th scope="col">Legally binding?</th><th scope="col">Certification?</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></figure>')

# French edition
APPROACH_FR = {
    "Comprehensive AI law": ("Loi complète sur l'IA", "Une loi unique qui classe l'IA selon le risque et fixe des obligations pour chaque niveau."),
    "Framework or promotion law": ("Loi-cadre ou de promotion", "Une loi qui fixe une orientation et une coordination nationales, avec peu d'obligations strictes."),
    "Targeted AI rules": ("Règles ciblées sur l'IA", "Des règles pour un aspect précis de l'IA : outils d'embauche, modèles de pointe, hypertrucages, usage public."),
    "Existing law and guidance": ("Droit existant et orientations", "Le droit de la vie privée, de la consommation, des droits de la personne et des secteurs appliqué à l'IA, avec des orientations."),
    "Comprehensive bill pending": ("Projet de loi complet à l'étude", "Un projet de loi sur l'IA fondé sur le risque qui n'est pas encore devenu loi."),
}
NOTE_FR = {"france": "par le règlement européen", "germany": "par le règlement européen", "italy": "règlement européen et loi nationale",
           "spain": "par le règlement européen", "china": "mesures administratives superposées", "switzerland": "modifications sectorielles"}

def world_matrix_fr(sec, fr_pages, region_names):
    pages = {p["slug"]: p for p in sec["pages"]}
    regions = []
    for p in sec["pages"]:
        if p.get("group") and p["group"] not in regions:
            regions.append(p["group"])
    head = "".join(f'<th scope="col">{escape(region_names.get(r, r))}</th>' for r in regions)
    body = ""
    for name, _, ids in APPROACH:
        fname, fdesc = APPROACH_FR[name]
        cells = ""
        for r in regions:
            items = [pages[i] for i in ids if i in pages and pages[i].get("group") == r]
            cells += "<td>" + "".join(
                f'<a href="{q["url"]}">{escape((fr_pages.get(q["url"]) or {}).get("short") or (fr_pages.get(q["url"]) or {}).get("title") or q.get("short") or q["title"])}</a>'
                + (f'<span class="nb">{escape(NOTE_FR[q["slug"]])}</span>' if q["slug"] in NOTE_FR else "")
                for q in items) + "</td>"
        body += f'<tr><th scope="row"><strong>{escape(fname)}</strong><span>{escape(fdesc)}</span><em>{len(ids)}</em></th>{cells}</tr>'
    total = sum(len(i) for _, _, i in APPROACH)
    return (f'<figure class="glance"><figcaption><strong>Comment {total} territoires encadrent l\'IA</strong> '
            f'Chaque nom renvoie à sa page. Les approches sont définies dans <a href="/blog/where-ai-laws-stand/">notre analyse</a>; '
            f'téléchargez les <a href="/assets/interactive/ai-law-tracker.csv" hreflang="en">données (CSV, en anglais)</a>.</figcaption>'
            f'<div class="glance-scroll"><table><thead><tr><th scope="col">Approche</th>{head}</tr></thead><tbody>{body}</tbody></table></div></figure>')

FRAMEWORKS_FR = {
    "/frameworks/eu-ai-act-overview/": ("Règlement européen sur l'IA", "Union européenne, 2024", "Loi (règlement)", "Oui, pour l'IA mise sur le marché ou utilisée dans l'UE", "Évaluation de la conformité des systèmes à haut risque"),
    "/frameworks/nist-ai-rmf/": ("NIST AI RMF 1.0", "NIST (États-Unis), 2023", "Cadre volontaire", "Non", "Non"),
    "/frameworks/iso-iec-42001/": ("ISO/IEC 42001", "ISO et CEI, 2023", "Norme de système de management", "Non, sauf exigence contractuelle", "Oui, certification par une tierce partie"),
    "/frameworks/iso-iec-23894/": ("ISO/IEC 23894", "ISO et CEI, 2023", "Norme d'orientation", "Non", "Non"),
    "/frameworks/iso-iec-42005/": ("ISO/IEC 42005", "ISO et CEI, 2025", "Norme d'orientation", "Non", "Non"),
    "/frameworks/canada-directive-adm/": ("Directive sur la prise de décisions automatisée", "Conseil du Trésor du Canada", "Directive de politique", "Oui, pour les institutions fédérales", "Non; l'évaluation de l'incidence est obligatoire"),
    "/frameworks/council-of-europe-convention/": ("Convention-cadre sur l'IA", "Conseil de l'Europe, 2024", "Traité international", "Oui, pour les États qui la ratifient", "Non"),
    "/frameworks/oecd-ai-principles/": ("Principes de l'OCDE sur l'IA", "OCDE, 2019, mis à jour en 2024", "Recommandation intergouvernementale", "Non", "Non"),
    "/frameworks/owasp-llm-top-10/": ("OWASP Top 10 pour les applications de LLM", "OWASP", "Orientations de sécurité", "Non", "Non"),
}

def frameworks_table_fr():
    rows = "".join(
        f'<tr><th scope="row"><a href="{u}">{escape(FRAMEWORKS_FR[u][0])}</a></th>' + "".join(f"<td>{escape(c)}</td>" for c in FRAMEWORKS_FR[u][1:]) + "</tr>"
        for _, u, *_ in FRAMEWORKS)
    return ('<figure class="glance"><figcaption><strong>Les principaux instruments, côte à côte</strong> '
            'Lesquels vous lient, et lesquels permettent une certification.</figcaption>'
            '<div class="glance-scroll"><table><thead><tr><th scope="col">Instrument</th><th scope="col">Origine</th>'
            '<th scope="col">Type</th><th scope="col">Juridiquement contraignant?</th><th scope="col">Certification?</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></figure>')
