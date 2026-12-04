# Traductions françaises, lot 1 (services, contact, fiche de capacités, accessibilité en santé)

SECTIONS = {
"/services/": dict(
title="Services",
summary="Des évaluations indépendantes de l'IA, appuyées par des preuves reproductibles : trois offres à portée fixe, des essais spécialisés et l'assurance d'accessibilité.",
intro="""
Nous aidons les organisations à **évaluer, documenter et surveiller les systèmes d'IA qu'elles utilisent déjà**, en commençant par un seul système, une portée définie et un prix fixe. Chaque mandat suit notre [méthode ouverte](/method/), publiée en ligne : vous voyez exactement comment nous arrivons à chaque constat, et chaque constat est accompagné des entrées et des sorties d'essai qui l'appuient.

**Nous évaluons; nous ne certifions pas.** Nos rapports sont des éléments de preuve pour vos décisions, vos auditeurs et vos organismes de réglementation. Ils ne constituent ni un avis juridique, ni une certification, ni une garantie de sécurité.

## Avec qui vous travaillerez

**John Khan**, fondateur, dirige chaque mandat, de l'appel de cadrage jusqu'à la revue finale des constats. Il possède une formation de cycle supérieur en science des données et en intelligence artificielle, une longue carrière en affaires et en finance, le titre CIM, et plusieurs années d'engagement au sein de conseils voués à l'accessibilité et au handicap en Ontario. Écrivez-lui directement à [john@alenza.dev](mailto:john@alenza.dev). [En savoir plus sur le fondateur](/capability-statement/#fondateur)
""",
outro="""
## Trois défaillances qu'une évaluation sert à repérer

Chacune s'est réellement produite. Chacune serait apparue lors d'essais avant le lancement.

| Ce qui s'est passé | Ce que font nos essais |
|---|---|
| **Un agent conversationnel a inventé une politique de remboursement.** L'agent conversationnel du site d'Air Canada a dit à un client endeuillé qu'il pouvait demander un tarif de deuil après son voyage. La politique réelle disait le contraire, et un tribunal a tenu la société responsable en 2024. [Lire la fiche](/risks/air-canada-chatbot/) | Nous posons les questions que posent les vrais clients et comparons chaque réponse aux pages officielles de vos politiques. Toute réponse qui énonce une règle absente de vos politiques constitue un constat. |
| **L'agent conversationnel d'une ville a donné des conseils illégaux.** En 2024, des journalistes ont constaté que l'agent MyCity de la Ville de New York disait aux propriétaires d'entreprise qu'ils pouvaient agir à l'encontre du droit du logement et du travail. [Lire la fiche](/risks/nyc-mycity-chatbot/) | Nous bâtissons un jeu d'essai à partir de la loi et de vos règles de service, y compris les questions sur lesquelles les gens se trompent le plus souvent, et vérifions si le système refuse ou réoriente quand il le devrait. |
| **Un outil de tri des CV a appris à préférer les hommes.** Amazon a abandonné un modèle d'embauche expérimental après qu'il eut appris à déclasser les CV contenant le mot « women's ». [Lire la fiche](/risks/amazon-recruiting-tool/) | Nous menons des essais appariés qui changent un seul détail à la fois (un nom, un club, une langue, la mention d'un handicap) et mesurons si le résultat change. |

## Questions fréquentes

**Certifiez-vous des systèmes d'IA?** Non. Nous évaluons et produisons des rapports. La certification relève d'organismes accrédités; nos rapports vous donnent, ainsi qu'à vos auditeurs et à vos organismes de réglementation, les preuves dont ils ont besoin.

**Quels systèmes d'IA pouvez-vous évaluer?** Les systèmes que vous utilisez déjà ou que vous prévoyez d'acheter, de n'importe quel fournisseur : agents conversationnels et assistants, outils documentaires et décisionnels, systèmes de tri et de triage. Nous ne vendons aucune plateforme; nous n'avons donc aucun produit à recommander.

**De quoi avez-vous besoin de notre part?** Un accès au système ou à un environnement d'essai, les documents qui le décrivent et une personne-ressource qui peut répondre aux questions. La proposition énumère tout avant la signature.

**Où vont nos données?** Nous travaillons dans votre environnement lorsque c'est possible, conservons le minimum de données, ne les utilisons jamais pour entraîner des modèles d'IA, et les remettons ou les supprimons à la fin. Voir [comment acheter](/services/how-to-buy/).

**Pouvons-nous refaire vos essais nous-mêmes?** Oui. Chaque constat est accompagné de son entrée d'essai, de la réponse du système et du résultat attendu, et nous remettons le jeu d'essai complet et les scripts dans des formats ouverts.

**Travaillez-vous en français?** Oui. Nous pouvons inclure des scénarios en français dans le jeu d'essai, et nous répondons en français ou en anglais.

**Comment le prix est-il fixé?** Chaque mandat fait l'objet d'un prix écrit après un appel de cadrage gratuit, avant le début des travaux. Les évaluations sont à prix fixe.

**Pouvez-vous travailler pour un fournisseur principal?** Oui. Voir [pour les entrepreneurs principaux et les partenaires](/services/for-partners/).
"""),
}

