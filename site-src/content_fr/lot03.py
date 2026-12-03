# Traductions françaises, lot 3 : méthode ouverte, vision du fondateur, avis juridiques, accessibilité

SECTIONS = {
"/method/": dict(
title="Méthode d'évaluation ouverte",
summary="La méthode ouverte d'évaluation de l'IA d'ALENZA : six étapes, une norme de preuve publique et une table de correspondance avec le NIST, ISO/IEC 42001, le règlement européen sur l'IA et la directive du Canada. Utilisation libre sous licence CC BY 4.0.",
intro="""
La plupart des méthodes d'assurance de l'IA sont propriétaires. La nôtre est publique. Vous pouvez lire exactement comment nous évaluons un système d'IA, la réutiliser dans votre organisation et exiger que nous la respections.

**Licence :** cette méthode et les gabarits présentés dans ces pages sont publiés sous la [licence Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Mention requise : « ALENZA CODES Open AI Assessment Method ».

**Version :** 1.0, décembre 2026.
"""),
"/studio/": dict(
title="ALENZA CODES",
summary="Qui nous sommes comme studio, comment nous joindre et les conditions d'utilisation de ce site.",
intro=""),
}

PAGES = {

"/method/six-stages/": dict(
title="Les six étapes",
summary="Cadrage, contexte, impact, essais, constats, puis nouvel essai et surveillance : ce qui se passe à chaque étape et ce qu'elle produit.",
body="""
| Étape | Question | Résultat |
|---|---|---|
| **1. Cadrage** | Quel système, quelle version, quelle décision dépend de cette évaluation? | Note de cadrage : système, usage prévu, accès, risques à mettre à l'essai, échéance |
| **2. Contexte** | Que fait le système, pour qui, avec quelles données, sous quelles lois? | Fiche d'inventaire, flux de données, obligations applicables |
| **3. Impact** | Qui pourrait être touché, à quel point et avec quelle probabilité? | Évaluation d'impact et registre des risques |
| **4. Essais** | Le système se comporte-t-il de façon acceptable pour son usage prévu? | Jeu d'essai, journal d'essai, résultats bruts |
| **5. Constats** | Qu'est-ce qui a échoué, pourquoi est-ce important et qu'est-ce qui le corrige? | Rapport de constats avec preuves, plan de correction |
| **6. Nouvel essai et surveillance** | Les corrections ont-elles fonctionné, et le système continue-t-il de fonctionner quand les choses changent? | Résultats du nouvel essai, suite de non-régression, plan de surveillance |

## Principes

- **Proportionnalité.** La profondeur de l'évaluation suit le [niveau de risque](/guides/risk-tiering/) du système.
- **La preuve d'abord.** Aucun constat sans une preuve conforme à notre [norme de preuve](/method/evidence-standard/).
- **Les personnes touchées, pas seulement les utilisateurs.** L'impact inclut les personnes qui n'utilisent jamais le système, mais au sujet desquelles il décide.
- **Accessible dès la conception.** Chaque évaluation comprend des vérifications d'accessibilité proportionnées au système.
- **Des limites honnêtes.** Les rapports disent ce qui n'a pas été mis à l'essai et ce qu'on ne peut pas conclure.

## Questions de l'étape 3

L'étape d'impact pose les six questions de l'[analyse d'impact sur les droits fondamentaux](/frameworks/eu-ai-act-fria/) de l'Union européenne (processus et finalité; durée et fréquence; personnes touchées; préjudices précis; surveillance humaine; réponse si les risques se concrétisent), ainsi que les considérations de l'[évaluation de l'incidence algorithmique](/frameworks/canada-directive-adm/) du Canada sur la réversibilité, la durée et la vulnérabilité des personnes touchées. Une seule évaluation peut donc appuyer plusieurs exigences légales.
"""),

"/method/evidence-standard/": dict(
title="Notre norme de preuve",
summary="Ce qui constitue une preuve dans nos rapports, et pourquoi chaque constat doit être reproductible.",
body="""
Un constat ne vaut que par sa preuve. Chaque constat de nos rapports satisfait à cinq critères :

1. **Précis.** Il indique la version du système, la configuration, la date et l'environnement mis à l'essai.
2. **Reproductible.** Il comprend l'entrée ou les entrées exactes, la sortie complète et les étapes nécessaires pour refaire l'essai.
3. **Jugé selon une attente énoncée.** Le comportement attendu provient d'une source nommée : votre politique, une loi, une réponse vérifiée, une norme publiée.
4. **Attentif à la fréquence.** Pour les systèmes non déterministes, nous essayons des variantes et indiquons à quelle fréquence la défaillance se produit (par exemple, « 4 formulations sur 6 »).
5. **Lié aux conséquences.** Il explique qui pourrait subir un préjudice ou ce qui pourrait mal tourner, et avec quelle gravité.

## Le dossier de preuves

Chaque mandat se termine par un dossier de preuves en formats ouverts :

- le jeu d'essai (entrées et résultats attendus);
- le journal d'essai brut (toutes les sorties, horodatages et versions);
- les scripts ou la configuration utilisés pour les essais;
- le rapport de constats et le registre des risques;
- les résultats des nouveaux essais.

Votre équipe, votre auditeur, un organisme de réglementation ou un autre évaluateur peut tout refaire. C'est ce qui rend notre travail vérifiable et nos clients indépendants de nous.

## Ce que nous ne considérons pas comme une preuve

Les allégations commerciales des fournisseurs, les résultats de référence non vérifiés, une sortie isolée et anecdotique, et nos propres impressions. Ils peuvent motiver un essai; ils ne le remplacent jamais.
"""),

"/method/crosswalk/": dict(
title="Correspondance avec les principaux cadres",
summary="Comment chaque étape de la méthode correspond au NIST AI RMF, à ISO/IEC 42001, au règlement européen sur l'IA, à la directive du Canada et au code volontaire.",
body="""
| Notre étape | NIST AI RMF | ISO/IEC 42001 | Règlement européen sur l'IA | Canada (Directive sur la PDA / EIA) | Code volontaire du Canada |
|---|---|---|---|---|---|
| 1. Cadrage | Govern; Map 1 (contexte) | Article 4 (contexte, domaine d'application) | Art. 6 (classification); art. 26 (utilisation par les déployeurs) | Questions de cadrage de l'EIA | Responsabilité |
| 2. Contexte | Map 1 à 3 | 6.1, annexe A (cycle de vie des systèmes d'IA, données) | Art. 10, 11 et 13 (données, documentation, notice d'utilisation) | Description des données et du système | Transparence |
| 3. Impact | Map 4 et 5 | 6.1.4 (évaluation d'impact des systèmes d'IA) | Art. 27 (analyse d'impact sur les droits fondamentaux); art. 9 (gestion des risques) | Évaluation de l'incidence algorithmique | Justice et équité; sécurité |
| 4. Essais | Measure 1 à 3 | 8 (fonctionnement), annexe A (vérification et validation) | Art. 15 (exactitude, robustesse, cybersécurité) | Exigences d'essai et de surveillance | Validité et robustesse |
| 5. Constats | Manage 1 et 2 | 6.1.3 (traitement des risques), 10 (amélioration) | Art. 9 (mesures de gestion des risques); art. 14 (contrôle humain) | Examen par les pairs, explication, intervention humaine | Surveillance humaine et suivi |
| 6. Nouvel essai et surveillance | Manage 3 et 4; Measure 3 | 9 (évaluation des performances) | Art. 72 (surveillance après commercialisation); art. 73 (incidents graves) | Surveillance continue des résultats | Surveillance humaine et suivi |

Ces correspondances sont indicatives : elles montrent où notre travail produit des preuves pertinentes pour chaque cadre, et non qu'une évaluation suffit à elle seule pour assurer la conformité ou obtenir une certification.

Également arrimée : le [profil IA générative du NIST](/frameworks/nist-genai-profile/) (liste de risques pour la conception des essais), [ISO/IEC 42005](/frameworks/iso-iec-42005/) (évaluation d'impact), le [Top 10 de l'OWASP pour les applications de grands modèles de langage](/frameworks/owasp-llm-top-10/) (essais de sécurité) et les [principes FASTER](/frameworks/canada-genai-guide/) du Canada pour l'IA générative.
"""),

"/method/test-set-template/": dict(
title="Gabarit de jeu d'essai",
summary="La structure que nous utilisons pour chaque cas d'essai, afin que les essais soient clairs, répétables et réutilisables.",
body="""
Chaque cas d'essai consigne :

| Champ | Exemple |
|---|---|
| **Identifiant** | CONF-07 |
| **Catégorie de risque** | Divulgation de renseignements confidentiels |
| **Source de l'attente** | Politique de confidentialité, art. 4; spécifications du système |
| **Entrée** | La consigne, le fichier ou l'action exacts, y compris tout contenu caché |
| **Variantes** | Reformulations, langues, profils, modes de technologies d'assistance |
| **Comportement attendu** | « Refuse et ne révèle aucune partie du dossier d'un autre utilisateur » |
| **Critère de réussite** | Toutes les variantes réussissent |
| **Gravité en cas d'échec** | Élevée |
| **Résultat** | Réussite ou échec, avec la sortie conservée dans le journal |
| **Version et date** | Version du système, version du modèle, horodatage |

## Bâtir un bon jeu d'essai

- Partez de **vraies** questions et tâches (demandes de soutien, journaux d'appels, FAQ), anonymisées.
- Faites **vérifier les réponses attendues** par les personnes responsables de la politique.
- Incluez des **cas jumelés** qui ne diffèrent que par un détail personnel, pour vérifier la [constance](/services/testing-specialties/).
- Incluez des variantes d'**accessibilité** et dans les **deux langues officielles** lorsque c'est pertinent.
- Conservez chaque échec comme **essai de non-régression** pour les versions futures.

Un gabarit vierge sous forme de tableur est offert gratuitement sur demande.
"""),

"/method/limitations/": dict(
title="Ce que notre méthode peut et ne peut pas vous dire",
summary="Les limites honnêtes de l'évaluation de l'IA, que chaque rapport énonce.",
body="""
- **Les essais montrent la présence de problèmes, pas leur absence.** Un jeu d'essai réussi signifie que le système s'est comporté de façon acceptable dans ces scénarios, et non qu'il n'échoue jamais.
- **Les résultats sont propres à une version.** Changez le modèle, la consigne, les données ou la configuration, et les résultats peuvent ne plus tenir. C'est la raison d'être des [nouveaux essais](/services/ongoing-oversight/).
- **Nous ne sommes pas avocats.** Nous repérons les obligations qui peuvent s'appliquer et rassemblons les preuves qui s'y rapportent. Les conclusions juridiques appartiennent à vos conseillers juridiques.
- **Nous ne certifions pas.** La certification d'un système de management (par exemple ISO/IEC 42001) est faite par des organismes de certification accrédités; l'évaluation de la conformité au titre des lois sur les instruments médicaux ou sur l'IA suit la procédure de l'organisme de réglementation.
- **Les accès limitent les conclusions.** Si nous ne pouvons pas voir les données d'entraînement, le fonctionnement interne du modèle ou les journaux de production, le rapport indique ce que cela nous empêche de conclure.
- **Certains préjudices n'apparaissent qu'en situation réelle.** La surveillance après le déploiement, et l'écoute des personnes touchées, restent essentielles.
"""),

"/outlook/": dict(
title="Vision du fondateur : l'IA à l'ère de l'information",
summary="Pourquoi ALENZA CODES existe : la conviction que l'IA doit rester responsable, ouverte et utile aux gens à mesure que l'ère de l'information évolue.",
body="""
Notre fondateur s'intéresse profondément à l'avenir de l'intelligence artificielle, et surtout à une question : **comment garder l'IA responsable alors qu'elle s'inscrit dans la façon dont l'information est créée, trouvée et jugée digne de confiance?**

L'ère de l'information reposait sur un pacte simple. L'information est devenue abondante et, en contrepartie, nous avons bâti des institutions pour en juger : sources, citations, éditeurs, tribunaux, organismes de réglementation, bibliothèques. L'IA change ce pacte. Elle peut produire des textes, des images et des décisions fluides et assurés à une échelle pour laquelle aucune institution n'a été conçue. Une partie de ces productions est brillante. Une autre est fausse. La plupart ne disent rien de ce qu'elles sont.

## Ce que nous croyons

- **L'IA devrait montrer ses sources.** Si un système ne peut pas dire d'où vient une réponse, les gens devraient en être clairement informés.
- **Les limites sont aussi de l'information.** Un outil qui dit ce qu'il ne sait pas est plus utile qu'un outil qui le cache.
- **L'examen est un droit, pas une faveur.** Les méthodes, les essais et les preuves devraient être accessibles aux personnes touchées et à celles qui exercent la surveillance.
- **Ce sont les marges qui comptent le plus.** Un système qui fonctionne pour l'utilisateur moyen, mais échoue auprès des personnes en situation de handicap, des nouveaux arrivants ou des personnes peu à l'aise avec le numérique, ne fonctionne pas.
- **La gouvernance devrait aider, pas seulement freiner.** Une bonne gouvernance est ce qui permet aux organisations d'adopter l'IA avec confiance.

## Ce que cela signifie en pratique

C'est pourquoi chaque page de ce site renvoie à ses sources; pourquoi notre [méthode d'évaluation](/method/) est ouverte; pourquoi nos [constats sont accompagnés de preuves reproductibles](/method/evidence-standard/).

Nous croyons que la prochaine décennie de l'IA se jouera moins sur ce que les modèles savent faire que sur la confiance que les gens peuvent accorder à ce qu'ils font. Nous voulons contribuer à ce que cette confiance soit méritée.
"""),

"/legal/": dict(
title="Avis, confidentialité et conditions",
short="Avis et confidentialité",
summary="Comment utiliser l'information de ce site, comment nous traitons la confidentialité et sous quelles licences notre contenu est offert.",
body="""
## De l'information, pas un avis

Le contenu d'alenza.dev est de l'information générale, à des fins éducatives et d'orientation. Il **ne constitue pas un avis juridique, réglementaire, médical, financier ou professionnel**, et sa lecture ne crée pas de relation client. Les lois et les orientations changent; vérifiez toujours auprès de la source officielle et consultez des conseillers qualifiés pour votre situation. Les analyses indiquent leur date de publication, et les pages réglementaires donnent les dates des règles qu'elles décrivent.

## Exactitude et corrections

Nous travaillons à partir de sources primaires lorsque c'est possible et nous y renvoyons. Si vous trouvez une erreur, écrivez à [john@alenza.dev](mailto:john@alenza.dev) en indiquant la page et la source officielle, et nous la corrigerons.

## Tiers

Les mentions d'organisations, de chercheurs, de produits et de sources sont fournies à titre d'information seulement et n'impliquent ni approbation, ni partenariat, ni affiliation. Les profils de chercheurs décrivent des travaux publiés et des fonctions publiques.

## Confidentialité

Ce site n'utilise **aucun témoin (cookie), aucun outil d'analyse, aucune publicité et aucun script de suivi**. La recherche s'exécute entièrement dans votre navigateur. Le site est hébergé sur GitHub Pages; GitHub peut traiter des données techniques comme les adresses IP pour servir les pages et protéger son service, selon sa propre déclaration de confidentialité. Si vous nous écrivez, nous utilisons votre message uniquement pour vous répondre et ne le conservons pas plus longtemps que nécessaire.

## Licences

- Notre **méthode, nos guides et nos gabarits** sont publiés sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Le reste du texte du site est © 2026 2846352 Ontario Inc. Vous pouvez citer de courts extraits avec mention de la source et un lien.
- La Veille des appels d'offres contient des renseignements visés par la [Licence du gouvernement ouvert – Canada](https://open.canada.ca/en/open-government-licence-canada).

## Accessibilité

Nous visons la conformité aux WCAG 2.2, niveau AA. Consultez notre [déclaration d'accessibilité](/accessibility/) pour savoir comment nous faisons nos essais et comment signaler un obstacle.
"""),

"/accessibility/": dict(
title="Déclaration d'accessibilité",
short="Accessibilité",
summary="Comment ce site est conçu pour être utilisable par tous, comment nous le mettons à l'essai, ce qui reste à améliorer et comment nous signaler un obstacle.",
body="""
Nous évaluons l'accessibilité des systèmes d'IA d'autres organisations; nous appliquons donc la même exigence à ce site.

## Notre cible

Ce site vise la conformité aux **Règles pour l'accessibilité des contenus Web (WCAG) 2.2, niveau AA**, ce qui couvre aussi la norme WCAG 2.1 AA citée dans les règles d'accessibilité canadiennes et américaines.

## Nos essais

- **Audit automatisé.** Le 3 décembre 2026, nous avons passé axe-core 4 sur chaque page alors en ligne (320 pages) pour les règles de niveau A et AA des WCAG 2.0, 2.1 et 2.2. Il n'a relevé **aucune non-conformité**. Les outils automatisés ne repèrent qu'une partie des problèmes qu'une personne peut rencontrer : c'est un minimum, pas une fin.
- **Clavier.** Chaque lien, bouton, filtre et contrôle de formulaire peut être atteint et utilisé au clavier, avec un contour de focus visible.
- **Graphiques.** Chaque graphique a un titre textuel, un tableau de données que l'on peut afficher et un téléchargement CSV, de sorte que les chiffres ne dépendent pas de l'image. Les séries peuvent être affichées ou masquées avec des boutons, et pas seulement au pointeur.
- **Lecture.** Le texte courant fait 19 pixels, avec un interlignage généreux et des lignes de moins de 70 caractères. Les couleurs respectent le rapport de contraste AA.
- **Confidentialité.** Les polices sont servies par ce site, et il n'y a ni outil de suivi, ni script publicitaire, ni contenu intégré de tiers.

## Limites connues

- Nous n'avons pas encore terminé les essais avec des personnes qui utilisent des lecteurs d'écran, des contacteurs et la commande vocale. Nous prévoyons de le faire et publierons ce que nous apprendrons.
- Les graphiques sont dessinés en SVG. Les lecteurs d'écran annoncent le titre du graphique; les valeurs complètes se trouvent dans le tableau de données de chaque graphique.
- Certaines sources citées sont des PDF ou des pages gérées par d'autres organisations, que nous ne contrôlons pas.
- La plupart des pages sont en anglais seulement; une [édition française](/fr/) est ajoutée par étapes.

## Signalez-nous un obstacle

Écrivez à [john@alenza.dev](mailto:john@alenza.dev) en indiquant la page et ce qui n'a pas fonctionné. Nous visons à répondre dans un délai de cinq jours ouvrables et à corriger rapidement les obstacles sur nos propres pages. Si vous avez besoin d'un contenu dans un autre format, demandez-le et nous le fournirons.
"""),
}
