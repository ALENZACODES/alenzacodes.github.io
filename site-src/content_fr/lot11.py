# Traductions françaises, lot 11 : cadres et normes (page d'accueil et règlement européen sur l'IA)

SECTIONS = {
"/frameworks/": dict(
title="Cadres et normes",
summary="Des explications en langage clair des lois, des normes et des cadres internationaux qui façonnent la gouvernance de l'IA.",
groups={"EU AI Act": "Règlement européen sur l'IA", "Standards": "Normes", "Canada and the public sector": "Canada et secteur public", "International frameworks": "Cadres internationaux", "Security and provenance": "Sécurité et provenance"},
intro="""
La plupart des programmes de gouvernance de l'IA reposent sur quelques éléments de base : **une loi qui fixe des obligations** (comme le règlement européen sur l'IA), **un cadre de gestion des risques qui organise le travail** (NIST AI RMF), **une norme de système de management qui le rend vérifiable** (ISO/IEC 42001) et **des orientations techniques pour les essais et la sécurité** (OWASP, MITRE ATLAS). Notre [méthode d'évaluation ouverte](/method/) s'arrime à chacun d'eux.
"""),
}

PAGES = {
"/frameworks/eu-ai-act-overview/": dict(title="Règlement européen sur l'IA : vue d'ensemble",
summary="Comment fonctionne la première loi complète au monde sur l'IA : quatre niveaux de risque, des rôles tout au long de la chaîne de valeur et des échéances échelonnées.",
body="""
Le **règlement européen sur l'intelligence artificielle** (règlement (UE) 2024/1689) est entré en vigueur le 1er août 2024. Il encadre les systèmes d'IA et les modèles d'IA à usage général mis sur le marché de l'Union européenne ou dont les résultats sont utilisés dans l'Union, quel que soit le lieu d'établissement du fournisseur. Une entreprise canadienne qui vend un produit intégrant l'IA à des clients européens est visée.

## Quatre niveaux de risque

| Niveau | Exemples | Ce qui s'applique |
|---|---|---|
| **Inacceptable** | Notation sociale, IA manipulatrice, collecte non ciblée d'images faciales | [Interdiction](/frameworks/eu-ai-act-prohibited/) |
| **Élevé** | Outils d'embauche, évaluation du crédit, dispositifs médicaux, infrastructures critiques | [Obligations strictes](/frameworks/eu-ai-act-high-risk/) avant et après la mise sur le marché |
| **Limité (transparence)** | Agents conversationnels, hypertrucages, reconnaissance des émotions | [Obligations d'information](/frameworks/eu-ai-act-transparency/) |
| **Minimal** | Filtres antipourriel, IA dans les jeux vidéo | Aucune nouvelle obligation; codes volontaires encouragés |

Par ailleurs, les **modèles d'IA à usage général** (par exemple les grands modèles de langage) ont leurs propres [obligations](/frameworks/eu-ai-act-gpai/), renforcées pour les modèles présentant un risque systémique.

## Qui a des obligations

- Les **fournisseurs** développent un système ou un modèle d'IA et le mettent sur le marché sous leur nom. La plupart des obligations leur incombent.
- Les **déployeurs** utilisent un système d'IA dans un cadre professionnel. Ils doivent suivre la notice d'utilisation, assurer un contrôle humain, conserver les journaux et, dans certains cas, réaliser une [analyse d'impact sur les droits fondamentaux](/frameworks/eu-ai-act-fria/).
- Les **importateurs et les distributeurs** vérifient que les fournisseurs ont fait leur part.

## Gouvernance

Le **Bureau de l'IA**, au sein de la Commission européenne, supervise les modèles d'IA à usage général. Les autorités nationales de surveillance du marché supervisent les systèmes d'IA. Un Comité européen de l'IA, un groupe scientifique et un forum consultatif appuient la mise en œuvre.

## Dates

Voir le [calendrier](/frameworks/eu-ai-act-timeline/). L'[omnibus sur l'IA](/watch/eu-ai-omnibus-in-force/) de 2026 a reporté les échéances du haut risque à décembre 2027 et à août 2028.
"""),
"/frameworks/eu-ai-act-prohibited/": dict(title="Règlement européen sur l'IA : les pratiques interdites (article 5)",
summary="Les usages de l'IA interdits dans l'Union européenne depuis février 2025, plus deux interdictions ajoutées en 2026.",
body="""
L'article 5 interdit les pratiques d'IA jugées constituer une menace inacceptable pour la sécurité et les droits fondamentaux. Ces interdictions s'appliquent depuis le **2 février 2025**, et leur violation entraîne les amendes les plus élevées du règlement.

## Les interdictions d'origine

1. **Manipulation :** techniques subliminales, délibérément manipulatrices ou trompeuses qui altèrent sensiblement le comportement et causent un préjudice important.
2. **Exploitation des vulnérabilités** liées à l'âge, au handicap ou à la situation sociale ou économique.
3. **Notation sociale** menant à un traitement préjudiciable ou disproportionné.
4. **Prédiction d'infractions pénales** fondée uniquement sur le profilage ou sur des traits de personnalité.
5. **Collecte non ciblée** d'images faciales sur Internet ou par vidéosurveillance pour constituer des bases de données de reconnaissance faciale.
6. **Reconnaissance des émotions** sur le lieu de travail et dans l'enseignement, sauf pour des raisons médicales ou de sécurité.
7. **Catégorisation biométrique** visant à déduire l'origine ethnique, les opinions politiques, l'affiliation syndicale, les convictions religieuses, la vie sexuelle ou l'orientation sexuelle.
8. **Identification biométrique à distance en temps réel** dans les espaces accessibles au public à des fins répressives, sauf dans des cas étroitement définis et avec autorisation préalable.

## Ajoutées par l'omnibus sur l'IA de 2026

9. Les systèmes d'IA qui génèrent des **images intimes non consensuelles** de personnes identifiables.
10. Les systèmes d'IA qui génèrent du **matériel d'abus sexuel d'enfants**.

La Commission a publié des lignes directrices qui interprètent les interdictions, avec des exemples de ce qui est visé et de ce qui ne l'est pas.

## Que faire

Vérifiez chaque cas d'usage de l'IA par rapport à cette liste dès son accueil. Posez surtout des questions sur la reconnaissance des émotions dans les outils de RH et les technologies éducatives, que des fournisseurs présentent parfois comme de l'analyse de « l'engagement » ou du « sentiment ».
"""),
"/frameworks/eu-ai-act-high-risk/": dict(title="Règlement européen sur l'IA : les systèmes d'IA à haut risque",
summary="Quels systèmes sont considérés à haut risque, et ce que les fournisseurs et les déployeurs doivent faire avant et après leur mise en service.",
body="""
## Ce qui est à haut risque

Un système d'IA est à haut risque de deux façons :

- **Annexe I (produits).** Il est un composant de sécurité d'un produit couvert par la législation d'harmonisation de l'Union européenne exigeant une évaluation de la conformité par un tiers, ou il est lui-même un tel produit, par exemple un dispositif médical, une machine ou un jouet. S'applique à compter du **2 août 2028**.
- **Annexe III (cas d'usage).** Il est utilisé dans l'un de huit domaines : biométrie; infrastructures critiques; éducation et formation professionnelle; emploi et gestion des travailleurs; accès aux services privés et publics essentiels (comme l'évaluation du crédit, les prestations publiques, la tarification de l'assurance vie et maladie, le triage d'urgence); répression; migration, asile et contrôle aux frontières; administration de la justice et processus démocratiques. S'applique à compter du **2 décembre 2027**.

Un système de l'annexe III n'est pas à haut risque s'il ne présente pas de risque important de préjudice, par exemple s'il n'accomplit qu'une tâche procédurale étroite ou s'il améliore le résultat d'une activité humaine déjà réalisée. Les fournisseurs qui s'en prévalent doivent documenter pourquoi, et s'enregistrer quand même.

## Obligations des fournisseurs (articles 9 à 17)

- Un **système de gestion des risques** couvrant tout le cycle de vie
- **Gouvernance des données** : des données d'entraînement, de validation et d'essai pertinentes, représentatives et examinées pour déceler les biais
- Une **documentation technique** et un **enregistrement automatique (journaux)**
- Une **notice d'utilisation** qui permet aux déployeurs de comprendre et d'utiliser le système
- Une conception qui permet le **contrôle humain**
- Un niveau approprié d'**exactitude, de robustesse et de cybersécurité**
- Un **système de gestion de la qualité**, l'évaluation de la conformité, le marquage CE, la déclaration UE de conformité et l'enregistrement dans la base de données de l'Union européenne
- La **surveillance après commercialisation** et la déclaration des incidents graves

## Obligations des déployeurs (article 26)

Utiliser le système conformément à la notice d'utilisation; confier son contrôle à des personnes compétentes; s'assurer que les données d'entrée sont pertinentes; surveiller le fonctionnement et signaler les risques; conserver les journaux au moins six mois; informer les travailleurs avant d'utiliser une IA à haut risque au travail; informer les personnes lorsqu'un système à haut risque prend des décisions les concernant ou y contribue; et, pour les organismes publics et certains autres, réaliser une [analyse d'impact sur les droits fondamentaux](/frameworks/eu-ai-act-fria/).

## Normes

Les normes européennes harmonisées en cours d'élaboration par le CEN et le CENELEC conféreront une présomption de conformité. La première norme harmonisée sur l'IA a été citée au Journal officiel en 2026.
"""),
"/frameworks/eu-ai-act-gpai/": dict(title="Règlement européen sur l'IA : les modèles d'IA à usage général",
summary="Les obligations des fournisseurs de modèles de fondation, le niveau du risque systémique et le code de bonnes pratiques pour l'IA à usage général.",
body="""
Depuis le **2 août 2025**, les fournisseurs de modèles d'IA à usage général mis sur le marché de l'Union européenne ont des obligations précises. Les modèles déjà sur le marché avant cette date ont jusqu'au **2 août 2027**. Les pouvoirs d'exécution de la Commission, y compris les amendes, s'appliquent à compter du 2 août 2026.

## Tous les fournisseurs de modèles d'IA à usage général (article 53)

- Tenir une **documentation technique** à l'intention du Bureau de l'IA et des autorités nationales.
- Fournir de l'**information et de la documentation aux fournisseurs en aval** qui bâtissent des systèmes d'IA sur le modèle.
- Mettre en place une **politique de respect du droit d'auteur de l'Union européenne**, y compris les exclusions relatives à la fouille de textes et de données.
- Publier un **résumé suffisamment détaillé du contenu d'entraînement**, selon le modèle de la Commission (publié en juillet 2025).

Les modèles libres publiés sous licence libre sont dispensés de certaines de ces obligations, à moins de présenter un risque systémique.

## Les modèles présentant un risque systémique (article 55)

Un modèle est présumé présenter un risque systémique lorsque la puissance de calcul utilisée pour son entraînement dépasse **10^25 opérations en virgule flottante**, ou lorsque la Commission le désigne. Les fournisseurs doivent aussi mener des évaluations à la fine pointe, y compris des essais adverses, évaluer et atténuer les risques systémiques, suivre et déclarer les incidents graves, et assurer une cybersécurité adéquate.

## Le code de bonnes pratiques

Le **code de bonnes pratiques pour l'IA à usage général**, publié le 10 juillet 2025, compte trois chapitres : transparence, droit d'auteur, et sûreté et sécurité (ce dernier ne visant que les modèles à risque systémique). Le signer est volontaire, mais offre une voie reconnue pour démontrer la conformité. La plupart des grands développeurs de modèles l'ont signé en tout ou en partie.

## Pourquoi les déployeurs devraient s'y intéresser

Si vous bâtissez sur un modèle d'IA à usage général, la documentation que le fournisseur doit vous remettre est le point de départ de votre propre évaluation des risques. Demandez-la dans le cadre de votre [diligence raisonnable envers les fournisseurs](/guides/vendor-ai-questionnaire/).
"""),
"/frameworks/eu-ai-act-transparency/": dict(title="Règlement européen sur l'IA : les obligations de transparence (article 50)",
summary="L'information sur les agents conversationnels, le marquage lisible par machine des contenus synthétiques et l'étiquetage des hypertrucages, en vigueur depuis août 2026.",
body="""
L'article 50 s'applique depuis le **2 août 2026**. Il vise quatre situations :

1. **Interagir avec une IA.** Les fournisseurs doivent concevoir les systèmes qui interagissent avec des personnes de façon que celles-ci soient informées qu'elles ont affaire à une IA, sauf si c'est évident vu le contexte.
2. **Contenus synthétiques.** Les fournisseurs d'IA générative doivent marquer les résultats (audio, image, vidéo, texte) dans un **format lisible par machine** afin qu'ils puissent être détectés comme générés ou manipulés artificiellement. Les solutions doivent être efficaces, interopérables, robustes et fiables, dans la mesure où c'est techniquement possible.
3. **Reconnaissance des émotions et catégorisation biométrique.** Les déployeurs doivent informer les personnes qui y sont exposées.
4. **Hypertrucages et textes d'intérêt public.** Les déployeurs doivent indiquer qu'un hypertrucage est artificiel. Un texte généré par l'IA et publié pour informer le public sur des questions d'intérêt public doit être signalé, sauf si une personne l'a révisé et qu'une personne en assume la responsabilité éditoriale.

Les œuvres artistiques, satiriques et de fiction bénéficient d'un traitement allégé : l'information ne doit pas nuire à l'appréciation de l'œuvre.

## Outils de mise en œuvre

- Les lignes directrices de la Commission sur l'article 50.
- Le [code de bonnes pratiques sur la transparence des contenus générés par l'IA](/watch/eu-transparency-code/), publié en juin 2026.
- Les normes de provenance comme les [Content Credentials C2PA](/frameworks/c2pa-content-credentials/), et le [tatouage numérique](/glossary/watermarking/).
"""),
"/frameworks/eu-ai-act-timeline/": dict(title="Règlement européen sur l'IA : le calendrier des obligations",
summary="Chaque date clé, de l'entrée en vigueur en 2024 à la dernière transition en 2030, tel que modifié en 2026.",
body="""
| Date | Ce qui s'applique |
|---|---|
| 1 août 2024 | Entrée en vigueur du règlement |
| 2 févr. 2025 | Pratiques interdites; littératie en IA |
| 2 août 2025 | Obligations des modèles d'IA à usage général; organes de gouvernance; règles sur les sanctions |
| 2 août 2026 | La plupart des autres dispositions, dont la transparence prévue à l'article 50; pouvoirs d'exécution de la Commission à l'égard des modèles à usage général |
| 2 août 2027 | Les modèles à usage général mis sur le marché avant le 2 août 2025 doivent se conformer |
| 2 déc. 2027 | Obligations du haut risque pour les systèmes de l'annexe III (autonomes) *(reportées par l'omnibus sur l'IA de 2026)* |
| 2 août 2028 | Obligations du haut risque pour les systèmes de l'annexe I (intégrés à des produits) *(reportées par l'omnibus sur l'IA de 2026)* |
| 2 août 2030 | Les systèmes à haut risque destinés aux autorités publiques doivent se conformer |
| 31 déc. 2030 | Les composants d'IA des systèmes d'information européens à grande échelle (annexe X) doivent se conformer |

La date initiale de la plupart des obligations du haut risque était le 2 août 2026. L'[omnibus sur l'IA](/watch/eu-ai-omnibus-in-force/), en vigueur depuis le 27 juillet 2026, l'a remplacée par des dates fixes plus tardives.
"""),
"/frameworks/eu-ai-act-penalties/": dict(title="Règlement européen sur l'IA : sanctions et application",
summary="Des amendes pouvant atteindre 35 millions d'euros ou 7 % du chiffre d'affaires mondial, et qui les applique.",
body="""
## Amendes maximales (article 99)

| Manquement | Amende maximale (le montant le plus élevé des deux) |
|---|---|
| Pratiques interdites | 35 millions d'euros ou 7 % du chiffre d'affaires annuel mondial |
| La plupart des autres obligations (haut risque, transparence, obligations des opérateurs) | 15 millions d'euros ou 3 % |
| Fourniture d'informations inexactes ou trompeuses aux autorités | 7,5 millions d'euros ou 1 % |

Pour les PME et les jeunes pousses, c'est le montant le **moins élevé** des deux qui s'applique. Pour les fournisseurs de modèles d'IA à usage général, la Commission peut imposer des amendes pouvant atteindre 15 millions d'euros ou 3 %.

## Qui applique les règles

- Les **autorités nationales de surveillance du marché** pour les systèmes d'IA, qui peuvent exiger de la documentation, accéder au code source dans certains cas et ordonner le retrait ou le rappel.
- Le **Bureau de l'IA** pour les modèles d'IA à usage général.
- Les **autorités de protection des données** continuent d'appliquer le RGPD en parallèle.

Les États membres fixent leurs propres règles sur les sanctions à l'intérieur de ces plafonds et doivent tenir compte de la nature, de la gravité et de la durée du manquement, de la coopération et des infractions antérieures.
"""),
"/frameworks/eu-ai-act-ai-literacy/": dict(title="Règlement européen sur l'IA : la littératie en IA (article 4)",
summary="Pourquoi la formation du personnel en IA est devenue une question juridique en 2025, et comment bâtir un programme de littératie proportionné.",
body="""
L'article 4 s'applique depuis le **2 février 2025**. Tel qu'adopté en 2024, il exige que les fournisseurs et les déployeurs prennent des mesures pour garantir, dans toute la mesure du possible, un niveau suffisant de littératie en IA chez leur personnel et les autres personnes qui exploitent des systèmes d'IA pour leur compte, en tenant compte de leurs connaissances, de leur expérience, du contexte d'utilisation et des personnes touchées.

L'[omnibus sur l'IA](/watch/eu-ai-omnibus-in-force/) de 2026 a revu cet article dans le cadre de son train de simplification. **Consultez le texte consolidé** pour savoir comment l'obligation est désormais formulée. Quoi qu'il en soit, le besoin pratique demeure : les déployeurs d'IA à haut risque doivent confier le contrôle à des personnes qui possèdent la compétence, la formation et l'autorité nécessaires, ce qui est impossible sans littératie.

## Un programme proportionné

- **Tout le monde :** ce qu'est l'IA et ce qu'elle n'est pas, la politique d'utilisation acceptable de l'organisation, comment repérer et signaler les problèmes.
- **Utilisateurs d'outils précis :** la finalité prévue de l'outil, ses limites, ses modes de défaillance connus et quand passer outre à ses résultats.
- **Responsables de la surveillance et concepteurs :** évaluation des risques, essais, documentation et obligations légales qui s'appliquent à leurs systèmes.
- **Dirigeants et conseils d'administration :** les questions à poser (voir notre [guide pour les conseils](/guides/board-oversight-questions/)).

Consignez qui a été formé sur quoi. Voir notre [guide de littératie en IA](/guides/ai-literacy-program/).
"""),
"/frameworks/eu-ai-act-fria/": dict(title="Règlement européen sur l'IA : l'analyse d'impact sur les droits fondamentaux (article 27)",
summary="Quels déployeurs doivent évaluer l'impact sur les droits fondamentaux avant d'utiliser un système d'IA à haut risque, et ce que couvre l'analyse.",
body="""
Avant la première utilisation de certains systèmes d'IA à haut risque, certains **déployeurs** doivent évaluer l'impact sur les droits fondamentaux.

## Qui doit la réaliser

- Les organismes de **droit public** et les **entités privées qui fournissent des services publics**, lorsqu'ils déploient des systèmes à haut risque de l'annexe III (sauf les infrastructures critiques).
- Les déployeurs d'IA utilisée pour l'**évaluation de la solvabilité** ou la notation de crédit, et pour l'**évaluation des risques et la tarification en assurance vie et maladie**.

## Ce qu'elle couvre

1. Les processus du déployeur dans lesquels le système sera utilisé, et sa finalité prévue.
2. La durée et la fréquence d'utilisation.
3. Les catégories de personnes et de groupes susceptibles d'être touchés.
4. Les risques précis de préjudice pour ceux-ci.
5. Le fonctionnement du contrôle humain.
6. Ce qui se passe si les risques se concrétisent, y compris la gouvernance interne et les mécanismes de plainte.

Le déployeur communique les résultats à l'autorité de surveillance du marché au moyen d'un modèle fourni par le Bureau de l'IA. Lorsqu'une analyse d'impact relative à la protection des données au sens du RGPD couvre déjà certains points, l'analyse d'impact sur les droits fondamentaux la complète.

Notre [méthode](/method/) utilise les mêmes six questions au cœur de son étape d'impact, de sorte qu'un seul travail peut servir aux deux.
"""),
}