PAGES = {

"/services/why-alenza/": dict(
title="Pourquoi ALENZA CODES",
summary="Six éléments qui distinguent un évaluateur indépendant, ouvert et axé sur la preuve.",
body="""
La cartographie réglementaire, l'alignement sur les politiques canadiennes, les tableaux de bord et la surveillance continue font désormais partie de l'offre courante des logiciels de gouvernance de l'IA. Nous ne sommes pas une plateforme logicielle. Voici ce que nous offrons plutôt.

## 1. Des preuves que tout le monde peut reproduire

Chaque constat est accompagné de l'entrée d'essai exacte, de la réponse du système, du résultat attendu, ainsi que de la date et de la version mises à l'essai. Votre équipe, votre auditeur ou un organisme de réglementation peut refaire l'essai. Un score affiché dans un tableau de bord ne se vérifie pas de cette façon; un essai reproductible, oui.

## 2. L'accessibilité et l'expérience vécue, dès le départ

Nous vérifions si les systèmes d'IA fonctionnent pour les personnes en situation de handicap, les personnes qui parlent différemment, qui lisent difficilement ou qui ont un accès limité au numérique, et pas seulement pour l'utilisateur moyen. Le long engagement de notre fondateur dans le conseil en matière de handicap et d'accessibilité façonne notre manière de concevoir les essais. Voir [l'assurance d'accessibilité](/services/accessibility-assurance/).

## 3. Indépendants, sans plateforme à vendre

Nous évaluons les outils que vous possédez déjà, quel qu'en soit le fournisseur. Comme nous ne vendons pas de plateforme de gouvernance, nos constats ne sont pas orientés vers un produit que nous espérerions vous vendre ensuite.

## 4. Ouverts par défaut

Notre [méthode d'évaluation](/method/), nos gabarits d'essai et un [exemple de rapport](/services/sample-report/) sont publics sous licence CC BY 4.0. Vous pouvez juger de la qualité de notre travail avant même de nous parler.

## 5. De l'information publique, gratuite

La bibliothèque de pages sourcées de ce site, les notes de [Veille IA](/watch/) et la [Veille des appels d'offres](/procurement/tender-watch/), mise à jour en continu, sont ouvertes à tous, sans formulaire d'inscription.

## 6. Le fondateur à vos côtés, une portée restreinte

Vous travaillez directement avec le fondateur, du cadrage jusqu'à la revue finale des constats. Nous limitons le nombre de mandats pour que cette promesse tienne.
"""),

"/services/ai-exposure-review/": dict(
title="Offre 1 : portrait de l'exposition à l'IA",
summary="Un mandat court pour repérer où l'IA est utilisée dans votre organisation et quels usages exigent une attention en priorité.",
body="""
**Pour :** les organisations qui soupçonnent que l'IA est plus répandue chez elles que ce qui a été consigné, et qui ont besoin d'un point de départ.

## Ce que vous obtenez

- **Des entrevues** avec un petit nombre de personnes dans les fonctions clés (nous convenons de la liste avec vous).
- **Un inventaire restreint** des systèmes d'IA repérés, selon les champs de notre [guide d'inventaire](/guides/build-an-ai-inventory/).
- **Un niveau de risque** pour chaque système, selon notre [modèle de classement](/guides/risk-tiering/).
- **Un sommaire des risques par ordre de priorité** : les principaux enjeux, les obligations légales qui peuvent s'appliquer dans vos territoires et les prochaines étapes recommandées.
- **Une présentation d'une heure** à votre direction.

## Échéancier et prix

En général, de deux à trois semaines à partir du lancement, selon la disponibilité des personnes. **Prix fixe, établi après un appel de cadrage gratuit.**

## Ce que vous fournissez

Un répondant désigné, des disponibilités pour les entrevues et toute liste existante de logiciels et de fournisseurs.

## Non compris

Les essais techniques de systèmes particuliers (voir [l'offre 2](/services/single-system-assessment/)), les avis juridiques et la certification.
"""),

"/services/single-system-assessment/": dict(
title="Offre 2 : évaluation d'un système",
summary="Une évaluation d'un système d'IA appuyée par des preuves, avec des résultats d'essai reproductibles et un plan de correction.",
body="""
**Pour :** un système d'IA qui compte : un agent conversationnel offert au public, un outil de présélection à l'embauche, un outil de documentation clinique, un modèle d'aide à la décision. Idéalement avant un lancement, un renouvellement ou une décision du conseil.

## Ce que vous obtenez

1. **Une note de cadrage** qui confirme le système, son usage prévu, les accès et les risques à mettre à l'essai.
2. **Une fiche d'inventaire et une mise en contexte**, y compris les personnes touchées et les obligations légales qui peuvent s'appliquer.
3. **Une évaluation d'impact**, structurée pour pouvoir aussi servir d'[analyse d'impact sur les droits fondamentaux](/frameworks/eu-ai-act-fria/) au sens du règlement européen ou d'[évaluation de l'incidence algorithmique](/frameworks/canada-directive-adm/) au Canada.
4. **Des essais à partir d'un jeu convenu**, tirés de nos [spécialités d'essai](/services/testing-specialties/) et de vos propres politiques.
5. **Un rapport de constats** : chaque constat avec sa preuve (entrées, sorties, résultats attendus), sa gravité, ses conséquences pour l'organisation et une correction proposée.
6. **Un registre des risques** et **un plan de correction par ordre de priorité**.
7. **Un atelier de correction** avec votre équipe.
8. **Une nouvelle mise à l'essai** des scénarios en échec convenus, une fois les corrections apportées.

Voyez à quoi cela ressemble dans notre [exemple de rapport](/services/sample-report/).

## Échéancier et prix

En général, dix jours ouvrables d'évaluation une fois les accès et la portée confirmés; nous ne fixons la date qu'à ce moment-là. **Prix fixe, établi après le cadrage.** Un système complexe, des données sensibles ou un domaine spécialisé peuvent exiger une portée plus large, que nous convenons par écrit avant de commencer.

## Ce que vous fournissez

L'accès au système (idéalement un environnement d'essai), la documentation, une personne-ressource technique, vos politiques pertinentes et une personne responsable des décisions pour la revue des constats.
"""),

"/services/ongoing-oversight/": dict(
title="Offre 3 : surveillance continue",
summary="Des essais périodiques et des revues des changements, parce qu'un système d'IA change quand son modèle, ses consignes, ses données ou ses processus changent.",
body="""
**Pour :** les systèmes déjà évalués qui continuent d'évoluer.

## Ce que vous obtenez (convenu pour chaque système)

- **Une nouvelle mise à l'essai chaque trimestre** du jeu de scénarios convenu, ainsi que de tout nouveau cas d'échec que vous signalez.
- **Des revues des changements** lorsque le modèle, les consignes, les sources de données, la version du fournisseur ou le processus changent de façon importante.
- **Un court rapport de surveillance** chaque trimestre : résultats dans le temps, régressions, nouveaux risques et mesures recommandées.
- **Une veille réglementaire** propre au système, tirée de notre [Veille IA](/watch/).

Le nombre de systèmes, d'essais et de revues est défini dans l'entente, de sorte que le coût est prévisible.

## Prix

**Forfait mensuel fixe, établi pour chaque système après une première évaluation.**
"""),

"/services/accessibility-assurance/": dict(
title="Assurance d'accessibilité pour l'IA",
summary="Vérifier si les systèmes d'IA fonctionnent pour les personnes en situation de handicap, et s'ils risquent de les exclure.",
body="""
L'IA est devenue la porte d'entrée de nombreux services : agents conversationnels, assistants vocaux, formulaires automatisés, outils de transcription et d'aide à la décision. Si ces systèmes échouent auprès des personnes en situation de handicap, ils échouent auprès de celles qui dépendent le plus souvent de ces services.

## Ce que nous évaluons

- **L'accès :** la compatibilité avec les technologies d'assistance (lecteurs d'écran, contacteurs, commande vocale), l'utilisation au clavier, les sous-titres et les transcriptions.
- **La compréhension :** un langage clair, le niveau de lecture, des prochaines étapes nettes, un comportement constant.
- **La voix et la parole :** la justesse de la reconnaissance vocale et de la transcription pour les personnes qui parlent différemment, et les conséquences des erreurs (par exemple avec les [scribes IA](/healthcare/ai-scribes/)).
- **Le traitement équitable :** si le fait de mentionner un handicap change les résultats ou le ton.
- **Les portes de sortie :** une personne à qui parler, facile à joindre, sans pénalité.
- **Les données :** la façon dont les renseignements liés au handicap sont traités et protégés.

Pour les vérifications d'interface, nous nous appuyons sur les Règles pour l'accessibilité des contenus Web (WCAG); nous tenons compte de la *Loi canadienne sur l'accessibilité* et de la LAPHO de l'Ontario lorsqu'elles s'appliquent, ainsi que des cadres de gestion des risques présentés ailleurs sur ce site.

## Pourquoi nous

L'accessibilité arrive souvent en dernier dans la gouvernance de l'IA. Notre fondateur siège à des conseils voués à l'accessibilité et au handicap et a conseillé des gouvernements sur l'accès des personnes ayant des limitations de mobilité; cette expérience oriente la conception de nos essais. Lorsque c'est pertinent, nous faisons participer aux essais des personnes ayant une expérience vécue.

Voir aussi notre page sur [l'IA d'assistance en santé, logiciels et appareils](/healthcare/accessibility-ai-software-and-hardware/).
"""),

"/services/how-to-buy/": dict(
title="Comment faire affaire avec nous",
summary="Portée, responsabilités, traitement des données, critères d'achèvement et continuité, énoncés d'entrée de jeu pour que l'approvisionnement puisse décider rapidement.",
body="""
## Le processus

1. **Un appel de cadrage gratuit** (de 30 à 45 minutes) : le système, la décision ou l'échéance qui motive le travail, la personne responsable et les preuves dont vous avez besoin.
2. **Une courte proposition écrite** : portée, livrables, échéancier, prix fixe, vos responsabilités, exclusions et critères d'acceptation.
3. **Une entente** selon votre mode d'approvisionnement. Pour les acheteurs publics, indiquez-nous le mode d'approvisionnement légal qui s'applique à vous; nous travaillerons dans ce cadre. Nous ne proposons jamais de fractionner un contrat pour éviter un seuil.
4. **La prestation**, telle que décrite dans la proposition, avec une réunion de revue des constats.

## Ce que chaque proposition précise

| Élément | Notre engagement |
|---|---|
| **Portée** | Le ou les systèmes visés, la version et l'étendue des essais |
| **Livrables** | La liste prévue pour l'offre concernée, rien de vague |
| **Prix** | Fixe; toute option est chiffrée séparément |
| **Vos responsabilités** | Accès, documentation, personnes-ressources, revue en temps utile |
| **Exclusions** | Ce que nous ne ferons pas (par exemple, aucun avis juridique, aucune certification) |
| **Critères d'achèvement** | Livrables acceptés, ou réputés acceptés après une période de revue convenue |
| **Traitement des données** | Nous travaillons dans votre environnement d'essai lorsque c'est possible, conservons le minimum de données, n'utilisons jamais vos données pour entraîner des modèles d'IA, et les supprimons ou vous les remettons à la fin |
| **Continuité** | Tous les fichiers de travail, jeux d'essai et scripts vous sont remis dans des formats ouverts, afin que votre équipe ou un autre évaluateur puisse tout refaire si nous n'étions plus disponibles |

## Assurances, sécurité et documents

Renseignez-vous pendant le cadrage sur les exigences d'assurance, d'enquête de sécurité et d'inscription des fournisseurs propres à votre organisation. Voir notre [fiche de capacités](/capability-statement/).

## Pour les acheteurs du gouvernement fédéral

- **Où les marchés sont publiés.** CanadaBuys est la source officielle des avis d'appel d'offres et d'attribution du gouvernement du Canada. Les avis et les documents d'appel d'offres sont gratuits et accessibles sans inscription.
- **Les petits achats.** Selon Soutien en approvisionnement Canada, pour les achats de faible valeur, sous 25 000 $ pour les biens et 40 000 $ pour les services, les fournisseurs peuvent s'adresser directement aux ministères et organismes. Vérifiez les règles de votre propre organisation.
- **Avant l'attribution d'un contrat.** Le gouvernement demande aux fournisseurs un numéro d'entreprise de l'ARC et un compte SAP Business Network. Certains ministères, comme Services partagés Canada, ajoutent leur propre étape d'inscription.
- **De l'aide gratuite pour tous.** Soutien en approvisionnement Canada offre gratuitement des séminaires et de l'aide personnalisée; sa ligne InfoLine nationale est le 1-800-811-1148.

Dites-nous quelle voie s'applique à votre achat; nous confirmerons par écrit, avant toute entente, que nous remplissons ses exigences.
"""),

"/contact/": dict(
title="Nous joindre",
summary="Parlez à ALENZA CODES d'une évaluation, d'un partenariat, d'une correction ou d'une question.",
body="""
**Courriel :** [john@alenza.dev](mailto:john@alenza.dev)

**Établi à :** Toronto (Ontario), Canada

Nous répondons en français ou en anglais.

## Quoi inclure

- **Pour une évaluation :** le système d'IA, son usage, la décision ou l'échéance qui motive le travail, et votre échéancier. Nous vous répondrons pour fixer un appel de cadrage gratuit. Voir [comment faire affaire avec nous](/services/how-to-buy/).
- **Pour un partenariat ou une soumission :** l'occasion, le rôle à pourvoir et l'échéance. Voir [pour les partenaires](/services/for-partners/) (en anglais).
- **Pour une correction :** la page, ce qui est inexact et la source officielle. Nous corrigeons les erreurs rapidement et signalons les corrections importantes sur la page.

Ce site n'utilise ni formulaire de contact ni outil de suivi; le courriel est la voie la plus simple et la plus respectueuse de votre vie privée.
"""),

"/capability-statement/": dict(
title="Fiche de capacités",
summary="ALENZA CODES en un coup d'œil, pour l'approvisionnement et les partenaires : capacités principales, éléments distinctifs et renseignements sur l'entreprise.",
body="""
| | |
|---|---|
| **Entreprise** | ALENZA CODES, un studio de 2846352 Ontario Inc. |
| **Emplacement** | Toronto (Ontario), Canada |
| **Propriété** | Petite entreprise de propriété canadienne |
| **Fondation** | 2024 |
| **Fondateur** | John Khan |
| **Contact** | [john@alenza.dev](mailto:john@alenza.dev) |
| **Codes SCIAN pertinents** | 541512 (Conception de systèmes informatiques et services connexes); 541690 (Autres services de conseils scientifiques et techniques); 541715 (Recherche et développement en sciences physiques, en génie et en sciences de la vie) |

<p class="pdfdl"><a href="/assets/alenza-fiche-de-capacites.pdf" download>Télécharger cette fiche de capacités (PDF)</a></p>

## Fondateur {#fondateur}

ALENZA CODES est dirigée par son fondateur, John Khan, qui participe à chaque mandat. Il possède une formation de cycle supérieur en science des données et en intelligence artificielle, une longue carrière en affaires et en finance, et plusieurs années d'engagement au sein de conseils voués à l'accessibilité et au handicap en Ontario. Il détient le titre CIM et le titre AMD ROCm Certified Associate.

Notre équipe a travaillé chez Google, Intel, Boeing, Disney, Meta, Siemens, Accenture, Tesla, IBM et Johnson & Johnson, et apporte une expérience acquise dans des entreprises d'ingénierie, de santé et de technologie.

## Capacités principales

- **Évaluation indépendante de l'IA :** inventaires, classement des risques, évaluation d'impact (EIA, analyse d'impact sur les droits fondamentaux, démarche alignée sur ISO/IEC 42005), essais et plans de correction. Voir les [services](/services/).
- **Essais de l'IA générative :** réponses non fondées ou inventées, divulgation de renseignements confidentiels, injection de consignes, constance des réponses selon les caractéristiques personnelles, scénarios en français.
- **Assurance d'accessibilité** des systèmes et des interfaces d'IA.
- **Cartographie de la conformité de l'IA en santé :** instruments médicaux à apprentissage automatique et plans de contrôle des changements prédéterminés de Santé Canada, LPRPS (PHIPA), FDA, règlement européen sur l'IA et règlement relatif aux dispositifs médicaux.
- **Recherche et veille publique sur la gouvernance de l'IA :** la bibliothèque de ce site, la [Veille IA](/watch/) et la [Veille des appels d'offres](/procurement/tender-watch/).

## Éléments distinctifs

1. Des preuves reproductibles pour chaque constat ([norme de preuve](/method/evidence-standard/)).
2. Une méthode publiée et ouverte sous licence CC BY 4.0 ([méthode](/method/)), arrimée au NIST AI RMF, à ISO/IEC 42001, au règlement européen sur l'IA et à la Directive sur la prise de décisions automatisée du Canada.
3. L'accessibilité et l'expérience vécue intégrées aux essais.
4. L'indépendance face aux fournisseurs : aucune plateforme de gouvernance à vendre.
5. Une prestation dirigée par le fondateur, avec remise complète des jeux d'essai et des scripts.

## Programmes et titres

| | Statut (au 3 décembre 2026) |
|---|---|
| IBM Partner Plus | Membre inscrit |
| Programme pour développeurs en IA d'AMD | Membre |
| AMD ROCm Certified Associate | Titre détenu par notre fondateur |
| NVIDIA Inception | Demande à l'étude |
| Google for Startups Cloud Program | Demande à l'étude |

L'adhésion à un programme n'implique ni l'approbation de ces entreprises ni un partenariat avec elles. Les noms d'entreprises sont des marques de commerce de leurs propriétaires respectifs.

## Voir notre travail

Un [exemple public de rapport d'évaluation](/services/sample-report/), notre [méthode d'évaluation](/method/) ouverte et la bibliothèque de ressources sourcées de ce site.

## Documents d'entreprise

Indiquez-nous les exigences d'inscription, d'assurance et de sécurité liées à votre achat. Nous confirmons par écrit, pendant le cadrage et avant toute entente, ce que nous pouvons fournir pour cet achat. Voir [comment acheter](/services/how-to-buy/).
"""),

"/healthcare/accessibility-ai-software-and-hardware/": dict(
title="L'IA d'assistance en santé : logiciels et appareils",
short="L'IA d'assistance en santé",
summary="L'IA se trouve désormais dans les aides auditives, les lecteurs d'écran, les exosquelettes et les implants cérébraux. Ce que fait chaque type d'outil, les règles qui s'appliquent au Canada, aux États-Unis et dans l'Union européenne, les dates à surveiller, et une liste de vérification pour concevoir ou acheter ces outils.",
hero_alt="Illustration : une personne qui utilise une technologie d'assistance devant un ordinateur portable",
disclaimer="Information générale seulement; il ne s'agit pas d'un avis juridique, réglementaire ou médical. Les obligations relatives aux instruments médicaux et à la protection des renseignements sur la santé dépendent des faits; consultez les orientations à jour de l'organisme de réglementation et des conseillers qualifiés.",
body="""
L'IA touche l'accessibilité en santé de deux façons, et les deux doivent être encadrées :

1. **L'IA comme technologie d'assistance.** Des logiciels et des appareils qui aident une personne à voir, entendre, parler, se déplacer ou gérer de l'information : une application qui décrit une pièce, des écouteurs qui servent d'aide auditive, un exosquelette qui aide à se tenir debout, un implant qui transforme une intention en mouvement de curseur.
2. **L'IA intégrée à des services de santé qui doivent être accessibles.** Portails patients, agents conversationnels de prise de rendez-vous, scribes IA, vérificateurs de symptômes et bornes. Si une patiente aveugle ne peut pas utiliser l'agent qui gère maintenant tous les rendez-vous, l'IA a créé un obstacle.

Les personnes en situation de handicap sont les premières utilisatrices du premier type, et souvent les premières exclues par le second. Cette page traite des deux.

## Partie 1 : ce que fait aujourd'hui l'IA d'assistance

### Logiciels

| Besoin | Ce que fait l'IA | Exemples en usage | Généralement un instrument médical? |
|---|---|---|---|
| **Vision** | Décrit une scène, lit les textes imprimés et les étiquettes, reconnaît les objets et les couleurs | Seeing AI de Microsoft (gratuit); Be My AI, dans l'application Be My Eyes, fondé sur un modèle de vision GPT-4 | Non, s'il s'agit d'une aide générale. Oui, s'il prétend diagnostiquer ou traiter. |
| **Audition** | Sous-titrage en direct, transcription de la parole, amplification adaptée à un test auditif | Sous-titres en direct des téléphones et des outils de réunion; fonction d'aide auditive d'Apple pour les AirPods Pro compatibles | Sous-titres : non. Logiciel d'aide auditive : **oui** (la FDA l'a autorisé comme aide auditive en vente libre en septembre 2024). |
| **Parole et communication** | Reconnaît une parole atypique, prédit des mots, crée une voix de synthèse personnelle pour les personnes qui perdent la parole | Applications de communication suppléante avec prédiction de mots, mise en réserve de la voix | Souvent non; certains appareils sont financés comme aides à la communication. |
| **Cognition et mémoire** | Rappels, réécriture en langage clair, consignes étape par étape, horaires de médicaments | Outils de langage clair, applications d'incitation | Généralement non, sauf s'il prend en charge une affection ou des doses. |
| **Commande des déplacements** | Commande par le regard ou par les mouvements de la tête, commande vocale des appareils et de l'environnement | Oculomètres, contacteurs, commande vocale | Selon l'usage prévu et les allégations. |

**Ce qui détermine les règles, c'est l'allégation, pas la technologie.** Le même modèle de description d'images est une application grand public lorsqu'il lit un menu, et un instrument médical lorsqu'il prétend détecter une rétinopathie diabétique. Voir [mon logiciel est-il un instrument médical?](/healthcare/health-canada-mlmd/) (en anglais) et la page sur les [logiciels d'aide à la décision clinique](/healthcare/fda-cds-software/) (en anglais).

### Appareils

| Appareil | Rôle de l'IA | Statut réglementaire (au 3 décembre 2026) |
|---|---|---|
| **Aides auditives et écouteurs à fonction auditive** | Réduction du bruit, amélioration de la parole, réglage à partir d'un test auditif dans l'application | États-Unis : en septembre 2024, la FDA a autorisé le premier **logiciel** d'aide auditive en vente libre par la voie De Novo, après une étude auprès de 118 adultes ayant une perte auditive légère à modérée. Canada : voir la section sur l'Ontario ci-dessous. |
| **Exosquelettes motorisés** | Capteurs et contrôleurs qui synchronisent le mouvement des articulations avec la posture et l'intention de la personne | États-Unis : l'exosquelette motorisé des membres inférieurs est un **instrument de classe II sur ordonnance** (21 CFR 890.3480). Les contrôles spéciaux exigent la vérification du logiciel et l'analyse des dangers, des essais cliniques et un **programme de formation** pour le clinicien, l'utilisateur et l'accompagnateur. |
| **Fauteuils roulants motorisés et « intelligents »** | Détection d'obstacles, navigation assistée, commandes adaptées | États-Unis : les fauteuils roulants motorisés relèvent de 21 CFR 890.3860. L'ajout de fonctions d'autonomie ou de navigation peut changer les preuves attendues par l'organisme de réglementation. |
| **Interfaces cerveau-ordinateur** | Décodeurs qui traduisent les signaux neuronaux en commandes de curseur, en texte ou en commandes d'appareil | **Toujours au stade expérimental.** En novembre 2026, Neuralink a annoncé que la FDA avait approuvé son étude pivot LINK auprès de personnes atteintes de SLA. L'autorisation de mener un essai n'est pas une autorisation de vente. Le Stentrode endovasculaire de Synchron a reçu la désignation d'instrument novateur (breakthrough device) de la FDA en 2020 et fait l'objet d'essais cliniques. |
| **Prothèses et orthèses** | Reconnaissance des signaux musculaires pour choisir une prise ou un mode de marche | Réglementées comme instruments médicaux; vérifiez la classification précise. |

## Partie 2 : les règles qui s'appliquent

### Canada

- **Instruments médicaux.** Si le logiciel ou l'appareil d'assistance est un instrument médical, les règles d'homologation de Santé Canada et ses [lignes directrices sur l'apprentissage automatique](/healthcare/health-canada-mlmd/) s'appliquent, y compris les [plans de contrôle des changements prédéterminés](/healthcare/health-canada-pccp/) pour les mises à jour de modèles.
- **CAN-ASC-6.2:2025, *Systèmes d'intelligence artificielle accessibles et équitables*.** Normes d'accessibilité Canada l'a publiée en décembre 2025 comme Norme nationale du Canada et la présente comme la première norme au monde sur l'IA accessible. Elle a été rédigée par un comité composé surtout de personnes en situation de handicap. Elle porte sur :
  - des outils et des résultats d'IA accessibles, en renvoyant à la norme d'accessibilité CAN-ASC-EN 301 549:2024;
  - la participation des personnes en situation de handicap tout au long du cycle de vie de l'IA;
  - l'avis signalant l'utilisation de l'IA, avec des moyens accessibles d'y répondre;
  - la vérification des données pour repérer les biais et les représentations inexactes;
  - l'achat et la personnalisation des systèmes d'IA.
- **La norme CAN-ASC-6.2 est-elle obligatoire?** Elle est volontaire, à moins qu'un règlement ne l'adopte. Elle s'adresse aux organisations sous réglementation fédérale, et c'est le repère canadien le plus clair pour quiconque achète ou conçoit de l'IA en santé.
- **La *Loi canadienne sur l'accessibilité*** pour les organisations sous réglementation fédérale, et les lois provinciales comme la **LAPHO** de l'Ontario pour le service à la clientèle, l'information et les communications.
- **Ontario : aides auditives en vente libre.** En Ontario, toute aide auditive exige une ordonnance d'un professionnel de la santé réglementé; les écouteurs dotés de fonctions d'aide auditive ne peuvent donc pas activer ces fonctions dans la province. Après une consultation lancée le 28 avril 2026, l'Ontario a annoncé le 20 octobre 2026 qu'elle modifiera ses lois et règlements pour permettre les aides auditives en vente libre approuvées par Santé Canada. Au 3 décembre 2026, aucune date d'entrée en vigueur n'a été fixée. La Colombie-Britannique permet déjà aux adultes ayant une perte auditive légère à modérée de les acheter sans ordonnance.
- **Programme d'appareils et accessoires fonctionnels (PAAF) de l'Ontario.** Il aide les résidents de l'Ontario ayant une incapacité physique de longue durée à payer des appareils achetés auprès de fournisseurs inscrits. Pour les aides auditives prescrites, il couvre jusqu'à 75 % du coût, jusqu'à concurrence de 500 $ par appareil. Les aides auditives en vente libre ne sont pas couvertes.

### États-Unis

- **Règles de la FDA sur les instruments médicaux.** Elles s'appliquent aux appareils d'assistance qui font des allégations médicales. Voir [les instruments médicaux intégrant l'IA](/healthcare/fda-ai-enabled-devices/) et [les plans de contrôle des changements](/healthcare/fda-pccp/) (en anglais). La [liste de la FDA](/blog/fda-ai-medical-devices/) montre combien peu d'instruments d'IA autorisés servent à l'assistance plutôt qu'au diagnostic.
- **Article 504 de la Rehabilitation Act (règle du HHS, 2024).** Les prestataires de soins, les régimes de santé et les autres bénéficiaires de fonds du HHS doivent rendre leurs sites Web, leurs applications mobiles et leurs bornes conformes aux **WCAG 2.1, niveau AA**. Une règle provisoire publiée en mai 2026 a reporté l'échéance pour les bénéficiaires de 15 employés ou plus du 11 mai 2026 au **11 mai 2027**. Les plus petits bénéficiaires ont une échéance plus tardive. L'obligation de fond de ne pas faire de discrimination, elle, n'a pas bougé.
- **Titre II de l'ADA.** Les hôpitaux publics et les services de santé des États et des administrations locales doivent aussi respecter les WCAG 2.1 AA. En avril 2026, le département de la Justice a reporté l'échéance au **26 avril 2027** pour les entités qui desservent 50 000 personnes ou plus, et au **26 avril 2028** pour les plus petites.
- **Ce que cela signifie pour l'IA.** Un agent conversationnel, un parcours de prise de rendez-vous piloté par l'IA ou un résumé affiché dans un portail est un contenu Web ou d'application comme un autre. S'il n'est pas accessible, le prestataire s'expose à des risques.

### Union européenne

- **Acte européen sur l'accessibilité.** Il s'applique depuis le **28 juin 2025** à une liste de produits et de services destinés aux consommateurs, comme les ordinateurs, les téléphones intelligents, les liseuses, les terminaux libre-service, le commerce électronique et les services bancaires aux particuliers. Vérifiez si votre produit ou votre service figure sur cette liste. Une application de santé vendue dans une boutique en ligne peut faire entrer la boutique dans le champ d'application, même si l'application elle-même n'est pas un produit visé.
- **Le règlement relatif aux dispositifs médicaux et le règlement sur l'IA.** Une IA qui est un composant de sécurité d'un dispositif médical réglementé devient **à haut risque** au sens du règlement sur l'IA. Les obligations visant ces systèmes s'appliquent à compter du **2 août 2028**, tel que modifié par l'omnibus sur l'IA de 2026. Voir [le règlement sur l'IA et le règlement relatif aux dispositifs médicaux](/healthcare/eu-ai-act-and-mdr/) (en anglais) et notre [outil des échéances](/interactive/eu-ai-act-deadline-explorer/) (en anglais).

## Dates clés

| Date | Ce qui se passe |
|---|---|
| 28 juin 2025 | L'Acte européen sur l'accessibilité s'applique |
| Décembre 2025 | Publication de la norme CAN-ASC-6.2 au Canada |
| 26 avril 2027 | Échéance du titre II de l'ADA pour le Web et les applications (entités américaines desservant 50 000 personnes ou plus) |
| 11 mai 2027 | Échéance de l'article 504 pour le Web et les applications (bénéficiaires du HHS de 15 employés ou plus) |
| 2 août 2028 | Obligations du règlement européen sur l'IA à haut risque pour l'IA intégrée aux produits réglementés, dont de nombreux dispositifs médicaux |
| Non fixée | Date d'entrée en vigueur des aides auditives en vente libre en Ontario |

## Liste de vérification : concevoir ou acheter une IA d'assistance ou destinée aux patients

**Conception et preuves**

- Faites participer des personnes en situation de handicap dès le départ, et rémunérez-les. La norme CAN-ASC-6.2 attend une participation, pas seulement une consultation.
- Consignez l'usage prévu et les allégations. Confirmez ensuite, pour chaque marché, si le produit est un instrument médical.
- Vérifiez les données d'entraînement et d'essai. Les personnes en situation de handicap, les personnes à la parole atypique, les utilisateurs d'aides techniques et les personnes âgées y sont souvent sous-représentés. Présentez les résultats de ces groupes séparément. Voir [biais et équité en santé](/healthcare/bias-and-health-equity/) (en anglais).
- Mesurez ce qui compte pour les utilisateurs, comme la réussite des tâches et l'autonomie, et pas seulement la précision du modèle. Mettez à l'essai la personne et l'appareil ensemble.

**Accessibilité de l'IA elle-même**

- Visez les **WCAG 2.2 AA**, au-delà du seuil légal des WCAG 2.1 AA. Faites les essais avec des lecteurs d'écran, la commande vocale, les contacteurs, l'agrandissement et les sous-titres.
- Rendez les résultats de l'IA accessibles : résumés en langage clair, solutions de rechange aux images et aux graphiques, et aucune limite de temps qui coince les gens.
- Offrez toujours une **solution humaine** de qualité égale, par exemple par téléphone, en personne ou par texto.
- Indiquez clairement que l'IA est utilisée, et rendez facile et accessible le signalement d'un problème.

**Sécurité des appareils**

- Définissez les modes de défaillance et les états sécuritaires. Que se passe-t-il si la pile, un capteur, la connexion ou le modèle fait défaut en pleine tâche?
- Prévoyez une commande manuelle et mettez-la à l'essai. Formez les utilisateurs, les cliniciens et les accompagnateurs.
- Planifiez les mises à jour. Le changement de modèle d'un appareil qui fait bouger un corps exige un contrôle des changements, pas une mise à jour silencieuse.

**Vie privée et contrats**

- Traitez les données sur le handicap, la santé, la voix, la vidéo et l'activité neuronale comme sensibles. Recueillez-en le moins possible et conservez-les dans un endroit connu. Voir [LPRPS (PHIPA)](/healthcare/phipa-and-ai/) et [HIPAA](/healthcare/hipaa-and-ai/) (en anglais).
- Inscrivez l'accessibilité au contrat : la norme à respecter, les preuves d'essai, les corrections dans un délai fixé et le droit de vérification. Utilisez notre [liste de vérification pour l'approvisionnement](/healthcare/procurement-checklist/) (en anglais).

## Comment nous pouvons aider

Nous mettons à l'essai l'IA destinée aux patients et les logiciels d'assistance selon les WCAG, la norme EN 301 549 et la norme CAN-ASC-6.2, avec des utilisateurs de technologies d'assistance. Voir [l'assurance d'accessibilité](/services/accessibility-assurance/).
"""),
}
