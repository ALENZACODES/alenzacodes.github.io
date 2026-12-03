SECTION = {
    "key": "careers", "hero": ('/assets/team-workshop.jpg', 'Illustration: a diverse team in a brick-walled Toronto studio, one colleague using a wheelchair reviews charts on a laptop while others map ideas on a whiteboard'), "title": "Careers", "count_label": "open positions",
    "summary": "Join ALENZA CODES: open roles in AI research, assurance, engineering, accessibility, public-sector partnerships and operations. Remote across Canada, Toronto-based.",
    "groups": ["Research & Development", "Expert Services", "Engineering", "Sales & Partnerships", "G&A", "Students and fellowships"],
    "intro": """
We are building a small, senior team that makes AI accountable: researchers, testers, engineers and people who know how public institutions work. We test AI so that it works for everyone, including people with disabilities, and we publish our methods openly.

**How we hire**

- **Remote-first** across Canada, with a Toronto base. Some roles may suit candidates in the United States.
- **Full-time or contract**, as stated in each posting. Some roles open as client and government contracts are confirmed; we will tell you each role's status and start date on the first call.
- **No AI screening.** A person reads every application. We do not use AI tools to screen, assess or rank applicants.
- **Accessible process.** Tell us about any accommodation you need at any stage; we will provide it.
- **Pay** is shared on the first call, before you invest time in interviews.

We welcome applicants of every background, and especially people with lived experience of disability. To apply, email [john@alenza.dev](mailto:john@alenza.dev?subject=Application) with the role title in the subject line, a CV, and a few lines on why the role interests you. Links to public work (code, papers, writing) help more than a cover letter.
""",
}

def J(slug, title, dept, kind, summary, about, do, bring, nice=None):
    body = f"""
| Department | Location | Type |
|---|---|---|
| {dept} | Remote (Canada) · Toronto, ON | {kind} |

## About the role

{about}

## What you will do

{chr(10).join('- ' + x for x in do)}

## What you bring

{chr(10).join('- ' + x for x in bring)}
""" + (f"""
## Nice to have

{chr(10).join('- ' + x for x in nice)}
""" if nice else "") + f"""
## How to apply

Email [john@alenza.dev](mailto:john@alenza.dev?subject={title.replace(' ', '%20')}) with "{title}" in the subject line, your CV and links to relevant work. See [how we hire](/careers/).
"""
    return dict(slug=slug, title=title, group=dept, tag=f"{dept} · {kind}", summary=summary, body=body, sources=[], keywords=["job","hiring","career",dept])

FT = "Full time"
CT = "Full time or contract"

