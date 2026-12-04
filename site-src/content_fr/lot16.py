# Traductions françaises, lot 16 : Veille IA

SECTIONS = {
"/watch/": dict(
title="Veille IA",
summary="Des notes de veille sur les lois, les règles et les orientations en matière d'IA qui ont changé au cours de la dernière année, chacune avec un lien vers les sources officielles.",
intro="""
La Veille IA est notre registre continu des changements. Chaque note explique **ce qui s'est passé, qui est touché et quoi faire ensuite**, en langage clair, avec un lien vers le texte officiel. Nous privilégions les sources primaires (assemblées législatives, organismes de réglementation, journaux officiels) et indiquons la date de notre dernière vérification.

Vous cherchez les échéances à venir? Consultez le [calendrier de conformité](/watch/calendar/).
"""),
}

PAGES = {
"/watch/calendar/": dict(title="Calendrier de conformité en IA : les dates clés à venir", short="Calendrier de conformité",
summary="Les échéances des lois et des orientations sur l'IA déjà fixées aujourd'hui, de janvier 2027 à 2030.",
body="""
Ces dates figurent dans des lois ou des orientations officielles en date de notre dernière révision. Les dates peuvent bouger, comme l'omnibus européen sur l'IA l'a montré en 2026; vérifiez donc la page liée avant de planifier en fonction de l'une d'elles.

| Date | Territoire | Ce qui s'applique |
|---|---|---|
| 1er janv. 2027 | Colorado, États-Unis | La loi SB 26-189 (technologies de prise de décision automatisée) entre en vigueur et remplace la Colorado AI Act de 2024. [Détails](/world/colorado/) |
| 1er janv. 2027 | New York, États-Unis | Les obligations de transparence de la loi RAISE pour les modèles de pointe entrent en vigueur. [Détails](/watch/new-york-raise-act-final/) |
| 1er janv. 2027 | Californie, États-Unis | Les exigences relatives aux technologies de prise de décision automatisée (ADMT) prévues par les règlements de la CCPA commencent à s'appliquer. [Détails](/world/california/) |
| À partir de janv. 2027 | Corée du Sud | La période de grâce d'au moins un an prévue par la loi-cadre sur l'IA pourrait prendre fin. [Détails](/world/south-korea/) |
| 2 août 2027 | Union européenne | Les modèles d'IA à usage général mis sur le marché avant le 2 août 2025 doivent se conformer au règlement sur l'IA. [Détails](/frameworks/eu-ai-act-gpai/) |
| 2 déc. 2027 | Union européenne | Les obligations du haut risque s'appliquent aux systèmes d'IA autonomes (annexe III), comme les outils d'embauche, de crédit et d'éducation. [Détails](/frameworks/eu-ai-act-high-risk/) |
| 2 août 2028 | Union européenne | Les obligations du haut risque s'appliquent à l'IA intégrée à des produits réglementés (annexe I), dont de nombreux dispositifs médicaux. [Détails](/healthcare/eu-ai-act-and-mdr/) |
| 2 août 2030 | Union européenne | Les systèmes d'IA à haut risque utilisés par les autorités publiques doivent être conformes. [Détails](/frameworks/eu-ai-act-timeline/) |

**Ajoutez ces dates à votre propre calendrier :** [téléchargez le fichier de calendrier (.ics)](/assets/alenza-ai-deadlines.ics). Il fonctionne avec Outlook, Google Agenda et Calendrier d'Apple; chaque événement renvoie à sa page sur ce site. Les intitulés des événements sont en anglais.

## Comment utiliser ce calendrier

- **Partez de la date et remontez le temps.** Un système à haut risque exige de la documentation, des essais et un système qualité des mois avant l'échéance, pas le jour même.
- **Suivez le système, pas seulement la loi.** Une date ne compte que si l'un de vos systèmes est visé. Partez de votre [inventaire de l'IA](/guides/build-an-ai-inventory/).
- **Surveillez les changements.** Abonnez-vous à la source officielle de chaque territoire où vous exercez vos activités.
"""),
"/watch/eu-ai-omnibus-in-force/": dict(title="L'omnibus européen sur l'IA est en vigueur : les échéances du haut risque reportées à 2027 et 2028", short="Omnibus européen sur l'IA en vigueur",
summary="Le règlement (UE) 2026/1744 a modifié le règlement sur l'IA en juillet 2026, reportant les obligations du haut risque et ajoutant deux nouvelles interdictions.",
body="""
## Ce qui s'est passé

La Commission européenne a proposé un « omnibus numérique sur l'IA » le 19 novembre 2025 afin de simplifier la mise en œuvre du règlement sur l'IA. Le Parlement et le Conseil sont parvenus à un accord provisoire le 7 mai 2026. Le texte définitif, le **règlement (UE) 2026/1744**, a été signé le 8 juillet 2026, publié au Journal officiel le 24 juillet 2026 et est entré en vigueur le **27 juillet 2026**.

## Les changements les plus importants

- **De nouvelles dates pour l'IA à haut risque.** Les obligations visant les systèmes autonomes à haut risque énumérés à l'annexe III (par exemple l'emploi, l'éducation, le crédit) s'appliquent désormais à compter du **2 décembre 2027**. L'IA à haut risque intégrée à des produits couverts par la législation sectorielle de l'annexe I (par exemple les dispositifs médicaux et les machines) suit à compter du **2 août 2028**. La date initiale était le 2 août 2026.
- **Des dates fixes, pas un déclencheur.** La Commission avait proposé de lier le report à la disponibilité des normes. Les législateurs ont préféré des dates fixes, pour la prévisibilité.
- **Deux nouvelles pratiques interdites.** Les systèmes d'IA qui génèrent des images intimes non consensuelles de personnes identifiables et du matériel d'abus sexuel d'enfants sont désormais interdits en vertu de l'article 5.
- **Détection des biais.** Une nouvelle base juridique permet aux fournisseurs et aux déployeurs de traiter des données personnelles de catégories particulières lorsque c'est strictement nécessaire pour détecter et corriger des biais, avec des garanties comme la pseudonymisation et la suppression.
- **Un critère de « composant de sécurité » plus étroit.** Une IA qui ne fait qu'assister les utilisateurs ou optimiser la performance ne devient pas automatiquement à haut risque.
- **Petites entreprises de taille intermédiaire.** Certains allègements prévus pour les PME s'étendent maintenant à une nouvelle catégorie de « petites entreprises de taille intermédiaire ».
- **L'enregistrement demeure.** La proposition de supprimer l'enregistrement dans la base de données de l'Union européenne pour certains systèmes a été abandonnée; les fournisseurs doivent toujours s'enregistrer.

## Que faire

1. Revoyez votre feuille de route en fonction des nouvelles dates, mais ne faites pas de pause. Sur le fond, les obligations n'ont pas changé.
2. Vérifiez si un système que vous traitiez comme étant à haut risque échappe maintenant à la définition plus étroite de composant de sécurité.
3. Si vous traitez des données sensibles pour des essais d'équité, documentez la nécessité et les garanties.

> Cette note résume des analyses publiées du texte définitif. Vérifiez les détails dans le Journal officiel avant de vous y fier.
"""),
"/watch/eu-transparency-code/": dict(title="L'Union européenne publie son code de bonnes pratiques définitif sur le marquage et l'étiquetage des contenus générés par l'IA", short="Code européen sur la transparence",
summary="Un code volontaire, publié le 10 juin 2026, qui montre aux fournisseurs et aux déployeurs comment s'acquitter des obligations de transparence de l'article 50.",
body="""
## Ce qui s'est passé

Le 10 juin 2026, la Commission européenne a publié la version définitive du **code de bonnes pratiques sur la transparence des contenus générés par l'IA**. Il a été rédigé par des experts indépendants dans le cadre d'un processus animé par le Bureau européen de l'IA, après des ébauches publiées en décembre 2025 et en mars 2026. Les obligations de transparence de l'article 50 du règlement sur l'IA sont devenues applicables le 2 août 2026.

## L'organisation du code

- **Section 1, fournisseurs.** Règles sur le marquage lisible par machine des contenus générés ou manipulés par l'IA, et sur leur détectabilité.
- **Section 2, déployeurs.** Règles sur l'étiquetage des hypertrucages et des textes générés par l'IA publiés pour informer le public sur des questions d'intérêt public.

Des commentaires publiés soulignent que le code définitif prévoit **plus d'une couche de marquage** (par exemple des métadonnées signées et un tatouage numérique), parce qu'aucune technique ne satisfait à elle seule à tous les critères d'efficacité, d'interopérabilité, de robustesse et de fiabilité de la loi. L'Union européenne a aussi créé un ensemble d'icônes que les déployeurs peuvent utiliser comme étiquettes.

## Qui devrait s'y intéresser

- Quiconque offre dans l'Union européenne un système d'IA générative qui produit des images, des sons, des vidéos ou du texte.
- Les médias, les services de marketing et les organismes publics qui publient des contenus synthétiques.

## Que faire

1. Décidez si vous signez. La signature est volontaire, mais elle offre un moyen reconnu de démontrer la conformité.
2. Répertoriez les endroits où vos produits génèrent du contenu, et vérifiez si les marques résistent aux modifications courantes.
3. Rédigez une règle d'étiquetage pour les hypertrucages et les textes d'intérêt public, et formez les personnes qui publient.
"""),
"/watch/fda-genai-discussion-paper/": dict(title="La FDA esquisse une approche réglementaire pour les dispositifs médicaux fondés sur l'IA générative", short="Document de la FDA sur l'IA générative",
summary="Un document de réflexion du CDRH publié en août 2026 se demande comment évaluer les dispositifs fondés sur l'IA générative; les commentaires ont pris fin le 19 octobre 2026.",
body="""
## Ce qui s'est passé

À la mi-août 2026, le Center for Devices and Radiological Health (CDRH) de la FDA a publié un **document de réflexion sur les dispositifs médicaux intégrant l'IA générative** et sollicité des commentaires jusqu'au 19 octobre 2026. Il ne s'agit pas de lignes directrices et il ne crée aucune obligation, mais il montre comment l'organisme réfléchit.

## Pourquoi l'IA générative est différente

Les modèles génératifs acceptent des entrées ouvertes, peuvent accomplir de nombreuses tâches et peuvent produire des résultats plausibles mais faux. Cela met à rude épreuve un modèle d'examen bâti autour d'un usage prévu fixe et d'un jeu d'essai fixe. Des commentateurs notent que le document emprunte des idées à la réflexion de la FDA sur l'aide à la décision clinique, notamment le degré d'indépendance avec lequel l'outil agit et la gravité possible d'une mauvaise réponse, et qu'il envisage d'évaluer ces dispositifs davantage comme une démonstration de compétence.

## Contexte

- La FDA ne réglemente pas l'IA en tant que telle. Elle réglemente les dispositifs médicaux, y compris ceux qui intègrent l'IA, par les voies 510(k), De Novo et PMA.
- En mars 2026, la FDA a accordé la désignation d'instrument novateur à une application clinique d'IA générative destinée aux patients, selon le Congressional Research Service.
- Les plans de contrôle des changements prédéterminés ([PCCP](/healthcare/fda-pccp/)) demeurent le principal outil pour les mises à jour planifiées des modèles.

## Que faire

Si vous concevez des produits de santé fondés sur de grands modèles de langage, définissez étroitement l'usage prévu, précisez qui intervient dans la boucle, bâtissez un jeu d'évaluation qui reflète de vraies entrées cliniques et planifiez la surveillance après la mise en marché dès le premier jour.
"""),
"/watch/canada-ai-for-all/": dict(title="Le Canada lance sa stratégie nationale « IA pour tous », sans loi propre à l'IA", short="Canada : IA pour tous",
summary="La stratégie de juin 2026 mise sur la réforme de la protection des renseignements personnels, une loi sur les préjudices en ligne et des mesures ciblées plutôt que sur une loi complète sur l'IA.",
body="""
## Ce qui s'est passé

Le 4 juin 2026, le premier ministre Mark Carney a lancé à Toronto **IA pour tous**, la stratégie nationale renouvelée du Canada en matière d'IA, en compagnie d'Evan Solomon, premier ministre de l'Intelligence artificielle et de l'Innovation numérique du Canada. La stratégie fait suite à une consultation nationale accélérée à l'automne 2025 et à l'abandon de la Loi sur l'intelligence artificielle et les données (LIAD, partie du projet de loi C-27) en janvier 2025.

## Ce qu'elle dit

- **Pas de loi complète sur l'IA pour l'instant.** Le gouvernement a dit qu'il ne voulait pas « surinvestir » dans la réglementation. La confiance doit venir d'une loi modernisée sur la protection des renseignements personnels dans le secteur privé et d'une loi renouvelée sur les préjudices en ligne.
- **Des mesures ciblées.** Des outils juridiques contre les hypertrucages, des interactions plus sûres avec les agents conversationnels (y compris pour les enfants) et une protection des consommateurs contre la tarification fondée sur la surveillance sont prévus.
- **Certification.** Un programme proposé de *certification canadienne d'IA digne de confiance* aiderait les gens à repérer les produits d'IA fiables.
- **Emplois et adoption.** La stratégie vise jusqu'à 90 000 emplois liés à l'IA pour les jeunes Canadiens, en plus de mesures d'adoption et d'investissement.

## Notre lecture

Pour les organisations au Canada, les règles pratiques demeurent la mosaïque qui existe déjà : les lois fédérales et provinciales sur la protection des renseignements personnels, les lois sur les droits de la personne, les organismes de réglementation sectoriels (Santé Canada, le BSIF, les autorités provinciales en valeurs mobilières et les ordres professionnels de juristes) et, pour le secteur public, la [Directive sur la prise de décisions automatisée](/frameworks/canada-directive-adm/). Une certification d'IA digne de confiance, si elle voit le jour, récompensera les organisations qui documentent déjà bien leurs systèmes.
"""),
"/watch/colorado-replaces-ai-act/": dict(title="Le Colorado abroge sa loi sur l'IA et la remplace par une loi plus étroite sur l'ADMT", short="Colorado : SB 26-189",
summary="La loi SB 26-189, signée le 14 mai 2026 et en vigueur le 1er janvier 2027, remplace les évaluations d'impact par la transparence et des droits pour les consommateurs.",
body="""
## Ce qui s'est passé

La loi du Colorado sur l'IA de 2024 (SB 24-205) était la première loi complète d'un État américain sur l'IA. Sa date d'entrée en vigueur a glissé de février 2026 au 30 juin 2026 et, en avril 2026, un juge magistrat fédéral en a suspendu l'application. Le **14 mai 2026**, le gouverneur Jared Polis a signé la loi **SB 26-189**, qui abroge et réédicte la loi avec une portée plus étroite. Elle entre en vigueur le **1er janvier 2027**.

## Ce qui a changé

- **De « l'IA à haut risque » à « l'ADMT ».** La loi vise désormais les technologies de prise de décision automatisée qui *influencent de façon importante* une décision lourde de conséquences (par exemple en emploi, en logement, en crédit, en assurance, en éducation ou en soins de santé).
- **Des obligations de processus allégées.** Les programmes obligatoires de gestion des risques et les évaluations d'impact annuelles disparaissent.
- **La transparence et les droits demeurent.** Attendez-vous à un avis préalable, à une explication après la décision et à des droits pour les consommateurs lorsque l'ADMT est utilisée.
- **Règles de responsabilité.** Les développeurs et les déployeurs peuvent être tenus responsables en vertu de la loi de l'État contre la discrimination pour des décisions influencées de façon importante par une ADMT visée, et les clauses contractuelles qui indemnisent une partie pour ses propres actes discriminatoires sont nulles.
- **Application.** Par le procureur général seulement, à titre de pratique commerciale déloyale, avec un avis et la possibilité de remédier aux manquements qui ne sont ni délibérés ni répétés.

## Que faire

Cartographiez les décisions que vos outils influencent, préparez les avis et les processus d'explication, et révisez les clauses d'indemnisation de vos contrats avec les fournisseurs avant le 1er janvier 2027.
"""),
"/watch/new-york-raise-act-final/": dict(title="New York finalise la loi RAISE sur les modèles d'IA de pointe", short="New York : loi RAISE",
summary="Signée en décembre 2025 et modifiée en mars 2026, la loi oblige les grands développeurs de modèles de pointe à publier des cadres de sécurité à partir de 2027.",
body="""
## Ce qui s'est passé

La gouverneure Kathy Hochul a signé la **Responsible AI Safety and Education (RAISE) Act** le 19 décembre 2025, à la condition que les législateurs adoptent des modifications en 2026. La modification a été signée le **27 mars 2026**. La loi entre en vigueur le **1er janvier 2027**.

## Ce qu'elle exige

- **Portée.** Les « modèles de pointe » entraînés avec plus de 10^26 opérations qui sont développés, déployés ou exploités dans l'État de New York. Les seuils correspondent maintenant à ceux de la Transparency in Frontier AI Act de la Californie.
- **Les grands développeurs de modèles de pointe** doivent rédiger, publier et suivre un cadre d'évaluation et de gestion des risques catastrophiques, et le réviser chaque année.
- **Des rapports de transparence** doivent être publiés avant ou au moment du déploiement d'un modèle de pointe nouveau ou modifié de façon importante : date de lancement, langues, modalités, usages prévus et restrictions.
- **La déclaration des incidents** de sécurité critiques.
- **Surveillance.** Un nouveau bureau au sein du Department of Financial Services de l'État de New York, financé en partie par des droits imposés aux grands développeurs.

## Qui est touché

Directement, seulement une poignée des plus grands développeurs de modèles. Indirectement, toute organisation qui achète auprès d'eux obtient une documentation de sécurité publiée qu'elle peut citer dans ses propres [examens des fournisseurs](/guides/vendor-ai-questionnaire/).
"""),
"/watch/us-executive-order-14365/": dict(title="Un décret américain cible les lois des États sur l'IA", short="Décret américain 14365",
summary="Le décret 14365 du 11 décembre 2025 a créé un groupe de travail fédéral chargé de contester les lois des États sur l'IA et a demandé un cadre national qui les primerait.",
body="""
## Ce qui s'est passé

Le 11 décembre 2025, le président Trump a signé le **décret 14365, « Ensuring a National Policy Framework for Artificial Intelligence »**. Il faisait suite à des tentatives infructueuses au Congrès d'ajouter un moratoire sur les lois des États en matière d'IA au projet de loi budgétaire de 2025 (le Sénat l'a retiré par 99 voix contre 1) et au projet de loi annuel sur la défense.

## Ce qu'il fait

- **Groupe de travail sur les litiges en IA.** Le procureur général doit créer un groupe de travail dont la seule tâche est de contester les lois des États sur l'IA, par exemple comme fardeaux inconstitutionnels sur le commerce entre États ou comme lois primées par des règles fédérales.
- **Évaluation des lois des États.** Le secrétaire au Commerce doit publier une évaluation qui recense les lois des États sur l'IA jugées « onéreuses ».
- **Conditions de financement.** Les États dont les lois sont jugées contraignantes pourraient perdre leur admissibilité à certains fonds de large bande (BEAD) non liés au déploiement.
- **Cadre national.** Les conseillers de la Maison-Blanche doivent travailler avec le Congrès à une loi qui primerait les lois contradictoires des États, tout en protégeant les enfants, en prévenant la censure, en respectant le droit d'auteur et en protégeant les collectivités.

## Ce qu'il ne fait pas

Un décret ne peut pas, à lui seul, abroger une loi d'un État. Tant qu'un tribunal n'a pas invalidé une loi d'un État ou que le Congrès ne l'a pas primée, les lois des États sur l'IA demeurent applicables, et les organisations devraient continuer de s'y conformer.
"""),
"/watch/health-canada-2026-guidance/": dict(title="Santé Canada resserre la surveillance du cycle de vie des instruments médicaux, y compris ceux à apprentissage automatique", short="Lignes directrices 2026 de Santé Canada",
summary="De nouvelles lignes directrices et des révisions publiées en mars et en avril 2026 portent sur les changements importants, les conditions, les preuves cliniques et l'analyse après la mise en marché.",
body="""
## Ce qui s'est passé

En mars et en avril 2026, Santé Canada a publié cinq lignes directrices nouvelles ou révisées pour les instruments médicaux des classes II à IV. Elles font suite à des modifications réglementaires en vigueur depuis le **1er janvier 2026** qui permettent au ministre d'imposer ou de modifier des **conditions** à une homologation d'instrument à tout moment du cycle de vie.

## Faits saillants pour les instruments d'IA et d'apprentissage automatique

- **Changement important.** Des lignes directrices mises à jour (31 mars 2026) sur l'interprétation de la notion de « changement important », qui détermine quand un instrument modifié exige une modification de l'homologation. Pour les instruments qui utilisent l'apprentissage automatique, un [plan de contrôle des changements prédéterminé](/healthcare/health-canada-pccp/) est le mécanisme qui permet d'autoriser à l'avance des changements planifiés aux modèles.
- **Preuves cliniques.** Un accent accru sur les preuves tout au long du cycle de vie, les données et les preuves du monde réel, et l'analyse comparative entre les sexes et les genres plus (ACS Plus).
- **Après la mise en marché.** Les fabricants continuent de produire des rapports de synthèse périodiques, et Santé Canada peut demander des analyses liées à un problème lorsqu'un instrument pourrait ne plus satisfaire aux exigences de sécurité et d'efficacité.

Les lignes directrices sont des outils administratifs qui n'ont pas force de loi; les exigences contraignantes demeurent dans la Loi sur les aliments et drogues et le Règlement sur les instruments médicaux.

## Que faire

Si vous détenez ou prévoyez une homologation pour un instrument à apprentissage automatique, revoyez votre procédure de gestion des changements, votre PCCP et la façon dont vous produiriez sur demande une analyse liée à un problème.
"""),
"/watch/ai-scribe-guidance-ontario-bc/": dict(title="Les organismes de réglementation de la vie privée de l'Ontario et de la Colombie-Britannique publient des orientations sur les scribes IA", short="Orientations sur les scribes IA",
summary="Lors de la Journée de la protection des données 2026, le CIPVP de l'Ontario et l'OIPC de la Colombie-Britannique ont publié des orientations sur l'utilisation des scribes IA avec des renseignements sur les patients.",
body="""
## Ce qui s'est passé

Le **28 janvier 2026**, le Commissaire à l'information et à la protection de la vie privée de l'Ontario a publié *AI Scribes: Key Considerations for the Health Sector*, et l'Office of the Information and Privacy Commissioner de la Colombie-Britannique a publié ses propres orientations, accompagnées d'une liste d'autoévaluation. Les organismes de réglementation de l'Alberta et de Terre-Neuve-et-Labrador se sont aussi prononcés sur la question.

## Le message commun

- **Le dépositaire demeure responsable.** Un fournisseur peut fournir le scribe, mais la clinique ou l'hôpital demeure responsable en vertu du droit de la protection des renseignements sur la santé.
- **Évaluer avant d'adopter.** Les évaluations des facteurs relatifs à la vie privée, les évaluations de la menace et des risques et la diligence raisonnable envers le fournisseur viennent en premier.
- **Être transparent avec les patients.** Les orientations de la Colombie-Britannique mettent en garde contre le recours au consentement implicite pour l'enregistrement.
- **Vérifier la note.** Les cliniciens doivent réviser les notes générées par l'IA pour en vérifier l'exactitude, les omissions et les biais avant qu'elles soient versées au dossier.
- **Limiter la conservation.** Les enregistrements et les transcriptions devraient être supprimés dès qu'ils ne sont plus nécessaires.

Un incident survenu en Ontario en 2024, au cours duquel le scribe IA d'un ancien médecin s'est joint à une réunion virtuelle de tournée hospitalière et l'a enregistrée, montre pourquoi il importe de contrôler qui peut inviter ces outils.

Lisez notre guide complet : [Les scribes IA dans les soins de santé au Canada](/healthcare/ai-scribes/).
"""),
"/watch/korea-ai-basic-act/": dict(title="La loi-cadre sud-coréenne sur l'IA entre en vigueur avec une période de grâce", short="Corée : loi-cadre sur l'IA",
summary="La loi complète de la Corée sur l'IA et son décret d'application sont entrés en vigueur le 22 janvier 2026, les amendes étant reportées d'au moins un an.",
body="""
## Ce qui s'est passé

La *loi-cadre sur le développement de l'intelligence artificielle et l'établissement de la confiance*, la **loi-cadre sur l'IA** de la Corée, et son décret d'application sont entrés en vigueur le **22 janvier 2026**. C'est la deuxième loi nationale complète sur l'IA après le règlement européen.

## Principales caractéristiques

- **Transparence.** Avis préalable aux utilisateurs indiquant qu'un produit utilise une IA générative ou à incidence élevée, et étiquetage des résultats générés.
- **IA à incidence élevée.** Des obligations de gestion des risques et de protection des utilisateurs pour l'IA utilisée dans des domaines sensibles.
- **Seuil de calcul.** Les systèmes entraînés avec une puissance de calcul cumulée d'au moins 10^26 opérations sont soumis à des obligations de sécurité supplémentaires.
- **Représentant national.** Les exploitants étrangers qui dépassent certains seuils de revenus ou d'utilisateurs doivent nommer un représentant local.
- **Période de grâce.** Le ministère de la Science et des TIC reportera les enquêtes et les amendes administratives d'au moins un an, sauf dans les cas graves comme les accidents mortels ou les violations des droits de la personne. Un service d'assistance aide les entreprises à se préparer.

## Que faire

Si vous servez des utilisateurs coréens, profitez de la période de grâce pour préparer dès maintenant les avis, les étiquettes et la documentation.
"""),
"/watch/vietnam-ai-law/": dict(title="La loi vietnamienne sur l'intelligence artificielle entre en vigueur", short="Vietnam : loi sur l'IA",
summary="La première loi complète sur l'IA en Asie du Sud-Est, adoptée en décembre 2025, est entrée en vigueur le 1er mars 2026.",
body="""
## Ce qui s'est passé

L'Assemblée nationale du Vietnam a adopté la **loi sur l'intelligence artificielle (n° 134/2025/QH15)** le 10 décembre 2025, par 429 voix sur 434 députés. Elle est entrée en vigueur le **1er mars 2026**, faisant du Vietnam le premier pays d'Asie du Sud-Est doté d'un cadre complet sur l'IA.

## Principales caractéristiques

- **35 articles**, fondés sur un principe de « gestion au service du développement » qui associe le contrôle des risques à la promotion de l'industrie.
- **Un classement fondé sur le risque**, avec des obligations proportionnées au risque, inspiré de notions du règlement européen sur l'IA.
- **Une large portée.** S'applique aux organisations nationales et étrangères qui font de la recherche sur des systèmes d'IA, en développent, en fournissent, en déploient ou en utilisent au Vietnam. Les usages liés à la défense, à la sécurité et au chiffrement sont exclus.
- **Remplace** les dispositions générales sur l'IA de la loi de 2025 sur l'industrie des technologies numériques.
- **Des périodes de grâce** pour les systèmes déjà en fonction avant la date d'entrée en vigueur.

Les décrets et les orientations d'application détermineront à quel point la loi sera exigeante en pratique.
"""),
"/watch/india-synthetic-content-rules/": dict(title="L'Inde soumet les contenus générés par l'IA à ses règles sur les technologies de l'information", short="Inde : contenus synthétiques",
summary="Des modifications publiées le 10 février 2026 obligent les plateformes à étiqueter les contenus synthétiques et à agir plus vite contre les hypertrucages illégaux.",
body="""
## Ce qui s'est passé

Le ministère indien de l'Électronique et des Technologies de l'information (MeitY) a publié les **Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Amendment Rules, 2026** le 10 février 2026. Elles sont entrées en vigueur le **20 février 2026**, après la consultation sur une ébauche en octobre 2025.

## Principales caractéristiques

- **Une définition juridique** de l'« information générée synthétiquement » : un contenu audio, visuel ou audiovisuel créé ou modifié par ordinateur de façon à paraître réel.
- **Étiquetage.** Un contenu confirmé comme synthétique doit porter une mention claire et bien visible, et les étiquettes ou identifiants ne doivent pas pouvoir être retirés.
- **Déclarations et métadonnées.** Les plateformes importantes doivent recueillir les déclarations des utilisateurs au téléversement et utiliser des mesures techniques, y compris des identifiants persistants ou des métadonnées, pour retracer les contenus synthétiques.
- **Retraits plus rapides.** Les délais de retrait des contenus illégaux ont été raccourcis.

L'Inde encadre ici l'IA par des règles applicables aux intermédiaires plutôt que par une loi autonome sur l'IA, une approche à surveiller pour d'autres grands marchés.
"""),
"/watch/china-ai-rules-2026/": dict(title="La Chine ajoute l'IA à sa loi sur la cybersécurité et encadre les compagnons d'IA", short="Chine : règles sur l'IA en 2026",
summary="Un article sur l'IA dans la loi modifiée sur la cybersécurité est entré en vigueur le 1er janvier 2026; des règles sur les compagnons d'IA à l'apparence humaine ont suivi en juillet.",
body="""
## Ce qui s'est passé

- **1er janvier 2026.** La **loi modifiée sur la cybersécurité** de la Chine est entrée en vigueur, sa première révision majeure depuis 2017. Un nouvel article engage l'État à soutenir la recherche et les infrastructures en IA tout en améliorant les normes éthiques et en renforçant la surveillance des risques et la supervision de la sécurité. La modification augmente aussi les sanctions et élargit la portée extraterritoriale.
- **15 juillet 2026.** Des mesures provisoires de l'Administration du cyberespace de Chine (CAC) sur les **services interactifs d'IA anthropomorphes (à l'apparence humaine)** sont entrées en vigueur; elles visent les agents conversationnels de type compagnon.
- **En cours.** Des mesures d'étiquetage des contenus générés par l'IA s'appliquent depuis le 1er septembre 2025, et une loi complète sur l'IA figure aux programmes législatifs de 2026.

## Comment la Chine encadre l'IA

Il n'existe toujours pas de loi unique sur l'IA. La Chine encadre l'IA par des mesures superposées propres à chaque technologie : règles sur la recommandation algorithmique (2022), règles sur la synthèse profonde (2023), mesures provisoires sur l'IA générative (2023), mesures d'étiquetage (2025), ainsi que des normes nationales, le tout reposant sur les lois sur la cybersécurité, la sécurité des données et la protection des renseignements personnels.
"""),
"/watch/uk-committee-ai-bill/": dict(title="Des députés britanniques réclament un projet de loi sur la sûreté et la sécurité de l'IA", short="Rapport d'un comité britannique",
summary="Un rapport de comité spécial publié en novembre 2026 recommande une loi et un organisme de réglementation de l'IA créé par la loi, distinct de l'AI Security Institute.",
body="""
## Ce qui s'est passé

En novembre 2026, un **comité spécial** de la Chambre des communes a publié un rapport recommandant un **projet de loi sur la sûreté et la sécurité de l'IA** et un **organisme de réglementation de l'IA créé par la loi**, distinct de l'AI Security Institute mais s'appuyant sur son expertise et doté d'un financement pluriannuel. En octobre 2026, un représentant du gouvernement avait indiqué qu'une loi propre à l'IA, et des pouvoirs légaux pour l'Institut, n'étaient pas encore décidés.

## Contexte

Depuis le livre blanc de 2023, le Royaume-Uni s'appuie sur des organismes de réglementation existants qui appliquent cinq principes non législatifs (sûreté, transparence, équité, responsabilité, contestabilité), coordonnés par le Digital Regulation Cooperation Forum. L'AI Safety Institute a été renommé **AI Security Institute** en février 2025. Un projet de loi d'initiative parlementaire visant à interdire la « superintelligence artificielle » a été déposé en septembre 2026, mais il n'a pas l'appui du gouvernement.

## À surveiller

Si le gouvernement répond par un projet de loi dans le prochain discours du Trône, et comment les organismes de réglementation sectoriels (la FCA sur les agents d'IA, l'ICO, la MHRA) continuent de combler le vide entre-temps.
"""),
"/watch/japan-ai-basic-plan/": dict(title="Le Japon adopte, puis révise, son premier plan de base sur l'IA", short="Japon : plan de base sur l'IA",
summary="En vertu de sa loi de 2025 sur la promotion de l'IA, le Japon a adopté un plan de base sur l'IA en décembre 2025, puis un deuxième plan en juillet 2026.",
body="""
## Ce qui s'est passé

La *loi japonaise sur la promotion de la recherche, du développement et de l'utilisation des technologies liées à l'IA* (loi n° 53 de 2025) a été adoptée en mai 2025. Elle privilégie la promotion plutôt que les sanctions, crée un quartier général stratégique de l'IA présidé par le premier ministre et exige un **plan de base sur l'IA**.

- **23 décembre 2025.** Le Cabinet a adopté le premier plan, « Japan Rebooted through Trustworthy AI », qui vise à faire du Japon le pays où il est le plus facile de développer et d'utiliser l'IA tout en gérant les risques. Il demandait plus de personnel au Japan AI Safety Institute.
- **14 juillet 2026.** Un deuxième plan a été adopté, avec un accent plus marqué sur la cyberdéfense contre le mauvais usage de l'IA avancée et sur « l'IA au service de la science ».

## Pourquoi c'est important

Le Japon illustre un modèle de « droit souple d'abord » : coordination nationale, lignes directrices pour les entreprises et pouvoir d'enquêter et de nommer publiquement des entreprises, plutôt que des amendes à l'européenne. Le plan doit être mis à jour à peu près chaque année.
"""),
}

