SECTION = {
    "key": "sources", "title": "Sources we follow",
    "summary": "A curated directory of about a hundred official, research and industry sources for keeping up with AI law, research, tools and tenders.",
    "intro": """
These are the sources we read to keep this site current, grouped by type. Listing a source is not an endorsement, and implies no partnership or affiliation. **For legal claims, always go to the primary source** (legislation, regulator, official journal); news and analysis are for orientation. Some sources are paywalled or in languages other than English.
""",
}

def S(slug, title, summary, items, tip):
    rows = "\n".join(f"| [{n}]({u}) | {d} |" for n, u, d in items)
    body = f"""
{tip}

| Source | Why it is useful |
|---|---|
{rows}
"""
    return dict(slug=slug, title=title, tag="Directory", summary=summary, body=body, sources=[])

PAGES = [
S("global-policy", "Global AI policy and governance", "International organisations and research centres tracking AI governance across countries.", [
 ("OECD.AI Policy Observatory","https://oecd.ai/","Country policies, comparisons, incident monitor"),
 ("UNESCO: Artificial intelligence","https://www.unesco.org/en/artificial-intelligence","AI ethics recommendation, readiness assessments"),
 ("United Nations: Global Digital Compact","https://www.un.org/global-digital-compact/en","Scientific panel and Global Dialogue on AI Governance"),
 ("ITU AI for Good","https://aiforgood.itu.int/","Applications, standards and events"),
 ("Council of Europe: AI","https://www.coe.int/en/web/artificial-intelligence","The Framework Convention and human rights work"),
 ("Global Partnership on AI","https://gpai.ai/","Multistakeholder responsible-AI projects"),
 ("World Economic Forum: AI","https://www.weforum.org/topics/artificial-intelligence-and-robotics/","Business and policy perspectives"),
 ("IAPP: AI governance","https://iapp.org/resources/topics/artificial-intelligence-1/","Professional guidance, trackers and news"),
 ("Stanford HAI","https://hai.stanford.edu/","Research, policy briefs and the AI Index"),
 ("International AI Safety Report","https://internationalaisafetyreport.org/","Scientific synthesis of frontier AI risk"),
], "Start here for cross-country comparisons. OECD.AI is the best single index of national policies."),

S("europe", "Europe: legislation, regulators and guidance", "Where to verify EU and UK rules at the source.", [
 ("European Commission: AI Act","https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai","Official explanations and implementation updates"),
 ("EUR-Lex","https://eur-lex.europa.eu/","The legal text itself; use it to verify any claim"),
 ("European AI Office","https://digital-strategy.ec.europa.eu/en/policies/ai-office","GPAI supervision, codes of practice"),
 ("European Data Protection Board","https://www.edpb.europa.eu/","GDPR opinions including on AI models"),
 ("European Data Protection Supervisor","https://www.edps.europa.eu/","AI and data protection in EU institutions"),
 ("ENISA","https://www.enisa.europa.eu/","Cybersecurity guidance including AI security"),
 ("CNIL (France)","https://www.cnil.fr/en/topics/artificial-intelligence-ai","Detailed AI and GDPR recommendations"),
 ("UK Information Commissioner's Office","https://ico.org.uk/","AI, personal data and automated decisions"),
 ("UK Department for Science, Innovation and Technology","https://www.gov.uk/government/organisations/department-for-science-innovation-and-technology","UK AI policy announcements"),
 ("UK AI Security Institute","https://www.aisi.gov.uk/","Frontier model evaluations and research"),
], "EUR-Lex and the Commission's AI Act pages should be your first stop for any EU obligation."),

S("canada-and-us", "Canada and the United States", "Federal sources for Canadian and US AI policy, legislation and enforcement.", [
 ("Government of Canada: Responsible use of AI","https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai.html","Federal directives, AIA tool, guidance"),
 ("Innovation, Science and Economic Development Canada","https://ised-isde.canada.ca/","AI strategy, programs, voluntary code"),
 ("Office of the Privacy Commissioner of Canada","https://www.priv.gc.ca/","Privacy obligations, investigations, AI guidance"),
 ("LEGISinfo","https://www.parl.ca/legisinfo/","Check whether a federal bill has actually passed"),
 ("NIST: Artificial intelligence","https://www.nist.gov/artificial-intelligence","AI RMF, measurement and evaluation"),
 ("Federal Trade Commission","https://www.ftc.gov/","AI-related enforcement and consumer protection"),
 ("Congress.gov","https://www.congress.gov/","US federal bills and their status"),
 ("Federal Register","https://www.federalregister.gov/","US rules, notices and executive orders"),
 ("US Copyright Office: AI","https://www.copyright.gov/ai/","Copyright and generative AI reports"),
 ("US Equal Employment Opportunity Commission","https://www.eeoc.gov/","Employment discrimination and automated hiring"),
], "For Canadian bills, LEGISinfo is the authority on status; news reports often get it wrong."),

S("asia-pacific-latam-africa", "Asia-Pacific, Latin America and Africa", "Official sources for AI policy beyond Europe and North America.", [
 ("Singapore IMDA","https://www.imda.gov.sg/","AI governance frameworks and assurance"),
 ("AI Verify Foundation","https://aiverifyfoundation.sg/","AI testing and assurance resources"),
 ("Singapore PDPC","https://www.pdpc.gov.sg/","Personal data and AI guidelines"),
 ("Japan METI: AI","https://www.meti.go.jp/english/policy/mono_info_service/information_economy/artificial_intelligence/","AI Guidelines for Business"),
 ("Korea Ministry of Science and ICT","https://www.msit.go.kr/eng/","AI Basic Act implementation"),
 ("Cyberspace Administration of China","https://www.cac.gov.cn/","Chinese AI rules (mostly in Chinese)"),
 ("IndiaAI","https://indiaai.gov.in/","India's AI mission and policy"),
 ("Australia: Department of Industry, Science and Resources","https://www.industry.gov.au/science-technology-and-innovation/technology/artificial-intelligence","National AI plan and safety standard"),
 ("Brazil ANPD","https://www.gov.br/anpd/","Data protection and AI (mostly in Portuguese)"),
 ("African Union","https://au.int/","Continental AI strategy and digital policy"),
], "Translation tools help with Chinese, Korean and Portuguese primary sources, but verify key terms with a fluent reader."),

S("research", "Research papers and scientific developments", "Where new AI research appears first, and how to find it.", [
 ("arXiv: Artificial Intelligence","https://arxiv.org/list/cs.AI/recent","New preprints (not peer reviewed)"),
 ("arXiv: Computers and Society","https://arxiv.org/list/cs.CY/recent","Governance, ethics and policy preprints"),
 ("OpenReview","https://openreview.net/","Conference submissions and public reviews"),
 ("Semantic Scholar","https://www.semanticscholar.org/","Research discovery and citations"),
 ("Google Scholar","https://scholar.google.com/","Academic search and alerts"),
 ("Hugging Face Papers","https://huggingface.co/papers","Trending papers with discussion"),
 ("NeurIPS","https://neurips.cc/","Major machine learning conference"),
 ("ICML","https://icml.cc/","Machine learning research"),
 ("ICLR","https://iclr.cc/","Deep and representation learning"),
 ("ACL Anthology","https://aclanthology.org/","Language and NLP research"),
 ("ACM FAccT","https://facctconference.org/","Fairness, accountability and transparency research"),
 ("Nature Machine Intelligence","https://www.nature.com/natmachintell/","Research and commentary (some paywalled)"),
], "A preprint is not peer-reviewed. Check whether it was later published, and how others received it, before citing it as settled."),

S("labs-and-companies", "AI labs, models and product announcements", "Official announcement pages of major AI developers.", [
 ("OpenAI News","https://openai.com/news/","Model releases, research, policy"),
 ("Anthropic News","https://www.anthropic.com/news","Claude updates, safety research"),
 ("Google DeepMind","https://deepmind.google/","Models and scientific applications"),
 ("Microsoft Research","https://www.microsoft.com/en-us/research/","AI systems research"),
 ("Meta AI","https://ai.meta.com/","Open models and research"),
 ("Mistral AI","https://mistral.ai/news","European models and products"),
 ("Cohere","https://cohere.com/blog","Canadian enterprise language models"),
 ("Allen Institute for AI (Ai2)","https://allenai.org/","Open research, models and tools"),
 ("NVIDIA Technical Blog","https://developer.nvidia.com/blog/","Infrastructure and deployment"),
 ("IBM Research: AI","https://research.ibm.com/artificial-intelligence","Granite models and trustworthy AI research"),
 ("AMD AI","https://www.amd.com/en/solutions/ai.html","AI hardware and open software (ROCm)"),
], "Company announcements describe capabilities as the company sees them. Look for independent evaluations before relying on claims."),

S("news-and-analysis", "AI news and analysis", "Journalism and newsletters that explain AI developments and their implications.", [
 ("MIT Technology Review: AI","https://www.technologyreview.com/topic/artificial-intelligence/","Developments and implications"),
 ("Reuters: Technology","https://www.reuters.com/technology/","Business, policy and technology reporting"),
 ("TechCrunch: AI","https://techcrunch.com/category/artificial-intelligence/","Start-ups, funding and products"),
 ("WIRED: AI","https://www.wired.com/tag/artificial-intelligence/","Business, culture and security"),
 ("The Markup","https://themarkup.org/","Investigations of algorithms in public life"),
 ("The Batch (DeepLearning.AI)","https://www.deeplearning.ai/the-batch/","Accessible weekly AI news"),
 ("Import AI","https://importai.substack.com/","Research developments and policy"),
 ("One Useful Thing","https://www.oneusefulthing.org/","Practical AI use in organisations"),
 ("Simon Willison's Weblog","https://simonwillison.net/","Hands-on analysis, including prompt injection"),
 ("Michael Geist","https://www.michaelgeist.ca/","Canadian technology law and policy"),
], "For Canadian policy, Michael Geist's blog and the IAPP are reliable starting points."),

S("safety-and-evaluation", "AI safety, security and evaluation", "Databases, frameworks and research groups on AI risks, incidents and testing.", [
 ("OWASP GenAI Security Project","https://genai.owasp.org/","LLM application security risks"),
 ("MITRE ATLAS","https://atlas.mitre.org/","Adversary tactics against AI"),
 ("AI Incident Database","https://incidentdatabase.ai/","Reported AI incidents and failures"),
 ("MIT AI Risk Repository","https://airisk.mit.edu/","Structured catalogue of AI risks"),
 ("METR","https://metr.org/","Evaluations of dangerous capabilities"),
 ("Apollo Research","https://www.apolloresearch.ai/","Evaluations of deceptive behaviour"),
 ("AVID (AI Vulnerability Database)","https://avidml.org/","AI vulnerabilities and failures"),
 ("Artificial Analysis","https://artificialanalysis.ai/","Model quality, speed and price comparisons"),
 ("MLCommons","https://mlcommons.org/","Benchmarks including AI safety benchmarks"),
 ("Epoch AI","https://epoch.ai/","Data on AI progress, compute and capabilities"),
], "The AI Incident Database and the MIT AI Risk Repository are excellent for the 'what could go wrong' step of an impact assessment."),

S("engineering-and-learning", "Practical engineering and learning", "Resources for building, evaluating and operating AI systems well.", [
 ("Full Stack Deep Learning","https://fullstackdeeplearning.com/","Building and deploying AI applications"),
 ("Made With ML","https://madewithml.com/","Practical ML engineering"),
 ("MLOps Community","https://mlops.community/","Operating AI in production"),
 ("Chip Huyen","https://huyenchip.com/","AI engineering and system design"),
 ("Hamel Husain","https://hamel.dev/","Applied LLM evaluation"),
 ("DeepLearning.AI","https://www.deeplearning.ai/","Courses and practical AI education"),
 ("Hugging Face Learn","https://huggingface.co/learn","Free courses on models and tools"),
 ("Product Hunt","https://www.producthunt.com/","New product launches, including AI tools"),
 ("GitHub Trending","https://github.com/trending","Emerging open-source projects"),
 ("Hacker News","https://news.ycombinator.com/","Developer discussion and launches"),
], "Hamel Husain's writing on evaluations is some of the most practical material on testing LLM applications."),

S("procurement-portals", "Public procurement portals", "Where governments publish AI tenders and contract awards.", [
 ("CanadaBuys","https://canadabuys.canada.ca/","Canadian federal tenders and awards"),
 ("Innovative Solutions Canada","https://ised-isde.canada.ca/site/innovative-solutions-canada/en","Federal R&D challenges"),
 ("Ontario Tenders Portal","https://ontariotenders.app.jaggaer.com/","Ontario public-sector opportunities"),
 ("MERX","https://www.merx.com/","Canadian public and private tenders"),
 ("SAM.gov","https://sam.gov/","US federal contracting opportunities"),
 ("SBIR.gov","https://www.sbir.gov/","US small business R&D funding"),
 ("Tenders Electronic Daily (TED)","https://ted.europa.eu/","EU public procurement notices"),
 ("UK Find a Tender","https://www.find-tender.service.gov.uk/","UK public-sector tenders"),
], "Our [Tender Watch](/procurement/tender-watch/) scans CanadaBuys automatically each week for AI-related notices."),
]
