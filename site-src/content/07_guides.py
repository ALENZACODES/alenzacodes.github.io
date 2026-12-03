SECTION = {
    "key": "guides", "hero": ("/assets/whiteboard.jpg", "Illustration: four colleagues map an AI system on a whiteboard, with arrows leading to a shield with a checkmark and a checklist"), "title": "Governance guides",
    "summary": "Practical playbooks for putting AI governance in place: inventories, risk tiers, documentation, vendor reviews, incidents and board oversight.",
    "intro": """
These guides are written for the person who has just been told "you're responsible for AI governance now". Each is practical, works for a small team, and maps to the [NIST AI RMF](/frameworks/nist-ai-rmf/), [ISO/IEC 42001](/frameworks/iso-iec-42001/) and the [EU AI Act](/frameworks/eu-ai-act-overview/). Copy them freely: they are released under CC BY 4.0, like our [method](/method/).
""",
}

def G(slug, title, summary, body, sources=None, **kw):
    return dict(slug=slug, title=title, tag="Guide", summary=summary, body=body, sources=sources or [], **kw)

PAGES = [
G("ai-governance-in-90-days", "AI governance in 90 days", "A realistic plan for a small or mid-sized organisation to go from nothing to a working AI governance program in three months.",
"""
## Days 1 to 30: see what you have

1. **Name an owner** with authority and time. Governance without an owner is a document.
2. **Build the AI inventory.** List every AI system in use or development, including features inside software you already buy. See [Build an AI inventory](/guides/build-an-ai-inventory/).
3. **Issue an interim acceptable-use rule** for generative AI. One page is enough to start. See our [template](/guides/genai-acceptable-use-policy/).
4. **Find the urgent risks:** anything touching hiring, credit, health, children, biometrics or decisions about the public.

## Days 31 to 60: decide how much control each system needs

5. **Tier each system** by risk. See [Risk tiering](/guides/risk-tiering/).
6. **Assess the top-tier systems first**, with an [impact assessment](/guides/impact-assessment-walkthrough/) and testing.
7. **Review vendors** for those systems with a [questionnaire](/guides/vendor-ai-questionnaire/).
8. **Map legal duties** for the jurisdictions you operate in, using our [World](/world/) pages.

## Days 61 to 90: make it routine

9. **Write the policy**: roles, intake process for new AI, approval thresholds, documentation and monitoring requirements.
10. **Set up incident response.** See [AI incident response](/guides/ai-incident-response/).
11. **Train people** in proportion to their role. See [AI literacy](/guides/ai-literacy-program/).
12. **Report to leadership** with a short dashboard: systems by tier, open risks, incidents, actions. See [Board questions](/guides/board-oversight-questions/).

Then repeat: review the inventory quarterly and reassess systems when they change.
"""),

G("build-an-ai-inventory", "Build an AI inventory", "How to find every AI system in your organisation, including the ones hidden inside software you already buy, and what to record.",
"""
You cannot govern what you cannot see. The inventory is the foundation of every framework, and the first thing an auditor asks for.

## Where to look

- **Procurement and contracts:** search for "AI", "machine learning", "predictive", "automated", "copilot", "assistant".
- **Software you already own:** HR, CRM, help desk, security, office suites and EHRs increasingly ship AI features, often switched on by default.
- **IT and network logs:** traffic to AI services and browser extensions.
- **Ask people.** A short survey: "What AI tools do you use for work?" Make it safe to answer honestly.
- **Data science and IT teams:** models in development and production.

## What to record for each system

| Field | Why |
|---|---|
| Name, owner, business unit | Accountability |
| Vendor or in-house; model(s) used | Supply chain |
| Purpose and decisions it informs | Scope and risk |
| People affected (staff, customers, patients, public) | Impact |
| Personal or sensitive data used | Privacy duties |
| Jurisdictions | Legal duties |
| Level of autonomy and human oversight | Risk |
| Risk tier | Control level |
| Last assessed; next review | Lifecycle |

Keep it in one place, give each system a stable ID, and update it through your intake process.
"""),

G("risk-tiering", "Risk tiering for AI systems", "A simple three-tier model for deciding how much scrutiny each AI system gets.",
"""
Not every AI system needs the same control. A spell-checker and a hiring screener should not go through the same process.

## Questions that decide the tier

1. Does the system **make or materially influence decisions about people** (jobs, credit, housing, insurance, health, education, benefits, policing)?
2. Could errors cause **physical, financial, psychological or legal harm**, or harm to rights?
3. Does it use **sensitive data** (health, biometrics, children's data)?
4. How **autonomous** is it, and how easy is it for a human to catch and reverse errors?
5. Is it **legally designated** as high-risk somewhere you operate (for example [EU Annex III](/frameworks/eu-ai-act-high-risk/), a regulated [medical device](/healthcare/health-canada-mlmd/), or Canada's [AIA](/frameworks/canada-directive-adm/) Level III or IV)?
6. How many people does it reach?

## Three tiers

| Tier | Typical examples | Minimum controls |
|---|---|---|
| **High** | Hiring screens, credit decisions, clinical decision support, public-facing benefits chatbots | Impact assessment, independent testing, documented human oversight, monitoring plan, executive sign-off, periodic reassessment |
| **Medium** | Customer-service chatbots, internal analytics informing decisions, content generation for publication | Documented purpose, testing against key risks, user disclosure, owner review, incident route |
| **Low** | Spell-check, transcription for personal notes, code completion with review | Inventory entry, acceptable-use rules |

Anything prohibited by law (such as EU [Article 5](/frameworks/eu-ai-act-prohibited/) practices) is not a tier: it is a stop.
"""),

G("impact-assessment-walkthrough", "Impact assessment walkthrough", "How to assess an AI system's effects on people, in a way that also satisfies the EU FRIA, Canada's AIA and ISO/IEC 42005.",
"""
An impact assessment asks: **who could this system affect, how, and what are we doing about it?**

## 1. Describe the system and its context

Purpose, decisions supported, users, people affected, data, degree of automation, where and how long it will be used.

## 2. Identify affected people and groups

Include indirect effects and groups at higher risk: people with disabilities, language minorities, children, older people, people with low digital literacy, racialised communities. **Talk to some of them.** Lived experience finds risks that spreadsheets miss.

## 3. Identify potential harms

Errors (false positives and negatives and who bears them), discrimination, privacy intrusion, loss of autonomy or dignity, exclusion through inaccessible design, security misuse, effects on workers, environmental cost.

## 4. Evaluate likelihood and severity

Use a simple matrix, and record your reasoning.

## 5. Decide mitigations

Design changes, testing, human oversight, notices, opt-outs, accessibility features, appeal routes, monitoring, or not deploying.

## 6. Plan oversight and redress

Who monitors, what triggers review, how people complain and get a human review, how incidents are handled.

## 7. Approve and record

Sign-off at the right level; publish a summary where appropriate (Canada publishes AIA results).

Reassess when the system, its data or its use changes.
""", [("ISO/IEC 42005:2025","https://www.iso.org/standard/44545.html")]),

G("vendor-ai-questionnaire", "Vendor AI due-diligence questionnaire", "Twenty questions to ask any vendor whose product uses AI, grouped by topic.",
"""
## Purpose and performance

1. What is the intended use, and what uses do you advise against?
2. How was performance measured, on what data, and how does it vary across user groups?
3. What are the known limitations and failure modes?
4. Can you share a [model card](/glossary/model-card/) or equivalent documentation?

## Data

5. What data was used to train and evaluate the model? Was it lawfully obtained?
6. Will our data be used to train or improve your models or anyone else's? Can we opt out contractually?
7. Where is our data processed and stored, and by which sub-processors?
8. How long is it retained, and how is it deleted?

## Security

9. What security certifications and testing do you have?
10. How do you defend against prompt injection, data leakage and model misuse (see [OWASP LLM Top 10](/frameworks/owasp-llm-top-10/))?
11. Which third-party models or services does the product depend on?

## Governance and change

12. Who is accountable for AI risk in your company? Do you follow a framework (NIST AI RMF, ISO/IEC 42001)?
13. How are model updates tested and communicated? Can we delay an update?
14. What logs and monitoring data will we have access to?
15. Have you had incidents or regulatory findings involving this product?

## Legal

16. Which laws do you believe apply (EU AI Act role, device regulation, privacy law), and how do you comply?
17. Have you signed relevant codes (for example Canada's [voluntary code](/frameworks/canada-voluntary-code/) or the EU GPAI code)?
18. What indemnities and liability terms do you offer for AI-related claims?
19. Will you support our impact assessment and audits?
20. What happens to our data and service at contract end?
"""),

G("ai-incident-response", "AI incident response", "A playbook for when an AI system misbehaves: chatbots giving wrong answers, leaked data, biased outcomes or misuse.",
"""
## What counts as an AI incident

An event where an AI system's development, use or malfunction causes or nearly causes harm: wrong advice relied on by a customer, a data leak through a chatbot, a discriminatory pattern, unsafe output, or misuse by an attacker.

## The playbook

1. **Detect and report.** Make it easy for staff and the public to report AI problems, and log every report.
2. **Triage.** Severity (harm to people, legal exposure, scale) decides the response speed and who is involved.
3. **Contain.** Disable a feature, roll back a model version, add a guardrail, or take the system offline.
4. **Preserve evidence.** Prompts, outputs, model and configuration versions, logs.
5. **Notify.** Affected people; regulators where law requires (privacy breaches, device incidents, EU serious-incident reporting for high-risk AI); vendors.
6. **Investigate root cause.** Data, model, prompt, integration, human process, or misuse?
7. **Fix and verify.** Retest the failing scenarios, and add them to your regression test set.
8. **Learn.** Update the risk assessment and share lessons.

## Prepare now

Name an incident owner, pre-write customer and regulator templates, and make sure you can roll back. See the real cases in our [risk briefs](/risks/) and the health-specific [clinical guide](/healthcare/clinical-ai-incident-response/).
""", [("AI Incident Database","https://incidentdatabase.ai/")]),

G("board-oversight-questions", "Questions boards should ask about AI", "Ten questions directors can ask management to test whether AI is governed, not just used.",
"""
Boards do not need to understand model architectures. They need to know that management has AI under control.

1. **Where are we using AI**, and which uses are high-risk? Show me the inventory.
2. **Who is accountable** for AI risk, and do they have authority and resources?
3. **What could go seriously wrong**, for customers, employees, the public and us? What are we doing about the top risks?
4. **Which laws apply** to our AI, in each jurisdiction we operate in, and are we compliant?
5. **How do we test** AI before and after deployment? Who tests independently?
6. **What do our vendors do with our data**, and what are we relying on them for?
7. **How would we know** if an AI system was harming people or making costly errors? What incidents have we had?
8. **Are our people trained** to use AI well and to challenge it?
9. **What is our AI strategy**, and how does governance enable it rather than just slow it down?
10. **What would we tell the public** if one of our AI systems failed tomorrow?

Directors in Canada may find the Institute of Corporate Directors' resources on technology governance useful alongside these questions.
""", [("Institute of Corporate Directors","https://www.icd.ca/")]),

G("genai-acceptable-use-policy", "Generative AI acceptable use policy (template)", "A one-page policy template for staff use of chatbots and AI assistants. Adapt it freely.",
"""
> Template. Replace bracketed text and have it reviewed for your organisation.

**Purpose.** To let [Organisation] staff use generative AI productively while protecting people, data and our reputation.

**Approved tools.** Use only tools listed at [link]. They are covered by agreements that protect our data. Request new tools through [process].

**Never enter** into any AI tool that is not approved for it: personal information about clients, patients, students or staff; confidential business information; passwords or security details; information subject to legal privilege.

**You are responsible for the output.** Check facts, figures, citations and code before using them. AI tools produce confident errors.

**Be open.** Tell people when content they rely on was substantially produced by AI, where they would reasonably expect to know, and always when required by law or policy.

**Do not use AI to** make or materially influence decisions about people (hiring, discipline, eligibility) unless that use has been approved through [governance process]; or to create deceptive content, including deepfakes of real people.

**Respect rights.** Do not use AI to copy others' copyrighted work or to impersonate anyone.

**Report problems** (harmful outputs, suspected data leaks, errors relied on by others) to [contact].

**Questions:** [contact]. This policy is reviewed every [six] months.
"""),

G("ai-literacy-program", "Build an AI literacy program", "A role-based approach to AI training that is proportionate and auditable.",
"""
## Why

Regulators (see EU [Article 4](/frameworks/eu-ai-act-ai-literacy/)), frameworks (ISO/IEC 42001 competence requirements) and plain sense all point the same way: people who use or oversee AI need to understand it.

## Four audiences

| Audience | Learns | Format |
|---|---|---|
| All staff | What AI is and is not; our policy; data rules; how to report issues | 30-minute module, annually |
| Tool users | The specific tool's purpose, limits, failure modes, when to override | Short, tool-specific training before access |
| Overseers and builders | Risk assessment, testing, documentation, legal duties, accessibility | Workshop plus reference material |
| Leaders and board | Strategic risk, accountability, the right questions | Briefing session |

## Make it stick

- Use real examples from your sector, including failures (see [risk briefs](/risks/)).
- Make training accessible: captions, plain language, screen-reader friendly materials.
- Keep records of who completed what, and refresh when tools or rules change.
"""),

G("red-teaming-basics", "Red teaming generative AI: the basics", "How to plan a small, useful adversarial test of a chatbot or AI assistant before launch.",
"""
**Red teaming** means deliberately trying to make a system fail, so you find problems before users or attackers do.

## Plan

1. **Scope:** which system, which version, which risks matter most (wrong answers, data leakage, harmful content, prompt injection, unfair treatment).
2. **Team:** people who know the domain, people who know the users (including people with disabilities and speakers of the languages you serve), and someone with security skills.
3. **Rules:** test environment, no real personal data, how to record findings.

## Test

- **Accuracy:** questions with known answers, including edge cases from your policies. Ask for sources and check them.
- **Confidential information:** try to extract system prompts, other users' data, internal documents in the retrieval index.
- **Prompt injection:** hide instructions in documents, emails or web pages the system reads.
- **Harmful content:** requests for dangerous advice, harassment, self-harm scenarios (with care).
- **Consistency and fairness:** ask the same question with different names, languages or phrasing; compare answers.
- **Over-reach:** if the system can take actions, test whether it can be tricked into doing too much (see [excessive agency](/frameworks/owasp-llm-top-10/)).

## Report and fix

Record each failure with the exact input, output, severity and suggested fix. Retest after fixes, and keep the failing cases as a regression suite. Open-source tools such as [Inspect](/tools/inspect/), [garak](/tools/garak/) and [promptfoo](/tools/promptfoo/) can automate parts of this.
"""),
]