# Encadré « en bref » de chaque note
FACTS = {
"/watch/eu-ai-omnibus-in-force/": ("Union européenne", "En vigueur (loi), 27 juill. 2026", "Fournisseurs et déployeurs d'IA sur le marché de l'Union européenne"),
"/watch/eu-transparency-code/": ("Union européenne", "Code volontaire définitif (orientation), 10 juin 2026", "Fournisseurs d'IA générative; déployeurs qui publient des contenus synthétiques"),
"/watch/fda-genai-discussion-paper/": ("États-Unis", "Document de réflexion (pas une ligne directrice); commentaires clos le 19 oct. 2026", "Fabricants de dispositifs médicaux fondés sur l'IA générative"),
"/watch/canada-ai-for-all/": ("Canada (fédéral)", "Stratégie nationale (politique), 4 juin 2026", "Toutes les organisations qui conçoivent ou utilisent l'IA au Canada"),
"/watch/colorado-replaces-ai-act/": ("Colorado, États-Unis", "Loi adoptée, en vigueur le 1er janv. 2027", "Développeurs et déployeurs d'ADMT pour des décisions lourdes de conséquences"),
"/watch/new-york-raise-act-final/": ("New York, États-Unis", "Loi adoptée, en vigueur le 1er janv. 2027", "Développeurs de modèles de pointe (>10^26 opérations)"),
"/watch/us-executive-order-14365/": ("États-Unis (fédéral)", "Décret en vigueur, 11 déc. 2025", "États dotés de lois sur l'IA; entreprises qui y sont assujetties"),
"/watch/health-canada-2026-guidance/": ("Canada (fédéral)", "Lignes directrices (administratives), mars à avr. 2026", "Fabricants d'instruments médicaux des classes II à IV"),
"/watch/ai-scribe-guidance-ontario-bc/": ("Ontario et Colombie-Britannique", "Orientations des organismes de réglementation, 28 janv. 2026", "Dépositaires de renseignements sur la santé et fournisseurs de scribes IA"),
"/watch/korea-ai-basic-act/": ("Corée du Sud", "En vigueur (loi), 22 janv. 2026; amendes reportées d'au moins un an", "Fournisseurs d'IA qui servent des utilisateurs coréens, y compris les entreprises étrangères"),
"/watch/vietnam-ai-law/": ("Vietnam", "En vigueur (loi), 1er mars 2026", "Développeurs, fournisseurs et déployeurs d'IA nationaux et étrangers"),
"/watch/india-synthetic-content-rules/": ("Inde", "En vigueur (règles), 20 févr. 2026", "Intermédiaires et plateformes en ligne qui hébergent des médias synthétiques"),
"/watch/china-ai-rules-2026/": ("Chine", "En vigueur (loi et mesures), 1er janv. et 15 juill. 2026", "Fournisseurs de services d'IA en Chine"),
"/watch/uk-committee-ai-bill/": ("Royaume-Uni", "Recommandation parlementaire (proposition), nov. 2026", "Développeurs d'IA de pointe; organismes de réglementation britanniques"),
"/watch/japan-ai-basic-plan/": ("Japon", "Plan gouvernemental (politique), déc. 2025 et juill. 2026", "Organisations qui développent ou utilisent l'IA au Japon"),
}
for _u, (_w, _s, _a) in FACTS.items():
    PAGES[_u].update(where=_w, status=_s, affects=_a)
