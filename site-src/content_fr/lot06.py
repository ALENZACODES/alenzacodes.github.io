# Traductions françaises, lot 6 : instituts et sources

SECTIONS = {
"/institutes/": dict(
title="Instituts",
summary="Les instituts de recherche, organismes de sécurité et observatoires qui façonnent la recherche et les politiques en IA, au Canada et dans le monde.",
groups={"Canada": "Canada", "Government AI safety bodies": "Organismes gouvernementaux de sécurité de l'IA", "International and civil society": "International et société civile"},
intro="Qui produit la recherche, les évaluations et les données sur lesquelles s'appuient les politiques en IA. Leur présence ici n'implique aucune affiliation avec ALENZA CODES."),
"/sources/": dict(
title="Nos sources",
summary="Un répertoire choisi d'une centaine de sources officielles, scientifiques et industrielles pour suivre le droit, la recherche, les outils et les appels d'offres en IA.",
intro="""
Ce sont les sources que nous lisons pour tenir ce site à jour, regroupées par type. Le fait de citer une source n'est pas une approbation et n'implique aucun partenariat ni aucune affiliation. **Pour toute affirmation juridique, remontez toujours à la source primaire** (loi, organisme de réglementation, journal officiel); les nouvelles et les analyses servent à s'orienter. Certaines sources sont payantes ou dans d'autres langues que l'anglais.
"""),
}

def S(url, title, summary, lead, rows):
    body = f"\n{lead}\n\n| Source | Pourquoi elle est utile |\n|---|---|\n" + "\n".join(f"| [{n}]({u}) | {d} |" for n, u, d in rows) + "\n"
    return url, dict(title=title, summary=summary, body=body)

