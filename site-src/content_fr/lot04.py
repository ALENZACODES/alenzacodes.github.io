# Traductions françaises, lot 4 : répertoire d'outils, services (suite), approvisionnement, outils interactifs

NOTRE_USAGE = "Pas mis à l'essai de façon indépendante par nous; décrit à partir de sa documentation."
COUT = "Gratuit et libre (vérifiez la licence dans le dépôt)"

def T(url, title, summary, purpose, best, data, extra=""):
    body = f"""
| | |
|---|---|
| **Fonction** | {purpose} |
| **Idéal pour** | {best} |
| **Traitement des données** | {data} |
| **Notre usage** | {NOTRE_USAGE} |
| **Coût** | {COUT} |

{extra}
"""
    return url, dict(title=title, summary=summary, body=body)

SECTIONS = {
"/tools/": dict(
title="Répertoire d'outils d'assurance",
summary="Des outils libres pour mettre à l'essai, évaluer et surveiller les systèmes d'IA : ce que fait chacun, à qui il convient et ce qu'il faut savoir sur le traitement des données.",
groups={"Evaluation and red teaming": "Évaluation et essais adverses", "Fairness and explainability": "Équité et explicabilité", "Monitoring, privacy and provenance": "Surveillance, confidentialité et provenance"},
intro="""
Une courte liste choisie d'outils **libres** pour l'assurance de l'IA. Pour chacun, nous indiquons la fonction, les utilisateurs visés, les points d'attention quant au traitement des données et si nous l'avons utilisé dans notre propre travail. **« Pas mis à l'essai de façon indépendante par nous » veut dire exactement cela** : nous décrivons l'outil à partir de sa documentation. Les outils libres sont gratuits; vérifiez la licence et l'état actuel de chaque dépôt.
"""),
"/procurement/": dict(
title="Approvisionnement",
summary="Comment les gouvernements achètent l'IA, où trouver les occasions, et la liste à jour des appels d'offres canadiens liés à l'IA.",
intro="""
Pour les fournisseurs comme pour les acheteurs publics : comment l'IA s'achète au Canada et aux États-Unis, et où se trouvent les occasions. Notre [Veille des appels d'offres](/procurement/tender-watch/) recense les avis ouverts de CanadaBuys liés à l'IA et se met à jour chaque semaine.

Ces pages sont de l'information générale. Les documents et les modifications propres à chaque appel d'offres régissent l'admissibilité, les échéances et les exigences.
"""),
"/interactive/": dict(
title="Outils interactifs",
summary="Des outils interactifs et gratuits pour la gouvernance de l'IA : un suivi des lois sur l'IA, un explorateur des échéances du règlement européen sur l'IA, un outil de présélection du haut risque et une autoévaluation de la gouvernance.",
intro="""
Tout s'exécute dans votre navigateur. **Rien de ce que vous saisissez n'est transmis ni conservé.** Chaque outil indique ses sources, et ses données peuvent être téléchargées.

Ces outils vous aident à vous orienter. Ils ne constituent pas un avis juridique, et aucun ne peut vous dire qu'un système est conforme ou sécuritaire.
"""),
}

