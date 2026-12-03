SECTION = {
    "key": "world", "title": "World AI law",
    "summary": "Where each country, province and state stands on governing artificial intelligence, with links to the official sources.",
    "groups": ["North America", "Europe", "Asia-Pacific", "Latin America", "Middle East and Africa"],
    "disclaimer": "Country pages are summaries for orientation, not legal advice. Laws change; confirm against the official source and local counsel.",
    "intro": """
No two jurisdictions govern AI the same way. Some pass **comprehensive laws** (the EU, South Korea, Vietnam). Some write **framework or promotion laws** that set up national strategy with light duties (Japan, Taiwan). Many rely on **existing law plus targeted rules** for deepfakes, hiring tools or public-sector use (Canada, the United Kingdom, most US states, India). Each page below says which model applies, what is in force, and what to watch.
""",
}

def J(slug, title, group, summary, body, sources, tag=None, **kw):
    return dict(slug=slug, title=title, short=title, group=group, tag=tag or group, summary=summary, body=body, sources=sources, **kw)

PAGES = [
J("canada", "Canada (federal)", "North America",
"No comprehensive AI law since AIDA lapsed in 2025. Canada governs AI through privacy law, public-sector directives, voluntary codes and its 2026 AI for All strategy.",
"""
**Model:** existing law plus targeted measures. **Lead minister:** Minister of Artificial Intelligence and Digital Innovation (a new portfolio created in 2025).

## What is in force

- **Privacy.** The *Personal Information Protection and Electronic Documents Act* (PIPEDA) applies to personal data used to train or run AI in the private sector. The Office of the Privacy Commissioner has published principles for generative AI.
- **Public sector.** The Treasury Board [Directive on Automated Decision-Making](/frameworks/canada-directive-adm/) requires federal institutions to complete an Algorithmic Impact Assessment and apply safeguards scaled to impact. The federal AI Strategy for the Public Service 2025–2027 sets adoption priorities.
- **Voluntary commitments.** The [Voluntary Code of Conduct on Advanced Generative AI](/frameworks/canada-voluntary-code/) (2023) has been signed by many Canadian and global firms.
- **Sector regulators.** Health Canada for [medical devices](/healthcare/health-canada-mlmd/), OSFI for federally regulated financial institutions, the Competition Bureau for deceptive marketing.

## What changed recently

The *Artificial Intelligence and Data Act* (AIDA), part of Bill C-27, died when Parliament was prorogued in January 2025. In June 2026 the government released [AI for All](/watch/canada-ai-for-all/), which promises privacy modernisation, online-harms legislation, deepfake and chatbot-safety measures, and a proposed Canada Trusted AI Certification, but not a comprehensive AI statute. The [Canadian AI Safety Institute](/institutes/national-ai-safety-institutes/) launched in November 2024.

## What to watch

A new private-sector privacy bill; online-harms legislation; the design of any trusted-AI certification.
""",
[("Government of Canada: Responsible use of AI","https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai.html"),
 ("Office of the Privacy Commissioner of Canada","https://www.priv.gc.ca/"),
 ("LEGISinfo (Parliament of Canada bill status)","https://www.parl.ca/legisinfo/")], tag="Canada"),

J("ontario", "Ontario", "North America",
"Ontario regulates public-sector AI under Bill 194, requires AI disclosure in job postings, and its privacy commissioner is active on health AI.",
"""
**Model:** targeted provincial law and regulator guidance.

## What is in force

- **Public sector AI.** The *Strengthening Cyber Security and Building Trust in the Public Sector Act, 2024* (Bill 194) created the *Enhancing Digital Security and Trust Act, 2024*. It lets the province require public-sector entities (including hospitals, school boards and children's aid societies) to disclose AI use, adopt accountability frameworks and manage AI risk, with details set by regulation.
- **Ontario Public Service.** A Responsible Use of Artificial Intelligence Directive governs how ministries use AI.
- **Hiring.** Under the *Working for Workers Four Act, 2024*, employers with 25 or more employees must disclose in publicly advertised job postings whether AI is used to screen, assess or select applicants, from 1 January 2026.
- **Health privacy.** [PHIPA](/healthcare/phipa-and-ai/) governs personal health information. The Information and Privacy Commissioner (IPC) issued [AI scribe guidance](/watch/ai-scribe-guidance-ontario-bc/) in January 2026, and with the Ontario Human Rights Commission set out principles for responsible AI: valid and reliable, safe, privacy-protective, human-rights affirming, transparent and accountable.

## What to watch

Regulations under Bill 194 that set out specific duties for each type of public-sector entity.
""",
[("Ontario e-Laws: Enhancing Digital Security and Trust Act, 2024","https://www.ontario.ca/laws/statute/24e24"),
 ("Information and Privacy Commissioner of Ontario","https://www.ipc.on.ca/")], tag="Canada"),

J("quebec", "Quebec", "North America",
"Quebec's Law 25 gives people a right to be told about fully automated decisions and to have them reviewed.",
"""
**Model:** privacy law with automated-decision rules.

## What is in force

- **Automated decisions.** Since 22 September 2023, Quebec's private-sector privacy law (as amended by *Law 25*) requires an organisation that makes a decision **based exclusively on automated processing** of personal information to tell the person, explain on request the information and the main factors and parameters used, and let the person submit observations to someone who can review the decision. The public-sector access law has a parallel rule.
- **Privacy impact assessments** are required before acquiring or developing information systems that involve personal information.
- **Profiling and technology that can identify, locate or profile a person** must be off by default, and people must be told when it is used.
- The regulator is the *Commission d'accès à l'information*.

## Why it matters

Quebec's automated-decision rules are the most specific in Canada and apply to many AI uses in lending, insurance, hiring and services. The Conseil de l'innovation du Québec has also recommended a framework law on AI.
""",
[("Commission d'accès à l'information du Québec","https://www.cai.gouv.qc.ca/"),
 ("LégisQuébec: Act respecting the protection of personal information in the private sector","https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1")], tag="Canada"),

J("british-columbia", "British Columbia", "North America",
"B.C. has no AI-specific statute; privacy law and the privacy commissioner's guidance set the expectations, including for AI scribes.",
"""
**Model:** existing law and regulator guidance.

- **Private sector.** The *Personal Information Protection Act* (PIPA) governs personal information, including data used by AI tools.
- **Public sector.** The *Freedom of Information and Protection of Privacy Act* (FIPPA) applies to public bodies, including privacy impact assessments.
- **Health.** In January 2026 the Office of the Information and Privacy Commissioner (OIPC) published guidance and a self-assessment checklist for [AI scribes](/healthcare/ai-scribes/), cautioning against relying on implied consent for recording patients.
- **Human rights.** The B.C. Human Rights Code applies to discriminatory outcomes from automated tools in employment, housing and services.

The OIPC has also investigated facial recognition, jointly with other commissioners, in the Clearview AI matter (see our [risk brief](/risks/clearview-ai-canada/)).
""",
[("OIPC British Columbia","https://www.oipc.bc.ca/")], tag="Canada"),

J("alberta", "Alberta", "North America",
"Alberta relies on privacy and health-information law; its commissioner expects a privacy impact assessment before AI scribes are used.",
"""
**Model:** existing law and regulator guidance.

- **Private sector.** The *Personal Information Protection Act* (PIPA) applies to AI that processes personal information. The province has been modernising its privacy laws.
- **Health.** Under the *Health Information Act*, custodians must prepare a privacy impact assessment and submit it to the Information and Privacy Commissioner before implementing new practices or systems, which the commissioner has said includes AI scribes.
- **Economic policy.** Alberta is courting AI data-centre investment, which raises energy and water questions that sit alongside AI governance.
""",
[("Office of the Information and Privacy Commissioner of Alberta","https://oipc.ab.ca/")], tag="Canada"),

J("united-states", "United States (federal)", "North America",
"No comprehensive federal AI law. Federal policy favours deregulation and seeks to preempt state laws, while agencies apply existing law.",
"""
**Model:** existing law, executive orders and agency guidance; states fill the gap.

## Federal policy

- **January 2025.** Executive Order 14179 revoked the 2023 AI executive order (EO 14110) and directed agencies to remove barriers to AI.
- **April 2025.** OMB memoranda M-25-21 and M-25-22 set rules for federal agencies' use and purchase of AI, including minimum practices for "high-impact" AI.
- **July 2025.** *America's AI Action Plan* set priorities on innovation, infrastructure and international diplomacy and security.
- **December 2025.** [Executive Order 14365](/watch/us-executive-order-14365/) created a task force to challenge state AI laws and called for a preemptive national framework.

## Federal law that does apply

- **Consumer protection.** The FTC Act's ban on unfair or deceptive practices covers false AI claims and harmful AI products.
- **Civil rights, credit and employment law** apply to automated decisions (for example, adverse-action notices under the Equal Credit Opportunity Act).
- **The TAKE IT DOWN Act (2025)** criminalises publishing non-consensual intimate imagery, including AI-generated deepfakes, and requires platforms to remove it on request.
- **Sector regulators:** the [FDA](/healthcare/fda-ai-enabled-devices/) for medical devices, banking regulators for model risk.

## States

Most binding AI rules come from states: see [California](/world/california/), [Colorado](/world/colorado/), [New York](/world/new-york/), [Texas](/world/texas/) and [Illinois](/world/illinois/).
""",
[("Federal Register: AI documents","https://www.federalregister.gov/topics/artificial-intelligence"),
 ("NIST: Artificial intelligence","https://www.nist.gov/artificial-intelligence"),
 ("Congress.gov","https://www.congress.gov/")], tag="United States"),

J("california", "California", "North America",
"California has the broadest set of AI laws in the US: frontier-model transparency, companion chatbots, training-data disclosure and automated decision rules.",
"""
**Model:** many targeted statutes and regulations.

- **Frontier AI.** The *Transparency in Frontier Artificial Intelligence Act* (SB 53), signed September 2025 and effective 1 January 2026, requires large frontier developers to publish safety frameworks and report critical safety incidents, and protects whistleblowers.
- **Companion chatbots.** SB 243 (2025) requires operators of companion chatbots to disclose that users are talking to AI and to maintain protocols for responding to self-harm risk, with added protections for minors.
- **Training data.** AB 2013 requires developers of generative AI systems offered in California to post a summary of their training data.
- **Automated decisions.** The California Privacy Protection Agency's regulations on automated decision-making technology under the CCPA apply ADMT requirements from 1 January 2027, including pre-use notices, opt-out rights and risk assessments for significant decisions.
- **Employment.** Civil Rights Council regulations on automated-decision systems in employment took effect in October 2025.
- **Content provenance.** The *California AI Transparency Act* (SB 942) requires large generative AI providers to offer detection tools and embed disclosures.

California is also a frequent target of federal preemption efforts.
""",
[("California Legislative Information","https://leginfo.legislature.ca.gov/"),
 ("California Privacy Protection Agency","https://cppa.ca.gov/")], tag="United States"),

J("colorado", "Colorado", "North America",
"Colorado replaced its 2024 AI Act with a narrower automated decision-making law that takes effect on 1 January 2027.",
"""
**Model:** targeted statute on automated decisions.

The 2024 *Colorado AI Act* (SB 24-205) never took effect. After delays and a court stay, it was repealed and replaced by **SB 26-189**, signed on 14 May 2026 and effective **1 January 2027**. See our [briefing](/watch/colorado-replaces-ai-act/).

## Key duties under SB 26-189

- Applies to automated decision-making technology (ADMT) that **materially influences a consequential decision** about a consumer.
- Notice before use, explanation after an adverse decision, and consumer rights to correct data and seek review.
- No mandatory risk-management program or annual impact assessment, unlike the 2024 law.
- Enforced by the Attorney General as an unfair trade practice, with a right to cure for violations that are not knowing or repeated.
""",
[("Colorado General Assembly: SB 26-189","https://leg.colorado.gov/bills/sb26-189")], tag="United States"),

J("new-york", "New York", "North America",
"New York City audits AI hiring tools; New York State regulates frontier model developers under the RAISE Act from 2027.",
"""
**Model:** targeted statutes.

- **NYC Local Law 144.** Since July 2023, employers and employment agencies in New York City using an *automated employment decision tool* must have it bias-audited by an independent auditor each year, publish a summary of the results, and notify candidates.
- **The RAISE Act.** Signed December 2025 and finalised March 2026, effective 1 January 2027. Large frontier developers must publish and follow safety frameworks, publish transparency reports and report critical incidents to a new office within the Department of Financial Services. See our [briefing](/watch/new-york-raise-act-final/).
- **Financial services.** The Department of Financial Services has issued guidance on AI-related cybersecurity risks for regulated entities.
""",
[("NYC Department of Consumer and Worker Protection: AEDT","https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page"),
 ("New York State Senate: legislation","https://www.nysenate.gov/legislation")], tag="United States"),

J("texas", "Texas", "North America",
"Texas's Responsible AI Governance Act, in force since 1 January 2026, bans certain harmful uses and sets rules for government AI.",
"""
**Model:** targeted statute.

The *Texas Responsible Artificial Intelligence Governance Act* (TRAIGA, HB 149) was signed in June 2025 and took effect on **1 January 2026**.

- **Prohibited intentional uses**, such as developing AI to incite self-harm or crime, to produce child sexual abuse material, or to unlawfully discriminate against a protected class. Intent matters: disparate impact alone is not enough.
- **Government duties.** State agencies must disclose to people when they interact with AI, and some uses (such as social scoring and certain biometric identification) are restricted.
- **Sandbox.** A regulatory sandbox lets companies test AI with some relief from state rules.
- **Enforcement** by the Attorney General, with a notice-and-cure period; there is no private right of action.
""",
[("Texas Legislature Online: HB 149 (89R)","https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149")], tag="United States"),

J("illinois", "Illinois", "North America",
"Illinois regulates AI in hiring, bans AI therapy without a licensed professional, and has the strictest biometric privacy law in the US.",
"""
**Model:** targeted statutes.

- **Employment.** Amendments to the *Illinois Human Rights Act* (HB 3773), effective 1 January 2026, make it a civil-rights violation to use AI that discriminates in hiring, promotion or discipline, and require employers to notify workers when AI is used.
- **Video interviews.** The *Artificial Intelligence Video Interview Act* (2020) requires notice, explanation and consent before AI analyses video interviews.
- **Mental health.** The *Wellness and Oversight for Psychological Resources Act* (2025) bars AI from providing therapy or making therapeutic decisions unless a licensed professional is involved.
- **Biometrics.** The *Biometric Information Privacy Act* (BIPA) requires written consent to collect face or voice prints and gives individuals a private right of action, which has driven major litigation against AI and facial recognition firms.
""",
[("Illinois General Assembly","https://www.ilga.gov/")], tag="United States"),

J("european-union", "European Union", "Europe",
"The EU AI Act is the world's first comprehensive AI law, phased in from 2025 to 2030 and amended by the 2026 AI Omnibus.",
"""
**Model:** comprehensive, risk-based law (Regulation (EU) 2024/1689).

## Where it stands

- **In force** since 1 August 2024.
- **Prohibited practices and AI literacy** apply from 2 February 2025.
- **General-purpose AI model** obligations apply from 2 August 2025, supported by a [Code of Practice](/frameworks/eu-ai-act-gpai/).
- **Transparency duties** (Article 50) apply from 2 August 2026.
- **High-risk systems:** 2 December 2027 (Annex III) and 2 August 2028 (Annex I), after the [AI Omnibus](/watch/eu-ai-omnibus-in-force/).

## Other EU law that touches AI

- The **GDPR**, including Article 22 on solely automated decisions with legal or similarly significant effects.
- The revised **Product Liability Directive** (2024), which treats software, including AI, as a product.
- The **Digital Services Act** for platform risks, and the **Data Act**.
- The proposed AI Liability Directive was withdrawn by the Commission in 2025.

Start with our [EU AI Act overview](/frameworks/eu-ai-act-overview/).
""",
[("EUR-Lex: Regulation (EU) 2024/1689","https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
 ("European Commission: AI Act","https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
 ("European AI Office","https://digital-strategy.ec.europa.eu/en/policies/ai-office")], tag="Europe"),

J("united-kingdom", "United Kingdom", "Europe",
"The UK has no AI Act. Existing regulators apply five principles, the AI Security Institute tests frontier models, and calls for legislation are growing.",
"""
**Model:** principles applied by existing regulators.

- **The framework.** The 2023 white paper set five cross-sector principles (safety, security and robustness; transparency and explainability; fairness; accountability and governance; contestability and redress) for regulators such as the ICO, CMA, FCA, Ofcom and MHRA to apply within their remits.
- **Data protection.** The UK GDPR applies. The *Data (Use and Access) Act 2025* relaxed rules on automated decision-making while keeping safeguards for significant decisions and special-category data.
- **Frontier AI.** The [AI Security Institute](/institutes/uk-ai-security-institute/) (renamed from the AI Safety Institute in February 2025) evaluates advanced models with developers' cooperation.
- **Sector moves.** The FCA has published its approach to AI agents in financial services; the MHRA runs the [AI Airlock](/healthcare/uk-mhra-ai/) sandbox for medical devices.

## What to watch

A Commons select committee recommended an AI Safety and Security Bill and a statutory regulator in November 2026. See our [briefing](/watch/uk-committee-ai-bill/).
""",
[("GOV.UK: AI regulation white paper","https://www.gov.uk/government/publications/ai-regulation-a-pro-innovation-approach"),
 ("Information Commissioner's Office: AI","https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/")], tag="Europe"),

J("france", "France", "Europe",
"France applies the EU AI Act, with CNIL issuing detailed guidance on AI and the GDPR.",
"""
**Model:** EU AI Act plus national guidance.

- **AI Act.** France applies the EU AI Act directly and designates national authorities for market surveillance.
- **CNIL**, the data protection authority, has published recommendations on developing AI systems lawfully under the GDPR: choosing a legal basis, informing people, handling data subject rights and annotating training data.
- **Strategy.** France hosted the AI Action Summit in Paris in February 2025 and invests heavily through its national AI strategy and compute programs.
""",
[("CNIL: Artificial intelligence","https://www.cnil.fr/en/topics/artificial-intelligence-ai")], tag="Europe"),

J("germany", "Germany", "Europe",
"Germany applies the EU AI Act, with the Federal Network Agency set to lead supervision.",
"""
**Model:** EU AI Act plus national implementation.

- **Supervision.** Germany's implementation plan gives the *Bundesnetzagentur* (Federal Network Agency) the lead role in AI Act market surveillance, alongside sector authorities. It already hosts national information on the [transparency code of practice](/watch/eu-transparency-code/).
- **Data protection.** Federal and state data protection authorities issue guidance on AI and the GDPR.
- **Work.** Works councils have co-determination rights over technical systems that monitor employees, which often covers AI tools at work.
""",
[("Bundesnetzagentur: AI transparency code of practice","https://bundesnetzagentur.de/EN/Areas/Digitalisation/AI/04_Transparency/code_of_practice/start.html")], tag="Europe"),

J("italy", "Italy", "Europe",
"Italy was the first EU member state to pass a national AI law alongside the EU AI Act.",
"""
**Model:** EU AI Act plus a national framework law.

- **Law No. 132/2025** took effect in October 2025. It sets principles for AI in health, work, public administration and justice, designates the Agency for Digital Italy (AgID) and the National Cybersecurity Agency (ACN) as AI authorities, and requires parental consent for children under 14 to use AI.
- **Criminal law.** The law creates an offence for unlawfully spreading harmful AI-generated or manipulated content (deepfakes).
- **Data protection.** Italy's *Garante* has been one of Europe's most active regulators on generative AI, including a temporary block on ChatGPT in 2023.
""",
[("Garante per la protezione dei dati personali","https://www.garanteprivacy.it/")], tag="Europe"),

J("spain", "Spain", "Europe",
"Spain created the EU's first dedicated AI supervisory agency and runs an AI regulatory sandbox.",
"""
**Model:** EU AI Act plus national institutions.

- **AESIA.** The Spanish Agency for the Supervision of Artificial Intelligence, based in A Coruña, was set up in 2023 as the first national AI supervisor in the EU.
- **Sandbox.** Spain ran one of the first AI Act regulatory sandboxes to help companies prepare for high-risk obligations.
- **Draft law.** The government has proposed national rules on AI Act enforcement, including penalties for failing to label AI-generated content.
""",
[("AESIA (Agencia Española de Supervisión de la Inteligencia Artificial)","https://aesia.digital.gob.es/")], tag="Europe"),

J("switzerland", "Switzerland", "Europe",
"Switzerland is not bound by the EU AI Act; it plans targeted amendments and ratification of the Council of Europe AI convention.",
"""
**Model:** sector-specific amendments.

In February 2025 the Federal Council chose not to copy the EU AI Act. Instead it plans to ratify the [Council of Europe Framework Convention on AI](/frameworks/council-of-europe-convention/) and make targeted changes to Swiss law where needed, supported by non-binding measures. The revised Federal Act on Data Protection (2023) already applies to AI that processes personal data. Swiss companies selling into the EU must still comply with the EU AI Act.
""",
[("Swiss Federal Office of Communications (OFCOM): AI","https://www.bakom.admin.ch/bakom/en/homepage/digital-switzerland-and-internet/strategie-digitale-schweiz/ai.html")], tag="Europe"),

J("china", "China", "Asia-Pacific",
"China regulates AI through layered, technology-specific measures, added an AI article to its Cybersecurity Law in 2026, and has a comprehensive AI law on its agenda.",
"""
**Model:** layered administrative measures under national security and data laws.

- **Foundations.** The Cybersecurity Law (amended, effective 1 January 2026, now with an AI article), the Data Security Law and the Personal Information Protection Law.
- **Algorithm recommendations** (2022): filing of algorithms and user controls.
- **Deep synthesis** (2023): rules for deepfake and synthetic-media services.
- **Generative AI** (2023): interim measures for public-facing generative AI services, including security assessments and content rules.
- **Labelling** (September 2025): explicit and implicit labels on AI-generated content.
- **Human-like AI companions** (July 2026): interim measures for anthropomorphic interactive services.
- **Governance framework.** The national AI Safety Governance Framework is now in its third version (September 2026).

See our [2026 briefing](/watch/china-ai-rules-2026/).
""",
[("Cyberspace Administration of China (Chinese)","https://www.cac.gov.cn/"),
 ("NPC Observer: Cybersecurity Law","https://npcobserver.com/legislation/cybersecurity-law")], tag="Asia-Pacific"),

J("japan", "Japan", "Asia-Pacific",
"Japan's 2025 AI Promotion Act favours national coordination and soft law over penalties.",
"""
**Model:** promotion-focused framework law.

- **AI Promotion Act** (Act No. 53 of 2025) sets basic principles, creates an AI Strategic Headquarters led by the Prime Minister, and allows the government to investigate misuse and publish guidance. It has no monetary penalties.
- **AI Basic Plan.** The first plan (December 2025) and second plan (July 2026) set national priorities. See our [briefing](/watch/japan-ai-basic-plan/).
- **Guidelines.** The AI Guidelines for Business (METI and MIC) are the main practical reference for companies.
- **Copyright.** Article 30-4 of the Copyright Act broadly permits using works for AI training, with exceptions where it unreasonably harms rights holders.
""",
[("Japanese Law Translation: AI Promotion Act","https://www.japaneselawtranslation.go.jp/en/laws/view/5066/tb"),
 ("METI: AI Guidelines for Business","https://www.meti.go.jp/english/policy/mono_info_service/information_economy/artificial_intelligence/")], tag="Asia-Pacific"),

J("south-korea", "South Korea", "Asia-Pacific",
"South Korea's AI Basic Act, in force since January 2026, is the second comprehensive national AI law after the EU's.",
"""
**Model:** comprehensive law with a promotion focus.

The *Framework Act on the Development of Artificial Intelligence and Establishment of Trust* took effect on **22 January 2026**. It requires advance notice and labelling for generative and high-impact AI, risk management and user protection for **high-impact AI**, added safety duties for systems trained above 10^26 operations, and a domestic representative for large foreign operators. Fines are capped and deferred during a grace period of at least one year. The Ministry of Science and ICT leads. See our [briefing](/watch/korea-ai-basic-act/).
""",
[("Ministry of Science and ICT","https://www.msit.go.kr/eng/"),
 ("US ITA: South Korea AI Basic Act","https://www.trade.gov/market-intelligence/south-korea-ai-basic-act")], tag="Asia-Pacific"),

J("india", "India", "Asia-Pacific",
"India has no AI statute; it governs AI through IT Rules (including 2026 synthetic-media rules), its data protection law and national guidelines.",
"""
**Model:** existing law, intermediary rules and voluntary guidelines.

- **Synthetic media.** 2026 amendments to the IT Rules require labelling of synthetically generated content and faster takedowns. See our [briefing](/watch/india-synthetic-content-rules/).
- **Data protection.** The *Digital Personal Data Protection Act, 2023* applies to AI processing personal data, with implementing rules phased in.
- **Guidelines.** MeitY's India AI Governance Guidelines (2025) favour principles, voluntary measures and institutional coordination over a new law.
- **Investment.** The IndiaAI Mission funds compute, datasets and foundation models. India hosted the AI Impact Summit in New Delhi in February 2026.
""",
[("MeitY","https://www.meity.gov.in/"),("IndiaAI","https://indiaai.gov.in/")], tag="Asia-Pacific"),

J("singapore", "Singapore", "Asia-Pacific",
"Singapore leads with practical, voluntary governance tools such as the Model AI Governance Framework and AI Verify.",
"""
**Model:** voluntary frameworks, testing tools and targeted law.

- **Model AI Governance Framework** (2019, updated 2020) and a framework for **generative AI** (2024) give practical guidance on accountability, data, testing and transparency.
- **AI Verify.** A government-built, open-source AI testing toolkit, now stewarded by the AI Verify Foundation. See our [framework page](/frameworks/singapore-ai-verify/).
- **Law.** The Personal Data Protection Act applies, with advisory guidelines on using personal data in AI systems. A 2024 law bans deepfakes of candidates during elections.
- **Agentic AI.** Singapore published one of the first government frameworks for agentic AI in early 2026.
""",
[("IMDA: AI governance","https://www.imda.gov.sg/about-imda/emerging-technologies-and-research/artificial-intelligence"),
 ("AI Verify Foundation","https://aiverifyfoundation.sg/")], tag="Asia-Pacific"),

J("australia", "Australia", "Asia-Pacific",
"Australia chose not to legislate mandatory AI guardrails, relying on existing law, voluntary standards and a new AI Safety Institute.",
"""
**Model:** existing law plus voluntary standards.

- **Voluntary AI Safety Standard** (2024) sets ten guardrails, from accountability to testing and transparency.
- **National AI Plan** (December 2025) set aside earlier proposals for mandatory guardrails on high-risk AI in favour of existing laws and regulators, and announced an AI Safety Institute.
- **Public sector.** A policy for the responsible use of AI in government requires agencies to name accountable officials and publish transparency statements.
- **Privacy.** Privacy Act reforms passed in 2024 require privacy policies to disclose substantially automated decisions from December 2026.
""",
[("Department of Industry, Science and Resources: AI","https://www.industry.gov.au/science-technology-and-innovation/technology/artificial-intelligence"),
 ("Digital Transformation Agency: AI in government","https://www.digital.gov.au/policy/ai")], tag="Asia-Pacific"),

J("vietnam", "Vietnam", "Asia-Pacific",
"Vietnam's comprehensive, risk-based AI law took effect on 1 March 2026, the first in Southeast Asia.",
"""
**Model:** comprehensive, risk-based law.

The *Law on Artificial Intelligence* (No. 134/2025/QH15) has 35 articles and applies to domestic and foreign organisations doing AI work in Vietnam. It classifies AI by risk, sets prohibited acts and transparency duties, and replaces the general AI provisions of the 2025 Law on Digital Technology Industry. Systems already running before 1 March 2026 receive grace periods. See our [briefing](/watch/vietnam-ai-law/).
""",
[("Government of Viet Nam: Law on AI","https://en.baochinhphu.vn/viet-nams-law-on-artificial-intelligence-111260715113551787.htm")], tag="Asia-Pacific"),

J("taiwan", "Taiwan", "Asia-Pacific",
"Taiwan's AI Basic Act, passed in December 2025, sets principles and a risk framework rather than detailed rules.",
"""
**Model:** framework law.

The *Artificial Intelligence Basic Act* passed the Legislative Yuan on 23 December 2025 and was promulgated in January 2026. It names the National Science and Technology Council as the competent authority, requires a National AI Strategy Special Committee chaired by the Premier, sets seven principles (including human autonomy, privacy, safety, transparency, fairness and accountability), and asks the Ministry of Digital Affairs to develop a risk classification framework aligned with international practice. Sector regulators will write detailed rules.
""",
[("Ministry of Digital Affairs: AI Basic Act","https://moda.gov.tw/en/press/press-releases/18316")], tag="Asia-Pacific"),

J("brazil", "Brazil", "Latin America",
"Brazil's comprehensive AI bill passed the Senate in December 2024 and remains before the Chamber of Deputies.",
"""
**Model:** comprehensive, risk-based bill (pending).

- **Bill 2338/2023** passed the Senate on 10 December 2024. It follows a risk-based approach similar to the EU's, with prohibited uses, high-risk obligations and protections for copyright holders whose works train AI. As of our last check it was still under consideration in the Chamber of Deputies.
- **Data protection.** The LGPD applies now, enforced by the national data protection authority (ANPD), which has acted against AI training on user data.
- **Elections.** The Superior Electoral Court restricts deepfakes in political campaigning.

Elsewhere in the region, Chile, Colombia, Mexico and Peru have AI strategies or bills at various stages; Peru adopted an AI law in 2023 with regulations in 2025.
""",
[("Câmara dos Deputados (Brazil)","https://www.camara.leg.br/"),("ANPD (Brazil)","https://www.gov.br/anpd/")], tag="Latin America"),

J("united-arab-emirates", "United Arab Emirates", "Middle East and Africa",
"The UAE pairs heavy AI investment with charters, a dedicated minister and rules in its financial free zones.",
"""
**Model:** strategy, charters and free-zone regulation.

- The UAE appointed the world's first Minister of State for Artificial Intelligence in 2017 and has a National AI Strategy 2031.
- A **Charter for the Development and Use of AI** (2024) sets principles on safety, privacy, bias and human oversight.
- The **Dubai International Financial Centre** amended its data protection rules (Regulation 10, 2023) to cover autonomous and semi-autonomous systems that process personal data.
- Federal data protection law applies across the mainland.
""",
[("UAE AI Office","https://ai.gov.ae/")], tag="Middle East and Africa"),

J("saudi-arabia", "Saudi Arabia", "Middle East and Africa",
"Saudi Arabia governs AI through SDAIA's ethics principles, its data protection law and major state investment.",
"""
**Model:** principles and data protection law.

The Saudi Data and Artificial Intelligence Authority (SDAIA) leads AI policy. It has published AI Ethics Principles and guidance on generative AI for government and the public. The Personal Data Protection Law, fully enforced since September 2024, applies to AI using personal data. Large state-backed investment programs aim to build domestic AI capacity.
""",
[("SDAIA","https://sdaia.gov.sa/en/")], tag="Middle East and Africa"),

J("israel", "Israel", "Middle East and Africa",
"Israel prefers sector-based regulation and soft law over a horizontal AI act.",
"""
**Model:** sector-based soft law.

Israel's 2023 *Policy on Artificial Intelligence Regulation and Ethics* asked sector regulators to identify AI risks in their fields and respond with targeted, mostly non-binding measures, avoiding a single horizontal law. The Privacy Protection Authority has issued guidance on AI and personal data, and amendments to the Privacy Protection Law strengthening enforcement took effect in 2025.
""",
[("Israel Privacy Protection Authority","https://www.gov.il/en/departments/the_privacy_protection_authority/govil-landing-page")], tag="Middle East and Africa"),

J("africa", "Africa (continental overview)", "Middle East and Africa",
"The African Union's Continental AI Strategy guides national strategies in Kenya, Nigeria, Rwanda, South Africa and beyond.",
"""
**Model:** continental strategy and national policies; data protection laws do much of the work.

- **African Union.** The *Continental Artificial Intelligence Strategy* (endorsed July 2024) calls for development-focused, inclusive AI, with governance built on data protection and human rights.
- **Data protection** laws now exist in most African countries (for example Kenya's Data Protection Act 2019, Nigeria's Data Protection Act 2023 and South Africa's POPIA), and apply to AI.
- **National strategies.** Rwanda (2023), Kenya (2025) and Nigeria have published AI strategies; South Africa has a national AI policy framework.
- **Priorities** include local-language models, compute access, skills and preventing extractive data practices.
""",
[("African Union: Continental AI Strategy","https://au.int/en/documents/20240809/continental-artificial-intelligence-strategy")], tag="Middle East and Africa"),
]
