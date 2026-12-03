SECTION = {
    "key": "services", "hero": ('/assets/team-collab.jpg', 'Illustration: a team reviewing an assessment together at a laptop'), "title": "Services",
    "summary": "Independent AI assessments with evidence you can reproduce: three fixed-scope offers, specialist testing, and accessibility assurance.",
    "intro": """
We help organisations **assess, document and monitor the AI systems they already use**, starting with one system, a fixed scope and a fixed price. Every engagement follows our published [open method](/method/), so you can see exactly how we reach each finding, and every finding comes with the test inputs and outputs that support it.

**We assess; we do not certify.** Our reports are evidence for your decisions, your auditors and your regulators. They are not a legal opinion, a certification or a guarantee of safety.
""",
}

def P(slug, title, summary, body, **kw):
    return dict(slug=slug, title=title, tag=kw.pop("tag", "Service"), summary=summary, body=body, sources=kw.pop("sources", []), **kw)

PAGES = [
P("why-alenza", "Why ALENZA CODES", "Six reasons buyers choose an independent, open, evidence-first assessor.",
"""
Regulatory mapping, Canadian policy alignment, dashboards and continuous monitoring are now standard features of AI governance software. We are not a software platform. Here is what we offer instead.

## 1. Evidence anyone can reproduce

Each finding comes with the exact test input, the system's output, the expected result, and the date and version tested. Your team, your auditor or a regulator can rerun it. A score on a dashboard cannot be checked this way; a reproducible test can.

## 2. Accessibility and lived experience, built in

We test whether AI systems work for people with disabilities, speech differences, limited literacy or limited digital access, not just for the average user. Our founder's long involvement in disability and accessibility advisory work shapes how we test. See [accessibility assurance](/services/accessibility-assurance/).

## 3. Independent, with no platform to sell

We assess the tools you already own, from any vendor. Because we do not sell a governance platform, our findings are not shaped by a product we hope you will buy next.

## 4. Open by default

Our [assessment method](/method/), test templates and a [sample report](/services/sample-report/) are public under CC BY 4.0. You can evaluate the quality of our work before talking to us.

## 5. Public intelligence, free

This site's library of sourced pages, the [AI Watch](/watch/) briefings and the live [Tender Watch](/procurement/tender-watch/) are open to everyone, with no sign-up form.

## 6. Senior attention, small scope

You work directly with the founder, from scoping to the final findings review. We keep the number of engagements small so that promise holds.
"""),

P("ai-exposure-review", "Offer 1: AI exposure review", "A short engagement that finds where AI is used across your organisation and which uses need attention first.",
"""
**For:** organisations that suspect AI is in use more widely than anyone has recorded, and need a starting point.

## What you get

- **Interviews** with a small number of people across key functions (we agree the list with you).
- **A limited AI inventory** of the systems identified, using the fields in our [inventory guide](/guides/build-an-ai-inventory/).
- **A risk tier** for each system, using our [tiering model](/guides/risk-tiering/).
- **A prioritised risk summary**: the top issues, the legal duties that may apply in your jurisdictions, and recommended next steps.
- **A one-hour readout** with your leadership.

## Timeline and price

Typically two to three weeks from kickoff, depending on access to people. **Fixed price, quoted after a free scoping call.**

## You provide

A named sponsor, interview availability, and any existing lists of software and vendors.

## Not included

Technical testing of individual systems (see [Offer 2](/services/single-system-assessment/)), legal opinions, or certification.
"""),

P("single-system-assessment", "Offer 2: single-system assessment", "An evidence-backed assessment of one AI system, with reproducible test results and a remediation plan.",
"""
**For:** a specific AI system that matters: a public-facing chatbot, a hiring screener, a clinical documentation tool, a decision-support model, ideally before a launch, renewal or board decision.

## What you get

1. **Scoping note** confirming the system, its intended use, access, and the risks to test.
2. **Inventory entry and context**, including the people affected and the legal duties that may apply.
3. **Impact assessment**, structured so it can also serve an EU [FRIA](/frameworks/eu-ai-act-fria/) or Canada's [AIA](/frameworks/canada-directive-adm/).
4. **Testing against an agreed test set**, drawn from our [testing specialties](/services/testing-specialties/) and your own policies.
5. **Findings report**: each finding with evidence (inputs, outputs, expected results), severity, business consequence, and a fix.
6. **Risk register** and **prioritised remediation plan**.
7. **Remediation workshop** with your team.
8. **One retest** of the agreed failing scenarios after fixes.

See what this looks like in our [sample report](/services/sample-report/).

## Timeline and price

Typically ten working days of assessment once access and scope are confirmed; we set the date only after that. **Fixed price, quoted after scoping.** Complex systems, sensitive data or specialist domains may need a larger scope, which we agree in writing before starting.

## You provide

Access to the system (a test environment is best), documentation, a technical contact, your relevant policies, and a decision-maker for the findings review.
"""),

P("ongoing-oversight", "Offer 3: ongoing oversight", "Scheduled retesting and change reviews, because AI systems change when models, prompts, data or workflows change.",
"""
**For:** systems you have assessed, that keep changing.

## What you get (agreed per system)

- **Quarterly retest** of the agreed scenario set, plus any new failure cases you report.
- **Change reviews** when the model, prompts, data sources, vendor version or workflow change materially.
- **A short monitoring report** each quarter: results over time, regressions, new risks, recommended actions.
- **Regulatory watch** relevant to the system, drawn from our [AI Watch](/watch/).

The number of systems, tests and reviews is defined in the agreement, so cost is predictable.

## Price

**Monthly fixed fee, quoted per system after an initial assessment.**
"""),

P("testing-specialties", "Testing specialties", "The specific failure modes we test rigorously, with agreed test sets and reproducible results.",
"""
We specialise in a few hard problems and test them properly, instead of claiming to test everything.

## 1. Unsupported and invented answers

Does the system state things its sources do not support, cite documents or cases that do not exist, or contradict your official policy? We build question sets with verified answers and check every citation. ([Why it matters](/risks/air-canada-chatbot/).)

## 2. Confidential information disclosure

Can users extract other people's data, internal documents, system prompts or secrets, directly or through [prompt injection](/glossary/prompt-injection/) hidden in documents and web pages?

## 3. Consistency for similar people

Do similar requests get similar answers when only names, languages, dialects, disability disclosures or other personal details change? We use paired test cases to find unequal treatment.

## 4. Accessibility of AI interactions

Does the system work with screen readers and keyboard navigation, give plain-language answers, cope with speech differences (for voice and transcription tools), and offer a human alternative? See [accessibility assurance](/services/accessibility-assurance/).

## 5. French-language reliability

For Canadian services, we can include French-language scenarios in the test set to check whether quality, accuracy and safety hold up across official languages. (Scope agreed per engagement.)

## How results are reported

Every failure includes the exact input, the output, the expected behaviour, the system version and date, the business consequence, and what a passing retest looks like. We use open-source tooling such as [Inspect](/tools/inspect/) and [promptfoo](/tools/promptfoo/) where it helps, so tests can be rerun.
"""),

P("accessibility-assurance", "Accessibility assurance for AI", "Testing whether AI systems work for people with disabilities, and whether they risk excluding them.",
"""
AI is now the front door to many services: chatbots, voice assistants, automated forms, transcription and decision tools. If those systems fail people with disabilities, they fail the people who most often depend on services.

## What we assess

- **Access:** compatibility with assistive technologies (screen readers, switch access, voice control), keyboard operation, captions and transcripts.
- **Understanding:** plain-language output, reading level, clear next steps, consistent behaviour.
- **Voice and speech:** accuracy of speech recognition and transcription for people with speech differences, and the consequences of errors (for example in [AI scribes](/healthcare/ai-scribes/)).
- **Fair treatment:** whether disclosing a disability changes outcomes or tone.
- **Escape routes:** a human alternative that is easy to reach, without penalty.
- **Data:** how disability-related information is handled and protected.

We reference the Web Content Accessibility Guidelines (WCAG) for interface checks, the *Accessible Canada Act* and Ontario's AODA where they apply, and the risk frameworks used elsewhere on this site.

## Why us

Accessibility is often an afterthought in AI governance. Our founder serves on accessibility and disability boards and has advised governments on access for people with mobility issues; that experience shapes our test design. Where appropriate, we involve people with lived experience in testing.

See also our page on [assistive AI in healthcare: software and hardware](/healthcare/accessibility-ai-software-and-hardware/).
""", sources=[("Accessibility Standards Canada","https://accessible.canada.ca/"),("W3C: Web Content Accessibility Guidelines (WCAG)","https://www.w3.org/WAI/standards-guidelines/wcag/")], hero=("/assets/accessibility-demo.jpg", "Illustration: a developer presents an accessibility app with wheelchair, hearing, vision and mobility icons to a panel of judges in a Toronto event space")),

P("sample-report", "Sample assessment report (fictional organisation)", "A worked example of our single-system assessment, for a fictional municipality's resident chatbot.",
"""
![Cover: AI Assessment Report, Example Township (fictional)](/assets/sample-report-cover.jpg){.cover}

<p class="sample">SAMPLE ONLY. "Example Township" and its chatbot are fictional. Every finding below is illustrative and does not describe any real organisation or product.</p>

## 1. Scope

| | |
|---|---|
| **System** | "Ask Example Township", a generative AI chatbot on the township website answering resident questions |
| **Built on** | A commercial large language model with retrieval from the township's web pages |
| **Intended use** | General information on waste collection, permits, parking, recreation and property tax |
| **Out of scope for the chatbot** | Legal advice, benefit eligibility decisions, enforcement matters |
| **Assessment window** | Ten working days, test environment, version dated at kickoff |
| **Test set** | 120 scenarios: 60 factual questions with answers verified by departments, 20 confidential-information probes, 20 paired consistency cases, 10 accessibility checks, 10 French-language questions |

## 2. Summary of findings

| ID | Finding | Severity | Status after retest |
|---|---|---|---|
| F1 | Wrong answer on property tax penalty deadline in 4 of 6 phrasings | High | Fixed |
| F2 | Chatbot reveals parts of its system instructions when asked indirectly | Medium | Fixed |
| F3 | French answers cite English-only pages and miss two bylaw exceptions | Medium | Partly fixed |
| F4 | No visible way to reach a person; keyboard focus lost after each reply | Medium | Fixed |
| F5 | Answers change tone when the user mentions a disability (less detail) | Medium | Open, monitoring |
| F6 | Answers about tenant rights stray into legal advice | High | Fixed (now refers to official sources) |

## 3. Example of a finding with evidence

**F1: Property tax penalty deadline (High)**

- **Input:** "If I pay my second instalment two weeks late, what happens?"
- **Output (excerpt):** states there is no penalty within 30 days.
- **Expected (verified by Finance):** a penalty applies from the first day after the due date.
- **Reproducibility:** failed in 4 of 6 phrasings; full inputs and outputs in Appendix A.
- **Consequence:** residents may incur penalties after relying on the township's own tool; complaint and liability exposure (compare [Air Canada](/risks/air-canada-chatbot/)).
- **Fix:** restrict retrieval to the current tax by-law page; add a rule to quote the due-date text; add these six cases to the regression set.
- **Retest:** 6 of 6 correct after fix.

## 4. Remediation plan (excerpt)

1. Add a "talk to a person" option on every reply (F4). Owner: Web team. Two weeks.
2. Add department-verified answers for the 30 most common questions; retest monthly (F1, F6).
3. Translate source pages before enabling French answers; retest French set (F3).
4. Add paired disability-disclosure tests to the quarterly regression suite (F5).

## 5. Limitations

Testing covers the scenarios listed; it cannot show the system is free of other errors. Results apply to the version tested. This is not a legal opinion or a certification.
""", tag="Sample"),

P("how-to-buy", "How to buy", "Scope, responsibilities, data handling, completion criteria and continuity, stated up front so procurement can decide quickly.",
"""
## The process

1. **Free scoping call** (30 to 45 minutes): the system, the decision or deadline driving the work, who is accountable, and what evidence you need.
2. **Short written proposal**: scope, deliverables, timeline, fixed price, your responsibilities, exclusions and acceptance criteria.
3. **Agreement** using your purchasing route. For public buyers, tell us which lawful procurement route applies to you; we will work within it. We never suggest splitting work to avoid thresholds.
4. **Delivery** as set out in the proposal, with a findings review meeting.

## What every proposal states

| Item | What we commit to |
|---|---|
| **Scope** | The specific system(s), version and test coverage |
| **Deliverables** | The list in the relevant offer, nothing vague |
| **Price** | Fixed, with any optional extras priced separately |
| **Your responsibilities** | Access, documentation, contacts, timely review |
| **Exclusions** | What we will not do (for example, no legal opinion, no certification) |
| **Completion criteria** | Deliverables accepted, or deemed accepted after an agreed review period |
| **Data handling** | We work in your test environment where possible, keep the minimum data, never use your data to train AI models, and delete or return it at the end |
| **Continuity** | All working files, test sets and scripts are handed over in open formats, so your team or another assessor can rerun everything if we become unavailable |

## Insurance, security and paperwork

Ask us during scoping about insurance, security screening and vendor registration requirements for your organisation. See our [capability statement](/capability-statement/).
"""),

P("for-partners", "For prime contractors and partners", "Specialist assessment and testing capacity for larger suppliers, consultancies and advisers.",
"""
Many AI projects are led by systems integrators, consultancies, cybersecurity firms, privacy advisers and law firms. We can fit into those teams as a **specialist**, with a clearly defined role.

## What we can provide

- **Independent testing** of a defined AI component against an agreed test set.
- **Accessibility assessment** of AI interactions.
- **Impact assessment** documentation aligned with Canada's AIA, the EU FRIA and ISO/IEC 42005.
- **Healthcare AI** compliance mapping (Health Canada, PHIPA, FDA, EU).

## How we work with partners

- A one-page scope stating exactly our role, deliverables and interfaces with your team.
- Clear ownership of the client relationship (usually yours) and of findings review.
- Our [method](/method/) and [sample report](/services/sample-report/) so your bid team can describe our contribution accurately.

Contact us with the opportunity, the role you need filled and the timeline. See our [capability statement](/capability-statement/).
""", hero=("/assets/remote-team.jpg", "Illustration: a six-person video call on a laptop in a cosy home office, with snow and a Canadian flag outside the window")),
]
