SECTION = {
    "key": "frameworks", "title": "Frameworks & standards",
    "summary": "Plain-language explainers for the laws, standards and international frameworks that shape AI governance.",
    "groups": ["EU AI Act", "Standards", "Canada and the public sector", "International frameworks", "Security and provenance"],
    "disclaimer": "These explainers summarise frameworks for orientation. They are not legal advice; read the official text before relying on any obligation.",
    "intro": """
Most AI governance programs are built from a small set of building blocks: **a law that sets duties** (such as the EU AI Act), **a risk framework that organises the work** (NIST AI RMF), **a management-system standard that makes it auditable** (ISO/IEC 42001), and **technical guidance for testing and security** (OWASP, MITRE ATLAS). Our [open assessment method](/method/) maps to all of them.
""",
}

def F(slug, title, group, summary, body, sources, **kw):
    return dict(slug=slug, title=title, group=group, tag=group, summary=summary, body=body, sources=sources, **kw)

EUR = ("EUR-Lex: Regulation (EU) 2024/1689 (AI Act)", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj")
EC = ("European Commission: AI Act", "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai")

PAGES = [
F("eu-ai-act-overview", "EU AI Act: an overview", "EU AI Act",
"How the world's first comprehensive AI law works: four risk levels, roles across the value chain, and phased deadlines.",
"""
The **EU Artificial Intelligence Act** (Regulation (EU) 2024/1689) entered into force on 1 August 2024. It regulates AI systems and general-purpose AI models placed on the EU market or whose outputs are used in the EU, wherever the provider is based. A Canadian company selling an AI-enabled product to European customers is in scope.

## Four levels of risk

| Level | Examples | What applies |
|---|---|---|
| **Unacceptable** | Social scoring, manipulative AI, untargeted facial-image scraping | [Banned](/frameworks/eu-ai-act-prohibited/) |
| **High** | Hiring tools, credit scoring, medical devices, critical infrastructure | [Strict obligations](/frameworks/eu-ai-act-high-risk/) before and after market entry |
| **Limited (transparency)** | Chatbots, deepfakes, emotion recognition | [Disclosure duties](/frameworks/eu-ai-act-transparency/) |
| **Minimal** | Spam filters, AI in video games | No new duties; voluntary codes encouraged |

Separately, **general-purpose AI models** (for example large language models) carry their own [obligations](/frameworks/eu-ai-act-gpai/), with more for models posing systemic risk.

## Who has duties

- **Providers** develop an AI system or model and place it on the market under their name. Most obligations fall on them.
- **Deployers** use an AI system in a professional capacity. They must follow instructions, ensure human oversight, keep logs and, in some cases, run a [fundamental rights impact assessment](/frameworks/eu-ai-act-fria/).
- **Importers and distributors** check that providers have done their part.

## Governance

The European **AI Office** in the Commission supervises general-purpose AI models. National market surveillance authorities supervise AI systems. An AI Board, a scientific panel and an advisory forum support implementation.

## Dates

See the [timeline](/frameworks/eu-ai-act-timeline/). The 2026 [AI Omnibus](/watch/eu-ai-omnibus-in-force/) moved the high-risk dates to December 2027 and August 2028.
""", [EUR, EC], keywords=["EU AI Act","risk-based","provider","deployer"]),

F("eu-ai-act-prohibited", "EU AI Act: prohibited practices (Article 5)", "EU AI Act",
"The AI uses banned in the EU since February 2025, plus two prohibitions added in 2026.",
"""
Article 5 bans AI practices considered an unacceptable threat to safety and fundamental rights. These bans have applied since **2 February 2025**, and breaches carry the Act's highest fines.

## The original prohibitions

1. **Manipulation:** subliminal, purposefully manipulative or deceptive techniques that materially distort behaviour and cause significant harm.
2. **Exploiting vulnerabilities** linked to age, disability or social or economic situation.
3. **Social scoring** that leads to detrimental or disproportionate treatment.
4. **Predicting criminal offences** based solely on profiling or personality traits.
5. **Untargeted scraping** of facial images from the internet or CCTV to build facial recognition databases.
6. **Emotion recognition** in workplaces and education, except for medical or safety reasons.
7. **Biometric categorisation** to infer race, political opinions, trade union membership, religious beliefs, sex life or sexual orientation.
8. **Real-time remote biometric identification** in publicly accessible spaces for law enforcement, except in narrowly defined cases with prior authorisation.

## Added by the 2026 AI Omnibus

9. AI systems that generate **non-consensual intimate imagery** of identifiable people.
10. AI systems that generate **child sexual abuse material**.

The Commission has published guidelines interpreting the prohibitions, with examples of what is and is not caught.

## What to do

Screen every AI use case against this list at intake. Ask especially about emotion recognition in HR tools and education technology, which vendors sometimes market as "engagement" or "sentiment" analytics.
""", [EUR, ("European Commission: guidelines on prohibited AI practices","https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-prohibited-artificial-intelligence-ai-practices-defined-ai-act")], keywords=["prohibited","Article 5","social scoring","emotion recognition"]),

F("eu-ai-act-high-risk", "EU AI Act: high-risk AI systems", "EU AI Act",
"Which systems count as high-risk, and what providers and deployers must do before and after they go live.",
"""
## What is high-risk

An AI system is high-risk in two ways:

- **Annex I (products).** It is a safety component of, or is itself, a product covered by EU harmonisation law that requires third-party conformity assessment, such as medical devices, machinery or toys. Applies from **2 August 2028**.
- **Annex III (use cases).** It is used in one of eight areas: biometrics; critical infrastructure; education and vocational training; employment and worker management; access to essential private and public services (such as credit scoring, public benefits, life and health insurance pricing, emergency triage); law enforcement; migration, asylum and border control; and administration of justice and democratic processes. Applies from **2 December 2027**.

An Annex III system is not high-risk if it does not pose a significant risk of harm, for example if it only performs a narrow procedural task or improves the result of a completed human activity. Providers relying on this must document why, and still register.

## Provider obligations (Articles 9 to 17)

- A **risk management system** across the lifecycle
- **Data governance**: training, validation and test data that is relevant, representative and examined for bias
- **Technical documentation** and automatic **record-keeping (logs)**
- **Instructions for use** that let deployers understand and use the system
- Design for **human oversight**
- Appropriate **accuracy, robustness and cybersecurity**
- A **quality management system**, conformity assessment, CE marking, EU declaration of conformity, registration in the EU database
- **Post-market monitoring** and reporting of serious incidents

## Deployer obligations (Article 26)

Use the system according to instructions; assign competent people to oversee it; ensure input data is relevant; monitor operation and report risks; keep logs for at least six months; inform workers before using high-risk AI at work; tell people when a high-risk system makes or assists decisions about them; and for public bodies and some others, complete a [FRIA](/frameworks/eu-ai-act-fria/).

## Standards

Harmonised European standards being developed by CEN and CENELEC will give a presumption of conformity. The first harmonised AI standard was cited in the Official Journal in 2026.
""", [EUR, EC], keywords=["high-risk","Annex III","Annex I","conformity assessment"]),

F("eu-ai-act-gpai", "EU AI Act: general-purpose AI models", "EU AI Act",
"Obligations for providers of foundation models, the systemic-risk tier, and the GPAI Code of Practice.",
"""
Since **2 August 2025**, providers of general-purpose AI (GPAI) models placed on the EU market have specific duties. Models already on the market before that date have until **2 August 2027**. The Commission's enforcement powers, including fines, apply from 2 August 2026.

## All GPAI model providers (Article 53)

- Keep **technical documentation** for the AI Office and national authorities.
- Give **information and documentation to downstream providers** who build AI systems on the model.
- Put in place a **policy to comply with EU copyright law**, including text-and-data-mining opt-outs.
- Publish a **sufficiently detailed summary of training content**, using the Commission's template (published July 2025).

Open-source models released under a free licence are exempt from some of these duties unless they pose systemic risk.

## Models with systemic risk (Article 55)

A model is presumed to have systemic risk when its training compute exceeds **10^25 floating-point operations**, or when the Commission designates it. Providers must also run state-of-the-art evaluations including adversarial testing, assess and mitigate systemic risks, track and report serious incidents, and ensure adequate cybersecurity.

## The Code of Practice

The **General-Purpose AI Code of Practice**, published on 10 July 2025, has three chapters: transparency, copyright, and safety and security (the last only for systemic-risk models). Signing it is voluntary but gives a recognised route to show compliance. Most major model developers have signed all or part of it.

## Why deployers should care

If you build on a GPAI model, the documentation the provider must give you is the starting point for your own risk assessment. Ask for it in [vendor due diligence](/guides/vendor-ai-questionnaire/).
""", [EUR, ("European Commission: General-Purpose AI Code of Practice","https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai")], keywords=["GPAI","foundation model","systemic risk","code of practice"]),

F("eu-ai-act-transparency", "EU AI Act: transparency obligations (Article 50)", "EU AI Act",
"Chatbot disclosure, machine-readable marking of synthetic content, and deepfake labelling, applicable since August 2026.",
"""
Article 50 has applied since **2 August 2026**. It covers four situations:

1. **Interacting with AI.** Providers must design systems that interact with people so that people are told they are dealing with AI, unless it is obvious from the context.
2. **Synthetic content.** Providers of generative AI must mark outputs (audio, image, video, text) in a **machine-readable format** so they can be detected as artificially generated or manipulated. Solutions must be effective, interoperable, robust and reliable as far as technically feasible.
3. **Emotion recognition and biometric categorisation.** Deployers must inform the people exposed.
4. **Deepfakes and public-interest text.** Deployers must disclose that deepfake content is artificial. AI-generated text published to inform the public on matters of public interest must be disclosed, unless a human has reviewed it and someone holds editorial responsibility.

Artistic, satirical and fictional works get lighter treatment: disclosure must not hamper enjoyment of the work.

## Implementation tools

- The Commission's guidelines on Article 50.
- The [Code of Practice on Transparency of AI-Generated Content](/watch/eu-transparency-code/), published June 2026.
- Provenance standards such as [C2PA Content Credentials](/frameworks/c2pa-content-credentials/), and [watermarking](/glossary/watermarking/).
""", [EUR, ("European Commission: Code of Practice on AI-generated content","https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content")], keywords=["Article 50","transparency","deepfake","chatbot disclosure"]),

F("eu-ai-act-timeline", "EU AI Act: timeline of obligations", "EU AI Act",
"Every key date from entry into force in 2024 to the last transition in 2030, as amended in 2026.",
"""
| Date | What applies |
|---|---|
| 1 Aug 2024 | Act enters into force |
| 2 Feb 2025 | Prohibited practices; AI literacy |
| 2 Aug 2025 | General-purpose AI model obligations; governance bodies; penalty rules |
| 2 Aug 2026 | Most remaining provisions, including Article 50 transparency; Commission enforcement powers over GPAI |
| 2 Aug 2027 | GPAI models placed on the market before 2 Aug 2025 must comply |
| 2 Dec 2027 | High-risk obligations for Annex III (stand-alone) systems *(moved by the 2026 AI Omnibus)* |
| 2 Aug 2028 | High-risk obligations for Annex I (product-embedded) systems *(moved by the 2026 AI Omnibus)* |
| 2 Aug 2030 | High-risk systems intended for use by public authorities must comply |
| 31 Dec 2030 | AI components of large-scale EU IT systems (Annex X) must comply |

The original date for most high-risk obligations was 2 August 2026. The [AI Omnibus](/watch/eu-ai-omnibus-in-force/), in force since 27 July 2026, replaced it with fixed later dates.
""", [EUR, EC], keywords=["timeline","dates","deadlines"]),

F("eu-ai-act-penalties", "EU AI Act: penalties and enforcement", "EU AI Act",
"Fines of up to EUR 35 million or 7% of worldwide turnover, and who enforces them.",
"""
## Maximum fines (Article 99)

| Breach | Maximum fine (the higher of) |
|---|---|
| Prohibited practices | EUR 35 million or 7% of worldwide annual turnover |
| Most other obligations (high-risk, transparency, operators' duties) | EUR 15 million or 3% |
| Supplying incorrect or misleading information to authorities | EUR 7.5 million or 1% |

For SMEs and start-ups, the **lower** of the two amounts applies. For providers of general-purpose AI models, the Commission may impose fines of up to EUR 15 million or 3%.

## Who enforces

- **National market surveillance authorities** for AI systems, with powers to request documentation, access source code in some cases, and order withdrawal or recall.
- **The AI Office** for general-purpose AI models.
- **Data protection authorities** continue to enforce the GDPR in parallel.

Member states set their own penalty rules within these ceilings and must take into account the nature, gravity and duration of the breach, cooperation and any prior infringements.
""", [EUR], keywords=["fines","penalties","enforcement"]),

F("eu-ai-act-ai-literacy", "EU AI Act: AI literacy (Article 4)", "EU AI Act",
"Why staff training on AI became a legal topic in 2025, and how to build a proportionate literacy program.",
"""
Article 4 has applied since **2 February 2025**. As adopted in 2024, it requires providers and deployers to take measures to ensure, to their best extent, a sufficient level of AI literacy among staff and others operating AI systems on their behalf, taking into account their knowledge, experience, the context of use and the people affected.

The 2026 [AI Omnibus](/watch/eu-ai-omnibus-in-force/) revisited this article as part of its simplification package. **Check the consolidated text** for how the duty is now framed. Either way, the practical need does not go away: deployers of high-risk AI must assign oversight to people with the necessary competence, training and authority, and that is impossible without literacy.

## A proportionate program

- **Everyone:** what AI is and is not, the organisation's acceptable-use policy, how to spot and report problems.
- **Users of specific tools:** the tool's intended purpose, limits, known failure modes, and when to override it.
- **Overseers and builders:** risk assessment, testing, documentation, and legal duties that apply to their systems.
- **Leaders and boards:** the questions to ask (see our [board guide](/guides/board-oversight-questions/)).

Keep records of who was trained on what. See our [AI literacy guide](/guides/ai-literacy-program/).
""", [EUR, ("European Commission: AI literacy questions and answers","https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers")], keywords=["AI literacy","training","Article 4"]),

F("eu-ai-act-fria", "EU AI Act: fundamental rights impact assessment (Article 27)", "EU AI Act",
"Which deployers must assess fundamental-rights impacts before using a high-risk AI system, and what the assessment covers.",
"""
Before first using certain high-risk AI systems, some **deployers** must assess the impact on fundamental rights.

## Who must do it

- Bodies governed by **public law**, and **private entities providing public services**, deploying Annex III high-risk systems (except critical infrastructure).
- Deployers of AI used for **creditworthiness assessment** or credit scoring, and for **risk assessment and pricing in life and health insurance**.

## What it covers

1. The deployer's processes in which the system will be used, and its intended purpose.
2. How long and how often it will be used.
3. The categories of people and groups likely to be affected.
4. The specific risks of harm to them.
5. How human oversight will work.
6. What happens if risks materialise, including internal governance and complaint mechanisms.

The deployer notifies the market surveillance authority of the results, using a template from the AI Office. Where a data protection impact assessment under the GDPR already covers some points, the FRIA complements it.

Our [method](/method/) uses the same six questions as the core of its impact step, so one piece of work can serve both.
""", [EUR], keywords=["FRIA","fundamental rights","impact assessment","Article 27"]),

F("nist-ai-rmf", "NIST AI Risk Management Framework (AI RMF 1.0)", "Standards",
"The voluntary US framework that organises AI risk work into four functions: Govern, Map, Measure and Manage.",
"""
NIST released the **AI Risk Management Framework 1.0** on 26 January 2023. It is voluntary, sector-neutral and widely used outside the US, including in Canada.

## Characteristics of trustworthy AI

Valid and reliable · Safe · Secure and resilient · Accountable and transparent · Explainable and interpretable · Privacy-enhanced · Fair, with harmful bias managed.

## The four functions

- **Govern.** A culture of risk management: policies, roles, accountability, workforce diversity, and processes for engaging with affected people. Govern runs across the other three.
- **Map.** Establish context: intended purpose, users, settings, benefits, and potential impacts on people and the organisation.
- **Measure.** Analyse and track risks with quantitative and qualitative methods: testing, evaluation, verification and validation (TEVV), and monitoring.
- **Manage.** Prioritise and act on risks: treat, transfer, avoid or accept them; plan responses and recovery; document decisions.

## Companion resources

- The **AI RMF Playbook** suggests actions for each subcategory.
- **Profiles** adapt the framework to a use case or technology, such as the [Generative AI Profile](/frameworks/nist-genai-profile/).
- Crosswalks map the RMF to ISO/IEC 42001, the OECD principles and other frameworks.
""", [("NIST: AI Risk Management Framework","https://www.nist.gov/itl/ai-risk-management-framework"),("NIST AI RMF Playbook","https://airc.nist.gov/airmf-resources/playbook/")], keywords=["NIST","AI RMF","govern map measure manage"]),

F("nist-genai-profile", "NIST Generative AI Profile (NIST AI 600-1)", "Standards",
"Twelve risks that are unique to or made worse by generative AI, with suggested actions mapped to the AI RMF.",
"""
NIST published **AI 600-1, the Generative AI Profile**, in July 2024 as a companion to the [AI RMF](/frameworks/nist-ai-rmf/). It names twelve risks:

1. CBRN information or capabilities
2. **Confabulation** (confidently stated false content, often called [hallucination](/glossary/hallucination/))
3. Dangerous, violent or hateful content
4. Data privacy
5. Environmental impacts
6. Harmful bias or homogenisation
7. Human-AI configuration (over-reliance, anthropomorphism)
8. Information integrity
9. Information security
10. Intellectual property
11. Obscene, degrading or abusive content
12. Value chain and component integration

For each, the profile lists suggested actions under Govern, Map, Measure and Manage, from content provenance to pre-deployment testing and incident disclosure.

## How we use it

The profile's risk list is the backbone of the test plans in our [single-system assessment](/services/single-system-assessment/), especially confabulation, privacy and information integrity, which drive our [testing specialties](/services/testing-specialties/).
""", [("NIST AI 600-1 (PDF)","https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf")], keywords=["generative AI profile","AI 600-1","confabulation"]),

F("iso-iec-42001", "ISO/IEC 42001: AI management systems", "Standards",
"The first certifiable international standard for managing AI responsibly across an organisation.",
"""
**ISO/IEC 42001:2023** specifies requirements for an **AI management system** (AIMS). It follows the same high-level structure as ISO/IEC 27001 for information security, so organisations already certified to 27001 can integrate it.

## What it requires

- **Context and scope:** which AI systems and roles (developer, provider, user) are covered.
- **Leadership:** an AI policy, roles and responsibilities, top-management commitment.
- **Planning:** AI risk assessment and treatment, and an **AI system impact assessment** for individuals and society.
- **Support and operation:** resources, competence, awareness, documented processes across the AI lifecycle.
- **Performance evaluation and improvement:** monitoring, internal audit, management review, corrective action.

Annex A lists reference controls (covering policies, internal organisation, resources, impact assessment, lifecycle, data, information for interested parties, use of AI systems and third-party relationships), and Annex B gives implementation guidance.

## Certification

Accredited certification bodies can certify an AIMS. **ISO/IEC 42006:2025** sets requirements for those bodies. Certification shows a working management system; it does not certify that any individual AI system is safe or lawful.

## Related standards

[ISO/IEC 23894](/frameworks/iso-iec-23894/) (risk management), [ISO/IEC 42005](/frameworks/iso-iec-42005/) (impact assessment), [ISO/IEC 22989 and 23053](/frameworks/iso-iec-22989-23053/) (concepts).
""", [("ISO: ISO/IEC 42001:2023","https://www.iso.org/standard/42001")], keywords=["ISO 42001","AIMS","certification","management system"]),

F("iso-iec-23894", "ISO/IEC 23894: AI risk management", "Standards",
"Guidance on applying ISO 31000 risk management to the specific risks of AI.",
"""
**ISO/IEC 23894:2023** gives guidance on managing risk related to AI. It adapts the principles, framework and process of **ISO 31000** (risk management) to AI, adding AI-specific risk sources such as lack of transparency, complexity of the environment, system hardware issues, the level of automation, machine learning itself, and system lifecycle issues.

It is guidance, not certifiable on its own. Organisations typically use it to design the risk assessment that [ISO/IEC 42001](/frameworks/iso-iec-42001/) requires, and to align with the [NIST AI RMF](/frameworks/nist-ai-rmf/).
""", [("ISO: ISO/IEC 23894:2023","https://www.iso.org/standard/77304.html")], keywords=["ISO 23894","risk management","ISO 31000"]),

F("iso-iec-42005", "ISO/IEC 42005: AI system impact assessment", "Standards",
"International guidance, published in 2025, on assessing how an AI system may affect people and society.",
"""
**ISO/IEC 42005:2025** provides guidance for organisations performing **AI system impact assessments**: considering how an AI system and its foreseeable applications may affect individuals, groups and society, both positively and negatively.

It covers when to assess (and reassess) across the lifecycle, how to document the assessment, how to involve stakeholders, and how to integrate the work with risk management and the impact assessment that [ISO/IEC 42001](/frameworks/iso-iec-42001/) requires.

It sits naturally alongside legal assessments such as the EU [FRIA](/frameworks/eu-ai-act-fria/), Canada's [Algorithmic Impact Assessment](/frameworks/canada-directive-adm/) and GDPR data protection impact assessments.
""", [("ISO: ISO/IEC 42005:2025","https://www.iso.org/standard/44545.html")], keywords=["ISO 42005","impact assessment"]),

F("iso-iec-22989-23053", "ISO/IEC 22989 and 23053: AI concepts and ML framework", "Standards",
"The shared vocabulary of AI standards: what an AI system, a model and the lifecycle are.",
"""
- **ISO/IEC 22989:2022** sets out **concepts and terminology** for AI: AI system, AI agent, knowledge, machine learning, neural networks, trustworthiness characteristics, the AI lifecycle and stakeholder roles.
- **ISO/IEC 23053:2022** describes a **framework for AI systems using machine learning**: data, model development, training, evaluation, and the components of an ML system.

These are the dictionary for the rest of the ISO/IEC JTC 1/SC 42 family. Using their terms in your policies makes later certification and audits smoother. Our [glossary](/glossary/) follows them where possible.
""", [("ISO: ISO/IEC 22989:2022","https://www.iso.org/standard/74296.html"),("ISO/IEC JTC 1/SC 42 (AI standards committee)","https://www.iso.org/committee/6794475.html")], keywords=["ISO 22989","terminology","ISO 23053"]),

F("canada-directive-adm", "Canada: Directive on Automated Decision-Making and the AIA", "Canada and the public sector",
"The Treasury Board rule that requires federal institutions to assess and safeguard automated decisions about the public.",
"""
The **Directive on Automated Decision-Making** took effect on 1 April 2019 and is reviewed periodically by the Treasury Board of Canada Secretariat (TBS). It applies to federal institutions' automated systems that make or support administrative decisions about clients, such as eligibility for benefits or immigration.

## The Algorithmic Impact Assessment (AIA)

Before production, institutions complete the **AIA**, an online questionnaire that scores the system's risk and mitigation. The result is an **impact level from I (little impact) to IV (very high impact)**. Completed AIAs are published on the Open Government Portal.

## Requirements scale with impact

- **Peer review** by qualified experts (higher levels).
- **Notice** to people that an automated system is used, in plain language.
- **Human involvement:** at higher levels, decisions cannot be made without specific human intervention points.
- **Explanation** of how and why a decision was made.
- **Testing and monitoring** for unintended bias and outcomes, before and during production.
- **Data quality**, security, and documentation; **training** for employees; **recourse** for people affected.

## Why it matters beyond government

The AIA is one of the most mature public impact-assessment tools in the world, and its questions are a good template for any organisation. Vendors selling to federal departments should expect to supply what the AIA needs.
""", [("TBS: Directive on Automated Decision-Making","https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32592"),("Algorithmic Impact Assessment tool","https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai/algorithmic-impact-assessment.html")], keywords=["Directive on Automated Decision-Making","AIA","Treasury Board","federal"]),

F("canada-voluntary-code", "Canada: Voluntary Code of Conduct on Advanced Generative AI", "Canada and the public sector",
"Canada's 2023 commitments for developers and managers of advanced generative AI systems.",
"""
Launched by Innovation, Science and Economic Development Canada in **September 2023**, the code asks signatories to commit to six outcomes:

1. **Accountability:** a risk management framework proportionate to the system.
2. **Safety:** risk assessments and mitigations before deployment, including for misuse.
3. **Fairness and equity:** assess and mitigate bias, using diverse training data.
4. **Transparency:** publish information about capabilities and limitations, and make AI-generated content identifiable.
5. **Human oversight and monitoring:** monitor after deployment and report incidents.
6. **Validity and robustness:** test thoroughly and protect against attacks.

Dozens of organisations have signed, from Canadian start-ups to multinationals. The code remains a reference point under the 2026 [AI for All](/watch/canada-ai-for-all/) strategy.
""", [("ISED: Voluntary Code of Conduct","https://ised-isde.canada.ca/site/ised/en/voluntary-code-conduct-responsible-development-and-management-advanced-generative-ai-systems")], keywords=["voluntary code","generative AI","ISED","Canada"]),

F("canada-genai-guide", "Canada: Guide on the use of generative AI in the federal government", "Canada and the public sector",
"TBS guidance for federal employees using generative AI, built around the FASTER principles.",
"""
The Treasury Board Secretariat's **Guide on the use of generative artificial intelligence** helps federal institutions use tools such as chatbots and writing assistants responsibly. Its core is the **FASTER** principles:

- **Fair:** content does not include or amplify bias; it respects human rights, accessibility and procedural fairness.
- **Accountable:** the institution takes responsibility for content and decisions, and checks outputs.
- **Secure:** infrastructure and tools fit the security classification of the information; privacy is protected.
- **Transparent:** users are told when they interact with AI; AI-generated content is identified.
- **Educated:** staff learn the strengths, limits and responsible use of the tools.
- **Relevant:** the tool meets a real user need and is the right tool for the job.

The guide also cautions against entering sensitive or protected information into public tools and against relying on generative AI for decisions about people. It sits alongside the [Directive on Automated Decision-Making](/frameworks/canada-directive-adm/) and the AI Strategy for the Federal Public Service.
""", [("TBS: Guide on the use of generative AI","https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai/guide-use-generative-ai.html")], keywords=["FASTER","generative AI","federal government","TBS"]),

F("oecd-ai-principles", "OECD AI Principles", "International frameworks",
"The first intergovernmental AI standard (2019, updated 2024), adhered to by dozens of countries including Canada.",
"""
Adopted in May 2019 and updated in May 2024, the **OECD Recommendation on Artificial Intelligence** sets five values-based principles:

1. Inclusive growth, sustainable development and well-being
2. Respect for the rule of law, human rights and democratic values, including fairness and privacy
3. Transparency and explainability
4. Robustness, security and safety
5. Accountability

and five recommendations for governments: invest in AI research; foster an inclusive AI ecosystem; enable an interoperable governance and policy environment; build human capacity and prepare for labour market change; and cooperate internationally.

The OECD's **definition of an AI system** (revised in 2023) was adopted almost word-for-word by the EU AI Act. The **OECD.AI Policy Observatory** tracks national AI policies, and the OECD hosts the reporting framework for the [G7 Hiroshima Code of Conduct](/frameworks/g7-hiroshima-process/).
""", [("OECD.AI: AI Principles","https://oecd.ai/en/ai-principles"),("OECD.AI Policy Observatory","https://oecd.ai/")], keywords=["OECD","principles","AI definition"]),

F("unesco-recommendation", "UNESCO Recommendation on the Ethics of AI", "International frameworks",
"The first global standard on AI ethics, adopted by all UNESCO member states in 2021.",
"""
UNESCO's **Recommendation on the Ethics of Artificial Intelligence** was adopted in November 2021 by its 193 member states. It rests on four values (human rights and dignity; living in peaceful, just and interconnected societies; diversity and inclusiveness; environment and ecosystem flourishing) and ten principles, including proportionality, safety, privacy, multi-stakeholder governance, transparency, human oversight and sustainability.

It is unusual for its **policy action areas**, covering gender, culture, education, health, labour and the environment. UNESCO supports implementation with a **Readiness Assessment Methodology** for countries and an **Ethical Impact Assessment** tool for public procurement of AI.
""", [("UNESCO: Ethics of AI","https://www.unesco.org/en/artificial-intelligence/recommendation-ethics")], keywords=["UNESCO","ethics","recommendation"]),

F("council-of-europe-convention", "Council of Europe Framework Convention on AI", "International frameworks",
"The first legally binding international treaty on AI, human rights, democracy and the rule of law.",
"""
The **Council of Europe Framework Convention on Artificial Intelligence and Human Rights, Democracy and the Rule of Law** was adopted on 17 May 2024 and opened for signature on 5 September 2024. Signatories include the European Union, the United Kingdom and the United States, among others, and it is open to non-European states.

## What it requires of parties

- Measures so that AI activities across the lifecycle are consistent with human rights, democracy and the rule of law.
- Principles including human dignity and autonomy, transparency and oversight, accountability, equality and non-discrimination, privacy, reliability and safe innovation.
- Risk and impact assessment, documentation, remedies and procedural safeguards for people affected.

It applies fully to public authorities; parties choose how to address private-sector risks. It enters into force after five ratifications, including three Council of Europe member states. Check the Treaty Office for the current list of signatures and ratifications.
""", [("Council of Europe: Framework Convention on AI","https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence")], keywords=["Council of Europe","treaty","convention","human rights"]),

F("g7-hiroshima-process", "G7 Hiroshima AI Process and Code of Conduct", "International frameworks",
"Guiding principles and a voluntary code for organisations developing advanced AI, with OECD-hosted public reporting.",
"""
Launched under Japan's 2023 G7 presidency, the **Hiroshima AI Process** produced, on 30 October 2023, the *International Guiding Principles* and an *International Code of Conduct for Organizations Developing Advanced AI Systems*.

The code's eleven actions include identifying and mitigating risks across the lifecycle, monitoring for misuse after deployment, publicly reporting capabilities and limitations, responsible information sharing and incident reporting, AI governance and risk management policies, security controls, content authentication and provenance (such as watermarking), prioritising research on societal and safety risks, and respecting data protection and intellectual property.

In 2025 the OECD launched a **reporting framework**, and organisations began publishing reports on how they apply the code, a useful public source when assessing a vendor.
""", [("OECD: Hiroshima AI Process reporting framework","https://transparency.oecd.ai/")], keywords=["G7","Hiroshima","code of conduct"]),

F("un-ai-governance", "United Nations: Global Dialogue and Scientific Panel on AI", "International frameworks",
"The UN's two new AI bodies, created in 2025, and what they are meant to do.",
"""
In August 2025 the UN General Assembly agreed to establish two mechanisms, following the 2024 **Global Digital Compact**:

- An **Independent International Scientific Panel on AI**, a group of experts that issues evidence-based assessments of AI's opportunities, risks and impacts, in the spirit of the climate panel (IPCC).
- A **Global Dialogue on AI Governance**, where governments and other stakeholders discuss international cooperation, meeting alongside existing UN events.

These do not create binding rules. Their value is inclusion: most countries have no seat at G7 or frontier-lab tables, and the dialogue gives them one. See also UNESCO's [Recommendation](/frameworks/unesco-recommendation/) and the ITU's AI for Good platform.
""", [("United Nations: Global Digital Compact","https://www.un.org/global-digital-compact/en"),("ITU: AI for Good","https://aiforgood.itu.int/")], keywords=["United Nations","scientific panel","global dialogue"]),

F("international-ai-safety-report", "International AI Safety Report", "International frameworks",
"The scientific synthesis on general-purpose AI risks, chaired by Yoshua Bengio, first published in 2025.",
"""
Commissioned after the 2023 Bletchley Park summit, the **International AI Safety Report** brings together independent experts nominated by dozens of countries and international organisations, chaired by [Yoshua Bengio](/researchers/yoshua-bengio/). An interim report appeared in May 2024, the first full report in January 2025 ahead of the Paris AI Action Summit, and later editions and updates followed.

It summarises the evidence on what general-purpose AI can do, risks from malicious use, malfunctions (including reliability and bias) and systemic effects (labour markets, concentration, environment, privacy, copyright), and the state of technical mitigations. It deliberately makes no policy recommendations.

For anyone writing a risk assessment, it is the most authoritative neutral reference on frontier AI risk.
""", [("International AI Safety Report","https://internationalaisafetyreport.org/")], keywords=["AI safety report","Bengio","frontier risk"]),

F("singapore-ai-verify", "Singapore AI Verify", "Security and provenance",
"An open-source governance testing framework and toolkit from Singapore, aligned to international principles.",
"""
**AI Verify** is a testing framework and software toolkit developed by Singapore's Infocomm Media Development Authority (IMDA). Launched in 2022 and open-sourced in 2023 under the **AI Verify Foundation**, it combines technical tests (for example fairness, robustness and explainability metrics on a model) with process checks against governance principles drawn from international frameworks.

The foundation has extended the work to generative AI with **Project Moonshot**, a toolkit for benchmarking and red-teaming large language models, and ran a **Global AI Assurance Pilot** pairing deployers with testers.

It is a strong example of governance made testable, and a useful reference when designing [testing](/services/testing-specialties/) for an assessment.
""", [("AI Verify Foundation","https://aiverifyfoundation.sg/"),("AI Verify on GitHub","https://github.com/aiverify-foundation")], keywords=["AI Verify","Singapore","testing","Moonshot"]),

F("c2pa-content-credentials", "C2PA and Content Credentials", "Security and provenance",
"An open technical standard for showing where digital content came from and how it was edited.",
"""
The **Coalition for Content Provenance and Authenticity (C2PA)**, founded in 2021 by companies including Adobe, Microsoft, Intel, Arm, Truepic and the BBC, publishes an open specification for **content provenance**.

## How it works

A C2PA **manifest** is attached to an image, video, audio file or document. It records assertions (who created it, with what tool, what edits were made, whether AI was used) and is **cryptographically signed**, so tampering can be detected. Viewers show this as **Content Credentials**. Because metadata can be stripped, the specification also supports soft bindings such as invisible watermarks that point back to the manifest.

## Why it matters for compliance

Provenance is one of the techniques regulators point to for marking synthetic content, including under the EU's [Article 50](/frameworks/eu-ai-act-transparency/) and California's AI Transparency Act. The EU's 2026 transparency code expects layered marking, for which signed metadata plus a watermark is a common answer.
""", [("C2PA","https://c2pa.org/"),("Content Authenticity Initiative","https://contentauthenticity.org/")], keywords=["C2PA","provenance","content credentials","watermark"]),

F("owasp-llm-top-10", "OWASP Top 10 for LLM Applications", "Security and provenance",
"The ten most critical security risks in applications built on large language models (2025 edition).",
"""
The **OWASP GenAI Security Project** publishes a widely used list of LLM application risks. The 2025 edition:

1. **Prompt injection:** inputs (direct or hidden in documents and web pages) that change the model's behaviour.
2. **Sensitive information disclosure:** leaking personal data, secrets or confidential business information.
3. **Supply chain:** vulnerable or tampered models, datasets, plugins and dependencies.
4. **Data and model poisoning:** manipulated training or fine-tuning data.
5. **Improper output handling:** passing model output to other systems without validation.
6. **Excessive agency:** giving an LLM more permissions, tools or autonomy than it needs.
7. **System prompt leakage:** exposing instructions that contain secrets or controls.
8. **Vector and embedding weaknesses:** risks in retrieval-augmented generation pipelines.
9. **Misinformation:** false or misleading outputs presented as fact.
10. **Unbounded consumption:** runaway costs or denial of service.

Several of these (2, 6, 9) are core to our [testing specialties](/services/testing-specialties/). For threats against ML models more broadly, see [MITRE ATLAS](/frameworks/mitre-atlas/).
""", [("OWASP GenAI Security Project","https://genai.owasp.org/")], keywords=["OWASP","LLM security","prompt injection"]),

F("mitre-atlas", "MITRE ATLAS", "Security and provenance",
"A knowledge base of real-world adversary tactics and techniques against AI systems.",
"""
**ATLAS** (Adversarial Threat Landscape for Artificial-Intelligence Systems) is maintained by MITRE and modelled on its widely used ATT&CK framework for cyber threats. It catalogues **tactics** (the attacker's goal, such as reconnaissance, ML model access or exfiltration), **techniques** (how they do it, such as prompt injection, model evasion, data poisoning or model inversion) and **case studies** drawn from real incidents and red-team exercises.

Security teams use ATLAS to threat-model AI systems, plan red-team exercises and map detections. Paired with the [OWASP LLM Top 10](/frameworks/owasp-llm-top-10/), it gives a practical security checklist for AI.
""", [("MITRE ATLAS","https://atlas.mitre.org/")], keywords=["MITRE","ATLAS","adversarial","threat modelling"]),
]
