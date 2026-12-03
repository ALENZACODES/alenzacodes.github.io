SECTION = {
    "key": "tools", "title": "Assurance tool directory",
    "summary": "Open-source tools for testing, evaluating and monitoring AI systems: what each does, who it suits, and data-handling notes.",
    "groups": ["Evaluation and red teaming", "Fairness and explainability", "Monitoring, privacy and provenance"],
    "intro": """
A short, curated list of **open-source** tools for AI assurance. For each we note the purpose, intended users, data-handling considerations and whether we have used it in our own work. **"Not independently tested by us" means exactly that**: we describe the tool from its documentation. Open-source tools are free to use; check each repository for its licence and current status.
""",
}

def X(slug, title, group, summary, purpose, users, data, tested, url, **kw):
    body = f"""
| | |
|---|---|
| **Purpose** | {purpose} |
| **Best for** | {users} |
| **Data handling** | {data} |
| **Our use** | {tested} |
| **Cost** | Free and open source (check the repository for the licence) |

{kw.pop('more', '')}
"""
    return dict(slug=slug, title=title, group=group, tag="Tool", summary=summary, body=body, sources=[("Official site or repository", url)], **kw)

NT = "Not independently tested by us; described from its documentation."

PAGES = [
X("inspect", "Inspect (UK AI Security Institute)", "Evaluation and red teaming",
  "A framework from the UK AI Security Institute for building and running evaluations of large language models.",
  "Write evaluations as code: datasets, prompts (solvers) and scoring, including tool use and agent tasks. Includes a log viewer for reviewing every sample.",
  "Teams that want reproducible, versioned evaluations of LLM applications or models.",
  "Runs locally; data goes only to the model providers you configure.", NT, "https://inspect.aisi.org.uk/",
  more="Built by a government safety institute and used for frontier model evaluations, which makes it a credible base for public-sector test plans."),
X("garak", "garak (NVIDIA)", "Evaluation and red teaming",
  "An LLM vulnerability scanner that probes models for jailbreaks, prompt injection, data leakage, toxicity and hallucination.",
  "Automated probing with a large library of attack prompts and detectors, producing a report of failures.",
  "Security teams scanning a model or endpoint before release.",
  "Runs locally against the model endpoint you point it at.", NT, "https://github.com/NVIDIA/garak"),
X("promptfoo", "promptfoo", "Evaluation and red teaming",
  "A command-line and CI tool for testing prompts, RAG pipelines and agents, including automated red-teaming.",
  "Define test cases and assertions in configuration, compare models or prompts side by side, and generate adversarial tests.",
  "Developers who want AI tests in their continuous integration pipeline.",
  "Runs locally; optional hosted features exist, so check settings if data is sensitive.", NT, "https://www.promptfoo.dev/"),
X("pyrit", "PyRIT (Microsoft)", "Evaluation and red teaming",
  "Microsoft's Python Risk Identification Tool for automating red-teaming of generative AI systems.",
  "Orchestrates multi-turn attacks, converts prompts (encodings, translations) and scores responses.",
  "Red teams running larger or multi-turn adversarial campaigns.",
  "Runs locally against configured targets.", NT, "https://github.com/Azure/PyRIT"),
X("lm-evaluation-harness", "LM Evaluation Harness (EleutherAI)", "Evaluation and red teaming",
  "A widely used framework for benchmarking language models on hundreds of standard tasks.",
  "Runs academic benchmarks consistently across models, which makes comparisons reproducible.",
  "Comparing candidate models before selection.",
  "Runs locally; downloads public benchmark datasets.", NT, "https://github.com/EleutherAI/lm-evaluation-harness"),
X("giskard", "Giskard", "Evaluation and red teaming",
  "An open-source library for scanning ML models and LLM applications for performance, bias and security issues.",
  "Automated scans that suggest test cases, with a test suite you can rerun.",
  "Data science teams adding quality and risk checks to model development.",
  "The open-source library runs locally; a separate commercial hub exists.", NT, "https://github.com/Giskard-AI/giskard"),
X("fairlearn", "Fairlearn", "Fairness and explainability",
  "A Python toolkit to assess and mitigate unfairness in machine learning models.",
  "Computes fairness metrics by group (selection rate, error rates) and offers mitigation algorithms.",
  "Teams assessing classification or regression models used in decisions about people.",
  "Runs locally on your data.", NT, "https://fairlearn.org/",
  more="See [fairness metrics](/glossary/fairness-metrics/) for how to choose what to measure."),
X("aif360", "AI Fairness 360 (IBM)", "Fairness and explainability",
  "IBM's open-source toolkit of fairness metrics and bias mitigation algorithms, now under the Linux Foundation AI & Data.",
  "Dozens of fairness metrics and pre-, in- and post-processing mitigation methods, with tutorials.",
  "Teams comparing several bias mitigation approaches.",
  "Runs locally on your data.", NT, "https://github.com/Trusted-AI/AIF360"),
X("shap", "SHAP", "Fairness and explainability",
  "A widely used library for explaining individual predictions of machine learning models using Shapley values.",
  "Shows how much each feature contributed to a prediction, locally and globally.",
  "Explaining tabular models (credit, risk scores) to reviewers and affected people.",
  "Runs locally.", NT, "https://github.com/shap/shap",
  more="Explanations describe the model, not the world: a feature's importance is not proof that it causes the outcome. See [explainability](/glossary/explainability/)."),
X("evidently", "Evidently", "Monitoring, privacy and provenance",
  "An open-source library for evaluating and monitoring data and ML models in production, including drift detection.",
  "Reports and test suites for data drift, data quality and model performance, plus LLM evaluation features.",
  "Teams setting up [post-deployment monitoring](/healthcare/post-market-monitoring/).",
  "The library runs locally; a hosted platform is separate.", NT, "https://github.com/evidentlyai/evidently"),
X("presidio", "Presidio (Microsoft)", "Monitoring, privacy and provenance",
  "A toolkit for detecting and anonymising personal information in text and images.",
  "Recognises entities such as names, phone numbers and ID numbers, and redacts or replaces them.",
  "Cleaning logs, prompts or documents before they reach an AI system or a test set.",
  "Runs locally. Detection is never perfect, so treat output as reduced-risk, not anonymous.", NT, "https://github.com/microsoft/presidio"),
X("c2pa-tools", "C2PA open-source tools", "Monitoring, privacy and provenance",
  "Libraries and command-line tools from the Content Authenticity Initiative for reading and writing C2PA Content Credentials.",
  "Inspect, create and verify signed provenance manifests on images and other media.",
  "Publishers and AI providers implementing [content provenance](/frameworks/c2pa-content-credentials/).",
  "Runs locally.", NT, "https://opensource.contentauthenticity.org/"),
]
