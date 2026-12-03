# Traductions françaises, lot 15 : chercheurs

SECTIONS = {
"/researchers/": dict(
title="Chercheurs",
summary="Les profils des chercheurs dont les travaux ont bâti l'IA moderne et façonné la manière dont nous la tenons responsable, avec un accent sur le Canada.",
groups={"Foundations of modern AI": "Les fondements de l'IA moderne", "Accountability, safety and ethics": "Responsabilité, sécurité et éthique", "Health and science": "Santé et sciences", "Builders": "Bâtisseurs"},
intro="""
Ces profils portent sur **les travaux publiés et leur influence**, qui sont stables et vérifiables. Les fonctions et les affiliations changent souvent; chaque profil renvoie donc à une biographie publique pour les détails à jour. Le choix des personnes est éditorial et n'implique aucune approbation ni aucune relation avec ALENZA CODES. Nous n'utilisons pas de photos des personnes présentées.

Le rôle démesuré du Canada n'est pas un hasard : des décennies de financement public de la recherche par l'intermédiaire du CIFAR, et des instituts à Toronto, à Montréal et à Edmonton, ont formé bon nombre des chefs de file du domaine.
"""),
}

PAGES = {
"/researchers/geoffrey-hinton/": dict(title="Geoffrey Hinton",
summary="Pionnier des réseaux de neurones à l'Université de Toronto; prix Turing (2018) et prix Nobel de physique (2024).",
body="""
**Connu pour :** avoir fait fonctionner les réseaux de neurones profonds.

- Coauteur, avec David Rumelhart et Ronald Williams, de l'article de 1986 qui a popularisé la **rétropropagation** pour l'entraînement des réseaux multicouches.
- A conçu les **machines de Boltzmann** puis, dans les années 2000, les **réseaux de croyance profonds**, qui ont ravivé l'intérêt pour l'apprentissage profond.
- A dirigé **AlexNet** (Krizhevsky, Sutskever et Hinton, 2012) à l'Université de Toronto, dont la victoire au concours ImageNet a lancé l'ère de l'apprentissage profond.
- A partagé le **prix Turing de l'ACM** de 2018 avec Yoshua Bengio et Yann LeCun, et le **prix Nobel de physique** de 2024 avec John Hopfield pour des découvertes fondamentales qui ont rendu possible l'apprentissage automatique au moyen de réseaux de neurones artificiels.

**Pourquoi il compte pour la gouvernance :** En 2023, il a quitté Google pour pouvoir parler librement des risques de l'IA, de la désinformation et des pertes d'emplois à la perte de contrôle humain, et il est devenu l'une des voix les plus en vue en faveur de la recherche sur la sécurité et de la réglementation.
"""),
"/researchers/yoshua-bengio/": dict(title="Yoshua Bengio",
summary="Fondateur de Mila à Montréal, lauréat du prix Turing et président du Rapport international sur la sécurité de l'IA.",
body="""
**Connu pour :** l'apprentissage profond appliqué au langage et aux séquences, et son leadership en matière de sécurité de l'IA.

- Son **modèle de langage probabiliste neuronal** de 2003 a introduit les plongements lexicaux appris pour la modélisation du langage, un ancêtre des grands modèles de langage actuels.
- Les travaux de son laboratoire en 2014 avec Dzmitry Bahdanau et Kyunghyun Cho ont introduit le **mécanisme d'attention** pour la traduction automatique neuronale, une étape clé vers le Transformer.
- Coauteur de l'article original sur les **réseaux antagonistes génératifs** (Goodfellow et al., 2014).
- A fondé **Mila**, l'Institut québécois d'intelligence artificielle, et partagé le prix Turing de 2018.

**Pourquoi il compte pour la gouvernance :** Il préside le [Rapport international sur la sécurité de l'IA](/frameworks/international-ai-safety-report/), a contribué à la Déclaration de Montréal pour un développement responsable de l'IA (2018) et a lancé en 2025 **LoiZéro (LawZero)**, un organisme sans but lucratif qui travaille sur une IA sûre dès la conception. Il est l'un des informaticiens les plus cités au monde.
"""),
"/researchers/yann-lecun/": dict(title="Yann LeCun",
summary="Inventeur des réseaux de neurones convolutifs et lauréat du prix Turing, connu pour sa défense des modèles d'IA ouverts.",
body="""
**Connu pour :** les réseaux de neurones convolutifs (CNN).

- Aux Bell Labs, à la fin des années 1980 et dans les années 1990, il a conçu des **réseaux convolutifs** entraînés par rétropropagation, dont **LeNet**, utilisé pour lire les chiffres manuscrits sur les chèques.
- Les réseaux convolutifs sont devenus le fondement de la vision par ordinateur moderne.
- Professeur à l'Université de New York; directeur fondateur du laboratoire Fundamental AI Research (FAIR) de Meta, puis scientifique en chef de l'IA chez Meta.
- A partagé le prix Turing de 2018 avec Hinton et Bengio.

**Pourquoi il compte pour la gouvernance :** Défenseur de premier plan des **modèles d'IA libres** et sceptique quant aux risques existentiels à court terme, il soutient que les modèles de langage actuels ne comprennent pas le monde physique. À la fin de 2025, il a annoncé son départ de Meta pour fonder une jeune pousse consacrée aux « modèles du monde ». Ses positions font utilement contrepoids dans des débats de politiques dominés par le cadrage du risque.
"""),
"/researchers/richard-sutton/": dict(title="Richard Sutton",
summary="Fondateur de l'apprentissage par renforcement moderne, établi en Alberta; prix Turing 2024 avec Andrew Barto.",
body="""
**Connu pour :** l'apprentissage par renforcement.

- A conçu l'**apprentissage par différence temporelle** (1988), une méthode centrale par laquelle des agents apprennent à prédire les récompenses futures.
- Coauteur, avec Andrew Barto, du manuel de référence *Reinforcement Learning: An Introduction* (1998; deuxième édition 2018).
- Professeur à l'Université de l'Alberta et figure de proue d'**Amii**, l'Alberta Machine Intelligence Institute.
- A reçu le **prix Turing de l'ACM de 2024** avec Barto pour avoir élaboré les fondements conceptuels et algorithmiques de l'apprentissage par renforcement.

Son essai de 2019, **« The Bitter Lesson »**, soutient que les méthodes générales qui croissent avec la puissance de calcul l'emportent sur les approches fondées sur le savoir humain, un argument souvent cité pour expliquer le succès des grands modèles. L'apprentissage par renforcement à partir de rétroaction humaine, utilisé pour aligner les agents conversationnels actuels, s'appuie sur ce domaine.
"""),
"/researchers/andrew-barto/": dict(title="Andrew Barto",
summary="Cofondateur de l'apprentissage par renforcement comme domaine et colauréat du prix Turing de 2024.",
body="""
**Connu pour :** l'apprentissage par renforcement.

Professeur émérite à l'Université du Massachusetts à Amherst, Barto a travaillé avec [Richard Sutton](/researchers/richard-sutton/), alors son étudiant, dès la fin des années 1970 sur les idées qui sont devenues l'apprentissage par renforcement moderne, dont les méthodes acteur-critique et l'apprentissage par différence temporelle. Leur manuel demeure la référence du domaine. Ils ont partagé le **prix Turing de l'ACM de 2024**.

L'apprentissage par renforcement sous-tend aujourd'hui des systèmes de jeu comme AlphaGo, la robotique et l'ajustement des modèles de langage à partir de rétroaction humaine.
"""),
"/researchers/fei-fei-li/": dict(title="Fei-Fei Li",
summary="Créatrice d'ImageNet et codirectrice de l'Institute for Human-Centered AI de Stanford.",
body="""
**Connue pour :** ImageNet et l'IA centrée sur l'humain.

- A dirigé la création d'**ImageNet** (2009), un jeu de données de millions d'images étiquetées dont le concours annuel a déclenché la percée de l'apprentissage profond en vision par ordinateur.
- A cofondé le **Stanford Institute for Human-Centered Artificial Intelligence (HAI)**, qui publie l'AI Index annuel.
- A cofondé **AI4ALL**, qui travaille à élargir la participation à l'IA.
- A cofondé en 2024 **World Labs**, axée sur « l'intelligence spatiale ».
- Autrice des mémoires *The Worlds I See* (2023).

**Pourquoi elle compte pour la gouvernance :** Elle a plaidé pour l'investissement public dans la capacité de recherche en IA, dont une ressource nationale de recherche en IA aux États-Unis, et pour que le bien-être humain reste au cœur de la conception de l'IA.
"""),
"/researchers/ilya-sutskever/": dict(title="Ilya Sutskever",
summary="Formé à l'Université de Toronto, coauteur d'AlexNet, cofondateur d'OpenAI et fondateur de Safe Superintelligence.",
body="""
**Connu pour :** la mise à l'échelle de l'apprentissage profond.

- Coauteur d'**AlexNet** (2012) alors qu'il était doctorant sous la direction de Geoffrey Hinton à l'Université de Toronto.
- Coauteur de l'article sur l'apprentissage **séquence à séquence** (2014), qui a transformé la traduction automatique.
- A cofondé **OpenAI** en 2015 et en a été le scientifique en chef, contribuant à la série GPT.
- A cofondé en 2024 **Safe Superintelligence Inc.**, une entreprise consacrée uniquement à la construction d'une superintelligence sûre.

Il illustre la lignée de recherche torontoise qui a façonné les laboratoires de pointe d'aujourd'hui.
"""),
"/researchers/timnit-gebru/": dict(title="Timnit Gebru",
summary="Informaticienne dont les recherches sur la documentation des jeux de données, les biais de l'analyse faciale et les grands modèles de langage ont transformé l'éthique de l'IA.",
body="""
**Connue pour :** documenter les préjudices de l'IA et la façon de les prévenir.

- Coautrice de **Gender Shades** (2018) avec Joy Buolamwini, qui a montré que les systèmes commerciaux d'analyse faciale étaient les moins performants pour les femmes à la peau foncée.
- Autrice principale de **Datasheets for Datasets** (2018), qui propose une documentation normalisée des données d'entraînement, devenue pratique courante.
- Coautrice de **« On the Dangers of Stochastic Parrots »** (2021) sur les risques de modèles de langage toujours plus grands; son départ de Google autour de cet article a attiré l'attention mondiale.
- A fondé le **Distributed AI Research Institute (DAIR)** en 2021 et cofondé Black in AI.

Les fiches techniques de jeux de données sont l'ancêtre direct de la [documentation](/glossary/datasheets-for-datasets/) qu'exigent aujourd'hui les organismes de réglementation.
"""),
"/researchers/joy-buolamwini/": dict(title="Joy Buolamwini",
summary="Fondatrice de l'Algorithmic Justice League, dont l'audit Gender Shades a mis au jour les biais de l'analyse faciale.",
body="""
**Connue pour :** l'audit algorithmique de la reconnaissance faciale.

- Sa recherche au MIT Media Lab, **Gender Shades** (2018, avec Timnit Gebru), a mesuré les taux d'erreur de systèmes commerciaux de classification du genre selon le type de peau et le genre, constatant des erreurs beaucoup plus fréquentes pour les femmes à la peau foncée.
- Des audits de suivi ont montré que les fournisseurs se sont améliorés après la divulgation publique, une première preuve que les audits externes changent les comportements.
- A fondé l'**Algorithmic Justice League**, qui allie recherche, art et défense des droits.
- Autrice d'*Unmasking AI* (2023); présentée dans le documentaire *Coded Bias*.

Ses travaux ont influencé les moratoires sur l'utilisation de la reconnaissance faciale par la police et les attentes en matière d'essais de biais dans les lois actuelles.
"""),
"/researchers/margaret-mitchell/": dict(title="Margaret Mitchell",
summary="Autrice principale des fiches de modèle (model cards), le format de référence pour documenter les modèles d'apprentissage automatique.",
body="""
**Connue pour :** la documentation des modèles et la pratique éthique de l'IA.

- Autrice principale de **« Model Cards for Model Reporting »** (2019), qui propose de courts documents décrivant l'usage prévu d'un modèle, sa performance selon les groupes et ses limites. Les [fiches de modèle](/glossary/model-card/) sont maintenant la norme sur des plateformes comme Hugging Face et sont citées dans la réglementation.
- A cofondé et codirigé l'équipe Ethical AI de Google, puis s'est jointe à Hugging Face comme scientifique en chef de l'éthique.
- Coautrice de l'article « Stochastic Parrots » (2021).

Si vous avez lu une fiche de modèle, vous avez utilisé son travail.
"""),
"/researchers/kate-crawford/": dict(title="Kate Crawford",
summary="Chercheuse des dimensions matérielles et politiques de l'IA; autrice d'Atlas of AI et cofondatrice de l'AI Now Institute.",
body="""
**Connue pour :** avoir montré que l'IA est faite de minerais, de travail, de données et de pouvoir.

- A cofondé l'**AI Now Institute** en 2017 avec Meredith Whittaker pour étudier les répercussions sociales de l'IA.
- Son livre **Atlas of AI** (2021) retrace l'extraction qui sous-tend les systèmes d'IA : mines, énergie, étiquetage de données mal rémunéré et données prises sans consentement.
- Avec Trevor Paglen, a réalisé *Excavating AI*, une enquête sur les catégories des jeux d'images d'entraînement qui a contribué à la modification des catégories « personne » d'ImageNet.

Ses travaux élargissent la gouvernance au-delà de l'exactitude des modèles, au travail, à l'environnement et à la concentration du pouvoir.
"""),
"/researchers/stuart-russell/": dict(title="Stuart Russell",
summary="Coauteur du principal manuel d'IA et auteur de Human Compatible, sur la façon de garder l'IA alignée sur les préférences humaines.",
body="""
**Connu pour :** le manuel de référence et le « problème du contrôle ».

- Coauteur, avec Peter Norvig, d'**Artificial Intelligence: A Modern Approach**, le manuel d'IA le plus utilisé au monde.
- Professeur à l'Université de Californie à Berkeley; fondateur du **Center for Human-Compatible AI**.
- Son livre **Human Compatible** (2019) soutient que les systèmes d'IA devraient être incertains quant aux objectifs humains et les apprendre, plutôt qu'optimiser des buts fixes.
- Défenseur en vue de l'interdiction des armes létales autonomes.

Il a témoigné devant des assemblées législatives et conseillé des organisations internationales sur la sécurité de l'IA.
"""),
"/researchers/cynthia-dwork/": dict(title="Cynthia Dwork",
summary="Co-inventrice de la confidentialité différentielle et l'une des fondatrices de la théorie de l'équité algorithmique.",
body="""
**Connue pour :** une protection de la vie privée et une équité mathématiquement rigoureuses.

- Co-inventrice de la **confidentialité différentielle** (2006, avec Frank McSherry, Kobbi Nissim et Adam Smith), une définition qui limite l'influence que les données d'une seule personne peuvent avoir sur un résultat. Elle est utilisée par le Census Bureau des États-Unis et de grandes entreprises technologiques. Voir la [confidentialité différentielle](/glossary/differential-privacy/).
- Coautrice de **« Fairness Through Awareness »** (2012), un article fondateur sur l'équité individuelle en classification.
- Professeure à Harvard; lauréate du prix Gödel et de la National Medal of Science des États-Unis.

Ses travaux montrent que la vie privée et l'équité peuvent être définies avec précision et intégrées par conception, et pas seulement promises.
"""),
"/researchers/arvind-narayanan/": dict(title="Arvind Narayanan",
summary="Informaticien de Princeton et coauteur d'AI Snake Oil, sur la façon de distinguer les vraies capacités de l'IA du battage médiatique.",
body="""
**Connu pour :** ses recherches sur la désanonymisation et la démystification du battage autour de l'IA.

- Avec Vitaly Shmatikov, a montré en 2008 que des évaluations Netflix « anonymisées » pouvaient être **réidentifiées**, un jalon de la recherche sur la vie privée.
- Avec Sayash Kapoor, a écrit **AI Snake Oil** (2024), qui distingue l'IA qui fonctionne (certaines tâches génératives et de perception) de celle qui ne fonctionne pas (de nombreuses prétentions à prédire des résultats sociaux comme le rendement au travail ou le comportement criminel).
- Professeur à Princeton et directeur de son Center for Information Technology Policy.

Ses travaux sont un guide pratique pour l'approvisionnement : exigez la preuve qu'un outil prédictif prédit réellement.
"""),
"/researchers/rumman-chowdhury/": dict(title="Rumman Chowdhury",
summary="Pionnière de l'audit algorithmique appliqué et des essais adverses publics de l'IA générative.",
body="""
**Connue pour :** avoir fait passer l'éthique de l'IA à la pratique.

- A dirigé l'équipe **META** (Machine Learning Ethics, Transparency and Accountability) de Twitter, qui a publié un audit de son propre algorithme de recadrage d'images.
- A cofondé **Humane Intelligence**, un organisme sans but lucratif qui a organisé le vaste exercice public d'**essais adverses de l'IA générative** à DEF CON en 2023, avec l'appui de la Maison-Blanche et de grands laboratoires.
- A été envoyée scientifique des États-Unis pour l'IA.

Ses travaux ont popularisé les primes aux biais et les essais adverses publics comme outils de responsabilisation. Voir les [essais adverses](/glossary/red-teaming/).
"""),
"/researchers/abeba-birhane/": dict(title="Abeba Birhane",
summary="Spécialiste des sciences cognitives dont les audits de grands jeux de données d'entraînement ont mis au jour des contenus préjudiciables et non consensuels.",
body="""
**Connue pour :** l'audit des jeux de données qui sous-tendent l'IA.

- Avec Vinay Prabhu, a documenté des étiquettes et des images offensantes dans le jeu de données **80 Million Tiny Images** (2020), après quoi le MIT l'a retiré.
- A dirigé des audits de grands jeux de données image-texte extraits du Web montrant des contenus misogynes, pornographiques et racistes, et que ces contenus augmentent à mesure que les jeux de données grossissent.
- A fondé l'**AI Accountability Lab** au Trinity College de Dublin et a conseillé l'ONU sur l'IA.

Ses travaux fondent l'attente actuelle selon laquelle les données d'entraînement doivent être examinées pour leurs biais et leur légalité.
"""),
"/researchers/shakir-mohamed/": dict(title="Shakir Mohamed",
summary="Chercheur en apprentissage automatique et coauteur de Decolonial AI; cofondateur du Deep Learning Indaba.",
body="""
**Connu pour :** l'apprentissage automatique probabiliste et une IA mondiale et inclusive.

- Chercheur scientifique chez DeepMind, il travaille sur les modèles génératifs et l'inférence probabiliste.
- Coauteur de **« Decolonial AI »** (2020) avec Marie-Therese Png et William Isaac, qui applique la théorie décoloniale aux structures de pouvoir de l'IA.
- A cofondé le **Deep Learning Indaba** (2017), qui a bâti une grande communauté de l'apprentissage automatique partout en Afrique.

Ses travaux relient la recherche technique à la question de savoir qui l'IA sert.
"""),
"/researchers/sasha-luccioni/": dict(title="Sasha Luccioni",
summary="Chercheuse établie à Montréal qui mesure la consommation d'énergie et l'empreinte carbone des modèles d'IA.",
body="""
**Connue pour :** l'impact environnemental de l'IA.

- A dirigé les travaux d'estimation de l'**empreinte carbone de BLOOM**, un grand modèle de langage ouvert, sur l'ensemble de son cycle de vie (2022).
- Coautrice de **« Power Hungry Processing »** (2023), qui compare le coût énergétique des tâches d'IA et montre que les tâches génératives consomment beaucoup plus d'énergie que les modèles spécialisés.
- Travaille sur l'IA et le climat chez Hugging Face et a contribué à créer des outils de suivi des émissions de l'entraînement des modèles.

Ses recherches permettent aux organisations de traiter la consommation d'énergie comme un critère de gouvernance, au même titre que l'exactitude et l'équité.
"""),
"/researchers/demis-hassabis/": dict(title="Demis Hassabis",
summary="Cofondateur de DeepMind et lauréat du prix Nobel de chimie (2024) pour la prédiction de la structure des protéines par AlphaFold.",
body="""
**Connu pour :** AlphaGo et AlphaFold.

- A cofondé **DeepMind** en 2010 (acquise par Google en 2014; aujourd'hui Google DeepMind, qu'il dirige).
- **AlphaGo**, de DeepMind, a battu le champion du monde Lee Sedol au go en 2016.
- **AlphaFold** prédit la structure des protéines avec une grande exactitude; sa base de données de structures prédites est offerte gratuitement aux scientifiques.
- A partagé le **prix Nobel de chimie de 2024** avec John Jumper et David Baker.

AlphaFold est souvent cité comme preuve que l'IA peut apporter de grands bienfaits publics en science et en médecine.
"""),
"/researchers/john-jumper/": dict(title="John Jumper",
summary="A dirigé l'équipe d'AlphaFold; prix Nobel de chimie 2024.",
body="""
**Connu pour :** AlphaFold 2.

Jumper a dirigé l'équipe de DeepMind qui a mis au point **AlphaFold 2**, qui a résolu en 2020 le défi vieux de plusieurs décennies de la prédiction de la structure des protéines, avec une exactitude proche de celle des méthodes expérimentales lors de l'évaluation CASP14. L'article de 2021 paru dans *Nature* qui le décrit compte parmi les articles scientifiques les plus cités des dernières années. Il a partagé le **prix Nobel de chimie de 2024** avec Demis Hassabis et David Baker.
"""),
"/researchers/regina-barzilay/": dict(title="Regina Barzilay",
summary="Professeure au MIT qui applique l'apprentissage automatique à la prédiction du risque de cancer et à la découverte de médicaments.",
body="""
**Connue pour :** l'IA en oncologie et en chimie.

- S'est tournée vers l'IA médicale après son propre diagnostic de cancer du sein; a mis au point **Mirai**, un modèle d'apprentissage profond qui prédit le risque de cancer du sein à partir de mammographies, validé dans des hôpitaux de plusieurs pays.
- A codirigé, avec James Collins, les travaux qui ont utilisé l'apprentissage profond pour découvrir l'antibiotique **halicine** (2020).
- Professeure au MIT et responsable du corps professoral en IA de la Jameel Clinic pour l'apprentissage automatique en santé; boursière MacArthur (2017).

Ses travaux illustrent à la fois la promesse de l'IA clinique et l'importance de la [validation externe](/healthcare/clinical-validation/) auprès de populations diversifiées.
"""),
"/researchers/marzyeh-ghassemi/": dict(title="Marzyeh Ghassemi",
summary="Chercheuse au MIT sur l'équité et la robustesse de l'apprentissage automatique clinique; anciennement à l'Université de Toronto et à l'Institut Vecteur.",
body="""
**Connue pour :** montrer où l'IA en santé se trompe, et pour qui.

- Ses recherches montrent que les modèles cliniques peuvent reproduire et amplifier les biais présents dans les données de santé, que des modèles peuvent déduire des caractéristiques protégées comme l'origine ethnique déclarée à partir d'images médicales, et que des écarts d'équité peuvent apparaître lors du déploiement même quand l'exactitude globale semble bonne.
- Étudie la façon dont les cliniciens réagissent aux conseils de l'IA, y compris lorsque des recommandations biaisées mènent à de moins bonnes décisions.
- Professeure au MIT; auparavant à l'Université de Toronto et à l'Institut Vecteur, où elle était titulaire d'une chaire en IA Canada-CIFAR.

Ses travaux fondent les pratiques en matière de [biais et d'équité en santé](/healthcare/bias-and-health-equity/) qu'attendent aujourd'hui les organismes de réglementation.
"""),
"/researchers/daphne-koller/": dict(title="Daphne Koller",
summary="Pionnière de l'IA probabiliste, cofondatrice de Coursera et fondatrice de l'entreprise de découverte de médicaments insitro.",
body="""
**Connue pour :** les modèles graphiques probabilistes, l'apprentissage en ligne et l'apprentissage automatique appliqué à la biologie.

- Coautrice, avec Nir Friedman, de *Probabilistic Graphical Models* (2009), un ouvrage de référence.
- A cofondé **Coursera** (2012), qui a mis des cours universitaires, dont le cours d'apprentissage automatique d'Andrew Ng, à la portée de millions de personnes.
- A fondé **insitro** (2018), qui combine l'apprentissage automatique et la biologie pour découvrir des médicaments.
- Boursière MacArthur; membre de la National Academy of Engineering des États-Unis.
"""),
"/researchers/alan-aspuru-guzik/": dict(title="Alán Aspuru-Guzik",
summary="Chimiste de l'Université de Toronto à la tête de laboratoires autonomes pour la découverte de matériaux et de médicaments.",
body="""
**Connu pour :** l'IA en chimie et les laboratoires autonomes.

- Professeur de chimie et d'informatique à l'Université de Toronto et titulaire d'une chaire en IA Canada-CIFAR à l'Institut Vecteur.
- Dirige l'**Acceleration Consortium**, lancé en 2023 grâce à une importante subvention du Fonds d'excellence en recherche Apogée Canada, qui bâtit des **laboratoires autonomes** où l'IA planifie les expériences et des robots les réalisent.
- Coauteur des premiers travaux sur le **solveur quantique variationnel** (2014), un algorithme central en chimie quantique.

Ses travaux sont un exemple phare de la force de Toronto en IA appliquée aux sciences.
"""),
"/researchers/joelle-pineau/": dict(title="Joelle Pineau",
summary="Chercheuse de McGill et de Mila qui a défendu la reproductibilité en apprentissage automatique et dirigé le laboratoire FAIR de Meta.",
body="""
**Connue pour :** l'apprentissage par renforcement en santé et en robotique, et la reproductibilité.

- Professeure à l'Université McGill et membre principale de **Mila**.
- A introduit la **liste de contrôle de la reproductibilité en apprentissage automatique** adoptée par NeurIPS, devenue une norme pour la publication de la recherche dans le domaine.
- A dirigé le laboratoire Fundamental AI Research (FAIR) de Meta, qui a publié des modèles ouverts dont la famille Llama.
- En 2025, elle s'est jointe à l'entreprise canadienne d'IA **Cohere**.

La reproductibilité est un outil de gouvernance : des résultats qu'on ne peut pas reproduire ne peuvent être ni crus ni audités.
"""),
"/researchers/doina-precup/": dict(title="Doina Precup",
summary="Chercheuse en apprentissage par renforcement à McGill et à Mila qui a dirigé le laboratoire montréalais de DeepMind.",
body="""
**Connue pour :** l'abstraction temporelle en apprentissage par renforcement.

- Coautrice de l'influent **cadre des options** (Sutton, Precup et Singh, 1999), qui permet aux agents d'apprentissage par renforcement d'apprendre et de planifier avec des actions prolongées.
- Professeure à l'Université McGill, membre principale de **Mila** et responsable de longue date de l'équipe de recherche de **Google DeepMind à Montréal**.
- Titulaire d'une chaire en IA Canada-CIFAR et défenseure de la diversité en IA.
"""),
"/researchers/raquel-urtasun/": dict(title="Raquel Urtasun",
summary="Professeure à l'Université de Toronto et fondatrice de Waabi, qui conçoit des camions autonomes au moyen d'une IA axée sur la simulation.",
body="""
**Connue pour :** la conduite autonome.

- A cocréé le banc d'essai **KITTI** (2012), l'un des premiers grands jeux de données pour la recherche sur la conduite autonome.
- Professeure à l'Université de Toronto et cofondatrice de l'Institut Vecteur.
- Ancienne scientifique en chef de l'Advanced Technologies Group d'Uber à Toronto.
- A fondé **Waabi** (2021), qui met au point le camionnage autonome à l'aide d'un simulateur haute fidélité pour entraîner et mettre à l'essai son conducteur IA.

Son approche axée sur la simulation est pertinente pour la gouvernance : c'est une façon de mettre à l'essai une IA critique pour la sécurité dans des scénarios rares avant son déploiement.
"""),
"/researchers/aidan-gomez/": dict(title="Aidan Gomez",
summary="Coauteur de l'article sur le Transformer alors qu'il était étudiant à l'Université de Toronto; cofondateur et chef de la direction de Cohere.",
body="""
**Connu pour :** le Transformer, et la création d'une entreprise canadienne de modèles de fondation.

- Étudiant de premier cycle à l'Université de Toronto en stage chez Google Brain, il a coécrit **« Attention Is All You Need »** (2017), qui a introduit le **Transformer**, l'architecture qui sous-tend les modèles de langage actuels.
- A cofondé **Cohere** à Toronto en 2019; l'entreprise conçoit des modèles de langage pour les entreprises et les gouvernements, en mettant l'accent sur la confidentialité des données et le déploiement dans les environnements des clients.

Cohere est l'une des entreprises d'IA les plus en vue au Canada et signataire du [code volontaire](/frameworks/canada-voluntary-code/) du Canada.
"""),
"/researchers/percy-liang/": dict(title="Percy Liang",
summary="Chercheur de Stanford qui dirige le Center for Research on Foundation Models et a créé l'évaluation HELM.",
body="""
**Connu pour :** l'évaluation et la documentation des modèles de fondation.

- A cocréé le banc d'essai de compréhension de lecture **SQuAD** (2016).
- Dirige le **Center for Research on Foundation Models** de Stanford, dont le rapport de 2021 a forgé et analysé l'expression « modèle de fondation ».
- A dirigé **HELM** (Holistic Evaluation of Language Models, 2022), qui évalue les modèles selon de nombreux scénarios et mesures, dont l'équité, la robustesse et la toxicité, et pas seulement l'exactitude.
- A codéveloppé le **Foundation Model Transparency Index**, qui note les développeurs selon ce qu'ils divulguent.

Ses travaux montrent que l'évaluation et la transparence peuvent être mesurées et comparées.
"""),
"/researchers/andrew-ng/": dict(title="Andrew Ng",
summary="Éducateur et entrepreneur qui a enseigné l'apprentissage automatique à des millions de personnes et cofondé Google Brain et Coursera.",
body="""
**Connu pour :** la mise à l'échelle de l'apprentissage profond et l'enseignement de l'IA.

- A cofondé **Google Brain** (2011), qui a montré que de grands réseaux de neurones entraînés sur de nombreux ordinateurs pouvaient apprendre des caractéristiques utiles à partir de données non étiquetées.
- A cofondé **Coursera**; son cours en ligne d'apprentissage automatique est l'un des plus suivis de l'histoire. A fondé **DeepLearning.AI**, qui publie l'infolettre *The Batch*.
- Ancien scientifique en chef de Baidu; professeur auxiliaire à Stanford.
- Défenseur de « l'IA centrée sur les données » : améliorer la qualité des données plutôt que seulement les modèles.

Il soutient souvent que la réglementation devrait viser les applications préjudiciables plutôt que la technologie sous-jacente.
"""),
}
