SECTION = {
    "key": "institutes", "hero": ("/assets/innovation-hub.jpg", "Illustration: people meeting and working in a glass-roofed innovation atrium beside a historic brick building, Toronto skyline beyond"), "title": "Institutes",
    "summary": "The research institutes, safety bodies and observatories that shape AI research and policy, in Canada and worldwide.",
    "groups": ["Canada", "Government AI safety bodies", "International and civil society"],
    "intro": "Who produces the research, evaluations and data that AI policy relies on. Inclusion implies no affiliation with ALENZA CODES.",
}

def I(slug, title, group, summary, body, sources, **kw):
    return dict(slug=slug, title=title, group=group, tag=group, summary=summary, body=body, sources=sources, **kw)

PAGES = [
I("cifar-pan-canadian-ai-strategy", "CIFAR and the Pan-Canadian AI Strategy", "Canada",
"The research organisation that backed deep learning when few others would, and now coordinates Canada's national AI institutes.",
"""
**CIFAR** (originally the Canadian Institute for Advanced Research) funded Geoffrey Hinton's *Neural Computation and Adaptive Perception* program from 2004, sustaining neural network research through years when it was out of fashion. That bet is a big reason Canada became a deep learning centre.

In 2017 Canada launched the **Pan-Canadian Artificial Intelligence Strategy**, the world's first national AI strategy, with CIFAR leading its research pillar. It funds the three national institutes, [Vector](/institutes/vector-institute/), [Mila](/institutes/mila/) and [Amii](/institutes/amii/), and the **Canada CIFAR AI Chairs** program, which helps keep top researchers in Canada. CIFAR also runs programs on AI and society, and supports research for the [Canadian AI Safety Institute](/institutes/national-ai-safety-institutes/).
""", [("CIFAR: Pan-Canadian AI Strategy","https://cifar.ca/ai/")]),

I("vector-institute", "Vector Institute (Toronto)", "Canada",
"Toronto's independent AI research institute, co-founded in 2017, focused on machine learning research, talent and adoption.",
"""
The **Vector Institute** was launched in Toronto in 2017 with support from the federal and Ontario governments and industry. Its faculty and affiliates include many Canada CIFAR AI Chairs across Ontario universities, with [Geoffrey Hinton](/researchers/geoffrey-hinton/) as a founding chief scientific adviser.

Vector works on machine learning research, trains graduate students and professionals, and helps companies and hospitals adopt AI. It has a strong health AI program working with Ontario hospitals, and publishes guidance and tools on trustworthy AI, including AI safety and evaluation work.
""", [("Vector Institute","https://vectorinstitute.ai/")]),

I("mila", "Mila – Quebec Artificial Intelligence Institute", "Canada",
"Montreal's deep learning institute founded by Yoshua Bengio, one of the largest academic machine learning communities in the world.",
"""
**Mila** grew out of Yoshua Bengio's lab at the Université de Montréal and brings together researchers from Université de Montréal, McGill, Polytechnique Montréal, HEC Montréal and others. It is home to more than a thousand researchers and students.

Mila is known for deep learning research (attention, generative models, representation learning) and for its emphasis on **AI for humanity**, with programs on responsible AI, AI governance policy, and applications in health and climate. It helped shape the Montreal Declaration for Responsible AI (2018).
""", [("Mila","https://mila.quebec/en")]),

I("amii", "Amii (Alberta Machine Intelligence Institute)", "Canada",
"Edmonton's AI institute, a global centre for reinforcement learning, working closely with industry.",
"""
**Amii** is based at the University of Alberta in Edmonton, which has been a world centre for **reinforcement learning** thanks to researchers including [Richard Sutton](/researchers/richard-sutton/). Amii's fellows have contributed to game-playing AI, including computer poker and work connected to DeepMind's Edmonton office.

Amii combines research with an applied program that helps companies, especially small and medium businesses, build machine learning capacity, and runs training programs for professionals.
""", [("Amii","https://www.amii.ca/")]),

I("national-ai-safety-institutes", "National AI safety institutes", "Government AI safety bodies",
"The government bodies created since 2023 to evaluate advanced AI: Canada, the UK, the US, Japan, Korea, Singapore and others.",
"""
After the 2023 Bletchley Park summit, several governments created institutes to test advanced AI systems and develop evaluation science. They coordinate through an international network.

| Country | Body | Notes |
|---|---|---|
| Canada | **Canadian AI Safety Institute (CAISI)** | Launched November 2024 within ISED, with a research program run with CIFAR. |
| United Kingdom | **[AI Security Institute](/institutes/uk-ai-security-institute/)** | Founded 2023 as the AI Safety Institute; renamed in 2025. |
| United States | **Center for AI Standards and Innovation (CAISI)** at NIST | Reorganised from the US AI Safety Institute in 2025, focusing on standards, measurement and national security risks. |
| Japan | **Japan AI Safety Institute (J-AISI)** | Set up in 2024; the 2025 AI Basic Plan called for more staff. |
| South Korea | **AI Safety Institute** | Created under the Ministry of Science and ICT in 2024. |
| Singapore | **Digital Trust Centre** | Designated as Singapore's AI safety institute. |

The EU's [AI Office](/frameworks/eu-ai-act-gpai/) has a comparable evaluation role for general-purpose models. Several institutes publish open evaluation tools, such as the UK's [Inspect](/tools/inspect/).
""", [("Government of Canada: Canadian AI Safety Institute","https://ised-isde.canada.ca/site/ised/en/canadian-artificial-intelligence-safety-institute"),("NIST: Center for AI Standards and Innovation","https://www.nist.gov/caisi")]),

I("uk-ai-security-institute", "UK AI Security Institute", "Government AI safety bodies",
"The UK government's technical body for evaluating frontier AI risks, the best-funded of the national institutes.",
"""
Created in November 2023 as the **AI Safety Institute**, it was renamed the **AI Security Institute** in February 2025 to emphasise national security risks such as AI-enabled cyberattacks, chemical and biological misuse, and loss of control, with bias and freedom of speech explicitly outside its remit.

It runs pre-deployment evaluations of advanced models with developers' cooperation, funds external research, and publishes tools including the open-source **Inspect** evaluation framework. Whether it should get statutory powers is part of the UK's [current debate](/watch/uk-committee-ai-bill/).
""", [("AI Security Institute","https://www.aisi.gov.uk/")]),

I("stanford-hai", "Stanford HAI and the AI Index", "International and civil society",
"Stanford's Institute for Human-Centered AI, publisher of the annual AI Index report.",
"""
The **Stanford Institute for Human-Centered Artificial Intelligence (HAI)**, co-founded in 2019 by [Fei-Fei Li](/researchers/fei-fei-li/) and John Etchemendy, funds interdisciplinary research and policy work. Its **AI Index** is one of the most cited annual data sources on AI: research output, model performance, investment, compute, public opinion and legislation across countries. Stanford's Center for Research on Foundation Models, led by [Percy Liang](/researchers/percy-liang/), is closely linked.
""", [("Stanford HAI","https://hai.stanford.edu/"),("AI Index","https://hai.stanford.edu/ai-index")]),

I("alan-turing-institute", "The Alan Turing Institute", "International and civil society",
"The UK's national institute for data science and AI, with major public policy and ethics programs.",
"""
Founded in 2015 and based at the British Library in London, the **Alan Turing Institute** is the UK's national institute for data science and AI. Its public policy program produced influential guidance on AI ethics in the public sector, including with the ICO on explaining AI decisions, and it hosts the AI Standards Hub, which helps organisations engage with AI standards.
""", [("The Alan Turing Institute","https://www.turing.ac.uk/"),("AI Standards Hub","https://aistandardshub.org/")]),

I("ai-now-and-ada-lovelace", "AI Now Institute and Ada Lovelace Institute", "International and civil society",
"Two independent research institutes that study AI's social impacts and push for accountability.",
"""
- **AI Now Institute** (New York), co-founded in 2017 by [Kate Crawford](/researchers/kate-crawford/) and Meredith Whittaker, studies AI's social consequences and concentration of power in the technology industry, and publishes policy reports used by legislators and regulators.
- **Ada Lovelace Institute** (London), established in 2018 by the Nuffield Foundation, researches how data and AI affect people and society, with work on public attitudes, algorithmic accountability in the public sector, regulating AI in the UK and EU, and AI in health.
""", [("AI Now Institute","https://ainowinstitute.org/"),("Ada Lovelace Institute","https://www.adalovelaceinstitute.org/")]),

I("partnership-on-ai", "Partnership on AI", "International and civil society",
"A non-profit coalition of companies, civil society and academia that produces practical guidance on responsible AI.",
"""
Founded in 2016 by major technology companies and since broadened to more than a hundred partners, the **Partnership on AI** develops practical frameworks. Examples include its framework for responsible practices for **synthetic media**, guidance on safe foundation model deployment, and the **AI Incident Database** it helped start (now independent). See our [risk briefs](/risks/) and [sources](/sources/) for incident resources.
""", [("Partnership on AI","https://partnershiponai.org/"),("AI Incident Database","https://incidentdatabase.ai/")]),

I("oecd-ai-observatory", "OECD.AI Policy Observatory", "International and civil society",
"The OECD's platform tracking national AI policies, incidents and metrics across countries.",
"""
**OECD.AI** gathers data on national AI strategies and policies (over a thousand initiatives), AI research and investment trends, and an **AI Incidents and Hazards Monitor** built from news reports. It is a good starting point for comparing countries and is where the OECD publishes work related to the [OECD AI Principles](/frameworks/oecd-ai-principles/) and the [Hiroshima code reporting](/frameworks/g7-hiroshima-process/).
""", [("OECD.AI","https://oecd.ai/")]),
]
