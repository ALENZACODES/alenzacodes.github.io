import csv, json
from pathlib import Path

SECTION = {
    "key": "interactive", "title": "Interactive tools",
    "summary": "Free, interactive tools for AI governance: an AI law tracker, an EU AI Act deadline explorer, a high-risk screening tool and a governance self-assessment.",
    "hero": ("/assets/img/tools-hero.jpg", "Illustration: a toolbox holding a magnifying glass, a gauge, a shield and a checklist"),
    "intro": """
Everything runs in your browser. **Nothing you enter is sent anywhere or stored.** Each tool shows its sources, and its data can be downloaded.

These tools help you orient yourself. They are not legal advice, and none of them can tell you that a system is compliant or safe.
""",
}

D = Path(__file__).resolve().parent.parent / "interactive-data"
def rows(name):
    with open(D / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def J(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

LAW = [{k: r[k] for k in ("jurisdiction_id", "jurisdiction_name", "jurisdiction_level", "region", "governance_model_reported", "summary_reported")} for r in rows("ai-law-tracker.csv")]
DL = [{k: r[k] for k in ("deadline_date", "milestone_title", "actor", "milestone_kind", "applicability_condition", "source_locator", "source_url")} for r in rows("eu-ai-act-deadline-explorer.csv")]
QS = [{k: r[k] for k in ("question_id", "question_group", "question_text", "answer_options", "screening_effect", "help_text")} for r in rows("is-your-ai-high-risk.csv")]

CSS = """<style>
.tool{border:1px solid var(--line);border-radius:12px;padding:18px;margin:20px 0;background:#fff}
.tool label{font-weight:600;font-size:14px;margin-right:6px}
.tool select,.tool input[type=search]{font:inherit;font-size:15px;padding:6px 8px;border:1px solid #b9c6d1;border-radius:6px;margin:0 12px 10px 0}
.tool table{font-size:14.5px}
.pill{display:inline-block;font-size:12px;padding:2px 8px;border-radius:999px;background:var(--bg);border:1px solid var(--line)}
.tl{list-style:none;padding:0;margin:0;border-left:3px solid var(--line)}
.tl li{position:relative;padding:4px 0 14px 18px}
.tl li:before{content:"";position:absolute;left:-8px;top:10px;width:13px;height:13px;border-radius:50%;background:#fff;border:3px solid var(--accent)}
.tl li.past:before{background:#cfd8df;border-color:#cfd8df}
.tl .d{font-weight:700;color:var(--deep2)} .tl .c{font-size:14px;color:#46596b}
.q{border-top:1px solid var(--line);padding:14px 0}
.q legend{font-weight:600;padding:0;margin-bottom:6px}
.q fieldset{border:0;padding:0;margin:0}
.q label{font-weight:400;margin-right:14px;display:inline-flex;gap:6px;align-items:center}
.q textarea{width:100%;min-height:56px;font:inherit;font-size:14.5px;padding:6px;border:1px solid #b9c6d1;border-radius:6px}
.q .h{font-size:13.5px;color:var(--muted);margin:4px 0 0}
.result{background:var(--bg);border-radius:10px;padding:16px;margin-top:14px}
.btn2{font:inherit;background:var(--accent);color:#fff;border:0;border-radius:6px;padding:10px 18px;font-weight:650;cursor:pointer;margin:6px 8px 0 0}
.btn2.alt{background:#fff;color:var(--deep2);border:1.5px solid var(--deep2)}
.lvl{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:6px}
.lvl label{border:1px solid var(--line);border-radius:8px;padding:8px;font-size:13px;cursor:pointer;display:block;font-weight:400}
.lvl input{margin-right:4px}
.lvl label:has(input:checked){border-color:var(--accent);background:#fff7f3}
.bars div{display:flex;align-items:center;gap:10px;margin:6px 0;font-size:14px}
.bars span.b{height:16px;background:var(--accent);border-radius:3px}
@media (max-width:700px){.lvl{grid-template-columns:1fr}}
</style>"""

LAW_HTML = CSS + f"""
<div class="tool" id="law">
<label for="lr">Region</label><select id="lr"><option value="">All</option></select>
<label for="ll">Level</label><select id="ll"><option value="">All</option></select>
<label for="lq">Search</label><input id="lq" type="search" placeholder="e.g. privacy, frontier">
<p id="lc" class="meta" style="border:0;margin:4px 0"></p>
<div style="overflow-x:auto"><table><thead><tr><th>Jurisdiction</th><th>Level</th><th>How it governs AI</th><th>Summary</th></tr></thead><tbody id="lt"></tbody></table></div>
<p class="chart-src">Data: <a href="/assets/interactive/ai-law-tracker.csv" download>ai-law-tracker.csv</a>, extracted from our World pages and checked row by row.</p>
</div>
<script type="application/json" id="lawdata">{J(LAW)}</script>
<script>
(function(){{var D=JSON.parse(document.getElementById('lawdata').textContent),r=document.getElementById('lr'),l=document.getElementById('ll'),q=document.getElementById('lq'),t=document.getElementById('lt'),c=document.getElementById('lc');
function u(a){{return a.filter(function(v,i){{return a.indexOf(v)===i}}).sort()}}
u(D.map(function(x){{return x.region}})).forEach(function(v){{r.add(new Option(v,v))}});u(D.map(function(x){{return x.jurisdiction_level}})).forEach(function(v){{l.add(new Option(v,v))}});
function e(s){{return String(s).replace(/[&<>"]/g,function(m){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[m]}})}}
function go(){{var w=q.value.toLowerCase(),R=D.filter(function(x){{return(!r.value||x.region==r.value)&&(!l.value||x.jurisdiction_level==l.value)&&(!w||(x.jurisdiction_name+' '+x.governance_model_reported+' '+x.summary_reported).toLowerCase().indexOf(w)>=0)}});
c.textContent=R.length+' of '+D.length+' jurisdictions';t.innerHTML=R.map(function(x){{return '<tr><td><a href="/world/'+e(x.jurisdiction_id)+'/">'+e(x.jurisdiction_name)+'</a><br><span class="pill">'+e(x.region)+'</span></td><td>'+e(x.jurisdiction_level)+'</td><td>'+e(x.governance_model_reported.replace(/\\.$/,''))+'</td><td>'+e(x.summary_reported)+'</td></tr>'}}).join('')}}
[r,l].forEach(function(x){{x.onchange=go}});q.oninput=go;go()}})();
</script>"""

DL_HTML = CSS + f"""
<div class="tool" id="dl">
<label for="da">Who it applies to</label><select id="da"><option value="">Everyone</option></select>
<label for="dk">Type</label><select id="dk"><option value="">All</option></select>
<label><input type="checkbox" id="df" checked> Show past dates</label>
<p id="dc" class="meta" style="border:0;margin:4px 0"></p>
<ul class="tl" id="dt"></ul>
<p class="chart-src">Data: <a href="/assets/interactive/eu-ai-act-deadline-explorer.csv" download>eu-ai-act-deadline-explorer.csv</a>, taken from the consolidated AI Act text on EUR-Lex, including Regulation (EU) 2026/1744. Each entry cites its article.</p>
</div>
<script type="application/json" id="dldata">{J(DL)}</script>
<script>
(function(){{var D=JSON.parse(document.getElementById('dldata').textContent),a=document.getElementById('da'),k=document.getElementById('dk'),f=document.getElementById('df'),t=document.getElementById('dt'),c=document.getElementById('dc'),today=new Date().toISOString().slice(0,10);
function nm(s){{return s.replace(/_/g,' ').replace(/^./,function(m){{return m.toUpperCase()}})}}
function u(x){{return x.filter(function(v,i){{return x.indexOf(v)===i}}).sort()}}
u(D.map(function(x){{return x.actor}})).forEach(function(v){{a.add(new Option(nm(v),v))}});u(D.map(function(x){{return x.milestone_kind}})).forEach(function(v){{k.add(new Option(nm(v),v))}});
function e(s){{return String(s).replace(/[&<>"]/g,function(m){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[m]}})}}
function fd(s){{var d=new Date(s+'T12:00:00');return d.toLocaleDateString('en-CA',{{day:'numeric',month:'long',year:'numeric'}})}}
function go(){{var R=D.filter(function(x){{return(!a.value||x.actor==a.value)&&(!k.value||x.milestone_kind==k.value)&&(f.checked||x.deadline_date>=today)}});
var nx=R.filter(function(x){{return x.deadline_date>=today}})[0];c.textContent=R.length+' milestones'+(nx?' · next: '+fd(nx.deadline_date):'');
t.innerHTML=R.map(function(x){{return '<li class="'+(x.deadline_date<today?'past':'')+'"><span class="d">'+fd(x.deadline_date)+'</span> · <span class="pill">'+e(nm(x.actor))+'</span><br><strong>'+e(x.milestone_title)+'</strong><br><span class="c">'+e(x.applicability_condition)+' <a href="'+e(x.source_url)+'">'+e(x.source_locator)+'</a></span></li>'}}).join('')}}
[a,k,f].forEach(function(x){{x.onchange=go}});go()}})();
</script>"""

HR_HTML = CSS + f"""
<div class="tool" id="hr">
<p><strong>Part A</strong> screens against the EU AI Act. <strong>Part B</strong> records the facts a reviewer needs to set an internal risk tier. Your answers stay in this page; use "Download my answers" to keep them.</p>
<div id="hq"></div>
<button class="btn2" type="button" id="hgo">See my screening result</button><button class="btn2 alt" type="button" id="hdl">Download my answers</button>
<div class="result" id="hres" hidden></div>
</div>
<script type="application/json" id="hrdata">{J(QS)}</script>
<script>
(function(){{var Q=JSON.parse(document.getElementById('hrdata').textContent),box=document.getElementById('hq'),res=document.getElementById('hres');
var LAB={{in_scope:'In scope',out_of_scope:'Out of scope',unknown:"Don't know yet",potential_match:'Possibly',no_match:'No',both_conditions_met:'Yes, both conditions met',conditions_not_met:'No',match_high_risk:'Yes, it matches',documented_derogation:'It matches, but we documented an Article 6(3) exemption'}};
function md(s){{return s.replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>').replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g,'<a href="$2">$1</a>')}}
var html='<h3>Part A: EU AI Act screen</h3>',partB=false;
Q.forEach(function(q,i){{if(q.question_group!=='eu_legal_screen'&&!partB){{partB=true;html+='<h3>Part B: facts for your internal risk review</h3>'}}
var o=q.answer_options.split(';');html+='<div class="q"><fieldset><legend>'+(i+1)+'. '+md(q.question_text)+'</legend>';
if(o[0]==='free_text')html+='<textarea id="'+q.question_id+'" aria-label="Answer"></textarea>';
else o.forEach(function(v){{html+='<label><input type="radio" name="'+q.question_id+'" value="'+v+'"> '+(LAB[v]||v)+'</label>'}});
html+='<p class="h">'+md(q.help_text)+'</p></fieldset></div>'}});box.innerHTML=html;
function val(id){{var r=document.querySelector('input[name="'+id+'"]:checked');return r?r.value:'unknown'}}
document.getElementById('hgo').onclick=function(){{var s=val('q01'),p=val('q02'),a1=val('q03'),a3=val('q04'),out=[];
if(p==='potential_match')out.push('<p><strong>Urgent legal review.</strong> The practice may fall under an Article 5 prohibition. Do not deploy until a qualified reviewer has checked it against the prohibition and its exceptions. See <a href="/frameworks/eu-ai-act-prohibited/">prohibited practices</a>.</p>');
if(s==='unknown')out.push('<p><strong>Scope review required.</strong> Confirm whether the EU AI Act applies to this system and to your role before relying on any classification.</p>');
if(s==='out_of_scope')out.push('<p>You indicated the EU AI Act does not apply. That gives <strong>no EU classification</strong>. Continue with Part B for your internal review, and check other laws that apply where you operate.</p>');
var hr=[];if(a1==='both_conditions_met')hr.push('the Annex I product route (applies from 2 August 2028)');if(a3==='match_high_risk')hr.push('the Annex III use-case route (applies from 2 December 2027)');
if(hr.length)out.push('<p><strong>High-risk candidate</strong> via '+hr.join(' and ')+'. Confirm with a qualified reviewer, then plan for the <a href="/frameworks/eu-ai-act-high-risk/">high-risk obligations</a>. See the <a href="/interactive/eu-ai-act-deadline-explorer/">deadline explorer</a>.</p>');
if(a3==='documented_derogation')out.push('<p><strong>Check your exemption evidence.</strong> An Article 6(3) exemption needs recorded support, is not available for profiling of people, and still requires registration.</p>');
if(!hr.length&&(a1==='unknown'||a3==='unknown'))out.push('<p><strong>Classification review required.</strong> At least one high-risk route could not be confirmed or excluded.</p>');
if(!out.length)out.push('<p>This screen <strong>did not identify an EU high-risk route</strong>. That does not mean the system is safe, compliant or low-risk.</p>');
out.push('<p><strong>Internal tier:</strong> this tool does not assign one. A responsible reviewer should set it using your Part B answers and our <a href="/guides/risk-tiering/">risk-tiering guide</a>, and write down why.</p>');
res.innerHTML='<h3>Your screening result</h3>'+out.join('');res.hidden=false;res.scrollIntoView({{behavior:'smooth'}})}};
document.getElementById('hdl').onclick=function(){{var t='AI high-risk screening answers ('+new Date().toISOString().slice(0,10)+')\\n\\n';Q.forEach(function(q,i){{var el=document.getElementById(q.question_id);t+=(i+1)+'. '+q.question_text.replace(/\\*\\*/g,'').replace(/\\[([^\\]]+)\\]\\([^)]+\\)/g,'$1')+'\\n   '+(el?(el.value||'(blank)'):(LAB[val(q.question_id)]||val(q.question_id)))+'\\n\\n'}});
var b=new Blob([t],{{type:'text/plain'}}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='ai-risk-screening.txt';a.click()}};}})();
</script>"""

LEVELS = ["Not started", "Ad hoc", "Defined", "Managed", "Improving"]
FUNCS = [
 ("govern", "Govern", "Accountability, policy and culture",
  ["No one owns AI risk; no AI policy.", "Someone is informally responsible; rules exist in emails or habits.", "A named owner, a written AI policy and an approval route for new AI.", "Leadership reviews AI risk regularly; roles, training and vendor rules are in place and followed.", "Governance is measured, reviewed against incidents and improved each year."],
  "/guides/ai-governance-in-90-days/"),
 ("map", "Map", "Knowing your AI systems and their context",
  ["No list of AI systems in use.", "Some systems are known, mostly in-house builds.", "An inventory covers in-house and purchased AI, with purpose, data and people affected.", "Every system is risk-tiered, with impact assessments for high-tier systems.", "The inventory updates automatically through procurement and change processes."],
  "/guides/build-an-ai-inventory/"),
 ("measure", "Measure", "Testing and evaluating AI behaviour",
  ["AI systems are not tested beyond vendor claims.", "Occasional, informal testing before launch.", "Documented test plans for high-tier systems, covering accuracy and key risks.", "Reproducible tests for fairness, security and accessibility, rerun after changes.", "Independent testing and continuous monitoring with defined thresholds."],
  "/method/evidence-standard/"),
 ("manage", "Manage", "Acting on risks and incidents",
  ["No process for AI problems.", "Problems are fixed case by case.", "A risk register and an incident process exist for AI.", "Risks have owners and deadlines; incidents are reviewed and lessons applied.", "Response is rehearsed; fixes are verified by retesting and reported to leadership."],
  "/guides/ai-incident-response/"),
]
MAT_HTML = CSS + """
<div class="tool" id="mat">
""" + "".join(
    f'<div class="q"><fieldset><legend>{n}: {d}</legend><div class="lvl">' +
    "".join(f'<label><input type="radio" name="{k}" value="{i}"> <strong>{i} · {LEVELS[i]}</strong><br>{t}</label>' for i, t in enumerate(ts)) +
    f'</div></fieldset></div>' for k, n, d, ts, _ in FUNCS) + """
<button class="btn2" type="button" id="mgo">See my profile</button>
<div class="result" id="mres" hidden></div>
</div>
<script>
(function(){var F=""" + json.dumps([[k, n, g] for k, n, _, _, g in FUNCS]) + """,L=""" + json.dumps(LEVELS) + """;
document.getElementById('mgo').onclick=function(){var h='<h3>Your self-assessment</h3><div class="bars">',low=null;
F.forEach(function(f){var r=document.querySelector('input[name="'+f[0]+'"]:checked'),v=r?+r.value:null;
h+='<div><span style="width:80px">'+f[1]+'</span><span class="b" style="width:'+(v===null?0:Math.max(4,v*60))+'px"></span><span>'+(v===null?'Not answered':v+' · '+L[v])+'</span></div>';
if(v!==null&&(low===null||v<low[1]))low=[f,v]});h+='</div>';
if(low)h+='<p><strong>Start with '+low[0][1]+'.</strong> It is your lowest-rated area. A practical next step: <a href="'+low[0][2]+'">read our guide</a>.</p>';
h+='<p class="h">This is a self-assessment using the four functions of the NIST AI RMF and levels defined by ALENZA CODES. It is not a benchmark against other organisations, and the levels are not a certification.</p>';
var m=document.getElementById('mres');m.innerHTML=h;m.hidden=false;m.scrollIntoView({behavior:'smooth'})};})();
</script>"""

PAGES = [
dict(slug="ai-law-tracker", title="AI Law Tracker", tag="Interactive", summary="Filter 31 jurisdictions by region, level and approach, and jump to each country's page.",
     body="How do countries, provinces and states govern AI? Filter by region or level, or search for a word such as *privacy*, *frontier* or *hiring*. Each row links to the full page.",
     html=LAW_HTML, sources=[("ALENZA CODES: World AI law", "https://alenza.dev/world/")], hero=("/assets/img/world-hero.jpg", "Illustration: a globe drawn in glowing lines")),
dict(slug="eu-ai-act-deadline-explorer", title="EU AI Act Deadline Explorer", tag="Interactive", summary="Every dated milestone in the EU AI Act, as amended in 2026, filterable by who it applies to.",
     body="All 29 dated milestones in the EU AI Act, from entry into force in 2024 to the enforcement review in 2031, including the changes made by the 2026 AI Omnibus. Filter by who the date applies to, or hide past dates.\n\n> A date shows when a provision starts to apply. Whether it applies to *you* depends on your role and system. Read the condition and the cited article.",
     html=DL_HTML, sources=[("EUR-Lex: consolidated AI Act", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"), ("EUR-Lex: Regulation (EU) 2026/1744", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32026R1744")], hero=("/assets/img/method-banner.jpg", "Illustration: a winding mountain path with waypoints at dawn")),
dict(slug="is-your-ai-high-risk", title="Is your AI high-risk? A screening tool", tag="Interactive", summary="Ten questions that screen an AI system against the EU AI Act and gather the facts for an internal risk review.",
     body="Answer four EU questions and six questions from our [risk-tiering guide](/guides/risk-tiering/). The tool flags possible prohibitions and high-risk routes, and tells you when something needs review.\n\n> It deliberately **never** labels a system \"low risk\" or \"compliant\", and it does not compute a score. Those judgments belong to a qualified reviewer with the full facts.",
     html=HR_HTML, sources=[("EUR-Lex: AI Act, Articles 2, 5 and 6 and Annexes I and III", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj")], hero=("/assets/img/guide-risk-tier.jpg", "Illustration: three stacked tiers coloured green, amber and red")),
dict(slug="ai-governance-self-assessment", title="AI governance self-assessment", tag="Interactive", summary="Rate your organisation on the four NIST AI RMF functions and get a starting point.",
     body="Pick the description that best matches your organisation today for each of the four functions of the [NIST AI Risk Management Framework](/frameworks/nist-ai-rmf/). Be honest; nobody else sees your answers.",
     html=MAT_HTML, sources=[("NIST AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework")], hero=("/assets/img/svc-oversight.jpg", "Illustration: a monitoring dashboard with a heartbeat-style line")),
]
