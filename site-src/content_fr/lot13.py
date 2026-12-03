# Traductions françaises, lot 13 : lois sur l'IA dans le monde (page d'accueil et Amérique du Nord)

SECTIONS = {
"/world/": dict(
title="Les lois sur l'IA dans le monde",
summary="Où en est chaque pays, province et État dans l'encadrement de l'intelligence artificielle, avec des liens vers les sources officielles.",
groups={"North America": "Amérique du Nord", "Europe": "Europe", "Asia-Pacific": "Asie-Pacifique", "Latin America": "Amérique latine", "Middle East and Africa": "Moyen-Orient et Afrique"},
intro="""
Aucun territoire n'encadre l'IA de la même façon. Certains adoptent des **lois complètes** (l'Union européenne, la Corée du Sud, le Vietnam). Certains rédigent des **lois-cadres ou de promotion** qui établissent une stratégie nationale assortie d'obligations légères (le Japon, Taïwan). Beaucoup s'appuient sur le **droit existant et des règles ciblées** pour les hypertrucages, les outils d'embauche ou l'usage dans le secteur public (le Canada, le Royaume-Uni, la plupart des États américains, l'Inde). Chaque page ci-dessous précise le modèle qui s'applique, ce qui est en vigueur et ce qu'il faut surveiller.
"""),
}

