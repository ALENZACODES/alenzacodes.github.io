"""Static SVG figures drawn from the site's own data, used in place of illustrations.

Each analysis piece gets a small figure made from its first chart, so the image on an
index page is a preview of the evidence, not decoration."""
import math, re
from html import escape

INK, MUTED, GRID, SIGNAL, PRIOR = "#172433", "#6a7a8a", "#e4e9ee", "#0b6e75", "#aab6c1"
PAL = ["#0b6e75", "#c48a1a", "#4c51a6", "#8a97a3", "#a14a73", "#3f7f4f"]
W, H = 600, 400

def _frame(inner, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">'
            f'<rect width="{W}" height="{H}" fill="#f2f5f7"/>{inner}</svg>')

def _colors(spec):
    return spec.get("colors") or PAL

def figure_from_chart(spec):
    t, xs, S = spec["type"], spec["x"], spec["series"]
    vals = [v for s in S for v in s["values"] if v is not None]
    hi = max(vals) or 1
    lo = min(0, min(vals))
    if t == "line" and min(vals) > 0 and (hi - min(vals)) < hi * 0.6:
        lo = min(vals) - (hi - min(vals)) * 0.25
    L, R, T, B = 40, 40, 44, 48
    iw, ih = W - L - R, H - T - B
    y = lambda v: T + ih - ih * (v - lo) / (hi - lo)
    out = [f'<line x1="{L}" x2="{W-R}" y1="{T+ih}" y2="{T+ih}" stroke="{INK}" stroke-width="1.5"/>']
    for k in range(1, 4):
        yy = T + ih - ih * k / 4
        out.append(f'<line x1="{L}" x2="{W-R}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{GRID}"/>')
    C = _colors(spec)
    if t == "hbar":
        n = min(len(xs), 8)
        rows = sorted(range(len(xs)), key=lambda j: -(S[0]["values"][j] or 0))[:n]
        band = ih / n
        out = []
        for i, j in enumerate(rows):
            v = S[0]["values"][j] or 0
            w = (iw - 10) * v / hi
            yy = T + band * i + band * 0.18
            out.append(f'<rect x="{L}" y="{yy:.1f}" width="{max(2,w):.1f}" height="{band*0.64:.1f}" fill="{C[0] if i==0 else C[0]}" opacity="{1 if i==0 else 0.55}" rx="2"/>')
        out.append(f'<line x1="{L}" x2="{L}" y1="{T-6}" y2="{T+ih}" stroke="{INK}" stroke-width="1.5"/>')
    elif t == "bar":
        n, k = len(xs), len(S)
        step = iw / n
        bw = step * 0.78 / k
        for si, s in enumerate(S):
            for j, v in enumerate(s["values"]):
                if v is None: continue
                x = L + step * j + step * 0.11 + si * bw
                out.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{max(1,bw-1.5):.1f}" height="{max(1,y(lo)-y(v)):.1f}" fill="{C[si % len(C)]}" rx="1.5"/>')
    else:
        n = len(xs)
        step = iw / max(1, n - 1)
        for si, s in enumerate(S):
            pts = [(L + step * j, y(v)) for j, v in enumerate(s["values"]) if v is not None]
            if len(pts) < 2: continue
            d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
            out.append(f'<path d="{d}" fill="none" stroke="{C[si % len(C)]}" stroke-width="{4 if si==0 else 3}" stroke-linejoin="round" stroke-linecap="round"/>')
            a, b = pts[-1]
            out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="5.5" fill="{C[si % len(C)]}"/>')
    return _frame("".join(out), spec["title"])

def figure_thresholds():
    """Number line of training-compute thresholds in AI law (log scale)."""
    L, R = 60, 60
    x = lambda e: L + (W - L - R) * (e - 23) / 4
    out = [f'<line x1="{L}" x2="{W-R}" y1="230" y2="230" stroke="{INK}" stroke-width="1.5"/>']
    for e in range(23, 28):
        out.append(f'<line x1="{x(e)}" x2="{x(e)}" y1="222" y2="238" stroke="{INK}" stroke-width="1.5"/>')
        out.append(f'<text x="{x(e)}" y="268" text-anchor="middle" font-family="IBM Plex Sans,Arial" font-size="20" fill="{MUTED}">10<tspan dy="-9" font-size="13">{e}</tspan></text>')
    out.append(f'<circle cx="{x(25)}" cy="230" r="13" fill="{PAL[1]}"/>')
    for i in range(3):
        out.append(f'<circle cx="{x(26)}" cy="{230 - i*30}" r="13" fill="{SIGNAL}"/>')
    return _frame("".join(out), "Training-compute thresholds in AI law, from 10^25 to 10^26 operations")

def write_figures(posts, charts, outdir):
    """Write one SVG per analysis post; return {url: svg path}."""
    outdir.mkdir(parents=True, exist_ok=True)
    made = {}
    for p in posts:
        ids = re.findall(r"\[\[chart:([\w-]+)\]\]", p["body"])
        if p["slug"] == "compute-thresholds-in-ai-law":
            svg = figure_thresholds()
        elif ids and ids[0] in charts:
            svg = figure_from_chart(charts[ids[0]])
        else:
            continue
        f = outdir / f'{p["slug"]}.svg'
        f.write_text(svg)
        made[p["url"]] = "/" + str(f.relative_to(outdir.parent.parent.parent)).replace("\\", "/")
    return made
