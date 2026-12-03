#!/usr/bin/env python3
"""Collect new AI items from official sources and open Canadian tenders.

Writes:
  site-src/data/latest.json   newest matching items from every feed (shown on /watch/latest/)
  site-src/data/inbox.json    items not seen before (candidates for drafting)
  site-src/data/seen.json     ids already collected
  site-src/data/tenders.json  open AI-related CanadaBuys tenders (shown on /procurement/tender-watch/)

Standard library only. Run:  python3 site-src/pipeline/collect.py
"""
import csv, io, json, re, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html import unescape
from html.entities import name2codepoint
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DATA.mkdir(exist_ok=True)
CFG = json.loads((HERE / "sources.json").read_text())
UA = {"User-Agent": "alenza.dev AI Watch (+https://alenza.dev/watch/; john@alenza.dev)"}
NS = {"a": "http://www.w3.org/2005/Atom"}

def get(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def clean(s, n=400):
    s = unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n] + ("…" if len(s) > n else "")

def iso(d):
    for fmt in ("%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y %H:%M:%S %Z", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d"):
        try:
            return datetime.strptime(d.strip(), fmt).date().isoformat()
        except Exception:
            pass
    m = re.search(r"\d{4}-\d{2}-\d{2}", d or "")
    return m.group(0) if m else ""

def parse(feed, raw):
    t = feed["type"]
    if t == "federalregister":
        for r in json.loads(raw)["results"]:
            yield dict(title=r["title"], link=r["html_url"], date=r.get("publication_date", ""),
                       summary=clean(r.get("abstract") or ""), doctype=r.get("type", ""))
        return
    raw = raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw
    raw = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)(\w+);", lambda m: f"&#{name2codepoint[m.group(1)]};" if m.group(1) in name2codepoint else "", raw)
    root = ET.fromstring(raw.encode("utf-8"))
    if t == "rss":
        for it in root.iter("item"):
            yield dict(title=clean(it.findtext("title"), 300), link=(it.findtext("link") or "").strip(),
                       date=iso(it.findtext("pubDate") or ""), summary=clean(it.findtext("description")))
    else:  # atom, canadanews, arxiv
        for e in root.findall("a:entry", NS):
            link = e.find("a:link[@rel='alternate']", NS)
            if link is None:
                link = e.find("a:link", NS)
            yield dict(title=clean(e.findtext("a:title", "", NS), 300), link=link.get("href") if link is not None else "",
                       date=iso(e.findtext("a:published", "", NS) or e.findtext("a:updated", "", NS)),
                       summary=clean(e.findtext("a:summary", "", NS) or e.findtext("a:content", "", NS)))

def relevant(item, kind):
    if kind == "research":
        return True
    text = f' {item["title"]} {item["summary"]} '.lower()
    return any(k in text for k in CFG["keywords"])

def collect_feeds():
    seen = set(json.loads((DATA / "seen.json").read_text())) if (DATA / "seen.json").exists() else set()
    latest, inbox, errors = [], [], []
    for f in CFG["feeds"]:
        try:
            items = [i for i in parse(f, get(f["url"])) if i["link"] and relevant(i, f["kind"])]
        except Exception as e:
            errors.append(f'{f["id"]}: {e}')
            continue
        for i in items[:15]:
            i.update(source=f["name"], where=f["where"], kind=f["kind"], id=i["link"])
            latest.append(i)
            if i["id"] not in seen:
                inbox.append(i); seen.add(i["id"])
    latest.sort(key=lambda x: x["date"], reverse=True)
    stamp = datetime.now(timezone.utc).date().isoformat()
    (DATA / "latest.json").write_text(json.dumps({"checked": stamp, "items": latest[:80], "errors": errors}, indent=1, ensure_ascii=False))
    old = json.loads((DATA / "inbox.json").read_text()) if (DATA / "inbox.json").exists() else []
    (DATA / "inbox.json").write_text(json.dumps(old + inbox, indent=1, ensure_ascii=False))
    (DATA / "seen.json").write_text(json.dumps(sorted(seen), indent=0))
    print(f"feeds: {len(latest)} relevant items, {len(inbox)} new, {len(errors)} errors")
    for e in errors:
        print("  ! " + e)

def collect_tenders():
    t = CFG["tenders"]
    pat = re.compile(t["pattern"])
    today = datetime.now(timezone.utc).date().isoformat()
    rows = csv.DictReader(io.StringIO(get(t["canadabuys_open"], 120).decode("utf-8-sig")))
    out = []
    for x in rows:
        text = x["title-titre-eng"] + " " + x["tenderDescription-descriptionAppelOffres-eng"]
        close = (x["tenderClosingDate-appelOffresDateCloture"] or "")[:10]
        if not pat.search(text) or (close and close < today):
            continue
        sol = x["solicitationNumber-numeroSollicitation"] or x["referenceNumber-numeroReference"]
        out.append(dict(title=x["title-titre-eng"].strip(), buyer=x["contractingEntityName-nomEntitContractante-eng"].strip(),
                        closes=close, published=(x["publicationDate-datePublication"] or "")[:10],
                        type=x["noticeType-avisType-eng"], method=x["procurementMethod-methodeApprovisionnement-eng"],
                        region=x["regionsOfDelivery-regionsLivraison-eng"], number=sol,
                        url=x["noticeURL-URLavis-eng"].strip() or f"https://canadabuys.canada.ca/en/tender-opportunities?search_filter={sol}",
                        summary=clean(x["tenderDescription-descriptionAppelOffres-eng"], 280)))
    out.sort(key=lambda r: r["closes"] or "9999")
    (DATA / "tenders.json").write_text(json.dumps({"checked": today, "items": out}, indent=1, ensure_ascii=False))
    print(f"tenders: {len(out)} open AI-related notices")

if __name__ == "__main__":
    collect_feeds()
    try:
        collect_tenders()
    except Exception as e:
        print("tenders failed:", e, file=sys.stderr)
