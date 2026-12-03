SECTION = {
    "key": "procurement", "title": "Procurement",
    "summary": "How governments buy AI, where to find opportunities, and live listings of open Canadian AI-related tenders.",
    "intro": """
For suppliers and public buyers alike: how AI is bought in Canada and the US, and where the opportunities are. Our [Tender Watch](/procurement/tender-watch/) lists open AI-related CanadaBuys notices and refreshes weekly.

These pages are general information. Each solicitation's own documents and amendments govern eligibility, deadlines and requirements.
""",
}

def Q(slug, title, summary, body, sources):
    return dict(slug=slug, title=title, tag="Procurement", summary=summary, body=body, sources=sources)

PAGES = [
Q("innovative-solutions-canada", "Innovative Solutions Canada (ISC) explained", "How the federal government buys R&D from small Canadian businesses through challenges and testing streams.",
"""
**Innovative Solutions Canada** is the federal program through which departments act as first customers for Canadian innovation.

## Two main streams

- **Challenge stream.** A department publishes a problem it needs solved. Small businesses propose solutions. Winners can receive **Phase 1** contracts to prove feasibility and, if successful, **Phase 2** contracts to develop a prototype. Maximum values and durations are set in each challenge notice. Challenges are published as solicitations on CanadaBuys, often with an "ISC" reference number.
- **Testing stream.** Government departments test late-stage innovations in real operational settings.

## Eligibility, in general terms

Applicants are generally Canadian, for-profit small businesses with a limited number of employees and a significant share of R&D activity and staff in Canada. **The exact criteria are in each challenge's documents; read them carefully.**

## Tips for a strong proposal

1. **Answer the challenge as written.** Map every mandatory criterion to a specific part of your proposal.
2. **Read every amendment and Q&A.** Amendments can change closing dates and requirements.
3. **Show technical feasibility with evidence**: a working prototype, data, or published results.
4. **Be precise about what Phase 1 will prove** and how you will measure it.
5. **Budget honestly** and match the cost categories the solicitation allows.
6. **Submit early.** Portals and file formats cause last-minute failures.

AI governance itself has been the subject of ISC challenges; see current listings in our [Tender Watch](/procurement/tender-watch/).
""", [("Innovative Solutions Canada","https://ised-isde.canada.ca/site/innovative-solutions-canada/en"),("CanadaBuys","https://canadabuys.canada.ca/")]),

Q("ai-source-list", "The federal Artificial Intelligence Source List", "Canada's pre-qualified list of AI suppliers, and why qualifying on it matters.",
"""
Public Services and Procurement Canada (PSPC) maintains an **Artificial Intelligence Source List**: suppliers pre-qualified to provide AI services, solutions and products to the federal government. Departments can then run faster, competitive procurements among qualified suppliers.

## Why it matters

Many federal AI requirements are competed among Source List suppliers. A supplier not on the list may simply not be invited.

## How to qualify

PSPC runs an **Invitation to Qualify (ITQ)**, published on CanadaBuys, with periodic refreshes. Suppliers submit responses demonstrating their AI capabilities and experience against the criteria in the ITQ documents. As of our latest Tender Watch check, an ITQ notice for the AI Source List remained open; note that its published closing date is not necessarily the deadline for each qualification round, so read the ITQ's own instructions.

## Practical steps

1. Read the full ITQ, including the capability categories and evidence required.
2. Assemble evidence of delivered AI work (case studies, references, public projects).
3. Make sure your company registration and security requirements are in order.
""", [("CanadaBuys","https://canadabuys.canada.ca/"),("PSPC: Buying and selling","https://www.tpsgc-pwgsc.gc.ca/app-acq/index-eng.html")]),

Q("selling-ai-to-government", "Selling AI to government responsibly", "What public buyers must ask of AI suppliers, so suppliers can prepare the answers before the tender.",
"""
Public bodies buying AI must meet their own obligations, and they pass many of them to suppliers. In Canada, the [Directive on Automated Decision-Making](/frameworks/canada-directive-adm/) and the [generative AI guide](/frameworks/canada-genai-guide/) shape what federal buyers need. Expect to be asked:

- **Documentation:** what the system does, its training data, performance and limits (a [model card](/glossary/model-card/) helps).
- **Support for the AIA:** information the department needs to complete its Algorithmic Impact Assessment.
- **Testing:** evidence of testing for bias and unintended outcomes, and the ability to support peer review at higher impact levels.
- **Explanation:** how decisions or outputs can be explained to affected people.
- **Data:** residency, security classification, retention, and no secondary use.
- **Official languages and accessibility:** performance in English and French, and accessibility of interfaces.
- **Monitoring and change:** how updates are controlled, and what logs the department gets.
- **Exit:** how data and knowledge are returned at contract end.

Suppliers who prepare these answers in advance, with evidence, stand out. Our [method](/method/) produces exactly this kind of evidence.
""", [("TBS: Responsible use of AI in government","https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai.html")]),

Q("us-federal-opportunities", "US federal AI opportunities: SAM.gov and SBIR", "How Canadian and US firms can find US federal AI work, and the basics of SBIR and STTR.",
"""
## SAM.gov

The **System for Award Management** is where US federal contract opportunities are published and where suppliers must register to receive federal awards. Search by keywords and NAICS codes (for example 541511, 541512, 541715).

## SBIR and STTR

The **Small Business Innovation Research (SBIR)** and **Small Business Technology Transfer (STTR)** programs fund R&D by US small businesses in phases: Phase I (feasibility), Phase II (development) and Phase III (commercialisation, without SBIR funds). Eligibility generally requires the business to be majority owned and controlled by US citizens or permanent residents and to perform the work in the US, so **Canadian companies typically need a qualifying US entity** to compete. Several agencies, including defence, have run AI governance and assurance topics.

## OMB rules on federal AI buying

OMB memorandum M-25-22 sets requirements for how US agencies acquire AI, including contract terms on data rights, testing and transparency. Suppliers should read it before bidding.

Check eligibility rules with each program before investing in a bid.
""", [("SAM.gov","https://sam.gov/"),("SBIR.gov","https://www.sbir.gov/")]),
]
