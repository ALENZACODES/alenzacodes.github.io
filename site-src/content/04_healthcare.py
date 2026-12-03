SECTION = {
    "key": "healthcare", "hero": ('/assets/healthcare-hero.jpg', 'Illustration: a stethoscope whose tube becomes circuit lines'), "title": "Healthcare AI compliance",
    "summary": "What applies when AI touches patients, clinicians and health data: device rules, privacy law, and practical checklists for Canada, the US and Europe.",
    "groups": ["Accessibility", "Canada", "United States", "Europe and international", "Practice guides"],
    "disclaimer": "General information only, not legal, regulatory or medical advice. Medical device and health privacy obligations depend on specific facts; consult the regulator's current guidance and qualified advisers.",
    "intro": """
Healthcare is where AI governance is most mature and the stakes are highest. Three questions decide what applies:

1. **Is it a medical device?** If the software is intended to diagnose, treat, mitigate or prevent disease, device regulators (Health Canada, the FDA, EU notified bodies) are involved.
2. **Does it use personal health information?** Then health privacy law (PHIPA, HIPAA, the GDPR) governs collection, use, disclosure and security.
3. **Who is accountable for the decision?** Clinicians and institutions remain responsible for care, whatever the tool says.

Start with the jurisdiction pages, then use the practice guides to put controls in place.
""",
}

def H(slug, title, group, summary, body, sources, **kw):
    return dict(slug=slug, title=title, group=group, tag="Healthcare · " + group, summary=summary, body=body, sources=sources, **kw)

HC_ML = ("Health Canada: Pre-market guidance for ML-enabled medical devices", "https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/pre-market-guidance-machine-learning-enabled-medical-devices.html")
FDA_AI = ("FDA: Artificial Intelligence-Enabled Medical Devices", "https://www.fda.gov/medical-devices/digital-health-center-excellence/artificial-intelligence-enabled-medical-devices")