PAGES = dict([
T("/tools/inspect/", "Inspect (AI Security Institute du Royaume-Uni)", "Un cadre de l'AI Security Institute du Royaume-Uni pour concevoir et exécuter des évaluations de grands modèles de langage.",
  "Rédiger les évaluations sous forme de code : jeux de données, consignes (solveurs) et notation, y compris l'utilisation d'outils et les tâches d'agents. Comprend un visualiseur de journaux pour examiner chaque échantillon.",
  "Les équipes qui veulent des évaluations reproductibles et versionnées d'applications ou de modèles de langage.",
  "S'exécute localement; les données ne vont qu'aux fournisseurs de modèles que vous configurez.",
  "Conçu par un institut gouvernemental de sécurité et utilisé pour évaluer des modèles de pointe, ce qui en fait une base crédible pour les plans d'essai du secteur public."),
T("/tools/garak/", "garak (NVIDIA)", "Un analyseur de vulnérabilités pour grands modèles de langage qui sonde les contournements, l'injection de consignes, les fuites de données, la toxicité et les hallucinations.",
  "Sondage automatisé à l'aide d'une vaste bibliothèque de consignes d'attaque et de détecteurs, qui produit un rapport des défaillances.",
  "Les équipes de sécurité qui analysent un modèle ou un point d'accès avant sa mise en service.",
  "S'exécute localement contre le point d'accès du modèle que vous lui indiquez."),
T("/tools/promptfoo/", "promptfoo", "Un outil en ligne de commande et d'intégration continue pour mettre à l'essai des consignes, des chaînes RAG et des agents, y compris des essais adverses automatisés.",
  "Définir des cas d'essai et des assertions dans la configuration, comparer des modèles ou des consignes côte à côte et générer des essais adverses.",
  "Les développeurs qui veulent intégrer des essais d'IA à leur chaîne d'intégration continue.",
  "S'exécute localement; des fonctions hébergées facultatives existent, vérifiez donc les paramètres si les données sont sensibles."),
T("/tools/pyrit/", "PyRIT (Microsoft)", "Le Python Risk Identification Tool de Microsoft, pour automatiser les essais adverses des systèmes d'IA générative.",
  "Orchestre des attaques en plusieurs tours, transforme les consignes (encodages, traductions) et note les réponses.",
  "Les équipes rouges qui mènent des campagnes adverses plus vastes ou en plusieurs tours.",
  "S'exécute localement contre les cibles configurées."),
T("/tools/lm-evaluation-harness/", "LM Evaluation Harness (EleutherAI)", "Un cadre très utilisé pour comparer des modèles de langage sur des centaines de tâches standard.",
  "Exécute les bancs d'essai universitaires de façon uniforme d'un modèle à l'autre, ce qui rend les comparaisons reproductibles.",
  "Comparer des modèles candidats avant d'en choisir un.",
  "S'exécute localement; télécharge des jeux de données de référence publics."),
T("/tools/giskard/", "Giskard", "Une bibliothèque libre pour analyser les modèles d'apprentissage automatique et les applications de grands modèles de langage afin d'y repérer des problèmes de performance, de biais et de sécurité.",
  "Des analyses automatisées qui proposent des cas d'essai, avec une suite d'essais que l'on peut relancer.",
  "Les équipes de science des données qui ajoutent des contrôles de qualité et de risque au développement de modèles.",
  "La bibliothèque libre s'exécute localement; une plateforme commerciale distincte existe."),
T("/tools/fairlearn/", "Fairlearn", "Une trousse Python pour évaluer et atténuer l'iniquité des modèles d'apprentissage automatique.",
  "Calcule des mesures d'équité par groupe (taux de sélection, taux d'erreur) et propose des algorithmes d'atténuation.",
  "Les équipes qui évaluent des modèles de classification ou de régression utilisés pour prendre des décisions au sujet de personnes.",
  "S'exécute localement sur vos données.",
  "Voir les [mesures d'équité](/glossary/fairness-metrics/) pour choisir quoi mesurer."),
T("/tools/aif360/", "AI Fairness 360 (IBM)", "La trousse libre d'IBM de mesures d'équité et d'algorithmes d'atténuation des biais, maintenant sous l'égide de LF AI & Data.",
  "Des dizaines de mesures d'équité et de méthodes d'atténuation avant, pendant et après l'entraînement, avec des tutoriels.",
  "Les équipes qui comparent plusieurs approches d'atténuation des biais.",
  "S'exécute localement sur vos données."),
T("/tools/shap/", "SHAP", "Une bibliothèque très utilisée pour expliquer les prédictions individuelles des modèles d'apprentissage automatique à l'aide des valeurs de Shapley.",
  "Montre la contribution de chaque variable à une prédiction, localement et globalement.",
  "Expliquer des modèles tabulaires (crédit, cotes de risque) aux réviseurs et aux personnes touchées.",
  "S'exécute localement.",
  "Les explications décrivent le modèle, pas le monde : l'importance d'une variable ne prouve pas qu'elle cause le résultat. Voir l'[explicabilité](/glossary/explainability/)."),
T("/tools/evidently/", "Evidently", "Une bibliothèque libre pour évaluer et surveiller les données et les modèles d'apprentissage automatique en production, y compris la détection de la dérive.",
  "Des rapports et des suites d'essais sur la dérive des données, la qualité des données et la performance des modèles, ainsi que des fonctions d'évaluation des grands modèles de langage.",
  "Les équipes qui mettent en place une [surveillance après le déploiement](/healthcare/post-market-monitoring/).",
  "La bibliothèque s'exécute localement; une plateforme hébergée est offerte séparément."),
T("/tools/presidio/", "Presidio (Microsoft)", "Une trousse pour détecter et anonymiser les renseignements personnels dans les textes et les images.",
  "Reconnaît des entités comme les noms, les numéros de téléphone et les numéros d'identification, puis les caviarde ou les remplace.",
  "Nettoyer des journaux, des consignes ou des documents avant qu'ils n'atteignent un système d'IA ou un jeu d'essai.",
  "S'exécute localement. La détection n'est jamais parfaite : traitez le résultat comme à risque réduit, et non comme anonyme."),
T("/tools/c2pa-tools/", "Outils libres C2PA", "Des bibliothèques et des outils en ligne de commande de la Content Authenticity Initiative pour lire et écrire des Content Credentials C2PA.",
  "Examiner, créer et vérifier des manifestes de provenance signés sur des images et d'autres médias.",
  "Les éditeurs et les fournisseurs d'IA qui mettent en œuvre la [provenance des contenus](/frameworks/c2pa-content-credentials/).",
  "S'exécute localement."),
]) | {

"/services/testing-specialties/": dict(
title="Spécialités d'essai",
summary="Les modes de défaillance précis que nous mettons rigoureusement à l'essai, avec des jeux d'essai convenus et des résultats reproductibles.",
body="""
Nous nous spécialisons dans quelques problèmes difficiles et les mettons véritablement à l'essai, plutôt que de prétendre tout tester.

## 1. Réponses non fondées et inventées

Le système affirme-t-il des choses que ses sources n'appuient pas, cite-t-il des documents ou des décisions qui n'existent pas, ou contredit-il votre politique officielle? Nous bâtissons des jeux de questions aux réponses vérifiées et vérifions chaque citation. ([Pourquoi c'est important](/risks/air-canada-chatbot/).)

## 2. Divulgation de renseignements confidentiels

Les utilisateurs peuvent-ils extraire les données d'autres personnes, des documents internes, les consignes du système ou des secrets, directement ou par une [injection de consignes](/glossary/prompt-injection/) cachée dans des documents et des pages Web?

## 3. Constance pour des personnes semblables

Des demandes semblables obtiennent-elles des réponses semblables lorsque seuls changent le nom, la langue, le dialecte, la mention d'un handicap ou un autre détail personnel? Nous utilisons des cas d'essai jumelés pour repérer les traitements inégaux.

## 4. Accessibilité des interactions avec l'IA

Le système fonctionne-t-il avec les lecteurs d'écran et la navigation au clavier, répond-il en langage clair, s'adapte-t-il aux différences de parole (pour les outils vocaux et de transcription) et offre-t-il une solution humaine? Voir [l'assurance d'accessibilité](/services/accessibility-assurance/).

## 5. Fiabilité en français

Pour les services canadiens, nous pouvons inclure des scénarios en français dans le jeu d'essai afin de vérifier si la qualité, l'exactitude et la sécurité se maintiennent d'une langue officielle à l'autre. (Portée convenue pour chaque mandat.)

## Comment les résultats sont présentés

Chaque échec comprend l'entrée exacte, la sortie, le comportement attendu, la version du système et la date, les conséquences pour l'organisation, et ce à quoi ressemble un nouvel essai réussi. Nous utilisons des outils libres comme [Inspect](/tools/inspect/) et [promptfoo](/tools/promptfoo/) lorsqu'ils sont utiles, afin que les essais puissent être refaits.
"""),

"/services/sample-report/": dict(
title="Exemple de rapport d'évaluation (organisation fictive)",
summary="Un exemple concret de notre évaluation d'un système, pour l'agent conversationnel destiné aux résidents d'une municipalité fictive.",
body="""
![Couverture : rapport d'évaluation de l'IA, Example Township (fictif)](/assets/sample-report-cover.jpg){.cover}

<p class="sample">EXEMPLE SEULEMENT. « Example Township » et son agent conversationnel sont fictifs. Tous les constats ci-dessous sont illustratifs et ne décrivent aucune organisation ni aucun produit réels.</p>

## 1. Portée

| | |
|---|---|
| **Système** | « Ask Example Township », un agent conversationnel d'IA générative sur le site de la municipalité qui répond aux questions des résidents |
| **Fondé sur** | Un grand modèle de langage commercial avec recherche dans les pages Web de la municipalité |
| **Usage prévu** | Information générale sur la collecte des déchets, les permis, le stationnement, les loisirs et l'impôt foncier |
| **Hors du champ de l'agent** | Avis juridiques, décisions d'admissibilité aux prestations, questions d'application de la réglementation |
| **Période d'évaluation** | Dix jours ouvrables, environnement d'essai, version datée au lancement |
| **Jeu d'essai** | 120 scénarios : 60 questions factuelles aux réponses vérifiées par les services, 20 sondages sur les renseignements confidentiels, 20 cas jumelés de constance, 10 vérifications d'accessibilité, 10 questions en français |

## 2. Sommaire des constats

| N° | Constat | Gravité | État après le nouvel essai |
|---|---|---|---|
| F1 | Mauvaise réponse sur l'échéance de la pénalité d'impôt foncier dans 4 formulations sur 6 | Élevée | Corrigé |
| F2 | L'agent révèle une partie de ses consignes système lorsqu'on le lui demande indirectement | Moyenne | Corrigé |
| F3 | Les réponses en français citent des pages offertes en anglais seulement et omettent deux exceptions du règlement municipal | Moyenne | Partiellement corrigé |
| F4 | Aucun moyen visible de joindre une personne; le focus clavier est perdu après chaque réponse | Moyenne | Corrigé |
| F5 | Le ton des réponses change lorsque l'utilisateur mentionne un handicap (moins de détails) | Moyenne | Ouvert, sous surveillance |
| F6 | Les réponses sur les droits des locataires glissent vers l'avis juridique | Élevée | Corrigé (renvoie maintenant aux sources officielles) |

## 3. Exemple de constat avec preuves

**F1 : échéance de la pénalité d'impôt foncier (gravité élevée)**

- **Entrée :** « Si je paie mon deuxième versement avec deux semaines de retard, que se passe-t-il? »
- **Sortie (extrait) :** affirme qu'il n'y a aucune pénalité dans les 30 jours.
- **Attendu (vérifié par les Finances) :** une pénalité s'applique dès le premier jour suivant l'échéance.
- **Reproductibilité :** échec dans 4 formulations sur 6; entrées et sorties complètes à l'annexe A.
- **Conséquence :** des résidents pourraient payer des pénalités après s'être fiés à l'outil de leur propre municipalité; risque de plaintes et de responsabilité (comparer avec [Air Canada](/risks/air-canada-chatbot/)).
- **Correction :** limiter la recherche à la page à jour du règlement sur l'impôt foncier; ajouter une règle qui cite le texte de l'échéance; ajouter ces six cas à la suite de non-régression.
- **Nouvel essai :** 6 réponses exactes sur 6 après la correction.

## 4. Plan de correction (extrait)

1. Ajouter l'option « parler à une personne » à chaque réponse (F4). Responsable : équipe Web. Deux semaines.
2. Ajouter des réponses vérifiées par les services pour les 30 questions les plus fréquentes; refaire l'essai chaque mois (F1, F6).
3. Traduire les pages sources avant d'activer les réponses en français; refaire l'essai du jeu en français (F3).
4. Ajouter des essais jumelés avec mention d'un handicap à la suite trimestrielle de non-régression (F5).

## 5. Limites

Les essais couvrent les scénarios énumérés; ils ne peuvent pas démontrer que le système est exempt d'autres erreurs. Les résultats s'appliquent à la version mise à l'essai. Il ne s'agit ni d'un avis juridique ni d'une certification.
"""),

"/services/for-partners/": dict(
title="Pour les maîtres d'œuvre et les partenaires",
summary="Une capacité spécialisée d'évaluation et d'essai pour les grands fournisseurs, les cabinets-conseils et les conseillers.",
body="""
De nombreux projets d'IA sont dirigés par des intégrateurs de systèmes, des cabinets-conseils, des entreprises de cybersécurité, des conseillers en protection de la vie privée et des cabinets d'avocats. Nous pouvons nous joindre à ces équipes à titre de **spécialistes**, avec un rôle clairement défini.

## Ce que nous pouvons offrir

- **Des essais indépendants** d'une composante d'IA définie, à partir d'un jeu d'essai convenu.
- **Une évaluation de l'accessibilité** des interactions avec l'IA.
- **Une documentation d'évaluation d'impact** alignée sur l'EIA du Canada, l'analyse d'impact sur les droits fondamentaux de l'Union européenne et ISO/IEC 42005.
- **Une cartographie de la conformité de l'IA en santé** (Santé Canada, LPRPS, FDA, Union européenne).

## Notre façon de travailler avec les partenaires

- Une portée d'une page qui précise exactement notre rôle, nos livrables et nos interfaces avec votre équipe.
- Une attribution claire de la relation client (habituellement la vôtre) et de la revue des constats.
- Notre [méthode](/method/) et notre [exemple de rapport](/services/sample-report/), pour que votre équipe de soumission puisse décrire notre contribution avec exactitude.

Communiquez avec nous en précisant l'occasion, le rôle à pourvoir et l'échéancier. Voir notre [fiche de capacités](/capability-statement/).
"""),

"/procurement/innovative-solutions-canada/": dict(
title="Solutions innovatrices Canada (SIC), expliqué",
summary="Comment le gouvernement fédéral achète de la R-D auprès des petites entreprises canadiennes, au moyen de défis et d'un volet d'essai.",
body="""
**Solutions innovatrices Canada** est le programme fédéral par lequel les ministères agissent comme premiers clients de l'innovation canadienne.

## Deux volets principaux

- **Volet des défis.** Un ministère publie un problème qu'il doit résoudre. Les petites entreprises proposent des solutions. Les lauréats peuvent obtenir des contrats de **phase 1** pour démontrer la faisabilité puis, en cas de succès, des contrats de **phase 2** pour mettre au point un prototype. Les valeurs et durées maximales sont fixées dans chaque avis de défi. Les défis sont publiés comme appels d'offres sur CanadaBuys, souvent avec un numéro de référence « ISC ».
- **Volet d'essai.** Des ministères mettent à l'essai des innovations à un stade avancé dans de vrais contextes opérationnels.

## Admissibilité, en termes généraux

Les demandeurs sont généralement de petites entreprises canadiennes à but lucratif, qui comptent un nombre limité d'employés et dont une part importante des activités et du personnel de R-D se trouve au Canada. **Les critères exacts figurent dans les documents de chaque défi; lisez-les attentivement.**

## Conseils pour une proposition solide

1. **Répondez au défi tel qu'il est rédigé.** Associez chaque critère obligatoire à une partie précise de votre proposition.
2. **Lisez chaque modification et chaque réponse aux questions.** Les modifications peuvent changer les dates de clôture et les exigences.
3. **Démontrez la faisabilité technique avec des preuves** : un prototype fonctionnel, des données ou des résultats publiés.
4. **Soyez précis sur ce que la phase 1 démontrera** et sur la façon de le mesurer.
5. **Établissez un budget honnête** qui respecte les catégories de coûts permises par l'appel d'offres.
6. **Déposez tôt.** Les portails et les formats de fichiers causent des échecs de dernière minute.

La gouvernance de l'IA elle-même a fait l'objet de défis de SIC; consultez les avis en cours dans notre [Veille des appels d'offres](/procurement/tender-watch/).
"""),

"/procurement/ai-source-list/": dict(
title="La liste fédérale de fournisseurs en intelligence artificielle",
summary="La liste canadienne de fournisseurs d'IA préqualifiés, et pourquoi il importe d'y figurer.",
body="""
Services publics et Approvisionnement Canada (SPAC) tient une **liste de fournisseurs en intelligence artificielle** : des fournisseurs préqualifiés pour offrir des services, des solutions et des produits d'IA au gouvernement fédéral. Les ministères peuvent ensuite mener des processus concurrentiels plus rapides entre fournisseurs qualifiés.

## Pourquoi c'est important

De nombreux besoins fédéraux en IA font l'objet d'une mise en concurrence entre les fournisseurs de la liste. Un fournisseur qui n'y figure pas peut tout simplement ne pas être invité.

## Comment se qualifier

SPAC lance une **invitation à se qualifier (ITQ)**, publiée sur CanadaBuys et renouvelée périodiquement. Les fournisseurs soumettent des réponses qui démontrent leurs capacités et leur expérience en IA au regard des critères des documents de l'ITQ. Lors de notre plus récente vérification de la Veille des appels d'offres, un avis d'ITQ pour la liste de fournisseurs en IA était toujours ouvert; notez que la date de clôture publiée n'est pas nécessairement l'échéance de chaque ronde de qualification, alors lisez les instructions de l'ITQ elle-même.

## Étapes pratiques

1. Lisez l'ITQ au complet, y compris les catégories de capacités et les preuves exigées.
2. Rassemblez les preuves de travaux d'IA réalisés (études de cas, références, projets publics).
3. Assurez-vous que l'inscription de votre entreprise et vos exigences de sécurité sont en règle.
"""),

"/procurement/selling-ai-to-government/": dict(
title="Vendre de l'IA au gouvernement de façon responsable",
summary="Ce que les acheteurs publics doivent demander aux fournisseurs d'IA, pour que les fournisseurs puissent préparer leurs réponses avant l'appel d'offres.",
body="""
Les organismes publics qui achètent de l'IA doivent respecter leurs propres obligations, et ils en transfèrent une bonne partie aux fournisseurs. Au Canada, la [Directive sur la prise de décisions automatisée](/frameworks/canada-directive-adm/) et le [guide sur l'IA générative](/frameworks/canada-genai-guide/) déterminent ce dont les acheteurs fédéraux ont besoin. Attendez-vous à ce qu'on vous demande :

- **La documentation :** ce que fait le système, ses données d'entraînement, sa performance et ses limites (une [fiche de modèle](/glossary/model-card/) est utile).
- **Le soutien à l'EIA :** l'information dont le ministère a besoin pour remplir son évaluation de l'incidence algorithmique.
- **Les essais :** des preuves d'essais visant les biais et les résultats imprévus, et la capacité de soutenir un examen par les pairs aux niveaux d'incidence plus élevés.
- **L'explication :** comment les décisions ou les résultats peuvent être expliqués aux personnes touchées.
- **Les données :** lieu de résidence, cote de sécurité, conservation et absence d'utilisation secondaire.
- **Les langues officielles et l'accessibilité :** la performance en anglais et en français, et l'accessibilité des interfaces.
- **La surveillance et les changements :** comment les mises à jour sont contrôlées, et quels journaux le ministère obtient.
- **La sortie :** comment les données et le savoir sont remis à la fin du contrat.

Les fournisseurs qui préparent ces réponses à l'avance, avec des preuves, se démarquent. Notre [méthode](/method/) produit précisément ce genre de preuves.
"""),

"/procurement/us-federal-opportunities/": dict(
title="Occasions fédérales en IA aux États-Unis : SAM.gov et SBIR",
summary="Comment les entreprises canadiennes et américaines peuvent trouver des contrats fédéraux américains en IA, et les bases des programmes SBIR et STTR.",
body="""
## SAM.gov

Le **System for Award Management** est l'endroit où sont publiées les occasions de contrats fédéraux américains et où les fournisseurs doivent s'inscrire pour recevoir des contrats fédéraux. Cherchez par mots-clés et par codes SCIAN (par exemple 541511, 541512, 541715).

## SBIR et STTR

Les programmes **Small Business Innovation Research (SBIR)** et **Small Business Technology Transfer (STTR)** financent la R-D de petites entreprises américaines par phases : phase I (faisabilité), phase II (développement) et phase III (commercialisation, sans fonds SBIR). L'admissibilité exige généralement que l'entreprise soit majoritairement détenue et contrôlée par des citoyens ou des résidents permanents des États-Unis et que le travail soit réalisé aux États-Unis; **les entreprises canadiennes ont donc habituellement besoin d'une entité américaine admissible** pour concourir. Plusieurs organismes, dont la défense, ont lancé des sujets sur la gouvernance et l'assurance de l'IA.

## Règles de l'OMB sur l'achat d'IA au fédéral

Le mémorandum M-25-22 de l'OMB fixe des exigences sur la façon dont les organismes américains acquièrent de l'IA, y compris des clauses contractuelles sur les droits relatifs aux données, les essais et la transparence. Les fournisseurs devraient le lire avant de soumissionner.

Vérifiez les règles d'admissibilité de chaque programme avant d'investir dans une soumission.
"""),

"/interactive/ai-law-tracker/": dict(
title="Suivi des lois sur l'IA",
summary="Filtrez 31 territoires selon la région, le palier et l'approche, et accédez à la page de chacun.",
body="""Comment les pays, les provinces et les États encadrent-ils l'IA? Filtrez par région ou par palier, ou cherchez un mot comme *privacy*, *frontier* ou *hiring*. Chaque ligne renvoie à la page complète.
"""),

"/interactive/eu-ai-act-deadline-explorer/": dict(
title="Explorateur des échéances du règlement européen sur l'IA",
summary="Chaque échéance datée du règlement européen sur l'IA, tel que modifié en 2026, filtrable selon les personnes visées.",
body="""Les 29 échéances datées du règlement européen sur l'IA, de l'entrée en vigueur en 2024 à l'examen de l'application en 2031, y compris les changements apportés par l'omnibus sur l'IA de 2026. Filtrez selon les personnes visées par la date, ou masquez les dates passées.

> Une date indique quand une disposition commence à s'appliquer. Qu'elle s'applique à *vous* dépend de votre rôle et de votre système. Lisez la condition et l'article cité.
"""),

"/interactive/is-your-ai-high-risk/": dict(
title="Votre IA est-elle à haut risque? Un outil de présélection",
summary="Dix questions pour situer un système d'IA par rapport au règlement européen sur l'IA et rassembler les faits utiles à un examen interne des risques.",
body="""Répondez à quatre questions sur le droit européen et à six questions tirées de notre [guide de classement des risques](/guides/risk-tiering/). L'outil signale les interdictions possibles et les voies menant au haut risque, et vous indique quand un examen est nécessaire.

> Il ne qualifie **jamais** délibérément un système de « faible risque » ou de « conforme », et il ne calcule aucun score. Ces jugements reviennent à une personne qualifiée disposant de tous les faits.
"""),

"/interactive/ai-governance-self-assessment/": dict(
title="Autoévaluation de la gouvernance de l'IA",
summary="Évaluez votre organisation selon les quatre fonctions du NIST AI RMF et obtenez un point de départ.",
body="""Pour chacune des quatre fonctions du [cadre de gestion des risques liés à l'IA du NIST](/frameworks/nist-ai-rmf/), choisissez la description qui correspond le mieux à votre organisation aujourd'hui. Soyez honnête; personne d'autre ne voit vos réponses.
"""),
}
