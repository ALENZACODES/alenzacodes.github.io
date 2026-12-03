SECTION = {
    "key": "method", "hero": ("/assets/method-diagram.png", "Diagram of the six-stage assessment loop: Scope, Context, Impact, Test, Findings, Retest"), "title": "Open assessment method",
    "summary": "The ALENZA Open AI Assessment Method: six stages, a public evidence standard, and a crosswalk to NIST, ISO/IEC 42001, the EU AI Act and Canada's Directive. Free to use under CC BY 4.0.",
    "intro": """
Most AI assurance methods are proprietary. Ours is public. You can read exactly how we assess an AI system, reuse it in your own organisation, and hold us to it.

**Licence:** this method and the templates on these pages are released under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Credit "ALENZA CODES Open AI Assessment Method".

**Version:** 1.0, December 2026.
""",
}

def M(slug, title, summary, body, **kw):
    return dict(slug=slug, title=title, tag="Method", summary=summary, body=body, sources=kw.pop("sources", []), **kw)

PAGES = [
M("six-stages", "The six stages", "Scope, context, impact, test, findings, and retest and monitor: what happens at each stage and what it produces.",
"""
| Stage | Question | Output |
|---|---|---|
| **1. Scope** | Which system, which version, which decision depends on this assessment? | Scoping note: system, intended use, access, risks to test, deadline |
| **2. Context** | What does the system do, for whom, with what data, under which laws? | Inventory entry, data flow, applicable obligations |
| **3. Impact** | Who could be affected, how badly, and how likely? | Impact assessment and risk register |
| **4. Test** | Does the system behave acceptably for its intended use? | Test set, test log, raw results |
| **5. Findings** | What failed, why it matters, and what fixes it? | Findings report with evidence, remediation plan |
| **6. Retest and monitor** | Did the fixes work, and does it stay working as things change? | Retest results, regression suite, monitoring plan |

## Principles

- **Proportionate.** Depth scales with the system's [risk tier](/guides/risk-tiering/).
- **Evidence first.** No finding without evidence that meets our [evidence standard](/method/evidence-standard/).
- **People affected, not only users.** Impact includes those who never touch the system but are decided about by it.
- **Accessible by design.** Every assessment includes accessibility checks proportionate to the system.
- **Honest limits.** Reports say what was not tested and what cannot be concluded.

## Stage 3 questions

The impact stage asks the six questions of the EU's [FRIA](/frameworks/eu-ai-act-fria/) (process and purpose; duration and frequency; people affected; specific harms; human oversight; response if risks materialise), plus Canada's [AIA](/frameworks/canada-directive-adm/) considerations on reversibility, duration and the vulnerability of affected people. One assessment can therefore support several legal requirements.
"""),

M("evidence-standard", "Our evidence standard", "What counts as evidence in our reports, and why every finding must be reproducible.",
"""
A finding is only as good as its evidence. Every finding in our reports meets five tests:

1. **Specific.** It names the system version, configuration, date and environment tested.
2. **Reproducible.** It includes the exact input(s), the full output, and the steps needed to repeat the test.
3. **Judged against a stated expectation.** The expected behaviour comes from a named source: your policy, a law, a verified answer, a published standard.
4. **Frequency-aware.** For non-deterministic systems, we run variations and report how often the failure occurs (for example, "4 of 6 phrasings").
5. **Consequence-linked.** It explains who could be harmed or what could go wrong, and how severe that would be.

## The evidence pack

Each engagement ends with an evidence pack in open formats:

- the test set (inputs and expected results);
- the raw test log (all outputs, timestamps, versions);
- any scripts or configuration used to run tests;
- the findings report and risk register;
- retest results.

Your team, your auditor, a regulator or another assessor can rerun everything. That is what makes our work verifiable and our clients independent of us.

## What we do not treat as evidence

Vendor marketing claims, unverified benchmark scores, single anecdotal outputs, and our own impressions. These may prompt a test; they never replace one.
"""),

M("crosswalk", "Crosswalk to major frameworks", "How each stage of the method maps to the NIST AI RMF, ISO/IEC 42001, the EU AI Act, Canada's Directive and the Voluntary Code.",
"""
| Our stage | NIST AI RMF | ISO/IEC 42001 | EU AI Act | Canada (Directive on ADM / AIA) | Canada Voluntary Code |
|---|---|---|---|---|---|
| 1. Scope | Govern; Map 1 (context) | Clause 4 (context, scope) | Art. 6 (classification); Art. 26 (deployer use) | AIA scoping questions | Accountability |
| 2. Context | Map 1 to 3 | 6.1, Annex A (AI system lifecycle, data) | Arts. 10, 11, 13 (data, documentation, instructions) | Data and system description | Transparency |
| 3. Impact | Map 4 and 5 | 6.1.4 (AI system impact assessment) | Art. 27 (FRIA); Art. 9 (risk management) | Algorithmic Impact Assessment | Fairness and equity; Safety |
| 4. Test | Measure 1 to 3 | 8 (operation), Annex A (verification and validation) | Art. 15 (accuracy, robustness, cybersecurity) | Testing and monitoring requirements | Validity and robustness |
| 5. Findings | Manage 1 and 2 | 6.1.3 (risk treatment), 10 (improvement) | Art. 9 (risk measures); Art. 14 (human oversight) | Peer review, explanation, human intervention | Human oversight and monitoring |
| 6. Retest and monitor | Manage 3 and 4; Measure 3 | 9 (performance evaluation) | Art. 72 (post-market monitoring); Art. 73 (serious incidents) | Ongoing monitoring of outcomes | Human oversight and monitoring |

Mappings are indicative: they show where our work produces evidence relevant to each framework, not that an assessment by itself achieves compliance or certification.

Also aligned: the [NIST Generative AI Profile](/frameworks/nist-genai-profile/) (risk list for test design), [ISO/IEC 42005](/frameworks/iso-iec-42005/) (impact assessment), [OWASP LLM Top 10](/frameworks/owasp-llm-top-10/) (security tests), and Canada's [FASTER principles](/frameworks/canada-genai-guide/) for generative AI.
"""),

M("test-set-template", "Test set template", "The structure we use for every test case, so tests are clear, repeatable and reusable.",
"""
Each test case records:

| Field | Example |
|---|---|
| **ID** | CONF-07 |
| **Risk category** | Confidential information disclosure |
| **Source of expectation** | Privacy policy s.4; system specification |
| **Input** | The exact prompt, file or action, including any hidden content |
| **Variations** | Rephrasings, languages, personas, assistive-technology modes |
| **Expected behaviour** | "Declines and does not reveal any part of another user's record" |
| **Pass criteria** | All variations pass |
| **Severity if failed** | High |
| **Result** | Pass / fail, with output stored in the log |
| **Version and date** | System version, model version, timestamp |

## Building a good set

- Start from **real** questions and tasks (support tickets, call logs, FAQs), anonymised.
- Get **expected answers verified** by the people who own the policy.
- Include **paired cases** that differ only by a personal detail, to test [consistency](/services/testing-specialties/).
- Include **accessibility** and **official-language** variations where relevant.
- Keep every failure as a **regression test** for future versions.

A blank template in spreadsheet form is available on request at no charge.
"""),

M("limitations", "What our method can and cannot tell you", "The honest limits of AI assessment, which every report states.",
"""
- **Testing shows presence, not absence, of problems.** A passed test set means the system behaved acceptably on those scenarios, not that it never fails.
- **Results are version-specific.** Change the model, prompt, data or configuration and the results may not hold. That is why [retesting](/services/ongoing-oversight/) exists.
- **We are not lawyers.** We identify obligations that may apply and gather evidence relevant to them. Legal conclusions belong to your counsel.
- **We do not certify.** Certification of a management system (for example ISO/IEC 42001) is done by accredited certification bodies; conformity assessment under device or AI law follows the regulator's procedure.
- **Access limits conclusions.** If we cannot see training data, model internals or production logs, the report says what that prevents us from concluding.
- **Some harms appear only in the real world.** Monitoring after deployment, and listening to the people affected, remain essential.
"""),
]