PAGES = {
"/world/canada/": dict(title="Canada (fédéral)", short="Canada (fédéral)",
summary="Aucune loi complète sur l'IA depuis que la LIAD est morte au Feuilleton en 2025. Le Canada encadre l'IA par le droit de la protection des renseignements personnels, des directives pour le secteur public, des codes volontaires et sa stratégie IA pour tous de 2026.",
body="""
**Modèle :** droit existant et mesures ciblées. **Ministre responsable :** ministre de l'Intelligence artificielle et de l'Innovation numérique (un nouveau portefeuille créé en 2025).

## Ce qui est en vigueur

- **Vie privée.** La *Loi sur la protection des renseignements personnels et les documents électroniques* (LPRPDE) s'applique aux données personnelles utilisées pour entraîner ou faire fonctionner l'IA dans le secteur privé. Le Commissariat à la protection de la vie privée a publié des principes pour l'IA générative.
- **Secteur public.** La [Directive sur la prise de décisions automatisée](/frameworks/canada-directive-adm/) du Conseil du Trésor oblige les institutions fédérales à remplir une évaluation de l'incidence algorithmique et à appliquer des mesures de protection proportionnées à l'incidence. La Stratégie en matière d'IA pour la fonction publique fédérale 2025–2027 fixe les priorités d'adoption.
- **Engagements volontaires.** Le [Code de conduite volontaire sur l'IA générative avancée](/frameworks/canada-voluntary-code/) (2023) a été signé par de nombreuses entreprises canadiennes et internationales.
- **Organismes de réglementation sectoriels.** Santé Canada pour les [instruments médicaux](/healthcare/health-canada-mlmd/), le BSIF pour les institutions financières fédérales, le Bureau de la concurrence pour le marketing trompeur.

## Ce qui a changé récemment

La *Loi sur l'intelligence artificielle et les données* (LIAD), qui faisait partie du projet de loi C-27, est morte au Feuilleton lors de la prorogation du Parlement en janvier 2025. En juin 2026, le gouvernement a publié la stratégie [IA pour tous](/watch/canada-ai-for-all/), qui promet une modernisation de la protection des renseignements personnels, une loi sur les préjudices en ligne, des mesures sur les hypertrucages et la sécurité des agents conversationnels, ainsi qu'une proposition de certification canadienne d'IA digne de confiance, mais pas de loi complète sur l'IA. L'[Institut canadien de la sécurité de l'intelligence artificielle](/institutes/national-ai-safety-institutes/) a été lancé en novembre 2024.

## À surveiller

Un nouveau projet de loi sur la protection des renseignements personnels dans le secteur privé; une loi sur les préjudices en ligne; la conception de toute certification d'IA digne de confiance.
"""),
"/world/ontario/": dict(title="Ontario", short="Ontario",
summary="L'Ontario encadre l'IA dans le secteur public en vertu du projet de loi 194, exige la divulgation de l'IA dans les offres d'emploi, et son commissaire à la protection de la vie privée est actif en matière d'IA en santé.",
body="""
**Modèle :** loi provinciale ciblée et orientations de l'organisme de réglementation.

## Ce qui est en vigueur

- **IA dans le secteur public.** La *Loi de 2024 visant à renforcer la cybersécurité et la confiance dans le secteur public* (projet de loi 194) a créé la *Loi de 2024 visant à renforcer la sécurité et la confiance en matière numérique*. Elle permet à la province d'exiger des entités du secteur public (dont les hôpitaux, les conseils scolaires et les sociétés d'aide à l'enfance) qu'elles divulguent leur utilisation de l'IA, adoptent des cadres de responsabilisation et gèrent les risques liés à l'IA, les détails étant fixés par règlement.
- **Fonction publique de l'Ontario.** Une directive sur l'utilisation responsable de l'intelligence artificielle encadre l'utilisation de l'IA par les ministères.
- **Embauche.** En vertu de la *Loi de 2024 visant à œuvrer pour les travailleurs, quatre*, les employeurs de 25 employés ou plus doivent indiquer dans leurs offres d'emploi publiées si l'IA est utilisée pour présélectionner, évaluer ou choisir les candidats, à compter du 1er janvier 2026.
- **Renseignements sur la santé.** La [LPRPS](/healthcare/phipa-and-ai/) régit les renseignements personnels sur la santé. Le Commissaire à l'information et à la protection de la vie privée (CIPVP) a publié des [orientations sur les scribes IA](/watch/ai-scribe-guidance-ontario-bc/) en janvier 2026 et, avec la Commission ontarienne des droits de la personne, a énoncé des principes pour une IA responsable : valide et fiable, sûre, protectrice de la vie privée, respectueuse des droits de la personne, transparente et responsable.

## À surveiller

Les règlements pris en vertu du projet de loi 194 qui préciseront les obligations de chaque type d'entité du secteur public.
"""),
"/world/quebec/": dict(title="Québec", short="Québec",
summary="La Loi 25 du Québec donne aux personnes le droit d'être informées des décisions entièrement automatisées et de les faire réviser.",
body="""
**Modèle :** loi sur la protection des renseignements personnels assortie de règles sur les décisions automatisées.

## Ce qui est en vigueur

- **Décisions automatisées.** Depuis le 22 septembre 2023, la loi québécoise sur la protection des renseignements personnels dans le secteur privé (modifiée par la *Loi 25*) oblige une organisation qui prend une décision **fondée exclusivement sur un traitement automatisé** de renseignements personnels à en informer la personne, à lui expliquer sur demande les renseignements, les principaux facteurs et les paramètres utilisés, et à lui permettre de présenter ses observations à une personne en mesure de réviser la décision. La loi sur l'accès applicable au secteur public prévoit une règle parallèle.
- **Les évaluations des facteurs relatifs à la vie privée** sont obligatoires avant d'acquérir ou de développer des systèmes d'information comportant des renseignements personnels.
- **Le profilage et les technologies permettant d'identifier, de localiser ou de profiler une personne** doivent être désactivés par défaut, et les personnes doivent être informées de leur utilisation.
- L'organisme de réglementation est la *Commission d'accès à l'information*.

## Pourquoi c'est important

Les règles du Québec sur les décisions automatisées sont les plus précises au Canada et s'appliquent à de nombreux usages de l'IA dans le crédit, l'assurance, l'embauche et les services. Le Conseil de l'innovation du Québec a aussi recommandé une loi-cadre sur l'IA.
"""),
"/world/british-columbia/": dict(title="Colombie-Britannique", short="Colombie-Britannique",
summary="La Colombie-Britannique n'a pas de loi propre à l'IA; le droit de la protection des renseignements personnels et les orientations du commissaire fixent les attentes, y compris pour les scribes IA.",
body="""
**Modèle :** droit existant et orientations de l'organisme de réglementation.

- **Secteur privé.** La *Personal Information Protection Act* (PIPA) régit les renseignements personnels, y compris les données utilisées par des outils d'IA.
- **Secteur public.** La *Freedom of Information and Protection of Privacy Act* (FIPPA) s'applique aux organismes publics, y compris les évaluations des facteurs relatifs à la vie privée.
- **Santé.** En janvier 2026, l'Office of the Information and Privacy Commissioner (OIPC) a publié des orientations et une liste d'autoévaluation pour les [scribes IA](/healthcare/ai-scribes/), mettant en garde contre le recours au consentement implicite pour l'enregistrement des patients.
- **Droits de la personne.** Le Human Rights Code de la Colombie-Britannique s'applique aux résultats discriminatoires d'outils automatisés en matière d'emploi, de logement et de services.

L'OIPC a aussi enquêté sur la reconnaissance faciale, conjointement avec d'autres commissaires, dans l'affaire Clearview AI (voir notre [fiche de risques](/risks/clearview-ai-canada/)).
"""),
"/world/alberta/": dict(title="Alberta", short="Alberta",
summary="L'Alberta s'appuie sur ses lois sur la protection des renseignements personnels et sur l'information sur la santé; son commissaire s'attend à une évaluation des facteurs relatifs à la vie privée avant l'utilisation de scribes IA.",
body="""
**Modèle :** droit existant et orientations de l'organisme de réglementation.

- **Secteur privé.** La *Personal Information Protection Act* (PIPA) s'applique à l'IA qui traite des renseignements personnels. La province modernise ses lois sur la protection des renseignements personnels.
- **Santé.** En vertu de la *Health Information Act*, les dépositaires doivent préparer une évaluation des facteurs relatifs à la vie privée et la soumettre à l'Information and Privacy Commissioner avant de mettre en œuvre de nouvelles pratiques ou de nouveaux systèmes, ce qui, selon le commissaire, inclut les scribes IA.
- **Politique économique.** L'Alberta courtise les investissements dans les centres de données d'IA, ce qui soulève des questions d'énergie et d'eau qui s'ajoutent à la gouvernance de l'IA.
"""),
"/world/united-states/": dict(title="États-Unis (fédéral)", short="États-Unis (fédéral)",
summary="Aucune loi fédérale complète sur l'IA. La politique fédérale favorise la déréglementation et cherche à primer les lois des États, tandis que les organismes appliquent le droit existant.",
body="""
**Modèle :** droit existant, décrets et orientations des organismes; les États comblent le vide.

## Politique fédérale

- **Janvier 2025.** Le décret 14179 a révoqué le décret de 2023 sur l'IA (EO 14110) et ordonné aux organismes de lever les obstacles à l'IA.
- **Avril 2025.** Les mémorandums M-25-21 et M-25-22 de l'OMB ont fixé des règles sur l'utilisation et l'achat d'IA par les organismes fédéraux, y compris des pratiques minimales pour l'IA « à incidence élevée ».
- **Juillet 2025.** L'*America's AI Action Plan* a fixé des priorités en matière d'innovation, d'infrastructure, de diplomatie internationale et de sécurité.
- **Décembre 2025.** Le [décret 14365](/watch/us-executive-order-14365/) a créé un groupe de travail chargé de contester les lois des États sur l'IA et a demandé un cadre national qui les primerait.

## Le droit fédéral qui s'applique

- **Protection des consommateurs.** L'interdiction des pratiques déloyales ou trompeuses prévue par la FTC Act vise les fausses allégations sur l'IA et les produits d'IA préjudiciables.
- **Le droit des droits civils, du crédit et de l'emploi** s'applique aux décisions automatisées (par exemple, les avis de refus prévus par l'Equal Credit Opportunity Act).
- **La TAKE IT DOWN Act (2025)** criminalise la publication d'images intimes non consensuelles, y compris les hypertrucages générés par l'IA, et oblige les plateformes à les retirer sur demande.
- **Organismes de réglementation sectoriels :** la [FDA](/healthcare/fda-ai-enabled-devices/) pour les dispositifs médicaux, les organismes de réglementation bancaire pour le risque lié aux modèles.

## Les États

La plupart des règles contraignantes sur l'IA viennent des États : voir la [Californie](/world/california/), le [Colorado](/world/colorado/), [New York](/world/new-york/), le [Texas](/world/texas/) et l'[Illinois](/world/illinois/).
"""),
"/world/california/": dict(title="Californie", short="Californie",
summary="La Californie a l'ensemble de lois sur l'IA le plus vaste aux États-Unis : transparence des modèles de pointe, agents conversationnels de compagnie, divulgation des données d'entraînement et règles sur les décisions automatisées.",
body="""
**Modèle :** de nombreuses lois et règles ciblées.

- **IA de pointe.** La *Transparency in Frontier Artificial Intelligence Act* (SB 53), signée en septembre 2025 et en vigueur depuis le 1er janvier 2026, oblige les grands développeurs de modèles de pointe à publier des cadres de sécurité et à déclarer les incidents de sécurité critiques, et protège les lanceurs d'alerte.
- **Agents conversationnels de compagnie.** La loi SB 243 (2025) oblige les exploitants d'agents conversationnels de compagnie à indiquer aux utilisateurs qu'ils parlent à une IA et à maintenir des protocoles pour répondre au risque d'automutilation, avec des protections supplémentaires pour les mineurs.
- **Données d'entraînement.** La loi AB 2013 oblige les développeurs de systèmes d'IA générative offerts en Californie à publier un résumé de leurs données d'entraînement.
- **Décisions automatisées.** Les règlements de la California Privacy Protection Agency sur les technologies de prise de décision automatisée en vertu de la CCPA appliquent des exigences relatives à l'ADMT à compter du 1er janvier 2027, dont des avis préalables, des droits de retrait et des évaluations des risques pour les décisions importantes.
- **Emploi.** Les règlements du Civil Rights Council sur les systèmes de décision automatisés en emploi sont entrés en vigueur en octobre 2025.
- **Provenance des contenus.** La *California AI Transparency Act* (SB 942) oblige les grands fournisseurs d'IA générative à offrir des outils de détection et à intégrer des mentions.

La Californie est aussi une cible fréquente des efforts fédéraux visant à primer les lois des États.
"""),
"/world/colorado/": dict(title="Colorado", short="Colorado",
summary="Le Colorado a remplacé sa loi de 2024 sur l'IA par une loi plus étroite sur la prise de décision automatisée, qui entre en vigueur le 1er janvier 2027.",
body="""
**Modèle :** loi ciblée sur les décisions automatisées.

La *Colorado AI Act* de 2024 (SB 24-205) n'est jamais entrée en vigueur. Après des reports et une suspension judiciaire, elle a été abrogée et remplacée par la loi **SB 26-189**, signée le 14 mai 2026 et en vigueur le **1er janvier 2027**. Voir notre [note de veille](/watch/colorado-replaces-ai-act/).

## Principales obligations de la loi SB 26-189

- S'applique aux technologies de prise de décision automatisée (ADMT) qui **influencent de façon importante une décision lourde de conséquences** concernant un consommateur.
- Avis avant l'utilisation, explication après une décision défavorable, et droits des consommateurs de faire corriger leurs données et de demander une révision.
- Aucun programme obligatoire de gestion des risques ni évaluation d'impact annuelle, contrairement à la loi de 2024.
- Application par le procureur général à titre de pratique commerciale déloyale, avec un droit de remédier aux manquements qui ne sont ni délibérés ni répétés.
"""),
"/world/new-york/": dict(title="New York", short="New York",
summary="La Ville de New York fait auditer les outils d'embauche fondés sur l'IA; l'État de New York encadre les développeurs de modèles de pointe en vertu de la loi RAISE à partir de 2027.",
body="""
**Modèle :** lois ciblées.

- **Local Law 144 de la Ville de New York.** Depuis juillet 2023, les employeurs et les agences de placement de la Ville de New York qui utilisent un *outil automatisé de décision en matière d'emploi* doivent le faire auditer chaque année par un auditeur indépendant pour déceler les biais, publier un résumé des résultats et en informer les candidats.
- **La loi RAISE.** Signée en décembre 2025 et finalisée en mars 2026, elle entre en vigueur le 1er janvier 2027. Les grands développeurs de modèles de pointe doivent publier et suivre des cadres de sécurité, publier des rapports de transparence et déclarer les incidents critiques à un nouveau bureau du Department of Financial Services. Voir notre [note de veille](/watch/new-york-raise-act-final/).
- **Services financiers.** Le Department of Financial Services a publié des orientations sur les risques de cybersécurité liés à l'IA pour les entités réglementées.
"""),
"/world/texas/": dict(title="Texas", short="Texas",
summary="La loi texane sur la gouvernance responsable de l'IA, en vigueur depuis le 1er janvier 2026, interdit certains usages préjudiciables et fixe des règles pour l'IA gouvernementale.",
body="""
**Modèle :** loi ciblée.

La *Texas Responsible Artificial Intelligence Governance Act* (TRAIGA, HB 149) a été signée en juin 2025 et est entrée en vigueur le **1er janvier 2026**.

- **Usages intentionnels interdits**, comme développer une IA pour inciter à l'automutilation ou au crime, produire du matériel d'abus sexuel d'enfants, ou exercer une discrimination illégale contre une catégorie protégée. L'intention compte : un effet discriminatoire ne suffit pas à lui seul.
- **Obligations du gouvernement.** Les organismes de l'État doivent informer les personnes lorsqu'elles interagissent avec une IA, et certains usages (comme la notation sociale et certaines formes d'identification biométrique) sont restreints.
- **Bac à sable.** Un bac à sable réglementaire permet aux entreprises de mettre l'IA à l'essai avec un certain allègement des règles de l'État.
- **Application** par le procureur général, avec une période d'avis et de correction; il n'existe pas de droit d'action privé.
"""),
"/world/illinois/": dict(title="Illinois", short="Illinois",
summary="L'Illinois encadre l'IA dans l'embauche, interdit la thérapie par l'IA sans professionnel agréé et a la loi sur la protection des données biométriques la plus stricte aux États-Unis.",
body="""
**Modèle :** lois ciblées.

- **Emploi.** Des modifications de l'*Illinois Human Rights Act* (HB 3773), en vigueur depuis le 1er janvier 2026, font de l'utilisation d'une IA discriminatoire dans l'embauche, la promotion ou les mesures disciplinaires une violation des droits civils, et obligent les employeurs à informer les travailleurs lorsque l'IA est utilisée.
- **Entrevues vidéo.** L'*Artificial Intelligence Video Interview Act* (2020) exige un avis, une explication et un consentement avant que l'IA n'analyse des entrevues vidéo.
- **Santé mentale.** La *Wellness and Oversight for Psychological Resources Act* (2025) interdit à l'IA d'offrir une thérapie ou de prendre des décisions thérapeutiques sans la participation d'un professionnel agréé.
- **Biométrie.** La *Biometric Information Privacy Act* (BIPA) exige un consentement écrit pour recueillir des empreintes faciales ou vocales et accorde aux personnes un droit d'action privé, ce qui a donné lieu à d'importants litiges contre des entreprises d'IA et de reconnaissance faciale.
"""),
}
