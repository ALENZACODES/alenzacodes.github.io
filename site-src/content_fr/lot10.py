# Traductions françaises, lot 10 : santé (États-Unis, Europe et international, guides pratiques)

PAGES = {
"/healthcare/fda-cds-software/": dict(title="Les logiciels d'aide à la décision clinique et la FDA",
summary="Quand un logiciel d'aide aux décisions cliniques est, ou n'est pas, un dispositif médical réglementé aux États-Unis.",
body="""
La 21st Century Cures Act (2016) a exclu certains logiciels d'**aide à la décision clinique (CDS)** de la définition de dispositif médical. Selon la loi, un logiciel de CDS qui n'est pas un dispositif doit satisfaire aux **quatre** critères :

1. Il **n'acquiert, ne traite ni n'analyse** une image médicale, un signal provenant d'un dispositif de diagnostic in vitro, ou un tracé ou un signal provenant d'un système d'acquisition de signaux.
2. Il **affiche, analyse ou imprime de l'information médicale** sur un patient ou d'autres informations médicales (comme des lignes directrices ou des études).
3. Il **soutient un professionnel de la santé ou lui fournit des recommandations** en matière de prévention, de diagnostic ou de traitement.
4. Il permet au professionnel d'**examiner de façon indépendante le fondement** des recommandations, afin qu'il ne s'appuie pas principalement sur le logiciel.

Les lignes directrices de la FDA sur la CDS expliquent comment elle interprète ces critères, y compris pour les alertes urgentes et le biais d'automatisation. La FDA a révisé au fil du temps ses politiques sur la CDS et sur le bien-être général; vérifiez les versions actuelles.

## Pourquoi c'est important pour l'IA

De nombreux outils d'IA ne satisfont pas au critère 4 : si un clinicien ne peut pas voir pourquoi un modèle a signalé un patient, l'outil a plus de chances d'être un dispositif médical. L'explicabilité est donc une question réglementaire autant qu'éthique.
"""),
"/healthcare/hipaa-and-ai/": dict(title="La HIPAA et l'IA",
summary="Comment la HIPAA s'applique aux fournisseurs d'IA, aux données d'entraînement et aux outils génératifs, ainsi que la règle de l'article 1557 sur les algorithmes discriminatoires.",
body="""
## Les bases de la HIPAA pour l'IA

- Les **entités visées** (prestataires, régimes de santé, chambres de compensation) et leurs **associés d'affaires** doivent protéger les renseignements de santé protégés (PHI).
- Un fournisseur d'IA qui traite des PHI pour une entité visée est un associé d'affaires et doit signer une **entente d'associé d'affaires (BAA)** qui limite l'utilisation des données, y compris tout usage pour entraîner des modèles.
- **Minimum nécessaire :** n'utiliser que les PHI requis pour la finalité.
- La **dépersonnalisation** selon la méthode Safe Harbor (retrait de 18 identifiants) ou la méthode Expert Determination soustrait les données à la HIPAA, mais le risque de réidentification est réel pour des données cliniques riches.
- La **Security Rule** exige une analyse des risques et des mesures de protection, qui s'appliquent aux systèmes d'IA qui stockent ou traitent des PHI électroniques.
- Un membre du personnel qui colle des PHI dans un agent conversationnel public sans BAA commet probablement une **communication non permise**.

## L'article 1557 : les algorithmes discriminatoires

La règle de 2024 du HHS en vertu de l'article 1557 de l'Affordable Care Act exige des programmes de santé visés qu'ils fassent des efforts raisonnables pour **repérer** les outils d'aide à la décision en soins aux patients qui utilisent des caractéristiques protégées (race, couleur, origine nationale, sexe, âge, handicap) et pour **atténuer** le risque de discrimination. L'obligation de repérage et d'atténuation est entrée en vigueur en mai 2025.

## Les États

Les lois des États ajoutent des obligations, comme les règles californiennes de divulgation de l'IA générative dans les communications avec les patients et l'interdiction, en Illinois, de la thérapie offerte par l'IA sans professionnel agréé.
"""),
"/healthcare/onc-dsi-transparency/": dict(title="Les technologies de l'information de santé certifiées et la transparence de l'aide à la décision (HTI-1)",
summary="La règle de l'ONC qui oblige les fournisseurs de dossiers médicaux électroniques à divulguer aux cliniciens de l'information sur les algorithmes prédictifs.",
body="""
La **règle définitive HTI-1** de l'Office of the National Coordinator for Health IT (décembre 2023) a mis à jour les critères de certification des logiciels de dossiers médicaux électroniques. Son critère sur les **interventions d'aide à la décision (DSI)** exige des développeurs certifiés :

- qu'ils permettent aux utilisateurs de voir les **attributs sources** des DSI prédictives, comme l'usage prévu, les données de développement, la validation, l'évaluation de l'équité et la maintenance continue;
- qu'ils appliquent des pratiques de **gestion des risques** aux DSI prédictives qu'ils fournissent, et en publient des résumés.

L'objectif est qu'un clinicien qui utilise un score de sepsis ou de réadmission dans le dossier médical électronique puisse savoir sur quoi il a été entraîné et comment il se comporte. (L'[étude sur le modèle de sepsis d'Epic](/risks/epic-sepsis-model/) rappelle pourquoi.)

Le HHS a depuis proposé des allègements à la certification des technologies de l'information de santé; vérifiez donc le texte actuel de la règle avant de vous fier à des exigences précises. Quelle que soit la règle, demander ces attributs aux fournisseurs est une bonne pratique dans tout [approvisionnement](/healthcare/procurement-checklist/).
"""),
"/healthcare/eu-ai-act-and-mdr/": dict(title="Union européenne : le règlement sur l'IA et les règlements sur les dispositifs médicaux",
summary="Comment les dispositifs médicaux intégrant l'IA sont soumis à la fois au règlement relatif aux dispositifs médicaux ou aux dispositifs de diagnostic in vitro et aux règles du règlement sur l'IA pour le haut risque, à partir d'août 2028.",
body="""
Un système d'IA qui est un dispositif médical (ou un composant de sécurité d'un tel dispositif) au sens du **règlement relatif aux dispositifs médicaux (RDM)** ou du **règlement relatif aux dispositifs médicaux de diagnostic in vitro (RDIV)**, et qui exige une évaluation de la conformité par un organisme notifié, est un **système d'IA à haut risque** au sens de l'annexe I du règlement sur l'IA. Après l'[omnibus sur l'IA](/watch/eu-ai-omnibus-in-force/) de 2026, ces obligations du règlement sur l'IA s'appliquent à compter du **2 août 2028**.

## Comment les deux régimes s'articulent

- **Une seule évaluation de la conformité.** Les exigences du règlement sur l'IA sont évaluées dans le cadre de la procédure du RDM ou du RDIV par l'organisme notifié, s'il est désigné pour les deux.
- **Une seule documentation technique**, élargie pour couvrir les éléments du règlement sur l'IA comme la gouvernance des données, la journalisation et le contrôle humain.
- **Le système de management de la qualité** selon ISO 13485 peut être élargi pour couvrir les exigences du règlement sur l'IA.
- **La surveillance après commercialisation** prévue par le RDM couvre la surveillance de la performance de l'IA et les incidents graves.

Le Groupe de coordination en matière de dispositifs médicaux et le Comité européen de l'IA ont publié en 2025 une foire aux questions conjointe sur leur articulation, et l'omnibus a ajouté un mécanisme pour limiter le dédoublement des exigences relatives à l'IA lorsque le droit sectoriel les couvre déjà.

## Toute IA en santé n'est pas un dispositif médical

Les outils administratifs, de prise de rendez-vous et de nombreux outils de documentation ne sont pas des dispositifs médicaux, mais peuvent tout de même être à haut risque au sens de l'annexe III s'ils sont utilisés, par exemple, pour le triage d'urgence ou l'accès à des prestations publiques de santé.
"""),
"/healthcare/uk-mhra-ai/": dict(title="Royaume-Uni : la MHRA et l'IA en tant que dispositif médical",
summary="Le programme britannique sur les logiciels et l'IA en tant que dispositifs médicaux, le bac à sable AI Airlock, et le lien entre les règles britanniques et européennes.",
body="""
La **Medicines and Healthcare products Regulatory Agency (MHRA)** réglemente les logiciels et l'IA en tant que dispositifs médicaux en Grande-Bretagne. Son **Software and AI as a Medical Device Change Programme** met à jour les orientations sur la classification, la cybersécurité, les facteurs humains et le cycle de vie de l'IA.

- **AI Airlock**, lancé en 2024, est un bac à sable réglementaire où des dispositifs d'IA sélectionnés travaillent avec la MHRA et ses partenaires sur des défis réglementaires (comme l'explicabilité et les changements après la mise en marché) en situation réelle.
- La MHRA a corédigé avec Santé Canada et la FDA les principes sur les [BPAA](/healthcare/gmlp-principles/), les [PCCP](/healthcare/health-canada-pccp/) et la [transparence](/healthcare/transparency-principles/).
- La Grande-Bretagne n'est pas visée par le règlement européen sur l'IA. (Le gouvernement britannique a publié des orientations sur l'application limitée du règlement en Irlande du Nord en vertu du cadre de Windsor.)
- Les organisations du NHS ajoutent leurs propres exigences, comme les normes de sécurité clinique DCB0129 et DCB0160 et les Digital Technology Assessment Criteria (DTAC).
"""),
"/healthcare/who-guidance/": dict(title="Les orientations de l'OMS sur l'IA en santé",
summary="Les six principes éthiques de l'Organisation mondiale de la santé et ses orientations de 2024 sur les grands modèles multimodaux.",
body="""
## Éthique et gouvernance de l'IA en santé (2021)

Le premier rapport mondial de l'OMS a énoncé six principes :

1. **Protéger l'autonomie humaine**
2. **Promouvoir le bien-être, la sécurité des personnes et l'intérêt public**
3. **Garantir la transparence, l'explicabilité et l'intelligibilité**
4. **Favoriser la responsabilité et l'obligation de rendre des comptes**
5. **Garantir l'inclusion et l'équité**
6. **Promouvoir une IA réactive et durable**

## Les grands modèles multimodaux (2024)

En janvier 2024, l'OMS a publié des orientations sur l'éthique et la gouvernance des **grands modèles multimodaux** (une IA générative qui accepte du texte, des images et d'autres entrées) en santé. Elles formulent plus de 40 recommandations à l'intention des gouvernements, des développeurs et des prestataires, dont des audits avant la mise en service, des évaluations d'impact, des règles de responsabilité et la participation des patients et des cliniciens à la conception.

## Considérations réglementaires (2023)

L'OMS a aussi publié des considérations réglementaires sur l'IA en santé, qui portent sur la documentation, la gestion des risques, la qualité des données, la protection de la vie privée et la collaboration entre les organismes de réglementation, les patients et l'industrie.
"""),
"/healthcare/imdrf-samd/": dict(title="IMDRF : les catégories de risque des logiciels en tant que dispositifs médicaux (SaMD)",
summary="Le cadre international qu'utilisent les organismes de réglementation pour juger du niveau de risque d'un logiciel médical.",
body="""
L'**International Medical Device Regulators Forum (IMDRF)**, dont font partie Santé Canada, la FDA, la Commission européenne et d'autres, a publié un cadre largement utilisé pour les **logiciels en tant que dispositifs médicaux (SaMD)**.

Le risque dépend de deux facteurs :

| Gravité de la situation de santé ↓ / Importance de l'information → | Traiter ou diagnostiquer | Orienter la prise en charge clinique | Éclairer la prise en charge clinique |
|---|---|---|---|
| **Critique** | IV | III | II |
| **Grave** | III | II | I |
| **Non grave** | II | I | I |

La catégorie IV correspond au risque le plus élevé. Ces catégories ne sont pas les mêmes que les classes nationales de dispositifs, mais les organismes de réglementation suivent une logique semblable. Le groupe de travail de l'IMDRF sur l'IA et l'apprentissage automatique a aussi publié des termes et définitions clés pour les dispositifs médicaux à apprentissage automatique et, en 2025, des principes de bonnes pratiques d'apprentissage automatique.
"""),
"/healthcare/clinical-validation/": dict(title="Liste de vérification pour la validation clinique de l'IA en santé",
summary="Les questions auxquelles répondre avant de confier des patients à un outil d'IA clinique, fondées sur les BPAA.",
body="""
Utilisez cette liste, que l'outil soit ou non un dispositif réglementé.

## Usage prévu

- L'usage prévu est-il consigné avec précision : population, milieu, utilisateur, décision appuyée?
- Est-il clair à quoi l'outil ne doit **pas** servir?

## Données

- Les données d'entraînement et d'essai représentent-elles **vos** patients (âge, sexe, genre, origine ethnique, langue, comorbidités, appareils et sites)?
- Le jeu d'essai est-il indépendant des données d'entraînement, idéalement issu d'autres sites et d'autres périodes?
- Comment les étiquettes ont-elles été créées, par qui, et quelle est leur fiabilité?

## Performance

- Les mesures sont-elles significatives sur le plan clinique (sensibilité, spécificité, valeur prédictive positive à votre prévalence, calibration), et pas seulement l'aire sous la courbe?
- La performance est-elle présentée **par sous-groupe**, avec des intervalles de confiance?
- L'outil a-t-il été validé **à l'externe**, sur des données que le développeur n'a pas touchées?
- L'**équipe humain-IA** a-t-elle été mise à l'essai, y compris le biais d'automatisation et la lassitude face aux alertes?

## Flux de travail et sécurité

- Un **projet pilote silencieux** (exécuté en arrière-plan sans toucher aux soins) a-t-il comparé localement les prédictions aux résultats?
- Qui agit selon le résultat, à quelle vitesse, et qu'arrive-t-il lorsque l'outil n'est pas disponible?
- Existe-t-il une voie claire pour signaler les problèmes?

## Après la mise en service

- Existe-t-il un [plan de surveillance](/healthcare/post-market-monitoring/) avec des seuils qui déclenchent un examen?

Le cas du [modèle de sepsis d'Epic](/risks/epic-sepsis-model/) montre ce qui se produit lorsqu'on saute la validation locale.
"""),
"/healthcare/bias-and-health-equity/": dict(title="Biais et équité en santé dans l'IA clinique",
summary="Où le biais s'introduit dans l'IA en santé, comment le mesurer et ce qu'attendent maintenant les organismes de réglementation.",
body="""
## D'où vient le biais

- **Qui figure dans les données.** La sous-représentation de groupes, de sites ou d'appareils.
- **Ce qui est mesuré.** Des substituts qui reproduisent l'iniquité : l'étude marquante publiée en 2019 dans *Science* par Obermeyer et ses collègues a montré qu'un algorithme largement utilisé se servait des **coûts de santé** comme substitut aux besoins de santé, ce qui sous-estimait les besoins des patients noirs parce qu'on avait moins dépensé pour leurs soins.
- **Comment les étiquettes sont créées.** Des diagnostics qui sont eux-mêmes consignés de façon inégale.
- **Comment les outils sont utilisés.** Un accès inégal à l'outil, ou des réactions différentes à ses résultats.

## Le mesurer

Présentez la performance et la calibration par sous-groupe; comparez les types d'erreurs (les faux négatifs peuvent compter davantage que les faux positifs); vérifiez les écarts de performance entre groupes qui se recoupent; et examinez les **résultats cliniques**, et pas seulement les mesures du modèle, après le déploiement.

## Ce qu'attendent les organismes de réglementation

- Santé Canada demande une analyse qui tient compte du **sexe, du genre et d'autres facteurs identitaires (ACS Plus)** dans les preuves cliniques.
- Aux États-Unis, la règle de l'**article 1557** exige des entités visées qu'elles repèrent et atténuent le risque de discrimination dans les outils d'aide à la décision en soins aux patients. Voir [La HIPAA et l'IA](/healthcare/hipaa-and-ai/).
- Le règlement européen sur l'IA exige que les données des systèmes à haut risque soient examinées pour déceler les biais possibles.

L'équité est une exigence de conception, et non une réflexion après coup lors de l'audit.
"""),
"/healthcare/procurement-checklist/": dict(title="Liste de vérification pour l'achat d'IA en milieu hospitalier",
summary="Quoi demander à un fournisseur, et quoi inscrire au contrat, avant d'acheter un outil d'IA à usage clinique ou administratif.",
body="""
## Demandez au fournisseur

1. Quel est exactement l'**usage prévu**, et le produit est-il un instrument médical homologué ou autorisé (quelle classe, quels territoires)?
2. Sur quelles **données** a-t-il été entraîné et validé? Fournissez la performance par sous-groupe et dans des sites externes.
3. A-t-il été validé dans un milieu comme le nôtre? Soutiendrez-vous un **projet pilote silencieux local**?
4. Où nos données sont-elles **traitées et stockées**? Une partie sert-elle à entraîner vos modèles ou est-elle communiquée à des sous-traitants?
5. Quelles certifications et quels essais de **sécurité** avez-vous (par exemple SOC 2, ISO/IEC 27001, tests d'intrusion)? Suivez-vous le [Top 10 de l'OWASP pour les grands modèles de langage](/frameworks/owasp-llm-top-10/) pour les fonctions génératives?
6. Comment les **mises à jour du modèle** sont-elles contrôlées et communiquées? Existe-t-il un PCCP?
7. Quelle **surveillance** et quels journaux de vérification obtiendrons-nous?
8. Comment récupérons-nous nos données, et comment sont-elles supprimées, à la **fin du contrat**?
9. Quels **incidents** sont survenus avec ce produit, et comment ont-ils été traités?

## Inscrivez au contrat

- Les seules finalités permises; **aucune utilisation secondaire** ni entraînement sur nos données sans accord explicite.
- La résidence des données, la sécurité et les délais d'avis d'atteinte conformes au droit de la protection des renseignements sur la santé.
- Le droit de recevoir des rapports de performance et de procéder à des **audits**.
- Un préavis des changements importants apportés au modèle, et le droit d'en suspendre l'utilisation.
- Des indemnités qui sont légales dans votre territoire (le Colorado en annule maintenant certaines, par exemple).
- Des clauses de sortie et de suppression.

Utilisez notre [questionnaire pour les fournisseurs d'IA](/guides/vendor-ai-questionnaire/) pour une version prête à l'emploi.
"""),
"/healthcare/post-market-monitoring/": dict(title="Surveiller l'IA clinique après sa mise en service",
summary="Comment détecter la dérive, la dégradation de la performance et les préjudices une fois qu'un outil d'IA est utilisé couramment.",
body="""
Les modèles se dégradent. La composition de la patientèle change, les pratiques de codification changent, de nouveaux appareils arrivent et les cliniciens adaptent leur comportement à l'outil. La surveillance permet de le détecter avant que des patients en subissent les conséquences.

## Quoi surveiller

- **Les entrées :** la dérive des données dans les variables clés, les taux de données manquantes, les nouveaux sites ou appareils d'imagerie.
- **Les sorties :** la distribution des scores, le taux d'alertes, le taux de dérogation.
- **La performance :** l'exactitude et la calibration par rapport aux résultats, globalement et par sous-groupe, à mesure que les étiquettes deviennent disponibles.
- **L'utilisation :** qui utilise l'outil, à quelle fréquence, et comment les cliniciens réagissent.
- **Les signaux de sécurité :** déclarations d'incidents, plaintes, incidents évités de justesse.

## Comment

- Fixez des **seuils** qui déclenchent un examen, et nommez la personne qui l'effectue.
- Prévoyez des **revalidations** périodiques, et revalidez après toute mise à jour du fournisseur.
- Transmettez les constats au fournisseur, et à l'organisme de réglementation lorsque la déclaration est obligatoire (au Canada, les problèmes liés aux instruments médicaux sont déclarés à Santé Canada).
- Tenez un **registre des changements** qui relie les versions du modèle à leur performance.

Notre service de [surveillance continue](/services/ongoing-oversight/) est conçu autour de ce cycle.
"""),
"/healthcare/clinical-ai-incident-response/": dict(title="Réagir à un incident lié à l'IA clinique",
summary="Un plan d'intervention étape par étape lorsqu'un outil d'IA contribue, ou pourrait avoir contribué, à un préjudice pour un patient.",
body="""
1. **Assurer la sécurité des patients.** Évaluez toute personne touchée et offrez-lui des soins. Envisagez de suspendre ou de restreindre l'outil.
2. **Préserver les preuves.** Entrées, sorties, version du modèle, journaux, configuration et actions des utilisateurs au moment des faits.
3. **Aviser à l'interne** par la voie habituelle de déclaration en sécurité des patients; mobilisez la direction clinique, la protection de la vie privée, la gestion des risques et les TI.
4. **Divulguer au patient** conformément à votre politique de divulgation des préjudices.
5. **Aviser à l'externe** selon les exigences : le fournisseur; l'organisme de réglementation des instruments médicaux pour les incidents à déclarer; le commissaire à la protection de la vie privée et les personnes touchées en cas d'atteinte à la vie privée.
6. **Enquêter.** Utilisez votre analyse habituelle des causes profondes ou des systèmes, et posez des questions propres à l'IA : l'outil était-il utilisé conformément à l'usage prévu? Y a-t-il eu une dérive des données? Une mise à jour du modèle a-t-elle eu lieu? L'interface encourageait-elle une confiance excessive?
7. **Corriger et vérifier.** Réentraînez, reconfigurez, formez de nouveau le personnel ou retirez l'outil, et confirmez que la correction fonctionne.
8. **Tirer des leçons et les partager.** Mettez à jour les évaluations des risques et partagez les leçons apprises, dépersonnalisées, avec vos pairs lorsque c'est approprié.

Voir notre [guide général de réponse aux incidents d'IA](/guides/ai-incident-response/).
"""),
"/healthcare/consent-and-transparency/": dict(title="Informer les patients de l'utilisation de l'IA",
summary="Quand les patients devraient être informés que l'IA intervient dans leurs soins, et comment bien le faire.",
body="""
## Quand informer

- **Toujours** lorsque l'IA enregistre ou écoute une rencontre (par exemple les [scribes IA](/healthcare/ai-scribes/)).
- **Toujours** lorsque les patients interagissent directement avec un système d'IA, comme un agent conversationnel ou un vérificateur de symptômes.
- Lorsque l'IA **influence de façon importante** une décision concernant leurs soins, leur couverture ou leur accès.
- Lorsque la loi l'exige, comme les règles du Québec sur les [décisions entièrement automatisées](/world/quebec/) ou les [obligations de transparence](/frameworks/eu-ai-act-transparency/) du règlement européen sur l'IA.

## Comment informer

- En langage clair, au point de service, et pas seulement dans une politique de confidentialité.
- Dire ce que fait l'outil, qu'un clinicien demeure responsable et comment les données sont traitées.
- Offrir un véritable choix lorsque c'est possible, sans pénaliser les personnes qui refusent.
- Rendre l'information accessible : langues, niveaux de lecture et formats adaptés aux personnes en situation de handicap.

## Consentement

Les exigences de consentement dépendent de la loi et de l'usage. L'enregistrement d'une rencontre exige généralement l'accord du patient; certains organismes de réglementation s'attendent à un consentement exprès. L'entraînement de modèles sur des données de patients constitue habituellement une finalité distincte qui exige son propre fondement légal.
"""),
"/healthcare/mental-health-ai/": dict(title="L'IA dans les soins de santé mentale",
summary="Agents conversationnels, applications de thérapie et prédiction du risque : les protections supplémentaires dont l'IA en santé mentale a besoin.",
body="""
La santé mentale est l'un des contextes les plus sensibles pour l'IA. Les personnes peuvent être vulnérables, les conversations sont profondément personnelles et les erreurs peuvent être dangereuses.

## Des règles qui émergent

- L'**Illinois** interdit à l'IA d'offrir une thérapie ou de prendre des décisions thérapeutiques sans la participation d'un professionnel agréé.
- La **Californie** exige que les agents conversationnels de compagnie indiquent aux utilisateurs qu'ils parlent à une IA et qu'ils disposent de protocoles pour répondre au risque d'automutilation.
- Les lois sur la protection des renseignements sur la santé traitent l'information sur la santé mentale comme très sensible.

## Les protections que nous recommandons

- Indiquer clairement à l'utilisateur qu'il parle à une IA, et le rappeler au cours des longues conversations.
- **Protocoles de crise :** détecter le langage révélateur d'un risque, fournir immédiatement des ressources d'aide en situation de crise et transférer à une personne lorsque le modèle de service le permet.
- Ne pas présenter un agent conversationnel généraliste comme un thérapeute ni laisser entendre qu'il a des titres cliniques.
- Mettre à l'essai les réponses préjudiciables, y compris la complaisance (approuver des croyances nuisibles) et les réponses aux utilisateurs en détresse, avant le lancement et après chaque mise à jour.
- Gouvernance clinique : un clinicien qualifié responsable du contenu et des transferts.
- Une solide protection de la vie privée : conservation minimale, aucun usage des conversations à des fins publicitaires, aucun entraînement sans consentement.

Au Canada, le Royal, l'hôpital de santé mentale d'Ottawa, figure parmi les organisations qui élaborent des cadres de gouvernance de l'IA pour les soins et la recherche en santé mentale.
"""),
"/healthcare/generative-ai-in-clinics/": dict(title="L'IA générative en clinique : une politique pratique",
summary="Une politique courte et applicable pour les cliniciens et le personnel qui utilisent des agents conversationnels et des assistants de rédaction.",
body="""
## Permis avec précaution

- Rédiger des documents d'éducation des patients, des lettres et des résumés **qu'un clinicien révise et corrige**.
- Résumer la littérature publiée, en vérifiant les sources.
- Rédiger des documents administratifs qui ne contiennent aucun renseignement personnel sur la santé.

## Interdit

- Saisir des **renseignements personnels sur la santé** dans un outil qui n'est pas approuvé par l'organisation en vertu d'une entente qui protège les données.
- S'appuyer sur un résultat de l'IA pour un diagnostic ou un traitement sans jugement clinique indépendant.
- Présenter un contenu rédigé par l'IA comme l'évaluation personnelle d'un clinicien.

## Toujours

- **Vérifier** les faits, les doses, les références et les citations. Les modèles génératifs inventent des détails plausibles (voir [hallucination](/glossary/hallucination/)).
- **Divulguer** l'intervention de l'IA lorsque les patients s'attendraient raisonnablement à le savoir.
- **Signaler** les erreurs et les incidents évités de justesse.

Adaptez à votre milieu notre [politique générale d'utilisation acceptable de l'IA générative](/guides/genai-acceptable-use-policy/).
"""),
}
