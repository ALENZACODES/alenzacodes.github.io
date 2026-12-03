# Traductions françaises, lot 2 : carrières (page d'accueil et 15 postes)

SECTIONS = {
"/careers/": dict(
title="Carrières",
summary="Joignez-vous à ALENZA CODES : postes ouverts en recherche sur l'IA, en assurance, en ingénierie, en accessibilité, en partenariats avec le secteur public et en opérations. Télétravail partout au Canada, port d'attache à Toronto.",
groups={"Research & Development": "Recherche et développement", "Expert Services": "Services d'experts", "Engineering": "Ingénierie",
        "Sales & Partnerships": "Ventes et partenariats", "Operations": "Opérations", "Students and fellowships": "Étudiants et bourses de recherche"},
intro="""
Nous bâtissons une petite équipe d'expérience qui rend l'IA responsable : des chercheurs, des testeurs, des ingénieurs et des personnes qui connaissent le fonctionnement des institutions publiques. Nous mettons l'IA à l'essai pour qu'elle fonctionne pour tout le monde, y compris les personnes en situation de handicap, et nous publions nos méthodes ouvertement.

**Notre façon d'embaucher**

- **Télétravail d'abord**, partout au Canada, avec un port d'attache à Toronto. Certains postes peuvent convenir à des candidats aux États-Unis.
- **Temps plein ou contrat**, selon ce qu'indique chaque offre. Certains postes s'ouvrent à mesure que des contrats avec des clients et des gouvernements sont confirmés; nous vous indiquerons le statut et la date d'entrée en fonction de chaque poste dès le premier appel.
- **Aucun tri par IA.** Une personne lit chaque candidature. Nous n'utilisons pas d'outils d'IA pour trier, évaluer ou classer les candidats.
- **Processus accessible.** Dites-nous à toute étape de quelles mesures d'adaptation vous avez besoin; nous les fournirons.
- **La rémunération** est communiquée dès le premier appel, avant que vous investissiez du temps dans des entrevues.

Nous accueillons les candidatures de personnes de tous horizons, et particulièrement de personnes ayant une expérience vécue du handicap. Pour postuler, écrivez à [john@alenza.dev](mailto:john@alenza.dev?subject=Application) en indiquant le titre du poste dans l'objet, avec votre CV et quelques lignes expliquant pourquoi le poste vous intéresse. Des liens vers des travaux publics (code, articles, textes) sont plus utiles qu'une lettre de présentation.
"""),
}

DEPT = {"Research & Development": "Recherche et développement", "Expert Services": "Services d'experts", "Engineering": "Ingénierie",
        "Sales & Partnerships": "Ventes et partenariats", "Operations": "Opérations", "Students and fellowships": "Étudiants et bourses de recherche"}
TP = "Temps plein"
TC = "Temps plein ou contrat"

def JF(slug, title_en, title, dept, kind, summary, about, do, bring, nice=None):
    body = f"""
| Service | Lieu | Type |
|---|---|---|
| {DEPT[dept]} | Télétravail (Canada) · Toronto (Ontario) | {kind} |

## Le poste

{about}

## Ce que vous ferez

{chr(10).join('- ' + x for x in do)}

## Ce que vous apportez

{chr(10).join('- ' + x for x in bring)}
""" + (f"""
## Atouts

{chr(10).join('- ' + x for x in nice)}
""" if nice else "") + f"""
## Pour postuler

Écrivez à [john@alenza.dev](mailto:john@alenza.dev?subject={title_en.replace(' ', '%20')}) en indiquant « {title} » dans l'objet, avec votre CV et des liens vers vos travaux pertinents. Voir [notre façon d'embaucher](/careers/).
"""
    return f"/careers/{slug}/", dict(title=title, summary=summary, body=body)

