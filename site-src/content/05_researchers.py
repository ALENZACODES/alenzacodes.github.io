SECTION = {
    "key": "researchers", "title": "Researchers",
    "summary": "Profiles of the researchers whose work built modern AI and shaped how we hold it accountable, with an emphasis on Canada.",
    "groups": ["Foundations of modern AI", "Accountability, safety and ethics", "Health and science", "Builders"],
    "intro": """
These profiles focus on **published work and its influence**, which is stable and verifiable. Roles and affiliations change often, so each profile links to a public biography for current details. Inclusion is editorial and implies no endorsement or relationship with ALENZA CODES. We do not use photographs of the people profiled.

Canada's outsized role is no accident: decades of public research funding through CIFAR, and institutes in Toronto, Montreal and Edmonton, trained many of the field's leaders.
""",
}

def R(slug, name, group, summary, body, wiki, **kw):
    return dict(slug=slug, title=name, group=group, tag=group, summary=summary, body=body,
                sources=[("Background (Wikipedia)", "https://en.wikipedia.org/wiki/" + wiki)] + kw.pop("more", []), **kw)

PAGES = [
R("geoffrey-hinton", "Geoffrey Hinton", "Foundations of modern AI",
"Pioneer of neural networks at the University of Toronto; Turing Award (2018) and Nobel Prize in Physics (2024).",
"""
**Known for:** making deep neural networks work.

- Co-authored the 1986 paper with David Rumelhart and Ronald Williams that popularised **backpropagation** for training multi-layer networks.
- Developed **Boltzmann machines** and, in the 2000s, **deep belief networks**, which revived interest in deep learning.
- Supervised **AlexNet** (Krizhevsky, Sutskever and Hinton, 2012) at the University of Toronto, whose win in the ImageNet competition launched the deep learning era.
- Shared the 2018 **ACM Turing Award** with Yoshua Bengio and Yann LeCun, and the 2024 **Nobel Prize in Physics** with John Hopfield for foundational discoveries enabling machine learning with artificial neural networks.

**Why he matters for governance:** In 2023 he left Google so he could speak freely about AI risks, from misinformation and job loss to loss of human control, and has become one of the most prominent voices calling for safety research and regulation.
""", "Geoffrey_Hinton", keywords=["Hinton","backpropagation","Toronto","Nobel"]),

R("yoshua-bengio", "Yoshua Bengio", "Foundations of modern AI",
"Founder of Mila in Montreal, Turing Award winner, and chair of the International AI Safety Report.",
"""
**Known for:** deep learning for language and sequences, and leadership on AI safety.

- His 2003 **neural probabilistic language model** introduced learned word embeddings for language modelling, an ancestor of today's large language models.
- His lab's 2014 work with Dzmitry Bahdanau and Kyunghyun Cho introduced the **attention mechanism** for neural machine translation, a key step towards the Transformer.
- Co-authored the original **generative adversarial networks** paper (Goodfellow et al., 2014).
- Founded **Mila**, the Quebec AI Institute, and shared the 2018 Turing Award.

**Why he matters for governance:** He chairs the [International AI Safety Report](/frameworks/international-ai-safety-report/), helped shape the Montreal Declaration for Responsible AI (2018), and in 2025 launched **LawZero**, a non-profit working on safe-by-design AI. He is among the most cited computer scientists in the world.
""", "Yoshua_Bengio", keywords=["Bengio","Mila","Montreal","AI safety"]),

R("yann-lecun", "Yann LeCun", "Foundations of modern AI",
"Inventor of convolutional neural networks and Turing Award winner, known for advocating open AI models.",
"""
**Known for:** convolutional neural networks (CNNs).

- At Bell Labs in the late 1980s and 1990s he developed **convolutional networks** trained with backpropagation, including **LeNet**, used to read handwritten digits on cheques.
- CNNs became the foundation of modern computer vision.
- Professor at New York University; founding director of Meta's Fundamental AI Research (FAIR) lab and later Meta's chief AI scientist.
- Shared the 2018 Turing Award with Hinton and Bengio.

**Why he matters for governance:** A leading advocate of **open-source AI models** and a sceptic of near-term existential-risk claims, he argues that current language models lack understanding of the physical world. In late 2025 he announced he was leaving Meta to found a start-up focused on "world models". His positions are a useful counterweight in policy debates dominated by risk framing.
""", "Yann_LeCun", keywords=["LeCun","CNN","open source"]),

R("richard-sutton", "Richard Sutton", "Foundations of modern AI",
"Founder of modern reinforcement learning, based in Alberta; 2024 Turing Award with Andrew Barto.",
"""
**Known for:** reinforcement learning (RL).

- Developed **temporal-difference learning** (1988), a core method by which agents learn to predict future rewards.
- Co-authored the standard textbook *Reinforcement Learning: An Introduction* with Andrew Barto (1998; second edition 2018).
- Professor at the University of Alberta and a leading figure at **Amii**, the Alberta Machine Intelligence Institute.
- Received the **2024 ACM Turing Award** with Barto for developing the conceptual and algorithmic foundations of RL.

His 2019 essay **"The Bitter Lesson"** argued that general methods that scale with computation beat approaches built on human knowledge, an argument often cited to explain the success of large models. RL from human feedback, used to align today's chatbots, builds on this field.
""", "Richard_S._Sutton", keywords=["Sutton","reinforcement learning","Alberta","Amii"]),

R("andrew-barto", "Andrew Barto", "Foundations of modern AI",
"Co-founder of reinforcement learning as a field and co-recipient of the 2024 Turing Award.",
"""
**Known for:** reinforcement learning.

Professor emeritus at the University of Massachusetts Amherst, Barto worked with his then-student [Richard Sutton](/researchers/richard-sutton/) from the late 1970s on the ideas that became modern reinforcement learning, including actor-critic methods and temporal-difference learning. Their textbook remains the field's reference. They shared the **2024 ACM Turing Award**.

RL now underpins game-playing systems such as AlphaGo, robotics, and the fine-tuning of language models from human feedback.
""", "Andrew_Barto", keywords=["Barto","reinforcement learning"]),

R("fei-fei-li", "Fei-Fei Li", "Foundations of modern AI",
"Creator of ImageNet and co-director of Stanford's Institute for Human-Centered AI.",
"""
**Known for:** ImageNet and human-centred AI.

- Led the creation of **ImageNet** (2009), a dataset of millions of labelled images whose annual challenge drove the deep learning breakthrough in computer vision.
- Co-founded the **Stanford Institute for Human-Centered Artificial Intelligence (HAI)**, which publishes the annual AI Index.
- Co-founded **AI4ALL**, which works to broaden participation in AI.
- In 2024 co-founded **World Labs**, focused on "spatial intelligence".
- Author of the memoir *The Worlds I See* (2023).

**Why she matters for governance:** She has advocated for public investment in AI research capacity, including a US national AI research resource, and for keeping human well-being at the centre of AI design.
""", "Fei-Fei_Li", keywords=["Fei-Fei Li","ImageNet","Stanford HAI"]),

R("ilya-sutskever", "Ilya Sutskever", "Foundations of modern AI",
"University of Toronto-trained co-author of AlexNet, OpenAI co-founder and founder of Safe Superintelligence.",
"""
**Known for:** scaling deep learning.

- Co-authored **AlexNet** (2012) as a PhD student of Geoffrey Hinton at the University of Toronto.
- Co-authored the **sequence-to-sequence** learning paper (2014) that transformed machine translation.
- Co-founded **OpenAI** in 2015 and served as chief scientist, contributing to the GPT series.
- In 2024 co-founded **Safe Superintelligence Inc.**, a company focused solely on building safe superintelligent AI.

He is an example of the Toronto research lineage that shaped today's frontier labs.
""", "Ilya_Sutskever", keywords=["Sutskever","OpenAI","AlexNet"]),

R("timnit-gebru", "Timnit Gebru", "Accountability, safety and ethics",
"Computer scientist whose research on dataset documentation, facial analysis bias and large language models reshaped AI ethics.",
"""
**Known for:** documenting AI's harms and how to prevent them.

- Co-authored **Gender Shades** (2018) with Joy Buolamwini, showing commercial facial analysis systems performed worst on darker-skinned women.
- Lead author of **Datasheets for Datasets** (2018), proposing standard documentation for training data, now common practice.
- Co-authored **"On the Dangers of Stochastic Parrots"** (2021) on the risks of ever-larger language models; her departure from Google around this paper drew global attention.
- Founded the **Distributed AI Research Institute (DAIR)** in 2021 and co-founded Black in AI.

Datasheets are a direct ancestor of the [documentation](/glossary/datasheets-for-datasets/) regulators now expect.
""", "Timnit_Gebru", keywords=["Gebru","datasheets","Gender Shades","DAIR"]),

R("joy-buolamwini", "Joy Buolamwini", "Accountability, safety and ethics",
"Founder of the Algorithmic Justice League, whose Gender Shades audit exposed bias in facial analysis.",
"""
**Known for:** algorithmic auditing of facial recognition.

- Her MIT Media Lab research, **Gender Shades** (2018, with Timnit Gebru), measured error rates of commercial gender classification systems across skin type and gender, finding far higher error for darker-skinned women.
- Follow-up audits showed vendors improved after public disclosure, an early proof that external audits change behaviour.
- Founded the **Algorithmic Justice League**, combining research, art and advocacy.
- Author of *Unmasking AI* (2023); featured in the documentary *Coded Bias*.

Her work influenced moratoria on police use of facial recognition and the bias-testing expectations in today's laws.
""", "Joy_Buolamwini", keywords=["Buolamwini","facial recognition","audit","AJL"]),

R("margaret-mitchell", "Margaret Mitchell", "Accountability, safety and ethics",
"Lead author of Model Cards, the standard format for documenting machine learning models.",
"""
**Known for:** model documentation and ethical AI practice.

- Lead author of **"Model Cards for Model Reporting"** (2019), which proposed short documents describing a model's intended use, performance across groups and limitations. [Model cards](/glossary/model-card/) are now standard on platforms such as Hugging Face and referenced in regulation.
- Co-founded and co-led Google's Ethical AI team, and later joined Hugging Face as chief ethics scientist.
- Co-authored the "Stochastic Parrots" paper (2021).

If you have read a model card, you have used her work.
""", "Margaret_Mitchell_(scientist)", keywords=["Mitchell","model cards","documentation"]),

R("kate-crawford", "Kate Crawford", "Accountability, safety and ethics",
"Scholar of AI's material and political dimensions; author of Atlas of AI and co-founder of the AI Now Institute.",
"""
**Known for:** showing that AI is built from minerals, labour, data and power.

- Co-founded the **AI Now Institute** in 2017 with Meredith Whittaker to study AI's social implications.
- Her book **Atlas of AI** (2021) traces the extraction behind AI systems: mining, energy, low-paid data labelling and data taken without consent.
- With Trevor Paglen, created *Excavating AI*, an investigation of the categories in image training sets that contributed to changes in ImageNet's "person" categories.

Her work broadens governance beyond model accuracy to labour, environment and concentration of power.
""", "Kate_Crawford", keywords=["Crawford","Atlas of AI","AI Now"]),

R("stuart-russell", "Stuart Russell", "Accountability, safety and ethics",
"Co-author of the leading AI textbook and author of Human Compatible, on keeping AI aligned with human preferences.",
"""
**Known for:** the standard textbook and the "control problem".

- Co-author, with Peter Norvig, of **Artificial Intelligence: A Modern Approach**, the most widely used AI textbook in the world.
- Professor at the University of California, Berkeley; founded the **Center for Human-Compatible AI**.
- His book **Human Compatible** (2019) argues that AI systems should be uncertain about human objectives and learn them, rather than optimise fixed goals.
- Prominent advocate for banning lethal autonomous weapons.

He has testified to legislatures and advised international bodies on AI safety.
""", "Stuart_J._Russell", keywords=["Russell","Human Compatible","AIMA","alignment"]),

R("cynthia-dwork", "Cynthia Dwork", "Accountability, safety and ethics",
"Co-inventor of differential privacy and a founder of the theory of algorithmic fairness.",
"""
**Known for:** mathematically rigorous privacy and fairness.

- Co-invented **differential privacy** (2006, with Frank McSherry, Kobbi Nissim and Adam Smith), a definition that limits how much any single person's data can affect an output. It is used by the US Census Bureau and major technology firms. See [differential privacy](/glossary/differential-privacy/).
- Co-authored **"Fairness Through Awareness"** (2012), a foundational paper on individual fairness in classification.
- Professor at Harvard; recipient of the Gödel Prize and the US National Medal of Science.

Her work shows that privacy and fairness can be defined precisely and engineered, not just promised.
""", "Cynthia_Dwork", keywords=["Dwork","differential privacy","fairness"]),

R("arvind-narayanan", "Arvind Narayanan", "Accountability, safety and ethics",
"Princeton computer scientist and co-author of AI Snake Oil, on separating real AI capabilities from hype.",
"""
**Known for:** de-anonymisation research and debunking AI hype.

- With Vitaly Shmatikov, showed in 2008 that "anonymised" Netflix ratings could be **re-identified**, a landmark in privacy research.
- With Sayash Kapoor, wrote **AI Snake Oil** (2024), distinguishing AI that works (some generative and perception tasks) from AI that does not (many claims to predict social outcomes such as job performance or criminal behaviour).
- Professor at Princeton and director of its Center for Information Technology Policy.

His work is a practical guide for procurement: ask for evidence that a predictive tool actually predicts.
""", "Arvind_Narayanan", keywords=["Narayanan","AI Snake Oil","re-identification"]),

R("rumman-chowdhury", "Rumman Chowdhury", "Accountability, safety and ethics",
"Pioneer of applied algorithmic auditing and public red-teaming of generative AI.",
"""
**Known for:** turning AI ethics into practice.

- Led Twitter's **META** (Machine Learning Ethics, Transparency and Accountability) team, which published an audit of its own image-cropping algorithm.
- Co-founded **Humane Intelligence**, a non-profit that organised the large public **generative AI red-teaming** exercise at DEF CON in 2023, with support from the White House and major labs.
- Served as a US Science Envoy for AI.

Her work popularised bias bounties and public red-teaming as accountability tools. See [red teaming](/glossary/red-teaming/).
""", "Rumman_Chowdhury", keywords=["Chowdhury","red teaming","audit"]),

R("abeba-birhane", "Abeba Birhane", "Accountability, safety and ethics",
"Cognitive scientist whose audits of large training datasets exposed harmful and non-consensual content.",
"""
**Known for:** auditing the datasets behind AI.

- With Vinay Prabhu, documented offensive labels and images in the **80 Million Tiny Images** dataset (2020), after which MIT withdrew it.
- Led audits of large web-scraped image-text datasets showing misogynistic, pornographic and racist content, and that such content grows as datasets scale.
- Founded the **AI Accountability Lab** at Trinity College Dublin and has advised the UN on AI.

Her work underpins today's expectation that training data be examined for bias and legality.
""", "Abeba_Birhane", keywords=["Birhane","dataset audit"]),

R("shakir-mohamed", "Shakir Mohamed", "Accountability, safety and ethics",
"Machine learning researcher and co-author of Decolonial AI; co-founder of the Deep Learning Indaba.",
"""
**Known for:** probabilistic machine learning and global, inclusive AI.

- A research scientist at DeepMind working on generative models and probabilistic inference.
- Co-authored **"Decolonial AI"** (2020) with Marie-Therese Png and William Isaac, applying decolonial theory to AI's power structures.
- Co-founded the **Deep Learning Indaba** (2017), which has built a large machine learning community across Africa.

His work connects technical research with questions of who AI serves.
""", "Deep_Learning_Indaba", keywords=["Shakir Mohamed","Decolonial AI","Indaba"]),

R("sasha-luccioni", "Sasha Luccioni", "Accountability, safety and ethics",
"Montreal-based researcher measuring the energy use and carbon footprint of AI models.",
"""
**Known for:** AI's environmental impact.

- Led work estimating the **carbon footprint of BLOOM**, a large open language model, across its whole lifecycle (2022).
- Co-authored **"Power Hungry Processing"** (2023), comparing the energy cost of AI tasks and showing generative tasks use far more energy than task-specific models.
- Works on AI and climate at Hugging Face and helped create tools for tracking emissions from model training.

Her research gives organisations a way to treat energy use as a governance criterion, alongside accuracy and fairness.
""", "Sasha_Luccioni", keywords=["Luccioni","carbon","energy","environment"]),

R("demis-hassabis", "Demis Hassabis", "Health and science",
"Co-founder of DeepMind and Nobel laureate in Chemistry (2024) for AlphaFold's protein structure prediction.",
"""
**Known for:** AlphaGo and AlphaFold.

- Co-founded **DeepMind** in 2010 (acquired by Google in 2014; now Google DeepMind, which he leads).
- DeepMind's **AlphaGo** defeated world champion Lee Sedol at Go in 2016.
- **AlphaFold** predicts protein structures with high accuracy; its database of predicted structures is freely available to scientists.
- Shared the **2024 Nobel Prize in Chemistry** with John Jumper and David Baker.

AlphaFold is often cited as proof that AI can deliver large public benefits in science and medicine.
""", "Demis_Hassabis", keywords=["Hassabis","DeepMind","AlphaFold","Nobel"]),

R("john-jumper", "John Jumper", "Health and science",
"Led the AlphaFold team; Nobel Prize in Chemistry 2024.",
"""
**Known for:** AlphaFold 2.

Jumper led the team at DeepMind that developed **AlphaFold 2**, which in 2020 solved the decades-old protein structure prediction challenge to near experimental accuracy at the CASP14 assessment. The 2021 *Nature* paper describing it is among the most cited scientific papers of recent years. He shared the **2024 Nobel Prize in Chemistry** with Demis Hassabis and David Baker.
""", "John_M._Jumper", keywords=["Jumper","AlphaFold","protein"]),

R("regina-barzilay", "Regina Barzilay", "Health and science",
"MIT professor applying machine learning to cancer risk prediction and drug discovery.",
"""
**Known for:** AI for oncology and chemistry.

- Turned to medical AI after her own breast cancer diagnosis; developed **Mirai**, a deep learning model that predicts breast cancer risk from mammograms, validated across hospitals in several countries.
- Co-led the work, with James Collins, that used deep learning to discover the antibiotic **halicin** (2020).
- Professor at MIT and AI faculty lead at the Jameel Clinic for machine learning in health; MacArthur Fellow (2017).

Her work illustrates both the promise of clinical AI and the importance of [external validation](/healthcare/clinical-validation/) across diverse populations.
""", "Regina_Barzilay", keywords=["Barzilay","Mirai","drug discovery"]),

R("marzyeh-ghassemi", "Marzyeh Ghassemi", "Health and science",
"MIT researcher on fairness and robustness in clinical machine learning; formerly at the University of Toronto and Vector Institute.",
"""
**Known for:** showing where health AI goes wrong, and for whom.

- Her research shows that clinical models can encode and amplify biases present in health data, that models can infer protected attributes such as self-reported race from medical images, and that fairness gaps can appear in deployment even when overall accuracy looks good.
- Studies how clinicians respond to AI advice, including when biased recommendations lead to worse decisions.
- Faculty at MIT; previously at the University of Toronto and the Vector Institute, where she held a Canada CIFAR AI Chair.

Her work underpins the [bias and health equity](/healthcare/bias-and-health-equity/) practices regulators now expect.
""", "Marzyeh_Ghassemi", keywords=["Ghassemi","health AI","fairness"]),

R("daphne-koller", "Daphne Koller", "Health and science",
"Probabilistic AI pioneer, Coursera co-founder and founder of the drug discovery company insitro.",
"""
**Known for:** probabilistic graphical models, online learning and ML for biology.

- Co-author with Nir Friedman of *Probabilistic Graphical Models* (2009), a standard text.
- Co-founded **Coursera** (2012), which brought university courses, including Andrew Ng's machine learning course, to millions.
- Founded **insitro** (2018), which combines machine learning and biology for drug discovery.
- MacArthur Fellow; member of the US National Academy of Engineering.
""", "Daphne_Koller", keywords=["Koller","Coursera","insitro"]),

R("alan-aspuru-guzik", "Alán Aspuru-Guzik", "Health and science",
"University of Toronto chemist leading self-driving laboratories for materials and drug discovery.",
"""
**Known for:** AI for chemistry and self-driving labs.

- Professor of chemistry and computer science at the University of Toronto and a Canada CIFAR AI Chair at the Vector Institute.
- Leads the **Acceleration Consortium**, launched in 2023 with a major Canada First Research Excellence Fund award, which builds **self-driving laboratories** where AI plans experiments and robots run them.
- Co-author of early work on the **variational quantum eigensolver** (2014), a core algorithm in quantum chemistry.

His work is a leading example of Toronto's strength in AI for science.
""", "Alán_Aspuru-Guzik", keywords=["Aspuru-Guzik","self-driving labs","Acceleration Consortium"]),

R("joelle-pineau", "Joelle Pineau", "Builders",
"McGill and Mila researcher who championed reproducibility in machine learning and led Meta's FAIR lab.",
"""
**Known for:** reinforcement learning for health and robotics, and reproducibility.

- Professor at McGill University and a core member of **Mila**.
- Introduced the **machine learning reproducibility checklist** adopted by NeurIPS, now a norm for publishing ML research.
- Led Meta's Fundamental AI Research (FAIR) lab, which released open models including the Llama family.
- In 2025 she moved to the Canadian AI company **Cohere**.

Reproducibility is a governance tool: results that cannot be reproduced cannot be trusted or audited.
""", "Joelle_Pineau", keywords=["Pineau","reproducibility","Mila","McGill"]),

R("doina-precup", "Doina Precup", "Builders",
"McGill and Mila reinforcement learning researcher who led DeepMind's Montreal lab.",
"""
**Known for:** temporal abstraction in reinforcement learning.

- Co-authored the influential **options framework** (Sutton, Precup and Singh, 1999), which lets RL agents learn and plan with extended actions.
- Professor at McGill University, core member of **Mila**, and long-time head of **Google DeepMind's Montreal** research team.
- A Canada CIFAR AI Chair and an advocate for diversity in AI.
""", "Doina_Precup", keywords=["Precup","options","reinforcement learning"]),

R("raquel-urtasun", "Raquel Urtasun", "Builders",
"University of Toronto professor and founder of Waabi, building self-driving trucks with simulation-first AI.",
"""
**Known for:** autonomous driving.

- Co-created the **KITTI** benchmark (2012), one of the first major datasets for autonomous driving research.
- Professor at the University of Toronto and co-founder of the Vector Institute.
- Former chief scientist of Uber's Advanced Technologies Group in Toronto.
- Founded **Waabi** (2021), developing autonomous trucking using a high-fidelity simulator to train and test its AI driver.

Her simulation-first approach is relevant to governance: it is one way to test safety-critical AI across rare scenarios before deployment.
""", "Raquel_Urtasun", keywords=["Urtasun","Waabi","autonomous driving","KITTI"]),

R("aidan-gomez", "Aidan Gomez", "Builders",
"Co-author of the Transformer paper as a University of Toronto student; co-founder and CEO of Cohere.",
"""
**Known for:** the Transformer, and building a Canadian foundation model company.

- As an undergraduate at the University of Toronto interning at Google Brain, co-authored **"Attention Is All You Need"** (2017), which introduced the **Transformer**, the architecture behind today's language models.
- Co-founded **Cohere** in Toronto in 2019, which builds language models for enterprises and governments, with emphasis on data privacy and deployment in customers' own environments.

Cohere is one of Canada's most prominent AI companies and a signatory of Canada's [voluntary code](/frameworks/canada-voluntary-code/).
""", "Aidan_Gomez", keywords=["Gomez","Transformer","Cohere","Toronto"]),

R("percy-liang", "Percy Liang", "Builders",
"Stanford researcher who leads the Center for Research on Foundation Models and created the HELM evaluation.",
"""
**Known for:** evaluating and documenting foundation models.

- Co-created the **SQuAD** reading-comprehension benchmark (2016).
- Directs Stanford's **Center for Research on Foundation Models**, whose 2021 report coined and analysed the term "foundation model".
- Led **HELM** (Holistic Evaluation of Language Models, 2022), which evaluates models across many scenarios and metrics, including fairness, robustness and toxicity, not just accuracy.
- Co-developed the **Foundation Model Transparency Index**, scoring developers on what they disclose.

His work shows evaluation and transparency can be measured and compared.
""", "Percy_Liang", keywords=["Liang","HELM","foundation models","transparency index"]),

R("andrew-ng", "Andrew Ng", "Builders",
"Educator and entrepreneur who taught millions machine learning and co-founded Google Brain and Coursera.",
"""
**Known for:** scaling deep learning and AI education.

- Co-founded **Google Brain** (2011), which showed large neural networks trained on many computers could learn useful features from unlabelled data.
- Co-founded **Coursera**; his online machine learning course is one of the most taken in history. Founded **DeepLearning.AI**, which publishes the newsletter *The Batch*.
- Former chief scientist at Baidu; adjunct professor at Stanford.
- Advocate of "data-centric AI": improving data quality rather than only models.

He often argues that regulation should target harmful applications rather than the underlying technology.
""", "Andrew_Ng", keywords=["Ng","Coursera","DeepLearning.AI","Google Brain"]),
]
