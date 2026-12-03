# Traductions françaises, lot 9 : santé (page d'accueil, Canada, et début des États-Unis)

SECTIONS = {
"/healthcare/": dict(
title="Conformité de l'IA en santé",
summary="Ce qui s'applique lorsque l'IA touche les patients, les cliniciens et les données de santé : règles sur les instruments médicaux, droit de la protection de la vie privée et listes de vérification pratiques pour le Canada, les États-Unis et l'Europe.",
groups={"Accessibility": "Accessibilité", "Canada": "Canada", "United States": "États-Unis", "Europe and international": "Europe et international", "Practice guides": "Guides pratiques"},
intro="""
La santé est le domaine où la gouvernance de l'IA est la plus mûre et où les enjeux sont les plus élevés. Trois questions déterminent ce qui s'applique :

1. **S'agit-il d'un instrument médical?** Si le logiciel est destiné à diagnostiquer, traiter, atténuer ou prévenir une maladie, les organismes de réglementation des instruments médicaux (Santé Canada, la FDA, les organismes notifiés de l'Union européenne) entrent en jeu.
2. **Utilise-t-il des renseignements personnels sur la santé?** Alors le droit de la protection des renseignements sur la santé (LPRPS, HIPAA, RGPD) régit la collecte, l'utilisation, la communication et la sécurité.
3. **Qui est responsable de la décision?** Les cliniciens et les établissements demeurent responsables des soins, quoi que dise l'outil.

Commencez par les pages sur chaque territoire, puis utilisez les guides pratiques pour mettre les contrôles en place.
"""),
}

