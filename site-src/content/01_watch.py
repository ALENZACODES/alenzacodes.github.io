SECTION = {
    "key": "watch", "title": "AI Watch",
    "summary": "Briefings on the AI laws, rules and guidance that changed in the past year, each linked to official sources.",
    "intro": """
AI Watch is our running record of change. Each briefing explains **what happened, who it affects, and what to do next**, in plain language, with a link to the official text. We favour primary sources (legislatures, regulators, official journals) and name the date we last checked.

Looking for the dates still ahead? See the [compliance calendar](/watch/calendar/).
""",
}

PAGES = [
dict(slug="calendar", title="AI compliance calendar: key dates ahead", short="Compliance calendar", tag="Calendar",
summary="The AI law and guidance deadlines that are fixed today, from January 2027 to 2030.",
keywords=["deadlines","dates","timeline","2027","2028"],
body="""
These dates are written into law or official guidance as of our last review. Dates can move, as the EU's AI Omnibus showed in 2026, so check the linked page before you plan around one.

| Date | Jurisdiction | What applies |
|---|---|---|
| 1 Jan 2027 | Colorado, USA | SB 26-189 (automated decision-making technology) takes effect, replacing the 2024 Colorado AI Act. [Details](/world/colorado/) |
| 1 Jan 2027 | New York, USA | The RAISE Act's frontier-model transparency duties take effect. [Details](/watch/new-york-raise-act-final/) |
| 1 Jan 2027 | California, USA | Automated decision-making technology (ADMT) requirements under the CCPA regulations begin to apply. [Details](/world/california/) |
| From Jan 2027 | South Korea | The at-least-one-year enforcement grace period under the AI Basic Act may end. [Details](/world/south-korea/) |
| 2 Aug 2027 | European Union | General-purpose AI models placed on the market before 2 August 2025 must comply with the AI Act. [Details](/frameworks/eu-ai-act-gpai/) |
| 2 Dec 2027 | European Union | High-risk obligations apply to stand-alone (Annex III) AI systems such as hiring, credit and education tools. [Details](/frameworks/eu-ai-act-high-risk/) |
| 2 Aug 2028 | European Union | High-risk obligations apply to AI in regulated products (Annex I), including many medical devices. [Details](/healthcare/eu-ai-act-and-mdr/) |
| 2 Aug 2030 | European Union | High-risk AI systems used by public authorities must be in compliance. [Details](/frameworks/eu-ai-act-timeline/) |

**Add these dates to your own calendar:** [download the calendar file (.ics)](/assets/alenza-ai-deadlines.ics). It works with Outlook, Google Calendar and Apple Calendar; each event links back to its page here.

## How to use this calendar

- **Work backwards.** A high-risk system needs documentation, testing and a quality system months before its date, not on it.
- **Track the system, not only the law.** A date only matters if one of your systems is in scope. Start from your [AI inventory](/guides/build-an-ai-inventory/).
- **Watch for change.** Subscribe to the official source for each jurisdiction you operate in.
""",
sources=[("EU AI Act: regulatory framework page (European Commission)","https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
         ("Colorado SB 26-189 (Colorado General Assembly)","https://leg.colorado.gov/bills/sb26-189")]),

dict(slug="eu-ai-omnibus-in-force", where="European Union", status="In force (law), 27 July 2026", affects="Providers and deployers of AI in the EU market", checked="3 December 2026", title="EU AI Omnibus is in force: high-risk deadlines move to 2027 and 2028", short="EU AI Omnibus in force", tag="European Union",
summary="Regulation (EU) 2026/1744 amended the AI Act in July 2026, delaying high-risk obligations and adding two new prohibitions.",
keywords=["omnibus","EU AI Act","2026/1744","delay","high-risk"],
related=["/frameworks/eu-ai-act-timeline/","/frameworks/eu-ai-act-high-risk/","/frameworks/eu-ai-act-prohibited/"],
body="""
## What happened

The European Commission proposed a "Digital Omnibus on AI" on 19 November 2025 to simplify how the AI Act is implemented. Parliament and Council reached a provisional deal on 7 May 2026. The final text, **Regulation (EU) 2026/1744**, was signed on 8 July 2026, published in the Official Journal on 24 July 2026, and entered into force on **27 July 2026**.

## The changes that matter most

- **New dates for high-risk AI.** Obligations for stand-alone high-risk systems listed in Annex III (for example employment, education, credit) now apply from **2 December 2027**. High-risk AI embedded in products covered by Annex I sector law (for example medical devices and machinery) applies from **2 August 2028**. The original date had been 2 August 2026.
- **Fixed dates, not a trigger.** The Commission had proposed tying the delay to the availability of standards. Legislators chose fixed dates instead, for predictability.
- **Two new prohibited practices.** AI systems that generate non-consensual intimate imagery of identifiable people, and child sexual abuse material, are now banned under Article 5.
- **Bias detection.** A new legal basis lets providers and deployers process special-category personal data where strictly necessary to detect and correct bias, with safeguards such as pseudonymisation and deletion.
- **Narrower "safety component" test.** AI that only assists users or optimises performance does not automatically become high-risk.
- **Small mid-caps.** Some simplifications for SMEs now extend to a new "small mid-cap" category.
- **Registration stays.** The proposal to drop EU database registration for certain systems was reversed; providers still register.

## What to do

1. Re-plan your roadmap against the new dates, but do not pause. The obligations are unchanged in substance.
2. Check whether any system you treated as high-risk now falls outside the narrower safety-component definition.
3. If you process sensitive data for fairness testing, document the necessity and safeguards.

> This briefing summarises published analysis of the final text. Confirm details against the Official Journal before relying on them.
""",
sources=[("Regulation (EU) 2024/1689, the AI Act (EUR-Lex)","https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
         ("White & Case: EU AI Omnibus enters into force","https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act"),
         ("Orrick: Digital Omnibus finalizes 8 compliance changes","https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes")]),

dict(slug="eu-transparency-code", where="European Union", status="Final voluntary code (guidance), 10 June 2026", affects="Generative AI providers; deployers publishing synthetic content", checked="3 December 2026", title="EU publishes final Code of Practice on marking and labelling AI-generated content", short="EU transparency code", tag="European Union",
summary="A voluntary code, published 10 June 2026, shows providers and deployers how to meet Article 50 transparency duties.",
keywords=["article 50","deepfake","watermark","labelling","code of practice"],
related=["/frameworks/eu-ai-act-transparency/","/glossary/watermarking/","/frameworks/c2pa-content-credentials/"],
body="""
## What happened

On 10 June 2026 the European Commission published the final **Code of Practice on Transparency of AI-Generated Content**. It was drafted by independent experts through a process facilitated by the EU AI Office, after drafts in December 2025 and March 2026. The AI Act's Article 50 transparency obligations became applicable on 2 August 2026.

## How the code is organised

- **Section 1, providers.** Rules for machine-readable marking of AI-generated or manipulated content, and for making that content detectable.
- **Section 2, deployers.** Rules for labelling deepfakes, and AI-generated text published to inform the public on matters of public interest.

Published commentary notes that the final code expects **more than one layer of marking** (for example signed metadata plus a watermark), because no single technique meets all of the law's tests of effectiveness, interoperability, robustness and reliability. The EU also created a set of icons deployers may use as labels.

## Who should care

- Anyone offering a generative AI system in the EU that outputs images, audio, video or text.
- Media, marketing and public bodies that publish synthetic content.

## What to do

1. Decide whether to sign. Signing is voluntary, but it gives a recognised way to show compliance.
2. Inventory where your products generate content, and test whether marks survive common edits.
3. Write a labelling rule for deepfakes and public-interest text, and train the people who publish.
""",
sources=[("European Commission: Code of Practice on AI-generated content","https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content"),
         ("European Commission FAQ: signing the code","https://digital-strategy.ec.europa.eu/en/faqs/signing-code-practice-transparency-ai-generated-content")]),

dict(slug="fda-genai-discussion-paper", where="United States", status="Discussion paper (not guidance); comments closed 19 Oct 2026", affects="Makers of generative-AI medical devices", checked="3 December 2026", title="FDA floats a regulatory approach for generative-AI medical devices", short="FDA GenAI devices paper", tag="Healthcare · USA",
summary="An August 2026 CDRH discussion paper asks how to evaluate devices built on generative AI; comments closed 19 October 2026.",
keywords=["FDA","generative AI","medical device","CDRH","LLM"],
related=["/healthcare/fda-ai-enabled-devices/","/healthcare/fda-pccp/","/healthcare/clinical-validation/"],
body="""
## What happened

In mid-August 2026 the FDA's Center for Devices and Radiological Health (CDRH) released a **discussion paper on generative-AI-enabled medical devices** and invited feedback until 19 October 2026. It is not guidance and creates no obligations, but it shows how the agency is thinking.

## Why generative AI is different

Generative models accept open-ended inputs, can perform many tasks, and can produce plausible but wrong outputs. That strains a review model built around a fixed intended use and a fixed test set. Commentators note the paper borrows ideas from FDA's clinical decision support thinking, including how independently a tool acts and how severe a wrong answer could be, and explores evaluating such devices more like a demonstration of competency.

## Context

- FDA does not regulate AI as such. It regulates devices, including AI-enabled ones, through 510(k), De Novo and PMA pathways.
- In March 2026 FDA granted breakthrough designation to a patient-facing clinical generative-AI application, according to the Congressional Research Service.
- Predetermined change control plans ([PCCPs](/healthcare/fda-pccp/)) remain the main tool for planned model updates.

## What to do

If you build health products on large language models, document intended use tightly, define who is in the loop, build an evaluation set that reflects real clinical inputs, and plan post-market monitoring from day one.
""",
sources=[("FDA: Artificial Intelligence-Enabled Medical Devices","https://www.fda.gov/medical-devices/digital-health-center-excellence/artificial-intelligence-enabled-medical-devices"),
         ("Congressional Research Service: FDA Regulation of AI-Enabled Devices (IF13245)","https://www.congress.gov/crs-product/IF13245"),
         ("Cooley: FDA floats competency-based path for GenAI devices","https://www.cooley.com/news/insight/2026/2026-09-28-regulating-ai-like-a-doctor-fda-floats-competency-based-path-for-generative-ai-enabled-devices")]),

dict(slug="canada-ai-for-all", where="Canada (federal)", status="National strategy (policy), 4 June 2026", affects="All organisations building or using AI in Canada", checked="3 December 2026", title="Canada launches \"AI for All\" national strategy, without an AI-specific law", short="Canada: AI for All", tag="Canada",
summary="The June 2026 strategy relies on privacy reform, online-harms law and targeted measures rather than comprehensive AI legislation.",
keywords=["Canada","AI strategy","Evan Solomon","AIDA","privacy"],
related=["/world/canada/","/frameworks/canada-directive-adm/","/frameworks/canada-voluntary-code/"],
body="""
## What happened

On 4 June 2026 Prime Minister Mark Carney launched **AI for All**, Canada's refreshed national AI strategy, in Toronto with Evan Solomon, Canada's first Minister of Artificial Intelligence and Digital Innovation. The strategy follows a fast-tracked national consultation in fall 2025 and the lapse of the Artificial Intelligence and Data Act (AIDA, part of Bill C-27) in January 2025.

## What it says

- **No comprehensive AI law for now.** The government has said it will not "over-index" on regulation. Trust is to come from modernised private-sector privacy law and renewed online-harms legislation.
- **Targeted measures.** Legal tools against deepfakes, safer chatbot interactions (including for children) and consumer protection against surveillance pricing are planned.
- **Certification.** A proposed *Canada Trusted AI Certification* program would help people identify trustworthy AI products.
- **Jobs and adoption.** The strategy targets up to 90,000 AI-related jobs for young Canadians, alongside adoption and investment measures.

## Our read

For organisations in Canada, the practical rulebook remains the patchwork that already exists: federal and provincial privacy law, human rights law, sector regulators (Health Canada, OSFI, provincial securities and law societies), and, for the public sector, the [Directive on Automated Decision-Making](/frameworks/canada-directive-adm/). A trusted-AI certification, if it arrives, will reward organisations that already document their systems well.
""",
sources=[("Prime Minister of Canada: AI for All announcement","https://www.pm.gc.ca/en/news/news-releases/2026/06/04/prime-minister-carney-launches-ai-all-canadas-new-national-artificial"),
         ("McCarthy Tétrault: what the strategy means for businesses","https://www.mccarthy.ca/en/insights/blogs/techlex/canada-s-national-ai-strategy-what-it-means-for-businesses")]),

dict(slug="colorado-replaces-ai-act", where="Colorado, USA", status="Enacted law, effective 1 Jan 2027", affects="Developers and deployers of ADMT in consequential decisions", checked="3 December 2026", title="Colorado repeals its AI Act and replaces it with a narrower ADMT law", short="Colorado SB 26-189", tag="United States",
summary="SB 26-189, signed 14 May 2026 and effective 1 January 2027, swaps impact assessments for disclosure and consumer rights.",
keywords=["Colorado","ADMT","SB 24-205","SB 26-189","algorithmic discrimination"],
related=["/world/colorado/","/world/united-states/","/glossary/automated-decision-making/"],
body="""
## What happened

Colorado's 2024 AI Act (SB 24-205) was the first comprehensive US state AI law. Its start date slipped from February 2026 to 30 June 2026, and in April 2026 a federal magistrate judge stayed its enforcement. On **14 May 2026** Governor Jared Polis signed **SB 26-189**, which repeals and re-enacts the law with a narrower focus. It takes effect **1 January 2027**.

## What changed

- **From "high-risk AI" to "ADMT".** The law now covers automated decision-making technology that *materially influences* a consequential decision (for example in employment, housing, credit, insurance, education or health care).
- **Lighter process duties.** Mandatory risk-management programs and annual impact assessments are gone.
- **Transparency and rights stay.** Expect advance notice, post-decision explanation and consumer rights when ADMT is used.
- **Liability rules.** Developers and deployers can be liable under state anti-discrimination law for decisions materially influenced by covered ADMT, and contract terms indemnifying a party for its own discriminatory acts are void.
- **Enforcement.** The Attorney General only, as an unfair trade practice, with notice and a chance to cure for violations that are neither knowing nor repeated.

## What to do

Map which decisions your tools influence, prepare notices and explanation workflows, and review vendor contracts for indemnity clauses before 1 January 2027.
""",
sources=[("Colorado General Assembly: SB 26-189","https://leg.colorado.gov/bills/sb26-189"),
         ("Mayer Brown: Colorado enacts new ADMT law","https://www.mayerbrown.com/insights/publications/2026/05/colorado-enacts-new-admt-law-replacing-colorado-ai-act")]),

dict(slug="new-york-raise-act-final", where="New York, USA", status="Enacted law, effective 1 Jan 2027", affects="Frontier model developers (>10^26 operations)", checked="3 December 2026", title="New York finalises the RAISE Act for frontier AI models", short="New York RAISE Act", tag="United States",
summary="Signed December 2025 and amended March 2026, the law requires large frontier developers to publish safety frameworks from 2027.",
keywords=["RAISE Act","New York","frontier model","Hochul","DFS"],
related=["/world/new-york/","/world/california/","/glossary/frontier-model/"],
body="""
## What happened

Governor Kathy Hochul signed the **Responsible AI Safety and Education (RAISE) Act** on 19 December 2025, on condition that lawmakers adopt changes in 2026. The chapter amendment was signed on **27 March 2026**. The law takes effect **1 January 2027**.

## What it requires

- **Scope.** "Frontier models" trained with more than 10^26 operations that are developed, deployed or operating in New York. Thresholds now mirror California's Transparency in Frontier AI Act.
- **Large frontier developers** must write, publish and follow a framework for assessing and managing catastrophic risk, and review it annually.
- **Transparency reports** are due before or when a new or substantially modified frontier model is deployed: release date, languages, modalities, intended uses and restrictions.
- **Incident reporting** for critical safety incidents.
- **Oversight.** A new office within the New York Department of Financial Services, funded in part by fees on large developers.

## Who it affects

Directly, only a handful of the largest model developers. Indirectly, every organisation buying from them gains published safety documentation to cite in its own [vendor reviews](/guides/vendor-ai-questionnaire/).
""",
sources=[("Governor of New York: RAISE Act signing","https://www.governor.ny.gov/news/governor-hochul-signs-nation-leading-legislation-require-ai-frameworks-ai-frontier-models"),
         ("Wiley: New York finalizes RAISE Act","https://www.wiley.law/alert-New-York-Finalizes-RAISE-Act-for-Frontier-AI-Models-Law-Takes-Effect-January-1-2027")]),

dict(slug="us-executive-order-14365", where="United States (federal)", status="Executive order in effect, 11 Dec 2025", affects="States with AI laws; companies subject to them", checked="3 December 2026", title="US executive order targets state AI laws", short="US EO 14365", tag="United States",
summary="EO 14365 of 11 December 2025 created a federal task force to challenge state AI laws and called for a preemptive national framework.",
keywords=["executive order","preemption","state AI laws","AI Litigation Task Force"],
related=["/world/united-states/","/world/colorado/","/world/california/"],
body="""
## What happened

On 11 December 2025 President Trump signed **Executive Order 14365, "Ensuring a National Policy Framework for Artificial Intelligence."** It followed failed attempts in Congress to add a moratorium on state AI laws to the 2025 budget bill (the Senate removed it 99–1) and to the annual defense bill.

## What it does

- **AI Litigation Task Force.** The Attorney General must set up a task force whose sole job is to challenge state AI laws, for example as unconstitutional burdens on interstate commerce or as preempted by federal rules.
- **Evaluation of state laws.** The Secretary of Commerce must publish an evaluation identifying "onerous" state AI laws.
- **Funding conditions.** States with laws identified as burdensome may lose eligibility for certain non-deployment broadband (BEAD) funds.
- **National framework.** White House advisers are directed to work with Congress on legislation that would preempt conflicting state laws, while protecting children, preventing censorship, respecting copyright and safeguarding communities.

## What it does not do

An executive order cannot by itself repeal state law. Until a court invalidates a state law or Congress preempts it, state AI laws remain enforceable, and organisations should keep complying.
""",
sources=[("Federal Register: Executive Order 14365","https://www.federalregister.gov/documents/2025/12/16/2025-23092/ensuring-a-national-policy-framework-for-artificial-intelligence"),
         ("Ropes & Gray: limits of the federal push to override state AI regulation","https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation")]),

dict(slug="health-canada-2026-guidance", where="Canada (federal)", status="Guidance (administrative), Mar to Apr 2026", affects="Class II to IV medical device manufacturers", checked="3 December 2026", title="Health Canada tightens lifecycle oversight of medical devices, including ML devices", short="Health Canada 2026 guidance", tag="Healthcare · Canada",
summary="New and revised guidance in March and April 2026 covers significant change, terms and conditions, clinical evidence and post-market analysis.",
keywords=["Health Canada","MLMD","significant change","terms and conditions","medical device"],
related=["/healthcare/health-canada-mlmd/","/healthcare/health-canada-pccp/","/healthcare/post-market-monitoring/"],
body="""
## What happened

In March and April 2026 Health Canada published five new or revised guidance documents for Class II to IV medical devices. They follow regulatory amendments effective **1 January 2026** that let the Minister impose or amend **terms and conditions** on a device licence at any point in the lifecycle.

## Highlights for AI and ML devices

- **Significant change.** Updated guidance (31 March 2026) on how to interpret "significant change", which decides when a modified device needs a licence amendment. For machine-learning-enabled devices, a [predetermined change control plan](/healthcare/health-canada-pccp/) is the mechanism for authorising planned model changes in advance.
- **Clinical evidence.** Greater emphasis on lifecycle evidence, real-world data and real-world evidence, and on sex- and gender-based analysis plus (SGBA+).
- **Post-market.** Manufacturers continue periodic summary reports, and Health Canada may request issue-related analyses when a device may no longer meet safety and effectiveness requirements.

Guidance documents are administrative tools and do not have the force of law; the binding requirements stay in the Food and Drugs Act and Medical Devices Regulations.

## What to do

If you hold or plan a licence for an ML-enabled device, revisit your change-management procedure, your PCCP, and how you would produce an issue-related analysis on request.
""",
sources=[("Health Canada: Pre-market guidance for machine learning-enabled medical devices","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/pre-market-guidance-machine-learning-enabled-medical-devices.html"),
         ("Health Canada: Medical devices (guidance listing)","https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices.html")]),

dict(slug="ai-scribe-guidance-ontario-bc", where="Ontario and British Columbia", status="Regulator guidance, 28 Jan 2026", affects="Health information custodians and AI scribe vendors", checked="3 December 2026", title="Ontario and B.C. privacy regulators issue AI scribe guidance", short="AI scribe guidance", tag="Healthcare · Canada",
summary="On Data Privacy Day 2026, Ontario's IPC and B.C.'s OIPC published guidance on using AI scribes with patient information.",
keywords=["AI scribe","PHIPA","IPC","clinical documentation","privacy"],
related=["/healthcare/ai-scribes/","/healthcare/phipa-and-ai/","/healthcare/consent-and-transparency/"],
body="""
## What happened

On **28 January 2026** the Information and Privacy Commissioner of Ontario released *AI Scribes: Key Considerations for the Health Sector*, and the Office of the Information and Privacy Commissioner for British Columbia released its own guidance with a self-assessment checklist. Alberta and Newfoundland and Labrador regulators have also spoken to the topic.

## The common message

- **The custodian stays accountable.** A vendor may supply the scribe, but the clinic or hospital remains responsible under health privacy law.
- **Assess before adopting.** Privacy impact assessments, threat risk assessments and vendor due diligence come first.
- **Be open with patients.** B.C.'s guidance cautions against relying on implicit consent for recording.
- **Check the note.** Clinicians must review AI-generated notes for accuracy, omissions and bias before they enter the record.
- **Limit retention.** Recordings and transcripts should be deleted once no longer needed.

A 2024 Ontario incident, in which a former physician's AI scribe joined and recorded a virtual hospital rounds meeting, illustrates why controls on who can invite these tools matter.

Read our full guide: [AI scribes in Canadian health care](/healthcare/ai-scribes/).
""",
sources=[("Information and Privacy Commissioner of Ontario","https://www.ipc.on.ca/"),
         ("OIPC British Columbia: AI scribe guidance news release","https://www.oipc.bc.ca/documents/news-releases/3083")]),

dict(slug="korea-ai-basic-act", where="South Korea", status="In force (law), 22 Jan 2026; fines deferred at least one year", affects="AI providers serving Korean users, including foreign firms", checked="3 December 2026", title="South Korea's AI Basic Act takes effect with a grace period", short="Korea AI Basic Act", tag="Asia-Pacific",
summary="Korea's comprehensive AI law and its enforcement decree took effect 22 January 2026, with fines deferred for at least a year.",
keywords=["Korea","AI Basic Act","high-impact AI","MSIT"],
related=["/world/south-korea/","/frameworks/eu-ai-act-overview/","/glossary/high-impact-ai/"],
body="""
## What happened

The *Framework Act on the Development of Artificial Intelligence and Establishment of Trust*, Korea's **AI Basic Act**, and its Enforcement Decree took effect on **22 January 2026**. It is the second comprehensive national AI law after the EU AI Act.

## Key features

- **Transparency.** Advance notice to users that a product uses generative or high-impact AI, and labelling of generated outputs.
- **High-impact AI.** Risk management and user-protection duties for AI used in sensitive areas.
- **Compute threshold.** Systems trained with cumulative compute of at least 10^26 operations face added safety duties.
- **Domestic representative.** Foreign operators above set revenue or user thresholds must appoint a local representative.
- **Grace period.** The Ministry of Science and ICT will defer fact-finding investigations and administrative fines for at least one year, except in serious cases such as fatal accidents or human-rights violations. A support desk helps businesses prepare.

## What to do

If you serve Korean users, use the grace period to prepare notices, labels and documentation now.
""",
sources=[("US International Trade Administration: South Korea AI Basic Act","https://www.trade.gov/market-intelligence/south-korea-ai-basic-act"),
         ("Cooley: South Korea's AI Basic Act overview","https://www.cooley.com/news/insight/2026/2026-01-27-south-koreas-ai-basic-act-overview-and-key-takeaways")]),

dict(slug="vietnam-ai-law", where="Vietnam", status="In force (law), 1 Mar 2026", affects="Domestic and foreign AI developers, providers and deployers", checked="3 December 2026", title="Vietnam's Law on Artificial Intelligence takes effect", short="Vietnam AI law", tag="Asia-Pacific",
summary="Southeast Asia's first comprehensive AI law, passed in December 2025, took effect on 1 March 2026.",
keywords=["Vietnam","AI law","ASEAN","risk-based"],
related=["/world/vietnam/","/world/singapore/","/frameworks/eu-ai-act-overview/"],
body="""
## What happened

Vietnam's National Assembly passed the **Law on Artificial Intelligence (No. 134/2025/QH15)** on 10 December 2025 with 429 of 434 deputies in favour. It took effect on **1 March 2026**, making Vietnam the first Southeast Asian country with a comprehensive AI framework.

## Key features

- **35 articles**, built on a "managing for development" principle that pairs risk control with promotion of the industry.
- **Risk-based classification** with obligations scaled by risk, drawing on concepts from the EU AI Act.
- **Wide scope.** Applies to domestic and foreign organisations researching, developing, providing, deploying or using AI systems in Vietnam. Defence, security and cipher uses are excluded.
- **Replaces** the general AI provisions of the 2025 Law on Digital Technology Industry.
- **Grace periods** for systems already in operation before the effective date.

Implementing decrees and guidance will decide how demanding the law is in practice.
""",
sources=[("Government of Viet Nam: Law on Artificial Intelligence (text)","https://en.baochinhphu.vn/viet-nams-law-on-artificial-intelligence-111260715113551787.htm"),
         ("Baker McKenzie: Vietnam AI Law foundation and outlook","https://www.bakermckenzie.com/en/insight/publications/2026/02/vietnam-artificial-intelligence-law-foundation-and-outlook")]),

dict(slug="india-synthetic-content-rules", where="India", status="In force (rules), 20 Feb 2026", affects="Online intermediaries and platforms hosting synthetic media", checked="3 December 2026", title="India brings AI-generated content under its IT Rules", short="India synthetic content", tag="Asia-Pacific",
summary="Amendments notified 10 February 2026 require platforms to label synthetic content and act faster on unlawful deepfakes.",
keywords=["India","MeitY","deepfake","SGI","IT Rules"],
related=["/world/india/","/glossary/deepfake/","/watch/eu-transparency-code/"],
body="""
## What happened

India's Ministry of Electronics and Information Technology (MeitY) notified the **Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Amendment Rules, 2026** on 10 February 2026. They took effect on **20 February 2026**, after a draft was consulted on in October 2025.

## Key features

- **A legal definition** of "synthetically generated information": audio, visual or audio-visual content created or altered by computer so that it appears real.
- **Labelling.** Content confirmed as synthetic must carry a clear, prominent notice, and labels or identifiers must not be removable.
- **Declarations and metadata.** Significant platforms must capture user declarations at upload and use technical measures, including persistent identifiers or metadata, to trace synthetic content.
- **Faster takedowns.** Compliance timelines for removing unlawful content were shortened.

India regulates here through intermediary rules rather than a stand-alone AI law, an approach worth watching for other large markets.
""",
sources=[("Ministry of Electronics and IT (MeitY)","https://www.meity.gov.in/"),
         ("Nishith Desai Associates: unpacking India's SGI amendments","https://www.nishithdesai.com/research-and-articles/hotline/technology-law-analysis/deepfakes-disclosure-and-due-diligence-unpacking-indias-sgi-amendments-15532")]),

dict(slug="china-ai-rules-2026", where="China", status="In force (law and measures), 1 Jan and 15 Jul 2026", affects="AI service providers in China", checked="3 December 2026", title="China adds AI to its Cybersecurity Law and regulates AI companions", short="China AI rules 2026", tag="Asia-Pacific",
summary="An AI article in the amended Cybersecurity Law took effect 1 January 2026; rules on human-like AI companions followed in July.",
keywords=["China","Cybersecurity Law","CAC","anthropomorphic","labelling"],
related=["/world/china/","/glossary/deepfake/","/watch/india-synthetic-content-rules/"],
body="""
## What happened

- **1 January 2026.** China's amended **Cybersecurity Law** took effect, its first major revision since 2017. A new article commits the state to supporting AI research and infrastructure while improving ethical norms and strengthening risk monitoring and safety supervision. The amendment also raises penalties and widens extraterritorial reach.
- **15 July 2026.** Interim measures from the Cyberspace Administration of China (CAC) on **anthropomorphic (human-like) AI interactive services** took effect, covering companion-style chatbots.
- **Ongoing.** Labelling measures for AI-generated content have applied since 1 September 2025, and comprehensive AI legislation appears on 2026 legislative work plans.

## How China regulates AI

There is still no single AI law. China governs AI through layered, technology-specific measures: algorithm recommendation rules (2022), deep synthesis rules (2023), interim generative AI measures (2023), labelling measures (2025), plus national standards, all resting on the Cybersecurity, Data Security and Personal Information Protection laws.
""",
sources=[("Library of Congress: China amended Cybersecurity Law takes effect","https://www.loc.gov/item/global-legal-monitor/2026-01-08/china-amended-cybersecurity-law-takes-effect/"),
         ("China Briefing: China AI regulation 2026","https://www.china-briefing.com/news/china-ai-regulation-2026-new-laws-rules/")]),

dict(slug="uk-committee-ai-bill", where="United Kingdom", status="Parliamentary recommendation (proposal), Nov 2026", affects="Frontier AI developers; UK regulators", checked="3 December 2026", title="UK MPs call for an AI Safety and Security Bill", short="UK committee report", tag="United Kingdom",
summary="A November 2026 select committee report recommends legislation and a statutory AI regulator separate from the AI Security Institute.",
keywords=["UK","AI Security Institute","AISI","select committee","AI bill"],
related=["/world/united-kingdom/","/institutes/uk-ai-security-institute/","/frameworks/international-ai-safety-report/"],
body="""
## What happened

In November 2026 a House of Commons **select committee** published a report recommending an **AI Safety and Security Bill** and a **statutory AI regulator**, separate from the AI Security Institute but drawing on its expertise and given multi-year funding. In October 2026 a government official had said that dedicated AI legislation, and statutory powers for the Institute, remained undecided.

## Background

Since the 2023 white paper, the UK has relied on existing regulators applying five non-statutory principles (safety, transparency, fairness, accountability, contestability), coordinated through the Digital Regulation Cooperation Forum. The AI Safety Institute was renamed the **AI Security Institute** in February 2025. A private member's bill seeking to ban "artificial superintelligence" was introduced in September 2026 but lacks government backing.

## What to watch

Whether the government responds with a bill in the next King's Speech, and how sector regulators (the FCA on AI agents, the ICO, the MHRA) keep filling the gap meanwhile.
""",
sources=[("UK Parliament: select committees","https://committees.parliament.uk/"),
         ("GOV.UK: AI Security Institute","https://www.aisi.gov.uk/")]),

dict(slug="japan-ai-basic-plan", where="Japan", status="Government plan (policy), Dec 2025 and Jul 2026", affects="Organisations developing or using AI in Japan", checked="3 December 2026", title="Japan adopts, then revises, its first AI Basic Plan", short="Japan AI Basic Plan", tag="Asia-Pacific",
summary="Under its 2025 AI Promotion Act, Japan adopted an AI Basic Plan in December 2025 and a second plan in July 2026.",
keywords=["Japan","AI Promotion Act","AI Basic Plan","trustworthy AI"],
related=["/world/japan/","/frameworks/g7-hiroshima-process/","/institutes/national-ai-safety-institutes/"],
body="""
## What happened

Japan's *Act on Promotion of Research and Development, and Utilization of AI-related Technology* (Act No. 53 of 2025) was passed in May 2025. It favours promotion over penalties, creating an AI Strategic Headquarters chaired by the Prime Minister and requiring an **AI Basic Plan**.

- **23 December 2025.** The Cabinet adopted the first plan, "Japan Rebooted through Trustworthy AI", aiming to make Japan the easiest country in which to develop and use AI while managing risk. It called for more staff at the Japan AI Safety Institute.
- **14 July 2026.** A second plan was adopted, with a stronger emphasis on cyber defence against misuse of advanced AI and on "AI for Science".

## Why it matters

Japan shows a "soft law first" model: national coordination, guidelines for businesses, and the power to investigate and name companies, rather than EU-style fines. The plan is to be updated roughly annually.
""",
sources=[("Cabinet Office of Japan: Second AI Basic Plan (English, provisional)","https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_eng_20260714.pdf"),
         ("Japanese Law Translation: AI Promotion Act","https://www.japaneselawtranslation.go.jp/en/laws/view/5066/tb")]),
]
