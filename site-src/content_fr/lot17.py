# Traductions françaises, lot 17 : analyses (page d'accueil et premières analyses)

SECTIONS = {
"/blog/": dict(
title="Analyses",
summary="Des analyses originales de la gouvernance de l'IA fondées sur des registres publics et des données ouvertes, et une revue mois par mois de 2026.",
groups={"Data deep dives": "Analyses", "2026, month by month": "2026, mois par mois"},
intro="""
Chaque article repose sur des **données réelles et citables** : les registres du Federal Register américain, la liste de la FDA des dispositifs intégrant l'IA, les appels d'offres de CanadaBuys, des tableaux de Statistique Canada publiés sur Kaggle par notre fondateur, et des jeux de données publics d'autres membres de Kaggle, chacun crédité et utilisé dans le respect de sa licence. Les graphiques sont interactifs : survolez-les pour voir les valeurs, affichez ou masquez les séries, ouvrez le tableau de données ou téléchargez le CSV.

La série mensuelle revient sur 2026. Chaque article indique le mois qu'il couvre et sa date de publication.

Les analyses sont rédigées par John Khan, fondateur d'ALENZA CODES. Les graphiques et le code d'analyse sont pour le moment en anglais.
"""),
}

PAGES = {
"/blog/where-ai-laws-stand/": dict(title="La plupart des pays encadrent encore l'IA avec des lois écrites pour autre chose",
summary="Nous avons classé chaque territoire de notre bibliothèque Monde selon sa façon d'encadrer l'IA. La plupart s'appuient encore sur le droit existant. Explorez les données avec l'outil de suivi interactif.",
body="""
Quand on demande « que dit la loi sur l'IA? », la réponse honnête est généralement « quelle loi, et où? ». Nous suivons 31 territoires sur ce site, et ils se répartissent en quatre modèles, avec un projet de loi complet toujours à l'étude (au Brésil).

## Quatre façons d'encadrer l'IA

- **Des lois complètes fondées sur le risque.** L'Union européenne, la Corée du Sud et le Vietnam ont une loi unique qui classe l'IA selon le risque et fixe des obligations pour chaque niveau.
- **Des lois-cadres ou de promotion.** Le Japon et Taïwan adoptent des lois qui fixent une orientation et une coordination nationales, mais imposent peu d'obligations strictes.
- **Des lois ciblées.** De nombreux États américains et provinces canadiennes encadrent un aspect précis : outils d'embauche, modèles de pointe, IA dans le secteur public, hypertrucages.
- **Le droit existant et des orientations.** Le Canada au niveau fédéral, le Royaume-Uni, l'Inde, l'Australie et d'autres appliquent à l'IA les règles sur la vie privée, la consommation, les droits de la personne et les secteurs, en y ajoutant des orientations et des codes volontaires.

[[chart:law_approach]]

Le dernier groupe demeure le plus important : douze des 31. Pour une entreprise, cela signifie que le travail de conformité consiste surtout à appliquer d'anciennes obligations à de nouveaux systèmes, et non à attendre l'arrivée d'une « loi sur l'IA ».

## Explorez par vous-même

Notre [outil interactif de suivi des lois sur l'IA](/interactive/ai-law-tracker/) permet de filtrer les 31 territoires par région et par palier, et d'accéder directement à la page de chacun. Le tableau sous-jacent a été extrait et vérifié ligne par ligne par rapport à nos pages, et chaque ligne renvoie à sa source.

## À surveiller en 2027

Trois lois d'États américains entrent en vigueur le 1er janvier 2027 (le Colorado, New York et les règles californiennes sur les décisions automatisées), et les obligations du haut risque de l'Union européenne suivent en décembre 2027 et en août 2028. Voir le [calendrier de conformité](/watch/calendar/).
"""),
"/blog/is-that-kaggle-dataset-real/": dict(title="Avant de citer ce jeu de données Kaggle sur « l'impact de l'IA », vérifiez s'il est réel",
summary="Plusieurs des jeux de données Kaggle les plus téléchargés sur l'effet de l'IA sur les étudiants et l'emploi sont synthétiques. Voici comment le savoir, avec un test réalisable en cinq minutes.",
body="""
Cherchez « AI impact » sur Kaggle et vous trouverez des jeux de données de dizaines de milliers de lignes sur les étudiants, les salaires et l'emploi, téléchargés des dizaines de milliers de fois. Certains sont de véritables enquêtes. Beaucoup sont **synthétiques** : générés par du code pour paraître plausibles. Cela convient pour s'exercer en science des données. Cela ne convient pas pour les citer comme preuves de la réalité, dans un document de politique, un reportage ou une demande de subvention.

Nous avons vérifié six jeux de données populaires. Deux indiquent clairement qu'ils sont synthétiques. Un nomme une source réelle. Les autres ne disent rien.

[[chart:synthetic_audit]]

## Trois signaux d'alerte

1. **Des variables sans lien entre elles.** Dans des données réelles, les choses évoluent ensemble : l'expérience et le salaire, le temps d'étude et les notes. Dans le jeu de données sur les étudiants ci-dessous, les heures hebdomadaires d'utilisation de l'IA générative et la moyenne de fin de session ont une corrélation de **-0,02**, pratiquement nulle, sur 50 000 lignes.
2. **Des formes étranges.** Les réponses réelles sur l'emploi du temps se regroupent autour de chiffres ronds et de valeurs faibles. Les réponses synthétiques suivent souvent une courbe de manuel, ou s'accumulent à un plafond artificiel, comme la dernière barre ici.
3. **Des copies.** Deux des six jeux de données sont des fichiers identiques à l'octet près publiés sous des noms et des propriétaires différents.

[[chart:students_hist]]

## Ce que ce n'est pas

Ce n'est pas une accusation. Les données synthétiques sont un outil pédagogique légitime, et deux de ces créateurs étiquettent clairement les leurs. Nos vérifications sont **des signaux qui soulèvent une question, pas une preuve**. Le jeu de données réel sur les salaires (d'ai-jobs.net) présente lui aussi de nombreuses corrélations faibles, parce que les salaires dépendent surtout de quelques facteurs catégoriels.

## Une liste de vérification de cinq minutes

- Cherchez dans la description les mots « synthetic », « generated » ou « simulated », et une source nommée que vous pouvez consulter.
- Cherchez une méthode de collecte : qui a été interrogé, quand et comment.
- Calculez une matrice de corrélation. Des zéros presque partout entre des éléments qui devraient être liés sont un signal d'alerte.
- Tracez les distributions. Repérez les courbes en cloche parfaites, les catégories parfaitement égales ou les plafonds stricts.
- Cherchez des fichiers identiques (même taille, mêmes premières lignes) sous d'autres noms.

L'intégrité des données est aussi une question de gouvernance : le [règlement européen sur l'IA](/frameworks/eu-ai-act-high-risk/) exige que les données d'entraînement des systèmes à haut risque soient pertinentes et représentatives, ce qui commence par savoir d'où elles viennent.
"""),
"/blog/fda-ai-medical-devices/": dict(title="Trois dispositifs médicaux d'IA autorisés par la FDA sur quatre relèvent de la radiologie",
summary="La FDA a autorisé plus de 1 600 dispositifs intégrant l'IA. Trois sur quatre relèvent de la radiologie, et presque tous ont emprunté la voie 510(k).",
body="""
La Food and Drug Administration des États-Unis tient une liste publique des dispositifs médicaux qui utilisent l'intelligence artificielle et dont la vente est autorisée. La version la plus récente compte **1 614 dispositifs**, avec des décisions rendues jusqu'au 29 juin 2026.

[[chart:fda_year]]

La croissance est forte. Une poignée de dispositifs par année avant 2016 est devenue 114 en 2020 et **335 en 2025**. À la fin de juin 2026, la FDA en avait déjà autorisé 181.

## La radiologie domine

[[chart:fda_panel]]

**76 % de tous les dispositifs intégrant l'IA** ont été examinés par le comité de radiologie : triage d'images, segmentation, détection et reconstruction. La cardiologie arrive loin derrière. Cette concentration compte pour quiconque évalue l'IA clinique : la base de preuves et l'expérience réglementaire sont les plus riches en imagerie, et minces presque partout ailleurs.

## Surtout la voie 510(k)

Environ **96 % des demandes sont des autorisations 510(k)**, qui reposent sur la démonstration d'une équivalence substantielle avec un dispositif déjà sur le marché. C'est efficace, mais cela signifie que de nombreux dispositifs d'IA sont jugés en grande partie par comparaison avec des dispositifs antérieurs. Les hôpitaux doivent tout de même faire leur propre [validation locale](/healthcare/clinical-validation/).

## Qui les fabrique

[[chart:fda_company]]

Les grands fabricants d'appareils d'imagerie sont en tête, aux côtés d'entreprises spécialisées en IA. Le Canada est présent par l'intermédiaire d'entreprises comme Clarius, établie en Colombie-Britannique.

## Ce que cela signifie

Les hôpitaux choisissent aujourd'hui parmi beaucoup plus de dispositifs d'IA qu'il y a cinq ans, et chacun doit encore être évalué localement avant son utilisation. Notre [liste de vérification pour l'approvisionnement](/healthcare/procurement-checklist/) et les [lignes directrices de la FDA sur les PCCP](/healthcare/fda-pccp/) sont de bons points de départ.
"""),
"/blog/us-federal-ai-documents-2026/": dict(title="Les organismes fédéraux américains ont écrit 73 % plus sur l'IA en 2026",
summary="Les organismes fédéraux américains ont publié 301 documents du Federal Register mentionnant l'IA en 2026, contre 174 pour toute l'année 2025. Les organismes de réglementation de la santé et des valeurs mobilières sont en tête.",
body="""
Le Federal Register est le journal quotidien du gouvernement américain pour les règles, les projets de règles, les avis et les documents présidentiels. Compter les documents qui mentionnent « artificial intelligence » est une mesure grossière mais honnête de la place de l'IA dans le travail réglementaire fédéral.

**En 2026, jusqu'au 3 décembre : 301 documents. Pour toute l'année 2025 : 174.**

[[chart:fr_monthly]]

## Qui écrit

[[chart:fr_agency]]

Le département de la Santé et des Services sociaux est en tête, ce qui concorde avec le travail de la FDA sur les dispositifs et l'intérêt de Medicare pour l'IA dans les décisions de couverture. La **Securities and Exchange Commission** arrive deuxième, signe que l'IA est maintenant un sujet courant dans les règles de marché et les obligations d'information. Le Commerce, l'Éducation et l'Énergie suivent.

## Quels types de documents

[[chart:fr_type]]

La plupart sont des **avis** : réunions, demandes d'information, collectes de renseignements. Les projets de règles et les **règles** définitives représentent environ le tiers. Douze étaient des **documents présidentiels**.

## Mises en garde

Un décompte par mot-clé ne mesure pas le fardeau réglementaire. Un document qui mentionne l'IA une fois en passant compte autant qu'une règle sur l'IA. Servez-vous-en comme d'une carte pour savoir où regarder, puis lisez les documents. Vous pouvez télécharger le tableau mensuel complet sous chaque graphique.
"""),
"/blog/who-buys-ai-in-canada/": dict(title="Qui achète de l'IA au Canada en ce moment",
summary="Le 3 décembre 2026, 13 des 951 avis ouverts sur CanadaBuys mentionnaient l'IA ou des termes connexes. Voici qui achète, et quoi.",
body="""
L'approvisionnement public est le point de rencontre entre les politiques sur l'IA et la réalité : un ministère décide qu'il a besoin d'un système et met par écrit ce qu'il attend. Nous avons parcouru chaque avis d'appel d'offres ouvert sur **CanadaBuys** le 3 décembre 2026.

**951 avis étaient ouverts. 13 mentionnaient l'IA, l'apprentissage automatique, les agents conversationnels ou les décisions automatisées** (selon notre recherche par mots-clés; quelques-uns n'ont qu'un lien ténu).

[[chart:cb_buyer]]

## Ce qui s'achète

Quelques avis se démarquent :

- Un défi de Solutions innovatrices Canada sur la **visibilité, la traçabilité et la gouvernance de la conformité des processus décisionnels de l'IA**, publié par SPAC.
- Une **invitation à se qualifier pour la liste fédérale de fournisseurs en IA**, qui préqualifie les fournisseurs pour de futurs travaux en IA.
- Une **demande de renseignements d'EDSC sur les technologies numériques accessibles, y compris les systèmes d'IA**, qui éclairera de futurs règlements sur l'accessibilité.
- Une demande de propositions de Financement agricole Canada sur **la voix, l'audio et l'accessibilité par l'IA**.
- L'**analyse des compétences en IA et en cybersécurité (CCAA)** du BSIF, et le **module conteneurisé de calcul haute performance et d'IA** de Services partagés Canada pour le Conseil national de recherches.

[[chart:cb_type]]

## Lire le signal

Deux thèmes reviennent : la **gouvernance** (traçabilité, qualification, compétences) et l'**accessibilité**. Le gouvernement n'achète pas seulement de l'IA; il achète la capacité de la contrôler, de l'expliquer et de la faire fonctionner pour tout le monde. Notre [Veille des appels d'offres](/procurement/tender-watch/) met cette liste à jour chaque semaine.
"""),
"/blog/who-leads-the-arena/": dict(title="La tête du classement des modèles d'IA a changé de mains plus de 20 fois",
summary="Sur 223 instantanés du classement public Arena, le modèle en tête a changé de mains plus de 20 fois. L'écart entre les modèles fermés et ouverts s'est resserré.",
body="""
L'Arena (anciennement LMSYS Chatbot Arena) classe les modèles de langage en demandant à des personnes de comparer deux réponses anonymes et de choisir la meilleure. Un membre de Kaggle, riyagarg0314, a compilé **223 instantanés du classement de mai 2023 à juillet 2026**. Nous nous en sommes servis pour poser deux questions.

## Qui a occupé la première place?

[[chart:arena_orgs]]

Les modèles d'OpenAI ont occupé la première place dans le plus grand nombre d'instantanés, suivis de ceux d'Anthropic et de Google. DeepSeek et xAI ont chacun mené brièvement. En trois ans, la tête du classement a changé de mains plus de vingt fois; aucun laboratoire n'y est resté longtemps.

## L'écart se resserre-t-il?

[[chart:arena_gap]]

Depuis la fin de 2023, le meilleur modèle propriétaire a obtenu une cote supérieure à celle du meilleur modèle sous licence ouverte. Au début de 2024, l'écart était d'environ **100 points**. En 2025 et en 2026, il s'est surtout situé entre **30 et 50 points**.

## Pourquoi les spécialistes de la gouvernance devraient s'y intéresser

- **Le choix d'un modèle n'est pas permanent.** Les contrats et les évaluations des risques devraient prévoir que le « meilleur » modèle change tous les quelques mois. Prévoyez de nouveaux essais lorsque vous en changez. Voir la [surveillance continue](/services/ongoing-oversight/).
- **Les modèles ouverts sont maintenant une option crédible** pour de nombreux usages, ce qui compte pour la résidence des données et la souveraineté.
- **Un classement n'est pas une évaluation de la sécurité.** Les votes de préférence mesurent l'utilité en conversation, pas la fiabilité sur vos tâches, l'équité ou la sécurité. Faites des essais sur vos propres scénarios.

Les cotes sont relatives à chaque instantané; comparez donc les formes et les écarts plutôt que les chiffres absolus d'une année à l'autre.
"""),
"/blog/what-ai-jobs-pay/": dict(title="Ce que rapportent les emplois en IA et en données, d'après 93 000 déclarations de salaire",
summary="Les ingénieurs en apprentissage automatique et les scientifiques appliqués gagnent le plus. Les postes entièrement à distance sont passés de la moitié au cinquième des déclarations entre 2022 et 2024.",
body="""
L'enquête salariale d'ai-jobs.net recueille les salaires déclarés pour des postes en données et en IA. Un membre de Kaggle, saurabhbadole, a publié **93 597 réponses de 2020 à 2025** sous une licence du domaine public.

## L'expérience paie, puis plafonne

[[chart:sal_exp]]

Le salaire médian a augmenté à tous les niveaux d'expérience de 2021 à 2024, puis a légèrement fléchi en 2025. Le passage du niveau débutant au niveau intermédiaire est le plus important.

## Les titres liés à l'IA rapportent une prime

[[chart:sal_titles]]

En 2025, les **scientifiques appliqués, les ingénieurs en apprentissage automatique, les chercheurs scientifiques et les ingénieurs en IA** avaient tous des salaires médians supérieurs à 175 000 $ US, bien au-dessus des analystes de données. Les titres comptent moins que le travail : les postes qui conçoivent et évaluent des modèles sont mieux payés que ceux qui produisent des rapports sur les données.

## Le lieu compte encore

[[chart:sal_country]]

Le salaire médian des postes dans des entreprises canadiennes était d'environ **113 000 $ US**, contre **150 000 $ US** aux États-Unis (d'après 919 réponses canadiennes en 2025).

## Le télétravail a reculé

[[chart:sal_remote]]

Les postes entièrement à distance représentaient environ la moitié des réponses en 2021 et en 2022, puis sont tombés à environ **un sur cinq** en 2024 et en 2025.

**Mise en garde :** il s'agit d'une enquête volontaire fondée sur des déclarations, fortement pondérée vers les États-Unis et vers 2024. Considérez-la comme un repère, pas comme un recensement du marché.
"""),
"/blog/canada-technical-talent-demand/": dict(title="Les taux de postes vacants dans les services techniques au Canada ont diminué de moitié depuis 2022",
summary="Le taux de postes vacants dans les services professionnels, scientifiques et techniques a culminé à 6,1 % en 2022. En août 2026, il était de 3,0 %, toujours au-dessus du taux de l'ensemble des industries.",
body="""
L'adoption de l'IA dépend des gens. L'enquête de Statistique Canada sur les postes vacants montre avec quelle intensité les employeurs recrutent. Notre fondateur publie la série mensuelle sur Kaggle; voici trois secteurs qui comptent pour le travail en IA.

[[chart:vac_rate]]

## Ce que montrent les chiffres

- Le secteur des **services professionnels, scientifiques et techniques** (qui comprend la conception de systèmes informatiques, le conseil et la R-D) a culminé à un **taux de postes vacants de 6,1 % en avril 2022**, pendant la vague d'embauche qui a suivi la pandémie.
- En **août 2026**, il était de **3,0 %**, soit environ la moitié du sommet, mais toujours au-dessus du taux de 2,8 % de l'ensemble des industries.
- **L'industrie de l'information et l'industrie culturelle** ont reculé davantage, à 1,8 %.

## Ce que cela signifie pour la gouvernance de l'IA

Des taux de postes vacants plus faibles facilitent l'embauche, mais les compétences en assurance de l'IA (essais, évaluation, risque et accessibilité) sont spécialisées et demeurent rares. Les organismes publics y investissent directement : le BSIF lance actuellement un appel d'offres pour une **analyse des compétences en IA et en cybersécurité**. Voir [Qui achète de l'IA au Canada](/blog/who-buys-ai-in-canada/).

Les données sont désaisonnalisées et couvrent les employeurs ayant une masse salariale. Elles ne permettent pas d'isoler les postes en IA; considérez-les comme un contexte pour l'ensemble du marché du travail technique.
"""),
}
