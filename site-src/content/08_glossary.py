SECTION = {
    "key": "glossary", "title": "Glossary",
    "summary": "Clear, short definitions of the terms used by AI regulators, standards bodies and engineers.",
    "intro": "Definitions follow international usage (ISO/IEC 22989, the OECD and the EU AI Act) where one exists, rewritten in plain language.",
}

def T(slug, term, summary, body, **kw):
    return dict(slug=slug, title=term, tag="Glossary", summary=summary, body=body, sources=kw.pop("sources", []), **kw)

PAGES = [
T("ai-system", "AI system", "A machine-based system that infers from inputs how to generate outputs such as predictions, content, recommendations or decisions.",
"""The OECD's definition, adopted with small changes by the EU AI Act: *a machine-based system that, for explicit or implicit objectives, infers from the input it receives how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments.* Systems vary in autonomy and in whether they adapt after deployment.

The key word is **infers**: simple rule-based software written entirely by people is generally outside the definition. See also [general-purpose AI](/glossary/general-purpose-ai/).""",
sources=[("OECD: explanatory memorandum on the AI system definition","https://www.oecd.org/en/publications/explanatory-memorandum-on-the-updated-oecd-definition-of-an-ai-system_623da898-en.html")]),

T("ai-agent", "AI agent (agentic AI)", "An AI system that can plan and take actions toward a goal, often by using tools, with limited human direction.",
"""An **agent** goes beyond answering questions: it breaks a goal into steps, calls tools or other software (search, email, payments, code execution) and acts on the results. Agents raise new governance questions: who authorised each action, how far permissions extend, how to stop or undo actions, and how to keep an audit trail. Regulators including the UK FCA and Singapore have begun publishing agent-specific guidance. See [excessive agency](/frameworks/owasp-llm-top-10/)."""),

T("algorithmic-impact-assessment", "Algorithmic impact assessment (AIA)", "A structured assessment of how an automated system could affect people, done before deployment and updated over time.",
"""An AIA identifies who a system affects, what could go wrong, and how risks will be mitigated and monitored. Canada's federal [AIA tool](/frameworks/canada-directive-adm/) is a well-known example; the EU's [FRIA](/frameworks/eu-ai-act-fria/) and [ISO/IEC 42005](/frameworks/iso-iec-42005/) cover similar ground. See our [walkthrough](/guides/impact-assessment-walkthrough/)."""),

T("automated-decision-making", "Automated decision-making (ADM / ADMT)", "Using technology to make, or substantially shape, decisions about people with limited or no human involvement.",
"""Laws treat ADM differently depending on how much a human is involved. The GDPR's Article 22 targets decisions based **solely** on automated processing with legal or similarly significant effects; Quebec's Law 25 targets decisions based **exclusively** on automated processing; Colorado's 2026 law covers technology that **materially influences** a consequential decision; California's CCPA rules focus on technology that **substantially replaces** human decision-making. The wording decides who is in scope."""),

T("automation-bias", "Automation bias", "The tendency to over-trust automated outputs and under-use one's own judgment or other evidence.",
"""People shown an AI recommendation often follow it even when it is wrong, especially under time pressure. It is a major reason "human in the loop" is not a complete safeguard. Mitigations include showing confidence and reasons, training, designing interfaces that invite scrutiny, and testing the [human-AI team](/healthcare/gmlp-principles/), not just the model."""),

T("bias", "Bias (algorithmic)", "Systematic differences in an AI system's outputs or errors that disadvantage some people or groups.",
"""Bias can come from unrepresentative data, labels that reflect past discrimination, proxy variables (postal code standing in for race), design choices or how the tool is used. Not every difference is unlawful, but unjustified differences in outcomes for protected groups can breach human rights and anti-discrimination law. See [fairness metrics](/glossary/fairness-metrics/) and [health equity](/healthcare/bias-and-health-equity/)."""),

T("calibration", "Calibration", "Whether a model's predicted probabilities match how often things actually happen.",
"""A well-calibrated model that says "20% risk" is right about 20% of the time for those cases. Calibration matters whenever people act on a score, and it can differ across groups even when overall accuracy is similar. Check calibration plots by sub-group as part of [validation](/healthcare/clinical-validation/)."""),

T("conformity-assessment", "Conformity assessment", "The process of showing that a product meets legal requirements before it is sold, by self-assessment or a third party.",
"""Under the EU AI Act, providers of [high-risk systems](/frameworks/eu-ai-act-high-risk/) must complete a conformity assessment before placing them on the market. For most Annex III systems this is an internal check; for product-embedded AI such as medical devices it is folded into the sector's third-party (notified body) procedure. Success leads to CE marking."""),

T("datasheets-for-datasets", "Datasheets for datasets", "Standard documentation describing how a dataset was created, what it contains and how it should be used.",
"""Proposed by [Timnit Gebru](/researchers/timnit-gebru/) and colleagues in 2018, datasheets answer questions about motivation, composition, collection, labelling, preprocessing, uses, distribution and maintenance. They make data limitations visible to people building on it, and support the data governance duties in laws such as the EU AI Act. See also [model card](/glossary/model-card/)."""),

T("deepfake", "Deepfake", "Realistic synthetic or manipulated image, audio or video that appears to show real people or events.",
"""The EU AI Act defines a deepfake as AI-generated or manipulated content that resembles existing persons, objects, places or events and would falsely appear authentic. Deployers must disclose deepfakes under [Article 50](/frameworks/eu-ai-act-transparency/). Many jurisdictions now criminalise non-consensual intimate deepfakes, and deepfake voice and video have been used in fraud (see the [Arup case](/risks/arup-deepfake-fraud/))."""),

T("de-identification", "De-identification", "Removing or transforming identifying information so data can no longer reasonably be linked to a person.",
"""Methods include removing direct identifiers, generalising dates and locations, and adding noise. Risk of **re-identification** remains, especially with rich data or linkage to other datasets, as researchers including [Arvind Narayanan](/researchers/arvind-narayanan/) showed. Legal standards differ: HIPAA's Safe Harbor and Expert Determination methods; PHIPA's definition of de-identified information. Treat de-identified data as lower risk, not zero risk."""),

T("differential-privacy", "Differential privacy", "A mathematical guarantee that the output of an analysis reveals very little about any single individual in the data.",
"""Introduced by [Cynthia Dwork](/researchers/cynthia-dwork/) and colleagues in 2006, differential privacy adds carefully calibrated noise so that results are nearly the same whether or not any one person is included. A parameter (epsilon) sets the trade-off between privacy and accuracy. It is used in official statistics and can be applied when training models."""),

T("drift", "Drift (data and model)", "Changes over time that make a model's training data or assumptions no longer match the real world.",
"""**Data drift** is a change in the inputs (new patient populations, new devices, new customer behaviour). **Concept drift** is a change in the relationship between inputs and outcomes. Either can quietly degrade performance. [Monitoring](/healthcare/post-market-monitoring/) inputs, outputs and outcomes is the defence."""),

T("explainability", "Explainability", "The ability to give a meaningful account of how an AI system reached an output.",
"""Explanations can be **global** (how the model works overall) or **local** (why this decision for this person). Techniques include feature-importance methods such as SHAP and LIME, counterfactual explanations ("you would have been approved if..."), and inherently interpretable models. Laws often require explanations of automated decisions (Quebec, the GDPR, Canada's [Directive](/frameworks/canada-directive-adm/)). A good test: can the affected person use the explanation to understand and challenge the decision?"""),

T("fairness-metrics", "Fairness metrics", "Quantitative measures for comparing a model's outcomes or errors across groups.",
"""Common metrics include **demographic parity** (similar rates of positive outcomes), **equalised odds** (similar true and false positive rates) and **predictive parity** (similar precision). These can be mathematically incompatible when base rates differ, so choosing a metric is a value judgment that should be documented and tied to the harm you care most about. Tools such as [Fairlearn](/tools/fairlearn/) compute them."""),

T("federated-learning", "Federated learning", "Training a model across several data holders without moving the raw data to one place.",
"""Each site trains on its own data and shares only model updates, which are combined centrally. It is attractive for hospitals and banks that cannot pool records. It reduces but does not eliminate privacy risk (updates can leak information), so it is often combined with [differential privacy](/glossary/differential-privacy/) or secure aggregation."""),

T("fine-tuning", "Fine-tuning", "Further training a pre-trained model on a smaller, specific dataset to adapt it to a task or style.",
"""Fine-tuning changes model weights, unlike prompting or [retrieval-augmented generation](/glossary/retrieval-augmented-generation/). Under the EU AI Act, substantially modifying a model can make the modifier a provider with its own obligations. Fine-tuning data needs the same scrutiny as training data: lawful basis, quality, bias and security."""),

T("foundation-model", "Foundation model", "A large model trained on broad data that can be adapted to many tasks.",
"""The term was popularised by Stanford researchers including [Percy Liang](/researchers/percy-liang/) in 2021. Large language models and image generators are examples. Because many applications are built on a few foundation models, their flaws and biases can spread widely, which is why regulators impose duties on their providers. The EU uses the legal term [general-purpose AI model](/frameworks/eu-ai-act-gpai/)."""),

T("frontier-model", "Frontier model", "The most capable general-purpose AI models at a given time, often defined by training compute.",
"""Laws use compute thresholds as a proxy for capability: 10^25 operations for the EU's systemic-risk presumption; 10^26 for California's TFAIA, New York's [RAISE Act](/watch/new-york-raise-act-final/) and Korea's added safety duties. Thresholds are imperfect, since efficiency improvements let smaller models do more."""),

T("general-purpose-ai", "General-purpose AI (GPAI)", "AI models or systems that can perform a wide range of distinct tasks and be integrated into many applications.",
"""The EU AI Act regulates **GPAI models** (such as large language models) separately from AI systems, with documentation, copyright and transparency duties, and extra duties for those with systemic risk. See [EU AI Act: GPAI](/frameworks/eu-ai-act-gpai/)."""),

T("guardrails", "Guardrails", "Technical and procedural controls that constrain what an AI system can do or say.",
"""Examples include input and output filters, topic restrictions, refusal policies, retrieval limits, permission scopes for agents, rate limits and human approval steps. Guardrails reduce risk but can be bypassed (for example through prompt injection), so they must be tested, not assumed. See [red teaming](/guides/red-teaming-basics/)."""),

T("hallucination", "Hallucination (confabulation)", "When a generative AI system produces confident but false or unsupported content.",
"""Language models generate plausible text, not verified facts. They can invent citations, cases, statistics or policies. NIST calls this **confabulation**. Real consequences include lawyers sanctioned for citing invented cases (see [fake citations](/risks/fake-legal-citations/)) and an airline held liable for its chatbot's wrong policy ([Air Canada](/risks/air-canada-chatbot/)). Mitigations: retrieval from trusted sources, citation checking, constrained outputs, human review and testing against known answers."""),

T("high-impact-ai", "High-impact AI", "A legal category for AI used in areas where it can significantly affect life, safety or rights.",
"""Korea's [AI Basic Act](/world/south-korea/) uses "high-impact AI" for systems in areas such as health care, energy, hiring, lending and public services. US federal agency policy uses "high-impact AI" for uses that warrant minimum risk practices. The EU's equivalent term is [high-risk](/frameworks/eu-ai-act-high-risk/)."""),

T("human-oversight", "Human oversight (human in the loop)", "Arrangements that let competent people monitor, understand, intervene in and override an AI system.",
"""Oversight comes in degrees: **human in the loop** (a person approves each decision), **on the loop** (a person monitors and can intervene) and **in command** (a person decides whether and how to use the system at all). Effective oversight requires authority, time, training and information, and awareness of [automation bias](/glossary/automation-bias/). The EU AI Act's Article 14 sets requirements for high-risk systems."""),

T("large-language-model", "Large language model (LLM)", "A neural network trained on vast amounts of text to predict and generate language.",
"""Most LLMs use the [Transformer](/glossary/transformer/) architecture. After pre-training, they are usually fine-tuned with human feedback to follow instructions. They are powerful at drafting, summarising, translating and coding, but can [hallucinate](/glossary/hallucination/), reflect biases in their data, and be manipulated through [prompt injection](/glossary/prompt-injection/)."""),

T("model-card", "Model card", "A short document describing a model's intended use, performance across groups, limitations and ethical considerations.",
"""Proposed by [Margaret Mitchell](/researchers/margaret-mitchell/) and colleagues in 2019. A good model card states what the model is for and not for, how it was evaluated (with results broken down by relevant groups), known limitations and recommendations. Model cards support the technical documentation and transparency duties in modern AI laws. Ask vendors for one."""),

T("prompt-injection", "Prompt injection", "An attack in which crafted input causes an AI system to ignore its instructions or take unintended actions.",
"""**Direct** injection comes from the user ("ignore previous instructions..."). **Indirect** injection hides instructions in content the system reads, such as a web page, email or document. It is the top risk in the [OWASP LLM Top 10](/frameworks/owasp-llm-top-10/) and especially dangerous for [agents](/glossary/ai-agent/) that can act. There is no complete fix; defence relies on limiting permissions, separating trusted and untrusted content, and testing."""),

T("red-teaming", "Red teaming", "Structured adversarial testing to find failures, vulnerabilities and harms before others do.",
"""Borrowed from security practice, AI red teaming probes systems for harmful outputs, data leakage, bias, jailbreaks and misuse. It is required for systemic-risk models under the EU AI Act and recommended by NIST. See our [basics guide](/guides/red-teaming-basics/)."""),

T("retrieval-augmented-generation", "Retrieval-augmented generation (RAG)", "Having a language model answer using documents retrieved from a chosen source at query time.",
"""RAG grounds answers in your own content (policies, manuals, records) and can cite sources, which reduces but does not eliminate [hallucination](/glossary/hallucination/). Risks include retrieving the wrong or outdated document, exposing documents a user should not see, and indirect [prompt injection](/glossary/prompt-injection/) through retrieved content."""),

T("software-as-a-medical-device", "Software as a medical device (SaMD)", "Software intended for medical purposes that performs them without being part of a hardware medical device.",
"""Defined by the [IMDRF](/healthcare/imdrf-samd/). Examples include software that analyses images to detect disease or calculates treatment doses. SaMD is regulated by device authorities such as [Health Canada](/healthcare/health-canada-mlmd/) and the [FDA](/healthcare/fda-ai-enabled-devices/)."""),

T("synthetic-data", "Synthetic data", "Artificially generated data that mimics the statistical properties of real data.",
"""Used to train or test models when real data is scarce or sensitive. It can reduce privacy risk but may still leak information about real records, and it can carry or exaggerate the biases of the data it was generated from. Validate it before relying on it."""),

T("transformer", "Transformer", "The neural network architecture, introduced in 2017, behind most modern language and multimodal models.",
"""Introduced in "Attention Is All You Need" (Vaswani et al., 2017), co-authored by [Aidan Gomez](/researchers/aidan-gomez/) among others. Its **self-attention** mechanism lets the model weigh relationships between all parts of an input at once, and it trains efficiently at scale."""),

T("watermarking", "Watermarking", "Embedding a hidden, machine-detectable signal in content to show it was generated by AI.",
"""Watermarks can be placed in images, audio, video or text. They help detection but can sometimes be removed or forged, so regulators expect them to be combined with other methods such as signed provenance metadata ([C2PA](/frameworks/c2pa-content-credentials/)). The EU's 2026 [transparency code](/watch/eu-transparency-code/) expects layered marking."""),
]
