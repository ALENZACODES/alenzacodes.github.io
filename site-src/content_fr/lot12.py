# Traductions françaises, lot 12 : cadres et normes (normes, Canada, cadres internationaux, sécurité et provenance)

PAGES = {
"/frameworks/nist-ai-rmf/": dict(title="Le cadre de gestion des risques liés à l'IA du NIST (AI RMF 1.0)",
summary="Le cadre américain volontaire qui organise le travail sur les risques liés à l'IA en quatre fonctions : Govern, Map, Measure et Manage.",
body="""
Le NIST a publié l'**AI Risk Management Framework 1.0** le 26 janvier 2023. Il est volontaire, neutre quant au secteur et largement utilisé hors des États-Unis, y compris au Canada.

## Les caractéristiques d'une IA digne de confiance

Valide et fiable · Sûre · Sécurisée et résiliente · Responsable et transparente · Explicable et interprétable · Respectueuse de la vie privée · Équitable, avec gestion des biais préjudiciables.

## Les quatre fonctions

- **Govern (gouverner).** Une culture de gestion des risques : politiques, rôles, responsabilité, diversité du personnel et processus de dialogue avec les personnes touchées. Cette fonction traverse les trois autres.
- **Map (cartographier).** Établir le contexte : finalité prévue, utilisateurs, milieux, avantages et impacts possibles sur les personnes et l'organisation.
- **Measure (mesurer).** Analyser et suivre les risques par des méthodes quantitatives et qualitatives : essais, évaluation, vérification et validation (TEVV), et surveillance.
- **Manage (gérer).** Prioriser les risques et agir : les traiter, les transférer, les éviter ou les accepter; planifier la réponse et le rétablissement; documenter les décisions.

## Ressources complémentaires

- Le **AI RMF Playbook** propose des actions pour chaque sous-catégorie.
- Des **profils** adaptent le cadre à un cas d'usage ou à une technologie, comme le [profil IA générative](/frameworks/nist-genai-profile/).
- Des tables de correspondance relient le cadre à ISO/IEC 42001, aux principes de l'OCDE et à d'autres cadres.
"""),
"/frameworks/nist-genai-profile/": dict(title="Le profil IA générative du NIST (NIST AI 600-1)",
summary="Douze risques propres à l'IA générative ou aggravés par elle, avec des actions proposées arrimées à l'AI RMF.",
body="""
Le NIST a publié **AI 600-1, le profil IA générative**, en juillet 2024, en complément de l'[AI RMF](/frameworks/nist-ai-rmf/). Il nomme douze risques :

1. Information ou capacités CBRN (chimiques, biologiques, radiologiques et nucléaires)
2. **Confabulation** (contenu faux énoncé avec assurance, souvent appelé [hallucination](/glossary/hallucination/))
3. Contenu dangereux, violent ou haineux
4. Confidentialité des données
5. Impacts environnementaux
6. Biais préjudiciables ou homogénéisation
7. Configuration humain-IA (dépendance excessive, anthropomorphisme)
8. Intégrité de l'information
9. Sécurité de l'information
10. Propriété intellectuelle
11. Contenu obscène, dégradant ou abusif
12. Chaîne de valeur et intégration des composants

Pour chacun, le profil énumère des actions proposées sous Govern, Map, Measure et Manage, de la provenance des contenus aux essais avant le déploiement et à la divulgation des incidents.

## Notre façon de l'utiliser

La liste de risques du profil sert de colonne vertébrale aux plans d'essai de notre [évaluation d'un système](/services/single-system-assessment/), surtout la confabulation, la confidentialité et l'intégrité de l'information, qui orientent nos [spécialités d'essai](/services/testing-specialties/).
"""),
"/frameworks/iso-iec-42001/": dict(title="ISO/IEC 42001 : les systèmes de management de l'IA",
summary="La première norme internationale certifiable pour gérer l'IA de façon responsable à l'échelle d'une organisation.",
body="""
**ISO/IEC 42001:2023** précise les exigences d'un **système de management de l'IA** (SMIA). Elle suit la même structure de haut niveau qu'ISO/IEC 27001 pour la sécurité de l'information, de sorte que les organisations déjà certifiées 27001 peuvent l'intégrer.

## Ce qu'elle exige

- **Contexte et domaine d'application :** quels systèmes d'IA et quels rôles (développeur, fournisseur, utilisateur) sont visés.
- **Leadership :** une politique en matière d'IA, des rôles et responsabilités, l'engagement de la haute direction.
- **Planification :** l'évaluation et le traitement des risques liés à l'IA, et une **évaluation d'impact des systèmes d'IA** sur les personnes et la société.
- **Soutien et fonctionnement :** ressources, compétences, sensibilisation, processus documentés tout au long du cycle de vie de l'IA.
- **Évaluation des performances et amélioration :** surveillance, audit interne, revue de direction, actions correctives.

L'annexe A énumère des mesures de référence (politiques, organisation interne, ressources, évaluation d'impact, cycle de vie, données, information des parties intéressées, utilisation des systèmes d'IA et relations avec les tiers), et l'annexe B donne des conseils de mise en œuvre.

## Certification

Des organismes de certification accrédités peuvent certifier un SMIA. **ISO/IEC 42006:2025** fixe les exigences applicables à ces organismes. La certification démontre qu'un système de management fonctionne; elle ne certifie pas qu'un système d'IA particulier est sûr ou légal.

## Normes connexes

[ISO/IEC 23894](/frameworks/iso-iec-23894/) (gestion des risques), [ISO/IEC 42005](/frameworks/iso-iec-42005/) (évaluation d'impact), [ISO/IEC 22989 et 23053](/frameworks/iso-iec-22989-23053/) (concepts).
"""),
"/frameworks/iso-iec-23894/": dict(title="ISO/IEC 23894 : la gestion des risques liés à l'IA",
summary="Des conseils pour appliquer la gestion des risques d'ISO 31000 aux risques propres à l'IA.",
body="""
**ISO/IEC 23894:2023** donne des conseils sur la gestion des risques liés à l'IA. Elle adapte les principes, le cadre et le processus d'**ISO 31000** (management du risque) à l'IA, en ajoutant des sources de risque propres à l'IA comme le manque de transparence, la complexité de l'environnement, les problèmes de matériel, le niveau d'automatisation, l'apprentissage automatique lui-même et les enjeux du cycle de vie des systèmes.

Il s'agit d'une norme d'orientation, qui n'est pas certifiable à elle seule. Les organisations s'en servent généralement pour concevoir l'évaluation des risques qu'exige [ISO/IEC 42001](/frameworks/iso-iec-42001/), et pour s'aligner sur le [NIST AI RMF](/frameworks/nist-ai-rmf/).
"""),
"/frameworks/iso-iec-42005/": dict(title="ISO/IEC 42005 : l'évaluation d'impact des systèmes d'IA",
summary="Des orientations internationales, publiées en 2025, sur la façon d'évaluer les effets d'un système d'IA sur les personnes et la société.",
body="""
**ISO/IEC 42005:2025** fournit des orientations aux organisations qui réalisent des **évaluations d'impact des systèmes d'IA** : examiner comment un système d'IA et ses applications prévisibles peuvent toucher des personnes, des groupes et la société, de façon positive comme négative.

Elle précise quand évaluer (et réévaluer) au cours du cycle de vie, comment documenter l'évaluation, comment faire participer les parties prenantes, et comment intégrer ce travail à la gestion des risques et à l'évaluation d'impact qu'exige [ISO/IEC 42001](/frameworks/iso-iec-42001/).

Elle s'articule naturellement avec des évaluations juridiques comme l'[analyse d'impact sur les droits fondamentaux](/frameworks/eu-ai-act-fria/) de l'Union européenne, l'[évaluation de l'incidence algorithmique](/frameworks/canada-directive-adm/) du Canada et les analyses d'impact relatives à la protection des données au sens du RGPD.
"""),
"/frameworks/iso-iec-22989-23053/": dict(title="ISO/IEC 22989 et 23053 : concepts de l'IA et cadre de l'apprentissage automatique",
summary="Le vocabulaire commun des normes sur l'IA : ce que sont un système d'IA, un modèle et le cycle de vie.",
body="""
- **ISO/IEC 22989:2022** énonce les **concepts et la terminologie** de l'IA : système d'IA, agent d'IA, connaissance, apprentissage automatique, réseaux de neurones, caractéristiques de fiabilité, cycle de vie de l'IA et rôles des parties prenantes.
- **ISO/IEC 23053:2022** décrit un **cadre pour les systèmes d'IA fondés sur l'apprentissage automatique** : données, développement du modèle, entraînement, évaluation et composantes d'un système d'apprentissage automatique.

Ces normes sont le dictionnaire du reste de la famille ISO/IEC JTC 1/SC 42. Employer leurs termes dans vos politiques facilite la certification et les audits par la suite. Notre [glossaire](/glossary/) les suit lorsque c'est possible.
"""),
"/frameworks/canada-directive-adm/": dict(title="Canada : la Directive sur la prise de décisions automatisée et l'EIA",
summary="La règle du Conseil du Trésor qui oblige les institutions fédérales à évaluer et à encadrer les décisions automatisées concernant le public.",
body="""
La **Directive sur la prise de décisions automatisée** est entrée en vigueur le 1er avril 2019 et fait l'objet d'examens périodiques par le Secrétariat du Conseil du Trésor du Canada (SCT). Elle s'applique aux systèmes automatisés des institutions fédérales qui prennent ou appuient des décisions administratives concernant des clients, comme l'admissibilité à des prestations ou l'immigration.

## L'évaluation de l'incidence algorithmique (EIA)

Avant la mise en production, les institutions remplissent l'**EIA**, un questionnaire en ligne qui évalue le risque du système et les mesures d'atténuation. Le résultat est un **niveau d'incidence allant de I (peu d'incidence) à IV (incidence très élevée)**. Les EIA remplies sont publiées sur le Portail du gouvernement ouvert.

## Des exigences proportionnelles à l'incidence

- **Examen par les pairs** par des experts qualifiés (niveaux plus élevés).
- **Avis** aux personnes, en langage clair, indiquant qu'un système automatisé est utilisé.
- **Intervention humaine :** aux niveaux plus élevés, les décisions ne peuvent être prises sans points d'intervention humaine précis.
- **Explication** de la façon dont une décision a été prise et des raisons qui la motivent.
- **Essais et surveillance** visant les biais et les résultats imprévus, avant et pendant la production.
- **Qualité des données**, sécurité et documentation; **formation** du personnel; **recours** pour les personnes touchées.

## Pourquoi c'est important au-delà du gouvernement

L'EIA est l'un des outils publics d'évaluation d'impact les plus aboutis au monde, et ses questions constituent un bon modèle pour toute organisation. Les fournisseurs qui vendent à des ministères fédéraux devraient s'attendre à fournir ce dont l'EIA a besoin.
"""),
"/frameworks/canada-voluntary-code/": dict(title="Canada : le Code de conduite volontaire visant un développement et une gestion responsables des systèmes d'IA générative avancés",
short="Canada : le code de conduite volontaire sur l'IA générative avancée",
summary="Les engagements de 2023 du Canada pour les développeurs et les gestionnaires de systèmes d'IA générative avancés.",
body="""
Lancé par Innovation, Sciences et Développement économique Canada en **septembre 2023**, le code demande aux signataires de s'engager envers six résultats :

1. **Responsabilité :** un cadre de gestion des risques proportionné au système.
2. **Sécurité :** des évaluations des risques et des mesures d'atténuation avant le déploiement, y compris contre le mauvais usage.
3. **Justice et équité :** évaluer et atténuer les biais, au moyen de données d'entraînement diversifiées.
4. **Transparence :** publier de l'information sur les capacités et les limites, et rendre identifiable le contenu généré par l'IA.
5. **Surveillance humaine et suivi :** surveiller après le déploiement et déclarer les incidents.
6. **Validité et robustesse :** faire des essais approfondis et se protéger contre les attaques.

Des dizaines d'organisations l'ont signé, de jeunes pousses canadiennes à des multinationales. Le code demeure un point de référence dans le cadre de la stratégie [IA pour tous](/watch/canada-ai-for-all/) de 2026.
"""),
"/frameworks/canada-genai-guide/": dict(title="Canada : le Guide sur l'utilisation de l'IA générative au gouvernement fédéral",
summary="Les orientations du SCT à l'intention des fonctionnaires fédéraux qui utilisent l'IA générative, construites autour des principes FASTER.",
body="""
Le **Guide sur l'utilisation de l'intelligence artificielle générative** du Secrétariat du Conseil du Trésor aide les institutions fédérales à utiliser de façon responsable des outils comme les agents conversationnels et les assistants de rédaction. Il repose sur les principes **FASTER** :

- **Équitable (Fair) :** le contenu n'inclut ni n'amplifie de biais; il respecte les droits de la personne, l'accessibilité et l'équité procédurale.
- **Responsable (Accountable) :** l'institution assume la responsabilité du contenu et des décisions, et vérifie les résultats.
- **Sécurisé (Secure) :** l'infrastructure et les outils correspondent à la cote de sécurité de l'information; la vie privée est protégée.
- **Transparent :** les utilisateurs sont informés lorsqu'ils interagissent avec l'IA; le contenu généré par l'IA est signalé.
- **Éduqué (Educated) :** le personnel apprend les forces, les limites et l'utilisation responsable des outils.
- **Pertinent (Relevant) :** l'outil répond à un véritable besoin des utilisateurs et convient à la tâche.

Le guide met aussi en garde contre la saisie de renseignements sensibles ou protégés dans des outils publics et contre le recours à l'IA générative pour prendre des décisions au sujet de personnes. Il s'ajoute à la [Directive sur la prise de décisions automatisée](/frameworks/canada-directive-adm/) et à la Stratégie en matière d'IA pour la fonction publique fédérale.
"""),
"/frameworks/oecd-ai-principles/": dict(title="Les Principes de l'OCDE sur l'IA",
summary="La première norme intergouvernementale sur l'IA (2019, mise à jour en 2024), à laquelle adhèrent des dizaines de pays, dont le Canada.",
body="""
Adoptée en mai 2019 et mise à jour en mai 2024, la **Recommandation de l'OCDE sur l'intelligence artificielle** énonce cinq principes fondés sur des valeurs :

1. Croissance inclusive, développement durable et bien-être
2. Respect de la primauté du droit, des droits de la personne et des valeurs démocratiques, y compris l'équité et la vie privée
3. Transparence et explicabilité
4. Robustesse, sûreté et sécurité
5. Responsabilité

ainsi que cinq recommandations aux gouvernements : investir dans la recherche en IA; favoriser un écosystème d'IA inclusif; créer un environnement de gouvernance et de politiques interopérable; renforcer les capacités humaines et se préparer à l'évolution du marché du travail; et coopérer à l'échelle internationale.

La **définition d'un système d'IA** de l'OCDE (révisée en 2023) a été reprise presque mot pour mot par le règlement européen sur l'IA. L'**Observatoire des politiques de l'IA de l'OCDE (OECD.AI)** suit les politiques nationales en IA, et l'OCDE héberge le cadre de déclaration du [code de conduite d'Hiroshima du G7](/frameworks/g7-hiroshima-process/).
"""),
"/frameworks/unesco-recommendation/": dict(title="La Recommandation de l'UNESCO sur l'éthique de l'IA",
summary="La première norme mondiale sur l'éthique de l'IA, adoptée en 2021 par tous les États membres de l'UNESCO.",
body="""
La **Recommandation sur l'éthique de l'intelligence artificielle** de l'UNESCO a été adoptée en novembre 2021 par ses 193 États membres. Elle repose sur quatre valeurs (droits de la personne et dignité humaine; vivre dans des sociétés pacifiques, justes et interconnectées; diversité et inclusion; épanouissement de l'environnement et des écosystèmes) et dix principes, dont la proportionnalité, la sécurité, la vie privée, la gouvernance multipartite, la transparence, la surveillance humaine et la durabilité.

Elle se distingue par ses **domaines d'action politique**, qui couvrent le genre, la culture, l'éducation, la santé, le travail et l'environnement. L'UNESCO soutient sa mise en œuvre au moyen d'une **méthodologie d'évaluation de l'état de préparation** pour les pays et d'un outil d'**évaluation de l'impact éthique** pour l'achat public d'IA.
"""),
"/frameworks/council-of-europe-convention/": dict(title="La Convention-cadre du Conseil de l'Europe sur l'IA",
summary="Le premier traité international juridiquement contraignant sur l'IA, les droits de la personne, la démocratie et l'État de droit.",
body="""
La **Convention-cadre du Conseil de l'Europe sur l'intelligence artificielle et les droits de l'homme, la démocratie et l'État de droit** a été adoptée le 17 mai 2024 et ouverte à la signature le 5 septembre 2024. Parmi les signataires figurent l'Union européenne, le Royaume-Uni et les États-Unis, entre autres, et elle est ouverte aux États non européens.

## Ce qu'elle exige des parties

- Des mesures pour que les activités liées à l'IA tout au long du cycle de vie soient compatibles avec les droits de la personne, la démocratie et l'État de droit.
- Des principes, dont la dignité humaine et l'autonomie, la transparence et le contrôle, la responsabilité, l'égalité et la non-discrimination, la vie privée, la fiabilité et l'innovation sûre.
- L'évaluation des risques et des impacts, la documentation, les recours et les garanties procédurales pour les personnes touchées.

Elle s'applique pleinement aux autorités publiques; les parties choisissent comment traiter les risques du secteur privé. Elle entre en vigueur après cinq ratifications, dont celles de trois États membres du Conseil de l'Europe. Consultez le Bureau des traités pour la liste à jour des signatures et des ratifications.
"""),
"/frameworks/g7-hiroshima-process/": dict(title="Le processus d'Hiroshima du G7 sur l'IA et son code de conduite",
summary="Des principes directeurs et un code volontaire pour les organisations qui développent une IA avancée, avec des rapports publics hébergés par l'OCDE.",
body="""
Lancé sous la présidence japonaise du G7 en 2023, le **processus d'Hiroshima sur l'IA** a produit, le 30 octobre 2023, les *Principes directeurs internationaux* et un *Code de conduite international pour les organisations qui développent des systèmes d'IA avancés*.

Les onze actions du code comprennent le repérage et l'atténuation des risques tout au long du cycle de vie, la surveillance des mauvais usages après le déploiement, la communication publique des capacités et des limites, le partage responsable de l'information et la déclaration des incidents, des politiques de gouvernance et de gestion des risques liés à l'IA, des contrôles de sécurité, l'authentification et la provenance des contenus (comme le tatouage numérique), la priorité à la recherche sur les risques sociétaux et de sécurité, et le respect de la protection des données et de la propriété intellectuelle.

En 2025, l'OCDE a lancé un **cadre de déclaration**, et des organisations ont commencé à publier des rapports sur leur application du code, une source publique utile lorsqu'on évalue un fournisseur.
"""),
"/frameworks/un-ai-governance/": dict(title="Nations Unies : le Dialogue mondial et le Groupe scientifique sur l'IA",
summary="Les deux nouveaux organes de l'ONU consacrés à l'IA, créés en 2025, et ce qu'ils sont censés faire.",
body="""
En août 2025, l'Assemblée générale des Nations Unies a convenu de créer deux mécanismes, dans la foulée du **Pacte numérique mondial** de 2024 :

- Un **Groupe scientifique international indépendant sur l'IA**, un groupe d'experts qui publie des évaluations fondées sur des données probantes sur les possibilités, les risques et les impacts de l'IA, dans l'esprit du groupe d'experts sur le climat (GIEC).
- Un **Dialogue mondial sur la gouvernance de l'IA**, où les gouvernements et d'autres parties prenantes discutent de coopération internationale, en marge d'événements existants de l'ONU.

Ces mécanismes ne créent pas de règles contraignantes. Leur valeur tient à l'inclusion : la plupart des pays n'ont pas de siège à la table du G7 ni à celle des laboratoires de pointe, et le dialogue leur en donne un. Voir aussi la [Recommandation](/frameworks/unesco-recommendation/) de l'UNESCO et la plateforme AI for Good de l'UIT.
"""),
"/frameworks/international-ai-safety-report/": dict(title="Le Rapport international sur la sécurité de l'IA",
summary="La synthèse scientifique sur les risques de l'IA à usage général, présidée par Yoshua Bengio, publiée pour la première fois en 2025.",
body="""
Commandé après le sommet de Bletchley Park de 2023, le **Rapport international sur la sécurité de l'IA** réunit des experts indépendants désignés par des dizaines de pays et d'organisations internationales, sous la présidence de [Yoshua Bengio](/researchers/yoshua-bengio/). Un rapport intérimaire a paru en mai 2024, le premier rapport complet en janvier 2025, avant le Sommet pour l'action sur l'IA de Paris, et d'autres éditions et mises à jour ont suivi.

Il résume les données probantes sur ce que peut faire l'IA à usage général, les risques liés à une utilisation malveillante, les dysfonctionnements (y compris la fiabilité et les biais) et les effets systémiques (marché du travail, concentration, environnement, vie privée, droit d'auteur), ainsi que l'état des mesures techniques d'atténuation. Il ne formule délibérément aucune recommandation de politique.

Pour quiconque rédige une évaluation des risques, c'est la référence neutre qui fait le plus autorité sur les risques de l'IA de pointe.
"""),
"/frameworks/singapore-ai-verify/": dict(title="AI Verify de Singapour",
summary="Un cadre et une trousse libres de mise à l'essai de la gouvernance, conçus à Singapour et alignés sur les principes internationaux.",
body="""
**AI Verify** est un cadre d'essai et une trousse logicielle élaborés par l'Infocomm Media Development Authority (IMDA) de Singapour. Lancé en 2022 et rendu libre en 2023 sous l'égide de l'**AI Verify Foundation**, il combine des essais techniques (par exemple des mesures d'équité, de robustesse et d'explicabilité sur un modèle) et des vérifications de processus par rapport à des principes de gouvernance tirés de cadres internationaux.

La fondation a étendu ce travail à l'IA générative avec le **Project Moonshot**, une trousse de comparaison et d'essais adverses des grands modèles de langage, et a mené un **Global AI Assurance Pilot** qui jumelait des déployeurs et des testeurs.

C'est un bel exemple de gouvernance rendue vérifiable par des essais, et une référence utile pour concevoir les [essais](/services/testing-specialties/) d'une évaluation.
"""),
"/frameworks/c2pa-content-credentials/": dict(title="C2PA et les Content Credentials",
summary="Une norme technique ouverte qui montre d'où vient un contenu numérique et comment il a été modifié.",
body="""
La **Coalition for Content Provenance and Authenticity (C2PA)**, fondée en 2021 par des entreprises dont Adobe, Microsoft, Intel, Arm, Truepic et la BBC, publie une spécification ouverte de **provenance des contenus**.

## Comment ça fonctionne

Un **manifeste** C2PA est joint à une image, une vidéo, un fichier audio ou un document. Il consigne des assertions (qui l'a créé, avec quel outil, quelles modifications ont été apportées, si l'IA a été utilisée) et est **signé cryptographiquement**, ce qui permet de détecter toute altération. Les visionneuses l'affichent sous forme de **Content Credentials**. Comme les métadonnées peuvent être supprimées, la spécification prend aussi en charge des liaisons souples, comme des tatouages invisibles qui renvoient au manifeste.

## Pourquoi c'est important pour la conformité

La provenance est l'une des techniques que citent les organismes de réglementation pour marquer les contenus synthétiques, notamment en vertu de l'[article 50](/frameworks/eu-ai-act-transparency/) du règlement européen et de l'AI Transparency Act de la Californie. Le code de transparence de 2026 de l'Union européenne prévoit un marquage en plusieurs couches, auquel les métadonnées signées combinées à un tatouage numérique répondent couramment.
"""),
"/frameworks/owasp-llm-top-10/": dict(title="Le Top 10 de l'OWASP pour les applications de grands modèles de langage",
summary="Les dix risques de sécurité les plus critiques des applications fondées sur de grands modèles de langage (édition 2025).",
body="""
L'**OWASP GenAI Security Project** publie une liste très utilisée des risques des applications de grands modèles de langage. L'édition 2025 :

1. **Injection de consignes :** des entrées (directes ou cachées dans des documents et des pages Web) qui modifient le comportement du modèle.
2. **Divulgation de renseignements sensibles :** fuite de données personnelles, de secrets ou de renseignements d'affaires confidentiels.
3. **Chaîne d'approvisionnement :** modèles, jeux de données, modules d'extension et dépendances vulnérables ou altérés.
4. **Empoisonnement des données et du modèle :** données d'entraînement ou de réglage fin manipulées.
5. **Traitement inadéquat des sorties :** transmettre les sorties du modèle à d'autres systèmes sans validation.
6. **Autonomie excessive :** donner à un grand modèle de langage plus de permissions, d'outils ou d'autonomie que nécessaire.
7. **Fuite des consignes système :** exposition d'instructions qui contiennent des secrets ou des contrôles.
8. **Faiblesses des vecteurs et des plongements :** risques dans les chaînes de génération augmentée par récupération.
9. **Désinformation :** des sorties fausses ou trompeuses présentées comme des faits.
10. **Consommation illimitée :** coûts qui s'emballent ou déni de service.

Plusieurs de ces risques (2, 6, 9) sont au cœur de nos [spécialités d'essai](/services/testing-specialties/). Pour les menaces contre les modèles d'apprentissage automatique de façon plus générale, voir [MITRE ATLAS](/frameworks/mitre-atlas/).
"""),
"/frameworks/mitre-atlas/": dict(title="MITRE ATLAS",
summary="Une base de connaissances des tactiques et des techniques réelles utilisées par des adversaires contre les systèmes d'IA.",
body="""
**ATLAS** (Adversarial Threat Landscape for Artificial-Intelligence Systems) est tenu à jour par MITRE et calqué sur son cadre ATT&CK, très utilisé pour les cybermenaces. Il répertorie les **tactiques** (l'objectif de l'attaquant, comme la reconnaissance, l'accès au modèle d'apprentissage automatique ou l'exfiltration), les **techniques** (la façon d'y arriver, comme l'injection de consignes, l'évasion du modèle, l'empoisonnement des données ou l'inversion du modèle) et des **études de cas** tirées d'incidents réels et d'exercices d'essais adverses.

Les équipes de sécurité utilisent ATLAS pour modéliser les menaces qui pèsent sur les systèmes d'IA, planifier des exercices d'essais adverses et cartographier les mécanismes de détection. Combiné au [Top 10 de l'OWASP pour les grands modèles de langage](/frameworks/owasp-llm-top-10/), il fournit une liste de vérification pratique de la sécurité de l'IA.
"""),
}
