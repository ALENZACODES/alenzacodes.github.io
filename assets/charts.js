/* ALENZA charts: small, dependency-free, accessible SVG charts with tooltips,
   series toggles, a data table view and CSV download. Reads <script type="application/json" class="chart-data">. */
(function () {
  var PAL = ["#0b6e75", "#c48a1a", "#4c51a6", "#8a97a3", "#a14a73", "#3f7f4f", "#2f4a63"];
  var INK = "#172433", MUTED = "#566575", GRID = "#e4e9ee";
  function col(spec, i) { return (spec.colors && spec.colors[i]) || PAL[i % PAL.length]; }
  var NS = "http://www.w3.org/2000/svg";
  function el(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function fmt(v) { if (v == null || isNaN(v)) return "–"; var a = Math.abs(v); if (a >= 1e6) return (v / 1e6).toFixed(1) + "M"; if (a >= 1e4) return Math.round(v / 1e3) + "k"; if (a >= 1000) return v.toLocaleString("en-CA", {maximumFractionDigits: 0}); return (Math.round(v * 100) / 100).toLocaleString("en-CA"); }
  function step(range, count) { var raw = range / count, p = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / p; return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 2.5 ? 2.5 : n <= 5 ? 5 : 10) * p; }
  function scale(lo, hi, count) { if (hi === lo) hi = lo + 1; var st = step(hi - lo, count), a = Math.floor(lo / st) * st, b = Math.ceil(hi / st) * st, t = []; for (var v = a; v <= b + st / 2; v += st) t.push(Math.round(v * 1e6) / 1e6); return {min: a, max: b, ticks: t}; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (m) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[m]; }); }

  function draw(box, spec, on) {
    var wrap = box.querySelector(".chart-canvas"); wrap.innerHTML = "";
    var tip = box.querySelector(".chart-tip");
    var S = spec.series.filter(function (s, i) { return on[i]; });
    var W = Math.max(320, wrap.clientWidth || 700), horiz = spec.type === "hbar";
    var labW = horiz ? Math.min(260, Math.max(90, W * 0.36)) : 56;
    var H = horiz ? Math.max(180, spec.x.length * (20 + 10 * S.length) + 40) : (spec.h || (W < 520 ? 260 : 320));
    var m = {t: 10, r: 16, b: horiz ? 28 : 34, l: labW}, iw = W - m.l - m.r, ih = H - m.t - m.b;
    var svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img", "aria-label": spec.title}, wrap);
    var vals = []; S.forEach(function (s) { s.values.forEach(function (v) { if (v != null) vals.push(v); }); });
    var vmin = Math.min.apply(null, vals), vmax = Math.max.apply(null, vals);
    var lo = Math.min(0, vmin);
    if (spec.type === "line" && vmin > 0 && (vmax - vmin) < vmax * 0.6) lo = vmin - (vmax - vmin) * 0.25;
    var axis = scale(lo, vmax, horiz ? 4 : 5), mn = axis.min, mx = axis.max;
    var sc = function (v) { return (v - mn) / (mx - mn); };
    axis.ticks.forEach(function (tv) {
      var f = sc(tv);
      if (horiz) { var x = m.l + iw * f; el("line", {x1: x, x2: x, y1: m.t, y2: m.t + ih, stroke: GRID}, svg); var t = el("text", {x: x, y: H - 8, "text-anchor": "middle", "font-size": 12, fill: MUTED}, svg); t.textContent = fmt(tv); }
      else { var y = m.t + ih - ih * f; el("line", {x1: m.l, x2: m.l + iw, y1: y, y2: y, stroke: tv === 0 ? INK : GRID, "stroke-width": tv === 0 ? 1 : 1}, svg); var t2 = el("text", {x: m.l - 8, y: y + 4, "text-anchor": "end", "font-size": 12, fill: MUTED}, svg); t2.textContent = fmt(tv); }
    });
    function show(e, html) { tip.innerHTML = html; tip.style.display = "block"; var r = box.getBoundingClientRect(); tip.style.left = Math.min(e.clientX - r.left + 12, r.width - 220) + "px"; tip.style.top = (e.clientY - r.top + 12) + "px"; }
    function hide() { tip.style.display = "none"; }
    var n = spec.x.length;
    if (horiz) {
      var band = ih / n, bh = Math.min(22, (band - 6) / S.length);
      spec.x.forEach(function (lab, j) {
        var ly = m.t + band * j + band / 2;
        var tl = el("text", {x: m.l - 8, y: ly + 4, "text-anchor": "end", "font-size": 13, fill: INK}, svg); tl.textContent = lab.length > 40 ? lab.slice(0, 38) + "…" : lab;
        S.forEach(function (s, k) {
          var v = s.values[j]; if (v == null) return; var ci = spec.series.indexOf(s);
          var y0 = m.t + band * j + (band - bh * S.length) / 2 + k * bh, w = iw * sc(v);
          var r = el("rect", {x: m.l, y: y0, width: Math.max(1, w), height: bh - 2, rx: 2, fill: col(spec, ci), tabindex: 0}, svg);
          var h = "<b>" + esc(lab) + "</b><br>" + esc(s.name) + ": " + fmt(v);
          r.addEventListener("mousemove", function (e) { show(e, h); }); r.addEventListener("mouseleave", hide);
          r.addEventListener("focus", function (e) { var b = r.getBoundingClientRect(); show({clientX: b.right, clientY: b.top}, h); }); r.addEventListener("blur", hide);
          if (S.length === 1 && n <= 16) { var vt = el("text", {x: m.l + w + 4, y: y0 + bh / 2 + 2, "font-size": 12, fill: INK}, svg); vt.textContent = fmt(v); }
        });
      });
    } else {
      var step = iw / n, every = Math.ceil(n / Math.max(4, Math.floor(iw / 64)));
      spec.x.forEach(function (lab, j) { if (j % every) return; var t = el("text", {x: m.l + step * j + step / 2, y: m.t + ih + 18, "text-anchor": "middle", "font-size": 12, fill: MUTED}, svg); t.textContent = lab; });
      if (spec.type === "bar") {
        var bw = Math.max(2, (step * 0.78) / S.length);
        S.forEach(function (s, k) {
          var ci = spec.series.indexOf(s);
          s.values.forEach(function (v, j) {
            if (v == null) return; var hgt = ih * (sc(v) - sc(Math.max(0, mn)));
            var r = el("rect", {x: m.l + step * j + step * 0.11 + k * bw, y: m.t + ih - ih * sc(v), width: bw - 1, height: Math.max(1, hgt), rx: 2, fill: col(spec, ci), tabindex: 0}, svg);
            var h = "<b>" + esc(spec.x[j]) + "</b><br>" + esc(s.name) + ": " + fmt(v);
            r.addEventListener("mousemove", function (e) { show(e, h); }); r.addEventListener("mouseleave", hide);
          });
        });
      } else {
        S.forEach(function (s) {
          var ci = spec.series.indexOf(s), d = "", pen = false;
          s.values.forEach(function (v, j) { if (v == null) { pen = false; return; } var x = m.l + step * j + step / 2, y = m.t + ih - ih * sc(v); d += (pen ? "L" : "M") + x + " " + y; pen = true; });
          el("path", {d: d, fill: "none", stroke: col(spec, ci), "stroke-width": 2.5, "stroke-linejoin": "round"}, svg);
        });
        var cross = el("line", {y1: m.t, y2: m.t + ih, stroke: MUTED, "stroke-dasharray": "3 3", visibility: "hidden"}, svg);
        var hit = el("rect", {x: m.l, y: m.t, width: iw, height: ih, fill: "transparent"}, svg);
        hit.addEventListener("mousemove", function (e) {
          var b = svg.getBoundingClientRect(), px = (e.clientX - b.left) * W / b.width, j = Math.max(0, Math.min(n - 1, Math.floor((px - m.l) / step)));
          var x = m.l + step * j + step / 2; cross.setAttribute("x1", x); cross.setAttribute("x2", x); cross.setAttribute("visibility", "visible");
          show(e, "<b>" + esc(spec.x[j]) + "</b>" + S.map(function (s) { return "<br><span style='color:" + col(spec, spec.series.indexOf(s)) + "'>■</span> " + esc(s.name) + ": " + fmt(s.values[j]); }).join(""));
        });
        hit.addEventListener("mouseleave", function () { hide(); cross.setAttribute("visibility", "hidden"); });
      }
    }
  }

  function table(spec) {
    var h = "<table><thead><tr><th></th>" + spec.series.map(function (s) { return "<th>" + esc(s.name) + "</th>"; }).join("") + "</tr></thead><tbody>";
    spec.x.forEach(function (x, j) { h += "<tr><th>" + esc(x) + "</th>" + spec.series.map(function (s) { return "<td>" + fmt(s.values[j]) + "</td>"; }).join("") + "</tr>"; });
    return h + "</tbody></table>";
  }

  document.querySelectorAll(".chart").forEach(function (box) {
    var spec = JSON.parse(box.querySelector(".chart-data").textContent), on = spec.series.map(function () { return true; });
    var legend = box.querySelector(".chart-legend");
    if (spec.series.length > 1) spec.series.forEach(function (s, i) {
      var b = document.createElement("button"); b.type = "button"; b.className = "lg"; b.setAttribute("aria-pressed", "true");
      b.innerHTML = "<i style='background:" + col(spec, i) + "'></i>" + esc(s.name);
      b.onclick = function () { if (on.filter(Boolean).length === 1 && on[i]) return; on[i] = !on[i]; b.setAttribute("aria-pressed", on[i]); draw(box, spec, on); };
      legend.appendChild(b);
    });
    var tb = box.querySelector(".chart-table"); tb.innerHTML = table(spec);
    box.querySelector(".tbl").onclick = function () { var o = tb.hidden; tb.hidden = !o; this.textContent = o ? "Hide table" : "Show data table"; };
    draw(box, spec, on);
    var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(function () { draw(box, spec, on); }, 150); });
  });
})();