PAGES = {
"/healthcare/health-canada-mlmd/": dict(title="Santé Canada : les instruments médicaux qui utilisent l'apprentissage automatique",
summary="Comment Santé Canada réglemente les logiciels qui utilisent l'apprentissage automatique, de la classification aux preuves qu'exige une demande d'homologation.",
body="""
Santé Canada réglemente les **instruments médicaux** en vertu de la *Loi sur les aliments et drogues* et du *Règlement sur les instruments médicaux*. Un logiciel qui répond à la définition d'instrument, y compris un logiciel qui utilise l'apprentissage automatique (un **IMAA**), est réglementé selon sa classe de risque (I à IV). Les instruments des classes II à IV doivent obtenir une **homologation d'instrument médical** avant leur vente.

## Les lignes directrices préalables à la mise en marché de février 2025

Santé Canada a publié la version définitive de sa *Ligne directrice préalable à la mise en marché des instruments médicaux qui utilisent l'apprentissage automatique* le 5 février 2025. Principales attentes :

- **Indiquer l'usage de l'apprentissage automatique.** Préciser dans la lettre de présentation d'une demande pour un instrument de classe II, III ou IV que l'instrument utilise l'apprentissage automatique.
- **Bonnes pratiques d'apprentissage automatique.** Montrer comment les [principes BPAA](/healthcare/gmlp-principles/) ont été appliqués à la conception, aux données, à l'entraînement et aux essais.
- **Données.** Décrire les jeux de données d'entraînement, d'ajustement et d'essai : sources, taille, représentativité de la population visée (y compris le sexe, le genre et d'autres facteurs identitaires), étiquetage et indépendance du jeu d'essai.
- **Performance.** Fournir des preuves pertinentes sur le plan clinique, y compris sur la performance de l'équipe humain-IA, et pas seulement du modèle seul.
- **Transparence.** Donner aux utilisateurs une information claire sur l'usage prévu, la performance, les limites et les entrées. Voir les [principes de transparence](/healthcare/transparency-principles/).
- **Changements prévus.** Utiliser un [plan de contrôle des changements prédéterminé](/healthcare/health-canada-pccp/) pour les mises à jour anticipées du modèle.
- **Cybersécurité** et **gestion des risques** tout au long du cycle de vie.

## Faits nouveaux en 2026

Depuis le 1er janvier 2026, le ministre peut imposer ou modifier des **conditions** à une homologation à tout moment du cycle de vie, et de nouvelles lignes directrices sur les changements importants, les preuves cliniques et les analyses après la mise en marché ont suivi. Voir notre [note de veille](/watch/health-canada-2026-guidance/).

## Mon logiciel est-il un instrument médical?

Les lignes directrices de Santé Canada sur les *logiciels en tant qu'instruments médicaux* expliquent quels logiciels sont exclus, par exemple les outils qui ne soutiennent que des tâches administratives ou qui ne font qu'afficher de l'information qu'un clinicien examine de façon indépendante.
"""),
"/healthcare/health-canada-pccp/": dict(title="Les plans de contrôle des changements prédéterminés (PCCP) au Canada",
summary="Comment un PCCP permet aux fabricants de mettre à jour un modèle d'apprentissage automatique dans des limites autorisées à l'avance, sans nouvelle demande d'homologation chaque fois.",
body="""
Les modèles d'apprentissage automatique doivent être mis à jour : nouvel entraînement sur de nouvelles données, recalibrage des seuils, adaptation à du nouveau matériel. Normalement, un **changement important** apporté à un instrument homologué de classe III ou IV exige une modification de l'homologation. Un **plan de contrôle des changements prédéterminé (PCCP)** permet à Santé Canada d'autoriser à l'avance des changements précis et planifiés.

## Ce que contient un PCCP

1. **Description des changements :** exactement quelles modifications sont prévues (par exemple, un nouvel entraînement avec des données supplémentaires provenant de nouveaux sites) et leurs limites.
2. **Protocole de changement :** comment chaque changement sera élaboré, validé et mis en œuvre, y compris la gestion des données, les pratiques de réentraînement, les méthodes d'évaluation de la performance et les critères d'acceptation.
3. **Évaluation de l'impact :** les avantages et les risques des changements et la façon dont les risques sont atténués, y compris les effets sur différentes sous-populations de patients.

Les changements qui sortent du plan autorisé suivent toujours le processus habituel des changements importants.

## Les principes communs

Santé Canada, la FDA et la MHRA du Royaume-Uni ont publié en 2023 cinq principes directeurs pour les PCCP : **ciblés et délimités, fondés sur le risque, fondés sur des preuves, transparents, et inscrits dans une perspective de cycle de vie complet du produit.** L'approche canadienne est étroitement alignée sur celle de la [FDA](/healthcare/fda-pccp/), ce qui permet de réutiliser un seul plan bien conçu dans les deux marchés.
"""),
"/healthcare/gmlp-principles/": dict(title="Les bonnes pratiques d'apprentissage automatique (BPAA) : les 10 principes",
summary="Les dix principes énoncés en 2021 par Santé Canada, la FDA et la MHRA pour le développement de l'apprentissage automatique dans les instruments médicaux.",
body="""
En octobre 2021, Santé Canada, la FDA américaine et la MHRA du Royaume-Uni ont publié conjointement dix principes directeurs de **bonnes pratiques d'apprentissage automatique** pour le développement des instruments médicaux. L'International Medical Device Regulators Forum (IMDRF) a depuis adopté ses propres principes de BPAA qui s'appuient sur eux.

1. Une **expertise multidisciplinaire** est mise à profit tout au long du cycle de vie du produit.
2. De **bonnes pratiques de génie logiciel et de sécurité** sont mises en œuvre.
3. **Les participants aux études cliniques et les jeux de données sont représentatifs** de la population de patients visée.
4. **Les jeux de données d'entraînement sont indépendants des jeux d'essai.**
5. **Les jeux de données de référence** reposent sur les meilleures méthodes disponibles.
6. **La conception du modèle est adaptée aux données disponibles** et reflète l'usage prévu.
7. L'accent est mis sur la **performance de l'équipe humain-IA.**
8. **Les essais démontrent la performance de l'instrument** dans des conditions pertinentes sur le plan clinique.
9. **Les utilisateurs reçoivent une information claire et essentielle.**
10. **Les modèles déployés font l'objet d'une surveillance** de leur performance, et les risques liés au réentraînement sont gérés.

## Les appliquer au-delà de la réglementation des instruments médicaux

Ces principes constituent de bonnes pratiques pour toute IA clinique, y compris les outils qui échappent aux règles sur les instruments (par exemple certains outils administratifs ou de documentation). Nous nous en servons comme colonne vertébrale de notre [liste de vérification pour la validation clinique](/healthcare/clinical-validation/).
"""),
"/healthcare/transparency-principles/": dict(title="La transparence des instruments médicaux qui utilisent l'apprentissage automatique",
summary="Les principes de 2024 sur ce que les cliniciens et les patients devraient savoir d'un instrument à apprentissage automatique : qui, pourquoi, quoi, où, quand et comment.",
body="""
En juin 2024, Santé Canada, la FDA et la MHRA ont publié des principes directeurs sur la **transparence des instruments médicaux qui utilisent l'apprentissage automatique**. Ici, la transparence consiste à communiquer la bonne information aux bonnes personnes (cliniciens, patients, proches aidants, gestionnaires) sous une forme qu'elles peuvent utiliser.

Les principes demandent aux fabricants de se demander :

- **Qui** a besoin d'information : chaque utilisateur et les personnes touchées.
- **Pourquoi** c'est important : une utilisation sûre et efficace, des décisions éclairées, la confiance et la détection des problèmes.
- **Quoi** communiquer : l'usage prévu, la place de l'instrument dans les soins, la performance (y compris pour les sous-populations), les limites et les risques connus, la façon dont le modèle a été développé, et la façon dont il est mis à jour et surveillé.
- **Où** la communiquer : l'étiquetage, l'interface utilisateur, le matériel de formation, les résumés publics.
- **Quand :** aux bons moments du flux de travail, et chaque fois que l'instrument change.
- **Comment :** par une conception centrée sur la personne, un langage clair et une information présentée par couches.

Un test pratique : une clinicienne pressée pourrait-elle, au moment de l'utilisation, dire ce que signifie le résultat, quel degré de confiance lui accorder et quand ne pas s'y fier?
"""),
"/healthcare/phipa-and-ai/": dict(title="La LPRPS et l'IA dans les soins de santé en Ontario",
summary="Comment la loi ontarienne sur la protection des renseignements sur la santé s'applique lorsque des hôpitaux, des cliniques et des fournisseurs utilisent l'IA avec des renseignements personnels sur la santé.",
body="""
La *Loi de 2004 sur la protection des renseignements personnels sur la santé* (LPRPS, en anglais PHIPA) de l'Ontario régit les **dépositaires de renseignements sur la santé** (médecins, hôpitaux, pharmacies, laboratoires, foyers de soins de longue durée et autres) et leurs **mandataires**.

## Règles clés pour les projets d'IA

- **Finalité et nécessité.** La collecte, l'utilisation et la divulgation doivent être permises par la LPRPS et limitées à ce qui est raisonnablement nécessaire. Utiliser des dossiers pour entraîner un modèle est une nouvelle utilisation qui exige un fondement légal (par exemple une recherche approuvée par un comité d'éthique de la recherche en vertu des dispositions de la LPRPS sur la recherche, ou des données correctement dépersonnalisées).
- **Mandataires et fournisseurs de services.** Un fournisseur qui traite des renseignements personnels sur la santé pour le compte d'un dépositaire agit comme mandataire ou comme fournisseur de services électroniques. Le dépositaire demeure responsable et a besoin d'une entente écrite qui encadre les utilisations permises, la sécurité, la conservation, l'avis d'atteinte et l'interdiction de toute utilisation secondaire (comme l'entraînement des propres modèles du fournisseur).
- **Sécurité.** Des mesures de protection raisonnables contre le vol, la perte et l'utilisation non autorisée, y compris des contrôles d'accès et des journaux de vérification.
- **Atteintes.** Aviser les personnes touchées et, dans les cas prescrits, le CIPVP. Le CIPVP peut rendre des ordonnances et, depuis 2024, imposer des sanctions administratives pécuniaires.
- **Les droits des patients** d'accéder à leurs dossiers et de les faire corriger s'appliquent aux notes générées par l'IA qui sont versées au dossier.

## Orientations de l'organisme de réglementation

Les orientations de janvier 2026 du CIPVP sur les [scribes IA](/healthcare/ai-scribes/), ainsi que ses principes conjoints avec la Commission ontarienne des droits de la personne (valide et fiable, sûre, protectrice de la vie privée, respectueuse des droits de la personne, transparente, responsable), précisent ce à quoi l'organisme de réglementation s'attendra.
"""),
"/healthcare/canada-health-privacy/": dict(title="Le droit de la protection des renseignements sur la santé au Canada",
summary="Quelle loi s'applique aux données de santé dans chaque province, et où se situe la LPRPDE.",
body="""
Le Canada n'a pas de loi unique sur la protection des renseignements sur la santé. La loi applicable dépend de la province et de la personne qui détient les données.

| Territoire | Principale loi sur la protection des renseignements sur la santé |
|---|---|
| Ontario | *Loi sur la protection des renseignements personnels sur la santé* ([LPRPS](/healthcare/phipa-and-ai/)) |
| Alberta | *Health Information Act* (évaluations des facteurs relatifs à la vie privée soumises au commissaire) |
| Colombie-Britannique | Aucune loi unique sur la santé : *PIPA* (secteur privé), *FIPPA* (organismes publics), *E-Health Act* |
| Québec | *Loi sur les renseignements de santé et de services sociaux* (en vigueur en 2024), et règles de la Loi 25 |
| Manitoba, Saskatchewan, Nouveau-Brunswick, Nouvelle-Écosse, Terre-Neuve-et-Labrador, Île-du-Prince-Édouard | Chacune a une loi propre sur les renseignements personnels sur la santé |
| Fédéral / secteur privé | La *LPRPDE* s'applique aux activités commerciales, sauf si une loi provinciale est réputée essentiellement similaire |

## Conséquences pratiques pour les fournisseurs d'IA

Un produit utilisé dans plusieurs provinces doit satisfaire aux exigences de chacune : les modèles de consentement, les attentes en matière de résidence des données, les déclencheurs d'avis d'atteinte et les obligations d'évaluation d'impact diffèrent. Concevez en fonction des exigences communes les plus strictes et documentez les flux de données par province.
"""),
"/healthcare/ai-scribes/": dict(title="Les scribes IA dans les soins de santé au Canada",
summary="Ce qu'attendent les organismes de réglementation de la vie privée avant qu'une clinique ou un hôpital adopte des outils de documentation ambiante par IA.",
body="""
Les **scribes IA** écoutent une rencontre clinique (en personne ou virtuelle), la transcrivent et rédigent une ébauche de note ou de résumé pour le clinicien. Leur adoption a été rapide, soutenue par des programmes provinciaux, et en janvier 2026 les commissaires à la protection de la vie privée de l'Ontario et de la Colombie-Britannique ont publié des orientations. Les organismes de réglementation de l'Alberta et de Terre-Neuve-et-Labrador se sont aussi penchés sur la question.

## Avant l'adoption

- **Nécessité et proportionnalité.** Soyez clair sur le problème que règle le scribe et sur la raison pour laquelle des options moins intrusives ne conviennent pas.
- **Évaluation des facteurs relatifs à la vie privée** et **évaluation de la menace et des risques.** En Alberta, soumettez l'EFVP au commissaire avant la mise en œuvre.
- **Diligence raisonnable envers le fournisseur.** Où l'audio est-il traité et stocké? Sert-il à entraîner les modèles du fournisseur? Combien de temps est-il conservé? Qui peut y accéder? Qu'arrive-t-il à la fin du contrat?
- **Des clauses contractuelles** qui interdisent toute utilisation secondaire et exigent la suppression et l'avis d'atteinte.

## En cours d'utilisation

- **Informez les patients**, et en Colombie-Britannique ne vous fiez pas au consentement implicite pour l'enregistrement. Offrez un moyen de refuser sans que cela touche les soins.
- **Révision par le clinicien.** Chaque note rédigée par l'IA doit être révisée et corrigée avant d'être versée au dossier. Surveillez les omissions, les constats inventés et les propos attribués à la mauvaise personne.
- **Contrôlez les invitations.** Un incident survenu en Ontario en 2024, au cours duquel le scribe IA d'un ancien médecin s'est joint aux tournées virtuelles d'un hôpital et les a enregistrées, montre pourquoi l'accès aux liens de réunion et aux robots doit être géré.
- **Conservation.** Supprimez les enregistrements et les transcriptions une fois la note finalisée, sauf s'il existe une raison légale de les conserver.
- **Surveillez la qualité** et l'équité : l'exactitude peut varier selon les accents, les langues et les différences de parole.
"""),
"/healthcare/research-ethics-tcps2/": dict(title="L'éthique de la recherche et l'IA en santé (EPTC 2)",
summary="Quand le travail sur l'IA avec des données de santé constitue de la recherche, ce que demanderont les comités d'éthique de la recherche au Canada, et comment s'applique la souveraineté des données autochtones.",
body="""
Concevoir ou valider des modèles d'IA à partir de données de patients relève souvent de la **recherche**, et au Canada la recherche avec des êtres humains menée dans des établissements financés par les IRSC, le CRSNG ou le CRSH suit l'**Énoncé de politique des trois conseils : Éthique de la recherche avec des êtres humains (EPTC 2)**.

## Ce que demandera un comité d'éthique de la recherche (CER)

- **Consentement ou dispense.** L'utilisation secondaire de données identificatoires exige généralement le consentement, à moins que le CER n'approuve une modification ou une dispense parce que le consentement est impossible à obtenir en pratique et que la vie privée est protégée.
- **Caractère identificatoire.** La façon dont les données sont dépersonnalisées, le risque de réidentification (plus élevé avec des données cliniques riches et des couplages) et qui détient les clés.
- **Mesures de protection de la vie privée** conformes au droit de la protection des renseignements sur la santé, comme les dispositions de la LPRPS sur la recherche.
- **Avantages et préjudices** pour les participants et pour des groupes, y compris le risque qu'un modèle biaisé cause du tort à une communauté.
- **Commercialisation** et partage de données avec des partenaires de l'industrie.

## Les données autochtones

Le chapitre 9 de l'EPTC 2 fixe des exigences pour la recherche impliquant les Premières Nations, les Inuit et les Métis, y compris la mobilisation des communautés. De nombreuses communautés invoquent aussi les **principes de PCAP® des Premières Nations** (propriété, contrôle, accès et possession). Les projets d'IA qui utilisent des données sur les peuples autochtones devraient mobiliser les communautés tôt et respecter ces principes.
"""),
"/healthcare/fda-ai-enabled-devices/": dict(title="La surveillance par la FDA des dispositifs médicaux intégrant l'IA",
summary="Comment la FDA examine les logiciels de dispositifs intégrant l'IA, les principales voies d'autorisation et les lignes directrices qui encadrent les demandes.",
body="""
Le Center for Devices and Radiological Health (CDRH) de la FDA réglemente les **dispositifs médicaux**, y compris les fonctions logicielles de dispositifs intégrant l'IA, en vertu de la Federal Food, Drug, and Cosmetic Act. La FDA a clairement indiqué qu'elle ne réglemente pas l'IA en tant que telle.

## Voies d'autorisation

- **510(k) :** équivalence substantielle avec un dispositif de référence légalement commercialisé. La plupart des dispositifs d'IA ont jusqu'ici été autorisés de cette façon.
- **De Novo :** pour les dispositifs nouveaux à risque faible ou modéré sans dispositif de référence.
- **Approbation préalable à la mise en marché (PMA) :** pour les dispositifs à risque élevé (classe III).

La FDA tient une **liste publique des dispositifs intégrant l'IA** autorisés à la commercialisation, qui en compte désormais bien plus d'un millier, la plupart en radiologie.

## Principales lignes directrices

- **Plans de contrôle des changements prédéterminés** pour les logiciels de dispositifs intégrant l'IA, lignes directrices définitives de décembre 2024. Voir les [PCCP de la FDA](/healthcare/fda-pccp/).
- **AI-enabled device software functions: lifecycle management and marketing submission recommendations**, une ébauche publiée en janvier 2025 qui précise le contenu attendu d'une demande (description du dispositif, données, développement du modèle, validation de la performance, biais, transparence, cybersécurité, surveillance après la mise en marché). Vérifiez son statut actuel sur le site de la FDA.
- Lignes directrices sur les **logiciels d'aide à la décision clinique**. Voir l'[aide à la décision clinique](/healthcare/fda-cds-software/).
- **IA générative.** Un document de réflexion de 2026 explore la façon d'évaluer les dispositifs intégrant l'IA générative. Voir notre [note de veille](/watch/fda-genai-discussion-paper/).

Le programme Q-Submission permet aux fabricants d'obtenir l'avis de la FDA avant de déposer leur demande.
"""),
"/healthcare/fda-pccp/": dict(title="Les plans de contrôle des changements prédéterminés de la FDA pour l'IA",
summary="Les lignes directrices définitives de 2024 de la FDA sur l'autorisation préalable des changements planifiés aux modèles d'IA.",
body="""
En décembre 2024, la FDA a publié la version définitive de *Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions*. Le pouvoir d'autoriser des PCCP découle de la Food and Drug Omnibus Reform Act de 2022.

## Trois composantes

1. **Description des modifications :** les changements précis prévus, comme un nouvel entraînement avec de nouvelles données ou l'amélioration de la performance pour une sous-population.
2. **Protocole de modification :** les méthodes de gestion des données, de réentraînement, d'évaluation de la performance et de mise à jour, avec les critères d'acceptation et la façon dont les utilisateurs seront informés.
3. **Évaluation de l'impact :** les avantages et les risques de chaque changement, y compris les effets cumulatifs, et la façon dont les risques sont atténués.

Une modification mise en œuvre conformément à un PCCP autorisé n'exige pas de nouvelle demande de mise en marché. Les changements qui en sortent, oui.

## Conseils de conception

- Gardez les modifications **délimitées et précises**; les plans vagues suscitent des questions.
- Reliez les critères d'acceptation à des mesures **significatives sur le plan clinique**, par sous-groupe.
- Planifiez la **communication aux utilisateurs** pour chaque mise à jour (étiquetage, notes de version).
- Harmonisez avec le [PCCP](/healthcare/health-canada-pccp/) canadien pour réutiliser le travail.
"""),
}
