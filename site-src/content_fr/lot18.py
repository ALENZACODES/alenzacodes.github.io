# Traductions françaises, lot 18 : analyses (suite) et revue mensuelle de 2026

SECTIONS = {}

PAGES = {
"/blog/28-years-of-canadian-wages/": dict(title="La prime salariale des services techniques au Canada est passée de 22 % à 40 %",
summary="En 1997, les travailleurs des services professionnels, scientifiques et techniques gagnaient 22 % de plus par semaine que la moyenne des salariés canadiens. En 2025, la prime était de 40 %.",
body="""
Statistique Canada suit la rémunération hebdomadaire moyenne par industrie depuis 1997. Nous avons comparé le secteur des services professionnels, scientifiques et techniques à l'ensemble des industries.

[[chart:wages]]

## L'écart s'est creusé

| | 1997 | 2025 |
|---|---|---|
| Ensemble des industries | 573 $ | 1 330 $ |
| Services professionnels, scientifiques et techniques | 703 $ | 1 859 $ |
| Prime | 22 % | **40 %** |

En 28 ans, la prime associée au travail technique et professionnel a presque doublé.

## Pourquoi c'est important

À mesure que l'IA change la valeur du travail, les écarts salariaux entre les secteurs peuvent se creuser davantage. Pour les organisations qui planifient l'adoption de l'IA, c'est à la fois un signal de coût (les compétences spécialisées coûtent cher) et un signal d'équité : qui profite des gains de productivité tirés de l'IA, et qui n'en profite pas, est une question que les organismes de réglementation posent de plus en plus. Voir notre [guide pas à pas de l'évaluation d'impact](/guides/impact-assessment-walkthrough/).

Les chiffres sont en dollars courants, non corrigés de l'inflation, pour les salariés à temps plein et à temps partiel réunis.
"""),
"/blog/what-education-earns-in-canada/": dict(title="Ce que rapporte chaque niveau de scolarité dans les grandes villes du Canada",
summary="Les données du recensement montrent qu'un titulaire de doctorat âgé de 25 à 64 ans gagnait un revenu médian de 90 000 $ en 2020, plus du double d'un diplômé du secondaire. L'échelle est semblable dans chaque grande ville.",
body="""
Les compétences en IA reposent sur l'éducation et la formation. Le Recensement de 2021 indique le revenu d'emploi médian des personnes de 25 à 64 ans selon leur plus haut diplôme. Notre fondateur publie les tableaux sur Kaggle.

[[chart:edu_income]]

## L'échelle de la scolarité

À l'échelle du Canada, le revenu d'emploi médian en 2020 était d'environ **38 000 $ avec un diplôme d'études secondaires**, **60 000 $ avec un baccalauréat**, **70 000 $ avec une maîtrise** et **90 000 $ avec un doctorat**. Toronto, Montréal, Vancouver, Ottawa–Gatineau et Calgary présentent la même échelle, avec de faibles différences.

## Ce que cela signifie pour l'IA

- **Le perfectionnement paie.** Une formation pratique et courte en IA pour les personnes sans diplôme universitaire pourrait être l'un des investissements les plus rentables pour un gouvernement ou un employeur.
- **L'accès est inégal.** Si les outils et les emplois en IA récompensent les diplômes supérieurs, l'écart illustré dans le graphique pourrait se creuser. L'équité a sa place dans la stratégie d'IA, pas seulement dans les essais des modèles.
- **La littératie est une obligation, pas un avantage.** Les lois s'attendent de plus en plus à ce que les organisations forment le personnel qui utilise l'IA. Voir la [littératie en IA](/guides/ai-literacy-program/).

Le revenu de 2020 a été touché par la pandémie, et il s'agit de médianes pour l'ensemble des domaines d'études.
"""),
"/blog/toronto-speaks-many-languages/": dict(title="Toronto parle de nombreuses langues. L'IA publique doit en faire autant",
summary="Environ 4,4 % des Torontois ne peuvent soutenir une conversation ni en anglais ni en français. Dans certains quartiers, c'est plus d'une personne sur cinq. Cela change la façon dont les agents conversationnels municipaux doivent être testés.",
body="""
Quand une ville met un agent conversationnel d'IA sur son site Web, qui peut réellement s'en servir? Le Recensement de 2021 demande aux gens s'ils peuvent soutenir une conversation en anglais ou en français. Notre fondateur publie les profils des quartiers de Toronto sur Kaggle.

**À l'échelle de la ville, environ 4,4 % des résidents des ménages privés ne parlent ni l'anglais ni le français.** Dans certains quartiers, la proportion est beaucoup plus élevée.

[[chart:toronto_neither]]

À **Milliken, plus du quart des résidents** ne peuvent converser dans aucune des deux langues officielles; à Steeles et à Agincourt North, c'est environ une personne sur cinq.

## Quelles langues

[[chart:toronto_langs]]

Le mandarin, l'espagnol, le tagalog, le cantonais et le hindi sont chacun connus de plus de 100 000 Torontois.

## Ce que cela signifie pour les services d'IA

- **Faites des essais dans les langues que parlent les résidents**, pas seulement en anglais. Un agent conversationnel qui échoue en cantonais laisse tomber un quartier.
- **Gardez une voie humaine** qui ne dépend pas de l'agent conversationnel, avec de l'interprétation.
- **Mesurez l'équité d'une langue à l'autre :** les réponses restent-elles exactes et complètes lorsque la question arrive dans une autre langue, ou dans un anglais imparfait?

Ce sont précisément les scénarios de nos [spécialités d'essai](/services/testing-specialties/) et de notre [exemple d'évaluation de l'agent conversationnel d'un canton fictif](/services/sample-report/).

Les valeurs du recensement sont arrondies au hasard; les petits chiffres par quartier sont donc approximatifs.
"""),
"/blog/compute-thresholds-in-ai-law/": dict(title="Les seuils de calcul dans les lois sur l'IA, et ce qu'ils laissent de côté",
summary="L'Union européenne, la Californie, New York et la Corée du Sud utilisent toutes la puissance de calcul d'entraînement pour décider quels modèles d'IA sont soumis à des règles supplémentaires. Voici ce que signifient ces chiffres.",
body="""
La plupart des lois sur l'IA encadrent des **usages** (l'embauche, le crédit, la santé). Quelques-unes encadrent aussi des **modèles**, et il leur faut un moyen de décider lesquels. Jusqu'ici, la réponse est la puissance de calcul d'entraînement : le nombre total d'opérations arithmétiques utilisées pour entraîner un modèle.

| Loi | Seuil | Ce qu'il déclenche |
|---|---|---|
| Règlement européen sur l'IA | 10^25 opérations en virgule flottante | Présomption de « risque systémique » pour les modèles à usage général : évaluations, déclaration des incidents, cybersécurité |
| TFAIA de la Californie (SB 53) | 10^26 opérations | Cadres des développeurs de modèles de pointe et déclaration des incidents |
| Loi RAISE de New York | 10^26 opérations | Cadres de sécurité, rapports de transparence, déclaration des incidents |
| Loi-cadre sur l'IA de la Corée du Sud | 10^26 opérations | Obligations de sécurité supplémentaires |

## À quoi ressemble un modèle de 10^26

10^26, c'est un un suivi de vingt-six zéros. On estime que seule une poignée des plus grands modèles entraînés par les principaux laboratoires dépasse ce seuil. Le seuil européen de 10^25 vise un groupe plus large.

## Pourquoi la puissance de calcul, et ses limites

La puissance de calcul est mesurable et corrélée aux capacités, ce qui en fait une ligne pratique pour les organismes de réglementation. Mais l'efficacité ne cesse de s'améliorer : des modèles plus petits font aujourd'hui ce que de plus grands faisaient il y a un ou deux ans. C'est pourquoi l'Union européenne permet à la Commission de désigner des modèles sous le seuil, et pourquoi l'essentiel du risque tient encore à la **façon** dont un modèle est utilisé, et non à sa taille.

Pour la plupart des organisations, la conclusion pratique est simple : vous êtes probablement un **déployeur**, pas un développeur de modèles de pointe. Vos obligations découlent de l'usage que vous faites de l'IA. Commencez par le [classement selon le risque](/guides/risk-tiering/).
"""),
"/blog/ai-governance-research-by-the-numbers/": dict(title="La recherche sur la gouvernance de l'IA a quadruplé en 2025",
summary="Les articles qui mentionnent « AI governance » sont passés d'une poignée par année en 2018 à des milliers en 2025 et en 2026. La plupart ont paru au cours des deux dernières années.",
body="""
Quelle est l'ampleur de la recherche sur la gouvernance de l'IA? Nous avons demandé à **OpenAlex**, un index ouvert de plus de 250 millions de travaux savants, combien d'articles mentionnent trois expressions dans leur titre ou leur résumé, année par année.

[[chart:openalex]]

## Ce que cela montre

- Les travaux qui mentionnent **« AI governance »** sont passés de 15 en 2018 à **866 en 2024**, à **3 502 en 2025** et à plus de **12 000 en 2026** jusqu'ici.
- **« AI safety »** et **« AI regulation »** suivent la même courbe, avec la hausse la plus forte après 2023, l'année où l'IA générative s'est généralisée.

## Ce que cela signifie

La recherche sur la gouvernance n'est plus un créneau. Les décideurs et les praticiens disposent de plus de preuves que jamais, mais aussi de plus de bruit. Les articles utiles mettent quelque chose à l'épreuve : une méthode d'évaluation, un audit, une comparaison de systèmes réels.

## Bien utiliser la recherche

- **Vérifiez la revue.** Les prépublications ne sont pas évaluées par les pairs.
- **Préférez les évaluations aux opinions.**
- **Lisez d'abord la section sur les limites.**

Notre page hebdomadaire [Les dernières nouvelles des sources officielles](/watch/latest/) répertorie les nouvelles prépublications sur la gouvernance, aux côtés des avis gouvernementaux.

**Mises en garde :** la couverture d'OpenAlex change à mesure qu'il indexe de nouvelles sources, et une partie de la hausse de 2026 peut refléter une meilleure couverture des travaux récents. Ces décomptes ne retiennent que les expressions exactes.
"""),
"/blog/2026-january/": dict(title="Janvier 2026 : le mois où les lois sur l'IA sont entrées en vigueur",
summary="Des lois du Texas, de la Californie et de l'Illinois sont entrées en vigueur le 1er janvier, la loi-cadre sud-coréenne sur l'IA a suivi le 22, et les organismes de protection de la vie privée canadiens se sont penchés sur les scribes IA.",
body="""
Si 2025 a été l'année de la rédaction, janvier 2026 a été le mois où l'on a appuyé sur l'interrupteur.

## Ce qui s'est passé

- **1er janvier.** La Responsible AI Governance Act du Texas, la loi californienne sur la transparence de l'IA de pointe (SB 53), les modifications de l'Illinois sur l'IA en emploi et la règle ontarienne sur la divulgation de l'IA dans les offres d'emploi sont toutes entrées en vigueur. La loi modifiée de la Chine sur la cybersécurité, qui comporte désormais un article sur l'IA, aussi. Santé Canada a obtenu le pouvoir d'imposer des conditions aux homologations à tout moment du cycle de vie d'un instrument.
- **22 janvier.** La [loi-cadre sud-coréenne sur l'IA](/watch/korea-ai-basic-act/) est entrée en vigueur, deuxième loi nationale complète sur l'IA après celle de l'Union européenne, les amendes étant reportées d'au moins un an.
- **28 janvier.** Les commissaires à la protection de la vie privée de l'Ontario et de la Colombie-Britannique ont publié des [orientations sur les scribes IA](/watch/ai-scribe-guidance-ontario-bc/).

## Le registre fédéral américain

[[chart:fr_m1]]

Dix-neuf documents du Federal Register mentionnaient l'IA en janvier 2026, moins que les 32 de janvier 2025, lorsqu'un changement d'administration avait entraîné une vague de mesures exécutives.

## Notre lecture

La leçon de janvier : la conformité est devenue locale. Un même produit vendu à Toronto, à Austin et à Séoul relève maintenant de trois régimes différents.
"""),
"/blog/2026-february/": dict(title="Février 2026 : l'Inde rend visibles les médias synthétiques",
summary="Les nouvelles règles indiennes sur les technologies de l'information visant l'information générée synthétiquement sont entrées en vigueur le 20 février, pendant que New Delhi accueillait le Sommet sur l'impact de l'IA.",
body="""
Février a appartenu à l'Inde.

## Ce qui s'est passé

- **10 février.** L'Inde a publié des modifications à ses règles sur les technologies de l'information qui définissent l'« information générée synthétiquement » et obligent les plateformes à l'étiqueter. Elles [sont entrées en vigueur le 20 février](/watch/india-synthetic-content-rules/).
- **Février.** L'Inde a accueilli à New Delhi le **Sommet sur l'impact de l'IA**, le plus récent de la série amorcée à Bletchley Park en 2023.

## Le registre fédéral américain

[[chart:fr_m2]]

Dix-huit documents sur l'IA ce mois-ci, trois fois les six de février 2025. Le département de la Santé et des Services sociaux était en tête, et les Transports et Medicare étaient aussi actifs.

## Notre lecture

L'Inde a choisi d'encadrer les médias synthétiques par des règles applicables aux plateformes plutôt que par une loi autonome sur l'IA. Surveillez ce modèle : il est rapide, et il place l'obligation là où le contenu se propage.
"""),
"/blog/2026-march/": dict(title="Mars 2026 : l'Asie du Sud-Est se dote de sa première loi sur l'IA",
summary="La loi vietnamienne sur l'IA est entrée en vigueur le 1er mars, New York a finalisé la loi RAISE, et Santé Canada a mis à jour ses lignes directrices sur les changements importants.",
body="""
## Ce qui s'est passé

- **1er mars.** La [loi vietnamienne sur l'intelligence artificielle](/watch/vietnam-ai-law/) est entrée en vigueur, première loi complète sur l'IA en Asie du Sud-Est.
- **27 mars.** La gouverneure de New York a signé les modifications qui [finalisent la loi RAISE](/watch/new-york-raise-act-final/), alignant ses seuils pour les modèles de pointe sur ceux de la Californie.
- **31 mars.** Santé Canada a publié des lignes directrices mises à jour sur l'interprétation de la notion de **changement important** pour les instruments médicaux, la règle qui détermine quand un modèle d'IA modifié exige une nouvelle homologation. Voir notre [note](/watch/health-canada-2026-guidance/).
- **Mars.** La deuxième ébauche du code de bonnes pratiques de l'Union européenne sur le marquage et l'étiquetage des contenus générés par l'IA a été publiée.

## Le registre fédéral américain

[[chart:fr_m3]]

Quatorze documents sur l'IA, contre cinq en mars 2025.

## Notre lecture

Deux territoires très différents, Hanoï et Albany, ont légiféré ce mois-ci. Le droit de l'IA n'est plus un produit d'exportation européen; il s'écrit partout.
"""),
"/blog/2026-april/": dict(title="Avril 2026 : un tribunal suspend la loi du Colorado",
summary="Un juge magistrat fédéral a suspendu l'application de la loi du Colorado sur l'IA, ouvrant la voie à son abrogation. Les documents fédéraux sur l'IA ont presque triplé d'une année à l'autre.",
body="""
## Ce qui s'est passé

- **Avril.** Un juge magistrat fédéral a **suspendu l'application de la loi du Colorado sur l'IA**, la première loi complète d'un État américain sur l'IA, quelques semaines avant sa date d'entrée en vigueur reportée. Son remplacement a suivi en mai. Voir [Colorado](/world/colorado/).
- **Mars et avril.** Santé Canada a terminé un ensemble de cinq lignes directrices nouvelles ou révisées pour les instruments médicaux.

## Le registre fédéral américain

[[chart:fr_m4]]

Trente-huit documents du Federal Register mentionnaient l'IA en avril, près de trois fois les treize d'avril 2025. La **Securities and Exchange Commission** en a publié le plus, signe que l'IA est devenue un sujet courant de la réglementation des marchés.

## Notre lecture

Le Colorado a montré le prix d'être le premier : une loi ambitieuse, reportée à plusieurs reprises, puis suspendue par un tribunal. D'autres États constatent que des règles plus étroites, fondées sur la divulgation, résistent mieux.
"""),
"/blog/2026-may/": dict(title="Mai 2026 : l'Europe reporte ses échéances pour le haut risque",
summary="Les institutions européennes se sont entendues sur l'omnibus sur l'IA le 7 mai, et le Colorado a remplacé sa loi sur l'IA par une loi plus étroite le 14 mai.",
body="""
## Ce qui s'est passé

- **7 mai.** Le Parlement européen et le Conseil sont parvenus à un **accord provisoire sur l'omnibus sur l'IA**, reportant les obligations du haut risque à décembre 2027 et à août 2028 et ajoutant deux nouvelles interdictions. Il est devenu loi en juillet. Voir [notre note](/watch/eu-ai-omnibus-in-force/).
- **14 mai.** Le gouverneur du Colorado a signé la loi **SB 26-189**, qui remplace la loi sur l'IA de 2024 par une loi plus étroite sur la prise de décision automatisée à compter du 1er janvier 2027. Voir [notre note](/watch/colorado-replaces-ai-act/).

## Le registre fédéral américain

[[chart:fr_m5]]

Un autre mois chargé : 38 documents sur l'IA. La **National Science Foundation** était en tête, surtout avec des avis sur des programmes de recherche.

## Notre lecture

Reporter n'est pas déréglementer. L'Union européenne a conservé toutes les obligations du haut risque et n'a déplacé que les dates. Les organisations qui avaient mis leur travail de conformité en pause disposent maintenant de plus de temps, mais pas de moins de travail.
"""),
"/blog/2026-june/": dict(title="Juin 2026 : le Canada choisit une stratégie plutôt qu'une loi",
summary="Le Canada a lancé sa stratégie IA pour tous le 4 juin sans loi complète sur l'IA, et l'Union européenne a finalisé son code sur l'étiquetage des contenus générés par l'IA.",
body="""
## Ce qui s'est passé

- **4 juin.** Le premier ministre Mark Carney et le ministre de l'IA Evan Solomon ont lancé **IA pour tous**, la stratégie renouvelée du Canada en matière d'IA. Elle s'appuie sur la réforme de la protection des renseignements personnels, une loi sur les préjudices en ligne et des mesures ciblées, et propose une certification canadienne d'IA digne de confiance. Voir [notre note](/watch/canada-ai-for-all/).
- **10 juin.** La Commission européenne a publié la version définitive du **code de bonnes pratiques sur la transparence des contenus générés par l'IA**. Voir [notre note](/watch/eu-transparency-code/).

## Le registre fédéral américain

[[chart:fr_m6]]

Dix-neuf documents sur l'IA, autant qu'en juin 2025, répartis entre de nombreux organismes.

## Notre lecture

Le pari du Canada est que la confiance peut venir du droit existant et d'une certification, plutôt que d'une nouvelle loi. Le fardeau revient donc aux organisations de montrer que leur IA est digne de confiance, ce que font précisément une bonne documentation et des essais indépendants.
"""),
"/blog/2026-july/": dict(title="Juillet 2026 : l'omnibus sur l'IA devient loi",
summary="Le règlement (UE) 2026/1744 est entré en vigueur le 27 juillet. Le Japon a adopté son deuxième plan de base sur l'IA, et la Chine a encadré les compagnons d'IA à l'apparence humaine.",
body="""
## Ce qui s'est passé

- **8 juillet.** L'omnibus sur l'IA a été signé; il a été publié au Journal officiel le 24 juillet et **est entré en vigueur le 27 juillet**.
- **14 juillet.** Le Japon a adopté son **deuxième plan de base sur l'IA**, qui met l'accent sur la cyberdéfense et l'IA au service de la science. Voir [notre note](/watch/japan-ai-basic-plan/).
- **15 juillet.** Les mesures provisoires de la Chine sur les **services interactifs d'IA anthropomorphes (à l'apparence humaine)** sont entrées en vigueur. Voir [notre note](/watch/china-ai-rules-2026/).

## Le registre fédéral américain

[[chart:fr_m7]]

Le mois le plus chargé de l'année : **39 documents sur l'IA**, avec en tête le département de la Santé et des Services sociaux et celui de l'Énergie.

## Notre lecture

En juillet, les compagnons d'IA sont passés d'une tendance commerciale à une catégorie réglementée. Attendez-vous à d'autres règles sur la dépendance affective, les mineurs et la divulgation en 2027.
"""),
"/blog/2026-august/": dict(title="Août 2026 : les règles européennes de transparence s'appliquent",
summary="L'article 50 du règlement européen sur l'IA a commencé à s'appliquer le 2 août, tout comme le pouvoir de la Commission d'infliger des amendes aux fournisseurs d'IA à usage général. La FDA a esquissé une approche pour les dispositifs fondés sur l'IA générative.",
body="""
## Ce qui s'est passé

- **2 août.** Les **obligations de transparence de l'article 50** du règlement européen sur l'IA ont commencé à s'appliquer : informer les gens lorsqu'ils interagissent avec une IA, marquer les contenus synthétiques, étiqueter les hypertrucages. Les pouvoirs d'application de la Commission à l'égard des modèles d'IA à usage général ont pris effet le même jour. Voir l'[article 50](/frameworks/eu-ai-act-transparency/).
- **Mi-août.** La FDA a publié un **document de réflexion sur les dispositifs médicaux intégrant l'IA générative**, les commentaires étant attendus en octobre. Voir [notre note](/watch/fda-genai-discussion-paper/).

## Le registre fédéral américain

[[chart:fr_m8]]

Trente-trois documents sur l'IA, contre sept en août 2025. Le Commerce était en tête.

## Notre lecture

Depuis août, tout agent conversationnel qui s'adresse à des utilisateurs de l'Union européenne doit dire qu'il en est un. Cela paraît simple. Lors de nos essais, nous constatons souvent que la divulgation manque sur mobile, en mode vocal ou après une longue conversation.
"""),
"/blog/2026-september/": dict(title="Septembre 2026 : les cadres de sécurité arrivent à maturité",
summary="La Chine a publié une nouvelle version de son cadre de gouvernance de la sécurité de l'IA, un projet de loi d'initiative parlementaire britannique a cherché à interdire la superintelligence, et la SEC a continué d'écrire sur l'IA.",
body="""
## Ce qui s'est passé

- **Septembre.** La Chine a mis à jour son **cadre national de gouvernance de la sécurité de l'IA**, qui en est à sa troisième version. Voir [Chine](/world/china/).
- **Septembre.** Un projet de loi d'initiative parlementaire visant à interdire la « superintelligence artificielle » a été déposé au Parlement du Royaume-Uni, sans l'appui du gouvernement. Voir [notre note sur le Royaume-Uni](/watch/uk-committee-ai-bill/).

## Le registre fédéral américain

[[chart:fr_m9]]

Vingt-neuf documents sur l'IA. La **Securities and Exchange Commission** était de nouveau en tête.

## Notre lecture

Les cadres de sécurité deviennent des documents que les organismes de réglementation s'attendent à lire : celui de la Chine à l'échelle nationale, et ceux des développeurs de modèles de pointe en vertu des lois de la Californie et de New York. La question pour 2027 est de savoir si quelqu'un d'indépendant les vérifie.
"""),
"/blog/2026-october/": dict(title="Octobre 2026 : la médecine se demande comment juger l'IA générative",
summary="La période de commentaires sur le document de la FDA consacré aux dispositifs fondés sur l'IA générative a pris fin, et le Royaume-Uni a indiqué qu'une loi propre à l'IA n'était pas encore décidée.",
body="""
## Ce qui s'est passé

- **19 octobre.** La période de commentaires sur le **document de réflexion de la FDA sur les dispositifs médicaux fondés sur l'IA générative** a pris fin. La question qu'il pose, soit comment évaluer un système capable de répondre à presque tout, dépasse largement la médecine.
- **Octobre.** Un représentant du gouvernement britannique a indiqué qu'une loi propre à l'IA, et des pouvoirs légaux pour l'AI Security Institute, n'étaient pas encore décidés.
- **Fin octobre.** Le Canada et l'Union européenne ont annoncé un nouveau partenariat lors de leur sommet, avec le ministre Solomon et la vice-présidente exécutive de la Commission, Mme Virkkunen.

## Le registre fédéral américain

[[chart:fr_m10]]

Trente et un documents sur l'IA, avec en tête la SEC et le département de la Santé et des Services sociaux.

## Notre lecture

L'IA générative brise l'ancien modèle d'évaluation fondé sur un usage prévu fixe et un jeu d'essai fixe. L'évaluation axée sur les compétences, qui met un système à l'épreuve sur l'éventail des tâches qu'il rencontrera, est la direction que prennent l'assurance de l'IA médicale comme celle de l'IA en général.
"""),
"/blog/2026-november/": dict(title="Novembre 2026 : la Grande-Bretagne débat d'une loi sur l'IA, le Canada finance la puissance de calcul",
summary="Un comité spécial britannique a réclamé un projet de loi sur la sûreté et la sécurité de l'IA, l'Union européenne a tenu son sommet Apply AI, et le Canada a bonifié de 700 millions de dollars son Fonds pour l'accès à la puissance de calcul pour l'IA.",
body="""
## Ce qui s'est passé

- **Novembre.** Un comité spécial de la Chambre des communes a recommandé un **projet de loi sur la sûreté et la sécurité de l'IA** et un organisme de réglementation de l'IA créé par la loi. Voir [notre note](/watch/uk-committee-ai-bill/).
- **16 novembre.** La Commission européenne a tenu le **sommet Apply AI** sur l'adoption de l'IA.
- **19 novembre.** Un organisme fédéral américain a publié une demande de commentaires sur les **politiques d'utilisation de l'IA générative dans les décisions administratives de l'organisme**, signe que l'IA dans les décisions gouvernementales passe du projet pilote à la politique.
- **26 novembre.** Le Canada a annoncé une **bonification de 700 millions de dollars du Fonds pour l'accès à la puissance de calcul pour l'IA** destiné aux petites et moyennes entreprises canadiennes, avec un soutien à des dizaines d'entreprises.

## Le registre fédéral américain

[[chart:fr_m11]]

Vingt-deux documents sur l'IA, avec en tête la SEC, le département de la Santé et des Services sociaux et celui du Travail.

## Notre lecture

Les fonds du Canada pour la puissance de calcul et la question américaine des décisions administratives vont dans le même sens : les gouvernements passent du discours sur l'IA à son utilisation et à son financement. La gouvernance doit suivre le rythme du déploiement.
"""),
"/blog/2026-december/": dict(title="Décembre 2026 : bilan de l'année, et ce qui s'en vient",
summary="L'interdiction européenne des applications de « dénudage » par l'IA a commencé à s'appliquer le 2 décembre. En rétrospective, les documents fédéraux américains sur l'IA ont augmenté de 73 % par rapport à 2025, et 2027 apporte une vague de nouvelles échéances.",
body="""
## Ce qui s'est passé (jusqu'ici)

- **2 décembre.** L'interdiction européenne des systèmes d'IA qui génèrent des images intimes non consensuelles, les applications dites de **« dénudage »**, a commencé à s'appliquer, et la Commission a lancé une consultation sur un projet de lignes directrices à ce sujet.

## L'année 2026 en un graphique

[[chart:fr_monthly]]

Les organismes fédéraux américains ont publié **301** documents du Federal Register mentionnant l'IA en 2026 (jusqu'au 3 décembre), contre **174** pour toute l'année 2025, soit une **hausse de 73 %**.

## L'année en cinq lignes

1. **Le droit de l'IA est entré en vigueur** en Corée du Sud, au Vietnam, au Texas, en Californie et en Illinois.
2. **L'Europe a reporté ses règles du haut risque sans les affaiblir.**
3. **Le Canada a choisi une stratégie plutôt qu'une loi**, et a financé la puissance de calcul.
4. **Les organismes de réglementation de la santé** ont le plus travaillé les détails, des scribes IA aux dispositifs fondés sur l'IA générative.
5. **Les acheteurs publics** ont commencé à exiger la traçabilité, la reddition de comptes et l'accessibilité.

## En 2027

La loi du Colorado sur l'ADMT, la loi RAISE de New York et les règles californiennes sur les décisions automatisées le 1er janvier; la fin de la période de grâce en Corée; les obligations européennes du haut risque à partir de décembre. Voir le [calendrier de conformité](/watch/calendar/).
"""),
}