PAGES = [
H("health-canada-mlmd", "Health Canada: machine learning-enabled medical devices", "Canada",
"How Health Canada regulates software that uses machine learning, from classification to the evidence a licence application needs.",
"""
Health Canada regulates **medical devices** under the *Food and Drugs Act* and the *Medical Devices Regulations*. Software that meets the definition of a device, including software that uses machine learning (an **MLMD**), is regulated by risk class (I to IV). Class II to IV devices need a **medical device licence** before sale.

## The February 2025 pre-market guidance

Health Canada finalised its *Pre-market guidance for machine learning-enabled medical devices* on 5 February 2025. Key expectations:

- **Say it uses ML.** State in the cover letter of a Class II, III or IV application that the device uses machine learning.
- **Good machine learning practice.** Show how the [GMLP principles](/healthcare/gmlp-principles/) were applied across design, data, training and testing.
- **Data.** Describe training, tuning and test datasets: sources, size, representativeness of the intended population (including sex, gender and other identity factors), labelling and independence of the test set.
- **Performance.** Provide clinically relevant evidence, including how the human-AI team performs, not just the model alone.
- **Transparency.** Give users clear information on intended use, performance, limitations and inputs. See [transparency principles](/healthcare/transparency-principles/).
- **Planned changes.** Use a [predetermined change control plan](/healthcare/health-canada-pccp/) for anticipated model updates.
- **Cybersecurity** and **risk management** throughout the lifecycle.

## 2026 developments

Since 1 January 2026, the Minister can impose or amend **terms and conditions** on a licence at any point in the lifecycle, and new guidance on significant change, clinical evidence and post-market analyses followed. See our [briefing](/watch/health-canada-2026-guidance/).

## Is my software a device?

Health Canada's guidance on *software as a medical device* explains which software is excluded, for example tools that only support administrative tasks, or that only display information for a clinician to review independently.
""", [HC_ML, ("Health Canada: Software as a Medical Device guidance","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/software-medical-device-guidance-document.html")], keywords=["Health Canada","MLMD","medical device licence","SaMD"]),

H("health-canada-pccp", "Predetermined change control plans (PCCPs) in Canada", "Canada",
"How a PCCP lets manufacturers update an ML model within pre-authorised limits, without a new licence application each time.",
"""
Machine learning models need updating: retraining on new data, recalibrating thresholds, adapting to new hardware. Normally a **significant change** to a licensed Class III or IV device requires a licence amendment. A **predetermined change control plan (PCCP)** lets Health Canada authorise specific, planned changes in advance.

## What a PCCP contains

1. **Description of the changes:** exactly which modifications are planned (for example, retraining with additional data from new sites) and their boundaries.
2. **Change protocol:** how each change will be developed, validated and implemented, including data management, retraining practices, performance evaluation methods and acceptance criteria.
3. **Impact assessment:** the benefits and risks of the changes and how risks are mitigated, including effects on different patient sub-populations.

Changes outside the authorised plan still go through the normal significant-change process.

## The shared principles

Health Canada, the FDA and the UK MHRA published five guiding principles for PCCPs in 2023: **focused and bounded, risk-based, evidence-based, transparent, and taking a total product lifecycle perspective.** Canada's approach is closely aligned with the [FDA's](/healthcare/fda-pccp/), which makes a single, well-designed plan reusable across both markets.
""", [HC_ML, ("Health Canada: PCCP guiding principles","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/predetermined-change-control-plans-machine-learning-enabled-medical-devices.html")], keywords=["PCCP","predetermined change control plan","significant change"]),

H("gmlp-principles", "Good Machine Learning Practice (GMLP): the 10 principles", "Canada",
"The ten principles Health Canada, the FDA and the MHRA set out in 2021 for developing medical device ML.",
"""
In October 2021, Health Canada, the US FDA and the UK MHRA jointly published ten guiding principles for **Good Machine Learning Practice** in medical device development. The International Medical Device Regulators Forum (IMDRF) has since adopted its own GMLP principles building on them.

1. **Multi-disciplinary expertise** is used throughout the total product lifecycle.
2. **Good software engineering and security practices** are implemented.
3. **Clinical study participants and datasets are representative** of the intended patient population.
4. **Training datasets are independent of test sets.**
5. **Reference datasets** are based on the best available methods.
6. **Model design is tailored to the available data** and reflects the intended use.
7. Focus is placed on the **performance of the human-AI team.**
8. **Testing demonstrates device performance** during clinically relevant conditions.
9. **Users are provided clear, essential information.**
10. **Deployed models are monitored** for performance, and re-training risks are managed.

## Using them outside device regulation

These principles are good practice for any clinical AI, including tools that fall outside device rules (for example some administrative or documentation tools). We use them as the backbone of our [clinical validation checklist](/healthcare/clinical-validation/).
""", [("Health Canada: GMLP guiding principles","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/good-machine-learning-practice-medical-device-development.html"),("FDA: GMLP guiding principles","https://www.fda.gov/medical-devices/software-medical-device-samd/good-machine-learning-practice-medical-device-development-guiding-principles")], keywords=["GMLP","good machine learning practice","10 principles"]),

H("transparency-principles", "Transparency for ML-enabled medical devices", "Canada",
"The 2024 principles on what clinicians and patients should be told about an ML device: who, why, what, where, when and how.",
"""
In June 2024, Health Canada, the FDA and the MHRA published guiding principles on **transparency for machine learning-enabled medical devices**. Transparency here means communicating the right information to the right people (clinicians, patients, caregivers, administrators) in a way they can use.

The principles ask manufacturers to consider:

- **Who** needs information: every user and the people affected.
- **Why** it matters: safe and effective use, informed decisions, trust, and detecting problems.
- **What** to share: intended use, how the device fits into care, performance (including for sub-populations), known limitations and risks, how the model was developed, and how it is updated and monitored.
- **Where** to share it: labelling, the user interface, training materials, public summaries.
- **When:** at the right moments in the workflow, and whenever the device changes.
- **How:** using human-centred design, plain language and layered detail.

A practical test: could a busy clinician, at the moment of use, tell what the output means, how confident to be in it, and when not to trust it?
""", [("Health Canada: Transparency for MLMD guiding principles","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/transparency-machine-learning-guiding-principles.html")], keywords=["transparency","labelling","MLMD"]),

H("phipa-and-ai", "PHIPA and AI in Ontario health care", "Canada",
"How Ontario's health privacy law applies when hospitals, clinics and vendors use AI with personal health information.",
"""
Ontario's *Personal Health Information Protection Act, 2004* (PHIPA) governs **health information custodians** (doctors, hospitals, pharmacies, labs, long-term care homes and others) and their **agents**.

## Key rules for AI projects

- **Purpose and necessity.** Collection, use and disclosure must be permitted by PHIPA and limited to what is reasonably necessary. Using records to train a model is a new use that needs a lawful basis (for example, research approved by a research ethics board under PHIPA's research provisions, or properly de-identified data).
- **Agents and service providers.** A vendor that processes personal health information for a custodian acts as an agent or an electronic service provider. The custodian remains accountable and needs a written agreement covering permitted uses, security, retention, breach notification and a ban on secondary use (such as training the vendor's own models).
- **Security.** Reasonable safeguards against theft, loss and unauthorised use, including access controls and audit logs.
- **Breaches.** Notify affected individuals and, in prescribed cases, the IPC. The IPC can issue orders and, since 2024, administrative monetary penalties.
- **Patients' rights** to access and correct their records apply to AI-generated notes that enter the chart.

## Regulator guidance

The IPC's January 2026 guidance on [AI scribes](/healthcare/ai-scribes/), and its joint principles with the Ontario Human Rights Commission (valid and reliable, safe, privacy-protective, human-rights affirming, transparent, accountable), set out what the regulator will expect.
""", [("Ontario e-Laws: PHIPA","https://www.ontario.ca/laws/statute/04p03"),("Information and Privacy Commissioner of Ontario","https://www.ipc.on.ca/")], keywords=["PHIPA","Ontario","custodian","health privacy"]),

H("canada-health-privacy", "Health privacy law across Canada", "Canada",
"Which law applies to health data in each province, and where PIPEDA fits.",
"""
Canada has no single health privacy law. The applicable statute depends on the province and on who holds the data.

| Jurisdiction | Main health privacy law |
|---|---|
| Ontario | *Personal Health Information Protection Act* ([PHIPA](/healthcare/phipa-and-ai/)) |
| Alberta | *Health Information Act* (privacy impact assessments submitted to the commissioner) |
| British Columbia | No single health statute: *PIPA* (private sector), *FIPPA* (public bodies), *E-Health Act* |
| Quebec | *Act respecting health and social services information* (in force 2024), plus Law 25 rules |
| Manitoba, Saskatchewan, New Brunswick, Nova Scotia, Newfoundland and Labrador, PEI | Each has a dedicated personal health information act |
| Federal / private sector | *PIPEDA* applies to commercial activity unless a provincial law is deemed substantially similar |

## Practical consequences for AI vendors

A product used in several provinces must satisfy each one: consent models, data residency expectations, breach-notification triggers and impact-assessment duties differ. Build to the strictest common requirements, and document data flows by province.
""", [("Office of the Privacy Commissioner: provincial and territorial privacy laws","https://www.priv.gc.ca/en/about-the-opc/what-we-do/provincial-and-territorial-collaboration/provincial-and-territorial-privacy-laws-and-oversight/")], keywords=["health privacy","provinces","PIPEDA"]),

H("ai-scribes", "AI scribes in Canadian health care", "Canada",
"What privacy regulators expect before a clinic or hospital adopts ambient AI documentation tools.",
"""
**AI scribes** listen to a clinical encounter (in person or virtual), transcribe it and draft a note or summary for the clinician. Adoption has been rapid, supported by provincial programs, and in January 2026 the Ontario and B.C. privacy commissioners issued guidance. Alberta and Newfoundland and Labrador regulators have addressed the topic too.

## Before you adopt

- **Necessity and proportionality.** Be clear about the problem the scribe solves and why less intrusive options will not do.
- **Privacy impact assessment** and **threat risk assessment.** In Alberta, submit the PIA to the commissioner before implementation.
- **Vendor due diligence.** Where is audio processed and stored? Is it used to train the vendor's models? How long is it kept? Who can access it? What happens at contract end?
- **Contract terms** that prohibit secondary use and require deletion and breach notification.

## In use

- **Tell patients**, and in B.C. do not rely on implied consent for recording. Offer a way to decline without affecting care.
- **Clinician review.** Every AI-drafted note must be reviewed and corrected before it enters the record. Watch for omissions, hallucinated findings and misattributed statements.
- **Control invitations.** A 2024 Ontario incident in which a former physician's AI scribe joined and recorded a hospital's virtual rounds shows why access to meeting links and bots must be managed.
- **Retention.** Delete recordings and transcripts once the note is finalised, unless there is a lawful reason to keep them.
- **Monitor quality** and equity: accuracy can vary with accents, languages and speech differences.
""", [("IPC Ontario","https://www.ipc.on.ca/"),("OIPC B.C.: AI scribe guidance news release","https://www.oipc.bc.ca/documents/news-releases/3083"),("OIPC Alberta","https://oipc.ab.ca/")], keywords=["AI scribe","ambient documentation","clinical notes"]),

H("research-ethics-tcps2", "Research ethics and health AI (TCPS 2)", "Canada",
"When AI work with health data is research, what Canadian research ethics boards will ask, and how Indigenous data sovereignty applies.",
"""
Building or validating AI models on patient data is often **research**, and in Canada research involving humans at institutions funded by CIHR, NSERC or SSHRC follows the **Tri-Council Policy Statement: Ethical Conduct for Research Involving Humans (TCPS 2)**.

## What a research ethics board (REB) will ask

- **Consent or waiver.** Secondary use of identifiable data generally needs consent, unless the REB approves an alteration or waiver because consent is impracticable and privacy is protected.
- **Identifiability.** How data is de-identified, the risk of re-identification (higher with rich clinical data and linkage), and who holds keys.
- **Privacy safeguards** consistent with health privacy law, such as PHIPA's research provisions.
- **Benefits and harms** to participants and to groups, including the risk that a biased model harms a community.
- **Commercialisation** and data sharing with industry partners.

## Indigenous data

TCPS 2 Chapter 9 sets requirements for research involving First Nations, Inuit and Métis peoples, including community engagement. Many communities also assert the **First Nations principles of OCAP®** (ownership, control, access and possession). AI projects using data about Indigenous peoples should engage early and respect these principles.
""", [("Panel on Research Ethics: TCPS 2 (2022)","https://ethics.gc.ca/eng/policy-politique_tcps2-eptc2_2022.html"),("First Nations Information Governance Centre: OCAP","https://fnigc.ca/ocap-training/")], keywords=["TCPS 2","research ethics","REB","OCAP"]),

H("fda-ai-enabled-devices", "FDA oversight of AI-enabled medical devices", "United States",
"How the FDA reviews AI-enabled device software, the main pathways, and the guidance that shapes submissions.",
"""
The FDA's Center for Devices and Radiological Health (CDRH) regulates **devices**, including AI-enabled device software functions, under the Federal Food, Drug, and Cosmetic Act. The FDA has said plainly that it does not regulate AI as such.

## Pathways

- **510(k):** substantial equivalence to a legally marketed predicate. Most AI devices to date have been cleared this way.
- **De Novo:** for novel low-to-moderate risk devices without a predicate.
- **Premarket approval (PMA):** for high-risk (Class III) devices.

The FDA keeps a public **list of AI-enabled devices** authorised for marketing, now numbering well over a thousand, most in radiology.

## Key guidance

- **Predetermined change control plans** for AI-enabled device software, final guidance December 2024. See [FDA PCCPs](/healthcare/fda-pccp/).
- **AI-enabled device software functions: lifecycle management and marketing submission recommendations**, a draft issued January 2025 covering what a submission should contain (device description, data, model development, performance validation, bias, transparency, cybersecurity, post-market monitoring). Check the FDA site for its current status.
- **Clinical decision support software** guidance. See [CDS](/healthcare/fda-cds-software/).
- **Generative AI.** A 2026 discussion paper explores how to evaluate generative-AI-enabled devices. See our [briefing](/watch/fda-genai-discussion-paper/).

The Q-Submission program lets manufacturers get FDA feedback before filing.
""", [FDA_AI, ("FDA: AI-enabled device software functions draft guidance","https://www.fda.gov/regulatory-information/search-fda-guidance-documents/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing")], keywords=["FDA","510(k)","De Novo","AI-enabled device"]),

H("fda-pccp", "FDA predetermined change control plans for AI", "United States",
"The FDA's final 2024 guidance on authorising planned AI model changes in advance.",
"""
In December 2024 the FDA finalised *Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions*. The authority for PCCPs comes from the Food and Drug Omnibus Reform Act of 2022.

## Three components

1. **Description of modifications:** the specific planned changes, such as retraining with new data or improving performance for a sub-population.
2. **Modification protocol:** methods for data management, retraining, performance evaluation and update procedures, with acceptance criteria and how users will be informed.
3. **Impact assessment:** benefits and risks of each change, including cumulative effects, and how risks are mitigated.

A modification implemented according to an authorised PCCP does not need a new marketing submission. Changes outside it do.

## Design tips

- Keep modifications **bounded and specific**; vague plans invite questions.
- Tie acceptance criteria to **clinically meaningful** metrics, by sub-group.
- Plan **user communication** for each update (labelling, release notes).
- Align with the Canadian [PCCP](/healthcare/health-canada-pccp/) to reuse the work.
""", [("FDA: PCCP final guidance","https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence")], keywords=["FDA PCCP","FDORA","model updates"]),

H("fda-cds-software", "Clinical decision support software and the FDA", "United States",
"When software that supports clinical decisions is, and is not, a regulated device in the US.",
"""
The 21st Century Cures Act (2016) excluded some **clinical decision support (CDS)** software from the device definition. Under the statute, non-device CDS must meet **all four** criteria:

1. It does **not** acquire, process or analyse a medical image, a signal from an in vitro diagnostic device, or a pattern or signal from a signal-acquisition system.
2. It **displays, analyses or prints medical information** about a patient or other medical information (such as guidelines or studies).
3. It **supports or provides recommendations to a health care professional** about prevention, diagnosis or treatment.
4. It lets the professional **independently review the basis** for the recommendations, so they do not rely primarily on the software.

The FDA's CDS guidance explains how it interprets these criteria, including time-critical alerts and automation bias. The FDA has revised its CDS and general wellness policies over time; check the current versions.

## Why it matters for AI

Many AI tools fail criterion 4: if a clinician cannot see why a model flagged a patient, the tool is more likely to be a device. Explainability is therefore a regulatory question as well as an ethical one.
""", [("FDA: Clinical Decision Support Software guidance","https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software")], keywords=["CDS","clinical decision support","Cures Act"]),

H("hipaa-and-ai", "HIPAA and AI", "United States",
"How HIPAA applies to AI vendors, training data and generative tools, plus the Section 1557 rule on discriminatory algorithms.",
"""
## HIPAA basics for AI

- **Covered entities** (providers, health plans, clearinghouses) and their **business associates** must protect protected health information (PHI).
- An AI vendor handling PHI for a covered entity is a business associate and needs a **business associate agreement (BAA)** that limits use, including any use to train models.
- **Minimum necessary:** use only the PHI needed for the purpose.
- **De-identification** by the Safe Harbor method (removing 18 identifiers) or Expert Determination takes data outside HIPAA, but re-identification risk is real for rich clinical data.
- The **Security Rule** requires risk analysis and safeguards, which cover AI systems that store or process electronic PHI.
- Staff pasting PHI into a public chatbot without a BAA is a likely **impermissible disclosure**.

## Section 1557: discriminatory algorithms

HHS's 2024 rule under Section 1557 of the Affordable Care Act requires covered health programs to make reasonable efforts to **identify** patient care decision support tools that use protected characteristics (race, colour, national origin, sex, age, disability) and to **mitigate** the risk of discrimination. The identification and mitigation duty took effect in May 2025.

## States

State laws add duties, such as California's disclosure rules for generative AI in patient communications and Illinois's ban on AI-delivered therapy without a licensed professional.
""", [("HHS: HIPAA for professionals","https://www.hhs.gov/hipaa/for-professionals/index.html"),("HHS OCR: Section 1557","https://www.hhs.gov/civil-rights/for-individuals/section-1557/index.html")], keywords=["HIPAA","BAA","Section 1557","PHI"]),

H("onc-dsi-transparency", "Certified health IT and decision support transparency (HTI-1)", "United States",
"The ONC rule that made EHR vendors disclose information about predictive algorithms to clinicians.",
"""
The Office of the National Coordinator for Health IT's **HTI-1 final rule** (December 2023) updated certification criteria for electronic health record software. Its **decision support interventions (DSI)** criterion requires certified developers to:

- let users see **source attributes** for predictive DSIs, such as intended use, development data, validation, fairness evaluation and ongoing maintenance;
- apply **risk management** practices to predictive DSIs they supply, and publish summaries.

The aim is that a clinician using a sepsis or readmission score inside the EHR can find out what it was trained on and how it performs. (The [Epic sepsis model study](/risks/epic-sepsis-model/) is a reminder why.)

HHS has since proposed deregulatory changes to health IT certification, so check the current rule text before relying on specific requirements. Regardless of the rule, asking vendors for these attributes is good practice in any [procurement](/healthcare/procurement-checklist/).
""", [("ASTP/ONC: HTI-1 final rule","https://www.healthit.gov/topic/laws-regulation-and-policy/health-data-technology-and-interoperability-certification-program")], keywords=["HTI-1","ONC","DSI","EHR"]),

H("eu-ai-act-and-mdr", "EU: the AI Act and the Medical Device Regulations", "Europe and international",
"How AI medical devices face both the MDR or IVDR and the AI Act's high-risk rules, from August 2028.",
"""
An AI system that is a medical device (or a safety component of one) under the **Medical Device Regulation (MDR)** or the **In Vitro Diagnostic Regulation (IVDR)**, and that needs a notified body's conformity assessment, is a **high-risk AI system** under Annex I of the AI Act. After the 2026 [AI Omnibus](/watch/eu-ai-omnibus-in-force/), those AI Act obligations apply from **2 August 2028**.

## How the two regimes fit

- **One conformity assessment.** The AI Act's requirements are assessed within the MDR/IVDR procedure by the notified body, if it is designated for both.
- **One set of technical documentation**, extended to cover AI Act items such as data governance, logging and human oversight.
- **Quality management** under ISO 13485 can be extended to cover AI Act requirements.
- **Post-market surveillance** under the MDR covers AI performance monitoring and serious incidents.

The Medical Device Coordination Group and the AI Board published joint FAQs in 2025 on the interplay, and the Omnibus added a mechanism to limit duplicated AI requirements where sector law already covers them.

## Not every health AI is a device

Administrative tools, scheduling and many documentation tools are not devices, but may still be high-risk under Annex III if used, for example, for emergency triage or access to public health benefits.
""", [("European Commission: medical devices sector","https://health.ec.europa.eu/medical-devices-sector_en"), ("EUR-Lex: AI Act","https://eur-lex.europa.eu/eli/reg/2024/1689/oj")], keywords=["MDR","IVDR","EU AI Act","notified body"]),

H("uk-mhra-ai", "United Kingdom: MHRA and AI as a medical device", "Europe and international",
"The UK's software and AI device program, the AI Airlock sandbox, and how UK rules relate to the EU's.",
"""
The **Medicines and Healthcare products Regulatory Agency (MHRA)** regulates software and AI as medical devices in Great Britain. Its **Software and AI as a Medical Device Change Programme** has been updating guidance on classification, cybersecurity, human factors and the AI lifecycle.

- **AI Airlock**, launched in 2024, is a regulatory sandbox where selected AI devices work with the MHRA and partners to tackle regulatory challenges (such as explainability and post-market change) in real-world settings.
- The MHRA co-authored the [GMLP](/healthcare/gmlp-principles/), [PCCP](/healthcare/health-canada-pccp/) and [transparency](/healthcare/transparency-principles/) principles with Health Canada and the FDA.
- Great Britain is not covered by the EU AI Act. (The UK government has published guidance on the Act's limited application in Northern Ireland under the Windsor Framework.)
- NHS organisations add their own requirements, such as clinical safety standards DCB0129 and DCB0160 and the Digital Technology Assessment Criteria (DTAC).
""", [("MHRA: Software and AI as a medical device","https://www.gov.uk/government/publications/software-and-ai-as-a-medical-device-change-programme"),("MHRA: AI Airlock","https://www.gov.uk/government/collections/ai-airlock-the-regulatory-sandbox-for-aiamd")], keywords=["MHRA","AI Airlock","UK","NHS"]),

H("who-guidance", "WHO guidance on AI for health", "Europe and international",
"The World Health Organization's six ethics principles and its 2024 guidance on large multimodal models.",
"""
## Ethics and governance of AI for health (2021)

WHO's first global report set six principles:

1. **Protect human autonomy**
2. **Promote human well-being, safety and the public interest**
3. **Ensure transparency, explainability and intelligibility**
4. **Foster responsibility and accountability**
5. **Ensure inclusiveness and equity**
6. **Promote AI that is responsive and sustainable**

## Large multimodal models (2024)

In January 2024 WHO issued guidance on the ethics and governance of **large multimodal models** (generative AI that accepts text, images and other inputs) in health. It sets out more than 40 recommendations for governments, developers and providers, including pre-release audits, impact assessments, liability rules and involving patients and clinicians in design.

## Regulatory considerations (2023)

WHO also published regulatory considerations on AI for health, covering documentation, risk management, data quality, privacy and collaboration between regulators, patients and industry.
""", [("WHO: Ethics and governance of AI for health","https://www.who.int/publications/i/item/9789240029200"),("WHO: Guidance on large multi-modal models","https://www.who.int/publications/i/item/9789240084759")], keywords=["WHO","ethics","LMM","global health"]),

H("imdrf-samd", "IMDRF: software as a medical device (SaMD) risk categories", "Europe and international",
"The international framework regulators use to judge how risky a piece of medical software is.",
"""
The **International Medical Device Regulators Forum (IMDRF)**, whose members include Health Canada, the FDA, the European Commission and others, published a widely used framework for **software as a medical device (SaMD)**.

Risk depends on two factors:

| State of the health situation ↓ / Significance of information → | Treat or diagnose | Drive clinical management | Inform clinical management |
|---|---|---|---|
| **Critical** | IV | III | II |
| **Serious** | III | II | I |
| **Non-serious** | II | I | I |

Category IV is the highest risk. The categories are not the same as national device classes, but regulators use similar logic. The IMDRF's AI/ML working group has also published key terms and definitions for ML-enabled medical devices and, in 2025, good machine learning practice principles.
""", [("IMDRF: SaMD documents","https://www.imdrf.org/working-groups/software-medical-device-samd"),("IMDRF: AI/ML working group","https://www.imdrf.org/working-groups/artificial-intelligencemachine-learning-enabled")], keywords=["IMDRF","SaMD","risk categorization"]),

H("clinical-validation", "Clinical validation checklist for health AI", "Practice guides",
"Questions to answer before a clinical AI tool is trusted with patients, grounded in GMLP.",
"""
Use this checklist whether or not the tool is a regulated device.

## Intended use

- Is the intended use written down precisely: population, setting, user, decision supported?
- Is it clear what the tool must **not** be used for?

## Data

- Do training and test data represent **your** patients (age, sex, gender, ethnicity, language, comorbidities, devices and sites)?
- Is the test set independent of training data, ideally from different sites and time periods?
- How were labels created, by whom, and how reliable are they?

## Performance

- Are metrics clinically meaningful (sensitivity, specificity, positive predictive value at your prevalence, calibration), not just AUC?
- Is performance reported **by sub-group**, with confidence intervals?
- Has it been validated **externally**, on data the developer did not touch?
- Has the **human-AI team** been tested, including automation bias and alert fatigue?

## Workflow and safety

- Has a **silent pilot** (running in the background without affecting care) compared predictions with outcomes locally?
- Who acts on the output, how fast, and what happens when the tool is unavailable?
- Is there a clear route to report problems?

## After go-live

- Is there a [monitoring plan](/healthcare/post-market-monitoring/) with thresholds that trigger review?

The [Epic sepsis model](/risks/epic-sepsis-model/) case shows what goes wrong when local validation is skipped.
""", [("Health Canada: GMLP guiding principles","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/good-machine-learning-practice-medical-device-development.html")], keywords=["clinical validation","checklist","external validation","silent pilot"]),

H("bias-and-health-equity", "Bias and health equity in clinical AI", "Practice guides",
"Where bias enters health AI, how to measure it, and what regulators now expect.",
"""
## Where bias comes from

- **Who is in the data.** Under-representation of groups, sites or devices.
- **What is measured.** Proxies that encode inequity: the landmark 2019 *Science* study by Obermeyer and colleagues found a widely used algorithm used **health costs** as a proxy for health needs, which understated the needs of Black patients because less had been spent on their care.
- **How labels are made.** Diagnoses that are themselves recorded unequally.
- **How tools are used.** Unequal access to the tool, or different responses to its output.

## Measuring it

Report performance and calibration by sub-group; compare error types (false negatives can matter more than false positives); test for performance gaps across intersecting groups; and look at **outcomes**, not just model metrics, after deployment.

## What regulators expect

- Health Canada asks for analysis that considers **sex, gender and other identity factors (SGBA+)** in clinical evidence.
- In the US, the **Section 1557** rule requires covered entities to identify and mitigate discrimination risk in patient care decision support tools. See [HIPAA and AI](/healthcare/hipaa-and-ai/).
- The EU AI Act requires high-risk data to be examined for possible biases.

Fairness is a design requirement, not an audit afterthought.
""", [("Obermeyer et al., Science (2019): Dissecting racial bias in an algorithm","https://www.science.org/doi/10.1126/science.aax2342"),("CIHR: Sex and gender in health research","https://cihr-irsc.gc.ca/e/50833.html")], keywords=["bias","health equity","SGBA+","fairness"]),

H("procurement-checklist", "Procurement checklist for hospital AI", "Practice guides",
"What to ask a vendor, and what to put in the contract, before buying an AI tool for clinical or administrative use.",
"""
## Ask the vendor

1. What exactly is the **intended use**, and is the product a licensed or cleared medical device (which class, which jurisdictions)?
2. What **data** was it trained and validated on? Provide performance by sub-group and from external sites.
3. Has it been validated in a setting like ours? Will you support a **local silent pilot**?
4. Where is our data **processed and stored**? Is any of it used to train your models or shared with sub-processors?
5. What **security** certifications and testing do you have (for example SOC 2, ISO/IEC 27001, penetration tests)? Do you follow the [OWASP LLM Top 10](/frameworks/owasp-llm-top-10/) for generative features?
6. How are **model updates** controlled and communicated? Is there a PCCP?
7. What **monitoring** and audit logs do we get?
8. How do we get data back, and how is it deleted, at **contract end**?
9. What **incidents** have occurred with this product, and how were they handled?

## Put in the contract

- Permitted purposes only; **no secondary use** or training on our data without explicit agreement.
- Data residency, security and breach notification timelines consistent with health privacy law.
- Right to receive performance reports and to **audit**.
- Advance notice of material model changes, and the right to suspend use.
- Indemnities that are lawful in your jurisdiction (Colorado now voids some, for example).
- Exit and deletion terms.

Use our [vendor AI questionnaire](/guides/vendor-ai-questionnaire/) for a ready-made version.
""", [("Canada Health Infoway","https://www.infoway-inforoute.ca/")], keywords=["procurement","vendor","contract","hospital"]),

H("post-market-monitoring", "Monitoring clinical AI after go-live", "Practice guides",
"How to detect drift, performance decay and harm once an AI tool is in routine use.",
"""
Models degrade. Patient mix changes, coding practices change, new devices arrive, and clinicians adapt their behaviour to the tool. Monitoring catches this before patients are harmed.

## What to monitor

- **Inputs:** data drift in key features, missing data rates, new sites or scanners.
- **Outputs:** score distributions, alert rates, override rates.
- **Performance:** accuracy and calibration against outcomes, overall and by sub-group, as labels become available.
- **Use:** who uses the tool, how often, and how clinicians respond.
- **Safety signals:** incident reports, complaints, near misses.

## How

- Set **thresholds** that trigger review, and name the person who reviews.
- Schedule periodic **revalidation**, and revalidate after any vendor update.
- Feed findings back to the vendor, and to the regulator where reporting is required (device problems in Canada go to Health Canada).
- Keep a **change log** linking model versions to performance.

Our [ongoing oversight](/services/ongoing-oversight/) service is built around this cycle.
""", [("Health Canada: report a medical device problem","https://www.canada.ca/en/health-canada/services/drugs-health-products/medeffect-canada/adverse-reaction-reporting.html")], keywords=["monitoring","drift","post-market","revalidation"]),

H("clinical-ai-incident-response", "Responding to a clinical AI incident", "Practice guides",
"A step-by-step response plan for when an AI tool contributes, or may have contributed, to patient harm.",
"""
1. **Make patients safe.** Assess anyone affected and provide care. Consider pausing or restricting the tool.
2. **Preserve evidence.** Inputs, outputs, model version, logs, configuration and user actions at the time.
3. **Notify internally** through the normal patient safety reporting route; involve clinical leadership, privacy, risk and IT.
4. **Disclose to the patient** in line with your disclosure-of-harm policy.
5. **Notify externally** as required: the vendor; the device regulator for reportable device incidents; the privacy commissioner and affected individuals for privacy breaches.
6. **Investigate.** Use your usual root-cause or systems analysis, and ask AI-specific questions: was the tool used within its intended use? Did data drift? Did a model update occur? Did the interface encourage over-reliance?
7. **Fix and verify.** Retrain, reconfigure, retrain staff or retire the tool, and confirm the fix works.
8. **Learn and share.** Update risk assessments, and share lessons, de-identified, with peers where appropriate.

See our general [AI incident response guide](/guides/ai-incident-response/).
""", [("Healthcare Excellence Canada: patient safety","https://www.healthcareexcellence.ca/en/")], keywords=["incident response","patient safety","clinical AI"]),

H("consent-and-transparency", "Telling patients about AI", "Practice guides",
"When patients should be told that AI is involved in their care, and how to do it well.",
"""
## When to tell

- **Always** when AI records or listens to an encounter (for example [AI scribes](/healthcare/ai-scribes/)).
- **Always** when patients interact directly with an AI system, such as a chatbot or symptom checker.
- When AI **materially influences** a decision about their care, coverage or access.
- When the law requires it, such as Quebec's rules on [fully automated decisions](/world/quebec/), or the EU AI Act's [transparency duties](/frameworks/eu-ai-act-transparency/).

## How to tell

- Plain language, at the point of care, not only in a privacy policy.
- Say what the tool does, that a clinician remains responsible, and how data is handled.
- Offer a meaningful choice where feasible, without penalising those who decline.
- Make it accessible: languages, reading levels and formats for people with disabilities.

## Consent

Consent requirements depend on the law and the use. Recording an encounter generally needs the patient's agreement; some regulators expect express consent. Training models on patient data is usually a separate purpose that needs its own lawful basis.
""", [("IPC Ontario","https://www.ipc.on.ca/")], keywords=["patient consent","transparency","disclosure"]),

H("mental-health-ai", "AI in mental health care", "Practice guides",
"Chatbots, therapy apps and risk prediction: the extra safeguards mental health AI needs.",
"""
Mental health is one of the most sensitive settings for AI. People may be vulnerable, conversations are deeply personal, and errors can be dangerous.

## Rules emerging

- **Illinois** bars AI from providing therapy or making therapeutic decisions unless a licensed professional is involved.
- **California** requires companion chatbots to disclose that users are talking to AI and to have protocols for responding to self-harm risk.
- Health privacy laws treat mental health information as highly sensitive.

## Safeguards we recommend

- Clear disclosure that the user is talking to AI, repeated during long conversations.
- **Crisis protocols:** detect risk language, provide crisis resources immediately, and escalate to a human where the service model allows.
- Do not present a general chatbot as a therapist or imply clinical credentials.
- Test for harmful responses, including sycophancy (agreeing with harmful beliefs) and responses to users in distress, before launch and after each update.
- Clinical governance: a qualified clinician accountable for content and escalation.
- Strong privacy: minimal retention, no use of conversations for advertising, no training without consent.

In Canada, Ontario's mental health hospital The Royal has been among the organisations working on AI governance frameworks for mental health care and research.
""", [("Mental Health Commission of Canada","https://mentalhealthcommission.ca/")], keywords=["mental health","chatbot","therapy","crisis"]),

H("generative-ai-in-clinics", "Generative AI in clinics: a practical policy", "Practice guides",
"A short, workable policy for clinicians and staff using chatbots and writing assistants.",
"""
## Allowed with care

- Drafting patient education material, letters and summaries **that a clinician reviews and edits**.
- Summarising published literature, with sources checked.
- Administrative drafting that contains no personal health information.

## Not allowed

- Entering **personal health information** into any tool that is not approved by the organisation, under an agreement that protects the data.
- Relying on AI output for diagnosis or treatment without independent clinical judgment.
- Presenting AI-written content as a clinician's own assessment.

## Always

- **Verify** facts, doses, references and citations. Generative models invent plausible-sounding details (see [hallucination](/glossary/hallucination/)).
- **Disclose** AI involvement where patients would reasonably expect to know.
- **Report** errors and near misses.

Adapt our general [generative AI acceptable use policy](/guides/genai-acceptable-use-policy/) for your setting.
""", [("Canadian Medical Protective Association: AI","https://www.cmpa-acpm.ca/en/")], keywords=["generative AI","clinic policy","acceptable use"]),
H("accessibility-ai-software-and-hardware", "Accessibility AI in healthcare: software and hardware", "Accessibility",
"AI is now inside hearing aids, screen readers, exoskeletons and brain implants. What each kind of tool does, which rules apply in Canada, the US and the EU, the dates to watch, and a checklist for building or buying it.",
"""
AI touches accessibility in health care in two ways, and both need governing:

1. **AI as assistive technology.** Software and devices that help a person see, hear, speak, move or manage information: an app that describes a room, earbuds that work as a hearing aid, an exoskeleton that helps someone stand, an implant that turns intent into a cursor.
2. **AI inside health services that must be accessible.** Patient portals, booking chatbots, AI scribes, symptom checkers and kiosks. If a blind patient cannot use the chatbot that now books every appointment, the AI has created a barrier.

Disabled people are the first users of the first kind and often the first excluded by the second. This page covers both.

## Part 1: what assistive AI does today

### Software

| Need | What AI does | Examples in use | Usually a medical device? |
|---|---|---|---|
| **Vision** | Describes scenes, reads printed text and labels, identifies objects and colours | Microsoft Seeing AI (free); Be My AI inside the Be My Eyes app, built on a GPT-4 vision model | No, when it is general assistance. Yes, if it claims to diagnose or treat. |
| **Hearing** | Live captions, speech-to-text, sound amplification tuned to a hearing test | Live captioning in phones and meeting tools; Apple's Hearing Aid Feature for compatible AirPods Pro | Captions: no. Hearing aid software: **yes** (FDA authorised it as an OTC hearing aid in September 2024). |
| **Speech and communication** | Recognises atypical speech, predicts words, generates a personal synthetic voice for people losing speech | AAC apps with word prediction, voice banking | Often no; some AAC devices are funded as communication aids. |
| **Cognition and memory** | Reminders, plain-language rewriting, step-by-step prompts, medication schedules | Plain-language tools, prompting apps | Usually no, unless it manages a condition or doses. |
| **Mobility control** | Eye-gaze and head-tracking control, voice control of devices and environments | Eye trackers, switch and voice control | Depends on intended use and claims. |

**The test that decides the rules is the claim, not the technology.** The same image-description model is a consumer app when it reads a menu and a medical device when it claims to detect diabetic retinopathy. See [is my software a device?](/healthcare/health-canada-mlmd/) and the FDA's [clinical decision support](/healthcare/fda-cds-software/) page.

### Hardware

| Device | Where AI sits | Regulatory status (as of 3 December 2026) |
|---|---|---|
| **Hearing aids and hearing-capable earbuds** | Noise reduction, speech enhancement, fitting from an in-app hearing test | US: the FDA authorised the first over-the-counter hearing aid **software** in September 2024 through the De Novo pathway, after a study of 118 adults with mild to moderate hearing loss. Canada: see the Ontario section below. |
| **Powered exoskeletons** | Sensors and controllers that time joint movement to the user's posture and intent | US: a powered lower-extremity exoskeleton is a **Class II prescription device** (21 CFR 890.3480). Special controls require software verification and hazard analysis, clinical testing, and a **training program** for clinician, user and companion. |
| **Powered and "smart" wheelchairs** | Obstacle detection, assisted navigation, alternative controls | US: powered wheelchairs are regulated under 21 CFR 890.3860. Added autonomy or navigation features may change the evidence a regulator expects. |
| **Brain-computer interfaces (BCIs)** | Decoders that translate neural signals into cursor, text or device commands | **Still investigational.** In November 2026 Neuralink said the FDA approved its LINK pivotal study for people with ALS. Approval to run a trial is not approval to sell. Synchron's endovascular Stentrode has FDA breakthrough-device designation (2020) and is in clinical trials. |
| **Prosthetics and orthotics** | Pattern recognition of muscle signals to choose grips or gait modes | Regulated as devices; check the specific classification. |

## Part 2: the rules that apply

### Canada

- **Medical devices.** If assistive software or hardware is a medical device, Health Canada's licensing rules and its [machine-learning guidance](/healthcare/health-canada-mlmd/) apply, including [predetermined change control plans](/healthcare/health-canada-pccp/) for model updates.
- **CAN-ASC-6.2:2025, *Accessible and Equitable Artificial Intelligence Systems*.** Accessibility Standards Canada published it in December 2025 as a National Standard of Canada and described it as the world's first standard on accessible AI. It was written by a committee made up mostly of people with disabilities. It covers:
  - accessible AI tools and outputs, with reference to the CAN-ASC-EN 301 549:2024 accessibility standard;
  - disabled people's participation across the AI lifecycle;
  - notice that AI is being used, with accessible ways to respond;
  - checking data for bias and misrepresentation;
  - buying and customising AI systems.
- **Is CAN-ASC-6.2 mandatory?** It is voluntary unless a regulation adopts it. It is written for federally regulated organisations, and it is the clearest Canadian benchmark for anyone buying or building health AI.
- **Accessible Canada Act** for federally regulated organisations, and provincial laws such as Ontario's **AODA** for customer service, information and communications.
- **Ontario: over-the-counter hearing aids.** Ontario requires a prescription from a regulated health professional for every hearing aid, so earbuds with built-in hearing-aid functions cannot switch those features on in the province. After a consultation that opened on 28 April 2026, Ontario said on 20 October 2026 that it will make legislative and regulatory changes to allow Health Canada-approved over-the-counter hearing aids. As of 3 December 2026 no start date has been set. British Columbia already lets adults with mild to moderate hearing loss buy them without a prescription.
- **Ontario Assistive Devices Program (ADP).** Helps Ontario residents with long-term physical disabilities pay for devices bought from registered vendors. For prescribed hearing aids it covers up to 75% of the cost, to a maximum of $500 per aid. Over-the-counter aids are not covered.

### United States

- **FDA device rules.** These apply to assistive devices that make medical claims. See [AI-enabled devices](/healthcare/fda-ai-enabled-devices/) and [PCCPs](/healthcare/fda-pccp/). The FDA's own [list](/blog/fda-ai-medical-devices/) shows how few authorised AI devices are assistive rather than diagnostic.
- **Section 504 of the Rehabilitation Act (HHS rule, 2024).** Health providers, plans and other recipients of HHS funding must make websites, mobile apps and kiosks meet **WCAG 2.1 Level AA**. An interim final rule in May 2026 moved the date for recipients with 15 or more employees from 11 May 2026 to **11 May 2027**. Smaller recipients have a later date. The underlying duty not to discriminate did not move.
- **ADA Title II.** Public hospitals and state and local health departments must also meet WCAG 2.1 AA. In April 2026 the Department of Justice moved the deadline to **26 April 2027** for entities serving 50,000 people or more, and to **26 April 2028** for smaller ones.
- **What this means for AI.** A chatbot, an AI-driven booking flow or a portal summary counts as web or app content like any other. If it is not accessible, the provider is exposed.

### European Union

- **European Accessibility Act.** It has applied since **28 June 2025** to listed consumer products and services, such as computers, smartphones, e-readers, self-service terminals, e-commerce and consumer banking. Check whether your product or service is on the list. A health app sold through an online shop can bring the shop into scope even when the app itself is not a listed product.
- **Medical Device Regulation plus the AI Act.** AI that is a safety component of a regulated medical device becomes **high-risk** under the AI Act. The obligations for such systems apply from **2 August 2028**, as amended by the 2026 AI Omnibus. See the [EU AI Act and MDR](/healthcare/eu-ai-act-and-mdr/) and our [deadline explorer](/interactive/eu-ai-act-deadline-explorer/).

## Key dates

| Date | What happens |
|---|---|
| 28 June 2025 | European Accessibility Act applies |
| December 2025 | CAN-ASC-6.2 published in Canada |
| 26 April 2027 | ADA Title II web and app deadline (US entities serving 50,000 or more) |
| 11 May 2027 | Section 504 web and app deadline (HHS recipients with 15 or more employees) |
| 2 August 2028 | EU AI Act high-risk obligations for AI in regulated products, including many medical devices |
| Not yet set | Ontario start date for over-the-counter hearing aids |

## Checklist: building or buying assistive or patient-facing AI

**Design and evidence**

- Involve disabled people from the start, and pay them. CAN-ASC-6.2 expects participation, not only consultation.
- Write down the intended use and claims. Then confirm whether the product is a medical device in each market.
- Check the training and test data. Disabled people, atypical speech, assistive-device users and older adults are often under-represented. Report performance for those groups separately. See [bias and health equity](/healthcare/bias-and-health-equity/).
- Measure what matters to users, such as task completion and independence, not only model accuracy. Test the human and the device together.

**Accessibility of the AI itself**

- Meet **WCAG 2.2 AA**, which goes beyond the WCAG 2.1 AA legal floor. Test with screen readers, voice control, switch access, magnification and captions.
- Make AI outputs accessible: summaries in plain language, alternatives to images and charts, and no timeouts that trap people.
- Always offer a **human alternative** that is just as good, such as phone, in-person or text support.
- Make it easy and accessible to tell people AI is in use and to report a problem.

**Hardware safety**

- Define failure modes and safe states. What happens when the battery, sensor, connection or model fails mid-task?
- Provide a manual override and test it. Provide training for users, clinicians and companions.
- Plan updates. A model change in a device that moves a body needs change control, not a silent push.

**Privacy and contracts**

- Treat disability, health, voice, video and neural data as sensitive. Collect as little as possible and keep it in a known place. See [PHIPA](/healthcare/phipa-and-ai/) and [HIPAA](/healthcare/hipaa-and-ai/).
- Put accessibility in the contract: the standard to meet, test evidence, fixes on a deadline, and the right to audit. Use our [procurement checklist](/healthcare/procurement-checklist/).

## How we can help

We test patient-facing AI and assistive software against WCAG, EN 301 549 and CAN-ASC-6.2, with assistive-technology users. See [accessibility assurance](/services/accessibility-assurance/).
""", [
("Accessibility Standards Canada: CAN-ASC-6.2:2025 Accessible and Equitable AI Systems","https://accessible.canada.ca/creating-accessibility-standards/asc-62-accessible-equitable-artificial-intelligence-systems"),
("Accessibility Standards Canada: news release, 3 December 2025","https://www.canada.ca/en/accessibility-standards-canada/news/2025/12/canada-releases-worlds-first-standard-on-accessible-and-equitable-ai.html"),
("Federal Register: HHS Section 504 web and app compliance date extension, 11 May 2026","https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web"),
("ADA.gov: Title II web and mobile app rule, with the April 2026 extension","https://www.ada.gov/title-ii-web-rule/"),
("FDA: first over-the-counter hearing aid software authorised","https://www.fda.gov/news-events/press-announcements/fda-authorizes-first-over-counter-hearing-aid-software"),
("eCFR / Cornell LII: 21 CFR 890.3480 powered lower extremity exoskeleton","https://www.law.cornell.edu/cfr/text/21/890.3480"),
("Council of the EU: European Accessibility Act","https://www.consilium.europa.eu/en/policies/accessibility-goods-services/"),
("Ontario: Assistive Devices Program","https://www.ontario.ca/page/assistive-devices-program"),
("Ontario Ministry of Health: enabling access to over-the-counter hearing aids, 20 October 2026 (via thehealthline.ca)","https://torontocentralhealthline.ca/displayArticle.aspx?id=40228"),
("BC Government: over-the-counter hearing aids","https://news.gov.bc.ca/releases/2026HLTH0059-000716"),
("MobiHealthNews: Neuralink receives FDA approval for pivotal BCI trial","https://www.mobihealthnews.com/news/neuralink-receives-fda-approval-launch-pivotal-brain-implant-trial-als"),
("Microsoft: Seeing AI","https://www.microsoft.com/garage/wall-of-fame/seeing-ai"),
("Be My Eyes: Be My AI","https://www.bemyeyes.com/blog/introducing-microsofts-ai-powered-disability-answer-desk-on-be-my-eyes"),
], hero=('/assets/accessibility-demo.jpg','Illustration: a person using assistive technology at a laptop'),
keywords=["accessibility","assistive technology","hearing aids","exoskeleton","brain-computer interface","CAN-ASC-6.2","WCAG","Section 504","AODA","disability"]),
]
