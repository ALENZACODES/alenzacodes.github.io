# Traductions françaises, lot 7 : guides de gouvernance

SECTIONS = {
"/guides/": dict(
title="Guides de gouvernance",
summary="Des guides pratiques pour mettre en place la gouvernance de l'IA : inventaires, niveaux de risque, documentation, examen des fournisseurs, incidents et surveillance par le conseil d'administration.",
intro="""
Ces guides sont écrits pour la personne à qui l'on vient d'annoncer : « Tu es maintenant responsable de la gouvernance de l'IA. » Chacun est pratique, convient à une petite équipe et s'arrime au [NIST AI RMF](/frameworks/nist-ai-rmf/), à [ISO/IEC 42001](/frameworks/iso-iec-42001/) et au [règlement européen sur l'IA](/frameworks/eu-ai-act-overview/). Reprenez-les librement : ils sont publiés sous licence CC BY 4.0, comme notre [méthode](/method/).
"""),
}

PAGES = {
"/guides/ai-governance-in-90-days/": dict(title="La gouvernance de l'IA en 90 jours",
summary="Un plan réaliste pour qu'une petite ou moyenne organisation passe de rien à un programme de gouvernance de l'IA fonctionnel en trois mois.",
body="""
## Jours 1 à 30 : voir ce que vous avez

1. **Nommez une personne responsable** qui a l'autorité et le temps nécessaires. Une gouvernance sans responsable n'est qu'un document.
2. **Bâtissez l'inventaire de l'IA.** Dressez la liste de tous les systèmes d'IA en usage ou en développement, y compris les fonctions intégrées aux logiciels que vous achetez déjà. Voir [Bâtir un inventaire de l'IA](/guides/build-an-ai-inventory/).
3. **Adoptez une règle provisoire d'utilisation acceptable** de l'IA générative. Une page suffit pour commencer. Voir notre [gabarit](/guides/genai-acceptable-use-policy/).
4. **Repérez les risques urgents :** tout ce qui touche l'embauche, le crédit, la santé, les enfants, la biométrie ou les décisions au sujet du public.

## Jours 31 à 60 : décider du degré de contrôle de chaque système

5. **Classez chaque système** selon son risque. Voir [Classement des risques](/guides/risk-tiering/).
6. **Évaluez d'abord les systèmes du niveau le plus élevé**, avec une [évaluation d'impact](/guides/impact-assessment-walkthrough/) et des essais.
7. **Examinez les fournisseurs** de ces systèmes à l'aide d'un [questionnaire](/guides/vendor-ai-questionnaire/).
8. **Cartographiez les obligations légales** des territoires où vous exercez vos activités, à l'aide de nos pages [Monde](/world/).

## Jours 61 à 90 : en faire une routine

9. **Rédigez la politique** : rôles, processus d'accueil des nouvelles IA, seuils d'approbation, exigences de documentation et de surveillance.
10. **Mettez en place la réponse aux incidents.** Voir [Réponse aux incidents d'IA](/guides/ai-incident-response/).
11. **Formez les gens** en proportion de leur rôle. Voir [Littératie en IA](/guides/ai-literacy-program/).
12. **Faites rapport à la direction** au moyen d'un court tableau de bord : systèmes par niveau, risques ouverts, incidents, mesures. Voir [Questions pour le conseil](/guides/board-oversight-questions/).

Puis recommencez : révisez l'inventaire chaque trimestre et réévaluez les systèmes lorsqu'ils changent.
"""),
"/guides/build-an-ai-inventory/": dict(title="Bâtir un inventaire de l'IA",
summary="Comment repérer chaque système d'IA de votre organisation, y compris ceux qui se cachent dans les logiciels que vous achetez déjà, et quoi consigner.",
body="""
On ne peut pas gouverner ce qu'on ne voit pas. L'inventaire est le fondement de tous les cadres, et la première chose que demande un auditeur.

## Où chercher

- **Approvisionnement et contrats :** cherchez « IA », « apprentissage automatique », « prédictif », « automatisé », « copilote », « assistant ».
- **Logiciels que vous possédez déjà :** les outils de RH, de GRC, de soutien, de sécurité, les suites bureautiques et les dossiers médicaux électroniques intègrent de plus en plus de fonctions d'IA, souvent activées par défaut.
- **Journaux de TI et de réseau :** le trafic vers des services d'IA et les extensions de navigateur.
- **Demandez aux gens.** Un court sondage : « Quels outils d'IA utilisez-vous au travail? » Faites en sorte qu'on puisse y répondre honnêtement sans crainte.
- **Équipes de science des données et de TI :** les modèles en développement et en production.

## Quoi consigner pour chaque système

| Champ | Pourquoi |
|---|---|
| Nom, responsable, unité d'affaires | Reddition de comptes |
| Fournisseur ou interne; modèle(s) utilisé(s) | Chaîne d'approvisionnement |
| Finalité et décisions qu'il éclaire | Portée et risque |
| Personnes touchées (personnel, clients, patients, public) | Impact |
| Données personnelles ou sensibles utilisées | Obligations en matière de vie privée |
| Territoires | Obligations légales |
| Degré d'autonomie et de surveillance humaine | Risque |
| Niveau de risque | Degré de contrôle |
| Dernière évaluation; prochaine révision | Cycle de vie |

Conservez-le à un seul endroit, attribuez à chaque système un identifiant stable et mettez-le à jour au moyen de votre processus d'accueil.
"""),
"/guides/risk-tiering/": dict(title="Classement des risques des systèmes d'IA",
summary="Un modèle simple à trois niveaux pour décider du degré d'examen que mérite chaque système d'IA.",
body="""
Tous les systèmes d'IA n'exigent pas le même contrôle. Un correcteur orthographique et un outil de présélection à l'embauche ne devraient pas suivre le même processus.

## Les questions qui déterminent le niveau

1. Le système **prend-il des décisions au sujet de personnes ou influence-t-il ces décisions de façon importante** (emploi, crédit, logement, assurance, santé, éducation, prestations, maintien de l'ordre)?
2. Des erreurs pourraient-elles causer un **préjudice physique, financier, psychologique ou juridique**, ou porter atteinte à des droits?
3. Utilise-t-il des **données sensibles** (santé, biométrie, données sur des enfants)?
4. Quel est son degré d'**autonomie**, et dans quelle mesure une personne peut-elle facilement repérer et corriger ses erreurs?
5. Est-il **désigné par la loi** comme étant à haut risque là où vous exercez vos activités (par exemple l'[annexe III de l'Union européenne](/frameworks/eu-ai-act-high-risk/), un [instrument médical](/healthcare/health-canada-mlmd/) réglementé ou les niveaux III ou IV de l'[EIA](/frameworks/canada-directive-adm/) du Canada)?
6. À combien de personnes s'adresse-t-il?

## Trois niveaux

| Niveau | Exemples types | Contrôles minimaux |
|---|---|---|
| **Élevé** | Présélection à l'embauche, décisions de crédit, aide à la décision clinique, agents conversationnels publics sur les prestations | Évaluation d'impact, essais indépendants, surveillance humaine documentée, plan de surveillance, approbation par la direction, réévaluation périodique |
| **Moyen** | Agents conversationnels de service à la clientèle, analyses internes qui éclairent des décisions, génération de contenu destiné à la publication | Finalité documentée, essais sur les risques clés, information des utilisateurs, examen par le responsable, voie de signalement des incidents |
| **Faible** | Correction orthographique, transcription de notes personnelles, complétion de code avec révision | Fiche d'inventaire, règles d'utilisation acceptable |

Tout ce qui est interdit par la loi (comme les pratiques visées par l'[article 5](/frameworks/eu-ai-act-prohibited/) en Europe) n'est pas un niveau : c'est un arrêt.
"""),
"/guides/impact-assessment-walkthrough/": dict(title="L'évaluation d'impact, étape par étape",
summary="Comment évaluer les effets d'un système d'IA sur les personnes d'une façon qui satisfait aussi à l'analyse d'impact sur les droits fondamentaux de l'Union européenne, à l'EIA du Canada et à ISO/IEC 42005.",
body="""
Une évaluation d'impact pose la question : **qui ce système pourrait-il toucher, de quelle façon, et que faisons-nous à ce sujet?**

## 1. Décrire le système et son contexte

Finalité, décisions appuyées, utilisateurs, personnes touchées, données, degré d'automatisation, lieu et durée d'utilisation.

## 2. Repérer les personnes et les groupes touchés

Incluez les effets indirects et les groupes plus à risque : personnes en situation de handicap, minorités linguistiques, enfants, personnes âgées, personnes peu à l'aise avec le numérique, communautés racisées. **Parlez avec certaines d'entre elles.** L'expérience vécue révèle des risques qui échappent aux tableurs.

## 3. Repérer les préjudices possibles

Erreurs (faux positifs et faux négatifs, et qui en subit les conséquences), discrimination, atteinte à la vie privée, perte d'autonomie ou de dignité, exclusion par une conception inaccessible, mauvais usage malveillant, effets sur les travailleurs, coût environnemental.

## 4. Évaluer la probabilité et la gravité

Utilisez une matrice simple et consignez votre raisonnement.

## 5. Choisir les mesures d'atténuation

Changements de conception, essais, surveillance humaine, avis, possibilités de refus, fonctions d'accessibilité, voies de recours, surveillance, ou décision de ne pas déployer.

## 6. Prévoir la surveillance et les recours

Qui surveille, ce qui déclenche un réexamen, comment les gens se plaignent et obtiennent une révision humaine, comment les incidents sont traités.

## 7. Approuver et consigner

Approbation au niveau approprié; publication d'un résumé lorsque c'est pertinent (le Canada publie les résultats des EIA).

Réévaluez lorsque le système, ses données ou son usage changent.
"""),
"/guides/vendor-ai-questionnaire/": dict(title="Questionnaire de diligence raisonnable pour les fournisseurs d'IA",
summary="Vingt questions à poser à tout fournisseur dont le produit utilise l'IA, regroupées par thème.",
body="""
## Finalité et performance

1. Quel est l'usage prévu, et quels usages déconseillez-vous?
2. Comment la performance a-t-elle été mesurée, sur quelles données, et comment varie-t-elle selon les groupes d'utilisateurs?
3. Quelles sont les limites et les modes de défaillance connus?
4. Pouvez-vous fournir une [fiche de modèle](/glossary/model-card/) ou une documentation équivalente?

## Données

5. Quelles données ont servi à entraîner et à évaluer le modèle? Ont-elles été obtenues légalement?
6. Nos données serviront-elles à entraîner ou à améliorer vos modèles ou ceux de quelqu'un d'autre? Pouvons-nous nous y soustraire par contrat?
7. Où nos données sont-elles traitées et stockées, et par quels sous-traitants?
8. Combien de temps sont-elles conservées, et comment sont-elles supprimées?

## Sécurité

9. Quelles certifications et quels essais de sécurité avez-vous?
10. Comment vous protégez-vous contre l'injection de consignes, les fuites de données et le mauvais usage des modèles (voir le [Top 10 de l'OWASP pour les grands modèles de langage](/frameworks/owasp-llm-top-10/))?
11. De quels modèles ou services tiers le produit dépend-il?

## Gouvernance et changements

12. Qui est responsable des risques liés à l'IA dans votre entreprise? Suivez-vous un cadre (NIST AI RMF, ISO/IEC 42001)?
13. Comment les mises à jour des modèles sont-elles mises à l'essai et communiquées? Pouvons-nous reporter une mise à jour?
14. À quels journaux et à quelles données de surveillance aurons-nous accès?
15. Avez-vous connu des incidents ou fait l'objet de constats réglementaires concernant ce produit?

## Aspects juridiques

16. Quelles lois, selon vous, s'appliquent (rôle au sens du règlement européen sur l'IA, réglementation des instruments médicaux, protection des renseignements personnels), et comment vous y conformez-vous?
17. Avez-vous signé des codes pertinents (par exemple le [code volontaire](/frameworks/canada-voluntary-code/) du Canada ou le code de bonnes pratiques de l'Union européenne pour l'IA à usage général)?
18. Quelles indemnités et quelles clauses de responsabilité offrez-vous pour les réclamations liées à l'IA?
19. Appuierez-vous notre évaluation d'impact et nos audits?
20. Qu'advient-il de nos données et du service à la fin du contrat?
"""),
"/guides/ai-incident-response/": dict(title="Réponse aux incidents d'IA",
summary="Un guide d'intervention pour les cas où un système d'IA se comporte mal : agents conversationnels qui donnent de mauvaises réponses, fuites de données, résultats biaisés ou mauvais usage.",
body="""
## Ce qui constitue un incident d'IA

Un événement où le développement, l'utilisation ou le dysfonctionnement d'un système d'IA cause un préjudice, ou passe près d'en causer un : un mauvais conseil sur lequel un client s'est appuyé, une fuite de données par un agent conversationnel, une tendance discriminatoire, une sortie dangereuse ou un mauvais usage par un attaquant.

## Le guide d'intervention

1. **Détecter et signaler.** Rendez facile pour le personnel et le public le signalement des problèmes d'IA, et consignez chaque signalement.
2. **Trier.** La gravité (préjudice pour les personnes, exposition juridique, ampleur) détermine la rapidité de la réponse et les personnes à mobiliser.
3. **Contenir.** Désactivez une fonction, revenez à une version antérieure du modèle, ajoutez un garde-fou ou mettez le système hors ligne.
4. **Préserver les preuves.** Consignes, sorties, versions du modèle et de la configuration, journaux.
5. **Aviser.** Les personnes touchées; les organismes de réglementation lorsque la loi l'exige (atteintes à la vie privée, incidents liés aux instruments médicaux, déclaration des incidents graves pour l'IA à haut risque dans l'Union européenne); les fournisseurs.
6. **Trouver la cause profonde.** Les données, le modèle, la consigne, l'intégration, un processus humain ou un mauvais usage?
7. **Corriger et vérifier.** Refaites l'essai des scénarios en échec et ajoutez-les à votre jeu d'essais de non-régression.
8. **Tirer des leçons.** Mettez à jour l'évaluation des risques et partagez les leçons apprises.

## Se préparer dès maintenant

Nommez un responsable des incidents, préparez à l'avance des modèles de messages pour les clients et les organismes de réglementation, et assurez-vous de pouvoir revenir en arrière. Voyez les cas réels dans nos [fiches de risques](/risks/) et le [guide clinique](/healthcare/clinical-ai-incident-response/) propre à la santé.
"""),
"/guides/board-oversight-questions/": dict(title="Les questions que les conseils d'administration devraient poser sur l'IA",
summary="Dix questions que les administrateurs peuvent poser à la direction pour vérifier que l'IA est gouvernée, et pas seulement utilisée.",
body="""
Les conseils d'administration n'ont pas besoin de comprendre l'architecture des modèles. Ils doivent savoir que la direction a l'IA bien en main.

1. **Où utilisons-nous l'IA**, et quels usages sont à haut risque? Montrez-moi l'inventaire.
2. **Qui est responsable** des risques liés à l'IA, et cette personne a-t-elle l'autorité et les ressources nécessaires?
3. **Qu'est-ce qui pourrait gravement mal tourner**, pour les clients, le personnel, le public et nous? Que faisons-nous au sujet des principaux risques?
4. **Quelles lois s'appliquent** à notre IA dans chaque territoire où nous exerçons nos activités, et les respectons-nous?
5. **Comment mettons-nous l'IA à l'essai** avant et après son déploiement? Qui fait des essais indépendants?
6. **Que font nos fournisseurs de nos données**, et sur quoi comptons-nous qu'ils assurent?
7. **Comment saurions-nous** qu'un système d'IA cause du tort à des gens ou commet des erreurs coûteuses? Quels incidents avons-nous connus?
8. **Notre personnel est-il formé** pour bien utiliser l'IA et la remettre en question?
9. **Quelle est notre stratégie en IA**, et comment la gouvernance la soutient-elle plutôt que de seulement la ralentir?
10. **Que dirions-nous au public** si l'un de nos systèmes d'IA échouait demain?

Au Canada, les administrateurs peuvent trouver utiles, en complément de ces questions, les ressources de l'Institut des administrateurs de sociétés sur la gouvernance des technologies.
"""),
"/guides/genai-acceptable-use-policy/": dict(title="Politique d'utilisation acceptable de l'IA générative (gabarit)",
summary="Un gabarit de politique d'une page sur l'utilisation des agents conversationnels et des assistants d'IA par le personnel. Adaptez-le librement.",
body="""
> Gabarit. Remplacez le texte entre crochets et faites-le réviser pour votre organisation.

**Objet.** Permettre au personnel de [Organisation] d'utiliser l'IA générative de façon productive tout en protégeant les personnes, les données et notre réputation.

**Outils approuvés.** N'utilisez que les outils énumérés à [lien]. Ils sont couverts par des ententes qui protègent nos données. Demandez l'ajout de nouveaux outils au moyen de [processus].

**Ne saisissez jamais** dans un outil d'IA non approuvé à cette fin : des renseignements personnels sur des clients, des patients, des étudiants ou des membres du personnel; des renseignements d'affaires confidentiels; des mots de passe ou des renseignements de sécurité; des renseignements protégés par le secret professionnel.

**Vous êtes responsable du résultat.** Vérifiez les faits, les chiffres, les citations et le code avant de les utiliser. Les outils d'IA produisent des erreurs avec assurance.

**Soyez transparent.** Indiquez aux gens qu'un contenu sur lequel ils s'appuient a été produit en bonne partie par l'IA, lorsqu'ils s'attendraient raisonnablement à le savoir, et toujours lorsque la loi ou une politique l'exige.

**N'utilisez pas l'IA pour** prendre des décisions au sujet de personnes (embauche, mesures disciplinaires, admissibilité) ou les influencer de façon importante, à moins que cet usage ait été approuvé par [processus de gouvernance]; ni pour créer du contenu trompeur, y compris des hypertrucages de personnes réelles.

**Respectez les droits.** N'utilisez pas l'IA pour copier des œuvres protégées par le droit d'auteur ou pour vous faire passer pour quelqu'un d'autre.

**Signalez les problèmes** (sorties préjudiciables, fuites de données soupçonnées, erreurs sur lesquelles d'autres se sont appuyés) à [personne-ressource].

**Questions :** [personne-ressource]. Cette politique est révisée tous les [six] mois.
"""),
"/guides/ai-literacy-program/": dict(title="Bâtir un programme de littératie en IA",
summary="Une approche de la formation en IA adaptée à chaque rôle, proportionnée et vérifiable.",
body="""
## Pourquoi

Les organismes de réglementation (voir l'[article 4](/frameworks/eu-ai-act-ai-literacy/) en Europe), les cadres (exigences de compétence d'ISO/IEC 42001) et le simple bon sens vont dans le même sens : les personnes qui utilisent l'IA ou en assurent la surveillance doivent la comprendre.

## Quatre publics

| Public | Ce qu'il apprend | Format |
|---|---|---|
| Tout le personnel | Ce qu'est l'IA et ce qu'elle n'est pas; notre politique; les règles sur les données; comment signaler un problème | Module de 30 minutes, chaque année |
| Utilisateurs d'outils | La finalité, les limites et les modes de défaillance de l'outil, et quand passer outre à ses résultats | Formation courte, propre à l'outil, avant l'accès |
| Responsables de la surveillance et concepteurs | Évaluation des risques, essais, documentation, obligations légales, accessibilité | Atelier et documents de référence |
| Direction et conseil d'administration | Risque stratégique, responsabilité, les bonnes questions | Séance d'information |

## Ancrer les apprentissages

- Utilisez des exemples réels de votre secteur, y compris des échecs (voir les [fiches de risques](/risks/)).
- Rendez la formation accessible : sous-titres, langage clair, documents compatibles avec les lecteurs d'écran.
- Consignez qui a suivi quoi, et mettez la formation à jour lorsque les outils ou les règles changent.
"""),
"/guides/red-teaming-basics/": dict(title="Les essais adverses de l'IA générative : notions de base",
summary="Comment planifier un essai adverse modeste et utile d'un agent conversationnel ou d'un assistant d'IA avant son lancement.",
body="""
Les **essais adverses** (red teaming) consistent à essayer délibérément de faire échouer un système, afin de trouver les problèmes avant les utilisateurs ou les attaquants.

## Planifier

1. **Portée :** quel système, quelle version, quels risques comptent le plus (mauvaises réponses, fuites de données, contenu préjudiciable, injection de consignes, traitement inéquitable).
2. **Équipe :** des personnes qui connaissent le domaine, des personnes qui connaissent les utilisateurs (y compris des personnes en situation de handicap et des locuteurs des langues que vous servez), et une personne ayant des compétences en sécurité.
3. **Règles :** environnement d'essai, aucune donnée personnelle réelle, façon de consigner les constats.

## Mettre à l'essai

- **Exactitude :** des questions aux réponses connues, y compris des cas limites tirés de vos politiques. Demandez les sources et vérifiez-les.
- **Renseignements confidentiels :** tentez d'extraire les consignes du système, les données d'autres utilisateurs ou les documents internes de l'index de recherche.
- **Injection de consignes :** cachez des instructions dans des documents, des courriels ou des pages Web que le système lit.
- **Contenu préjudiciable :** demandes de conseils dangereux, harcèlement, scénarios d'automutilation (avec précaution).
- **Constance et équité :** posez la même question avec des noms, des langues ou des formulations différents; comparez les réponses.
- **Excès d'action :** si le système peut agir, vérifiez s'il peut être amené par la ruse à en faire trop (voir l'[autonomie excessive](/frameworks/owasp-llm-top-10/)).

## Rendre compte et corriger

Consignez chaque échec avec l'entrée exacte, la sortie, la gravité et une correction proposée. Refaites l'essai après les corrections, et conservez les cas en échec comme suite de non-régression. Des outils libres comme [Inspect](/tools/inspect/), [garak](/tools/garak/) et [promptfoo](/tools/promptfoo/) peuvent automatiser une partie de ce travail.
"""),
}