PAGES = dict([
JF("ai-assurance-research-scientist", "AI Assurance Research Scientist", "Chercheuse ou chercheur scientifique en assurance de l'IA", "Research & Development", TP,
  "Concevoir des méthodes d'évaluation qui rendent les défaillances de l'IA mesurables et reproductibles.",
  "Vous ferez progresser la science derrière notre [méthode ouverte](/method/) : comment mettre à l'essai l'IA générative et prédictive pour repérer les réponses non fondées, les fuites de données, le traitement inégal et les défauts d'accessibilité, de façon que d'autres puissent reproduire les essais.",
  ["Concevoir et valider des protocoles d'évaluation et des jeux d'essai pour les applications fondées sur des grands modèles de langage et pour les agents", "Étudier la fiabilité des correcteurs automatisés et de la révision humaine", "Publier ouvertement les méthodes et contribuer aux discussions sur les normes", "Transformer la recherche en outils que nos évaluateurs utilisent chaque semaine"],
  ["Diplôme d'études supérieures ou expérience de recherche équivalente en apprentissage automatique, en traitement du langage naturel, en interaction humain-machine ou en statistique", "Expérience concrète de l'évaluation de modèles de langage", "Rédaction claire pour des lecteurs non spécialistes"],
  ["Publications dans des lieux comme NeurIPS, ACL ou FAccT", "Expérience avec Inspect, lm-evaluation-harness ou un outil semblable"]),
JF("senior-ml-evaluation-engineer", "Senior ML Evaluation Engineer", "Ingénieure ou ingénieur principal en évaluation de l'apprentissage automatique", "Research & Development", TP,
  "Construire les bancs d'essai, les chaînes de traitement et les dossiers de preuves derrière chaque évaluation.",
  "Vous construirez l'ossature technique de nos évaluations : des essais reproductibles sur les systèmes des clients, le suivi des versions, la journalisation et les [dossiers de preuves](/method/evidence-standard/) en formats ouverts que nous remettons.",
  ["Construire et maintenir des bancs d'évaluation pour divers fournisseurs de modèles et des modèles locaux", "Automatiser les nouvelles mises à l'essai des mandats de surveillance continue", "Intégrer des outils libres comme Inspect, promptfoo et garak", "Renforcer le traitement des données dans les environnements sensibles des clients"],
  ["Solide maîtrise de Python et des pratiques de génie logiciel", "Expérience du déploiement ou de l'évaluation de systèmes d'apprentissage automatique en production", "Souci de la reproductibilité et de la documentation"],
  ["Expérience des charges de travail GPU sur AMD ROCm ou une plateforme semblable", "Expérience en ingénierie de la sécurité"]),
JF("accessibility-research-lead", "Accessibility Research Lead (AI)", "Responsable de la recherche en accessibilité (IA)", "Research & Development", TP,
  "Diriger nos travaux visant à savoir si les systèmes d'IA servent bien les personnes en situation de handicap.",
  "Vous façonnerez notre [assurance d'accessibilité](/services/accessibility-assurance/) : la conception d'essais pour les technologies d'assistance, les différences de parole et le langage clair, et la recherche auprès de personnes ayant une expérience vécue du handicap.",
  ["Concevoir des protocoles d'essai d'accessibilité pour les agents conversationnels, les outils vocaux et les formulaires pilotés par l'IA", "Mener une recherche inclusive auprès de participants en situation de handicap, rémunérés équitablement", "Traduire les WCAG, la Loi canadienne sur l'accessibilité et la LAPHO en critères d'essai pour l'IA", "Contribuer aux consultations publiques et à la recherche"],
  ["Expertise approfondie en accessibilité numérique et en technologies d'assistance", "Expérience de la recherche menée avec des personnes en situation de handicap", "Capacité d'expliquer les constats aux ingénieurs comme aux dirigeants"],
  ["Expérience vécue du handicap", "Titre professionnel reconnu en accessibilité"]),
JF("health-ai-policy-researcher", "Health AI Policy Researcher", "Chercheuse ou chercheur en politiques de l'IA en santé", "Research & Development", TC,
  "Garder exactes nos ressources sur l'IA en santé et les transformer en cartographies de conformité prêtes pour les clients.",
  "Vous serez responsable de notre bibliothèque sur l'[IA en santé](/healthcare/) et appuierez l'évaluation d'IA cliniques et administratives en santé au regard des règles de Santé Canada, de la LPRPS (PHIPA), de la FDA et de l'Union européenne.",
  ["Suivre l'évolution réglementaire chez les organismes de réglementation de la santé et les commissaires à la protection de la vie privée", "Rédiger et mettre à jour des pages sourcées", "Bâtir des cartographies de conformité pour les évaluations d'IA en santé", "Appuyer la validation clinique et l'examen des scribes IA"],
  ["Formation en droit de la santé, en politiques de santé, en affaires réglementaires ou en informatique de la santé", "Rédaction précise, fondée sur les sources"],
  ["Expérience des demandes d'homologation d'instruments médicaux ou des évaluations des facteurs relatifs à la vie privée en santé"]),
JF("ai-assessment-lead", "AI Assessment Lead", "Responsable des évaluations de l'IA", "Expert Services", TP,
  "Diriger les évaluations pour les clients, de l'appel de cadrage à l'atelier sur les constats.",
  "Vous dirigerez nos [évaluations d'un système](/services/single-system-assessment/) : cadrage avec les clients, conduite des essais, rédaction de constats appuyés par des preuves et animation des ateliers de correction.",
  ["Cadrer les mandats et confirmer les accès et les critères d'acceptation", "Diriger des évaluations d'impact alignées sur l'EIA, l'analyse d'impact sur les droits fondamentaux et ISO/IEC 42005", "Rédiger des constats reproductibles, classés par priorité et utiles à l'action", "Présenter aux équipes techniques et aux dirigeants"],
  ["Expérience en conseil en gouvernance de l'IA, en audit, en gestion des risques, en protection de la vie privée ou en sécurité", "Aisance autant avec les essais techniques qu'avec les échanges au niveau du conseil d'administration"],
  ["Connaissance de la Directive sur la prise de décisions automatisée du Canada", "Titres IAPP AIGP, CIPP/C ou équivalents"]),
JF("llm-red-team-specialist", "LLM Red Team Specialist", "Spécialiste en équipe rouge (grands modèles de langage)", "Expert Services", TC,
  "Trouver les défaillances avant les utilisateurs et les attaquants.",
  "Vous concevrez et mènerez des essais adverses sur des systèmes d'IA générative : injection de consignes, extraction de données confidentielles, contenu préjudiciable et mauvais usage d'agents.",
  ["Planifier et réaliser des exercices d'essais adverses selon des règles d'engagement convenues", "Rédiger des cas de défaillance reproductibles et des mesures d'atténuation proposées", "Tenir à jour notre bibliothèque de schémas d'attaque, arrimée à l'OWASP et à MITRE ATLAS"],
  ["Expérience concrète en sécurité offensive ou en contournement de grands modèles de langage", "Rigueur dans la documentation"],
  ["Résultats en compétitions CTF ou en programmes de primes aux bogues", "Maîtrise du français pour les essais bilingues"]),
JF("delivery-manager", "Delivery Manager", "Gestionnaire de la prestation", "Expert Services", TP,
  "Veiller à ce que chaque mandat respecte sa portée et ses délais et soit bien documenté.",
  "Vous gérerez le volet opérationnel du travail auprès des clients : plans, accès, calendriers, risques et transfert.",
  ["Coordonner les évaluations et les mandats de surveillance continue", "Gérer les accès des clients, le traitement des données et les exigences de sécurité", "Suivre les livrables, l'acceptation et les jalons de facturation"],
  ["Expérience en gestion de projets ou de prestation en conseil, en TI ou dans le secteur public", "Communication calme et claire"],
  ["Expérience de la réalisation de contrats fédéraux ou provinciaux"]),
JF("full-stack-engineer", "Full-Stack Engineer", "Développeuse ou développeur full-stack", "Engineering", TP,
  "Construire les outils destinés aux clients derrière nos évaluations, nos rapports et notre bibliothèque publique.",
  "Vous construirez les logiciels qui livrent notre travail : des portails clients sécurisés pour les dossiers de preuves, des rapports interactifs, ainsi que la recherche et les pages de données de ce site.",
  ["Construire des applications Web accessibles et sécurisées", "Transformer les résultats d'évaluation en rapports interactifs clairs", "Écrire des tests et de la documentation"],
  ["Solide maîtrise de JavaScript ou de TypeScript et des technologies Web actuelles", "Engagement envers l'accessibilité (WCAG 2.2 AA) comme point de départ"],
  ["Expérience en technologies civiques ou en données ouvertes"]),
JF("data-engineer-public-sector", "Data Engineer, Public-Sector Data", "Ingénieure ou ingénieur de données, données du secteur public", "Engineering", TC,
  "Transformer les données gouvernementales, les appels d'offres et les flux réglementaires en information publique fiable.",
  "Vous développerez les chaînes de traitement derrière la [Veille des appels d'offres](/procurement/tender-watch/) et les [Dernières nouvelles des sources officielles](/watch/latest/), ainsi que des produits de données pour les clients.",
  ["Construire des collecteurs robustes pour les flux officiels et les portails de données ouvertes", "Modéliser et valider des jeux de données du secteur public", "Surveiller la qualité et la provenance des données"],
  ["Python et SQL", "Expérience des données publiques réelles et désordonnées"],
  ["Expérience des données ouvertes du gouvernement du Canada"]),
JF("public-sector-partnerships-lead", "Public Sector Partnerships Lead", "Responsable des partenariats avec le secteur public", "Sales & Partnerships", TP,
  "Aider les organismes fédéraux, provinciaux et municipaux à adopter une IA qu'ils peuvent justifier.",
  "Vous bâtirez des relations avec les institutions publiques et les partenaires, et dirigerez notre réponse aux occasions repérées par la Veille des appels d'offres, Solutions innovatrices Canada et les listes de fournisseurs.",
  ["Repérer et qualifier les occasions dans le secteur public", "Diriger des appels exploratoires centrés sur de vraies décisions et de vraies échéances", "Coordonner les partenaires et les ententes de sous-traitance"],
  ["Expérience de la vente ou du conseil dans le secteur public canadien", "Compréhension des modes d'approvisionnement légaux"],
  ["Bilinguisme anglais-français"]),
JF("proposal-and-bid-manager", "Proposal and Bid Manager", "Gestionnaire des propositions et des soumissions", "Sales & Partnerships", TC,
  "Transformer les appels d'offres en propositions conformes et convaincantes.",
  "Vous gérerez les soumissions de la première lecture au dépôt : grilles de conformité, preuves, données de prix et échéances.",
  ["Associer chaque exigence obligatoire à une preuve", "Coordonner rédacteurs, réviseurs et établissement des prix", "Suivre les modifications, les questions-réponses et les règles de dépôt"],
  ["Expérience éprouvée de la gestion de propositions gouvernementales", "Souci exceptionnel du détail"],
  ["Expérience des demandes à Solutions innovatrices Canada, à SPAC ou au programme SBIR"]),
JF("healthcare-partnerships-manager", "Healthcare Partnerships Manager", "Gestionnaire des partenariats en santé", "Sales & Partnerships", TC,
  "Offrir aux hôpitaux, aux cliniques et aux entreprises de technologies de la santé une évaluation de l'IA fondée sur des preuves.",
  "Vous travaillerez avec des organisations de santé qui adoptent des scribes IA, de l'aide à la décision et des outils destinés aux patients, ainsi qu'avec des fournisseurs qui se préparent pour les organismes de réglementation.",
  ["Développer des relations avec des hôpitaux, des organismes de santé et des entreprises de technologies de la santé", "Adapter les offres aux exigences d'approvisionnement et de protection de la vie privée"],
  ["Expérience en technologies de la santé, en administration du système de santé ou en vente dans le secteur de la santé"]),
JF("operations-and-finance-coordinator", "Operations and Finance Coordinator", "Coordonnatrice ou coordonnateur des opérations et des finances", "Operations", TC,
  "Assurer le bon fonctionnement du studio à mesure qu'il grandit.",
  "Vous prendrez en charge l'ossature opérationnelle : contrats, facturation, inscriptions comme fournisseur, assurances et registres de conformité.",
  ["Tenir à jour les inscriptions comme fournisseur et les documents d'approvisionnement", "Assurer la facturation, les comptes fournisseurs et la tenue de livres de base", "Coordonner la logistique d'embauche et l'accueil des nouvelles personnes"],
  ["Expérience des opérations ou de l'administration financière dans une petite entreprise"],
  ["Expérience de l'inscription comme fournisseur du gouvernement"]),
JF("research-co-op-students", "Research Co-op and Internship Students", "Stagiaires et étudiants en alternance travail-études, recherche", "Students and fellowships", "Stage coop (rémunéré)",
  "Des stages rémunérés en alternance travail-études pour les étudiants en informatique, en science des données, en politiques publiques, en droit et en accessibilité.",
  "Travaillez sur de vraies évaluations et sur la bibliothèque de recherche, avec un mentorat direct.",
  ["Contribuer aux jeux d'essai et aux pages de recherche", "Présenter votre travail à l'équipe à la fin de votre stage"],
  ["Inscription à un programme universitaire ou collégial comportant un stage ou une alternance travail-études"],
  ["Intérêt pour la responsabilité de l'IA, l'accessibilité ou les politiques publiques"]),
JF("visiting-research-fellow", "Visiting Research Fellow (AI accountability)", "Chercheuse ou chercheur invité (responsabilité de l'IA)", "Students and fellowships", "Bourse de recherche (temps partiel)",
  "Une bourse de recherche à temps partiel pour les chercheurs qui veulent transformer leurs travaux sur la responsabilité de l'IA en outils ou en orientations publics.",
  "Les boursiers apportent un projet, comme une méthode d'évaluation, l'audit d'un jeu de données ou une analyse de politiques, et nous les aidons à en faire quelque chose d'utile pour les praticiens, publié ouvertement avec mention des auteurs.",
  ["Diriger un projet défini et publiable pendant une période convenue", "Collaborer avec nos évaluateurs et nos ingénieurs"],
  ["Un parcours actif de recherche ou de pratique lié à la responsabilité de l'IA"]),
])
