---
name: Le monde du minage de Bitcoin
goal: Plongez au cœur de l'industrie du minage
objectives:
  - Explorer toute l'industrie du minage, de la source d'énergie aux pools de minage
  - Maîtriser le fonctionnement interne des protocoles de minage
  - Comprendre le contexte historique du minage et la théorie des jeux qui le sous-tend
---

Plongez au cœur de l'industrie en pleine évolution du minage de Bitcoin avec Hashing the Mining Industry.
Explorez l'histoire du matériel de minage, des pools de minage, des solutions off-grid, de l'intégration énergétique et des protocoles qui animent le minage.
De l'exploitation d'un site de minage aux forces géopolitiques mondiales qui façonnent l'industrie, ce séminaire couvre tous les aspects.

C'est votre chance d'acquérir des connaissances d'initié et de devenir un professionnel du minage.

**Intervenants invités :** [Giw](https://x.com/gzanganeh), [Kristian](https://x.com/KristianCsep), Alejandro de La torre et [Filippo Merli](https://x.com/dev_sv2) de [ DEMAND Pool ](https://x.com/DEMAND_POOL), [Mags](https://x.com/Crypto_Mags), [Kenobi](https://primal.net/p/npub1ds5e2wulc0sdn9kdq8yku2drwhx34lsuyggulrfl0f354un53cvqsqqrhg), [Jungly ](https://x.com/jungly), [Mechanic](https://x.com/GrassFedBitcoin), [Gianluca](https://x.com/GianlucaLilla)

Ce cours a été enregistré à l'origine lors d'un séminaire intensif de deux jours à Lugano, qui a capturé toute l'énergie et les enseignements des sessions en direct. Pour améliorer votre parcours d'apprentissage, le contenu a depuis été soigneusement réorganisé et affiné, afin d'assurer une progression claire des concepts et une expérience plus fluide et plus percutante.
+++

# Introduction

<partId>0c2efe65-5eb1-468b-9c33-c044b0c87f5f</partId>

## Présentation du cours

<chapterId>2ba719f4-b8e4-4fe5-a3ec-c96e3c77b1ee</chapterId>

**Avertissement : ce cours a été enregistré à l'origine lors d'un séminaire intensif de deux jours à Lugano, qui a capturé toute l'énergie et les enseignements des sessions en direct. Pour améliorer votre parcours d'apprentissage, le contenu a depuis été soigneusement réorganisé et affiné, afin d'assurer une progression claire des concepts et une expérience plus fluide et plus percutante. **

This course provides a comprehensive journey through the history, mechanics, and future of Bitcoin mining. Beginning with the earliest days of CPU mining and the mysteries of Satoshi’s mining behavior, it traces the evolution of mining hardware through GPUs, FPGAs, and ASICs, illustrating how Bitcoin grew from a hobbyist experiment into a global industrial-scale enterprise.

Les apprenants exploreront les concepts fondamentaux de la preuve de travail, de la variance du minage et du mécanisme d'ajustement de la difficulté à travers des analogies intuitives comme le « jeu de dés ». Ensuite, le cours examine le matériel, les infrastructures et les stratégies opérationnelles qui définissent le minage moderne, notamment la conception de fermes intelligentes, le choix des sources d'énergie, les méthodes de refroidissement et les applications de récupération de chaleur.

Une attention particulière est accordée aux implications géopolitiques et économiques du minage, en soulignant comment il croise la sécurité énergétique nationale, l'intégration des énergies renouvelables, la réduction du méthane et le développement des communautés dans le monde entier. Les étudiants analyseront des études de cas en Afrique, en Amérique latine, en Europe et au-delà, et verront comment le minage favorise la décentralisation tout en soutenant l'électrification et une croissance durable.

**Partie 3, Avancées techniques dans l'infrastructure de minage.** Enfin, le cours plonge au cœur de la pointe de la décentralisation du minage : des protocoles comme Stratum v2, Ocean, Datum, Braidpool et Radpool. Ces innovations révèlent à la fois les défis et les opportunités liés à l'alignement des idéaux décentralisés de Bitcoin avec des solutions pratiques pour réduire la concentration des pools et donner du pouvoir aux mineurs individuels.

À la fin de ce cours, les apprenants comprendront non seulement les fondements techniques du minage de Bitcoin, mais aussi ses dimensions environnementales, économiques et sociales, ce qui leur donnera les connaissances nécessaires pour évaluer de manière critique le rôle du minage dans l'avenir de Bitcoin et dans le paysage énergétique mondial. Commençons.

# Les fondations du minage de Bitcoin

<partId>32e20183-02b0-475c-8ef3-431f1b93154d</partId>

## L'évolution du minage de Bitcoin, du CPU à l'échelle industrielle

<chapterId>7515059f-f62e-4b22-8f20-ad0133db8522</chapterId>

![video](https://www.youtube.com/watch?v=wnxEYlPgmqM)

### Les fondations et les premiers mystères

L'histoire du minage de Bitcoin remonte à 1992, lorsque des chercheurs d'IBM ont publié un système de semi-preuve de travail, un travail resté largement oublié. Des années plus tard, Adam Back a réinventé indépendamment le concept avec Hashcash, établissant la structure fondamentale que nous connaissons aujourd'hui : créer des hashs et vérifier la difficulté grâce aux zéros de tête.

Le Genesis block, miné le 3 janvier 2009, contient des détails fascinants qui révèlent les intentions de Satoshi. Dans l'entête de bloc est intégré le titre du Times : « Chancellor on brink of second bailout for banks », qui fait directement référence à la crise financière de 2008 qui a motivé la création de Bitcoin. Les 50 bitcoins de ce Genesis block ne peuvent pas être dépensés : ils sont codés en dur et restent définitivement inaccessibles, même pour Satoshi.

Une analyse récente révèle que le hash du Genesis block est environ 2 500 fois inférieur à ce qui était nécessaire pour satisfaire les exigences de difficulté, ce qui suggère que Satoshi a passé cinq à six jours à miner ce bloc précis. Le bloc suivant n'a été trouvé que six jours plus tard, le 9 janvier, lorsque le minage de Bitcoin est devenu accessible à d'autres personnes.

### Le motif Patoshi et le comportement des premiers mineurs

L'un des mystères les plus intrigants de Bitcoin est issu de l'analyse de la blockchain réalisée par Sergio Demian Lerner en 2013. En examinant les valeurs d'extra nonce dans les premiers blocs, les chercheurs ont découvert le « motif Patoshi » : une signature distinctive qui révèle le comportement de minage de Satoshi et la configuration de son matériel.

Le minage de Satoshi présentait des caractéristiques uniques : des évolutions linéaires des valeurs d'extra nonce, différentes de celles des autres mineurs, et des schémas constants d'arrêt avant d'atteindre l'efficacité maximale. Cela suggère que Satoshi a délibérément limité son minage pour éviter de centraliser la puissance de hachage, en soutien aux objectifs de décentralisation.

Analysis indicates Satoshi operated two powerful CPUs, evidenced by a "double helix" pattern around block 1,400. This showed two interweaving slopes in extra nonce progression, suggesting parallel mining operations. Estimates place Satoshi's holdings between 600,000 and 1.2 million bitcoins, all remaining unspent. Remarkably, Satoshi's mining ceased July 8th, 2010, just three days before Bitcoin gained widespread Slashdot attention.

Une mystérieuse période de 24 heures en mai 2010 n'a vu aucun bloc trouvé, suivie d'une reprise immédiate du motif de Satoshi. La théorie dominante suggère que Satoshi a tenté une attaque par réorganisation, afin de tester la résilience de Bitcoin tout en contrôlant la majorité de la puissance de hachage.

### La transition du minage sur CPU vers le minage sur GPU

Malgré l'appel de Satoshi en décembre 2009 en faveur d'un « gentleman's agreement » pour éviter le minage sur GPU, le progrès technologique s'est avéré inarrêtable. En mai 2010, Laszlo Hanyecz a publié la première implémentation open source de minage sur GPU, ce qui a fondamentalement changé le paysage de Bitcoin. Cependant, ce logiciel initial était peu efficace, ce qui a permis au minage sur CPU de rester viable jusqu'à la mi-2011.

La contribution de Laszlo va au-delà du minage sur GPU et touche le Bitcoin Pizza day. Le 18 mai 2010, il a proposé 10 000 bitcoins en échange d'une livraison de pizzas, réalisant la première transaction Bitcoin dans le monde réel le 22 mai. Il a poursuivi cette pratique, consommant environ huit pizzas et dépensant au total plus de 100 000 bitcoins.

L'effet Slashdot du 11 juillet 2010 a marqué le premier grand pic de publicité pour Bitcoin. Un article sur la version 0.3.0 de Bitcoin a suscité un intérêt massif et provoqué le seul ajustement de difficulté maximal de l'histoire de Bitcoin (une hausse de 300 %), alors que des centaines de nouveaux mineurs rejoignaient le réseau. Le taux de hachage a grimpé de façon spectaculaire, le temps moyen entre les blocs tombant à 2,5 minutes avant que l'ajustement de la difficulté ne rétablisse la cible de dix minutes.

### La révolution des ASIC et le minage industriel

Among early personalities, ArtForz remains mysterious as the self-proclaimed "GPU king." Unlike Laszlo's open-source approach, ArtForz developed proprietary GPU mining software, using it to control an estimated 20-30% of network hash rate from mid to late 2010. His "ArtFarm" featured 24 GPUs in Bitcoin's first purpose-built mining facility.

The introduction of Application-Specific Integrated Circuits (ASICs) in 2013 revolutionized mining entirely. The first ASIC, an Avalon miner delivered to Jeff Garzik in January 2013, marked the modern mining era's beginning. These provided modest hash rate improvements over GPUs but consumed dramatically less electricity, fundamentally changing mining economics.

La course aux armements des ASIC s'est rapidement intensifiée avec l'arrivée sur le marché d'entreprises comme Butterfly Labs, KnCMiner et Bitmain. De nombreux fabricants ont connu des retards de production, des problèmes de douane et une obsolescence rapide. Bitmain s'est imposé comme dominant, contrôlant 75 à 80 % des ventes d'ASIC en 2017 grâce à son Antminer S9, un produit de série.

Cette évolution représente la maturation de Bitcoin, passé d'une expérience d'amateurs à une industrie mondiale. Les installations de minage modernes consomment des centaines de mégawatts et abritent des milliers de machines, ce qui représente des centaines de millions d'investissement. Cette transformation reflète la croissance de Bitcoin, de la vision originale de Satoshi à une classe d'actifs de mille milliards de dollars soutenue par une infrastructure d'échelle industrielle.

## Des jeux de dés aux opérations industrielles

<chapterId>d8c958b9-a0d9-48d7-b1b6-d046dec7cbcc</chapterId>

![video](https://www.youtube.com/watch?v=oBPpRWz4sIg)

### Le concept fondamental : le minage comme jeu de dés

Le minage de bitcoins peut se comprendre grâce à une analogie simple qui élimine la complexité technique. Imaginez une salle remplie de joueurs, chacun tenant un dé à un million de faces. L'objectif est simple : lancer le dé, et celui qui obtient un nombre inférieur à 10 remporte le droit d'écrire des transactions dans le registre décentralisé de Bitcoin.

Ce jeu de dés illustre parfaitement l'essence du minage de bitcoins en mettant en évidence des principes clés. Premièrement, la probabilité de succès est calculable et prévisible. Avec des paramètres connus (nombre de joueurs, nombre de faces du dé et nombre cible), on peut déterminer exactement combien de temps il faut, en moyenne, pour que quelqu'un gagne. Cette prévisibilité est essentielle, car le système monétaire de Bitcoin repose sur un mécanisme fiable de création d'un bloc environ toutes les 10 minutes.

Toute la beauté tient à sa double nature : difficile à réaliser, mais facile à vérifier. Chaque joueur doit dépenser du temps et de l'énergie réels à lancer le dé encore et encore jusqu'à obtenir le nombre cible. Cependant, dès que quelqu'un revendique la victoire, il est trivial pour tous les autres de vérifier qu'il a bien obtenu le nombre gagnant. Cette vérification ne requiert aucune confiance entre les participants et peut être faite instantanément par n'importe qui, n'importe où dans le monde.

### Le mécanisme d'auto-ajustement de la difficulté

L'analogie des dés devient plus puissante quand on considère ce qui se passe lorsque des joueurs arrivent ou partent. Si 100 nouveaux joueurs entrent soudainement avec des dés identiques à un million de faces, la probabilité mathématique veut que quelqu'un atteigne la cible bien plus vite que l'intervalle souhaité de 10 minutes. Le système reconnaît cette accélération et réagit intelligemment.

Après environ deux semaines d'observation des délais entre les blocs, le réseau procède à un ajustement de la difficulté. Si les blocs sont trouvés trop rapidement en raison d'une participation accrue, le système remplace en quelque sorte les dés à un million de faces de tout le monde par des dés à 10 millions de faces. Il devient ainsi proportionnellement plus difficile d'obtenir le nombre cible, de sorte que, malgré un plus grand nombre de joueurs, le temps moyen entre deux victoires revient à 10 minutes.

Le même mécanisme fonctionne en sens inverse. Si des joueurs partent et que les blocs mettent en moyenne 15 minutes à être trouvés, le système fournit des dés avec moins de faces : peut-être 500 000 au lieu d'un million. Ce rééquilibrage automatique garantit que, quel que soit le nombre de mineurs qui arrivent ou partent, Bitcoin maintient son rythme prévisible de production de blocs. L'élégance tient à une automatisation complète et à une précision mathématique, sans aucune intervention humaine ni contrôle centralisé.

### Démystifier le mythe des « problèmes mathématiques complexes »

Une idée reçue courante veut que les mineurs résolvent des problèmes de mathématiques complexes. En réalité, le minage ne fait appel à aucune intelligence ni stratégie : il s'agit simplement d'une répétition sans fin. Chaque tentative de hachage est comme un lancer de dé : des résultats aléatoires sont comparés à une cible, et le succès ne dépend que du hasard et du nombre de tentatives.

Cela a des implications majeures pour le matériel de minage. Comme aucun raisonnement n'est nécessaire, les meilleurs outils sont des processeurs hautement spécialisés, conçus pour répéter une seule opération des milliards de fois par seconde. Les ordinateurs quantiques ne constituent pas une menace ici : la tâche ne repose pas sur un calcul avancé, mais uniquement sur une force brute massive, obtenue par un travail simple et répétitif.

### L'évolution et l'état actuel du matériel de minage

Bitcoin mining hardware history reflects natural progression from general-purpose computing to highly specialized equipment. Early days saw ordinary CPUs successfully mining blocks due to low difficulty. As participation increased, miners moved to graphics processing units (GPUs), which performed many more hash calculations per second than CPUs.

The transition to Application-Specific Integrated Circuits (ASICs) marked a fundamental shift. ASICs are chips designed to perform one specific task extremely well rather than general-purpose computing. In Bitcoin mining, ASICs are optimized solely for computing SHA-256 hashes—the cryptographic function underlying Bitcoin's proof-of-work algorithm.

Les avantages de la spécialisation des ASIC sont spectaculaires. Une seule puce d'une machine de minage vieille de cinq ans peut surpasser 30 cartes graphiques haut de gamme en taux de hachage, tout en consommant nettement moins d'électricité. Les machines de minage modernes contiennent généralement 150 puces spécialisées ou plus, ce qui donne des appareils capables d'effectuer des milliers de milliards de calculs de hachage par seconde.

Aujourd'hui, l'industrie est dominée par trois fabricants chinois, Bitmain détenant environ 70 % de parts de marché grâce à sa gamme Antminer. MicroBT, deuxième fabricant, privilégie la fiabilité plutôt que l'optimisation des coûts avec sa gamme Premium Whatsminer. Plusieurs nouveaux venus s'efforcent de diversifier la chaîne d'approvisionnement du matériel, parmi lesquels Blockstream, Block et Braiins, dans le but de réduire la dépendance à la production chinoise et de créer une dynamique plus concurrentielle.

Les logiciels de minage de bitcoins fonctionnent à plusieurs niveaux, de la gestion d'une machine individuelle à la coordination des pools. Les firmwares personnalisés ont créé des opportunités d'optimisation, avec des fonctions d'auto-réglage qui améliorent l'efficacité de 9 à 19 % grâce à une optimisation individualisée des puces. À l'échelle d'un centre de données, les mining management software coordonnent des milliers de machines, permettant des opérations par lots et la participation à des programmes d'effacement de la demande du réseau électrique. Les pools de minage sont devenus en grande partie des services banalisés, le marché connaissant une « course vers zéro » des frais.

## La géopolitique du minage de bitcoins

<chapterId>4d50c900-5d04-46dd-b90c-c434168809dc</chapterId>

![video](https://www.youtube.com/watch?v=FiNdWgmWVAI)

### Développement des infrastructures et sécurité énergétique

Le minage de bitcoins change la façon dont les nations financent et développent leurs systèmes énergétiques, en créant une troisième voie au-delà des impôts et des tarifs des services publics. Historiquement, les projets de grande envergure, comme les centrales nucléaires ou les mesures de réduction du carbone, souffraient d'un sous-investissement constant parce que leurs coûts étaient trop élevés. Les mineurs apportent des revenus prévisibles, dictés par le marché, en s'engageant à acheter de l'électricité 24 h/24 et 7 j/7, ce qui rend de nombreux projets d'énergies renouvelables réalisables. Installer des mineurs sur le même site que des installations solaires ou éoliennes raccourcit les délais de retour sur investissement et soutient l'expansion dans des zones isolées ou limitées par le réseau de transport.

Les mineurs renforcent également la stabilité du réseau électrique. Leur flexibilité permet des arrêts instantanés pendant les pics de demande, contrairement aux industries traditionnelles qui subissent des pertes d'exploitation. Cela transforme les mineurs en « centrales électriques virtuelles », qui lissent les fluctuations de l'offre et de la demande. À mesure que les sources renouvelables se développent, la capacité du mineur à absorber l'énergie excédentaire ou à réduire sa charge en cas de besoin rend la gestion du réseau plus résiliente face à l'intermittence du solaire et de l'éolien.

### Bénéfices climatiques et environnementaux grâce à la valorisation de l'énergie perdue

Les bénéfices environnementaux du minage de bitcoins vont au-delà de la consommation d'énergie, notamment grâce à la capture du méthane. Le méthane est 84 fois plus puissant que le CO₂, ce qui rend sa réduction cruciale. Les mineurs monétisent des flux d'énergie perdue qui polluraient autrement, transformant des passifs environnementaux en valeur économique.

Dans l'agriculture, les mineurs s'associent à des exploitations pour récupérer le méthane issu des déchets d'élevage grâce à des digesteurs anaérobies, produisant du biogaz pour alimenter le minage. Cela réduit les émissions, procure des revenus aux agriculteurs et finance les infrastructures de traitement des déchets. Dans le secteur pétrolier et gazier, le gaz naturel associé au forage est souvent brûlé à la torche ; les mineurs peuvent l'utiliser efficacement, réduisant les fuites et créant de la valeur. Les décharges, autre source de méthane, y gagnent en utilisant le minage pour justifier des systèmes de captage qui éliminent le méthane tout en générant des revenus. Une analyse montre que 35 décharges alimentant 320 mégawatts suffiraient à rendre l'ensemble du réseau Bitcoin neutre en carbone.

### Souveraineté économique et résistance à la censure

Le minage de bitcoins permet aussi aux nations d'acquérir une souveraineté économique. Au lieu de dépendre uniquement de ressources naturelles comme le pétrole ou les métaux, les pays peuvent transformer l'énergie en réserves numériques à valeur durable. Contrairement aux industries extractives qui épuisent les actifs, les bitcoins minés s'accumulent de manière stratégique.

Les voies de développement traditionnelles, passant par les institutions financières, enferment souvent les nations dans des cycles d'endettement et de dépendance, car elles sont poussées à exporter des matières premières au détriment de la durabilité. Le minage brise ce cycle en convertissant l'énergie nationale en richesse numérique qui prend de la valeur, indépendamment des prêteurs mondiaux. Le Salvador illustre ce changement en intégrant Bitcoin à sa stratégie nationale, ce qui attire investissements et tourisme malgré l'absence de ressources stratégiques conventionnelles.

Le minage offre également une résistance à la censure. En exploitant des pools nationaux et en maintenant une puissance de hachage significative, les nations peuvent garantir leur inclusion dans le réseau Bitcoin mondial, même sous sanctions. Un taux de hachage suffisant signifie un contrôle sur la participation aux blocs et une indépendance vis-à-vis des pressions financières extérieures, ce qui renforce l'autonomie économique nationale.

### Développement socioéconomique et bénéfices pour les communautés

Au-delà de l'énergie et de l'économie, le minage de bitcoins contribue au développement local. La mise en place des opérations exige des infrastructures (lignes électriques, internet et transport) dont profitent les communautés, ce qui stimule un développement plus large. L'effet rappelle la manière dont les industries lourdes ont historiquement catalysé les économies rurales en jouant le rôle de locataires clés (anchor tenants).

La demande d'électricité à long terme des mineurs justifie des investissements qui serviront ensuite aux ménages et aux entreprises. La récupération de chaleur apporte des bénéfices sociaux directs : dans les régions froides, la chaleur résiduelle du minage peut chauffer des logements, des serres ou soutenir l'agriculture, ce qui réduit la dépendance aux systèmes de chauffage fossiles. À son tour, un minage alimenté par des énergies renouvelables peut renforcer la sécurité alimentaire en permettant l'usage d'énergie dans l'agriculture.

Des études de cas le montrent concrètement. Le parc national des Virunga, en Afrique, finance la conservation et soutient la production textile grâce aux revenus du minage. Ces initiatives réduisent la dépendance à des pratiques locales néfastes, mais créent aussi des emplois stables. Avec le temps, l'infrastructure et les revenus du minage favorisent une croissance communautaire durable, formant des cycles de développement positifs.

# Minage et systèmes énergétiques

<partId>ad36c864-773d-45a2-a20a-a13f5f2e509a</partId>

## Symbiose entre le minage de bitcoins et l'électrification

<chapterId>668b6951-f044-4f38-8b59-3bd7ad6b88e3</chapterId>

![video](https://www.youtube.com/watch?v=EGZf8b5tb9c)

### Le paysage mondial de l'électrification

L'infrastructure électrique mondiale fait face à des défis radicalement différents selon le stade de développement de chaque région. Dans les pays en développement, en particulier en Afrique subsaharienne, en Inde et dans certaines parties de l'Amérique latine, la croissance démographique entraîne une demande d'énergie sans précédent. L'Afrique subsaharienne devrait connaître la plus forte croissance démographique au cours des prochaines décennies, avec une hausse correspondante des besoins énergétiques.

Le développement de l'infrastructure électrique suit un schéma prévisible : d'abord les installations de production comme les barrages hydroélectriques, puis les lignes de transport à haute tension, ensuite les postes électriques, et enfin les réseaux de distribution. Ce développement séquentiel crée inévitablement des décalages temporels. Les pays peuvent parvenir à construire des centrales hydroélectriques de plusieurs gigawatts et l'infrastructure de transport, mais les réseaux de distribution et la demande des consommateurs peuvent mettre cinq à dix ans à se développer suffisamment pour absorber cette capacité de production.

Ce décalage temporel entraîne d'importantes quantités d'énergie bloquée (stranded energy) dans les régions en développement. Des pays comme la Tanzanie, l'Angola, la Zambie et le Mozambique disposent d'infrastructures de production et de transport impressionnantes, qui rivalisent avec les standards européens, mais leurs réseaux de distribution restent sous-développés. Il en résulte une capacité de production inutilisée considérable, qui pourrait être monétisée le temps que l'infrastructure de distribution rattrape son retard.

Les pays développés font face à des défis entièrement différents, centrés principalement sur l'intégration de sources d'énergie renouvelable intermittentes. Les pays d'Europe et d'Amérique du Nord augmentent rapidement leurs capacités éoliennes et solaires, ce qui crée des problèmes d'équilibrage complexes que les systèmes traditionnels de gestion des réseaux peinent à résoudre. Le problème fondamental réside dans l'ajustement d'une production renouvelable variable à des profils de demande fluctuants.

### Les caractéristiques du minage de bitcoins utiles pour le réseau électrique

Le minage de bitcoins présente trois traits qui le rendent particulièrement efficace face aux défis des réseaux électriques dans le monde.

La flexibilité géographique est son atout le plus distinctif. Contrairement aux industries liées à des chaînes d'approvisionnement ou à des marchés, les opérations de minage n'exigent qu'une connexion internet stable et du personnel qualifié, ce qui leur permet de se déployer presque partout.

Les cycles d'amortissement courts (généralement cinq ans) permettent un déploiement et une relocalisation rapides. Cela correspond aux calendriers de développement des infrastructures et permet aux mineurs de monétiser des actifs bloqués jusqu'à l'arrivée d'une demande permanente.

La flexibilité de la charge distingue le minage des autres industries. Les mineurs peuvent augmenter ou réduire leur consommation instantanément sans endommager leur équipement, avec seulement de faibles coûts de redémarrage. Cette adaptabilité en temps réel fait du minage un outil puissant d'équilibrage du réseau.

### Monétiser l'énergie bloquée dans les pays en développement

L'application du minage de bitcoins à la monétisation de l'énergie bloquée dans les pays en développement représente l'un des cas d'usage les plus directs et les plus bénéfiques. Des pays comme l'Éthiopie ont commencé à mettre en œuvre cette stratégie, en utilisant le minage pour générer des revenus à partir de l'excédent de capacité hydroélectrique pendant que l'infrastructure de distribution se développe.

La logique économique est convaincante : plutôt que de laisser des actifs de production coûteux inutilisés en attendant que la demande se développe, les pays peuvent immédiatement monétiser leur investissement grâce au minage. Cette approche offre des avantages qui vont au-delà de la simple génération de revenus : les opérations de minage procurent des recettes en devises étrangères, dont les pays en développement ont généralement besoin pour développer leurs infrastructures et assurer le service de leur dette.

Placer stratégiquement les opérations de minage près des sources de production, plutôt qu'au niveau de la distribution, maximise à la fois les bénéfices pour le réseau et la rentabilité du minage. Les opérations de minage exigent les coûts d'électricité les plus bas possible pour rester compétitives à l'échelle mondiale, l'énergie représentant généralement 80 à 85 % des dépenses d'exploitation. S'installer près de sources de production à haute tension réduit au minimum les coûts de transport et évite la concurrence avec les consommateurs de détail.

La nature temporaire de cette application s'accorde parfaitement avec les calendriers de développement des infrastructures. À mesure que les réseaux de distribution se développent et que la demande locale croît, les opérations de minage peuvent être réduites ou déplacées vers d'autres actifs bloqués, ce qui garantit que le minage soutient les objectifs de développement économique plutôt que de leur faire concurrence.

### L'équilibrage du réseau dans les marchés développés

Dans les systèmes électriques avancés, le minage de bitcoins aide à stabiliser les réseaux mis à l'épreuve par l'intermittence des énergies renouvelables. En s'implantant à des nœuds où les déséquilibres sont fréquents ou les prix négatifs, les mineurs absorbent un surplus d'électricité qui coûterait autrement de l'argent aux producteurs. Au lieu de payer les consommateurs pour qu'ils absorbent l'électricité excédentaire, les opérateurs peuvent la vendre aux mineurs à des tarifs bas mais positifs, ce qui profite aussi bien aux producteurs qu'aux mineurs et aux contribuables.

La conception modulaire du minage permet un équilibrage fin de la charge. Avec des unités qui ne consomment que 3 à 5 kilowatts, les opérations peuvent s'ajuster précisément à la capacité excédentaire.

Des études de cas européennes montrent que le retrait des mineurs des réseaux locaux fait souvent augmenter les factures des consommateurs de 25 % ou plus, puisque les mineurs contribuent à couvrir les coûts fixes de transport et de distribution.

### Considérations de mise en œuvre et perspectives d'avenir

La réussite de l'intégration du minage aux systèmes énergétiques dépend des structures de marché, de la réglementation et des configurations techniques. Les meilleurs résultats sont obtenus lorsque les entreprises énergétiques ou les opérateurs de réseau gèrent à la fois la production d'électricité et le minage, ce qui permet des stratégies intégrées.

Pour les énergies renouvelables, la capacité devrait être alignée sur la production moyenne (et non sur la production de pointe). Par exemple, une centrale solaire de 100 mégawatts avec un facteur de capacité de 20 % peut alimenter une charge de minage constante d'environ 20 mégawatts. L'énergie supplémentaire peut être injectée dans le réseau, tandis que les déficits peuvent être compensés par de l'électricité achetée.

Le niveau de raccordement au réseau est également important. Les raccordements à haute tension ont des frais bien inférieurs à ceux des réseaux de distribution, ce qui rend l'intégration au niveau du transport plus économique.

À l'avenir, l'intégration verticale avec la production dominera. De grands groupes comme Electrobras, Saudi Aramco et TEPCO explorent le minage, conscients que le contrôle direct des actifs énergétiques procure des avantages concurrentiels durables dans un secteur où le coût de l'électricité détermine le succès.

## Minage hors réseau

<chapterId>12318e57-7ddb-44b3-9a84-ef3eb35a9489</chapterId>

![video](https://www.youtube.com/watch?v=qIrc54wigCo)

### L'impératif stratégique d'un minage décentralisé

L'Afrique constitue une étude de cas convaincante pour la décentralisation du minage de bitcoins : environ 600 millions de personnes n'y ont pas accès à l'électricité, ce qui en fait le continent le plus touché par la précarité énergétique. Paradoxalement, cette situation coexiste avec un énorme potentiel énergétique inexploité, notamment dans le domaine hydroélectrique. Le continent dispose de près de 400 gigawatts de capacité hydroélectrique potentielle, ce qui représente une immense opportunité de développement d'une énergie renouvelable bon marché, susceptible de transformer à la fois les communautés locales et le paysage mondial du minage de bitcoins.

Le réseau de minage de bitcoins actuel reste fortement concentré dans certaines régions géographiques, ce qui crée à la fois des risques de sécurité et des occasions manquées d'utilisation de l'énergie. Les abondantes ressources d'énergie renouvelable de l'Afrique, en particulier les installations hydroélectriques au fil de l'eau, ouvrent la voie à une véritable décentralisation du minage tout en répondant aux difficultés d'accès local à l'énergie.

Le concept de « minage dans la brousse » va au-delà du simple éloignement géographique : il suppose une approche fondamentalement différente des opérations de minage de bitcoins. Contrairement aux installations industrielles de grande taille qui nécessitent une infrastructure de réseau étendue, les opérations de minage africaines isolées doivent être entièrement autosuffisantes, dans des environnements où la ville importante la plus proche peut se trouver à plusieurs jours de route par des chemins difficiles. Ce modèle opérationnel pose des défis uniques en matière de logistique, de maintenance et d'intégration dans la communauté.

### Infrastructure technique et défis de connectivité

Mettre en place des opérations de minage de bitcoins fiables dans des lieux isolés suppose de résoudre des défis techniques complexes, que l'on rencontre rarement dans les environnements de minage traditionnels. Les besoins fondamentaux restent les mêmes (électricité et connectivité), mais les satisfaire là où un raccordement au réseau national est impossible exige des solutions innovantes et des systèmes redondants.

La connectivité représente peut-être le défi technique le plus critique. Le minage de bitcoins nécessite une communication constante avec les pools de minage, et toute interruption entraîne une perte de revenus à cause des Shares rejetés. Dans les zones africaines isolées, obtenir une connexion Internet fiable demande plusieurs systèmes redondants fonctionnant de concert. L'Internet par satellite Starlink a révolutionné les possibilités de connectivité, mais cette technologie connaît elle aussi des interruptions périodiques lors des changements de satellite.

La solution consiste à mettre en œuvre une véritable redondance de la connectivité via plusieurs chemins indépendants. Cela comprend généralement Starlink comme connexion principale, complété par des connexions cellulaires LTE utilisant des antennes directionnelles à gain élevé pour atteindre des antennes-relais éloignées. Plusieurs connexions LTE auprès d'opérateurs différents apportent une redondance supplémentaire, des liaisons sans fil point à point reliant les composants du système. Toutes les connexions sont agrégées à l'aide d'un logiciel spécialisé qui envoie chaque paquet de données simultanément sur tous les liens disponibles.

La mise en œuvre technique ne se limite pas à la connectivité : elle englobe des systèmes complets de surveillance et de contrôle. Les opérations à distance exigent une collecte de données sophistiquée, qui analyse les performances des équipements de minage, la production d'électricité, la fréquence du réseau, les niveaux d'eau dans les systèmes hydroélectriques et les conditions environnementales. Toutes les données doivent être collectées localement tout en étant fédérées vers des systèmes dans le cloud pour la surveillance à distance.

### Logistique opérationnelle et gestion des équipements

Les défis logistiques des opérations de minage isolées façonnent fondamentalement tous les aspects de la conception et de l'exploitation du système. Lorsque la ville importante la plus proche se trouve à plusieurs jours de trajet par des routes difficiles, chaque équipement, chaque outil et chaque pièce détachée doit être soigneusement planifié et transporté avant le début des opérations. La philosophie « apportez tout ce dont vous pourriez avoir besoin » devient essentielle.

Le transport des conteneurs de minage vers des sites isolés implique souvent des voyages de plusieurs semaines sur des routes qui méritent à peine ce nom. Les camions doivent rouler à très faible vitesse, souvent 10 à 15 kilomètres par heure, et les pannes mécaniques sont fréquentes. Il faut s'arrêter au coucher du soleil, car circuler de nuit sur les pistes de brousse est trop dangereux. Cela concerne aussi bien le déploiement initial que les opérations de maintenance continues.

Equipment selection reflects these logistical constraints. Complexity becomes the enemy of reliability in remote environments, leading to strong preference for simple, robust solutions over sophisticated alternatives. Smart PDUs, complex networking equipment, and technologies introducing additional failure points are avoided in favor of basic, reliable alternatives. The philosophy extends to carrying redundant equipment for known failure points—multiple network switches, spare LTE equipment, and comprehensive tool kits.

Les opérations de maintenance doivent être planifiées comme de longues expéditions plutôt que comme de brèves interventions. Le personnel technique doit être prêt à camper sur place pendant de longues périodes, en apportant non seulement le matériel technique, mais aussi la nourriture, le matériel de camping et tout ce qui est nécessaire à un fonctionnement autosuffisant.

### Modèles économiques et intégration énergétique

Le minage de bitcoins en zone isolée exige des modèles économiques différents des installations traditionnelles. Au lieu de tarifs d'électricité fixes, la plupart recourent à des accords de partage des revenus avec les producteurs d'énergie, ce qui aligne les incitations et réduit les risques.

Les revenus du minage s'établissent historiquement en moyenne entre 7 et 11 cents par kilowattheure, avec plus de 90 % des jours au-dessus de 7 cents. Concevoir les opérations pour rester rentables à 6 cents garantit la viabilité à long terme. Le partage des revenus élimine les coûts fixes tout en protégeant contre le risque de baisse : les mineurs fournissent l'équipement et l'expertise, tandis que les producteurs reçoivent souvent environ 30 % des revenus bruts. C'est particulièrement efficace avec l'énergie perdue (stranded energy), pour laquelle les producteurs ne gagnaient auparavant rien.

Les mineurs isolés représentent souvent la majorité de la demande sur les petits réseaux, parfois jusqu'à 70 %. Cette intégration exige une gestion avancée de la charge et une coordination étroite avec la production. L'hydroélectricité au fil de l'eau en est un bon exemple, car les mineurs doivent adapter leur consommation au débit de l'eau et aux besoins de la communauté.

Globalement, le minage isolé permet d'obtenir des rendements économiques, d'utiliser les énergies renouvelables, d'électrifier les zones rurales et de décentraliser le réseau.

## Concevoir des fermes de minage plus intelligentes

<chapterId>6f0f7fa6-a894-475d-a449-a5d609b0c12b</chapterId>

![video](https://www.youtube.com/watch?v=PaKPb7vl28A)

### Construire des opérations de minage intelligentes : principales considérations techniques

Bâtir une opération de minage de bitcoins réussie exige d'examiner avec soin de multiples aspects techniques, au-delà de la simple acquisition du matériel de minage. Les composants fondamentaux comprennent le choix de la source d'énergie, les systèmes de refroidissement et la gestion de l'infrastructure. Chaque décision influe de façon significative sur les coûts d'exploitation et la rentabilité à long terme.

L'intervenant, chimiste industriel ayant une expérience du sport automobile, a développé la première ferme de minage hydroélectrique en Italie. Son parcours en matière de lutte contre la pollution, d'électronique et de systèmes mécaniques s'est révélé essentiel pour relever les défis complexes des opérations de minage. L'idée clé est de traiter le minage de bitcoins comme un problème d'optimisation des ressources plutôt que de simplement maximiser le hash rate.

Avant l'émergence du minage industriel à grande échelle vers 2012, le paysage était très différent. Les premiers ASIC, comme le « Jalapeno » de Butterfly Labs, étaient de petites unités de la taille d'une clé USB, dont l'expédition prenait près d'un an : un problème qui persiste aujourd'hui. L'évolution des mineurs ASIC uniques vers des unités à plusieurs ASIC s'est faite rapidement, avec des entreprises comme Avalon, BitFury et, finalement, Bitmain à l'origine de l'innovation et des gains d'efficacité.

La courbe d'efficacité montre une amélioration constante au fil du temps, chaque nouvelle génération de puces consommant moins d'énergie pour le même hash rate. Cette progression est devenue cruciale à mesure que la difficulté du minage augmentait et que les marges bénéficiaires se réduisaient. Comprendre cette trajectoire d'efficacité est essentiel pour planifier les cycles de renouvellement du matériel et maintenir des opérations compétitives.

### Choix de la source d'énergie et intégration au réseau

Le choix de la source d'énergie est la décision la plus critique dans les opérations de minage. Selon les sources renouvelables, les compromis varient en termes de disponibilité, de coût et de complexité opérationnelle. L'énergie hydroélectrique offre généralement la meilleure disponibilité et les coûts les plus bas, tandis que le solaire exige des systèmes de batteries complexes qui pèsent considérablement sur l'économie du projet.

Le minage solaire pose des difficultés particulières que de nombreux opérateurs sous-estiment. Les puissances crêtes en kilowatts ne se traduisent pas par une puissance disponible tout au long de la journée. La production solaire suit une courbe en cloche et ne produit la puissance maximale que brièvement, à la mi-journée. Pour un minage 24 heures sur 24, cela crée un décalage fondamental entre la production d'énergie et les profils de consommation.

La réalité mathématique du minage solaire donne à réfléchir. Pour une petite installation de deux mineurs consommant 6,6 kilowatts au total, le système nécessite environ 160 kilowattheures par jour. Même dans des endroits optimaux comme Lugano, un champ solaire de 15 kilowatts ne produit que 73,3 kilowattheures lors des meilleures journées d'été : insuffisant pour un fonctionnement continu sans investissements massifs dans des batteries.

Passer à des installations solaires de 100 kilowatts peut faire fonctionner les calculs, mais la capacité de batterie requise coûte des dizaines de milliers de dollars : elle dépasse souvent l'investissement dans le matériel de minage. De plus, l'impact environnemental de la production des panneaux solaires et des batteries contredit les objectifs de durabilité que de nombreuses opérations de minage solaire prétendent atteindre.

### Systèmes de refroidissement et gestion thermique

Le refroidissement reste un défi majeur dans le minage. L'Air cooling est la méthode la plus simple, mais il réduit la durée de vie du matériel et génère un bruit gênant, condamnant souvent les projets de minage en milieu urbain. Le bruit a tendance à être sous-estimé, pourtant il a causé de nombreux échecs.

Le refroidissement adiabatique offre un compromis, en particulier dans les climats secs comme le Texas. Il utilise l'évaporation de l'eau à travers des panneaux humides pour abaisser la température de l'air, ce qui le rend efficace là où l'humidité est faible. L'Hydro cooling, bien que plus efficace, exige des blocs d'eau sur mesure pour chaque modèle de mineur et comporte des risques de fuite pouvant détruire le matériel, ce qui limite son adoption malgré son efficacité.

L'Immersion cooling dans l'huile est la solution la plus avancée. Des systèmes bien conçus peuvent refroidir des rigs de forte puissance avec très peu d'énergie, surpassant les alternatives commerciales. Ils peuvent également s'intégrer à des sources d'eau gratuites, supprimant ainsi les coûts. Cette approche allie efficacité et scalabilité, et représente la voie la plus solide à long terme pour des opérations de minage durables.

### Récupération de chaleur et applications environnementales

La récupération de chaleur transforme le plus gros coût du minage (l'électricité) en une ressource utile. Presque toute l'énergie consommée se transforme en chaleur, bien qu'il s'agisse d'une chaleur de basse qualité (inférieure à 100 °C), ce qui la rend impropre à la production de vapeur mais excellente pour le chauffage des locaux. Si la réponse du chauffage est plus lente qu'avec des chaudières, le calcul des besoins énergétiques est simple et peut être directement adapté à la puissance de minage.

Cette chaleur résiduelle alimente de nombreuses applications, du chauffage résidentiel et industriel aux serres, au séchage des aliments et aux piscines. Parmi les exemples concrets figurent le spa Bath House de Manhattan, qui chauffe entièrement ses bassins avec des rigs de minage, et Bitcoin Bloem aux Pays-Bas, où les mineurs réchauffent des serres de fleurs. Ces cas prouvent le caractère pratique des systèmes de chauffage basés sur le minage.

Les gains environnementaux augmentent lorsque le méthane est utilisé comme source de combustible. En capturant le biogaz issu des fermes ou des décharges, le minage réduit à la fois des émissions de gaz à effet de serre puissants et fournit de la chaleur et du Bitcoin : un triple bénéfice climatique.

### Gestion du matériel et cycles de rentabilité

La rentabilité du minage suit des cycles prévisibles, liés aux améliorations de l'efficacité du matériel et aux ajustements de la difficulté du réseau. Chaque nouvelle génération d'ASIC fait baisser la rentabilité des équipements plus anciens, créant une pression constante pour renouveler le matériel. Le cycle typique consiste à commander de nouveaux mineurs 12 à 18 mois à l'avance, les fabricants utilisant les fonds de précommande pour la R&D.

Les opérations performantes doivent planifier soigneusement les transitions de matériel, en organisant la vente des équipements usagés avant de recevoir les nouveaux mineurs. Les retards de livraison du nouveau matériel peuvent obliger les opérations à continuer d'utiliser des équipements non rentables : une situation survenue en 2018, lorsque de nombreuses opérations perdaient de l'argent chaque jour mais continuaient à miner pour accumuler des Bitcoins à bas prix.

L'avenir des opérations de minage intelligentes réside dans l'intégration de la récupération de chaleur à des installations distribuées. Plutôt que de gigantesques fermes centralisées, la configuration optimale pourrait être de plus petites opérations de minage intégrées aux bâtiments qui ont besoin de chaleur : habitations, serres et locaux commerciaux. Cette approche maximise l'utilisation de l'énergie tout en contribuant à la décentralisation du réseau Bitcoin, transformant les factures de chauffage en opportunités d'accumulation de Bitcoins.

# Avancées techniques dans l'infrastructure de minage

<partId>5edb30ca-8708-48d1-b136-1627845ae84f</partId>

## Comprendre le protocole de minage Stratum v2

<chapterId>efb8be72-9eed-45d5-86fc-7875a0054c40</chapterId>

![video](https://www.youtube.com/watch?v=EeMEtAP6OhI)

### Introduction aux fondamentaux du minage de Bitcoin

Pour comprendre l'importance de Stratum v2, nous devons d'abord examiner les mécanismes fondamentaux du minage. Le minage de Bitcoin s'articule autour de l'entête de bloc, qui contient plusieurs champs essentiels : le champ version, indiquant la version du bloc ; le champ prev-hash, contenant le hash de l'entête du bloc précédent, qui crée le lien dans la blockchain ; la racine de merkle, qui sert de commitment à toutes les transactions du bloc ; le champ time, enregistrant l'horodatage Unix ; le champ nbits, encodant la difficulté actuelle ; et le nonce, une variable que les mineurs peuvent modifier.

Le processus de minage consiste à envoyer cet entête de bloc aux appareils de minage afin de trouver une valeur de hash inférieure à une cible donnée. On peut le comprendre en termes de probabilité : l'ensemble total représente tous les résultats possibles de la fonction de hachage, soit 2^256, un nombre astronomiquement grand comportant 77 zéros. Pour donner un ordre de grandeur, le nombre total d'atomes dans l'univers est estimé à seulement 10^82.

Les appareils de minage doivent modifier des bits dans l'entête de bloc sans en altérer le sens fondamental, appliquer la fonction de hachage et déterminer si les résultats sont inférieurs au seuil cible. Le champ nonce existe précisément dans ce but, permettant aux mineurs de partir de zéro et de parcourir les valeurs possibles en incrémentant. Cependant, les appareils de minage modernes, qui fonctionnent à environ 100 térahashs par seconde, épuisent rapidement les quatre milliards de valeurs de nonce possibles, ce qui nécessite de modifier d'autres champs de l'entête tout en préservant l'intégrité sémantique du bloc.

### Mécanismes avancés du minage et distribution du travail

Lorsque l'espace du nonce s'avère insuffisant, les mineurs doivent explorer d'autres stratégies de modification. Le prev-hash ne peut pas être modifié, car il garantit la continuité de la blockchain, et la modification de la racine de merkle exige une extrême prudence puisqu'elle représente un commitment à toutes les transactions du bloc. Le champ time peut être mis à jour une fois par seconde, mais combiné au nonce, cela ne fournit toujours pas un espace de recherche suffisant pour les opérations modernes. La solution consiste à utiliser les deux derniers octets du champ version avec le nonce, ce qui crée environ 300 000 milliards de combinaisons possibles : suffisant pour des appareils individuels, mais insuffisant pour des opérations à grande échelle.

Les grandes opérations de minage, comptant des milliers d'appareils, exigent que chaque unité travaille sur des valeurs différentes afin de ne pas gaspiller de puissance de calcul par des efforts en double. Cela impose de modifier la racine de merkle en changeant les transactions incluses dans les blocs. L'approche la plus pratique consiste à modifier la coinbase (transaction) : la transaction spéciale qui verse la récompense de minage.

La coinbase (transaction) offre de la souplesse dans sa construction : elle contient un champ « extranonce » pouvant atteindre 96 octets, sans aucune signification sémantique. Cet espace d'extranonce peut être partagé entre les pools et les mineurs individuels, les pools réservant généralement les quatre premiers octets à l'identification du mineur tout en laissant les mineurs modifier les octets restants, ce qui garantit que chaque appareil de minage travaille sur des entêtes de bloc uniques.

### Architecture du réseau de minage et limites de Stratum v1

L'écosystème du minage de Bitcoin comprend plusieurs acteurs qui travaillent ensemble. Les fournisseurs de templates, généralement des nœuds Bitcoin core, maintiennent le mempool, construisent les templates de bloc et les distribuent aux mineurs. Dans le minage en pool, le travail est réparti entre les participants grâce à des valeurs d'extranonce uniques, tandis que les pools gèrent les paiements et peuvent contrôler la sélection des transactions. Les pools communiquent principalement l'adresse de paiement et les valeurs d'extranonce afin de garantir des attributions uniques.

Stratum v1, le protocole de minage d'origine, présente de sérieuses limites. Il ne définissait que la communication entre le pool et le mineur, laissant les autres relations non spécifiées, ce qui a obligé les développeurs à procéder par tâtonnements pour assurer la compatibilité. Son encodage JSON ajoute une surcharge de calcul et de bande passante inutile, surtout à grande échelle.

Plus important encore, Stratum v1 centralise entièrement la sélection des transactions au sein des pools, ce qui crée des risques de censure. Comme les mineurs se contentent d'interroger de nouveaux templates et ne peuvent pas influencer le choix des transactions, les pools détiennent un contrôle total sur le contenu des blocs, ce qui sape les principes décentralisés de Bitcoin.

### Stratum v2 : architecture et implémentation

Stratum V2 est issu de la proposition « BetterHash » de Matt Corallo en 2018 et de la collaboration qui a suivi avec Braiins, et répond à des limitations critiques grâce à une refonte complète du protocole. La spécification définit trois protocoles distincts qui fonctionnent de concert : le Template Distribution Protocol, qui régit la communication entre les nœuds Bitcoin et les pools ou mineurs pour le partage des templates ; le Mining Protocol, qui remplace les fonctionnalités de Stratum V1 pour la distribution du travail et la soumission des shares ; et le Job Declaration Protocol, qui permet aux mineurs de sélectionner leurs propres transactions lorsqu'ils le souhaitent.

Le protocole emploie un encodage sophistiqué des messages, fondé sur des formats binaires plutôt que sur JSON, ce qui améliore nettement l'efficacité et réduit la charge de calcul. Chaque type de message reçoit un identifiant unique, et les types de données de longueur variable comportent des en-têtes qui précisent leur longueur, ce qui permet une analyse précise des flux de données entrants. Le mécanisme de cadrage enveloppe chaque message dans un en-tête de longueur fixe contenant le type et la longueur du message, suivi de la charge utile proprement dite, garantissant une identification et un traitement fiables des messages.

Le Job Declaration Protocol représente la fonctionnalité la plus révolutionnaire de Stratum V2 : il permet aux mineurs de sélectionner leurs propres transactions plutôt que d'accepter les choix dictés par le pool. Les mineurs allouent des job tokens, déclarent aux pools le travail qu'ils comptent effectuer, et peuvent fonctionner avec des degrés d'indépendance variables. Cette capacité rend aux mineurs le contrôle de la sélection des transactions, répondant aux préoccupations de centralisation inhérentes à Stratum V1 tout en conservant les avantages du minage en pool pour la distribution des récompenses et la réduction de la variance.

## Au-delà des guerres de protocoles : vers des solutions pratiques

<chapterId>7c45651a-5450-48ba-af57-4d254fca900f</chapterId>

![video](https://www.youtube.com/watch?v=bfLjwmvLSRg)

### La réalité de la centralisation du minage

Le débat actuel entre les différents protocoles de minage passe souvent à côté de l'essentiel concernant la décentralisation du minage de Bitcoin. Alors que les communautés techniques s'opposent sur Stratum v2 face à des alternatives comme Datum, le véritable défi ne réside pas dans les outils eux-mêmes, mais dans la volonté des participants au minage de privilégier la décentralisation plutôt que la commodité et la rentabilité immédiate.

Prenons l'analogie de BitTorrent : lorsqu'il a révolutionné le partage de fichiers en introduisant des réseaux pair-à-pair décentralisés à la place de serveurs centralisés, la percée ne tenait pas aux protocoles sous-jacents, mais au basculement fondamental vers la décentralisation. De même, dans le minage de Bitcoin, le choix du protocole devient secondaire par rapport à l'engagement de mettre réellement en œuvre des solutions décentralisées.

L'état actuel révèle une contradiction flagrante entre les idéaux de décentralisation de Bitcoin et la réalité opérationnelle. Depuis début 2024, environ 90 adresses Bitcoin ont capté tout ce qui sort de la blockchain, et environ 90 % de toutes les récompenses de bloc vont à seulement cinq grands pools. De nombreux pools plus petits, apparemment indépendants, sont en réalité exploités par les mêmes entités, notamment Bitmain, et partagent en coulisses des services de garde.

Cette centralisation dépasse la distribution des récompenses et touche aux fondements de la construction des blocs. Pendant des années, les mineurs ont accepté que les pools contrôlent entièrement la sélection des transactions et la création des block templates, se contentant de fournir de la puissance de calcul sans savoir ce qu'ils minent réellement. Les mantras traditionnels « not your keys, not your coins » et « don't trust, verify » ont été singulièrement absents du minage, où les participants minent sur des templates créés par le pool et reçoivent des paiements issus de sources de financement distinctes plutôt que directement des récompenses de la blockchain.

### L'approche d'Ocean pour une construction décentralisée des templates

Ocean Mining cherche à rétablir la transparence et la souveraineté en permettant aux mineurs d'influencer directement le contenu des blocs tout en bénéficiant des récompenses mutualisées. Contrairement aux pools traditionnels, qui ne révèlent les blocs qu'après leur découverte, Ocean affiche les templates avant le début du minage, ce qui permet aux participants de décider s'ils approuvent les politiques de transaction. Cette visibilité a conduit certains mineurs à quitter des pools par désaccord, tandis que d'autres les rejoignent précisément pour cette approche transparente.

Le pool propose plusieurs options de block template, ce qui démontre un véritable choix pour les mineurs. Elles comprennent le template par défaut de Bitcoin core, une version « all disrespected » qui accepte certaines transactions favorisant la confidentialité, et un template sans données qui exclut les données arbitraires. Des mineurs ont trouvé des blocs avec chacune de ces options, prouvant que des décisions conscientes sur le contenu des blocs sont possibles en pratique.

L'étape suivante est le protocole Datum, qui permet aux mineurs d'exécuter leurs propres nœuds, de s'approvisionner directement en transactions et de construire des templates indépendants. Avec Datum, les mineurs conservent une souveraineté complète sur la création des blocs tout en partageant les récompenses du travail mutualisé, alliant autonomie et stabilité économique.

### Réalités économiques et problème du FPPS

Le modèle de paiement Full Pay Per Share (FPPS) représente l'une des menaces les plus importantes pour la décentralisation du minage de Bitcoin, malgré sa popularité auprès des mineurs en quête d'un revenu régulier. Le FPPS promet des paiements réguliers fondés sur le hashrate, que les pools trouvent ou non des blocs, et fonctionne en pratique comme une assurance qui lisse la variance naturelle du minage de Bitcoin.

Le problème fondamental du FPPS apparaît lorsqu'on considère l'évolution de Bitcoin, passée de subventions de bloc prévisibles à des frais de transaction de plus en plus variables. À ses débuts, la récompense de bloc de 50 pièces, assortie de frais minimes, procurait un revenu prévisible, calculable à partir de la difficulté du réseau et du hashrate individuel. Mais comme les subventions de bloc ont été divisées par deux à plusieurs reprises et que les frais de transaction représentent désormais une part significative des revenus, la prévisibilité qui rendait le FPPS réalisable a disparu.

Les blocs Bitcoin modernes varient considérablement en récompenses totales selon la congestion du réseau, la dynamique du marché des frais, ainsi que les attaques de spam ponctuelles ou les lancements de nouveaux tokens. Cette variabilité rend impossible, pour quelque entité que ce soit, de prédire avec précision le revenu de minage à court terme, et pourtant les fournisseurs de FPPS doivent garantir les paiements quels que soient les résultats réels de la blockchain. La seule manière d'offrir durablement de telles garanties est de prélever des marges substantielles sur les mineurs, c'est-à-dire de leur faire payer le fait d'éviter la variance naturelle de Bitcoin.

L'analyse comparative d'Ocean met en évidence les coûts cachés du FPPS. Même durant des périodes de forte malchance, notamment la découverte de trois blocs vides et de longues périodes sans aucune découverte, les mineurs d'Ocean ont gagné plus de 10 % de plus que leurs homologues des pools FPPS, ce qui suggère que le véritable coût de l'assurance FPPS dépasse largement les frais nominaux annoncés.

### L'innovation de la place de marché des shares

Ocean conçoit une place de marché des shares qui offre aux mineurs une stabilité comparable au FPPS sans centralisation. Au lieu de s'en remettre à des pools de type assurance, les mineurs peuvent vendre leurs shares à des acheteurs qui paient d'avance le droit de recevoir les futures récompenses de bloc lorsque ces shares l'emportent. Ce modèle concilie le besoin des mineurs d'un revenu régulier avec les objectifs de décentralisation de Bitcoin.

Grâce à cette place de marché, les mineurs obtiennent un flux de trésorerie immédiat en vendant leurs shares au fur et à mesure qu'elles sont générées. De leur côté, les acheteurs obtiennent des bitcoins fraîchement minés dont la provenance on-chain est claire, ce qui est précieux à des fins réglementaires. Les utilisateurs du Lightning network peuvent également en profiter, en achetant des shares pour résoudre des problèmes de liquidités en convertissant leur Outbound capacity en bitcoins on-chain à terme.

Ocean coordonne la place de marché mais n'agit jamais comme contrepartie. Les prix sont fixés par l'offre et la demande, contrairement aux pools FPPS qui absorbent tout le risque et ajoutent des marges. Acheteurs et vendeurs négocient en fonction de leur tolérance au risque et de leurs besoins de liquidités, ce qui permet une tarification plus efficace que les modèles à taux fixe.

Cette approche allège aussi l'empreinte on-chain de Bitcoin. Au lieu de nombreux petits paiements aux mineurs, les shares peuvent être regroupées en un plus petit nombre de sorties, ce qui économise de l'espace de bloc tout en préservant les avantages économiques pour les plus petits participants. L'objectif plus large est de réduire le pouvoir des pools centralisés : lorsque les mineurs contrôlent les templates et conservent une interaction directe avec la blockchain, même une centralisation extrême présente un risque minimal pour la souveraineté du réseau.

## Décentraliser le minage de Bitcoin

<chapterId>531f3874-3a91-475a-8269-d00bd23ae910</chapterId>

![video](https://www.youtube.com/watch?v=Xt7fj7uBxCc)

### L'économie de la variance des pools de minage

Les pools de minage existent principalement pour réduire la variance des paiements. Les mineurs solo font souvent face à de longs intervalles entre deux récompenses de bloc, ce qui crée des problèmes de trésorerie rendant l'activité non viable. En mutualisant le hashrate, les blocs sont découverts plus fréquemment et les paiements sont partagés proportionnellement, transformant des récompenses importantes et irrégulières en flux de revenus plus modestes mais constants.

Cette régularité est cruciale pour les mineurs qui ont des dépenses permanentes. Au lieu de gagner 6,25 BTC de manière imprévisible, les participants reçoivent de fréquents paiements partiels proportionnels à leur contribution. Le principe est statistique : plus les participants mettent leurs ressources en commun, plus la variance diminue par rapport à la moyenne, ce qui rend les pools attrayants pour les opérateurs averses au risque qui privilégient un revenu régulier.

Pour fonctionner, les pools doivent valider les shares des mineurs, tenir à jour des bases de données de shares précises, calculer les récompenses de manière équitable grâce à des algorithmes comme PPLNS, et distribuer les paiements aux adresses Bitcoin des mineurs. Dans les configurations centralisées, ces tâches sont simples grâce aux bases de données classiques et aux applications web.

### Fonctions principales et défis du P2P

Les pools de minage accomplissent quatre tâches essentielles : valider les shares, stocker les données des shares, calculer les récompenses avec des algorithmes comme PPLNS, et payer les mineurs. Les pools centralisés gèrent cela facilement avec des bases de données et des applications web.

Dans les configurations pair à pair, ces tâches deviennent plus difficiles. La validation des shares doit empêcher les doublons à travers le réseau, tandis que le maintien d'une base de données de shares cohérente recrée des défis que Bitcoin lui-même résout.

Le calcul des récompenses exige un consensus entre les noeuds, ce qui soulève des problèmes d'accord byzantin. Les paiements sont le point le plus complexe : ils demandent des mécanismes sans confiance pour décider qui exécute les paiements, tout en évitant les doublons ou les échecs.

### P2Pool : un design élégant, des failles fatales

P2Pool a été la première tentative sérieuse de minage entièrement décentralisé, en créant une blockchain de shares. Chaque mineur participant exécutait à la fois un noeud Bitcoin et un noeud P2Pool, et conservait des copies locales de la chaîne de shares enregistrant toutes les contributions. Les mineurs diffusaient les shares à l'aide de protocoles de gossip, de manière similaire à la propagation des transactions Bitcoin.

Cette chaîne de shares fournissait la base de données cohérente et répliquée nécessaire au calcul des récompenses. Tous les noeuds conservaient des copies identiques de l'historique des shares, ce qui permettait de calculer de façon indépendante des distributions de récompenses identiques grâce aux algorithmes PPLNS. Le système atteignait le consensus grâce à la preuve de travail : chaque share s'appuyait sur les précédentes, créant un registre immuable des contributions.

Le mécanisme de paiement de P2Pool était particulièrement innovant : il intégrait toutes les informations de paiement directement dans les transactions coinbase de Bitcoin. Lorsqu'un mineur de P2Pool trouvait un bloc valide, la transaction coinbase incluait automatiquement des sorties rémunérant tous les mineurs participants selon les shares calculées, ce qui éliminait tout besoin de coordination séparée des paiements.

Cependant, P2Pool a fini par échouer à cause de deux problèmes critiques. La structure linéaire de la chaîne de shares créait des situations de concurrence où une seule share pouvait être le « prochain » bloc. Les mineurs dont les shares devenaient orphelines ne recevaient aucune compensation, bien qu'ils aient fourni une preuve de travail valide. La seconde faille fatale était les limites de scalabilité : tous les paiements passaient par les transactions coinbase de Bitcoin, ce qui limitait strictement le nombre de mineurs participants en raison de la taille maximale des blocs.

### Braidpool : une innovation fondée sur les DAG

Braidpool résout le problème des orphelins de P2Pool en remplaçant la chaîne de shares linéaire par un Directed acyclic graph (DAG) de shares. Au lieu d'exiger que les shares forment une chaîne unique, Braidpool permet à plusieurs shares de référencer le même parent, ce qui élimine les situations de concurrence qui créaient les orphelins de P2Pool. Toutes les shares valides sont rémunérées, quelle que soit leur position dans le graphe.

L'innovation la plus significative de Braidpool réside dans son mécanisme de paiement reposant sur les signatures à seuil. Le système utilise des protocoles cryptographiques en deux phases : la génération de clés distribuée crée des clés publiques partagées contrôlées par les participants du pool, et les schémas de signature à seuil permettent à des sous-ensembles de participants de produire des signatures valides sans qu'aucune partie ne contrôle seule les clés privées.

La construction des paiements repose sur des mécanismes sophistiqués de type Layer 2. Les transactions coinbase initiales paient vers des clés publiques à seuil, avec des mécanismes de repli rémunérant des mineurs désignés après des délais d'expiration. Cela incite à un comportement honnête, car toute malveillance conduit un seul mineur à s'approprier la totalité de la récompense du bloc. Les transactions suivantes créent des systèmes d'accumulation off-chain où les récompenses s'accumulent sans consommer d'espace de bloc supplémentaire.

### Radpool : les fournisseurs de services de minage

Radpool reimagines peer-to-peer mining by introducing Mining Service Providers (MSPs) as intermediaries between miners and the consensus layer. This two-tier structure reduces the need for every miner to run a full node. Instead, MSPs handle the complexity of distributed systems while miners connect through familiar Stratum interfaces, lowering technical barriers without sacrificing decentralization.

Sa conception réseau combine des éléments des systèmes centralisés et pair à pair. Les syndicats de MSP maintiennent des bases de données de shares répliquées et gèrent le consensus, tandis que les mineurs se contentent de fournir de la puissance de hachage. Les droits de participation s'obtiennent grâce à une preuve de travail proportionnelle au taux de hachage fourni, ce qui empêche les attaques Sybil en garantissant que l'influence reflète la puissance de minage réelle.

Radpool’s most innovative feature is the integration of Discreet Log Contracts (DLCs). These enable decentralized futures markets for mining rewards, where MSPs can offer Full Pay Per Share contracts that absorb variance risk. Settled atomically through DLCs, these agreements guarantee enforceability and trustless execution, giving miners predictable income while preserving sovereignty.

### Perspectives d'avenir et défis de mise en oeuvre

Braidpool et Radpool font tous deux face à des défis de mise en oeuvre complexes concernant les signatures à seuil et le consensus distribué dans des conditions de réseau adverses. Si les implémentations actuelles sont prometteuses, le passage à l'échelle à des centaines de participants dans le monde reste un problème de recherche ouvert. Le succès exige d'offrir des avantages compétitifs face aux pools centralisés tout en maintenant des niveaux de performance. Une adoption à grande échelle pourrait réduire considérablement la concentration de la puissance de minage, renforçant la décentralisation et la résistance à la censure de Bitcoin tout en préservant les incitations de sécurité de la blockchain.

# Conclusion

<partId>4e9250c8-3a91-409e-9320-a3798e3a0558</partId>

## Évaluations et avis

<chapterId>00e78582-c440-4722-9ef0-0b5c24282aac</chapterId>
<isCourseReview>true</isCourseReview>

## Examen final

<chapterId>83967bbf-d27f-4b69-8747-c20f9a8fedab</chapterId>
<isCourseExam>true</isCourseExam>

## Conclusion

<chapterId>4fb81303-f6af-4a56-97a9-a59ace5d2124</chapterId>
<isCourseConclusion>true</isCourseConclusion>
