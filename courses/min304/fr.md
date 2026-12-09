---
name: Chauffez votre maison tout en minant des bitcoins
goal: Réutiliser un Antminer S9 comme chauffage DIY pour le minage domestique, avec configuration guidée.
objectives:
  - Comprendre les fondamentaux du minage de Bitcoin
  - Se procurer un Antminer S9 d’occasion en toute sécurité
  - Construire le chauffage DIY pour le minage domestique
  - Configurer BraiinsOS+ et rejoindre un pool de minage
---

# Construisez votre premier chauffage Bitcoin DIY

Ce cours est construit autour d’Attakai, un projet DIY pratique qui transforme un mineur S9 d’occasion en chauffage Bitcoin domestique.

Vous commencerez par un aperçu concis du minage de Bitcoin et des réalités de l'industrie du mining, puis vous passerez directement à la construction : se procurer le bon matériel, flasher et configurer BraiinsOS+, configurer le réseau, remplacer les ventilateurs, rejoindre une pool de minage et optimiser les performances en termes de chaleur, de bruit et d'efficacité.

Les guides étape par étape vous accompagnent tout au long du processus afin que vous puissiez construire Attakai à la maison et miner vos premiers sats tout en chauffant votre logement.

+++

# Introduction

<partId>a99dc130-3650-563f-8d42-a0b5160af0ab</partId>

## Aperçu du cours

<chapterId>7ad1abeb-a190-5c85-8bff-44df71331e4d</chapterId>

Bienvenue dans MIN 304, le cours sur le projet Attakai. Jim et Rogzy vous guideront à travers les éléments essentiels du minage de Bitcoin, puis vous accompagneront étape par étape dans la construction de votre Attakai, un chauffage domestique DIY fabriqué à partir d'un S9 d'occasion. Nous espérons que le cours vous sera agréable et que vous vous lancerez dans l'aventure du home mining !

Cette formation vous plonge au cœur de l’industrie du minage de Bitcoin en vous proposant d’en comprendre les aspects théoriques et pratiques. Que vous soyez novice ou déjà familiarisé avec le sujet, ce parcours vous permettra de saisir les enjeux économiques et techniques liés au minage, tout en réalisant un projet pratique de réutilisation d’un ASIC pour le chauffage domestique.

**Section 2 : Le minage, son fonctionnement, son industrie et ses enjeux**  
Dans cette section, nous vous fournirons une compréhension approfondie du minage de Bitcoin. Nous aborderons le fonctionnement technique du minage, son rôle dans le protocole Bitcoin, ainsi que ses implications économiques et géopolitiques. Vous découvrirez également la relation complexe entre le prix du bitcoin et le hashrate, ainsi que les enjeux liés à la souveraineté et à la régulation de cette industrie.

**Section 3 : Home-mining et réutilisation de la chaleur**  
Nous entrerons ensuite dans l’application pratique avec le concept d’Attakai, qui vise à démocratiser le home-mining en transformant des mineurs S9 d’occasion en dispositifs de chauffage domestique. Vous apprendrez à acheter et modifier un ASIC d’occasion, tout en préparant le matériel nécessaire pour les modifications matérielles.

**Section 4 : Modification du logiciel d’un Antminer S9**  
Ici, vous apprendrez à configurer votre Antminer S9 pour un usage domestique. Nous vous guiderons à travers les étapes de configuration d’un bridge Wi-Fi/Ethernet, la réinitialisation de votre appareil, l’installation de BraiinsOS+, et la configuration optimale de celui-ci pour le minage.

**Section 5 : Modification des ventilateurs**  
Afin d’optimiser votre Antminer S9 pour une utilisation en tant que chauffage d’appoint, cette section vous apprendra à remplacer les ventilateurs de l’alimentation et les ventilateurs principaux. Ces modifications sont essentielles pour réduire le bruit et améliorer l’efficacité thermique de l’appareil.

**Section 6 : Paramétrage du chauffage DIY**  
Pour conclure, vous apprendrez à rejoindre une pool de minage et à optimiser les performances de votre Antminer S9. Vous découvrirez comment obtenir un rendement énergétique optimal et miner efficacement vos premiers satoshis.

Alors, prêt à découvrir l’univers du minage de Bitcoin et à relever le défi pratique d’Attakai ? Allons-y !

# Le minage, son fonctionnement, son industrie et ses enjeux

<partId>aa99ef2c-da29-5317-a533-2ffa4f66f674</partId>

## Explication du minage

<chapterId>36a82de7-87ee-5e7a-b69e-48fc30030447</chapterId>


### Le Minage Expliqué : L'Analogie du Puzzle