PAGES = {
"/institutes/cifar-pan-canadian-ai-strategy/": dict(title="Le CIFAR et la Stratégie pancanadienne en matière d'IA",
summary="L'organisme de recherche qui a soutenu l'apprentissage profond quand peu d'autres le faisaient, et qui coordonne aujourd'hui les instituts nationaux d'IA du Canada.",
body="""
Le **CIFAR** (à l'origine l'Institut canadien de recherches avancées) a financé à partir de 2004 le programme *Calcul neuronal et perception adaptative* de Geoffrey Hinton, soutenant la recherche sur les réseaux de neurones pendant des années où elle n'était plus à la mode. Ce pari explique en bonne partie pourquoi le Canada est devenu un centre de l'apprentissage profond.

En 2017, le Canada a lancé la **Stratégie pancanadienne en matière d'intelligence artificielle**, la première stratégie nationale d'IA au monde, dont le CIFAR dirige le volet recherche. Elle finance les trois instituts nationaux, [Vector](/institutes/vector-institute/), [Mila](/institutes/mila/) et [Amii](/institutes/amii/), ainsi que le programme des **chaires en IA Canada-CIFAR**, qui aide à garder au Canada les meilleurs chercheurs. Le CIFAR mène aussi des programmes sur l'IA et la société, et soutient la recherche de l'[Institut canadien de la sécurité de l'intelligence artificielle](/institutes/national-ai-safety-institutes/).
"""),
"/institutes/vector-institute/": dict(title="Institut Vecteur (Toronto)",
summary="L'institut indépendant de recherche en IA de Toronto, cofondé en 2017, axé sur la recherche en apprentissage automatique, les talents et l'adoption.",
body="""
L'**Institut Vecteur** a été lancé à Toronto en 2017 avec l'appui des gouvernements fédéral et ontarien et de l'industrie. Ses professeurs et affiliés comprennent de nombreux titulaires de chaires en IA Canada-CIFAR dans les universités ontariennes, et [Geoffrey Hinton](/researchers/geoffrey-hinton/) en a été le conseiller scientifique en chef fondateur.

Vecteur mène des recherches en apprentissage automatique, forme des étudiants des cycles supérieurs et des professionnels, et aide les entreprises et les hôpitaux à adopter l'IA. Il dispose d'un solide programme d'IA en santé avec les hôpitaux de l'Ontario et publie des orientations et des outils sur l'IA digne de confiance, y compris des travaux sur la sécurité et l'évaluation de l'IA.
"""),
"/institutes/mila/": dict(title="Mila – Institut québécois d'intelligence artificielle",
summary="L'institut montréalais d'apprentissage profond fondé par Yoshua Bengio, l'une des plus grandes communautés universitaires en apprentissage automatique au monde.",
body="""
**Mila** est issu du laboratoire de Yoshua Bengio à l'Université de Montréal et réunit des chercheurs de l'Université de Montréal, de McGill, de Polytechnique Montréal, de HEC Montréal et d'autres établissements. Il compte plus d'un millier de chercheurs et d'étudiants.

Mila est reconnu pour ses recherches en apprentissage profond (attention, modèles génératifs, apprentissage de représentations) et pour l'accent qu'il met sur **l'IA au service de l'humanité**, avec des programmes sur l'IA responsable, les politiques de gouvernance de l'IA et les applications en santé et en climat. Il a contribué à la Déclaration de Montréal pour un développement responsable de l'IA (2018).
"""),
"/institutes/amii/": dict(title="Amii (Alberta Machine Intelligence Institute)",
summary="L'institut d'IA d'Edmonton, un centre mondial de l'apprentissage par renforcement, qui travaille étroitement avec l'industrie.",
body="""
**Amii** est établi à l'Université de l'Alberta, à Edmonton, un centre mondial de l'**apprentissage par renforcement** grâce à des chercheurs comme [Richard Sutton](/researchers/richard-sutton/). Les membres d'Amii ont contribué à l'IA appliquée aux jeux, y compris le poker informatique et des travaux liés au bureau d'Edmonton de DeepMind.

Amii combine la recherche et un programme appliqué qui aide les entreprises, surtout les PME, à bâtir leurs capacités en apprentissage automatique, et offre des programmes de formation aux professionnels.
"""),
"/institutes/national-ai-safety-institutes/": dict(title="Les instituts nationaux de sécurité de l'IA",
summary="Les organismes gouvernementaux créés depuis 2023 pour évaluer l'IA avancée : Canada, Royaume-Uni, États-Unis, Japon, Corée, Singapour et d'autres.",
body="""
Après le sommet de Bletchley Park de 2023, plusieurs gouvernements ont créé des instituts pour mettre à l'essai les systèmes d'IA avancés et développer la science de l'évaluation. Ils se coordonnent au sein d'un réseau international.

| Pays | Organisme | Remarques |
|---|---|---|
| Canada | **Institut canadien de la sécurité de l'intelligence artificielle (ICSIA)** | Lancé en novembre 2024 au sein d'ISDE, avec un programme de recherche mené avec le CIFAR. |
| Royaume-Uni | **[AI Security Institute](/institutes/uk-ai-security-institute/)** | Fondé en 2023 sous le nom d'AI Safety Institute; renommé en 2025. |
| États-Unis | **Center for AI Standards and Innovation (CAISI)** au NIST | Issu en 2025 de la réorganisation de l'US AI Safety Institute, axé sur les normes, la mesure et les risques pour la sécurité nationale. |
| Japon | **Japan AI Safety Institute (J-AISI)** | Créé en 2024; le plan de base sur l'IA de 2025 prévoit davantage de personnel. |
| Corée du Sud | **AI Safety Institute** | Créé en 2024 sous l'égide du ministère de la Science et des TIC. |
| Singapour | **Digital Trust Centre** | Désigné comme institut de sécurité de l'IA de Singapour. |

Le [Bureau de l'IA](/frameworks/eu-ai-act-gpai/) de l'Union européenne joue un rôle d'évaluation comparable pour les modèles à usage général. Plusieurs instituts publient des outils d'évaluation ouverts, comme [Inspect](/tools/inspect/) au Royaume-Uni.
"""),
"/institutes/uk-ai-security-institute/": dict(title="AI Security Institute du Royaume-Uni",
summary="L'organisme technique du gouvernement britannique chargé d'évaluer les risques de l'IA de pointe, le mieux financé des instituts nationaux.",
body="""
Créé en novembre 2023 sous le nom d'**AI Safety Institute**, il a été renommé **AI Security Institute** en février 2025 pour mettre l'accent sur les risques pour la sécurité nationale, comme les cyberattaques facilitées par l'IA, le mauvais usage chimique et biologique et la perte de contrôle, les biais et la liberté d'expression étant explicitement exclus de son mandat.

Il réalise, avec la collaboration des développeurs, des évaluations de modèles avancés avant leur déploiement, finance de la recherche externe et publie des outils, dont le cadre d'évaluation libre **Inspect**. La question de lui accorder des pouvoirs légaux fait partie du [débat actuel](/watch/uk-committee-ai-bill/) au Royaume-Uni.
"""),
"/institutes/stanford-hai/": dict(title="Stanford HAI et l'AI Index",
summary="L'Institute for Human-Centered AI de Stanford, éditeur du rapport annuel AI Index.",
body="""
Le **Stanford Institute for Human-Centered Artificial Intelligence (HAI)**, cofondé en 2019 par [Fei-Fei Li](/researchers/fei-fei-li/) et John Etchemendy, finance des recherches interdisciplinaires et des travaux sur les politiques. Son **AI Index** est l'une des sources de données annuelles les plus citées sur l'IA : production scientifique, performance des modèles, investissements, puissance de calcul, opinion publique et législation dans les différents pays. Le Center for Research on Foundation Models de Stanford, dirigé par [Percy Liang](/researchers/percy-liang/), y est étroitement lié.
"""),
"/institutes/alan-turing-institute/": dict(title="L'Alan Turing Institute",
summary="L'institut national du Royaume-Uni pour la science des données et l'IA, doté d'importants programmes en politiques publiques et en éthique.",
body="""
Fondé en 2015 et établi à la British Library, à Londres, l'**Alan Turing Institute** est l'institut national du Royaume-Uni pour la science des données et l'IA. Son programme de politiques publiques a produit des orientations influentes sur l'éthique de l'IA dans le secteur public, notamment avec l'ICO sur l'explication des décisions prises par l'IA, et il héberge l'AI Standards Hub, qui aide les organisations à s'engager dans les normes sur l'IA.
"""),
"/institutes/ai-now-and-ada-lovelace/": dict(title="L'AI Now Institute et l'Ada Lovelace Institute",
summary="Deux instituts de recherche indépendants qui étudient les effets sociaux de l'IA et militent pour la responsabilité.",
body="""
- L'**AI Now Institute** (New York), cofondé en 2017 par [Kate Crawford](/researchers/kate-crawford/) et Meredith Whittaker, étudie les conséquences sociales de l'IA et la concentration du pouvoir dans l'industrie technologique, et publie des rapports de politiques utilisés par les législateurs et les organismes de réglementation.
- L'**Ada Lovelace Institute** (Londres), créé en 2018 par la Nuffield Foundation, étudie la façon dont les données et l'IA touchent les personnes et la société, avec des travaux sur l'opinion publique, la responsabilité algorithmique dans le secteur public, la réglementation de l'IA au Royaume-Uni et dans l'Union européenne, et l'IA en santé.
"""),
"/institutes/partnership-on-ai/": dict(title="Partnership on AI",
summary="Une coalition sans but lucratif d'entreprises, de la société civile et du milieu universitaire qui produit des orientations pratiques sur l'IA responsable.",
body="""
Fondé en 2016 par de grandes entreprises technologiques et élargi depuis à plus d'une centaine de partenaires, le **Partnership on AI** élabore des cadres pratiques. Exemples : son cadre de pratiques responsables pour les **médias synthétiques**, des orientations sur le déploiement sécuritaire des modèles de fondation, et l'**AI Incident Database** qu'il a contribué à lancer (aujourd'hui indépendante). Voir nos [fiches de risques](/risks/) et nos [sources](/sources/) pour des ressources sur les incidents.
"""),
"/institutes/oecd-ai-observatory/": dict(title="Observatoire des politiques de l'IA de l'OCDE (OECD.AI)",
summary="La plateforme de l'OCDE qui suit les politiques nationales en IA, les incidents et les indicateurs d'un pays à l'autre.",
body="""
**OECD.AI** rassemble des données sur les stratégies et politiques nationales en IA (plus d'un millier d'initiatives), les tendances de la recherche et des investissements en IA, ainsi qu'un **AI Incidents and Hazards Monitor** bâti à partir de reportages. C'est un bon point de départ pour comparer les pays, et c'est là que l'OCDE publie ses travaux liés aux [Principes de l'OCDE sur l'IA](/frameworks/oecd-ai-principles/) et aux [rapports du processus d'Hiroshima](/frameworks/g7-hiroshima-process/).
"""),
} | dict([
S("/sources/global-policy/", "Politiques et gouvernance mondiales de l'IA", "Les organisations internationales et les centres de recherche qui suivent la gouvernance de l'IA d'un pays à l'autre.",
  "Commencez ici pour les comparaisons entre pays. OECD.AI est le meilleur répertoire unique des politiques nationales.",
  [("OECD.AI Policy Observatory","https://oecd.ai/","Politiques nationales, comparaisons, suivi des incidents"),
   ("UNESCO: Artificial intelligence","https://www.unesco.org/en/artificial-intelligence","Recommandation sur l'éthique de l'IA, évaluations de l'état de préparation"),
   ("United Nations: Global Digital Compact","https://www.un.org/global-digital-compact/en","Groupe scientifique et Dialogue mondial sur la gouvernance de l'IA"),
   ("ITU AI for Good","https://aiforgood.itu.int/","Applications, normes et événements"),
   ("Council of Europe: AI","https://www.coe.int/en/web/artificial-intelligence","La convention-cadre et les travaux sur les droits de la personne"),
   ("Global Partnership on AI","https://gpai.ai/","Projets multipartites sur l'IA responsable"),
   ("World Economic Forum: AI","https://www.weforum.org/topics/artificial-intelligence-and-robotics/","Perspectives des entreprises et des politiques"),
   ("IAPP: AI governance","https://iapp.org/resources/topics/artificial-intelligence-1/","Orientations professionnelles, outils de suivi et nouvelles"),
   ("Stanford HAI","https://hai.stanford.edu/","Recherche, notes de politiques et AI Index"),
   ("International AI Safety Report","https://internationalaisafetyreport.org/","Synthèse scientifique des risques de l'IA de pointe")]),
S("/sources/europe/", "Europe : législation, organismes de réglementation et orientations", "Où vérifier les règles de l'Union européenne et du Royaume-Uni à la source.",
  "EUR-Lex et les pages de la Commission sur le règlement sur l'IA devraient être votre premier arrêt pour toute obligation européenne.",
  [("European Commission: AI Act","https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai","Explications officielles et mises à jour sur la mise en œuvre"),
   ("EUR-Lex","https://eur-lex.europa.eu/","Le texte juridique lui-même; utilisez-le pour vérifier toute affirmation"),
   ("European AI Office","https://digital-strategy.ec.europa.eu/en/policies/ai-office","Supervision des modèles à usage général, codes de bonnes pratiques"),
   ("European Data Protection Board","https://www.edpb.europa.eu/","Avis sur le RGPD, y compris sur les modèles d'IA"),
   ("European Data Protection Supervisor","https://www.edps.europa.eu/","IA et protection des données dans les institutions de l'Union européenne"),
   ("ENISA","https://www.enisa.europa.eu/","Orientations en cybersécurité, y compris la sécurité de l'IA"),
   ("CNIL (France)","https://www.cnil.fr/en/topics/artificial-intelligence-ai","Recommandations détaillées sur l'IA et le RGPD"),
   ("UK Information Commissioner's Office","https://ico.org.uk/","IA, données personnelles et décisions automatisées"),
   ("UK Department for Science, Innovation and Technology","https://www.gov.uk/government/organisations/department-for-science-innovation-and-technology","Annonces de politiques britanniques en IA"),
   ("UK AI Security Institute","https://www.aisi.gov.uk/","Évaluations et recherche sur les modèles de pointe")]),
S("/sources/canada-and-us/", "Canada et États-Unis", "Les sources fédérales sur les politiques, la législation et l'application de la loi en matière d'IA au Canada et aux États-Unis.",
  "Pour les projets de loi canadiens, LEGISinfo fait autorité sur leur état d'avancement; les reportages se trompent souvent.",
  [("Government of Canada: Responsible use of AI","https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai.html","Directives fédérales, outil d'EIA, orientations"),
   ("Innovation, Science and Economic Development Canada","https://ised-isde.canada.ca/","Stratégie, programmes et code volontaire en IA"),
   ("Office of the Privacy Commissioner of Canada","https://www.priv.gc.ca/","Obligations en matière de vie privée, enquêtes, orientations sur l'IA"),
   ("LEGISinfo","https://www.parl.ca/legisinfo/","Vérifier si un projet de loi fédéral a réellement été adopté"),
   ("NIST: Artificial intelligence","https://www.nist.gov/artificial-intelligence","AI RMF, mesure et évaluation"),
   ("Federal Trade Commission","https://www.ftc.gov/","Application de la loi et protection des consommateurs en lien avec l'IA"),
   ("Congress.gov","https://www.congress.gov/","Projets de loi fédéraux américains et leur état d'avancement"),
   ("Federal Register","https://www.federalregister.gov/","Règles, avis et décrets américains"),
   ("US Copyright Office: AI","https://www.copyright.gov/ai/","Rapports sur le droit d'auteur et l'IA générative"),
   ("US Equal Employment Opportunity Commission","https://www.eeoc.gov/","Discrimination en emploi et embauche automatisée")]),
S("/sources/asia-pacific-latam-africa/", "Asie-Pacifique, Amérique latine et Afrique", "Les sources officielles sur les politiques en IA au-delà de l'Europe et de l'Amérique du Nord.",
  "Les outils de traduction aident pour les sources primaires en chinois, en coréen et en portugais, mais faites vérifier les termes clés par une personne qui maîtrise la langue.",
  [("Singapore IMDA","https://www.imda.gov.sg/","Cadres de gouvernance et assurance de l'IA"),
   ("AI Verify Foundation","https://aiverifyfoundation.sg/","Ressources sur les essais et l'assurance de l'IA"),
   ("Singapore PDPC","https://www.pdpc.gov.sg/","Lignes directrices sur les données personnelles et l'IA"),
   ("Japan METI: AI","https://www.meti.go.jp/english/policy/mono_info_service/information_economy/artificial_intelligence/","Lignes directrices sur l'IA pour les entreprises"),
   ("Korea Ministry of Science and ICT","https://www.msit.go.kr/eng/","Mise en œuvre de la loi-cadre sur l'IA"),
   ("Cyberspace Administration of China","https://www.cac.gov.cn/","Règles chinoises sur l'IA (surtout en chinois)"),
   ("IndiaAI","https://indiaai.gov.in/","Mission et politiques de l'Inde en IA"),
   ("Australia: Department of Industry, Science and Resources","https://www.industry.gov.au/science-technology-and-innovation/technology/artificial-intelligence","Plan national en IA et norme de sécurité"),
   ("Brazil ANPD","https://www.gov.br/anpd/","Protection des données et IA (surtout en portugais)"),
   ("African Union","https://au.int/","Stratégie continentale en IA et politiques numériques")]),
S("/sources/research/", "Articles de recherche et avancées scientifiques", "Où paraissent d'abord les nouvelles recherches en IA, et comment les trouver.",
  "Une prépublication n'est pas évaluée par les pairs. Vérifiez si elle a été publiée par la suite, et comment elle a été reçue, avant de la citer comme un acquis.",
  [("arXiv: Artificial Intelligence","https://arxiv.org/list/cs.AI/recent","Nouvelles prépublications (non évaluées par les pairs)"),
   ("arXiv: Computers and Society","https://arxiv.org/list/cs.CY/recent","Prépublications sur la gouvernance, l'éthique et les politiques"),
   ("OpenReview","https://openreview.net/","Soumissions aux conférences et évaluations publiques"),
   ("Semantic Scholar","https://www.semanticscholar.org/","Découverte de recherches et citations"),
   ("Google Scholar","https://scholar.google.com/","Recherche universitaire et alertes"),
   ("Hugging Face Papers","https://huggingface.co/papers","Articles populaires avec discussion"),
   ("NeurIPS","https://neurips.cc/","Grande conférence en apprentissage automatique"),
   ("ICML","https://icml.cc/","Recherche en apprentissage automatique"),
   ("ICLR","https://iclr.cc/","Apprentissage profond et apprentissage de représentations"),
   ("ACL Anthology","https://aclanthology.org/","Recherche sur la langue et le traitement du langage naturel"),
   ("ACM FAccT","https://facctconference.org/","Recherche sur l'équité, la responsabilité et la transparence"),
   ("Nature Machine Intelligence","https://www.nature.com/natmachintell/","Recherche et commentaires (en partie payants)")]),
S("/sources/labs-and-companies/", "Laboratoires d'IA, modèles et annonces de produits", "Les pages d'annonces officielles des principaux développeurs d'IA.",
  "Les annonces d'entreprises décrivent les capacités telles que l'entreprise les voit. Cherchez des évaluations indépendantes avant de vous fier à leurs affirmations.",
  [("OpenAI News","https://openai.com/news/","Lancements de modèles, recherche, politiques"),
   ("Anthropic News","https://www.anthropic.com/news","Mises à jour de Claude, recherche sur la sécurité"),
   ("Google DeepMind","https://deepmind.google/","Modèles et applications scientifiques"),
   ("Microsoft Research","https://www.microsoft.com/en-us/research/","Recherche sur les systèmes d'IA"),
   ("Meta AI","https://ai.meta.com/","Modèles ouverts et recherche"),
   ("Mistral AI","https://mistral.ai/news","Modèles et produits européens"),
   ("Cohere","https://cohere.com/blog","Modèles de langage canadiens pour les entreprises"),
   ("Allen Institute for AI (Ai2)","https://allenai.org/","Recherche, modèles et outils ouverts"),
   ("NVIDIA Technical Blog","https://developer.nvidia.com/blog/","Infrastructure et déploiement"),
   ("IBM Research: AI","https://research.ibm.com/artificial-intelligence","Modèles Granite et recherche sur l'IA digne de confiance"),
   ("AMD AI","https://www.amd.com/en/solutions/ai.html","Matériel d'IA et logiciels ouverts (ROCm)")]),
S("/sources/news-and-analysis/", "Actualités et analyses sur l'IA", "Le journalisme et les infolettres qui expliquent les développements en IA et leurs conséquences.",
  "Pour les politiques canadiennes, le blogue de Michael Geist et l'IAPP sont de bons points de départ.",
  [("MIT Technology Review: AI","https://www.technologyreview.com/topic/artificial-intelligence/","Développements et conséquences"),
   ("Reuters: Technology","https://www.reuters.com/technology/","Reportages sur les affaires, les politiques et la technologie"),
   ("TechCrunch: AI","https://techcrunch.com/category/artificial-intelligence/","Jeunes pousses, financement et produits"),
   ("WIRED: AI","https://www.wired.com/tag/artificial-intelligence/","Affaires, culture et sécurité"),
   ("The Markup","https://themarkup.org/","Enquêtes sur les algorithmes dans la vie publique"),
   ("The Batch (DeepLearning.AI)","https://www.deeplearning.ai/the-batch/","Actualités hebdomadaires accessibles sur l'IA"),
   ("Import AI","https://importai.substack.com/","Avancées de la recherche et politiques"),
   ("One Useful Thing","https://www.oneusefulthing.org/","Usage pratique de l'IA dans les organisations"),
   ("Simon Willison's Weblog","https://simonwillison.net/","Analyses concrètes, y compris sur l'injection de consignes"),
   ("Michael Geist","https://www.michaelgeist.ca/","Droit et politiques technologiques au Canada")]),
S("/sources/safety-and-evaluation/", "Sécurité, sûreté et évaluation de l'IA", "Bases de données, cadres et groupes de recherche sur les risques, les incidents et les essais en IA.",
  "L'AI Incident Database et le MIT AI Risk Repository sont excellents pour l'étape « qu'est-ce qui pourrait mal tourner » d'une évaluation d'impact.",
  [("OWASP GenAI Security Project","https://genai.owasp.org/","Risques de sécurité des applications de grands modèles de langage"),
   ("MITRE ATLAS","https://atlas.mitre.org/","Tactiques adverses contre l'IA"),
   ("AI Incident Database","https://incidentdatabase.ai/","Incidents et défaillances d'IA signalés"),
   ("MIT AI Risk Repository","https://airisk.mit.edu/","Catalogue structuré des risques de l'IA"),
   ("METR","https://metr.org/","Évaluations des capacités dangereuses"),
   ("Apollo Research","https://www.apolloresearch.ai/","Évaluations des comportements trompeurs"),
   ("AVID (AI Vulnerability Database)","https://avidml.org/","Vulnérabilités et défaillances de l'IA"),
   ("Artificial Analysis","https://artificialanalysis.ai/","Comparaisons de qualité, de vitesse et de prix des modèles"),
   ("MLCommons","https://mlcommons.org/","Bancs d'essai, y compris sur la sécurité de l'IA"),
   ("Epoch AI","https://epoch.ai/","Données sur les progrès, la puissance de calcul et les capacités de l'IA")]),
S("/sources/engineering-and-learning/", "Ingénierie pratique et apprentissage", "Des ressources pour bien concevoir, évaluer et exploiter les systèmes d'IA.",
  "Les textes de Hamel Husain sur les évaluations comptent parmi les plus pratiques sur la mise à l'essai des applications de grands modèles de langage.",
  [("Full Stack Deep Learning","https://fullstackdeeplearning.com/","Concevoir et déployer des applications d'IA"),
   ("Made With ML","https://madewithml.com/","Ingénierie pratique de l'apprentissage automatique"),
   ("MLOps Community","https://mlops.community/","Exploiter l'IA en production"),
   ("Chip Huyen","https://huyenchip.com/","Ingénierie de l'IA et conception de systèmes"),
   ("Hamel Husain","https://hamel.dev/","Évaluation appliquée des grands modèles de langage"),
   ("DeepLearning.AI","https://www.deeplearning.ai/","Cours et formation pratique en IA"),
   ("Hugging Face Learn","https://huggingface.co/learn","Cours gratuits sur les modèles et les outils"),
   ("Product Hunt","https://www.producthunt.com/","Lancements de nouveaux produits, y compris des outils d'IA"),
   ("GitHub Trending","https://github.com/trending","Projets libres émergents"),
   ("Hacker News","https://news.ycombinator.com/","Discussions et lancements chez les développeurs")]),
S("/sources/procurement-portals/", "Portails d'approvisionnement public", "Là où les gouvernements publient leurs appels d'offres et leurs contrats en IA.",
  "Notre [Veille des appels d'offres](/procurement/tender-watch/) parcourt automatiquement CanadaBuys chaque semaine à la recherche d'avis liés à l'IA.",
  [("CanadaBuys","https://canadabuys.canada.ca/","Appels d'offres et contrats fédéraux canadiens"),
   ("Innovative Solutions Canada","https://ised-isde.canada.ca/site/innovative-solutions-canada/en","Défis fédéraux de R-D"),
   ("Ontario Tenders Portal","https://ontariotenders.app.jaggaer.com/","Occasions dans le secteur public ontarien"),
   ("MERX","https://www.merx.com/","Appels d'offres publics et privés au Canada"),
   ("SAM.gov","https://sam.gov/","Occasions de contrats fédéraux américains"),
   ("SBIR.gov","https://www.sbir.gov/","Financement de la R-D des petites entreprises américaines"),
   ("Tenders Electronic Daily (TED)","https://ted.europa.eu/","Avis de marchés publics de l'Union européenne"),
   ("UK Find a Tender","https://www.find-tender.service.gov.uk/","Appels d'offres du secteur public britannique")]),
])