PAGES = [
J("ai-assurance-research-scientist", "AI Assurance Research Scientist", "Research & Development", FT,
  "Design evaluation methods that make AI failures measurable and reproducible.",
  "You will advance the science behind our [open method](/method/): how to test generative and predictive AI for unsupported answers, data leakage, unequal treatment and accessibility failures, in ways others can reproduce.",
  ["Design and validate evaluation protocols and test sets for LLM applications and agents", "Study the reliability of automated graders and human review", "Publish methods openly and contribute to standards discussions", "Turn research into tools our assessors use every week"],
  ["Graduate degree or equivalent research experience in machine learning, NLP, HCI or statistics", "Hands-on experience evaluating language models", "Clear writing for non-specialist readers"],
  ["Publications at venues such as NeurIPS, ACL or FAccT", "Experience with Inspect, lm-evaluation-harness or similar"]),
J("senior-ml-evaluation-engineer", "Senior ML Evaluation Engineer", "Research & Development", FT,
  "Build the test harnesses, pipelines and evidence packs behind every assessment.",
  "You will build the engineering backbone of our assessments: reproducible test runs against client systems, version tracking, logging and the open-format [evidence packs](/method/evidence-standard/) we hand over.",
  ["Build and maintain evaluation harnesses across model providers and local models", "Automate retesting for ongoing oversight engagements", "Integrate open-source tools such as Inspect, promptfoo and garak", "Harden data handling for sensitive client environments"],
  ["Strong Python and software engineering practice", "Experience deploying or evaluating ML systems in production", "Care for reproducibility and documentation"],
  ["Experience with GPU workloads on AMD ROCm or similar", "Security engineering background"]),
J("accessibility-research-lead", "Accessibility Research Lead (AI)", "Research & Development", FT,
  "Lead our work on whether AI systems serve people with disabilities.",
  "You will shape [accessibility assurance](/services/accessibility-assurance/): test design for assistive technologies, speech differences and plain language, and research with people who have lived experience of disability.",
  ["Design accessibility test protocols for chatbots, voice tools and AI-driven forms", "Run inclusive user research with disabled participants, fairly compensated", "Translate WCAG, the Accessible Canada Act and AODA into AI test criteria", "Contribute to public consultations and research"],
  ["Deep expertise in digital accessibility and assistive technology", "Experience running research with disabled people", "Ability to explain findings to engineers and executives"],
  ["Lived experience of disability", "Certified accessibility professional credentials"]),
J("health-ai-policy-researcher", "Health AI Policy Researcher", "Research & Development", CT,
  "Keep our healthcare AI guidance accurate and turn it into client-ready compliance maps.",
  "You will own our [healthcare AI](/healthcare/) library and support assessments of clinical and health-administration AI under Health Canada, PHIPA, FDA and EU rules.",
  ["Track regulatory change across health regulators and privacy commissioners", "Write and update sourced guidance pages", "Build compliance maps for health AI assessments", "Support clinical validation and AI scribe reviews"],
  ["Background in health law, health policy, regulatory affairs or health informatics", "Precise, source-based writing"],
  ["Experience with medical device submissions or privacy impact assessments in health"]),
J("ai-assessment-lead", "AI Assessment Lead", "Expert Services", FT,
  "Lead client assessments from scoping call to findings workshop.",
  "You will run our [single-system assessments](/services/single-system-assessment/): scope with clients, lead testing, write evidence-backed findings and run remediation workshops.",
  ["Scope engagements and confirm access and acceptance criteria", "Lead impact assessments aligned to AIA, FRIA and ISO/IEC 42005", "Write findings that are reproducible, prioritised and actionable", "Present to technical teams and executives"],
  ["Experience in AI governance, audit, risk, privacy or security consulting", "Comfort with technical testing and with board-level conversations"],
  ["Familiarity with Canada's Directive on Automated Decision-Making", "IAPP AIGP, CIPP/C or similar credentials"]),
J("llm-red-team-specialist", "LLM Red Team Specialist", "Expert Services", CT,
  "Find the failures before users and attackers do.",
  "You will design and run adversarial tests against generative AI systems: prompt injection, confidential data extraction, harmful content and agent misuse.",
  ["Plan and execute red-team exercises within agreed rules of engagement", "Write reproducible failure cases and suggested mitigations", "Maintain our library of attack patterns, mapped to OWASP and MITRE ATLAS"],
  ["Hands-on offensive security or LLM jailbreaking experience", "Rigorous documentation habits"],
  ["CTF or bug bounty track record", "French-language fluency for bilingual testing"]),
J("delivery-manager", "Delivery Manager", "Expert Services", FT,
  "Keep every engagement on scope, on time and well documented.",
  "You will run the operational side of client work: plans, access, schedules, risks and hand-over.",
  ["Coordinate assessments and ongoing oversight engagements", "Manage client access, data handling and security requirements", "Track deliverables, acceptance and invoicing milestones"],
  ["Project or delivery management experience in consulting, IT or the public sector", "Calm, clear communication"],
  ["Experience delivering federal or provincial government contracts"]),
J("full-stack-engineer-open-tools", "Full-Stack Engineer, Open Tools", "Engineering", FT,
  "Build privacy-first public tools like Access, Renewal Radar and FixFile.",
  "You will build and maintain our [open tools](/work/), which run in the browser, keep data on the device, and show their sources.",
  ["Build accessible, offline-first web applications", "Work with public datasets and their licences", "Write tests and documentation for open-source contributors"],
  ["Strong JavaScript or TypeScript and modern web skills", "Commitment to accessibility (WCAG 2.2 AA) as a baseline"],
  ["Experience with civic technology or open data"]),
J("data-engineer-public-sector", "Data Engineer, Public-Sector Data", "Engineering", CT,
  "Turn government data, tenders and regulatory feeds into reliable public intelligence.",
  "You will extend the pipelines behind [Tender Watch](/procurement/tender-watch/) and [Latest from official sources](/watch/latest/), and data products for clients.",
  ["Build robust collectors for official feeds and open data portals", "Model and validate public-sector datasets", "Monitor data quality and provenance"],
  ["Python and SQL", "Experience with messy real-world public data"],
  ["Experience with Canadian open government data"]),
J("public-sector-partnerships-lead", "Public Sector Partnerships Lead", "Sales & Partnerships", FT,
  "Help federal, provincial and municipal bodies adopt AI they can defend.",
  "You will build relationships with public institutions and partners, and lead our response to opportunities found through Tender Watch, Innovative Solutions Canada and source lists.",
  ["Identify and qualify public-sector opportunities", "Lead discovery calls focused on real decisions and deadlines", "Coordinate partners and subcontracting arrangements"],
  ["Experience selling or advising in the Canadian public sector", "Understanding of lawful procurement routes"],
  ["Bilingual English and French"]),
J("proposal-and-bid-manager", "Proposal and Bid Manager", "Sales & Partnerships", CT,
  "Turn solicitations into compliant, compelling proposals.",
  "You will manage bids from first read to submission: compliance matrices, evidence, pricing inputs and deadlines.",
  ["Map every mandatory requirement to evidence", "Coordinate writers, reviewers and pricing", "Track amendments, Q&A and submission rules"],
  ["Track record managing government proposals", "Exceptional attention to detail"],
  ["Experience with ISC, PSPC or SBIR submissions"]),
J("healthcare-partnerships-manager", "Healthcare Partnerships Manager", "Sales & Partnerships", CT,
  "Bring evidence-based AI assessment to hospitals, clinics and health technology companies.",
  "You will work with health organisations adopting AI scribes, decision support and patient-facing tools, and with vendors preparing for regulators.",
  ["Develop relationships with hospitals, health agencies and health tech firms", "Shape offers around procurement and privacy requirements"],
  ["Experience in health technology, health system administration or health sales"]),
J("operations-and-finance-coordinator", "Operations and Finance Coordinator", "G&A", CT,
  "Keep the studio running smoothly as it grows.",
  "You will handle the operational backbone: contracts, invoicing, vendor and supplier registrations, insurance and compliance records.",
  ["Maintain supplier registrations and procurement documents", "Run invoicing, payables and basic bookkeeping", "Coordinate hiring logistics and onboarding"],
  ["Operations or finance administration experience in a small company"],
  ["Experience with government supplier registration"]),
J("research-co-op-students", "Research Co-op and Internship Students", "Students and fellowships", "Co-op / internship (paid)",
  "Paid co-op terms for students in computer science, data science, policy, law and accessibility.",
  "Work on real assessments, open tools and the research library, with direct mentorship.",
  ["Contribute to test sets, research pages and open-source tools", "Present your work to the team at the end of your term"],
  ["Enrolment in a university or college program with a co-op or internship component"],
  ["Interest in AI accountability, accessibility or public policy"]),
J("visiting-research-fellow", "Visiting Research Fellow (AI accountability)", "Students and fellowships", "Fellowship (part time)",
  "A part-time fellowship for researchers who want to turn their work on AI accountability into public tools or guidance.",
  "Fellows bring a project, such as an evaluation method, a dataset audit or a policy analysis, and we help turn it into something practitioners can use, published openly with credit.",
  ["Lead a defined, publishable project over an agreed period", "Collaborate with our assessors and engineers"],
  ["An active research or practice track record related to AI accountability"]),
]
