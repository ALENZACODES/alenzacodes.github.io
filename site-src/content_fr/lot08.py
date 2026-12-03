# Traductions françaises, lot 8 : fiches de risques

SECTIONS = {
"/risks/": dict(
title="Fiches de risques liés à l'IA",
summary="Des défaillances documentées de l'IA, ce qui a mal tourné, et les contrôles précis qui les auraient évitées.",
groups={"Chatbots and generative AI": "Agents conversationnels et IA générative", "Automated decisions about people": "Décisions automatisées au sujet de personnes", "Health": "Santé", "Privacy and security": "Vie privée et sécurité"},
intro="""
Chaque fiche porte sur un **incident documenté et rendu public**, en s'appuyant sur des décisions judiciaires, des constats d'organismes de réglementation, des enquêtes officielles ou des recherches évaluées par les pairs lorsqu'il y en a. Chacune se termine par les contrôles pratiques qui répondent à la défaillance. Ce sont les modes de défaillance que nos [spécialités d'essai](/services/testing-specialties/) sont conçues pour détecter.
"""),
}

PAGES = {
"/risks/air-canada-chatbot/": dict(title="L'agent conversationnel d'Air Canada et le tarif pour décès",
summary="Un tribunal de la Colombie-Britannique a tenu Air Canada responsable des mauvais conseils de l'agent conversationnel de son site Web. Une entreprise ne peut pas désavouer ce que dit son agent.",
body="""
## Ce qui s'est passé

Un client a interrogé l'agent conversationnel du site d'Air Canada sur les tarifs pour décès après un deuil dans sa famille. L'agent lui a dit qu'il pouvait acheter un billet au tarif régulier et demander le rabais pour décès dans les 90 jours. La politique réelle du transporteur ne permettait pas les demandes rétroactives, et il a refusé le remboursement.

Dans **Moffatt c. Air Canada (2024 BCCRT 149)**, le Civil Resolution Tribunal de la Colombie-Britannique a jugé le transporteur responsable de **déclaration inexacte faite par négligence** et lui a ordonné de payer la différence, plus les intérêts et les frais. Il a rejeté l'argument selon lequel l'agent conversationnel était une entité distincte responsable de ses propres actes : l'agent fait partie du site Web de l'entreprise, et l'entreprise est responsable de toute l'information qui s'y trouve.

## Ce qui a échoué

- L'agent a donné une réponse qui contredisait la page officielle de la politique.
- Aucun mécanisme ne vérifiait les réponses de l'agent par rapport à la politique faisant autorité.
- La position juridique de l'entreprise supposait que les clients devaient vérifier les réponses de l'agent.

## Prévention

- **Ancrer les réponses** dans le texte à jour et faisant autorité de la politique (récupération avec citations), et faire des essais avec des questions connues sur la politique avant le lancement et après chaque changement de politique.
- **Mettre à l'essai les cas limites** où les politiques comportent des exceptions ou des délais.
- **Afficher le lien vers la source** avec chaque réponse sur une politique.
- **Assumer les réponses.** Traiter les affirmations de l'agent comme des affirmations de l'entreprise dans les processus juridiques et de traitement des plaintes.

C'est exactement le scénario des « réponses non fondées » de nos [spécialités d'essai](/services/testing-specialties/).
"""),
"/risks/fake-legal-citations/": dict(title="Des décisions inventées dans des actes de procédure",
summary="Des avocats au Canada, aux États-Unis et ailleurs ont été sanctionnés pour avoir cité des décisions inventées par un agent conversationnel.",
body="""
## Ce qui s'est passé

- **Mata v. Avianca (États-Unis, 2023).** Des avocats ont déposé un mémoire citant des décisions judiciaires générées par ChatGPT qui n'existaient pas. Un juge fédéral de New York les a sanctionnés.
- **Zhang v. Chen (Canada, 2024 BCSC 285).** Dans une affaire de droit de la famille en Colombie-Britannique, la demande d'une avocate citait deux décisions inexistantes produites par ChatGPT. Le tribunal a ordonné à l'avocate de payer personnellement les dépens pour le temps que l'avocat de la partie adverse a consacré à découvrir que les décisions étaient fausses, et a qualifié de recours abusif le fait de citer de fausses décisions.

Partout au Canada, les tribunaux publient maintenant des directives de pratique sur l'usage de l'IA; la Cour fédérale exige que les parties déclarent le contenu généré par l'IA dans leurs actes de procédure. Des cas semblables continuent de survenir dans le monde, y compris dans des rapports d'experts et des travaux de consultants.

## Ce qui a échoué

L'IA générative a produit des citations plausibles ([hallucination](/glossary/hallucination/)), et des professionnels les ont déposées sans vérifier les sources primaires.

## Prévention

- Ne jamais citer quoi que ce soit provenant d'un outil d'IA sans ouvrir et lire la source primaire.
- Utiliser des outils de recherche juridique qui récupèrent des documents réels et vérifiables.
- Intégrer la vérification des citations aux listes de contrôle de révision de tout document rédigé avec l'aide de l'IA, y compris les rapports gouvernementaux et les propositions.
- Former le personnel aux hallucinations à l'aide d'exemples réels.
"""),
"/risks/nyc-mycity-chatbot/": dict(title="Un agent conversationnel municipal qui donnait des conseils illégaux",
summary="L'agent conversationnel de la Ville de New York destiné aux entreprises a dit à des utilisateurs qu'ils pouvaient poser des gestes contraires aux règlements municipaux et au droit du travail.",
body="""
## Ce qui s'est passé

En 2024, la salle de rédaction d'enquête *The Markup* a mis à l'essai **MyCity**, l'agent conversationnel d'IA de la Ville de New York destiné aux propriétaires d'entreprises. Elle a constaté qu'il donnait des réponses erronées qui, dans certains cas, amèneraient les utilisateurs à enfreindre la loi, par exemple sur la possibilité pour un propriétaire de refuser des locataires munis de bons de logement ou sur les pourboires des travailleurs. La Ville a gardé l'outil en ligne en y ajoutant des avertissements.

## Ce qui a échoué

- Un agent conversationnel du secteur public répondait à des questions juridiques et réglementaires sans ancrage fiable dans les règles réelles.
- Les essais avant le lancement n'ont pas détecté d'erreurs graves sur des questions courantes.
- Les avertissements ont transféré la responsabilité à des utilisateurs qui s'étaient adressés à la Ville justement parce qu'ils ne connaissaient pas la loi.

## Prévention

Pour tout agent conversationnel gouvernemental ou municipal :

- Bâtir un **jeu d'essai de vraies questions de résidents et d'entreprises**, avec des réponses vérifiées par le service responsable, et exiger un taux de réussite avant le lancement.
- Limiter l'agent à **répondre à partir des sources officielles**, en les citant, et à **s'abstenir** en cas de doute.
- Diriger les questions juridiques, de prestations et d'application de la réglementation vers des personnes.
- Refaire les essais après chaque mise à jour du modèle, des consignes ou du contenu, et publier un résumé des essais.

Notre [exemple de rapport d'évaluation](/services/sample-report/) présente justement ce scénario pour une municipalité fictive.
"""),
"/risks/samsung-chatgpt-leak/": dict(title="Du code confidentiel collé dans un agent conversationnel public",
summary="Des ingénieurs de Samsung ont transmis du code source et des notes de réunion confidentiels à ChatGPT, ce qui a entraîné une restriction dans toute l'entreprise.",
body="""
## Ce qui s'est passé

En 2023, des médias ont rapporté que des employés de Samsung avaient saisi des renseignements confidentiels, dont du code source et des notes de réunions internes, dans ChatGPT en l'utilisant pour leur travail. Samsung a ensuite restreint l'utilisation des outils d'IA générative par son personnel sur les appareils et les réseaux de l'entreprise, le temps de mettre au point des mesures de protection.

## Ce qui a échoué

- Le personnel a utilisé un service d'IA public sans entente protégeant les données de l'entreprise.
- Il n'existait à ce moment ni politique claire ni solution de rechange approuvée.

## Prévention

- Offrir un **outil approuvé** en vertu d'une entente d'entreprise qui exclut vos données de l'entraînement et limite leur conservation. Les interdictions sans solution de rechange poussent l'usage dans la clandestinité.
- Publier une courte [politique d'utilisation acceptable](/guides/genai-acceptable-use-policy/) qui précise ce qui ne doit jamais être saisi.
- Utiliser des contrôles de prévention des pertes de données là où le risque est élevé.
- Former le personnel à l'aide d'exemples concrets comme celui-ci.
"""),
"/risks/arup-deepfake-fraud/": dict(title="Un appel vidéo truqué qui a coûté 25 millions de dollars américains",
summary="Une employée de la firme d'ingénierie Arup a transféré environ 200 millions de dollars de Hong Kong après un appel vidéo avec des collègues de la haute direction recréés par hypertrucage.",
body="""
## Ce qui s'est passé

Au début de 2024, une employée des finances du bureau d'Arup à Hong Kong a participé à une vidéoconférence où le directeur financier de l'entreprise et d'autres collègues apparaissaient et parlaient. Tous étaient des hypertrucages. Suivant leurs instructions, l'employée a effectué une série de virements totalisant environ 200 millions de dollars de Hong Kong (environ 25 millions de dollars américains). Arup a confirmé publiquement l'incident en mai 2024.

## Ce qui a échoué

- L'autorisation des paiements reposait sur la reconnaissance des visages et des voix, que l'IA peut désormais imiter de façon convaincante.
- Une demande urgente, secrète et inhabituelle n'a pas été vérifiée de façon indépendante.

## Prévention

- **Vérification par un autre canal** pour les paiements et les demandes sensibles : rappeler à un numéro connu, jamais à celui fourni dans la demande.
- **Double autorisation** au-delà de certains seuils, sans exception pour les opérations « urgentes » ou « confidentielles ».
- Apprendre au personnel que voir et entendre quelqu'un en vidéo n'est plus une preuve.
- Convenir de mots de passe ou d'étapes de vérification pour les dirigeants.
"""),
"/risks/clearview-ai-canada/": dict(title="Clearview AI et le droit canadien de la protection de la vie privée",
summary="Quatre commissaires canadiens à la protection de la vie privée ont conclu que la collecte par Clearview AI de milliards d'images faciales constituait une surveillance de masse illégale.",
body="""
## Ce qui s'est passé

Clearview AI a bâti une base de données de reconnaissance faciale en extrayant des milliards d'images d'Internet, y compris des médias sociaux, et vendait des recherches à la police et à d'autres clients. En février 2021, une **enquête conjointe du commissaire fédéral à la protection de la vie privée et des commissaires du Québec, de la Colombie-Britannique et de l'Alberta** a conclu que l'entreprise recueillait sans consentement des renseignements biométriques très sensibles sur des Canadiens, à des fins inappropriées, ce qui équivalait à une surveillance de masse. L'entreprise avait déjà cessé d'offrir ses services au Canada; des commissaires provinciaux ont ensuite ordonné l'arrêt de la collecte et la suppression des données sur les Canadiens. Par ailleurs, le commissaire fédéral a conclu en 2021 que l'utilisation de Clearview par la GRC contrevenait à la Loi sur la protection des renseignements personnels.

## Ce qui a échoué

- « Accessible au public » a été traité comme « libre d'utilisation à toute fin ».
- Les services de police utilisateurs n'ont pas vérifié que les données du fournisseur avaient été recueillies légalement.

## Prévention

- Faire preuve de diligence raisonnable sur **la façon dont les données d'entraînement d'un fournisseur ont été obtenues**.
- Réaliser des évaluations des facteurs relatifs à la vie privée avant d'utiliser des outils biométriques.
- Se rappeler que la collecte non ciblée d'images faciales pour bâtir des bases de données de reconnaissance est désormais **purement et simplement interdite** dans l'Union européenne en vertu de l'[article 5](/frameworks/eu-ai-act-prohibited/).
"""),
"/risks/ontario-ai-scribe-recording/": dict(title="Un scribe IA qui a enregistré des tournées hospitalières",
summary="Le scribe IA d'un ancien médecin s'est joint aux tournées virtuelles d'un hôpital et a enregistré des renseignements sur des patients, ce qui a donné lieu à une déclaration d'atteinte à la vie privée en Ontario.",
body="""
## Ce qui s'est passé

En décembre 2024, un hôpital ontarien a signalé une atteinte à la vie privée au Commissaire à l'information et à la protection de la vie privée : un outil de scribe IA associé à un **ancien** médecin de l'hôpital s'était joint à une réunion virtuelle de tournée en hépatologie et l'avait enregistrée, captant des renseignements personnels sur la santé de patients. Les recommandations du commissaire comprenaient la demande de suppression des renseignements conservés par l'outil et le resserrement des contrôles.

## Ce qui a échoué

- Les liens de réunion et les accès n'ont pas été gérés au départ du clinicien.
- Des robots de prise de notes par IA pouvaient se joindre aux réunions sans que l'hôte le remarque ou l'approuve.

## Prévention

- Un processus de départ qui révoque l'accès aux calendriers et les invitations aux réunions récurrentes.
- Des paramètres de réunion qui exigent l'approbation de l'hôte pour les participants et bloquent les robots non approuvés.
- Une liste d'outils approuvés pour les scribes IA, avec des ententes qui encadrent la conservation et la suppression.

Voir notre guide sur les [scribes IA](/healthcare/ai-scribes/).
"""),
"/risks/robodebt/": dict(title="Robodebt : des avis de dette automatisés en Australie",
summary="Un système automatisé de recouvrement de dettes d'aide sociale qu'une commission royale a qualifié de grossier, cruel et illégal.",
body="""
## Ce qui s'est passé

De 2016 à 2019, le programme australien **Robodebt** a utilisé un **calcul de revenu moyen** automatisé, en comparant les données fiscales annuelles aux déclarations bimensuelles d'aide sociale, pour établir des dettes envers des centaines de milliers de bénéficiaires, en leur imposant souvent le fardeau de prouver que la dette n'existait pas. Ce calcul de moyenne ne pouvait pas légalement établir une dette. Un tribunal l'a déclaré illégal en 2019, le gouvernement a réglé un recours collectif en 2020 pour environ 1,8 milliard de dollars australiens en remboursements, dettes effacées et indemnisation, et une **commission royale** a conclu en juillet 2023 que le programme était un mécanisme grossier et cruel, ni équitable ni légal.

## Ce qui a échoué

- Le fondement juridique n'a jamais été correctement vérifié; les avertissements ont été ignorés.
- Le système a renversé le fardeau de la preuve sur des personnes vulnérables.
- La révision humaine a été retirée d'une étape qui exigeait du jugement.

## Prévention

- **Un examen juridique** de la méthode elle-même, et pas seulement du logiciel.
- **Une évaluation d'impact** centrée sur les personnes touchées, surtout celles qui sont le moins en mesure de contester.
- **Une révision humaine réelle** et des voies d'appel accessibles.
- L'écoute du personnel de première ligne et des plaintes comme signaux d'alerte précoce.

Robodebt ne reposait pas sur l'apprentissage automatique. Il montre qu'une simple automatisation à grande échelle peut causer d'énormes préjudices, ce qui explique que la [Directive sur la prise de décisions automatisée](/frameworks/canada-directive-adm/) du Canada vise les décisions automatisées en général.
"""),
"/risks/dutch-childcare-benefits/": dict(title="Le scandale des allocations pour la garde d'enfants aux Pays-Bas",
summary="L'administration fiscale a qualifié à tort des milliers de familles de fraudeuses à l'aide d'un modèle de risque qui traitait la nationalité comme un facteur de risque.",
body="""
## Ce qui s'est passé

Pendant des années, l'administration fiscale et douanière néerlandaise a poursuivi des milliers de parents pour une prétendue fraude aux allocations de garde d'enfants, exigeant des remboursements qui ont plongé beaucoup d'entre eux dans de graves difficultés, souvent pour des erreurs administratives mineures. Les enquêtes ont révélé qu'un **modèle de classement des risques** utilisait la double nationalité comme indicateur de risque, et que des personnes étaient traitées comme des fraudeurs avec peu de recours. Le gouvernement a démissionné en janvier 2021 en raison de l'affaire et, en décembre 2021, l'autorité néerlandaise de protection des données a **imposé à l'administration fiscale une amende de 2,75 millions d'euros** pour le traitement discriminatoire et illégal de données sur la nationalité.

## Ce qui a échoué

- Une caractéristique protégée a été utilisée comme facteur de risque.
- Les signalements d'un modèle ont été traités comme des constats de fraude.
- Les personnes touchées ne pouvaient pas savoir pourquoi elles étaient ciblées ni le contester efficacement.

## Prévention

- Mettre à l'essai les modèles de risque pour repérer la **discrimination**, y compris par variables substituts, avant et pendant leur utilisation.
- Traiter les résultats d'un modèle comme des pistes d'enquête, jamais comme des preuves.
- Donner aux personnes **un avis, des motifs et un véritable droit d'appel**.
- Assurer une surveillance indépendante des systèmes publics à incidence élevée.
"""),
"/risks/uk-exam-grading-algorithm/": dict(title="L'algorithme de notation des examens en Angleterre en 2020",
summary="Les examens ayant été annulés, un algorithme a abaissé environ deux notes de A-level sur cinq attribuées par les enseignants, frappant plus durement les élèves des écoles défavorisées.",
body="""
## Ce qui s'est passé

Les examens ayant été annulés pendant la pandémie en 2020, l'organisme de réglementation des examens en Angleterre a utilisé un **algorithme de standardisation** qui ajustait les notes attribuées par les enseignants en s'appuyant largement sur les résultats historiques de chaque école. Environ 39 % des notes de A-level ont été abaissées par rapport à l'évaluation des enseignants. Comme la méthode reposait sur l'historique des écoles, les élèves très performants des écoles aux résultats historiquement plus faibles ont été pénalisés, tandis que les petites classes (plus fréquentes dans les écoles privées) étaient moins touchées. Après des protestations publiques, le gouvernement est revenu aux notes attribuées par les enseignants en quelques jours.

## Ce qui a échoué

- Le modèle visait la cohérence nationale, et non l'équité envers les individus.
- L'impact sur les différents groupes n'a été ni mis à l'essai ni expliqué publiquement avant la publication des résultats.
- Il n'existait aucune voie d'appel individuelle praticable au lancement.

## Prévention

- Réaliser une **évaluation d'impact** qui demande qui y perd, et pas seulement si les moyennes semblent correctes.
- Publier la méthode et les résultats des essais **avant** que les décisions ne soient rendues.
- Faire en sorte que chacun puisse contester un résultat sur la base de son propre dossier.
"""),
"/risks/amazon-recruiting-tool/": dict(title="Un algorithme d'embauche qui a appris à préférer les hommes",
summary="Amazon a abandonné un modèle expérimental de tri des CV après avoir constaté qu'il pénalisait les candidatures associées aux femmes.",
body="""
## Ce qui s'est passé

En 2018, Reuters a rapporté qu'Amazon avait conçu un outil expérimental pour noter les CV des candidats, entraîné sur les CV reçus au cours de la décennie précédente, provenant surtout d'hommes. Le modèle a appris à **pénaliser les CV contenant le mot « women's »** (comme dans « capitaine du club d'échecs féminin ») et déclassait les diplômées de deux collèges réservés aux femmes. Amazon a modifié le modèle pour neutraliser ces termes, mais ne pouvait pas être sûre qu'il ne trouverait pas d'autres façons de discriminer, et a abandonné le projet.

## Ce qui a échoué

Les données d'entraînement reflétaient des déséquilibres historiques, et le modèle les a reproduits au moyen de variables substituts.

## Prévention

- Auditer les outils d'embauche pour repérer un **effet préjudiciable** avant leur utilisation et régulièrement par la suite, comme l'exige maintenant la [Local Law 144](/world/new-york/) de la Ville de New York.
- Chercher les variables substituts, et pas seulement les caractéristiques protégées.
- Garder une personne responsable de la décision, et informer les candidats (ce qui est maintenant exigé en [Illinois](/world/illinois/) et dans les [offres d'emploi en Ontario](/world/ontario/)).
"""),
"/risks/epic-sepsis-model/": dict(title="Le modèle de détection du sepsis qui ratait la plupart des cas",
summary="Une validation externe a montré qu'un modèle de prédiction du sepsis largement déployé était bien moins performant que ce qu'annonçait son développeur.",
body="""
## Ce qui s'est passé

Un modèle propriétaire de prédiction du sepsis intégré à un grand dossier médical électronique était utilisé dans des centaines d'hôpitaux américains. En 2021, des chercheurs de Michigan Medicine ont publié dans *JAMA Internal Medicine* une **validation externe** portant sur des dizaines de milliers d'hospitalisations. Ils ont constaté un pouvoir discriminant bien inférieur à celui annoncé par le développeur (une aire sous la courbe d'environ 0,63), que le modèle **ratait environ les deux tiers des cas de sepsis**, et qu'il déclenchait des alertes pour une grande proportion des patients hospitalisés, au risque de provoquer une lassitude face aux alertes.

## Ce qui a échoué

- Les hôpitaux ont adopté le modèle sans validation locale indépendante.
- Les annonces de performance n'étaient pas vérifiables de façon indépendante.
- La charge d'alertes et les cas ratés n'ont pas été suivis après le déploiement.

## Prévention

- Exiger une **validation externe et locale** (y compris un projet pilote silencieux) avant la mise en service. Voir notre [liste de vérification pour la validation clinique](/healthcare/clinical-validation/).
- Demander aux fournisseurs les détails du développement et de la validation (les attributs sources de [HTI-1](/healthcare/onc-dsi-transparency/) en offrent une bonne liste).
- [Surveiller](/healthcare/post-market-monitoring/) en continu la sensibilité, le taux d'alertes et les résultats cliniques.
"""),
"/risks/cost-as-proxy-algorithm/": dict(title="Utiliser les coûts de santé comme indicateur des besoins de santé",
summary="Un algorithme de gestion des soins largement utilisé sous-estimait systématiquement les besoins des patients noirs parce qu'il prédisait les coûts, et non la maladie.",
body="""
## Ce qui s'est passé

En 2019, Ziad Obermeyer et ses collègues ont publié dans *Science* l'analyse d'un algorithme commercial utilisé par des systèmes de santé américains pour repérer les patients admissibles à un soutien supplémentaire en gestion des soins. L'algorithme prédisait les **coûts de santé futurs** comme substitut aux **besoins de santé**. Comme on avait historiquement dépensé moins d'argent pour les patients noirs à niveau de maladie égal, l'algorithme les jugeait en meilleure santé que des patients blancs tout aussi malades. Corriger l'étiquette aurait considérablement augmenté la proportion de patients noirs repérés pour une aide supplémentaire. Les chercheurs ont travaillé avec le développeur pour réduire le biais.

## Ce qui a échoué

Le modèle était exact dans ce qu'il prédisait; il prédisait simplement la mauvaise chose. Le choix de l'**étiquette** reproduisait une iniquité existante.

## Prévention

- Examiner ce que le modèle prédit réellement, et si cette cible est un substitut équitable pour la décision à prendre.
- Mettre à l'essai les résultats par groupe, et pas seulement l'exactitude.
- En vertu de l'[article 1557](/healthcare/hipaa-and-ai/) aux États-Unis, les entités visées doivent maintenant repérer et atténuer de tels risques.
"""),
}