Pour expliquer de manière simplifiée le concept du [minage](https://planb.academy/resources/glossary/mining), une analogie pertinente peut être employée : celle du puzzle. Tout comme un puzzle, le minage est une tâche complexe à réaliser, mais facile à vérifier une fois complétée. Dans le contexte du minage de Bitcoin, les [mineurs](https://planb.academy/resources/glossary/miner) s'efforcent de résoudre rapidement un puzzle numérique. Le premier mineur à résoudre le puzzle présente sa solution au réseau entier, qui peut alors facilement vérifier sa validité. Cette vérification réussie permet au mineur de valider un nouveau [bloc](https://planb.academy/resources/glossary/block) et de l'ajouter à la Timechain de Bitcoin. En reconnaissance de leur travail, qui implique des coûts significatifs, le mineur est récompensé par un certain nombre de bitcoins. Cette récompense constitue une incitation financière pour les mineurs à continuer leur travail de validation des [transactions](https://planb.academy/resources/glossary/transaction-tx) et de sécurisation du réseau Bitcoin.

![Une pièce de bitcoin dorée sur un fond de pièces de puzzle, rappel de l’analogie du puzzle utilisée pour expliquer le minage.](assets/en/001.webp)

Initialement dans le réseau Bitcoin, la récompense attribuée était de 50 bitcoins toutes les dix minutes, en parallèle à la découverte d'un bloc toutes les dix minutes en moyenne par les mineurs. Cette récompense subit une division par deux tous les 210 000 blocs, soit approximativement tous les quatre ans. Cette rémunération sert de puissante incitation pour encourager les mineurs à participer au processus de minage malgré son coût énergétique. En l'absence de récompense, le minage, coûteux en électricité, serait délaissé, compromettant ainsi la sécurité et la stabilité de l'ensemble du réseau Bitcoin.

La [récompense de minage](https://planb.academy/resources/glossary/block-reward) actuelle est double. D'une part, elle comprend la création de nouveaux bitcoins, étant passée de 50 bitcoins toutes les dix minutes à l'origine à 6,25 bitcoins aujourd'hui (2023). D'autre part, elle inclut les [frais de transaction](https://planb.academy/resources/glossary/transaction-fees), ou frais de minage, des transactions que le mineur choisit d'inclure dans son bloc. Lorsqu'une transaction bitcoin est effectuée, des frais de transaction sont payés. Ces frais fonctionnent comme une sorte d'enchère où les utilisateurs indiquent combien ils sont disposés à payer pour que leur transaction soit incluse dans le bloc suivant. Pour maximiser leur récompense, les mineurs, agissant dans leur propre intérêt, sélectionnent les transactions les plus rentables à inclure dans leur bloc, compte tenu de l'espace limité disponible. Ainsi, la récompense de minage se compose à la fois de la génération de nouveaux bitcoins et des frais de transaction, garantissant une incitation continue pour les mineurs et assurant la pérennité et la sécurité du réseau Bitcoin.

### Les Mineurs et Leurs Outils : Exploration

Le processus de minage consiste à trouver un hash valide acceptable par le réseau Bitcoin. Ce hash, une fois calculé et trouvé, est irréversible, à l'image de patates transformées en purée. Il vérifie une certaine fonction sans possibilité de revenir en arrière. Les mineurs, en compétition, utilisent des machines pour calculer ces hashes. Bien qu'il soit théoriquement possible de trouver ce hash manuellement, la complexité de l'opération rend cette option irréalisable. Les ordinateurs, capables de réaliser ces calculs rapidement, sont donc employés, consommant toutefois une quantité significative d'électricité.

Au commencement, l’ère du CPU dominait, où les mineurs utilisaient leurs ordinateurs personnels pour le minage de Bitcoin. La découverte des avantages des GPU (cartes graphiques) pour cette tâche a marqué un tournant, augmentant substantiellement le [hashrate](https://planb.academy/resources/glossary/hashrate) et réduisant la consommation d’énergie. La progression ne s'est pas arrêtée là, avec l’introduction ultérieure des FPGA (field-programmable gate array / réseau de portes programmables in situ). Les FPGA ont servi de plateforme pour le développement des [ASICs](https://planb.academy/resources/glossary/asic) (application-specific integrated circuit / circuit intégré propre à une application).

![Un ensemble de puces électroniques de formes et tailles variées, illustrant le matériel par lequel sont passés les mineurs, jusqu’aux ASIC.](assets/en/002.webp)

Les ASICs sont des puces, comparables à la puce d’un CPU, cependant, elles sont développées pour effectuer un seul type de calcul spécifique de la manière la plus efficace possible. Autrement dit, un CPU est capable de réaliser une multitude de types de calculs différents sans être particulièrement optimisé pour un type de calcul ou un autre, alors qu’un ASIC sera capable d’effectuer un seul type de calcul, mais de manière très efficace. En l'occurrence, les ASIC Bitcoin sont prévus pour le calcul de l'algorithme [SHA256](https://planb.academy/resources/glossary/sha256).

De nos jours, les mineurs emploient exclusivement des ASICs dédiées à cette opération, optimisées pour tester un nombre maximal de combinaisons avec la plus petite consommation d’énergie possible et le plus rapidement possible. Ces ordinateurs, incapables d’exécuter des tâches autres que le minage de Bitcoin, sont un témoignage palpable de l'évolution continue et de la spécialisation croissante de l'industrie du minage de Bitcoin. Cette constante évolution reflète la dynamique intrinsèque du Bitcoin, où un [ajustement de la difficulté](https://planb.academy/resources/glossary/difficulty-adjustment) garantit la production d’un bloc toutes les dix minutes malgré l'augmentation exponentielle de la capacité de minage.

Pour illustrer l'intensité de ce processus, considérez un mineur typique capable de réaliser 14 TeraHash par seconde, soit 14 000 milliards d'essais chaque seconde pour trouver le hash correct. À l'échelle du réseau Bitcoin, on atteint aujourd'hui environ 300 ExaHash par seconde, soulignant la puissance collective mobilisée dans le minage de Bitcoin.

### Ajustement de la difficulté:

L'ajustement de la difficulté est un mécanisme crucial dans le fonctionnement du réseau Bitcoin, garantissant que les blocs sont minés en moyenne toutes les 10 minutes. Cette durée est une moyenne, car le processus de minage est en réalité un jeu de probabilités, semblable au lancer de dés en espérant obtenir un nombre inférieur au nombre défini par la difficulté. Tous les 2016 blocs, le réseau ajuste la difficulté de minage en fonction du temps moyen nécessaire pour miner les blocs précédents. Si le temps moyen est supérieur à 10 minutes, la difficulté est réduite, et inversement si le temps moyen est inférieur, la difficulté est augmentée. Ce mécanisme d’ajustement assure que le temps de minage des nouveaux blocs reste constant dans le temps, indépendamment du nombre de mineurs ou de la puissance de calcul globale du réseau. C’est pour cette raison que la [Blockchain](https://planb.academy/resources/glossary/blockchain) de Bitcoin est également appelée Timechain.

![Difficulté de minage de Bitcoin de 2014 à 2023 : forte chute après l’interdiction chinoise de 2021, puis rapide reprise et nouvelle hausse.](assets/en/003.webp)

- Exemple de la Chine:
  Le cas de la Chine illustre parfaitement ce mécanisme d’ajustement de la difficulté, riche en énergie abondante et bon marché, elle était le hub principal mondial du minage de Bitcoin. En 2021, le pays a brusquement interdit le minage de Bitcoin sur son territoire, entraînant une chute massive du hashrate global du réseau Bitcoin, de l'ordre de 50%. Cette diminution rapide de la puissance de minage aurait pu perturber gravement le réseau Bitcoin, en augmentant le temps moyen de minage des blocs. Cependant, le mécanisme d’ajustement de la difficulté est intervenu, réduisant la difficulté de minage pour garantir que la fréquence de minage des blocs reste en moyenne à 10 minutes. Ce cas démontre l’efficacité et la résilience du mécanisme d’ajustement de la difficulté de Bitcoin, qui assure la stabilité et la prévisibilité du réseau, même en cas de changements brusques et importants dans le paysage du minage mondial.

### Évolution des Machines de Minage de Bitcoin

Concernant l'évolution des machines de minage de Bitcoin, il est primordial de souligner que le contexte est plus orienté vers un business model traditionnel. Les mineurs tirent leurs revenus de la validation des blocs, une tâche dont la probabilité de succès est relativement basse. Le modèle de machine actuellement en usage, le Antminer S9, bien qu'étant un modèle plus ancien lancé vers 2016, demeure en circulation sur le marché de l'occasion, se négociant entre 100€ et 200€. Cependant, le prix des machines de minage varie en fonction de la valeur du Bitcoin, et un modèle plus récent, le Antminer S19, est actuellement estimé à environ 3000€.

Face à l'évolution technologique constante dans le domaine du minage, les professionnels doivent se positionner de manière stratégique. L'industrie du minage est rythmée par des innovations continuelles, comme le démontre la sortie récente de la version J du S19, et celle anticipée du S19 XP, offrant des capacités de minage nettement supérieures. De plus, les améliorations ne sont pas uniquement liées aux performances brutes des machines. Par exemple, le nouveau modèle S19 XP utilise un système de refroidissement par liquide, une modification technique qui permet une amélioration significative de l'efficience énergétique. Bien que l'innovation reste une constante, les gains d'efficience futurs seront probablement moindres par rapport à ceux observés jusqu'à présent, en raison de l'atteinte d'un certain seuil d'innovation technologique.

![Difficulté de minage de Bitcoin en échelle logarithmique, 2009 à 2020, en hausse à chaque génération de matériel : CPU, GPU, FPGA, puis ASIC.](assets/en/004.webp)

En conclusion, l'industrie du minage de Bitcoin continue de s'adapter et de se développer, les acteurs du domaine doivent anticiper des gains d'efficience, plus limités à l'avenir, et ajuster leurs stratégies en conséquence. Les avancées technologiques futures, bien qu'encore présentes, se feront probablement à une échelle plus réduite, reflétant une maturité croissante du secteur.

## L'industrie du minage

<chapterId>0896dfc1-c97e-5bec-9bf1-8c20b3388a2c</chapterId>


### Les Pools de Minage

À l’heure actuelle, le minage de Bitcoin a évolué pour devenir une industrie sérieuse, substantielle, avec de nombreux acteurs désormais publics et un nombre croissant de mineurs significatifs. Cette évolution a rendu le minage presque inaccessible pour les petits acteurs en raison du coût élevé associé à l'acquisition de nouvelles machines de minage. La question se pose donc de la distribution du hashrate parmi divers acteurs du marché. La situation est complexe, car il est essentiel d’examiner à la fois la répartition du hashrate parmi différentes sociétés et parmi différentes [pools de minage](https://planb.academy/resources/glossary/pool-mining).

![Illustration d’un paysage de minage avec machines, panneaux solaires et piles de bitcoins, pour introduire la répartition du hashrate.](assets/en/005.webp)

Une pool de minage est un regroupement de mineurs qui unissent leurs ressources de calcul pour augmenter leurs chances de minage. Cette coopération est nécessaire car une petite machine de minage isolée est en compétition avec des géants de l'industrie, réduisant ses chances de succès à un niveau négligeable. Le minage fonctionne selon un principe de loterie, et les chances de gagner un bloc (et donc la récompense en Bitcoin) toutes les dix minutes sont extrêmement faibles pour un petit mineur individuel. En se regroupant en pools, les mineurs peuvent combiner leur puissance de calcul, trouver des blocs plus fréquemment et distribuer ensuite les récompenses de manière proportionnelle à la contribution de chaque mineur à la pool.

Par exemple, si une pool trouve un bloc et remporte 6,25 bitcoins, un mineur contribuant à 1% de la puissance de calcul totale de la pool recevrait 1% des 6,25 bitcoins gagnés. Cependant, il est à noter que les pools de minage prennent généralement une petite commission (généralement autour de 2%) pour couvrir les coûts de fonctionnement de la coopérative.

### Les softwares utilisées par l'industrie

Dans le contexte du minage de Bitcoin, le rôle des logiciels est tout aussi crucial que le matériel. Un exemple de ceci est illustré par le rôle de Bitmain, le fabricant prolifique qui a mis au point l'Antminer S9. En plus du matériel de minage, l'industrie repose fortement sur les pools de minage collaboratifs, tels que Braiinspool, qui contrôle environ 5% du hashrate global du réseau Bitcoin.

Les acteurs de cette industrie cherchent continuellement à augmenter l'efficience à travers le hardware et le software. Par exemple, un logiciel populaire utilisé dans ce contexte est BraiinsOS Plus. Ce logiciel remplace le système d'exploitation d'origine de la machine de minage, permettant ainsi d'exécuter les mêmes opérations de manière plus efficiente. Avec un tel logiciel, un mineur peut augmenter l'efficience de sa machine de 25%. Cela signifie que pour une quantité d'électricité équivalente, la machine peut produire 25% de hashrate supplémentaire, augmentant ainsi les récompenses reçues par le mineur. Cette optimisation logicielle est un élément essentiel de la compétitivité dans le minage de Bitcoin, démontrant l'importance d'une approche intégrée, combinant à la fois des améliorations matérielles et logicielles pour maximiser l'efficacité et les rendements.

### La régulation et le tarif d'electricité

Comme observé en Chine et ailleurs, la régulation influence considérablement le minage. Bien qu'il n’y ait pas de mineurs significatifs en France, la régulation et les tarifs d'électricité élevés en Europe constituent des obstacles importants. Les mineurs sont continuellement à la recherche d'électricité à moindre coût pour maximiser leurs gains. Ainsi, le coût élevé de l'électricité en Europe et en France ne favorise pas l'attraction des mineurs dans ces régions.

Les mineurs ont tendance à se diriger vers des endroits avec des tarifs d'électricité bas, souvent dans des pays émergents ou des pays avec des surplus énergétiques. Par exemple, une grande partie du hashrate mondial se situe au Texas, aux États-Unis. Le Texas possède un réseau électrique indépendant, ne partageant pas ses ressources énergétiques avec les autres États. Cette particularité oblige le Texas à produire souvent plus d'électricité que nécessaire pour éviter toute pénurie, créant ainsi un surplus. Les mineurs de Bitcoin tirent parti de cette surproduction en s’installant au Texas, où ils peuvent miner des bitcoins à des tarifs d'électricité très bas lors des périodes de surplus énergétique. Cette situation démontre l'influence significative des régulations et des tarifs d'électricité sur le minage de Bitcoin, soulignant l'importance de ces facteurs dans la décision des mineurs sur l’emplacement de leurs opérations de minage.

### Où vont les mineurs et la gestion de l'énergie?

En soulignant l'impact des mineurs de bitcoins dans le monde de l'énergie, la trajectoire est claire: ces acteurs sont constamment à la recherche de sources d'électricité bon marché, souvent celles qui sont gaspillées ou inexploitées. Ce phénomène est manifeste dans les régions dotées de nouvelles infrastructures électriques, comme celles équipées de barrages hydroélectriques récents.

Prenons un exemple. Dans un pays en cours de construction d’un barrage, la production d'électricité démarre souvent avant que les lignes de distribution ne soient entièrement opérationnelles. Ce décalage peut engendrer un coût considérable et décourager l'investissement dans de tels projets d'infrastructure. Cependant, les mineurs de bitcoins peuvent intervenir comme une source de demande flexible, prêts à consommer cette électricité "orpheline", aidant ainsi à amortir les coûts d'infrastructure. L'implication ici est qu'on peut ainsi rentabiliser immédiatement de nouvelles installations, favorisant la création de nouvelles sources d'électricité. Ce principe s'applique également à des échelles plus petites. Que ce soit un particulier utilisant un générateur hydroélectrique sur une petite rivière ou un foyer équipé de panneaux solaires, l'excédent d'électricité produit peut être utilisé pour alimenter une opération de minage de bitcoins.

En France, par exemple, les surplus d'électricité des panneaux solaires sont réinjectés dans le réseau et les producteurs sont rémunérés par un crédit de consommation de la part d'EDF. De manière similaire, on peut imaginer un mineur opérant sur ces surplus d'électricité, s'éteignant lorsque la demande locale égale l'offre. Bien qu'il puisse sembler égoïste de privilégier la production de bitcoins plutôt que de soutenir le réseau électrique local, cela présente un autre angle : la stabilisation du réseau électrique. La gestion complexe des surplus d'électricité, avec parfois même des coûts associés à leur élimination, peut être grandement simplifiée. Les mineurs de bitcoins peuvent absorber ces surplus, agissant comme un tampon flexible, ajustant la demande plutôt que l'offre. Dans un monde où la production d'électricité à partir de sources renouvelables (peu pilotables) est en augmentation constante, les mineurs peuvent jouer un rôle clé pour assurer l'équilibre de nos réseaux électriques, tout en profitant de l'électricité bon marché ou excédentaire pour alimenter leurs opérations de minage.

### La centralisation du minage

La centralisation du minage est abordée comme un défi majeur. De grands acteurs, tels que Foundry, dominent le marché, ce qui peut potentiellement entraîner la censure des transactions. Cette centralisation peut également rendre le réseau vulnérable à des attaques, notamment l'[attaque des 51%](https://planb.academy/resources/glossary/51-percent-attack), où un acteur ou un groupe contrôle plus de 50% de la puissance de hachage du réseau, leur permettant ainsi de contrôler et de manipuler le réseau.
Risque de Régulation. Il est souligné que si un pays comme les États-Unis décidait de réguler ou d'interdire certaines transactions Bitcoin, cela pourrait avoir un impact considérable sur le réseau, en particulier si une grande partie de la puissance de hachage est centralisée dans ce pays.

![Part des blocs par pool de minage : Foundry USA à 29,8 % et AntPool à 25,2 % minent plus de la moitié, signe de centralisation.](assets/en/006.webp)

Pour lutter contre cette centralisation, différentes stratégies sont abordées:

- Home Mining: L'idée du Home Mining est fondée sur la décentralisation de l'activité minière. Elle encourage les individus à participer à l'activité de minage depuis leur domicile, répartissant ainsi plus largement le hashrate.
- [Stratum V2](https://planb.academy/resources/glossary/stratum-v2) : Le protocole Stratum V2 offre une autre approche. Contrairement à son prédécesseur, Stratum V2 permet aux mineurs de choisir les transactions à inclure dans les blocs qu'ils minent. Cette capacité renforce la résistance à la censure et diminue la capacité des grandes pools de minage à dominer le réseau. En donnant plus de pouvoir aux mineurs individuels, le protocole Stratum V2 peut jouer un rôle déterminant dans la lutte contre la centralisation du hashrate.
  Open-Sourcing des Logiciels de Minage
- L’open-sourcing des logiciels de minage: Ceci est une autre stratégie potentiellement efficace. En rendant les logiciels de minage accessibles à tous, les petits mineurs auraient les mêmes opportunités que les grandes entreprises de minage pour participer et contribuer au réseau de blockchain. Cette démarche encouragerait une distribution plus large du hashrate, contribuant ainsi à la décentralisation du réseau.
- Diversification des Acteurs et de la Géographie: Encourager la participation de divers acteurs de différentes zones géographiques au minage de cryptomonnaies peut aussi s’avérer efficace. En diversifiant géographiquement le hashrate, il devient plus difficile pour un seul acteur ou pays d'exercer un contrôle ou une influence disproportionnée sur le réseau. Cette approche peut contribuer à protéger le réseau contre les attaques potentielles et renforcer sa décentralisation.

La conclusion générale est que la décentralisation est cruciale pour la sécurité et la résilience du réseau Bitcoin. Bien que la centralisation puisse offrir des avantages en termes d'efficacité, elle expose le réseau à des risques significatifs, notamment la censure et les attaques des 51%. Des initiatives comme Attakai et l'adoption de nouveaux protocoles comme Stratum V2 sont des étapes importantes vers la décentralisation et la protection du réseau Bitcoin contre ces menaces.

## Les nuances de l'industrie du minage

<chapterId>7b9ee427-316a-54e3-a2d4-4ea97839a31b</chapterId>


### Le principe de Attakai

Dans le contexte actuel, la pratique du minage de Bitcoin en S9 peut paraître complexe, mais une analyse plus profonde ouvre la voie à des alternatives innovantes. Le principe d'Attakai se base sur une réflexion concernant l'utilisation des installations de minage dans divers types de bâtiments, tels que les écoles ou les hôpitaux. L'idée maîtresse est de disposer quelques machines de minage en divers endroits, permettant ainsi de réutiliser la chaleur émise par ces machines pour chauffer les établissements. En optant pour des modèles tels que les S19, plus performants, il serait possible de répartir l’activité de minage, favorisant ainsi une meilleure performance globale tout en contribuant utilement à la société. Cette initiative viserait à concurrencer les grandes installations minières centralisées en utilisant la chaleur dégagée par les machines de minage de façon productive et efficiente.

L'initiative Attakai découle d’une expérimentation personnelle de minage à domicile, réalisée par deux amis désireux de participer activement au réseau de Bitcoin. Ils se heurtèrent à des obstacles majeurs, tels que le niveau sonore élevé des équipements de minage, conçus pour une utilisation industrielle et non domestique. Pour pallier ce problème, des modifications matérielles furent apportées aux machines de minage. Des ventilateurs plus performants et silencieux remplacèrent les équipements d’origine, rendant ainsi le minage à domicile plus accessible et moins dérangeant. De plus, l'ajout d'un adaptateur Wi-Fi élimina le besoin d'une connexion par câble Ethernet, simplifiant davantage le processus de minage à domicile. L’hiver, ces mineurs modifiés furent utilisés comme source de chauffage, transformant une nuisance en bénéfice.

En exposant leur projet à la communauté Bitcoin et face à l'intérêt suscité, les inventeurs d’Attakai décidèrent de publier des guides détaillés sur la plateforme Découvre Bitcoin, permettant ainsi à quiconque de reproduire leur expérience de minage à domicile. Ils envisagent désormais d’élargir ce concept au-delà du cadre domestique. L'objectif est de démontrer comment un mineur modifié peut être transformé en un chauffage d'appoint silencieux utilisable pendant l’hiver, offrant une transition douce vers une seconde partie de formation consacrée à la mise en place pratique de ces modifications, illustrée par des vidéos explicatives. La question demeure cependant de savoir si cette initiative peut être étendue à une échelle plus grande, proposant ainsi une alternative réaliste et durable aux structures de minage centralisées actuelles.

![Un Antminer S9 avec un ventilateur orange sur une table en bois près d’une plante : le mineur domestique qu’Attakai transforme en chauffage silencieux.](assets/en/007.webp)

### La limite de cette décentralisation?

Bien que l'idée de décentralisation du minage via l'utilisation productive de la chaleur produite semble prometteuse, elle comporte certaines limites et des questions demeurent. Les établissements très énergivores, tels que les saunas et les piscines, pourraient bénéficier de ce concept en utilisant la chaleur produite par les mineurs pour chauffer l'eau de leurs installations. Cette pratique est déjà mise en œuvre par certains membres de la communauté Bitcoin, qui explorent différentes méthodes pour utiliser efficacement la chaleur générée par les équipements de minage. Par exemple, une salle des fêtes pourrait théoriquement être chauffée par trois ou quatre S19, chacun consommant 3000 watts et produisant une quantité équivalente de chaleur.

Cependant, il convient de souligner que la consommation d'énergie et la production de chaleur sont équivalentes, que l'énergie soit utilisée par un radiateur électrique ou un mineur. Pour un kilowatt d'électricité utilisé, la quantité de chaleur produite sera la même dans les deux cas. La différence réside dans le fait que le mineur fournira non seulement la chaleur mais également une récompense en bitcoin, offrant ainsi une incitation économique à utiliser un mineur plutôt qu’un simple radiateur électrique. Cette récompense supplémentaire pourrait contribuer à atténuer les préoccupations liées à la consommation d'énergie élevée des mineurs.

La question de l'efficacité et de la faisabilité à long terme de l'utilisation des mineurs de bitcoin pour le chauffage reste ouverte. Les innovations continues dans le hardware de minage et dans les technologies de chauffage peuvent potentiellement ouvrir de nouvelles voies pour une utilisation plus efficace de la chaleur générée par le minage, contribuant ainsi à la viabilité de cette approche à l'avenir.

### Pourquoi avoir des Récompenses en BTC?

La question de la récompense en bitcoin plutôt qu’en une autre devise est essentielle dans le système imaginé par [Satoshi Nakamoto](https://planb.academy/resources/glossary/nakamoto-satoshi). La création du Bitcoin se caractérise par un plafond fixe de 21 millions d'unités. L'objectif était de trouver un moyen équitable de distribuer ces unités nouvellement créées. Les mineurs, en fournissant leur puissance de calcul pour sécuriser le réseau, en rendant toute attaque de plus en plus coûteuse, protègent ainsi efficacement le réseau Bitcoin. En retour de cette contribution cruciale, ils sont récompensés par les nouveaux bitcoins créés, facilitant ainsi la distribution des coins dans l'écosystème.

C'est un système gagnant-gagnant. Les mineurs sont rémunérés à la fois pour la sécurisation du réseau et l'approbation des transactions. Les nouveaux bitcoins créés sont donnés comme une incitation pour renforcer la sécurité, et les frais de transaction sont un revenu supplémentaire pour avoir approuvé les transactions. Ces deux éléments combinés constituent la récompense totale pour le minage. La question du futur du minage se pose en raison de la réduction programmée des récompenses de minage, diminuant de moitié tous les quatre ans, un événement connu sous le nom de "[halving](https://planb.academy/resources/glossary/halving)". D'ici 2032, la récompense du bloc sera inférieure à un bitcoin, et en 2140, aucun nouveau bitcoin ne sera créé. À ce stade, les mineurs dépendront uniquement des frais de transaction pour leur rémunération. Le réseau Bitcoin devra soutenir une grande quantité de transactions, avec des frais suffisamment élevés, pour assurer la rentabilité du minage.

La montée du [Lightning Network](https://planb.academy/resources/glossary/lightning-network), permettant des transactions rapides et à faible coût en dehors de la chaîne principale de Bitcoin, soulève des questions sur l'avenir du minage. Le Lightning Network a le potentiel de réduire considérablement les frais de transaction, impactant ainsi le revenu des mineurs. Cependant, cela dépendra de l'adoption et de l'utilisation du Lightning Network par rapport au réseau Bitcoin principal. Dans un scénario pessimiste, les mineurs pourraient trouver rentable de miner même à perte, s'ils ont amorti leurs coûts et ont accès à une électricité bon marché. Dans un scénario plus optimiste, les frais de transaction sur le réseau Bitcoin principal pourraient rester suffisamment élevés pour maintenir la rentabilité du minage.

### Que devrait-on mettre dans un Bloc Bitcoin?

Concernant la question de ce qui devrait être inclus dans un bloc Bitcoin, il est crucial de considérer la nature complémentaire des différentes couches du réseau Bitcoin. Bien que le Lightning Network puisse permettre des transactions plus rapides et moins coûteuses, il dépend toujours de la couche de base du Bitcoin, souvent appelée « settlement layer », pour l’ouverture et la fermeture des [canaux de paiement](https://planb.academy/resources/glossary/payment-channel).

Avec la croissance attendue du Lightning Network et l'augmentation conséquente des ouvertures et fermetures de canaux, l'espace dans les blocs Bitcoin deviendra de plus en plus précieux. La communauté Bitcoin a déjà tendance à valoriser la préservation de cet espace, reconnaissant sa limitation intrinsèque. Cette prise de conscience a donné lieu à des discussions sur l’utilisation légitime ou non de l'espace des blocs, avec des préoccupations concernant le « spam » sur la blockchain par des transactions considérées comme non essentielles.

![Les transactions d’un bloc dessinées en carrés colorés de tailles variées qui remplissent l’espace : l’espace de bloc est une ressource rare.](assets/en/008.webp)

La spéculation grandit sur la future utilisation de l'espace des blocs, mais il est généralement admis que c'est une ressource rare qui devrait être utilisée judicieusement. Malgré l'envie de le combler, il est essentiel de le préserver pour assurer la viabilité à long terme du réseau Bitcoin, anticipant une augmentation future de la demande d'espace dans les blocs. Comme dans tout marché libre, l’offre et la demande réguleront l'utilisation de l'espace des blocs. Avec une offre limitée, les parties prenantes devront faire des choix éclairés sur l'utilisation de cet espace précieux pour garantir l’efficacité et la sécurité du réseau Bitcoin à long terme.

## Le minage dans le protocole bitcoin

<chapterId>879a66b0-c20a-56b5-aad0-8a21be61e338</chapterId>


Le rôle des mineurs dans le réseau Bitcoin a fait l'objet d'un débat intense pendant la guerre des blocs. Bien qu'essentiels pour la sécurité et la fonctionnalité du réseau, les mineurs ne détiennent pas nécessairement le pouvoir ultime dans l'écosystème Bitcoin. L'équilibre entre les mineurs, les [nœuds](https://planb.academy/resources/glossary/node) et les utilisateurs finaux garantit l'intégrité et la distribution du réseau.

### La guerre des blocs

Lors de la guerre des blocs, de nombreux mineurs étaient opposés à certaines évolutions du réseau, démontrant une tension entre les différents acteurs de l'écosystème. La question reste de savoir comment équilibrer le pouvoir entre les mineurs, les nœuds et les utilisateurs pour assurer la sécurité à long terme de Bitcoin.
Sécurité et Équilibre de Pouvoir

![Deux équipes tirent à la corde entre un drapeau Bitcoin et un drapeau Bitcoin Cash, illustrant la tension de la guerre de la taille des blocs.](assets/en/009.webp)

Le dilemme de la sécurité de Bitcoin repose sur un équilibre délicat. Bien que les mineurs jouent un rôle essentiel dans la validation et la création de blocs, les nœuds maintiennent l'intégrité en vérifiant et en validant les transactions et les blocs. Un bloc incorrect ou frauduleux sera refusé par les nœuds, censurant ainsi le mineur et préservant la sécurité du réseau. Le pouvoir est également détenu par les nœuds et les utilisateurs du réseau Bitcoin. Les nœuds ont le pouvoir de vérification et de validation, tandis que les utilisateurs ont le pouvoir de choisir quelle chaîne de blocs utiliser. Cette distribution de pouvoir assure la distribution et l'intégrité du réseau Bitcoin.

La guerre des blocs a révélé l'incertitude et la tension inhérentes à la gestion du réseau Bitcoin. Bien que [Bitcoin Core](https://planb.academy/resources/glossary/bitcoin-core) soit actuellement la chaîne dominante, le débat sur la gouvernance et la gestion du réseau persiste.

En fin de compte, la responsabilité est partagée entre tous les acteurs du réseau Bitcoin. Une diminution du nombre d'utilisateurs, de nœuds ou de mineurs pourrait affaiblir le réseau, augmentant le risque de centralisation et de vulnérabilité aux attaques. Chaque acteur contribue à la robustesse et à la sécurité du réseau, renforçant l'importance de maintenir un équilibre de pouvoir et de responsabilité.

### Le pouvoir des mineurs

L'élégante théorie du jeu de Satoshi Nakamoto a établi une situation où chaque acteur du réseau Bitcoin est incité à agir correctement pour protéger à la fois ses propres intérêts et ceux des autres participants. Cela crée un équilibre où le mauvais comportement peut être réprimandé, renforçant ainsi la sécurité et la stabilité de l'ensemble du système. Malgré cet équilibre, les États restent une menace potentielle. Comme l'indique la présentation à Surfing Bitcoin 2022, les États peuvent tenter d'attaquer l'industrie du minage, exposant le réseau Bitcoin à des risques de centralisation et d'attaque. Des scénarios hypothétiques comme une attaque militaire ciblant les installations de production de matériel de minage prouvent l'importance de la diversification géographique et industrielle pour la résilience du réseau Bitcoin.

![Un ouvrier en casque de chantier et t-shirt Bitcoin marche entre des rangées de machines dans une ferme de minage.](assets/en/010.webp)

La centralisation de la production de matériel de minage en Chine pose un autre risque. Un refus d'exporter des machines de minage ou une accumulation de hashrate pour une potentielle attaque 51% par la Chine soulignent la nécessité d'une production diversifiée des matériels de minage. Face à ces risques, la communauté Bitcoin explore activement des solutions. Des entreprises comme Intel envisagent de produire des équipements de minage aux États-Unis, contribuant à la distribution de la production. D'autres initiatives, comme celle de Block avec son Mining Development Kit (MDK) open source, visent à diminuer les monopoles de la conception et la production de matériel de minage, permettant une distribution plus large du hashrate. Au cœur de ces discussions se trouve la mission fondamentale de Bitcoin: être un réseau d’échange de valeur résistant à la censure. La communauté Bitcoin s'efforce constamment de renforcer la distribution, la résistance à la censure et l'anti-fragilité du réseau, rejetant des propositions telles que le passage au proof of stake, qui ne s'alignent pas sur ces principes fondamentaux.

### Le Lien physique de la preuve de travail vs la Preuve d'enjeu

Le [Proof of Work](https://planb.academy/resources/glossary/proof-of-work) (PoW) est essentiel car il représente le lien physique entre le monde réel et Bitcoin. Bien que les bitcoins soient immatériels, leur production nécessite une énergie tangible, établissant ainsi un lien direct avec le monde physique et réel. Cette connexion assure que la production et la validation des bitcoins et des blocs ont un coût énergétique réel, ancrant ainsi le réseau Bitcoin dans la réalité physique et empêchant sa domination complète par des entités puissantes. Le PoW agit comme un rempart contre la centralisation, en veillant à ce que la participation au réseau et à la validation des transactions nécessitent un investissement en ressources tangibles. Cela empêche la monopolisation du réseau par des entités qui pourraient autrement prendre le contrôle sans aucune barrière d'entrée significative, assurant ainsi une distribution plus équitable du pouvoir et de l'influence au sein du réseau Bitcoin.

![La preuve de travail figurée par un mineur à la pioche, la preuve d’enjeu par un homme tenant une clé près d’un coffre : travail contre capital détenu.](assets/en/011.webp)

### Les Limites du Proof of Stake

D'un autre côté, le Proof of Stake (PoS), bien qu'il permette la participation à petite échelle, ne garantit pas une protection équivalente contre la centralisation. Dans un réseau PoS, ceux qui détiennent déjà une grande quantité de la monnaie ont un pouvoir disproportionné, reflétant les inégalités de pouvoir existantes dans la société en général. Cette dynamique pourrait potentiellement perpétuer la centralisation et la concentration du pouvoir entre les mains de quelques-uns, contrairement aux objectifs fondamentaux de distribution du réseau Bitcoin. L’argument selon lequel tout le monde peut participer au PoS, même à petite échelle, en se joignant à des pools, n'est pas nécessairement solide. Dans un réseau PoW, même un petit contributeur, avec un équipement modeste, peut participer activement et contribuer à la sécurité et à la distribution du réseau.

### Récapitulatif

Pour récapituler, les mineurs fortifient le réseau Bitcoin contre la censure en utilisant de l'électricité pour calculer la preuve de travail du Bitcoin, et sont récompensés par de nouveaux bitcoins et les frais de transaction. Avec la professionnalisation de l’industrie, différents acteurs émergent, jouant divers rôles, de la création des puces à la gestion des [fermes de minage](https://planb.academy/resources/glossary/mining-farm). Par ailleurs, la finance intervient aussi, exerçant un contrôle, en décidant qui survit pendant les différentes phases du marché. La problématique de la centralisation subsiste, avec les entités les plus riches dominant potentiellement le marché. Toutefois, des alternatives sont en cours de développement au niveau matériel et logiciel. Il appartient à chaque individu d’agir et de contribuer à la distribution du réseau. Bitcoin représente une occasion inouïe non seulement en termes de liberté, mais aussi d'indépendance énergétique. Malgré les controverses autour de sa consommation d'électricité, Bitcoin offre un incitatif économique pour une transition vers une utilisation plus rationnelle et abondante de l'énergie, concrétisant ce qui était auparavant un idéal écologique.

## Prix du bitcoin et hashrate, une corrélation ?

<chapterId>e6676214-007c-5181-968e-c27536231bd6</chapterId>


### Hashrate, prix et rentabilité

Le taux de hachage actuel, bien que le prix du Bitcoin soit à 30 000$ par rapport à son précédent sommet de 69 000$, souligne le lien tangible entre le minage et le monde réel. Les périodes de hausse des prix (bull market) entraînent une forte demande de minage de Bitcoin et une augmentation des commandes de machines auprès de fabricants tels qu'Avalon et Bitmain. Cependant, la production et la livraison ne sont pas instantanées, créant une inadéquation entre une demande accrue et une disponibilité ultérieure. Cela peut conduire à la livraison de machines commandées pendant un bull market dans un marché en baisse, opposant une asymétrie notable entre un prix bas et un taux de hachage élevé.

Cette situation illustre également la résilience du Bitcoin, souvent évaluée en fonction de son prix. Toutefois, une analyse plus profonde de la santé du Bitcoin nécessite l'examen de son taux de hachage, qui mesure les calculs par seconde dans le réseau Bitcoin. Alors que le prix du Bitcoin fluctue, son coût, lié à l'électricité nécessaire pour faire fonctionner les machines de minage, reste essentiel pour comprendre la dynamique du marché. En se concentrant sur le coût plutôt que sur le prix, on obtient une perspective plus cohérente sur la stabilité et la viabilité à long terme du Bitcoin. En général, le coût du Bitcoin est proportionnel à son prix, offrant une meilleure compréhension des fluctuations de prix et des perspectives futures.

![Graphique Newhedge du hashrate et du prix de Bitcoin, 2009 à 2023 : le hashrate continue de grimper même quand le prix recule.](assets/en/012.webp)

### Taux de Hachage et Récompense

Le minage établit un prix plancher pour le Bitcoin, sous lequel les mineurs vendraient à perte. Le coût du minage influence considérablement le prix, comme illustré par l'interdiction du minage en Chine, où le taux de hachage et le prix ont chuté de manière significative, mais ont rapidement été récupérés. Se focaliser uniquement sur le prix peut être trompeur. L'étude du coût, via des calculateurs de rentabilité, offre une perspective plus équilibrée. Cependant, le marché peut se comporter de manière irrationnelle, les mineurs pouvant être contraints de vendre à perte, abaissant potentiellement le prix sous le coût de minage. Pour évaluer la santé du Bitcoin et sa décentralisation, une équation intégrant divers facteurs, tels que le nombre de nœuds et le prix, pourrait être développée. Cette approche pourrait fournir une analyse plus nuancée du Bitcoin par rapport aux discussions basées uniquement sur le prix.

### Miner pour le profit ou pour le réseau ?

La question est profonde et englobe plusieurs dimensions du minage de Bitcoin. L'équilibre entre la recherche de profit et la contribution à la sécurité et à la distribution du réseau Bitcoin est un dilemme constant pour les mineurs. Le débat se poursuit dans la communauté Bitcoin, avec des arguments solides de chaque côté.

- Miner pour le profit:

  - Pour : Les mineurs sont naturellement attirés par le potentiel de gain qu'offre le minage de Bitcoin. L'investissement dans des équipements de minage coûteux peut être rentabilisé par les récompenses de minage et les frais de transaction, surtout lorsque le prix du Bitcoin est élevé.
  - Contre : La recherche de profit peut mener à la centralisation du pouvoir de hachage si seules quelques grandes entreprises peuvent se permettre d'investir dans des équipements de minage haut de gamme. De plus, la consommation d'énergie du minage pour le profit peut avoir un impact environnemental significatif.

- Miner pour le réseau:

**Pour** : Miner pour contribuer à la sécurité et à la décentralisation du réseau Bitcoin est une initiative noble. Cela aide à renforcer la résilience du réseau et à résister à la censure et aux attaques.
**Contre :** Sans un incitatif financier suffisant, il peut être difficile pour les mineurs de continuer à soutenir le réseau, surtout s'ils opèrent à perte.

L'initiative Attakai met en avant l'importance de la contribution au réseau tout en offrant des solutions pour rendre le minage plus accessible et moins nuisible. La possibilité de miner chez soi, avec du matériel plus abordable et des solutions pour réduire la nuisance sonore, peut aider à démocratiser le minage de Bitcoin. Elle encourage ceux qui sont intéressés par le Bitcoin non seulement à investir et à détenir des bitcoins, mais aussi à participer activement à la sécurisation du réseau. En fournissant des équipements testés et des guides pour l'assemblage et l'installation, Attakai facilite l'entrée dans le monde du minage de Bitcoin. Il encourage également l'innovation et les améliorations continues, invitant la communauté à contribuer et à partager leurs idées et expériences pour améliorer le minage à domicile. Le modèle Attakai est une réponse à la question de miner pour le profit ou pour le réseau. Il ne s'agit pas seulement de réaliser des profits, mais aussi de renforcer la distribution et la sécurité du réseau Bitcoin, tout en permettant à davantage de personnes de participer au minage, d'apprendre et de comprendre cette industrie cruciale. Le défi de l'interdiction éventuelle du minage en Europe reste une question ouverte. Cela soulève des préoccupations sur l'avenir du minage de Bitcoin dans la région et la nécessité d'une régulation équilibrée qui reconnaisse l'importance du minage pour la sécurité et la viabilité du réseau Bitcoin tout en abordant les questions environnementales. Attakai et d'autres initiatives similaires peuvent jouer un rôle crucial dans ce débat, en montrant qu'il est possible de miner de manière plus durable et responsable, tout en contribuant positivement au réseau Bitcoin.

## Souveraineté et régulation

<chapterId>9d9a5908-2acc-501e-906b-a6fce9ecfebd</chapterId>

### Souveraineté avant profit ?

Pour aborder la question cruciale de la richesse via le minage, il est important de considérer diverses perspectives et approches. Les interrogations concernant la rentabilité du minage sont fréquentes, avec des questions entourant l'achat de parts d'entreprises telles que Riot ou la location de machines à miner dans des pays à faible coût énergétique comme l'Islande ou la Russie. Avant de s'aventurer dans le minage, une considération essentielle serait de comparer la profitabilité du minage à l'achat direct de Bitcoin. Si le coût de minage d'un Bitcoin dépasse le coût d'achat direct, il est généralement plus judicieux d'acheter le Bitcoin directement. Cela évite les multiples défis et coûts associés au processus de minage.

Cependant, le minage offre des façons uniques de s'impliquer dans l'écosystème Bitcoin. Par exemple, miner du Bitcoin en hiver peut être une manière ingénieuse de chauffer votre logement tout en générant des revenus en Bitcoin. Une autre option consiste à investir dans des entreprises qui vendent du matériel de minage et qui stockent et gèrent les machines dans des emplacements à faible coût énergétique, offrant ainsi l'accès à des tarifs électriques avantageux sans les tracas de la gestion des équipements.

Malgré ces options, le minage présente des défis significatifs. L'adage bien connu du monde des cryptomonnaies, "Pas tes clés, pas tes Bitcoins", trouve une résonance similaire dans le monde du minage : "Pas ton hashrate, pas ta récompense". Les histoires de déceptions et de machines déconnectées sont monnaie courante, avec de nombreux acteurs promettant des résultats exceptionnels mais ne les livrant pas. Les problèmes d'approvisionnement en électricité et les pannes de machines peuvent laisser les investisseurs impuissants, avec des équipements coûteux qu'ils ne contrôlent pas. Dans ce contexte, la prudence et une compréhension approfondie du secteur du minage sont cruciales avant de s'y aventurer. Bien que les opportunités de gains existent, les risques sont significatifs, et une approche informée et réfléchie est essentielle pour naviguer dans ce domaine complexe et souvent imprévisible. Il est donc vital de faire des recherches approfondies et de bien peser les avantages et les inconvénients avant de s'engager dans le minage de Bitcoin.

![Un lapin de dessin animé bricole un mineur ASIC en rêvant d’un mur entier d’ASIC : l’envie de posséder son propre hashrate.](assets/en/013.webp)

### Des Bitcoins Vierges

L'aspiration à posséder son propre hashrate se présente comme une voie prometteuse dans l'univers du minage. Cependant, naviguer dans cet écosystème complexe requiert une approche prudente. Le domaine du cloud mining est taché d'un grand nombre d'escroqueries, favorisées par un manque de compréhension du minage de la part de nombreux investisseurs. Les offres alléchantes, emballées de diverses manières, peuvent facilement induire en erreur ceux qui ne sont pas assez informés. En revanche, posséder son propre équipement de minage offre des avantages considérables. Outre la satisfaction personnelle de contribuer activement à la sécurisation du réseau Bitcoin et de voir les récompenses tomber sur son portefeuille, il y a l'aspect attrayant des "bitcoins vierges". Il s'agit de bitcoins fraîchement minés, qui n'ont jamais été dépensés et qui n'ont aucune histoire attachée à eux. Ces bitcoins sont souvent considérés comme plus précieux car ils n'ont jamais été "souillés", offrant une certaine garantie contre le rejet par des régulateurs ou des grandes plateformes d'échange.

La possibilité de miner des bitcoins vierges tout en évitant les procédures de connaissance du client ([KYC](https://planb.academy/resources/glossary/kyc-know-your-customer)) est une autre valeur ajoutée. De nombreux pools de minage ne demandent pas l'identité des mineurs, permettant ainsi d'acquérir des bitcoins sans passer par de fastidieuses vérifications d'identité. Les bitcoins vierges sont perçus comme "blancs", ne portant aucune histoire ni association passée. Ils sont particulièrement recherchés par les gros acteurs institutionnels qui peuvent garantir la légitimité de leurs actifs numériques face aux autorités de régulation. Cependant, malgré ces avantages, il est crucial de reconnaître que l'industrie du minage reste extrêmement compétitive et volatile et que des incidents imprévus peuvent perturber les opérations de minage.

Dans ce contexte, le choix d'une démarche autonome et éduquée en matière de minage apparaît judicieux. L'acquisition de son propre hashrate et l'investissement dans des équipements de minage personnels, tout en restant conscient des risques et des défis, peut potentiellement offrir une voie plus sûre et plus satisfaisante vers l'acquisition de bitcoins vierges, renforçant ainsi la souveraineté financière de l'individu tout en soutenant l'écosystème Bitcoin dans son ensemble.

### Le minage interdit en Europe ?

Avec la question de la potentielle interdiction du minage en Europe, les discussions sur la législation deviennent de plus en plus pertinentes. Un paysage réglementaire fluctuant peut, en effet, influencer considérablement l'industrie du minage de Bitcoin. L'interdiction du minage en Europe est un scénario envisageable, notamment en considérant les précédents en Chine. Bien que des opérations de minage continuent en Chine malgré l'interdiction, l'Europe pourrait suivre un chemin similaire. Une distribution plus large du hashrate dans différentes régions pourrait aider à renforcer la communauté des mineurs en Europe, leur permettant de s'opposer efficacement aux malentendus et aux idées fausses concernant le minage, son impact environnemental et son empreinte sur le réseau électrique.

![Une pièce de bitcoin sur le drapeau de l’Union européenne à côté d’un marteau de juge, évoquant la menace réglementaire sur le minage en Europe.](assets/en/014.webp)

Face à des campagnes comme celles de Greenpeace et aux chiffres souvent trompeurs de certaines études, la meilleure arme reste la vérité. Il est essentiel d'informer le grand public et les décideurs sur la réalité du minage, sa complexité, et sa nuance, plutôt que de les laisser s'appuyer sur des clichés et des informations inexactes. Plus il y aura de personnes informées et conscientes de ce qu'est réellement le minage, mieux l'industrie pourra se défendre contre les éventuelles réglementations restrictives.

En conclusion, malgré le risque réglementaire et la possibilité d'une interdiction du minage en Europe, l'arme la plus puissante reste l'éducation et l'information. La compréhension claire et précise du minage, son fonctionnement, et son impact peut aider à démystifier l'industrie et à lutter contre la désinformation, offrant ainsi une meilleure résistance aux législations potentiellement dommageables. L'initiative de former et d'informer les gens sur le minage, comme le fait cette discussion, est un pas dans la bonne direction pour garantir la pérennité et la croissance du minage en Europe, et partout dans le monde. Les efforts continus pour éduquer et informer sont essentiels pour assurer un avenir sûr et prospère pour l'industrie du minage de Bitcoin.




# Home-mining et réutilisation de la chaleur

<partId>78d22d06-2c4a-573f-86bb-1027115dad3a</partId>

## Attakai - le home-mining rendu possible et accessible !

<chapterId>1f5d1b74-2f99-5f31-a088-a73d36491ebf</chapterId>


Attakai, qui signifie « la température idéale » en japonais, est le nom de l’initiative visant à découvrir le minage de bitcoins à travers la réutilisation de la chaleur lancée par @jimzap21 avec Découvre Bitcoin.

Ce guide de retrofitting d’un ASIC servira de base pour en apprendre plus sur le minage, son fonctionnement et l’économie sous-jacente en démontrant la possibilité d’adapter un mineur Bitcoin à une utilisation en tant que radiateur dans un logement. Cela offre ainsi plus de confort et d'économies, permettant aux participants d’avoir du cash back en BTC non KYC sur leur facture de chauffage électrique.

Bitcoin ajuste automatiquement la difficulté du minage et récompense les mineurs pour leur participation, cependant, la concentration du hashrate peut poser des risques pour la neutralité du réseau. Utiliser la puissance de calcul de Bitcoin pour des solutions de chauffage bénéfice directement au réseau lui-même, en augmentant la distribution de la puissance de calcul.

### Pourquoi réutiliser la chaleur d’un ASIC ?

Il est important de comprendre la relation entre l’énergie et la production de chaleur dans un système électrique.

Pour un investissement de 1 kW d’énergie électrique, un radiateur électrique produit 1 kW de chaleur, ni plus ni moins. Les nouveaux radiateurs ne sont pas plus performants que les radiateurs traditionnels. Leur avantage réside dans leur capacité à diffuser la chaleur de manière continue et homogène dans une pièce, apportant ainsi plus de confort par rapport aux radiateurs traditionnels qui alternent entre une forte puissance de chauffage et une absence de chauffage, générant ainsi des variations de température régulières et de l’inconfort.

Un ordinateur, ou plus largement une carte électronique, ne consomme pas d’énergie pour effectuer des calculs, il a simplement besoin que de l’énergie circule dans ses composants pour fonctionner. La consommation d’énergie est dûe à la résistance électrique des composants qui produit des pertes créant ainsi de la chaleur c’est ce qu’on appelle l’effet joule.

Certaines entreprises ont eu l’idée de mutualiser les besoins en puissance de calcul et les besoins de chauffage grâce à des radiateurs/serveur. L’idée étant de distribuer les serveurs d’une entreprise en petites unités qui pourraient être placées dans des logements ou des bureaux. Cependant, cette idée rencontre plusieurs problèmes. Le besoin des serveurs n’est pas lié au besoin de chauffage et les entreprises ne peuvent pas utiliser les capacités de calcul de leurs serveurs de façon flexible. Il existe aussi des limites à la bande passante que des particuliers peuvent posséder. Toutes ces contraintes ne permettent pas à l’entreprise de rentabiliser ces installations coûteuses ni de fournir une offre de serveur en ligne stable sans avoir des centres de données capables de prendre le relais quand le besoin de chauffage n’est pas présent.

> La chaleur de votre ordinateur n’est pas gaspillée si vous devez chauffer chez vous. Si vous utilisez un chauffage électrique là où vous habitez, alors la chaleur de votre ordinateur n’est pas un gâchis. C’est le même prix si vous générez cette chaleur avec votre ordinateur. Si vous avez un autre système de chauffe moins cher que l’électrique alors le gaspillage est seulement dans la différence de coût. Si c’est l’été et que vous utilisez la climatisation alors c’est le double. La création de bitcoins devrait avoir lieu là où elle est moins chère. Peut-être que ce sera là où le climat est froid et là où le chauffage est électrique, où miner deviendra gratuit.  
>  
> Satoshi Nakamoto – 8 août 2010  

Le Bitcoin et sa preuve de travail se démarquent car ils ajustent automatiquement la difficulté du minage en fonction de la quantité de calcul effectué par l’ensemble du réseau, cette quantité s’appelle le hashrate et est exprimé en hash/seconde. Aujourd’hui il est estimé à 380 Exahash/seconde, soit 380 milliards de milliards de hash/seconde. Ce hashrate représente du travail et donc une quantité d’énergie dépensée. Plus le hashrate est élevé, plus la difficulté augmente, et inversement. Ainsi, on peut activer ou désactiver un mineur Bitcoin à n’importe quel moment sans incidence pour le réseau contrairement aux radiateurs/serveurs qui nécessitent de rester stables pour offrir leur service. Le mineur est récompensé pour sa participation, relativement à celle des autres, aussi petite soit-elle.

En résumé, un radiateur électrique et un mineur Bitcoin produisent tous deux 1 kW de chaleur pour 1 kW d’électricité dépensée. Cependant, le mineur reçoit également des bitcoins en récompense. Indépendamment du prix de l’électricité, du prix du bitcoin ou de la concurrence de l’activité de minage sur le réseau Bitcoin, il est économiquement plus avantageux de se chauffer avec un mineur plutôt qu’avec un radiateur électrique.

### La plus-value pour Bitcoin

Ce qu’il est important de comprendre, c’est la manière dont le minage participe à la décentralisation de Bitcoin.
Plusieurs technologies déjà existantes ont été ingénieusement combinées pour donner vie au consensus de Nakamoto. Ce consensus permet de récompenser économiquement les acteurs honnêtes pour leur participation au fonctionnement du réseau Bitcoin, tout en décourageant les acteurs malhonnêtes. C’est l’un des points clés qui permet au réseau d’exister de façon durable.
Les acteurs honnêtes, ceux qui effectuent du minage selon les règles, sont tous en concurrence les uns avec les autres pour obtenir la plus grande part possible de la récompense pour la production de nouveaux blocs. Cette incitation économique conduit naturellement à une forme de centralisation car des entreprises choisissent de se spécialiser dans cette activité lucrative en réduisant leurs coûts grâce aux économies d’échelle. Ces acteurs industriels ont une position avantageuse, pour l’achat, la maintenance de machines mais aussi pour la négociation de tarifs d’électricité de gros.

> Au début, la plupart des utilisateurs exécuteraient des nœuds de réseau, mais à mesure que le réseau se développerait au-delà d’un certain point, il serait de plus en plus laissé aux spécialistes avec des fermes de serveurs de matériel spécialisé. Une batterie de serveurs n’aurait besoin que d’un seul nœud sur le réseau et que le reste du LAN se connecte à ce nœud.  
>  
> Satoshi Nakamoto – 2 novembre 2008  

Certaines entités détiennent un pourcentage considérable du hashrate total dans de grandes fermes de minage. On peut observer la récente vague de froid aux États-Unis où une partie importante du hashrate a été mise hors ligne pour permettre à l’énergie d’être redirigée vers les foyers ayant un besoin exceptionnel d’électricité. Pendant plusieurs jours, les mineurs ont été incités économiquement à éteindre leurs fermes et on peut donc voir cette météo exceptionnelle sur la courbe du hashrate de Bitcoin.

Ce sujet pourrait devenir problématique et apporte un risque important pour la neutralité du réseau. Un acteur possédant plus de 51% du hashrate pourrait plus facilement censurer des transactions s’il le souhaitait. C’est pourquoi il est important de distribuer le hashrate entre de multiples acteurs plutôt que dans des entités centralisées qui pourraient être plus facilement saisies par un gouvernement, par exemple.

**Si les mineurs sont répartis dans des milliers, voire des millions de logements à travers le monde, il devient très compliqué pour un État d’en prendre le contrôle.**

À sa sortie d’usine, un mineur n’est pas adapté pour servir de radiateur dans un logement, en raison de deux problèmes principaux : un bruit excessif et l’absence de réglage. Cependant, ces problèmes peuvent être facilement résolus grâce à des modifications hardware et software, permettant d’obtenir un mineur beaucoup plus silencieux et pouvant être paramétré et automatisé comme les chauffages électriques modernes.

**Attakaï est une initiative éducative qui vous apprend à effectuer un retrofitting de l’Antminer S9 de la manière la plus économique possible.**

C’est une excellente opportunité pour apprendre en pratiquant tout en étant récompensé pour votre participation par des satoshi KYC free.

## Guide d’achat pour un ASIC d’occasion

<chapterId>3b0b3bf0-859b-57f2-b92f-843ac70b7e68</chapterId>


### Acheter un Antminer S9 d'occasion

Dans cette section nous allons voir les bonnes pratiques afin d’acheter un Bitmain Antminer S9 d’occasion, la machine sur laquelle ce tutoriel de retrofitting en radiateur sera basé. Ce guide fonctionne aussi pour d’autres modèles d’ASIC car il s’agit d’un guide d’achat général pour du matériel de minage d’occasion.

Le Antminer S9 est un appareil proposé par Bitmain depuis mai 2016. Il consomme 1400W d’électricité et produit 13,5 TH/s. Bien qu’il soit considéré comme ancien, il reste une excellente option pour débuter le minage. Étant donné qu’il a été produit en grande quantité, il est facile de trouver des pièces détachées en abondance dans de nombreuses régions du monde. On peut généralement l’acquérir de façon pair à pair sur des sites tels qu’Ebay ou LeBonCoin, car les revendeurs s’adressant aux professionnels ne le proposent plus en raison de sa moindre compétitivité par rapport à des machines plus récentes. Il est moins efficient que des ASIC comme le Antminer S19, proposé depuis mars 2020, mais cela en fait un matériel d’occasion abordable et plus approprié pour les modifications que nous allons effectuer.

Le Antminer S9 existe en plusieurs déclinaisons (i,j) qui apportent des modifications mineures au matériel de première génération. Nous ne pensons pas que cet élément devrait orienter votre décision d’achat et ce guide fonctionne pour toutes ces déclinaisons.

Le prix des ASIC varie en fonction de nombreux facteurs comme le cours du prix du bitcoin, la difficulté du réseau, l’efficience de la machine et le coût de l’électricité. Il est donc difficile de donner une estimation précise pour l’achat d’une machine d’occasion. En février 2023, le prix attendu en France se situe généralement entre 100€ et 200€ mais ces prix sont susceptibles de changer très rapidement

![Un Antminer S9 complet avec son alimentation Bitmain, la machine d’occasion dont traite ce guide d’achat.](assets/en/015.webp)

### La composition d'un S9

Le Antminer S9 est composé des parties suivantes :

- 3 hashboards qui contiennent les puces qui produisent le hachage

![Une hashboard d’Antminer S9, la carte verte couverte de dissipateurs posés sur les puces qui produisent la puissance de hachage.](assets/en/016.webp)

- Une carte de contrôle comprenant un emplacement pour une carte SD, un port Ethernet et des connecteurs pour les hashboards et les ventilateurs. C’est le cerveau de votre ASIC.

![La carte de contrôle de l’Antminer S9, avec son emplacement de carte SD, son port Ethernet et ses connecteurs pour hashboards et ventilateurs.](assets/en/017.webp)

- 3 câbles de data qui connectent les hashboards avec la carte de contrôle

![Les trois nappes de données qui relient les hashboards à la carte de contrôle.](assets/en/018.webp)

- L’alimentation qui fonctionne en 220V et peut donc être branchée comme un appareil ménager classique

![L’alimentation Bitmain de l’Antminer S9, avec sa prise secteur, son ventilateur et son faisceau de câbles d’alimentation PCIe.](assets/en/019.webp)

- 2 ventilateurs de 120mm

![L’un des deux ventilateurs d’origine de 120 mm de l’Antminer S9, un modèle 12V avec son connecteur à quatre fils.](assets/en/020.webp)

- Un câble C13 mâle

![Cordon d’alimentation avec une prise européenne à un bout et un connecteur C13 à l’autre, pour brancher l’alimentation au secteur.](assets/en/021.webp)

### Vérifier la machine avant l'achat

Lorsque vous achetez une machine d’occasion, il est important de vérifier que toutes les pièces sont incluses et fonctionnelles. Lors de l’échange, vous devriez demander au vendeur de mettre en marche la machine pour vérifier son bon fonctionnement. Il est important de vérifier que l’appareil s’allume correctement, puis de vérifier la connectivité à internet en branchant un câble Ethernet et en accédant à l’interface de connexion de Bitmain via un navigateur internet sur le même réseau local. Vous pourrez trouver cette adresse IP en vous connectant à l’interface de votre routeur internet et en cherchant les appareils connectés. Cette adresse devrait avoir le format suivant : 192.168.x.x

![Navigateur web ouvert sur la page d’accueil de bitmain.com, en chinois.](assets/en/022.webp)

Vérifiez également que les identifiants par défaut fonctionnent (identifiant : root, mot de passe : root). Si les identifiants par défaut ne fonctionnent pas il faudra effectuer un reset de la machine.

![Page Miner Status de l’Antminer : hashrate global, pools marquées Alive, les trois chaînes de hashboards actives et la vitesse des ventilateurs.](assets/en/023.webp)

Une fois connecté, vous devriez pouvoir voir l’état de chaque hashboard sur le tableau de bord. Si le mineur est connecté à une pool, vous devriez voir toutes les hashboards fonctionner. Il est important de noter que les mineurs font beaucoup de bruit, c’est normal. Assurez-vous également que les ventilateurs fonctionnent correctement.

Vous pouvez ensuite supprimer la pool de minage de l’ancien propriétaire pour configurer la vôtre par la suite. Si vous le souhaitez, vous pouvez également inspecter les hashboards en démontant la machine. Cependant, cette étape est plus complexe et nécessite plus de temps et certains outils. Si vous souhaitez procéder à ce démontage, vous pouvez vous référer à la partie suivante de ce tutoriel qui détaille comment le faire. Il est important de noter que les mineurs collectent beaucoup de poussière et nécessitent un entretien régulier. C’est cette accumulation de poussière et la qualité de l’entretien que vous pourrez observer en démontant la machine.
Après avoir passé en revue tous ces points, vous pouvez acheter votre machine avec un degré de confiance maximum. En cas de doute, adressez-vous à la communauté.

Pour synthétiser ce guide en une phrase : **« Ne faites pas confiance, vérifiez »**.

[Vous pouvez également vous tourner vers des professionnels du reconditionnement de machines de minage, tels que notre partenaire 21energy. Ils proposent des S9 testés, nettoyés et avec le logiciel BraiiinOS+ déjà installé. Grâce au code d’affiliation « decouvre », vous bénéficierez d'une réduction de 10% sur l'achat d'un S9 tout en soutenant le projet Attakai.](https://21energy.com/products/bitmain-antminer-s9)

## Guide d’achat des pièces pour modifications hardware du S9

<chapterId>fa5f5eca-bcbf-5a83-9b03-98ecbadbabd6</chapterId>


### Pourquoi modifier votre S9

Propriétaire d’un Antminer S9, vous savez probablement à quel point cet équipement peut être bruyant et encombrant. Cependant, il est possible de le transformer en un chauffage silencieux et connecté en suivant quelques étapes simples. Dans cette partie nous allons vous présenter les équipements nécessaires pour effectuer les modifications.

Si vous êtes un bricoleur averti et que vous cherchez à transformer un mineur en chauffage, ce tutoriel est fait pour vous. Nous tenons à vous avertir que les modifications apportées à un appareil électronique peuvent présenter des risques électriques. Il est donc essentiel de prendre toutes les précautions nécessaires pour éviter tout dommage ou blessure.

### Les modifications à effectuer

1. Remplacer les ventilateurs

Les ventilateurs d’origine de l’Antminer S9 sont trop bruyants pour utiliser votre Antminer en chauffage. La solution est de les remplacer par des ventilateurs plus silencieux. Notre équipe a testé plusieurs modèles de la marque Noctua et à sélectionné le Noctua NF-A14 iPPC-2000 PWM comme le meilleur compromis, attention à bien choisir la version 12V des ventilateurs. Ce ventilateur de 140mm peut permettre de produire jusqu’à 1200W de chauffage tout en maintenant un niveau de bruit théorique de 31 dB. Pour pouvoir installer ces ventilateurs de 140mm, il faudra utiliser un adaptateur 140mm vers 120mm que vous pourrez retrouver sur la boutique de Découvre Bitcoin. Et nous ajouterons également des grilles de protection 140mm.

![Un adaptateur orange imprimé en 3D pour monter un ventilateur de 140 mm à la place du ventilateur d’origine de 120 mm du S9.](assets/en/024.webp)
![Le ventilateur Noctua NF-A14 iPPC-2000 PWM de 140 mm choisi pour remplacer les ventilateurs d’origine bruyants.](assets/en/025.webp)
![Deux grilles métalliques rondes de 140 mm pour protéger les nouveaux ventilateurs.](assets/en/026.webp)

Le ventilateur de l’alimentation est également assez bruyant et doit être remplacé. Nous recommandons le Noctua NF-A6x25 PWM. Notez que les connecteurs des ventilateurs Noctua ne sont pas les mêmes que ceux d’origine, donc vous aurez besoin d’un sucre pour les connecter, 2 suffiront. Attention ici aussi à bien choisir la version 12V du ventilateur.

![Le ventilateur Noctua NF-A6x25 PWM, le petit ventilateur conseillé pour remplacer celui, bruyant, de l’alimentation.](assets/en/027.webp)
![Un sucre d’électricien noir à vis, le connecteur utilisé pour relier les fils des ventilateurs.](assets/en/028.webp)

2. Ajouter un bridge WIFI/Ethernet

Au lieu d’utiliser un câble Ethernet, vous pouvez connecter votre Antminer en WIFI en ajoutant un bridge WIFI/Ethernet. Nous avons sélectionné le vonets vap11g-300 car il permet facilement de récupérer le signal WIFI de votre box Internet et de le transmettre à votre Antminer en Ethernet sans créer de sous réseau. Si vous avez des compétences en électricité pouvez l’alimenter directement avec l’alimentation du Antminer sans avoir besoin de rajouter un chargeur USB, pour cela vous aurez besoin d’un jack 5,5mmx2,1mm femelle.

![Le bridge WIFI/Ethernet Vonets VAP11G-300 avec ses câbles Ethernet, USB et jack d’alimentation.](assets/en/029.webp)
![Un jack DC femelle 5,5 mm x 2,1 mm à bornes à vis, pour alimenter le bridge depuis l’alimentation de l’Antminer.](assets/en/030.webp)

3. Optionnel : ajouter une prise connectée

Si vous souhaitez allumer/éteindre votre Antminer depuis votre smartphone et monitorer sa consommation d’énergie, vous pouvez ajouter une prise connectée. Nous avons testé la prise ANTELA en version 16A compatible avec l’application smartlife. Cette prise connectée permet de consulter la consommation jour par jour et mois par mois et se connecte directement en WIFI à votre box Internet.

![Deux prises connectées ANTELA blanches, pour allumer ou éteindre l’Antminer depuis un smartphone et suivre sa consommation.](assets/en/031.webp)

### Liste du matériel

Liste du matériel et liens

- 2X pièce 3D adapteur 140mm vers 120mm

- [2X NF-A14 iPPC-2000 PWM](https://www.amazon.fr/Noctua-nf-polarized-A14-industrialppc-PWM-2000/dp/B00KESSUDW/ref=sr_1_2?__mk_fr_FR=ÅMÅŽÕÑ&crid=JCNLC31F3ECM&keywords=NF-A14+iPPC-2000+PWM&qid=1676819936&sprefix=nf-a14+ippc-2000+pwm%2Caps%2C114&sr=8-2)

- [2X Grilles de ventilateurs 140mm](https://www.amazon.fr/dp/B06XD4FTSQ?psc=1&ref=ppx_yo2ov_dt_b_product_details)
- [Noctua NF-A6x25 PWM](https://www.amazon.fr/Noctua-nf-a6-25-PWM-Ventilateur-Marron/dp/B00VXTANZ4/ref=sr_1_1_sspa?__mk_fr_FR=ÅMÅŽÕÑ&crid=3T313ABZA5EDE&keywords=Noctua+NF-A6x25+PWM&qid=1676819329&sprefix=noctua+nf-a6x25+pwm%2Caps%2C71&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1&smid=A38F5RZ72I2JQ)

- [Sucre d’électricien 2,5mm2](https://www.amazon.fr/Legrand-LEG98433-Borne-raccordement-Nylbloc/dp/B00BBHXLYS/ref=sr_1_3?__mk_fr_FR=ÅMÅŽÕÑ&crid=25IRJD7A0YN2A&keywords=sucre%2Belectrique%2B2mm2&qid=1676820815&sprefix=sucre%2Belectrique%2B2mm2%2Caps%2C84&sr=8-3&th=1)

- [Vonets vap11g-300](https://www.amazon.fr/Vonets-VAP11G-300-Bridge-convertit-Ethernet/dp/B014SK2H6W/ref=sr_1_3_sspa?__mk_fr_FR=ÅMÅŽÕÑ&crid=13Q33UHRKCKG5&keywords=vonet&qid=1676819146&s=electronics&sprefix=vonet%2Celectronics%2C98&sr=1-3-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1)

- [Optionnel prise connectée ANTELA](https://www.amazon.fr/dp/B09YYMVXJZ/ref=twister_B0B5X46QLW?_encoding=UTF8&psc=1)

# Modification du logiciel d’un Antminer S9

<partId>afc9c29a-84aa-5f1d-82e2-5fd9ff2e1805</partId>

## Paramétrer un bridge WIFI/Ethernet Vonet

<chapterId>3cf487a4-21ef-5b24-83d5-789b811f740f</chapterId>


### Choisir un bridge

Pour connecter votre ASIC en WIFI vous aurez besoin d’un appareil appelé bridge celui-ci permet de récupérer le signal WIFI de votre box et de le transmettre à un autre appareil en Ethernet.

De nombreux appareils permettent de le faire, nous conseillons le VONETS WiFi Bridge/Repeteur pour sa praticité.

Alimentez le bridge en le branchant en USB.

### Configurer le bridge

Depuis votre ordinateur connectez vous au WIFI VONETS\_**\*\*** avec le mot de passe 12345678

![Page de connexion du bridge Vonets avec champs nom d’utilisateur et mot de passe et bouton Login, pour se connecter avec admin et admin.](assets/en/032.webp)

identifiant admin admin

![Écran d’accueil du bridge Vonets avec deux tuiles, Wizard et Operative Status : choisissez Wizard.](assets/en/033.webp)

Choisissez Wizard

![Liste WiFi Hotspots du Vonets, réseaux proches tous sur la bande 2.4G : sélectionnez le réseau du mineur, puis cliquez sur Next.](assets/en/034.webp)

Sélectionnez le WIFI auquel vous souhaitez connecter votre mineur puis cliquez sur Next

ATTENTION le bridge Vonet fonctionne uniquement en 2,4GHz, aujourd’hui les routeurs proposent généralement deux réseau WIFI un en 2,4GHz et un en 5GHz

![Security Settings du Vonets : saisissez le mot de passe Wi-Fi dans Source WiFi hotspot password, cochez Disable Hotspot si besoin, puis Apply.](assets/en/035.webp)

Entrer le mot de passe de votre réseau WIFI dans “Source WIFI hotspot password”
Si vous ne souhaitez pas utiliser votre bridge Vonet pour étendre votre réseau WIFI cochez la case “Disable Hotspot” autrement vous pouvez laissez cette case décochée.

Vous pouvez ensuite cliquer sur Apply

### Redémarrer et connecter le mineur

Et pour terminer il faudra cliquer sur reboot, le bridge va redémarrer en quelques minutes.

Le bridge devrait se connecter à votre routeur où il apparaitra sous le nom de “[VONETS.COM](http://vonets.com/)”
Il est possible qu’il soit nécessaire de débrancher/rebrancher le bridge s'il n’est toujours pas connecté après quelques minutes.

Une fois le bridge connecté branchez le câble Ethernet du bridge à votre ASIC puis branchez l’ASIC au secteur, vous pourrez alors vous connecter à l’interface de l’ASIC de la même manière que s’il était connecté directement en Ethernet à votre routeur.

## Réinitialiser un Antminer S9

<chapterId>b518b6bd-9dae-5136-ae3c-1fafb1cb2592</chapterId>

### Procédure de réinitialisation

Avant d’installer BraiinOS+ il peut être nécessaire de réinitialiser votre S9 avec ses paramètres d’usine.

Cette méthode peut être appliquée entre 2 et 10 minutes après le démarrage du mineur.

2 minutes après avoir allumé le mineur, veuillez appuyer sur le bouton « Reset » pendant 5 secondes, puis relâchez-le. Le mineur sera restauré aux paramètres d’usine dans les 4 minutes et redémarrera automatiquement (il n’est pas nécessaire de l’éteindre).

![Face avant de la carte de contrôle de l’Antminer S9, le bouton Reset entouré de rouge à côté du port Ethernet et de l’emplacement SD.](assets/en/036.webp)

## Installer BraiinsOS+ sur un Antminer S9

<chapterId>38e8b1a8-8b1d-51ed-8b92-59d4ddb15184</chapterId>


### Pourquoi Braiins OS+

Le logiciel d'origine installé par Antminer sur leurs machines de minage est limité en fonctionnalité. C'est pourquoi dans ce guide nous allons installer un autre logiciel appelé BraiinsOS+. C'est un logiciel tiers qui est développé par la toute première pool de minage Bitcoin qui possède plus de fonctionnalités et qui permet par exemple de modifier la puissance de la machine.

Il existe plusieurs façons d’installer Braiins OS+ sur un ASIC. Vous pouvez vous référer à ce guide mais aussi à la [documentation officielle de Braiins](https://academy.braiins.com/en/braiins-os/about/).

Nous allons voir ici comment installer facilement Braiins OS+ directement sur la mémoire de votre Antminer avec le logiciel BOS toolbox, en remplaçant ainsi le système d’exploitation d’origine, à travers les étapes détaillées ci-dessous.

### Installer avec la BOS Toolbox

1. Alimentez votre Antmner et branchez le à votre Box internet
2. Télécharger BOS toolbox Windows / Linux
3. Décompressez le fichier téléchargé et ouvrez le fichier bos-toolbox.bat choisissez la langue puis après quelques instants vous verrez cette fenêtre:

![Fenêtre de BOS Toolbox 1.12.0 sur l’onglet install, l’écran affiché à l’ouverture de la toolbox.](assets/en/037.webp)

4. Bos toolbox va vous permettre de facilement trouver l’adresse IP de votre Antminer et installer BraiinsOS+. Si vous connaissez déjà l’adresse IP de votre machine vous pouvez passer à l’étape 8. Autrement, allez dans l’onglet scan.

![Onglet scan de BOS Toolbox avec 192.168.1.0/24 dans le champ de plage IP et le bouton Start, pour trouver l’Antminer sur le réseau.](assets/en/038.webp)

5. Habituellement sur les réseaux domestiques la plage d’adresse IP se situe entre 192.168.1.1 et 192.168.1.255, mettez donc dans le champ IP range “192.168.1.0/24. Si votre réseau est différent veuillez changer ces adresses en fonction. Puis cliquez sur “Start”

6. Attention, si le Antminer possède un mot de passe alors la détection ne fonctionnera pas. Si c’est le cas alors le plus simple est d’effectuer une réinitialisation.

7. Vous devriez voir apparaître l’ensemble des Antminer sur votre réseau, ici l’adresse IP est 192.168.1.37

![Résultat du scan de BOS Toolbox, Finished : l’Antminer trouvé sur le réseau local, son adresse IP encadrée en rouge.](assets/en/039.webp)

8. Cliquez sur Back puis l’onglet install, rentrez l’adresse IP précédemment trouvée puis cliquez sur “Start”.

> Si l’installation ne fonctionne pas, il peut être nécessaire d’effectuer une réinitialisation puis essayer de nouveau (voir la section précédente).  

![Onglet install de BOS Toolbox avec l’adresse IP du mineur dans le champ Miner(s) et un mot de passe admin, prêt à cliquer sur Start.](assets/en/040.webp)

9. Après quelques instants, votre Antminer va redémarrer et vous pourrez accéder à l’interface de Braiins OS+ à l’adresse IP en question, ici 192.168.1.37 à rentrer directement dans la barre d’adresse de votre navigateur, username par défaut “root”, pas de password par défaut.

## Configurer BraiinsOS+

<chapterId>36e432f2-85bc-52d0-a62a-009fc4c69338</chapterId>


Vous devrez vous connecter à votre ASIC en utilisant l’adresse IP locale de votre appareil sur votre réseau à travers un navigateur.

Vous pouvez retrouver l'adresse IP de votre machine avec l'outil BOS toolbox ou directement sur la page Web de votre routeur

Les identifiants par défaut sont les mêmes que le système d’exploitation d’origine.

- username: root
- password: (aucun)

Vous serez alors accueilli par le Dashboard de Braiins OS+

### Dashboard

![Dashboard Braiins OS+ d’un Antminer S9 : graphique de hashrate et température, hashrate réel, température des puces, puissance et ventilateurs.](assets/en/041.webp)

Sur cette première page vous pourrez observer les performances de votre machine en direct.

- Trois graphiques en temps réel qui vous présentent la température, le hashrate ainsi que le statut global de votre machine.
- Sur la droite le hashrate réel, la température moyenne des puces, votre efficience estimée en W/THs ainsi que la consommation électrique.
- Au dessous la vitesse de rotation des ventilateurs en pourcentage de la vitesse maximum ainsi que le nombre de rotations/minute.

![Bas du Dashboard Braiins OS+ : tableau des hashboards, liste Pools, Tuner Status et statistiques de parts de la pool.](assets/en/042.webp)

- Plus bas vous trouverez une vue détaillée de chaque hashboard. La température moyenne de la board et des puces qui la composent, la tension et la fréquence.
- Un détail sur les pools de minage active dans Pools.
- Le statut de l’autotuning dans Tuner Status.
- Sur la droite des détails sur les données transmises à la pool.

### Configuration

![Braiins OS+, page Configuration, Pools : une pool activée avec ses champs Pool URL, Username et Password, et Add New Pool.](assets/en/043.webp)

### System

![Braiins OS+, page System, Settings : thème de couleur, langue, changement de mot de passe et de nom d’hôte.](assets/en/044.webp)

### Quick actions

![Menu Quick Actions de Braiins OS+ : Reboot Device, Start, Stop ou Restart BOSminer, Enable LED blinking et Get Help.](assets/en/045.webp)

# Modification des ventilateurs

<partId>98266a8f-3745-58a0-9f6b-26a9734e1427</partId>

## Remplacer le ventilateur de l'alimentation

<chapterId>0c6befa7-f3ef-5bcf-ae8d-0ad5e5d41d70</chapterId>


> ATTENTION : Il est essentiel d’avoir préalablement installé Braiins OS+ sur votre mineur, ou tout autre logiciel ayant la capacité de réduire les performances de votre machine. Cette mesure est cruciale, car dans le but de réduire le bruit, nous allons installer des ventilateurs moins puissants, qui pourront dissiper moins de chaleur.  

![Le chauffage DIY terminé : Antminer S9 avec un adaptateur 3D orange, un grand ventilateur Noctua avec grille et un bridge Wi-Fi Vonets.](assets/en/046.webp)

### Matériels nécessaires

- 1 ventilateur Noctua NF-A6x25 PWM
- Sucre d’électricien 2,5mm2

> ATTENTION : Tout d’abord, avant de commencer, assurez-vous de bien avoir débranché votre mineur pour éviter tout risque d’électrocution.  

![Alimentation du S9 modifié, sa prise secteur entourée pour montrer le câble à débrancher avant de commencer.](assets/en/047.webp)

Tout d’abord, retirez les 6 vis sur le côté du boîtier qui le maintiennent fermé. Une fois les vis retirées, ouvrez délicatement le boîtier pour retirer la protection plastique qui recouvre les composants.

![Retrait au tournevis des vis sur le côté du boîtier de l’alimentation Bitmain.](assets/en/048.webp)
![Boîtier de l’alimentation ouvert, son capot métallique soulevé pour révéler la protection en plastique transparent sur les composants.](assets/en/049.webp)

Ensuite, il est temps de retirer le ventilateur d’origine en prenant soin de ne pas endommager les autres composants. Pour ce faire, retirez les vis qui le maintiennent en place et décollez délicatement la colle blanche qui entoure le connecteur. Il est important de procéder avec délicatesse pour éviter d’endommager les fils ou les connecteurs.

![Boîtier d’alimentation ouvert : un tournevis sur une vis tenant le ventilateur Noctua beige et sa grille, près de la prise secteur.](assets/en/050.webp)

Une fois le ventilateur d’origine retiré, vous remarquerez que les connecteurs du nouveau ventilateur Noctua ne correspondent pas à ceux du ventilateur d’origine. En effet, le nouveau ventilateur dispose de 3 fils, dont un fil jaune qui permet de contrôler la vitesse. Cependant, ce fil ne sera pas utilisé dans ce cas précis. Pour brancher le nouveau ventilateur, il est donc recommandé d’utiliser un adaptateur spécial. Il est cependant important de noter que cet adaptateur peut parfois être difficile à trouver.

![Câble adaptateur de ventilateur avec un petit connecteur 2 broches à un bout et un connecteur de ventilateur standard 3 broches à l’autre.](assets/en/051.webp)

Si vous ne disposez pas de cet adaptateur, vous pouvez tout de même procéder au branchement du nouveau ventilateur en utilisant un sucre d’électricien. Pour cela, vous devrez couper les câbles de l’ancien et du nouveau ventilateur.

![Coupe à la pince du câble du ventilateur d’origine de l’alimentation, dans le boîtier ouvert.](assets/en/052.webp)
![Coupe à la pince du câble du ventilateur d’origine Nidec UltraFlo retiré, près de son connecteur blanc.](assets/en/053.webp)

Sur le nouveau ventilateur, utilisez un cutter et coupez délicatement les contours de la gaine principale à 1cm sans coupez les gaines des câbles en dessous.

![Incision au cutter autour de la gaine principale du câble du nouveau ventilateur, sans couper les fils à l’intérieur.](assets/en/054.webp)

Puis en tirant la gaine principale vers le bas, coupez les gaines des câbles rouges et noirs de la même manière que précédemment. Et coupez le câble jaune à ras.

![Câble du nouveau ventilateur sans sa gaine : fils noir, rouge et jaune à nu, le noir et le rouge dénudés.](assets/en/055.webp)

Sur l’ancien ventilateur il est plus délicat de découper la gaine principale sans abîmer les gaines des fils rouges et noirs. Pour cela, nous avons utilisé une aiguille que nous avons glissé entre la gaine principale et les fils rouges et noirs.

![Câble coupé de l’ancien ventilateur, le bout de sa gaine principale ouvert, à côté de l’aiguille utilisée pour la séparer.](assets/en/056.webp)
![Glissement d’une aiguille entre la gaine principale et les fils rouge et noir du câble de l’ancien ventilateur.](assets/en/057.webp)

Une fois les fils rouges et noirs dégagés, coupez les gaines toujours délicatement pour ne pas abîmer les fils électriques.

![Câble de l’ancien ventilateur, gaine principale fendue, fils rouge et noir dénudés.](assets/en/058.webp)

Puis reliez les câbles avec un sucre, le fil noir avec le noir et le fil rouge avec le rouge. Vous pouvez également rajouter du scotch d’électricien.

![Les deux câbles de ventilateur reliés dans un sucre d’électricien, noir avec noir et rouge avec rouge.](assets/en/059.webp)
![La jonction des deux câbles de ventilateur entourée de scotch d’électricien noir, l’ancien ventilateur à côté.](assets/en/060.webp)

Une fois le branchement effectué, il est temps de mettre en place le nouveau ventilateur Noctua avec la grille et les anciennes vis, les nouvelles vis qui sont dans la boîte seront réutilisé plus tard. Assurez-vous de le placer avec la bonne orientation. Vous remarquerez une flèche sur l’un des côtés du ventilateur, qui indique le sens du flux d’air. Il est important de placer le ventilateur de manière à ce que cette flèche pointe vers l’intérieur du boîtier. Puis rebranchez le ventilateur.

![Nouveau ventilateur Noctua installé dans le boîtier de l’alimentation, une flèche rouge montrant le flux d’air dirigé vers l’intérieur.](assets/en/061.webp)
![Boîtier d’alimentation ouvert : un tournevis sur une vis tenant le ventilateur Noctua beige et sa grille, près de la prise secteur.](assets/en/062.webp)

> Optionnel : Si vous êtes compétent en électricité, vous pouvez ajouter directement sur la sortie d’alimentation 12V un connecteur jack 5,5 mm femelle qui permettra d’alimenter directement le bridge Wi-Fi Vonet. Cependant, si vous n’êtes pas sûr de vos compétences en électricité, il est préférable d’utiliser le connecteur USB avec un chargeur de type smartphone pour éviter tout risque de court-circuit ou de dommage électrique.  

![Jack 5,5 mm optionnel câblé sur la sortie 12V de l’alimentation pour alimenter le bridge Wi-Fi Vonets posé dessus.](assets/en/063.webp)

Une fois les branchements effectués, remettez bien le plastique du couvercle par-dessus le plastique du boîtier et non à l’intérieur.

![Protection plastique remise en place, un cercle rouge montrant son bord posé sur la paroi du boîtier, pas glissé à l’intérieur.](assets/en/064.webp)

Enfin, remettez le couvercle du boîtier en place puis revissez les 6 vis sur les côtés pour maintenir le tout bien en place. Et voilà, votre boîtier d’alimentation est désormais équipé d’un nouveau ventilateur

## Remplacer les ventilateurs Principaux

<chapterId>a29f60f1-3fa3-57fc-a630-9c97cec30e56</chapterId>


> ATTENTION : Il est essentiel d’avoir préalablement installé Braiins OS+ sur votre mineur, ou tout autre logiciel ayant la capacité de réduire les performances de votre machine. Cette mesure est cruciale, car dans le but de réduire le bruit, nous allons installer des ventilateurs moins puissants, qui pourront dissiper moins de chaleur.  

![Le chauffage DIY terminé : Antminer S9 avec un adaptateur 3D orange, un grand ventilateur Noctua avec grille et un bridge Wi-Fi Vonets.](assets/en/046.webp)

### Matériels nécessaires

- 2 pièces 3D adapteur 140mm vers 120mm
- 2 ventilateurs Noctua NF-A14 iPPC-2000 PWM
- 2 grilles de ventilateurs 140mm

> ATTENTION : Tout d’abord, avant de commencer, assurez-vous de bien avoir débranché votre mineur pour éviter tout risque d’électrocution.  

1. Tout d’abord, débranchez les ventilateurs et dévissez-les.

![Dévissage au tournevis de l’un des ventilateurs principaux d’origine de l’Antminer S9.](assets/en/065.webp)

2. Les connecteurs des nouveaux ventilateurs Noctua ne correspondent pas à ceux d’origine, mais pas de panique ! Sortez votre cutter et coupez délicatement les petites languettes en plastique pour que les connecteurs s’adaptent parfaitement à votre mineur.

![Découpe au cutter d’une petite languette en plastique du connecteur du nouveau ventilateur Noctua pour qu’il s’adapte au mineur.](assets/en/066.webp)
![Gros plan de la lame du cutter sur le connecteur du ventilateur, sa languette en plastique en cours de découpe.](assets/en/067.webp)

3. C’est l’heure de l’installation des pièces 3D !

Fixez-les des deux côtés du mineur à l’aide des vis que vous avez retirées des ventilateurs. Vissez jusqu’à ce que la tête de vis soit rentrée dans la pièce 3D et que celle-ci soit bien maintenue en place. Attention à ne pas trop serrer, vous pourriez déformer la pièce et une des vis risque de toucher un condensateur !

![Vissage de l’adaptateur 3D orange au bout du mineur avec les vis récupérées sur le ventilateur d’origine.](assets/en/068.webp)

4. Passons maintenant aux ventilateurs.

Fixez-les sur les pièces 3D à l’aide des vis fournies par la boîte. Attention au sens de circulation de l’air, les flèches sur les côtés des ventilateurs vous indiqueront la direction à suivre. Allez du côté du port Ethernet vers l’autre côté. Voir photo ci-dessous

![Côté d’un ventilateur Noctua montrant ses deux flèches, pour le sens de rotation et le sens du flux d’air.](assets/en/069.webp)
![Mineur avec ses deux adaptateurs 3D et ventilateurs, une flèche montrant le flux d’air du côté du port Ethernet vers l’autre bout.](assets/en/070.webp)
![Ventilateur fixé à l’adaptateur 3D orange avec une vis fournie dans la boîte Noctua.](assets/en/071.webp)

5. Dernière étape : branchez les ventilateurs et fixez les grilles par-dessus avec les vis qui n’ont pas été utilisées dans la boîte du ventilateur de l’alimentation. Vous en avez seulement 4 mais 2 par grille dans des angles opposés suffiront. Vous pouvez également chercher d’autres vis similaires dans un magasin de bricolage si besoin.

![Ventilateur Noctua avec sa grille de 140 mm tenue par deux vis dans des coins opposés.](assets/en/072.webp)
![Le câble du nouveau ventilateur branché sur le connecteur de ventilateur de la carte de contrôle, entouré.](assets/en/073.webp)

En attendant de pouvoir offrir un casing plus sexy à votre nouveau chauffage, vous pouvez attacher le boîtier et l'alimentation avec des colliers de serrage d’électricien.

![Alimentation fixée au mineur avec des colliers de serrage, le bridge Wi-Fi Vonets posé dessus.](assets/en/074.webp)

Et pour la touche finale, branchez le bridge Vonet sur le port Ethernet à son alimentation.

![Bridge Wi-Fi Vonets branché sur le port Ethernet du mineur et alimenté par un chargeur de téléphone USB.](assets/en/075.webp)

Et voilà, bravo ! Vous venez de remplacer l’ensemble de la partie mécanique de votre mineur. Vous devriez maintenant entendre beaucoup moins de bruit.

# Paramétrage du chauffage DIY

<partId>9c3918a8-d9a3-5a1f-bb9a-70314f7ac175</partId>

## Rejoindre une pool de minage

<chapterId>b57a6105-0a53-5fe9-bad1-d6d9daf97c0d</chapterId>


### Pourquoi rejoindre une pool

On peut imaginer une pool de minage comme une coopérative agricole. Les agriculteurs mettent en commun leur production pour réduire la variance de l’offre et de la demande et ainsi obtenir des revenus plus stables pour leur exploitation. Une pool de minage fonctionne de la même manière et la matière première mise en commun sont des hash. En effet, la découverte d’un seul hash valide permet la création d’un bloc et ainsi de remporter la [coinbase](https://planb.academy/resources/glossary/coinbase-transaction) ou la récompense aujourd’hui de 6,25 BTC plus les frais des transactions inclus dans le bloc. Si vous minez seul, vous ne serez récompensé que lorsque vous trouverez un bloc. Étant en compétition contre tous les autres mineurs de la planète, vous auriez donc très peu de chances de remporter ce grand loto et vous devriez malgré tout payer les frais associés à l’utilisation de votre mineur sans aucune garantie de réussite. Les pools de minage viennent répondre à cette problématique en mutualisant la puissance de calcul de plusieurs (milliers) de mineurs et en partageant la récompense de ces derniers en fonction du pourcentage de participation au hashrate de la pool lorsqu’un bloc a été trouvé. Pour visualiser vos chance de miner un bloc seul vous pouvez utiliser cet outil. En rentrant les informations d’un Antminer S9 on voit que les chances de trouver un hash permettant la création d’un block sont de 1/24 777 849 chaque bloc ou de 1/ 172 068 par jour. Il faudrait en moyenne (avec un hashrate et une difficulté constante) 471 ans pour trouver un bloc.

Malgré tout, comme dans Bitcoin tout est probabilité, il arrive parfois que des “solo miner” soit récompensés pour cette prise de risque : Solo Bitcoin Miner Solves Block With Hash Rate of Just 10 TH/s, Beating Extremely Unlikely Odds – Decrypt

Si vous aimez jouer, vous pouvez essayer, mais notre guide ne s’orientera pas dans cette direction. Au lieu de cela, nous allons nous concentrer sur la pool de minage qui convient le mieux à nos besoins pour créer un système de chauffage.

### Choisir une pool

Les considérations à avoir en choisissant une pool de minage sont le fonctionnement des récompenses de la pool, qui peuvent être différentes, ainsi que le montant minimum avant de pouvoir retirer les récompenses sur une adresse. Par exemple, Braiins, qui propose le logiciel dont nous parlons ici, propose également une pool. Cette pool a un système de récompense appelé “Score” qui encourage les mineurs à miner pendant de longues périodes. La participation inclut un facteur de temps d’activité qui est exprimé avec un “scoring hashrate”. Dans notre cas, où nous souhaitons un système de chauffage qui peut être allumé pendant quelques minutes seulement, ce n’est pas le système de récompense idéal. Nous préférons plutôt un système de récompense qui nous donne une récompense égale pour chaque participation. De plus, le montant minimum de retrait pour Braiins Pool est de 100 000 sats et On-Chain. Nous perdons donc quelques sats en frais de transaction et une partie de notre récompense peut être bloquée si nous ne minons pas suffisamment pendant l’hiver.

Le modèle de récompense qui nous intéresse est le PPS, qui signifie « pay-per-share ». Cela signifie que le mineur recevra une récompense pour chaque partage valide. Il existe également une variante de ce système, le FPPS (Full Pay Per Share), qui divise non seulement la récompense de la coinbase, mais aussi les frais de transaction inclus dans le bloc. Les pools de minage que nous vous recommandons pour connecter votre minage/chauffage sont Lincoin Pool (FPPS) et Nicehash (PPS).

- Nicehash : L’avantage de Nicehash est que le retrait peut être effectué en utilisant Lightning avec des frais minimes. De plus, le montant minimum de retrait est de 2000 sats. L’inconvénient est que Nicehash utilise son hashrate pour la blockchain la plus rentable, sans donner vraiment le contrôle à l’utilisateur et elle ne participe donc pas forcément au hashrate de Bitcoin.

- Lincoin : L’avantage de Lincoin est le nombre de fonctionnalités proposées, tels qu’un tableau de bord détaillé, la possibilité de faire des retraits avec un [Paynym](https://planb.academy/resources/glossary/paynym) (BIP 47) pour une meilleure protection de la vie privée, et l’intégration d’un bot Telegram ainsi que des automatisations directement configurables dans l’application mobile. Cette pool ne mine que des blocs Bitcoin mais le montant minimum pour retirer reste élevé à 100 000 sats. Nous examinerons plus en détail l’interface d’une de ces pools dans un prochain article.

### Configurer la pool dans Braiins OS+

Pour configurer une pool dans Braiins 0S+, il faudra créer un compte dans l’une des pools de votre choix. Ici nous allons prendre l’exemple de Lincoin :

![Tableau de bord de la pool Lincoin, une flèche pointant vers le bouton Connect To Pool.](assets/en/076.webp)

Une fois votre compte créé, cliquez sur Connect To Pool

Ensuite copiez l’adresse [Stratum](https://planb.academy/resources/glossary/stratum) ainsi que votre username :

![Fenêtre Connect To Pool de Lincoin : flèches vers l’adresse Stratum à copier et vers le nom d’utilisateur, tous deux masqués.](assets/en/077.webp)

Vous pouvez à présent retourner dans l’interface de Braiins OS+ afin de rentrer ces identifiants. Pour le mot de passe, vous pouvez laisser le champ vide.

![Braiins OS+, page Configuration, Pools : une pool activée avec ses champs Pool URL, Username et Password, et Add New Pool.](assets/en/078.webp)

## Optimiser les performances de son Antminer S9

<chapterId>25380972-31c7-540d-80d8-17a06b171ca0</chapterId>


L’overclocking et l’autotuning consistent tous deux à ajuster les fréquences sur les cartes de hachage pour améliorer les performances de l’ASIC. La différence entre les deux réside dans la complexité de ces réglages de fréquence.

L’overclocking est un ajustement simple qui consiste à augmenter la fréquence sur les cartes de hachage pour augmenter le taux de hachage de la machine. L’underclocking, quant à lui, consiste à diminuer la fréquence d’horloge d’un circuit intégré en dessous de sa fréquence nominale. En réduisant la fréquence d’horloge d’un ASIC par l’underclocking, on réduit également la chaleur générée par le matériel. Cela permet de diminuer la vitesse des ventilateurs nécessaires pour refroidir l’ASIC, car ils n’ont pas à travailler aussi dur pour maintenir une température appropriée. En réduisant la vitesse des ventilateurs, le bruit généré par l’ASIC est également réduit. Cela peut être particulièrement utile pour les utilisateurs qui utilisent des ASIC à la maison et qui cherchent à minimiser les perturbations sonores causées par le matériel de minage.

Braiins OS+ prend en charge l’overclocking, l’underclocking des ASICs et l’autotuning. Il permet aux utilisateurs de régler la fréquence d’horloge de leur matériel de manière flexible pour maximiser les performances ou économiser de l’énergie selon leurs préférences.

### Optimiser les performances de son Antminer S9 avec l'auto-tuning

Avant 2018, les mineurs avaient deux moyens de gagner un avantage dans leur activité : trouver de l’électricité à un coût raisonnable et acheter du matériel plus efficace. Cependant, en 2016, une nouvelle avancée a été découverte dans le domaine des logiciels et des micrologiciels miniers, appelée AsicBoost. Cette technique permet aux mineurs d’accélérer leur minage d’environ 20% en modifiant le micrologiciel exécuté sur leurs appareils.

Aujourd’hui, il existe une nouvelle avancée dans le secteur des logiciels et des micrologiciels miniers appelée autoréglage (ou autotuning) qui offre un avantage encore plus important qu’AsicBoost. Les ASIC sont composés de nombreuses petites puces informatiques qui effectuent le hachage. Ces puces sont faites de silicium, le même élément largement utilisé dans les semi-conducteurs et autres composants microélectroniques. Le point clé ici est que toutes les puces de silicium ne sont pas identiques, chacune peut varier légèrement dans ses propriétés électriques. Les fabricants de matériel le savent et publient les spécifications de performances de leurs machines minières en fonction de la limite inférieure de leurs tolérances. En d’autres termes, les fabricants connaissent la fréquence qui fonctionne le mieux pour les puces moyennes et ils utilisent cette fréquence de manière uniforme pour toutes les puces de la machine.

Cela met une limite supérieure au taux de hachage qu’une machine peut avoir. L’auto-tuning est un processus par lequel des algorithmes évaluent les fréquences optimales pour le hachage puce par puce, au lieu de traiter l’ensemble de la machine comme une seule unité. Cela signifie qu’une puce de meilleure qualité qui peut effectuer plus de hachages par seconde obtiendra une fréquence plus élevée, et une puce de qualité inférieure qui peut effectuer relativement moins obtiendra une fréquence plus faible. Le réglage automatique par puce est essentiellement un moyen d’optimiser les performances d’un ASIC via le logiciel et le micrologiciel qui y sont exécutés.

Le résultat final est un taux de hachage plus élevé par watt d’électricité, ce qui signifie des marges bénéficiaires plus importantes pour les mineurs. La raison pour laquelle les machines ne sont pas distribuées avec ce type de logiciel est que la variance par machine n’est pas souhaitable, car les clients veulent savoir exactement ce qu’ils obtiennent et il est donc une mauvaise idée pour les fabricants de vendre un produit qui n’a pas des performances constantes et prévisibles d’une machine à l’autre. En outre, le réglage automatique par puce nécessite des ressources de développement considérables, car il est complexe à mettre en place. Les fabricants dépensent déjà beaucoup de ressources pour développer leurs propres firmwares. Il existe des solutions logicielles qui permettent de mettre en place l’autotuning, comme Braiins OS+. En plus d’améliorer les performances de l’ASIC jusqu’à 20%.

# Section finale

<partId>fa42ec0b-b1fd-47f6-8268-6eab684c1d2b</partId>

## Avis & Notes

<chapterId>6af13742-df68-5cf4-b7aa-93dc0c2eaae9</chapterId>
<isCourseReview>true</isCourseReview>

## Examen final

<chapterId>f51a7c88-3b7e-48df-b45f-22bb10fe619f</chapterId>
<isCourseExam>true</isCourseExam>

## Conclusion

<chapterId>2941f29a-d6ce-4a3c-b61b-6e399f5395b1</chapterId>
<isCourseConclusion>true</isCourseConclusion>