---
name: Tapping into Taproot Assets
goal: Maîtriser le protocole Taproot Assets pour le multi-actifs sur Bitcoin et Lightning
objectives:
  - Comprendre les fondements cryptographiques et l'architecture de Taproot Assets
  - Installer et configurer TAPD avec LND pour des environnements de production
  - Créer, transférer et gérer des actifs sur Bitcoin et Lightning
  - Mettre en œuvre des systèmes de fédération d'univers et de distribution de preuves
  - Développer et déployer des applications Taproot Assets dotées de fonctionnalités avancées
---

# Découvrir Taproot Assets

Explorez le révolutionnaire Taproot Assets Protocol (TAP), qui permet une fonctionnalité multi-actifs native sur Bitcoin et le Lightning network. Ce cours technique complet vous accompagne des fondements cryptographiques jusqu'au déploiement en production, et couvre tout ce qui est nécessaire pour émettre, transférer et gérer des actifs numériques en s'appuyant sur le modèle de sécurité de Bitcoin.

À travers une mise en œuvre pratique et des exemples concrets, vous maîtriserez les structures d'arbres de merkle épars à somme (MerkleSum Sparse Merkle Tree), comprendrez la Client-side validation et apprendrez à tirer parti des fonctionnalités de confidentialité de Taproot pour une gestion d'actifs évolutive. Déployez des noeuds TAP prêts pour la production, intégrez-les aux canaux Lightning pour des transferts d'actifs instantanés et créez des applications grâce à l'écosystème complet d'API.

Whether you're building stablecoins, NFTs, or custom financial instruments, this course provides the technical depth and practical skills to leverage Taproot Assets for next-generation Bitcoin applications.

Note : Les vidéos de ce cours sont uniquement disponibles en anglais.

+++

# Introduction
<partId>f8d4a3c7-9b2e-4e5f-a1d3-8c6f9e2b4a15</partId>

## Course presentation
<chapterId>a2e5f8b9-4c3d-41e7-b9f2-6d8a3c5e9f14</chapterId>

Bienvenue dans ce cours technique avancé consacré à Taproot Assets, conçu pour les développeurs expérimentés prêts à étendre les capacités de Bitcoin aux protocoles multi-actifs. Ce cours offre une couverture complète du Taproot Assets Protocol, des fondements théoriques jusqu'au déploiement en production.

**Section 1: Protocol Foundations**

**Partie 1, Le Taproot Asset Protocol.** Cette partie explore l'architecture cryptographique qui sous-tend Taproot Assets. Vous comprendrez comment les MerkleSum Sparse Merkle Trees permettent des systèmes de preuves efficaces, comment les actifs sont intégrés dans les transactions Bitcoin et comment le protocole préserve la confidentialité tout en permettant la vérification. Nous abordons l'intégration avec le Lightning network pour les transferts instantanés ainsi que le système d'univers pour la distribution des preuves.

**Section 2: Installation and Configuration**

**Partie 2, Installation et configuration initiales.** Cette partie se concentre sur le déploiement pratique. Vous apprendrez plusieurs méthodes d'installation, notamment la compilation depuis les sources, le déploiement de binaires et l'intégration avec Lightning Terminal (LitD). Nous couvrons à la fois les environnements de développement avec Polar et les configurations de production, avec une sécurité et une intégration système appropriées.

**Section 3: Operations and Development**

**Partie 3, Premières émissions et transactions.** Cette partie traite des opérations sur les actifs du point de vue de la CLI et de l'API. Vous maîtriserez l'émission d'actifs fongibles et non fongibles, l'exécution de transferts on-chain et Lightning, ainsi que la gestion du cycle de vie des actifs, y compris les destructions. Nous explorons l'architecture complète de l'API, avec les interfaces REST et gRPC.

**Section 4: Advanced Topics**

The final section addresses production concerns including running price oracles, managing universe federations, building nodes from scratch, and maintaining TAPD installations. You'll learn to build applications leveraging PSBTs for complex multi-party operations.

Ce cours met l'accent sur la mise en œuvre pratique, avec des exemples de code réels, des interactions avec l'API et des conseils de dépannage pour les déploiements en production. Plongeons-nous dedans !

# Le Taproot Asset Protocol 
<partId>d7f9e2c4-3a5b-4f8e-9c1d-2b6a8e5f3d17</partId>
## Le Lightning Network multi-actifs
<chapterId>84aeb178-895e-4212-aba3-4c7a015d31e2</chapterId>

:::video id=c8788ec8-780c-46ab-ac5c-9eb0dcd20590:::

### Une histoire de paiements entre actifs

Avant d'entrer dans les mécanismes du protocole, découvrons ensemble ce que le Taproot Assets Protocol rend possible à travers un scénario concret.

Imaginez un [Lightning Network](https://planb.academy/resources/glossary/lightning-network) composé de milliers de noeuds reliés par des canaux remplis de satoshis. Imaginez maintenant les bords de ce réseau : des canaux qui contiennent non seulement des bitcoins, mais aussi divers actifs, des stablecoins en dollars américains aux jetons libellés en euros. Les actifs peuvent partir d'un côté du réseau, traverser toute la liquidité en satoshis du centre, puis ressortir vers un noeud situé à l'autre extrémité. Les canaux intermédiaires transportent des paiements Lightning ordinaires ; seules les extrémités manipulent des Taproot Assets.

Prenons un exemple concret. Alice vit aux États-Unis et détient un **stablecoin en USD** sur le Lightning Network grâce à Taproot Assets. Elle se rend à Berlin pour une conférence et y retrouve son ami Roberto, venu du Mexique, qui détient un **stablecoin adossé au peso**. Après un déjeuner ensemble, Alice règle l'addition avec son stablecoin en USD, mais le restaurant, situé à Berlin, choisit de recevoir le paiement en **stablecoin adossé à l'euro**. Roberto rembourse ensuite sa part à Alice en pesos, tandis qu'Alice choisit de recevoir ce remboursement en satoshis.

Toutes ces transactions entre actifs différents sont routées de manière transparente à travers les canaux en satoshis situés au centre du Lightning Network. Si cette histoire précise est une fiction, toute la technologie qui la rend possible est bien réelle et fonctionne aujourd'hui sur le mainnet.

### Comment TAP rend cela possible

Le **Taproot Assets Protocol (TAP)** est facultatif (opt-in), repose sur la validation côté client, ne nécessite aucune modification du consensus de Bitcoin et est disponible sur le mainnet. Les actifs sont intégrés dans des transactions [Taproot](https://planb.academy/resources/glossary/taproot), si bien que même l'émission d'un actif n'exige pas de frais élevés.

Lorsqu'Alice veut émettre un actif fongible (appelons-le « beefbucks »), elle en précise l'offre totale, définit le type d'actif comme fongible et ajoute les métadonnées qu'elle souhaite inclure. Le **Taproot Assets Daemon (TAPD)** construit alors un ensemble d'arbres de Merkle spécialisés, appelés **Merkle Sum Sparse Merkle Trees**, pour stocker toutes ces données. Nous explorerons ces structures de données en détail dans le chapitre suivant.

Pour inscrire ces données dans la [blockchain](https://planb.academy/resources/glossary/blockchain) Bitcoin, TAPD agrège l'ensemble des arbres de Merkle en un hash racine, ajoute ce hash racine à l'arbre de scripts Bitcoin, puis intègre le tout dans une adresse Bitcoin grâce au **TAPTweak**. Pour quiconque observe la blockchain, la transaction d'émission ressemble à une simple transaction Taproot. Personne ne peut savoir que des données d'actifs y ont été intégrées sans détenir les preuves cryptographiques. C'est ce que l'on appelle la **validation côté client**.

### Transferts on-chain

Lorsqu'Alice veut envoyer 100 de ses 1 000 beefbucks à Bob, leurs noeuds TAPD prennent l'arbre de Merkle actuel (dans lequel Alice détient 1 000 beefbucks) et construisent deux nouveaux arbres de Merkle : l'un dans lequel Alice détient 900 beefbucks, l'autre dans lequel Bob en détient 100. Alice utilise son [UTXO](https://planb.academy/resources/glossary/utxo) porteur d'actifs comme input d'une transaction comportant au moins deux outputs : un pour son arbre mis à jour et un pour le nouvel arbre de Bob.

Le protocole prend aussi en charge les **transactions internes**, dans lesquelles les actifs se déplacent entre les feuilles d'un même ensemble d'arbres de Merkle. Une transaction on-chain reste nécessaire pour inscrire le nouvel état, mais cela ouvre la voie à des cas d'usage intéressants.

### Des canaux Lightning avec des actifs

Si Alice détient un UTXO contenant des actifs et souhaite ouvrir un canal Lightning avec Bob, elle peut utiliser cet UTXO porteur d'actifs comme input de financement du canal. Le canal obtenu contient à la fois des satoshis et des Taproot Assets. Une fois le canal ouvert, Alice et Bob peuvent s'envoyer des actifs dans les deux sens, en mettant à jour le solde d'actifs du canal. On-chain, cela ressemble à l'ouverture de n'importe quel autre canal Taproot.

### Le noeud de périphérie

La dernière pièce du puzzle Lightning multi-actifs est le **noeud de périphérie** (edge node). Un noeud de périphérie opère à la frontière entre les canaux d'actifs et les canaux en satoshis.

Supposons qu'Alice gère un service de portefeuille doté d'un noeud de périphérie. Ses clients (Bob, Carol, Diego) ont tous des canaux en stablecoin USD avec ce noeud. Le noeud de périphérie dispose aussi de canaux classiques en satoshis qui le relient au reste du Lightning Network. De l'autre côté du réseau, Elena et Frank sont connectés à un autre noeud de périphérie qui prend en charge un stablecoin en euros.

Lorsque Bob veut payer Elena, le noeud de périphérie d'Alice calcule combien d'unités de stablecoin Bob doit envoyer, puis transmet le paiement sous la forme d'un paiement Lightning classique en satoshis. Ce paiement est routé à travers le réseau jusqu'au noeud de périphérie d'Elena, qui convertit les satoshis en stablecoins en euros et met à jour le solde de son canal avec Elena.

Autrement dit, Bob a envoyé des stablecoins en USD et Elena a reçu des stablecoins en euros, la liquidité en satoshis du Lightning Network comblant l'écart de manière transparente. Après la coordination initiale entre les noeuds Taproot Assets, le paiement est routé comme n'importe quel autre paiement Lightning, avec la même liquidité, la même rapidité et les mêmes garanties de sécurité.

## Taproot Assets : un nouveau protocole pour Bitcoin et Lightning multi-actifs
<chapterId>b3c8d5f2-7e4a-4b9c-a6f1-5d9e2c3b8f16</chapterId>

:::video id=f45eeea0-6583-498b-af6a-c148cbe0ed00:::

### Comprendre Taproot Asset

Le [Taproot](https://planb.academy/resources/glossary/taproot) Asset (à l'origine Taproot Asset Representation Overlay, alias Taro) représente une avancée majeure dans les capacités de Bitcoin, en introduisant un nouveau protocole reposant sur Taproot pour émettre des actifs directement sur la [Blockchain](https://planb.academy/resources/glossary/blockchain) Bitcoin. Ce qui rend Taproot Asset particulièrement révolutionnaire, c'est sa capacité à permettre le transfert fluide de ces actifs sur le [Lightning network](https://planb.academy/resources/glossary/lightning-network), en combinant la sécurité de la couche de base de Bitcoin avec la rapidité et l'efficacité des paiements Lightning.

Puisque Taproot Asset repose fondamentalement sur Taproot, comprendre ce protocole exige une solide maîtrise des mécanismes et des capacités de Taproot. L'intégration avec Taproot n'est pas une simple commodité technique, mais bien la pierre angulaire qui permet l'approche unique de Taproot Asset en matière de représentation et de transfert d'actifs. Ce socle Taproot permet à Taproot Asset de tirer parti du modèle de sécurité existant de Bitcoin tout en introduisant de nouvelles fonctionnalités jusque-là impossibles.

Les actifs Taproot peuvent être conçus comme des [UTXOs](https://planb.academy/resources/glossary/utxo) spécialisés qui existent à l'intérieur d'un UTXO Taproot de Bitcoin, créant ainsi une structure imbriquée qui conserve les garanties de sécurité de Bitcoin tout en permettant de nouveaux types d'actifs. Cette approche architecturale signifie que la création d'actifs Taproot ne nécessite qu'une seule transaction Taproot on-chain, sans limite théorique au nombre d'actifs pouvant être créés au sein de cette unique transaction. Le processus de création intègre les informations de l'actif directement dans les transactions Bitcoin, de manière à les rendre indiscernables des transactions Taproot ordinaires pour les observateurs extérieurs, ce qui préserve la confidentialité tout en offrant des capacités étendues.

### MerkleSum comme fondation cryptographique

Taproot Asset emploie une structure de données sophistiquée appelée MerkleSum Sparse [Arbre de merkle](https://planb.academy/resources/glossary/merkle-tree), qui combine plusieurs concepts cryptographiques pour atteindre les objectifs de sécurité et d'efficacité du protocole. Lorsqu'il dépense un Taproot asset, l'utilisateur doit prouver sa propriété au moyen d'une preuve d'inclusion dans un arbre de merkle, démontrant que son actif existe au sein de la structure d'arbre engagée. Cependant, les exigences de Taproot Asset vont au-delà des simples preuves d'inclusion : le protocole doit aussi démontrer que les transactions de dépense abandonnent correctement la propriété des actifs, ce qui suppose de prouver l'absence de données plutôt que leur présence.

Les Sparse Merkle Trees résolvent le défi de la preuve d'absence de données en stockant les objets à des emplacements de feuilles définis par l'expression binaire du condensat [SHA256](https://planb.academy/resources/glossary/sha256) de ces données. Ce placement déterministe signifie que n'importe quel objet peut produire le chemin exact vers l'endroit où il se trouverait dans l'arbre s'il était présent. Lorsqu'un actif est dépensé ou transféré, le protocole peut prouver que l'actif a été retiré de son emplacement attendu sans révéler l'intégralité de la structure de l'arbre.

L'aspect « Sum » introduit des garanties de sécurité supplémentaires spécialement conçues pour les protocoles d'actifs. Dans un Merkle Sum Tree, chaque feuille contient des valeurs numériques représentant des quantités d'actifs, et chaque noeud interne porte la somme de toutes les valeurs de son sous-arbre. La racine de l'arbre contient donc la somme totale de tous les actifs de l'ensemble de la structure. Cette propriété de sommation fournit des garanties cruciales contre l'Inflation : en examinant la somme à la racine, les validateurs peuvent vérifier efficacement que les actifs stockés dans l'arbre n'ont pas été gonflés artificiellement, sans avoir à examiner chaque actif individuellement.

La structure complète du MerkleSum Sparse Merkle Tree s'intègre de manière fluide à la fonctionnalité Taproot de Bitcoin grâce à un processus qui intègre la racine de l'arbre dans une feuille de l'arbre Taproot. En utilisant le mécanisme de tap Tweak, le protocole s'engage sur la racine de l'arbre au sein même de la transaction, créant un lien cryptographique incassable entre la transaction Bitcoin et les données de l'actif Taproot.

### Intégration au Lightning network et transferts d'actifs

L'intégration des Taproot assets fongibles au Lightning network représente l'une des fonctionnalités les plus convaincantes du protocole. Pour envoyer un Taproot asset donné via Lightning, les [noeuds](https://planb.academy/resources/glossary/node) émetteur et récepteur doivent tous deux disposer de canaux compatibles avec Taproot Asset qui détiennent l'actif précis à transférer. En revanche, tous les canaux intermédiaires de la route de paiement n'ont pas besoin de détenir les Taproot assets transférés, ni même d'en avoir connaissance. Cette capacité de routage permet des cas d'usage puissants où Alice pourrait router un actif Lightning USD via Bob, Carol et potentiellement de nombreux autres noeuds intermédiaires avant d'atteindre Dan, seuls les canaux situés aux extrémités du paiement ayant besoin de connaître le Taproot asset.

Le transfert d'actifs Taproot on-chain nécessite de réorganiser la structure sous-jacente de l'arbre de merkle et de publier une nouvelle transaction on-chain qui s'engage sur la racine mise à jour de l'arbre. Cependant, le protocole prend en charge un nombre illimité de transactions Taproot Asset internes au sein d'une seule transaction Bitcoin on-chain, ce qui apporte des avantages considérables en matière de scalabilité. Lorsque des actifs Taproot doivent être envoyés à différents détenteurs de clés Taproot, le protocole emploie un mécanisme de division des actifs. L'expéditeur met à jour son propre MerkleSum Sparse Merkle Tree en ajustant les soldes et en recalculant la [racine de merkle](https://planb.academy/resources/glossary/merkle-root) afin de refléter le transfert sortant, tandis que, simultanément, un second MerkleSum Sparse Merkle Tree est engagé dans un nouvel output Taproot contrôlé par le destinataire.

Au-delà des simples transferts d'actifs, l'intégration au Lightning network prend en charge une fonctionnalité d'échange automatique d'actifs. Les factures Lightning peuvent être payées ou reçues avec des actifs Taproot, la conversion automatique en bitcoins étant assurée par l'une ou l'autre des parties à la transaction. Cette capacité ouvre la voie à des paiements inter-actifs fluides, où les utilisateurs peuvent payer des factures Lightning libellées en bitcoins à partir de leurs avoirs en actifs Taproot, ou inversement. Le mécanisme d'échange automatique masque une grande partie de la complexité des paiements Lightning multi-actifs, offrant des expériences utilisateur naturelles tout en tirant parti de la sophistication technique du protocole Taproot Asset.

Les services d'univers jouent un rôle de soutien essentiel en fournissant des informations sur les actifs et en conservant les preuves pour les détenteurs d'actifs. Ces services fonctionnent de manière similaire aux explorateurs de blocs Bitcoin, mais se spécialisent dans l'affichage des données de transactions Taproot Asset, qui sont stockées off-chain auprès des clients Taproot Asset plutôt que directement sur la blockchain Bitcoin. En conservant les historiques détaillés des transactions off-chain tout en maintenant des engagements cryptographiques on-chain, le protocole obtient des gains de scalabilité sans sacrifier la sécurité.


## Merkle Sum Sparse Merkle Trees
<chapterId>6b4ab386-9c4c-4a6c-a260-2cd589e1c9de</chapterId>

:::video id=92add1f7-d1c7-4846-99e1-31d0b43fcc6e:::

### Pourquoi cette structure de données ?

Dans les chapitres précédents, nous avons indiqué que TAPD stocke les données d'actifs dans des **Merkle Sum Sparse Merkle Trees**. Découvrons maintenant ensemble ce qu'est réellement cette structure de données, pourquoi elle a été conçue ainsi et comment elle est intégrée dans une transaction Bitcoin. Ce chapitre est plus conceptuel que pratique, mais comprendre ces fondations rendra chacune des opérations suivantes bien plus intuitive.

Lorsque nous émettons un actif (disons « beefbucks »), nous devons pouvoir prouver trois choses :

1. **La propriété** : nous détenons bien l'actif.
2. **L'absence d'inflation** : nous n'avons pas créé plus d'unités que celles déclarées.
3. **Le transfert** : lorsque nous envoyons des actifs à Bob, nous pouvons prouver que nous ne possédons plus ce que nous avons envoyé.

Le Merkle Sum Sparse Merkle Tree résout ces trois problèmes au sein d'une seule structure élégante. Décomposons-la en ses deux composantes.

### La partie « Sparse » : prouver l'inclusion et l'exclusion

Imaginez un immense [arbre de Merkle](https://planb.academy/resources/glossary/merkle-tree) comportant un très grand nombre de positions de feuilles possibles. Lorsque TAPD crée un actif, il génère un **Asset ID**. La représentation binaire de cet identifiant sert de carte : chaque bit (un ou zéro) indique s'il faut aller à droite ou à gauche en descendant de la racine vers une feuille. Autrement dit, l'Asset ID définit de manière déterministe l'emplacement exact des données de l'actif dans l'arbre.

Cette conception a une conséquence puissante. Pour prouver qu'un actif existe dans l'arbre, on fournit la preuve d'inclusion de Merkle qui suit le chemin défini par l'Asset ID. Pour prouver qu'un actif n'existe *pas*, on montre que la position de feuille attendue est vide. La nature « clairsemée » (sparse) de l'arbre, dont la plupart des feuilles sont vides avec des hashs nuls, rend ces preuves d'absence efficaces.

Cela résout les problèmes un et trois : nous pouvons prouver que nous possédons un actif (preuve d'inclusion) et prouver que nous ne le possédons plus après un transfert (preuve d'exclusion à la position d'origine).

![Navigation binaire dans un Sparse Merkle Tree : depuis le hash racine, chaque bit 0 ou 1 oriente vers la gauche ou vers la droite](assets/en/002.webp)

### La partie « Sum » : empêcher l'inflation

La composante « sum » ajoute une valeur numérique à chaque feuille. Si nous émettons 100 beefbucks, la feuille qui contient les données de notre actif porte la valeur 100. Chaque noeud interne de l'arbre porte la somme de toutes les valeurs de son sous-arbre. Ainsi, le hash racine de l'arbre encode la quantité totale de tous les actifs qu'il contient.

Lorsque nous envoyons 50 beefbucks à Bob, notre arbre est mis à jour : notre feuille passe de 100 à 50, et les sommes se propagent jusqu'à la racine. Si nous tentions de mentir sur notre solde (en prétendant détenir encore 100 tout en envoyant 50 à Bob), les preuves de Merkle seraient incohérentes. Autrement dit, nous ne pouvons pas gonfler l'offre sans invalider nos propres preuves, ce qui reviendrait en pratique à brûler nos actifs.

### Des couches d'arbres : une forêt de Merkle

La structure de données complète n'est pas un arbre unique, mais une série de couches :

1. **Le niveau actif** : la couche inférieure, où les données de chaque actif (nom, métadonnées, soldes) sont stockées dans les feuilles.
2. **Le niveau groupe** : au-dessus du niveau actif, cette couche regroupe les actifs fongibles. Tous les beefbucks émis lors de différentes séries appartiennent au même groupe, ce qui les rend interchangeables. C'est cette couche qui permet des fonctionnalités comme l'émission en plusieurs tranches.
3. **L'arbre Taproot de Bitcoin** : l'arbre de scripts Bitcoin standard, dans lequel toute la forêt de Merkle est inscrite.

Cette structure en couches permet aussi d'exiger des signatures par [clé privée](https://planb.academy/resources/glossary/private-key) à différents niveaux, ce qui apporte à la fois sécurité et souplesse selon les cas d'usage. Par exemple, une signature de la clé de groupe peut autoriser de nouvelles séries d'émission, tandis que les clés propres à chaque actif contrôlent les transferts.

![Les trois couches de la forêt de Merkle : l'arbre Taproot en blanc, le niveau groupe en orange et le niveau actif en bleu](assets/en/003.webp)

![Arbre d'actifs à deux niveaux : le hash racine TAP et ses feuilles TAP en haut, le hash racine de l'actif et ses feuilles en bas](assets/en/001.webp)

### De la forêt de Merkle à la transaction Bitcoin

Comment toutes ces données se retrouvent-elles concrètement sur la blockchain Bitcoin ? Le processus tient en un mot : **TAPTweak**.

TAPD agrège toute la forêt de Merkle jusqu'à un unique hash racine. Ce hash racine est ensuite intégré dans une adresse Bitcoin grâce au mécanisme de taptweak évoqué plus haut :

$$Q = P + H(P \| c) \cdot G$$

Le résultat est un output Taproot d'apparence parfaitement standard. Pour quiconque examine la blockchain, il s'agit d'une transaction ordinaire. Seules les parties qui détiennent les preuves d'actifs (les chemins à travers la forêt de Merkle) peuvent vérifier que des actifs y sont intégrés.

On peut se représenter les Taproot Assets comme vivant à l'intérieur d'un UTXO Bitcoin. Lors d'une émission, TAPD communique avec LND (qui communique lui-même avec Bitcoin Core) pour créer une transaction dont l'output contient toute la forêt de Merkle intégrée. Les inputs sont des UTXO bitcoin classiques qui financent la transaction, et l'output est une adresse Taproot qui renferme discrètement l'ensemble de votre arbre d'actifs.

![Transaction Bitcoin : des inputs alimentent un UTXO Taproot dont l'output contient la structure d'arbre de Merkle intégrée](assets/en/004.webp)

## Démonstration de Taproot Assets
<chapterId>e6f3a8d1-9c2b-4e7f-b5a8-3d1c6f9e8b27</chapterId>

:::video id=aa81d3c5-27a6-46a2-9f7d-5097c2aa63ec:::

### Introduction au client Taproot Asset

Le client Taproot Asset représente une avancée significative dans la capacité de Bitcoin à gérer des actifs numériques, et il est désormais accessible publiquement aux développeurs et aux passionnés qui souhaitent l'explorer. Ce chapitre vous guidera tout au long du processus complet de téléchargement, d'installation, de configuration et d'utilisation de Taproot Asset, en vous fournissant les connaissances de base nécessaires pour commencer à travailler avec cette technologie innovante. Comme Taproot Asset évolue rapidement, il est essentiel d'aborder cette nouvelle technologie avec la prudence appropriée et de rester informé des derniers développements et de la documentation.

Avant de plonger dans le processus d'installation, vous devez vous assurer que votre système répond aux prérequis nécessaires pour exécuter Taproot Asset efficacement. L'exigence la plus critique est d'établir une connexion à un noeud Lightning Network Daemon (LND), car Taproot Asset fonctionne comme une surcouche construite au-dessus de l'infrastructure du Lightning network. Bien qu'il soit techniquement possible de connecter Taproot Asset à un noeud LND distant, l'approche la plus simple et la plus directe consiste à le connecter à un noeud s'exécutant sur la même machine que celle où vous prévoyez d'installer Taproot Asset.

Pour une installation à partir du code source, qui offre le plus de flexibilité et les fonctionnalités les plus récentes, vous aurez besoin de Go version 1.18 ou supérieure installé sur votre système. Le processus d'installation créera deux binaires principaux qui forment le coeur du système Taproot Asset : le daemon Taproot Asset (taro-d) et l'outil d'interface en ligne de commande (taro-cli). Pour les premières expérimentations et le travail de développement, connecter Taproot Asset à un réseau Regtest via Polar offre un excellent environnement de test où vous pouvez expérimenter les opérations en toute sécurité sans utiliser de vrais bitcoins.

### Installation et configuration

Le processus d'installation commence par le clonage du dépôt Taproot Asset depuis GitHub, que vous trouverez à l'adresse [github.com/lightninglabs/taro](https://github.com/lightninglabs/taproot-assets). Une fois le dépôt cloné dans le répertoire de votre choix, placez-vous dans le répertoire du projet et exécutez la commande `make install`. Cette commande gère l'ensemble du processus de compilation, en compilant le code source Go et en plaçant les binaires obtenus dans le chemin Go de votre système. Une fois l'opération terminée avec succès, vous devriez disposer de deux binaires essentiels : taro-d (le daemon Taproot Asset) et taro-cli (l'outil d'interface en ligne de commande).

Lorsque vous démarrez le daemon Taproot Asset pour la première fois, il crée automatiquement un répertoire `.taro` dans votre répertoire personnel afin de stocker toutes les données liées à Taproot Asset, y compris les fichiers de configuration, les fichiers de base de données et d'autres données opérationnelles. Bien que le système puisse fonctionner avec les paramètres par défaut, vous avez la possibilité de créer un fichier de configuration personnalisé nommé `taro.conf` dans le répertoire `.taro` afin de définir des paramètres et préférences particuliers. Le fichier de configuration n'est pas obligatoire pour les opérations de base, car vous pouvez fournir tous les paramètres de configuration nécessaires directement via des arguments en ligne de commande au démarrage du daemon.

Le démarrage du daemon Taproot Asset exige de fournir plusieurs informations clés pour établir une communication correcte avec votre noeud LND. La commande de démarrage doit préciser le type de réseau (tel que Testnet), définir des niveaux de débogage appropriés pour le dépannage et la surveillance, et indiquer l'adresse réseau et le port sur lesquels LND écoute les connexions. De plus, le daemon doit connaître l'emplacement de deux fichiers LND essentiels : le macaroon admin, qui fournit les identifiants d'authentification pour accéder aux fonctions d'administration de LND, et le certificat TLS, qui garantit une communication sécurisée entre Taproot Asset et LND.

Une fois correctement configuré et démarré, le daemon Taproot Asset commencera à écouter sur ses ports par défaut, généralement 10029 et 8089, pour différents types de connexions et de communications. Pour les environnements de production ou un fonctionnement continu, vous pouvez envisager de mettre en place un service systemd ou de configurer une entrée crontab afin que le daemon Taproot Asset démarre automatiquement et reste actif même après le redémarrage du système.

### Opérations sur les actifs et transferts

Le processus de création de nouveaux actifs avec Taproot Asset commence par l'opération de frappe (minting) de l'actif, qui représente l'une des capacités les plus fondamentales du système. Grâce à l'outil en ligne de commande taro-cli, vous pouvez frapper des actifs en spécifiant plusieurs paramètres clés qui définissent les caractéristiques et les propriétés de votre nouvel actif numérique. La commande de frappe exige que vous indiquiez le type d'actif (généralement "normal" pour les actifs standards), que vous fournissiez un nom unique pour votre actif et que vous définissiez l'offre totale ou la quantité de l'actif que vous souhaitez créer.

Lors de la frappe d'actifs, vous pouvez choisir d'utiliser l'option "skip batch", qui indique à Taproot Asset de traiter immédiatement l'opération de frappe plutôt que d'attendre pour regrouper plusieurs demandes de création d'actifs. Après avoir frappé des actifs avec succès, vous pouvez vérifier la réussite de l'opération et passer en revue vos avoirs en actifs à l'aide de la commande `assets list`, qui fournit un aperçu complet de tous les actifs associés à votre instance Taproot Asset, y compris des détails tels que les noms des actifs, les quantités et d'autres métadonnées pertinentes.

![Terminal : données JSON d'un univers listant trois actifs, DemoBux, tapsouvenir et BitcoinIsForever, avec leurs hashs racines](assets/en/005.webp)

Taproot Asset prend en charge plusieurs types d'opérations de transfert d'actifs, l'opération de « split » (division) étant l'une des plus courantes et des plus utiles pour les transactions du quotidien. Une opération de split vous permet d'envoyer une partie de vos actifs à un tiers tout en conservant le reste dans votre propre portefeuille. Pour envoyer des actifs à un tiers, vous devez d'abord obtenir une adresse Taproot Asset auprès du destinataire. Contrairement aux adresses Bitcoin traditionnelles, les adresses Taproot Asset sont générées spécifiquement pour des actifs et des montants donnés, ce qui les rend uniques à chaque transaction.

Le processus de transfert implique une coordination entre l'expéditeur et le destinataire : l'expéditeur communique d'abord au destinataire la clé d'information d'amorçage de la genèse (genesis bootstrap info) et le montant du transfert prévu. Le destinataire utilise ensuite ces informations pour générer une adresse Taproot Asset spécifique, destinée à recevoir exactement l'actif et le montant transférés. Une fois qu'il a reçu cette adresse, l'expéditeur peut exécuter le transfert avec la commande `assets send`. Après avoir effectué un transfert d'actifs, vous pouvez vérifier que la transaction a réussi en utilisant à nouveau la commande `assets list`, qui reflétera les soldes d'actifs mis à jour.

Pour poursuivre votre apprentissage et obtenir des informations plus détaillées sur les capacités de Taproot Asset, la documentation complète disponible sur [docs.lightning.engineering](https://docs.lightning.engineering/) fournit de nombreuses ressources, tutoriels et spécifications techniques. Alors que Taproot Asset continue d'évoluer et de gagner en maturité, rester en contact avec la documentation officielle et les ressources de la communauté vous permettra de rester informé des derniers développements et des meilleures pratiques de l'écosystème Taproot Asset.

## Exploiter l'Universe
<chapterId>c9b7e4f3-5d8a-4c2e-9f6b-8a3d5e7c2b19</chapterId>

:::video id=939fd065-61ec-42e0-9f19-543d7bb4f3fd:::

### Taproot Assets version 0.2 : fonctionnalités avancées et implémentation

Taproot Assets version 0.2 représente une avancée significative dans les capacités d'émission d'actifs sur Bitcoin, en s'appuyant sur les concepts fondamentaux introduits dans les versions précédentes. Cette version introduit des fonctionnalités sophistiquées pour la gestion des actifs, la coordination des transactions et la validation des preuves, qui permettent aux développeurs de créer des applications robustes sur la Blockchain Bitcoin. L'implémentation de Lightning Labs, connue sous le nom de Tapd (Taproot Assets Daemon), sert d'implémentation de référence pour ce protocole tout en maintenant l'engagement en faveur de la confidentialité et de la décentralisation.

La version 0.2 introduit une fonctionnalité sophistiquée de groupes d'actifs qui permet des stratégies de création (minting) plus flexibles. Les groupes d'actifs permettent aux développeurs de créer des actifs fongibles sur plusieurs cycles ou tranches de minting, offrant un meilleur contrôle de la gestion de l'offre d'actifs. Lorsque l'émission est activée lors du processus initial de minting, l'actif obtenu fait partie d'un groupe d'actifs pouvant accueillir de futures tranches, chaque opération de minting ultérieure partageant le même identifiant de groupe. À l'inverse, lorsque l'émission est désactivée (comportement par défaut), le processus de minting crée un actif dont l'offre est plafonnée de façon permanente, ce qui permet aux créateurs d'actifs de prendre des engagements crédibles sur les limites de l'offre.

L'une des fonctionnalités puissantes du protocole Taproot Assets est sa capacité à gérer plusieurs types d'actifs au sein d'une seule transaction Bitcoin. Cette capacité améliore considérablement l'efficacité en permettant aux utilisateurs de transférer simultanément divers actifs sans nécessiter de transactions On-chain distinctes pour chaque type d'actif. Le protocole y parvient grâce à des structures de Commitment sophistiquées qui intègrent plusieurs transferts d'actifs dans les mêmes sorties de la transaction Bitcoin, réduisant l'empreinte On-chain tout en préservant les garanties de sécurité de la Blockchain Bitcoin.

### Architecture de l'API et coordination des PSBT

Le Daemon Taproot Assets fournit un accès complet à l'API via plusieurs interfaces, ce qui permet aux développeurs d'intégrer les fonctionnalités d'actifs dans leurs applications à l'aide d'outils et de schémas familiers. La structure de l'API est organisée en quatre services principaux : l'AssetWalletService gère les opérations du portefeuille et les avoirs en actifs, le MintService prend en charge toutes les opérations de création d'actifs, le TaprootAssetService gère les opérations centrales du protocole telles que les transferts et la validation des preuves, et l'UniverseService offre des fonctionnalités de découverte d'actifs, de synchronisation et de distribution des preuves.

Each service within the API architecture is designed to work cohesively while maintaining clear separation of concerns. The API design follows RESTful principles for HTTP endpoints while providing the performance benefits of gRPC for applications requiring high-throughput operations. The comprehensive nature of these APIs enables developers to build complete Taproot Assets applications without requiring direct interaction with the underlying Bitcoin infrastructure.

The Taproot Assets protocol makes sophisticated use of Partially Signed Bitcoin Transactions (PSBTs) to coordinate complex multi-party operations. The implementation extends this concept through two distinct PSBT types: virtual PSBTs and anchor PSBTs. Virtual PSBTs (vPSBTs) represent an innovative extension of the standard PSBT format, specifically designed to coordinate asset-level operations between Taproot Assets daemons. These virtual transactions use the familiar PSBT structure while adding custom fields that communicate asset-specific data such as Merkle tree updates, proof information, and asset commitment details.

Once the asset-level coordination is complete through virtual PSBTs, the parties must create an actual Bitcoin transaction to anchor their asset changes on the blockchain. This process uses standard PSBTs, referred to as anchor PSBTs in the Taproot Assets context. The anchor PSBT coordinates the creation of the Bitcoin transaction that will contain the new asset commitments, ensuring that all parties can contribute their signatures and finalize the on-chain transaction. This dual-PSBT architecture offers significant advantages for application developers by allowing them to reuse existing Bitcoin transaction handling code while providing sophisticated coordination capabilities for complex asset transfers.

### Architecture Universe et systèmes de preuves

Le protocole Taproot Assets repose largement sur des preuves cryptographiques pour permettre des opérations d'actifs sécurisées, privées et vérifiables. Les preuves contiennent des informations complètes sur l'historique d'un actif, notamment sa création, tous les transferts ultérieurs et l'état actuel de sa propriété. Chaque preuve inclut les éléments cryptographiques nécessaires pour valider l'authenticité de l'actif et vérifier que toutes les opérations précédentes ont respecté les règles du protocole. Cette conception permet aux utilisateurs de vérifier de manière indépendante la légitimité d'un actif sans avoir besoin d'accéder à tout l'historique de la Blockchain ni de recourir à des services externes de confiance.

L'implémentation Tapd fournit des outils complets pour travailler avec les preuves via divers points d'accès de l'API. La fonctionnalité de requête de preuve permet aux applications de récupérer des preuves spécifiques auprès des serveurs Universe à l'aide d'identifiants d'actifs ou de clés de groupe. La fonctionnalité d'import de preuves permet aux applications d'ajouter de nouvelles preuves à leurs instances Universe locales, facilitant la distribution des informations sur les actifs à travers le réseau. L'API du portefeuille comprend des points d'accès spécialisés pour vérifier la propriété d'un actif à l'aide de preuves, ce qui implique de contrôler les signatures cryptographiques, de valider les structures d'Arbre de merkle et de s'assurer que toutes les transactions Bitcoin référencées existent sur la Blockchain.

Le système Universe constitue un composant d'infrastructure essentiel qui facilite la découverte des actifs et la distribution des preuves au sein de l'écosystème Taproot Assets. Un Universe peut être conçu comme remplissant plusieurs rôles à la fois : un Mempool virtuel pour les opérations d'actifs en attente, un explorateur de l'historique des actifs, un dépôt de données de preuves et une bibliothèque de transactions pour les opérations terminées. Exploiter un serveur Universe est simple, car la fonctionnalité est directement intégrée au Daemon Taproot Assets : toute instance Tapd peut servir d'Universe en la configurant pour qu'elle écoute sur le port RPC approprié et en veillant à son accessibilité réseau.

Le concept de fédération étend le modèle Universe afin de permettre la coordination entre plusieurs serveurs Universe. Chaque client peut définir sa propre fédération, qui représente un ensemble de serveurs Universe de confiance dont il acceptera les informations sur les actifs et les données de preuves. Les membres d'une fédération se synchronisent périodiquement entre eux, en échangeant des informations sur les actifs nouvellement créés et les transferts terminés. Cette approche fédérée offre de la redondance, améliore la disponibilité des données et permet aux utilisateurs de choisir leurs sources préférées d'informations sur les actifs, tout en équilibrant la décentralisation et les contraintes d'utilisabilité pratique.

L'API REST offre un accès pratique aux fonctionnalités d'Universe via des points d'accès HTTP standard, avec des exemples en Python et en JavaScript montrant comment les applications peuvent interroger les informations sur les actifs, récupérer les données de preuve et interagir avec les serveurs Universe. Le caractère complet de la documentation de l'API et des exemples d'implémentation abaisse la barrière d'entrée pour les développeurs souhaitant créer des applications Taproot Assets, en leur fournissant les ressources nécessaires pour concevoir des applications sophistiquées de gestion d'actifs tout en tirant parti des propriétés de sécurité et de confidentialité de la blockchain de Bitcoin.


# Installation et configuration initiales
<partId>f2d8c5e9-6b3a-4e7c-8d9f-1a5c3b7e9f28</partId>

## Installer depuis les sources
<chapterId>a8e9f3b2-7c5d-4f1e-b6a9-2d8c5e3f7a31</chapterId>
:::video id=70e894f7-3759-48fc-9fcb-a3a1b33a3214:::

### Installer TAPD : guide d'installation complet

Le Taproot assets protocol daemon (TAPD) représente une avancée significative dans les capacités de gestion d'actifs de Bitcoin, permettant aux utilisateurs de créer, transférer et gérer des actifs sur la blockchain de Bitcoin via le Lightning network. Ce guide d'installation complet vous accompagnera tout au long du processus de mise en place de TAPD sur un système Ubuntu, des prérequis initiaux jusqu'à la configuration finale. TAPD fonctionne comme un daemon qui opère conjointement avec Bitcoin core et le Lightning Network Daemon (LND), formant une pile puissante pour la gestion d'actifs.

Avant de commencer l'installation de TAPD, plusieurs prérequis essentiels doivent être réunis pour garantir une mise en place réussie. Votre système doit avoir Bitcoin core (Bitcoind) déjà installé et synchronisé avec la blockchain. Pour cette installation, nous travaillerons sur le Testnet de Bitcoin, qui est l'approche recommandée pour le développement initial et les tests. Le Lightning Network Daemon (LND) doit être en version 0.17 ou supérieure pour prendre en charge TAPD version 0.3, car les versions antérieures ne disposent pas des fonctionnalités et de la compatibilité nécessaires à un fonctionnement correct.

L'installation de TAPD depuis les sources nécessite un environnement de développement Go correctement configuré, avec la version 1.21 ou ultérieure installée, car les versions antérieures peuvent provoquer des erreurs de compilation ou des problèmes de compatibilité. Le processus d'installation requiert également des autorisations système appropriées et un compte utilisateur non root, conformément aux bonnes pratiques de sécurité. TAPD propose plusieurs approches d'installation : l'installation depuis les sources offre le plus de flexibilité et garantit que vous travaillez avec le code le plus récent, tandis que les installations par binaires offrent commodité et rapidité pour les déploiements en production.

### Installation et configuration étape par étape

Le processus d'installation commence par l'obtention du code source de TAPD et la préparation de l'environnement de compilation. Placez-vous dans le répertoire personnel de votre utilisateur et clonez le dépôt TAPD depuis le GitHub officiel de Lightning Labs. Après le clonage, il est essentiel de basculer sur la version précise que vous souhaitez installer plutôt que d'utiliser la branche de développement, qui peut contenir des fonctionnalités instables ou expérimentales. Pour cette installation, nous utiliserons la version 0.3.0, la première version à prendre en charge le Mainnet (il s'agit toujours d'une version alpha).

![Terminal : vérification de la version de Go et git clone du dépôt taproot-assets](assets/en/006.webp)

Le processus de compilation utilise le système de build intégré de Go via le Makefile fourni. La commande `make install` gère automatiquement toutes les étapes de compilation, la résolution des dépendances et l'installation des binaires. Pendant la compilation, le système de build crée deux binaires principaux : `tapd` (le daemon principal) et `tapcli` (l'interface en ligne de commande). Ces binaires sont installés dans votre répertoire de binaires Go, généralement situé à `$HOME/go/bin/`.

Une configuration correcte est cruciale pour le fonctionnement de TAPD, car le daemon doit communiquer à la fois avec Bitcoin core et LND tout en fournissant ses propres points d'accès API. Bien que TAPD puisse être lancé directement depuis la ligne de commande avec tous les paramètres spécifiés sous forme d'options, la création d'un fichier de configuration dédié offre une approche plus facile à maintenir et moins sujette aux erreurs. Le fichier de configuration doit être placé dans le répertoire de données de TAPD, qui doit être créé avant le premier démarrage. Les paramètres de configuration essentiels comprennent la spécification du réseau (Testnet pour le développement, Mainnet pour la production), les niveaux de journalisation de débogage, les détails de connexion à LND et la définition des points d'accès API.

![Terminal : fichier de configuration tapd.conf complet, avec les réglages de réseau, de débogage et de connexion à LND](assets/en/016.webp)

La configuration de la sécurité consiste à indiquer les chemins corrects vers le certificat TLS de LND et les fichiers macaroon. Ces fichiers fournissent les identifiants cryptographiques nécessaires à une communication sécurisée entre TAPD et LND. Les chemins doivent être exacts et accessibles au compte utilisateur qui exécute TAPD, car des chemins incorrects empêcheront le démarrage du daemon.

### Intégration au système et vérification

Intégrer TAPD en tant que service système garantit un fonctionnement fiable, un démarrage automatique et une bonne gestion des dépendances. La création d'un fichier de service systemd permet le démarrage automatique de TAPD, un ordonnancement correct des dépendances et l'intégration avec les outils de journalisation et de surveillance du système. Le fichier de service doit spécifier le bon chemin du binaire, le compte utilisateur et les relations de dépendance avec les autres services. Surtout, le service doit être configuré pour ne démarrer qu'une fois LND pleinement opérationnel, car TAPD dépend des services API de LND.

La configuration systemd doit inclure des politiques de redémarrage appropriées pour gérer les défaillances temporaires et garantir la disponibilité du service. Définir un délai de démarrage raisonnable après l'initialisation de LND aide à éviter les conditions de concurrence lors du démarrage du système ou du redémarrage du service. Une fois le service systemd configuré et activé, les commandes systemd standard permettent une gestion complète du cycle de vie du service. Une bonne intégration du service permet également un démarrage automatique au lancement du système, ce qui garantit que votre installation de TAPD reste opérationnelle même après des redémarrages du système ou des coupures de courant.

Une fois l'installation et la configuration terminées, une vérification approfondie permet de s'assurer que tous les composants fonctionnent correctement. La première étape de vérification consiste à confirmer que tous les services requis s'exécutent correctement : votre système doit afficher Bitcoin core, LND et TAPD tous dans un état actif, sans aucune condition d'erreur. Au-delà du simple état des services, la vérification doit inclure un test de la réactivité de l'API de TAPD et de sa connectivité réseau. Le CLI de TAPD fournit des outils pour tester les fonctionnalités de base et peut confirmer que le daemon est correctement connecté au Réseau bitcoin et au Lightning network.

![Terminal : journaux de démarrage de tapd, avec la génération du certificat TLS, ChainPlanter et FederationEnvoy](assets/en/007.webp)

![Terminal : sortie de lsof montrant bitcoind, lnd et tapd à l'écoute sur leurs ports respectifs](assets/en/008.webp)

D'autres approches peuvent mieux convenir à certains cas d'usage spécifiques. Les installations par binaires éliminent le besoin d'outils de développement et réduisent considérablement le temps d'installation. Lightning Terminal (LitD) propose une approche intégrée qui regroupe tous les services de Lightning Labs en un seul paquet, simplifiant le déploiement et la gestion tout en offrant une interface unifiée pour toutes les opérations du Lightning network.

Les problèmes d'installation les plus fréquents concernent la compatibilité de la version de Go, des chemins de fichiers incorrects ou des problèmes de permissions. Une documentation complète est disponible sur docs.lightning.engineering, avec des informations détaillées sur les options de configuration, l'utilisation de l'API et les procédures de dépannage. Pour une assistance en temps réel, la communauté Slack de Lightning Labs offre un accès direct à des développeurs et à des utilisateurs expérimentés qui peuvent fournir conseils et soutien.

## Prototyper avec Polar
<chapterId>d5c7f8e3-9a2b-4e6c-8f1d-3b9e5a7c4d32</chapterId>
:::video id=30cca1f1-d4c8-4d9b-88d0-d8e9e4f4986b:::

### Configurer TAPD avec l'environnement de développement Polar

La série de démonstrations TAP Root Assets Daemon (TAPD) offre aux développeurs un guide complet pour travailler avec les actifs Taproot, de l'installation initiale jusqu'aux opérations de création, de transfert et de destruction d'actifs. Ce chapitre se concentre sur l'utilisation de Polar comme environnement de développement pour expérimenter et tester TAPD. Polar est une solution puissante pour le développement sur Bitcoin et le Lightning network, qui permet de déployer en un clic des environnements réseau complets pour développer et tester des applications en local.

Polar est un environnement de développement complet qui fonctionne sous Mac, Windows et Linux. L'application repose sur Docker : celui-ci doit donc être installé et correctement configuré sur la machine de développement. Elle fonctionne en créant des simulations locales d'environnements Bitcoin et Lightning network, avec les mêmes composants logiciels que ceux utilisés sur le Testnet ou le Mainnet. Cette approche garantit que le travail de développement se transpose directement aux environnements de production, tout en offrant la sécurité et la commodité des tests en local.

![Page d'accueil de l'application Polar avec le bouton Create a Lightning Network](assets/en/009.webp)

La création d'un environnement de développement TAPD fonctionnel commence par la mise en place d'une topologie Lightning network de base. Une configuration typique nécessite au moins deux noeuds Lightning Network Daemon (LND), car TAPD exige LND comme implémentation Lightning sous-jacente. La topologie du réseau nécessite également au moins un noeud Bitcoin core en backend, qui sert de fondation à toutes les opérations sur la Blockchain. Ce backend fournit l'infrastructure indispensable pour intégrer les données des actifs Taproot dans la Blockchain Bitcoin, en préservant les propriétés de sécurité et d'immutabilité qui rendent les actifs Taproot viables.

### Configuration des noeuds et de l'accès à l'API

Une fois l'infrastructure Lightning network de base en place, les noeuds TAPD peuvent être intégrés à la topologie grâce à l'interface intuitive de glisser-déposer de Polar. Chaque noeud LND nécessite un noeud TAPD correspondant pour gérer les opérations sur les actifs Taproot. Cette association crée un environnement complet où les fonctionnalités du Lightning network coexistent avec celles des actifs Taproot, ce qui permet de tester de façon exhaustive les opérations liées aux actifs au sein des canaux Lightning. Le premier démarrage du réseau peut prendre plusieurs minutes, le temps que Docker télécharge les images de conteneurs nécessaires à tous les composants du réseau.

![Polar : le réseau Tapd Demo complet en fonctionnement, avec les noeuds alice-tap, bob-tap, alice, bob et backend1 connectés](assets/en/010.webp)

La configuration correcte de l'environnement commence par l'activation du minage automatique, qui évite de générer manuellement des blocs pendant le développement et les tests. Cette fonctionnalité est particulièrement utile lors de la création d'actifs, qui nécessite des confirmations sur la blockchain pour aboutir. Le financement des noeuds est une autre étape de configuration essentielle, car la création d'actifs requiert des transactions Bitcoin on-chain. Polar simplifie ce processus grâce à des mécanismes de financement intégrés, qui génèrent automatiquement les soldes Bitcoin nécessaires au développement.

Chaque noeud de l'environnement Polar fournit des informations de connexion complètes, y compris les détails d'accès aux API REST et gRPC. Ces informations comprennent les adresses réseau, la configuration des ports et les identifiants d'authentification dont les applications externes ont besoin pour interagir avec les noeuds. Le système génère automatiquement les certificats TLS et les fichiers Macaroon nécessaires à une communication sécurisée avec l'API. Ces informations de connexion sont essentielles pour les développeurs qui conçoivent des applications interagissant par programmation avec les noeuds TAPD, car elles permettent une communication sécurisée et authentifiée avec tous les composants du réseau.

### Opérations sur les actifs et flux de travail de développement

TAPD offre un accès complet à son API via des interfaces REST et gRPC, ce qui permet aux développeurs d'intégrer les fonctionnalités des actifs Taproot dans leurs applications avec les langages de programmation et les frameworks de leur choix. L'exploration commence généralement par des opérations simples de listage d'actifs, qui interrogent les noeuds sur les actifs qu'ils détiennent. Les noeuds nouvellement créés renvoient naturellement des listes d'actifs vides, ce qui offre un point de départ propre pour l'expérimentation.

![Polar : le noeud alice-tap sous Taproot Assets v0.3.0-alpha, sans aucun actif sur un noeud neuf](assets/en/011.webp)

La création d'actifs est l'une des opérations les plus fondamentales de TAPD : elle permet de créer de nouveaux actifs Taproot avec des quantités et des caractéristiques déterminées. Le processus se déroule en deux phases distinctes : la création du lot et la finalisation du lot. Lors de la création du lot, le système prépare toutes les structures de données et les engagements cryptographiques nécessaires à la création des actifs, mais n'inscrit pas encore ces informations dans la Blockchain. La phase de finalisation du lot achève le processus en intégrant les données d'actifs préparées dans des transactions de la Blockchain Bitcoin.

Une fois la création des actifs réussie et confirmée sur la Blockchain, les développeurs peuvent vérifier leurs opérations en interrogeant les listes d'actifs des noeuds et en examinant les informations détaillées sur les actifs. Cette vérification confirme que les actifs ont été correctement créés et qu'ils sont disponibles pour des opérations ultérieures, comme des transferts ou des destructions. Les informations détaillées sur chaque actif comprennent toutes les métadonnées pertinentes, les informations de propriété et l'historique des transactions associé. Ce processus de vérification illustre également l'intégration entre les opérations TAPD et la Blockchain Bitcoin sous-jacente, en montrant comment les données des actifs Taproot sont intégrées aux transactions Bitcoin tout en préservant les propriétés de sécurité de la couche de base.

![Polar : panneau TAP Asset Info affichant Alice Coin avec un solde de 100000 et le type NORMAL](assets/en/012.webp)

Un développement efficace avec TAPD et Polar suit un flux de travail structuré, qui commence par la mise en place du réseau et progresse vers des opérations de plus en plus complexes. Les ressources de dépannage et de support jouent un rôle crucial dans le processus de développement : le dépôt du projet Polar est la principale ressource pour résoudre les problèmes courants et les difficultés de configuration. La communauté de Lightning Labs, accessible par différents canaux dont Slack, offre un soutien supplémentaire et des occasions de collaboration aux développeurs qui travaillent avec TAPD et les technologies associées.

## Lancement avec Litd
<chapterId>b7f9a2c5-8e3d-4b7a-9c6f-5d2e8a3b1f43</chapterId>

:::video id=c488fe53-5110-4e43-8b9c-7773d9969078:::

### Installer TAPD via Lightning Terminal depuis les sources

Lightning Terminal (LitD) est une solution complète pour exécuter plusieurs services de Lightning Labs dans un environnement intégré. En installant TAPD via LitD, vous accédez non seulement au daemon Taproot Assets, mais aussi à LND, Loop, Pool et Faraday, qui fonctionnent tous ensemble de façon fluide. Cette approche intégrée évite la complexité de gérer des installations et des configurations séparées pour chaque service, ce qui en fait un choix idéal pour ceux qui veulent une configuration complète du Lightning network et de Taproot Assets.

Before beginning the installation process, several prerequisites must be satisfied to ensure a successful build from source. The system requires recent versions of Go, Node.js, and Yarn, as these are essential for compiling the various components that make up the LitD suite. The demonstration environment consists of an Ubuntu server running BitcoinD on the testnet, which provides a realistic testing environment that mirrors production setups while using testnet Bitcoin to avoid any risk to real funds.

Le processus d'installation commence par le clonage du dépôt Lightning Terminal depuis GitHub, à l'adresse `github.com/lightninglabs/lightning-terminal.git`. Après le clonage, il est important de se placer sur la dernière version stable plutôt que d'utiliser la branche de développement, afin de travailler avec un code testé et stable. La compilation utilise le système de build standard de Go via la commande `make install`, qui compile non seulement le daemon LitD lui-même, mais aussi tous les services intégrés, dont LND, TAPD, Loop, Pool et Faraday.

### Configuration et mise en place du portefeuille

Une configuration correcte est essentielle au fonctionnement de LitD. Elle commence par la création d'un répertoire de configuration dédié `.lit` dans le répertoire personnel de l'utilisateur. Dans ce répertoire, le fichier `lit.conf` contient tous les paramètres de configuration nécessaires aux services intégrés. Les principaux éléments de configuration comprennent le choix du réseau (Testnet ou Mainnet), la configuration du noeud Bitcoin en backend, les paramètres d'authentification et les paramètres propres à chaque service. Le paramètre du mode intégré est particulièrement important, car il indique à LitD de gérer tous les services en interne plutôt que de se connecter à des instances externes.

![Terminal : fichier de configuration lit.conf ouvert dans vim, avec lnd-mode integrated et les réglages du backend bitcoin](assets/en/013.webp)

The Bitcoin backend configuration represents one of the most critical aspects of the setup. When using BitcoinD as the backend, the configuration must specify the RPC connection details, including the host address, port, username, and password. Alternative backend configurations are possible, such as using Neutrino for a lighter-weight setup, which eliminates the need for a full Bitcoin node by using compact block filters but comes with trade-offs in terms of privacy and verification guarantees.

Les considérations de sécurité sont primordiales lors de la configuration de LitD, en particulier pour la gestion du portefeuille. La configuration prévoit le déverrouillage automatique du portefeuille, ce qui implique de créer un fichier de mot de passe sécurisé et d'activer la fonction de déverrouillage automatique. Le premier démarrage de LitD nécessite la création du portefeuille avec la commande `lncli create`, au cours de laquelle vous recevrez une [phrase de récupération](https://planb.academy/resources/glossary/seed) qui sert de sauvegarde ultime du portefeuille. Cette phrase permet de restaurer le portefeuille et tous les fonds associés, il est donc essentiel de la conserver en lieu sûr.

### Intégration des services et vérification

Une fois LitD en marche avec un portefeuille créé, il devient essentiel de vérifier son bon fonctionnement. La commande `litcli status` fournit un aperçu de tous les services en cours d'exécution et de leur état actuel, ce qui offre un contrôle rapide de la santé de l'ensemble du système. Le test individuel de chaque service consiste à utiliser les outils CLI respectifs pour effectuer des opérations de base : pour LND, vérifier les informations du noeud et l'état de synchronisation ; pour TAPD, interroger les actifs existants et vérifier la connectivité avec les serveurs d'univers.

![Terminal : sortie de litcli status où les cinq services sont à l'état SERVER_ACTIVE](assets/en/014.webp)

For production deployments, proper system integration through SystemD ensures reliable service management and automatic startup. Creating a SystemD service file for LitD involves defining the service dependencies, startup commands, and restart policies. The service should be configured to start after BitcoinD to ensure the Bitcoin backend is available when LitD initializes. Once the service file is created and enabled, SystemD manages the LitD process lifecycle, including automatic startup on system boot and restart on failure.

La dernière étape de vérification consiste à tester la connectivité de TAPD avec les serveurs d'univers, qui sont essentiels pour la découverte et la vérification des actifs. Tester la connectivité aux univers confirme que TAPD peut communiquer correctement avec des services externes et participer à l'écosystème plus large de Taproot Assets. Cela implique de lister les univers connectés et, éventuellement, d'en ajouter de nouveaux pour vérifier l'implémentation du réseau et du protocole. La réussite de ces tests indique que l'installation est terminée et prête à être utilisée pour le mint, le transfert et la gestion de Taproot Assets.

## Rejoindre une fédération d'univers
<chapterId>e3d8b6f4-7c9a-4e2b-8f5c-9a1d3e6b7c54</chapterId>
:::video id=42e7cc5c-18cf-47b0-9d42-879f14733cd5:::

### Dicovering Universe Concepts

Dans l'écosystème Taproot Assets, un univers est un mécanisme fondamental de stockage de données qui permet aux noeuds de partager et de synchroniser les informations sur les actifs à travers le réseau. Un univers fonctionne comme une bibliothèque qui stocke des livres contenant des données et des preuves d'actifs Taproot, se comporte à la manière d'un explorateur de bloc avec des enregistrements consultables, ou ressemble à un dépôt GitHub hébergeant des données distribuées.

Lorsque vous initialisez un noeud TAPD (Taproot Assets Daemon), celui-ci inclut automatiquement son propre magasin de données d'univers. Toute la puissance du système apparaît lorsque les noeuds se connectent pour partager des données avec d'autres univers du réseau. Ajouter l'univers d'un autre noeud TAPD et établir des relations de partage de données s'appelle « ajouter un univers à votre fédération » : il s'agit de l'ensemble des connexions d'univers de confiance de votre noeud, qui permet d'accéder à des données d'actifs provenant de multiples sources et de les synchroniser.

### Gérer les fédérations d'univers via la CLI

L'interface en ligne de commande fournit des outils complets de gestion de la fédération. La commande `tapcli universe federation list` indique avec combien d'univers votre noeud est connecté, en affichant généralement au moins un univers par défaut qui se connecte automatiquement au démarrage.

Pour ajouter des univers, il faut préciser l'emplacement de l'univers cible avec `tapcli universe federation add`, suivi de l'adresse réseau. Ce processus, contrôlé par l'utilisateur, permet d'établir des connexions stratégiques avec des univers répondant à des besoins spécifiques. Par exemple, se connecter à l'univers d'un partenaire commercial donne accès aux données et aux preuves d'actifs pertinentes pour mener à bien les transactions.

Une synchronisation périodique via `tapcli universe sync` garantit que votre univers local contient les données d'actifs les plus récentes des univers connectés, ce qui est particulièrement important dans les scénarios d'échanges actifs. La commande `tapcli universe roots` révèle tous les actifs que votre univers a découverts grâce aux connexions de la fédération, offrant une vue d'ensemble de l'écosystème des actifs Taproot accessibles. La gestion de la fédération reste flexible, avec la possibilité de supprimer des univers à l'aide de `tapcli universe federation delete`.

![Terminal : tapcli universe federation list avec deux serveurs, puis une commande universe sync](assets/en/015.webp)

### Gestion des univers via l'API

Travailler avec les univers via l'API nécessite une configuration adéquate de l'interface REST du noeud TAPD et de bonnes pratiques de sécurité. L'API REST permet un accès programmatique à toutes les fonctions de gestion des univers, pour des applications personnalisées et des flux de travail automatisés. La configuration consiste à définir le paramètre `restlisten` pour indiquer quelles interfaces réseau acceptent les connexions à l'API.

Les considérations de sécurité sont primordiales et exigent une mise en oeuvre soignée des mécanismes d'authentification à l'aide de fichiers Macaroon pour un contrôle granulaire des permissions. Le système de certificats TLS assure une communication chiffrée, protégeant les données sensibles contre l'interception sur le réseau.

Les scripts Python de gestion des univers importent généralement le module requests et configurent les paramètres de connexion, notamment l'adresse de l'hôte REST, les Macaroons d'authentification et les certificats TLS. L'ajout d'univers passe par des requêtes POST vers le point d'accès `universe/federation`, avec des données de localisation de l'univers cible correctement formatées.

L'API fournit des statistiques détaillées via des points d'accès comme `universe/stats`, qui renvoient des données complètes sur la connaissance des actifs et l'état de la fédération. Ces métriques aident à surveiller l'intégration de votre noeud au réseau, à identifier les problèmes de synchronisation, à constater la croissance de la diversité des actifs et à obtenir des indications sur les schémas d'activité qui influencent les décisions de trading.

![Terminal : sortie de universe-stats, avec 303 actifs au total, 26 groupes et 4737 preuves](assets/en/017.webp)

### Applications pratiques et bonnes pratiques

La gestion des univers répond à divers objectifs, de la simple découverte d'actifs aux arrangements d'échange complexes entre plusieurs parties. Les échanges d'actifs sont des cas d'usage courants, où les parties ont besoin d'accéder aux données d'actifs de chacune pour la vérification, la validation et la réussite des transferts. Ajouter les univers pertinents garantit l'accès aux informations de transaction nécessaires.

Parmi les bonnes pratiques figure le maintien d'une fédération choisie avec soin, adaptée à des besoins précis, plutôt qu'une connexion à tous les univers disponibles, ce qui pourrait surcharger votre noeud et créer une exposition en matière de sécurité. Des calendriers de synchronisation réguliers garantissent la fraîcheur des données sans surcharge excessive du réseau. Un examen périodique de la fédération permet de supprimer les connexions inactives ou non pertinentes.

La combinaison de l'accès par CLI et par API offre une flexibilité opérationnelle : des commandes CLI pour l'administration manuelle et les tests, et l'intégration de l'API pour les flux de travail automatisés et les applications. Comprendre ces deux approches permet de choisir la méthode la plus adaptée à chaque tâche de gestion des univers, tout en conservant des pratiques opérationnelles cohérentes sur toute votre infrastructure d'actifs Taproot.

# Premiers mints et transactions
<partId>c4d0776e-870b-11f0-86c9-8fee09142fba</partId>

## Créer des actifs depuis la CLI
<chapterId>f5b9c3e7-8d2a-4f7e-9b6c-3a8d5e2c1f76</chapterId>

:::video id=3bc078b4-183d-4970-b63e-66862a452566:::

### Comprendre l'opération d'émission

Maintenant que notre environnement est correctement configuré, nous pouvons aborder les opérations fondamentales du [Taproot](https://planb.academy/resources/glossary/taproot) Assets Protocol. La première d'entre elles est l'**émission** (minting), c'est-à-dire la création de nouveaux actifs sur la [blockchain](https://planb.academy/resources/glossary/blockchain) Bitcoin. Découvrons ensemble comment ce processus fonctionne en ligne de commande.

Émettre un actif Taproot consiste à intégrer des données d'actif dans une transaction Taproot Bitcoin. Lors de l'émission, nous définissons les propriétés fondamentales de notre nouvel actif : son nom, son offre totale et la possibilité, ou non, de créer des unités supplémentaires à l'avenir. Le résultat est un actif numérique unique dont l'existence est ancrée dans la sécurité de la [preuve de travail](https://planb.academy/resources/glossary/proof-of-work) de Bitcoin. Autrement dit, l'émission est le moment de genèse d'un actif, le point à partir duquel il commence à exister au sein du protocole.

Avant de pouvoir émettre, notre noeud TAPD doit être en fonctionnement et correctement connecté à un noeud LND disposant de fonds on-chain confirmés. La transaction d'émission consommera un [UTXO](https://planb.academy/resources/glossary/utxo) Bitcoin pour ancrer les données du nouvel actif dans la blockchain.

### Le système de lots

Un concept important à comprendre avant d'émettre est le **système de lots** (batch). Par défaut, `tapcli` ne diffuse pas immédiatement une transaction d'émission lorsque vous lancez une commande de mint. Il place plutôt votre demande dans un **lot**, une file d'attente de créations d'actifs en attente qui seront toutes finalisées ensemble dans une seule transaction on-chain.

Cette conception a un intérêt pratique. Comme chaque émission nécessite une transaction Bitcoin on-chain (et donc des frais de minage), le regroupement par lots permet de créer plusieurs actifs distincts en ne payant qu'une seule fois les frais de transaction.

Le processus d'émission se déroule donc en deux phases :

1. **Création du lot** : vous ajoutez une ou plusieurs définitions d'actifs au lot en attente.
2. **Finalisation du lot** : vous demandez à TAPD de construire et de diffuser la transaction Bitcoin qui ancre on-chain tous les actifs en file d'attente.

Si vous préférez ignorer le système de lots et émettre un actif immédiatement, vous pouvez ajouter l'option `--skip_batch`.

### Émettre votre premier actif

Pour créer un nouvel actif, nous utilisons la commande `tapcli assets mint` :

```bash
tapcli assets mint --type normal --name "MyToken" --supply 200 --skip_batch
```

Examinons chaque paramètre :

- `--type normal` : désigne un actif **fongible** (par opposition à un objet de collection).
- `--name "MyToken"` : le nom lisible de notre actif.
- `--supply 200` : le nombre d'unités à créer.
- `--skip_batch` : finalise et diffuse immédiatement.

![Terminal : tapcli assets list renvoie une liste vide, puis tapcli assets mint crée CLIdemobux avec l'état BATCH_STATE_PENDING](assets/en/018.webp)

Pour regrouper plusieurs actifs dans un lot, omettez `--skip_batch` et finalisez plus tard avec :

```bash
tapcli assets mint finalize
```

![Terminal : tapcli assets mint finalize avec l'état BATCH_STATE_BROADCAST et le batch_txid](assets/en/019.webp)

### Une offre extensible grâce aux actifs groupés

Par défaut, une fois un actif émis, son offre est figée pour toujours. Le protocole prévoit toutefois un mécanisme pour les actifs qui ont besoin d'une offre extensible (par exemple un stablecoin).

On utilise pour cela l'option `--new_grouped_asset` (anciennement `--enable_emission`). Lorsqu'elle est incluse lors de l'émission initiale, TAPD crée un **groupe d'actifs** doté d'une clé de groupe. Les émissions suivantes peuvent faire référence à cette clé de groupe pour ajouter de nouvelles unités :

```bash
tapcli assets mint --type normal --name "ExpandableToken" --supply 1000 --new_grouped_asset --skip_batch
```

Les actifs émis au sein d'un même groupe partagent un identifiant de groupe commun, ce qui les rend fongibles entre eux même s'ils ont été créés lors d'émissions distinctes.

![Terminal : commande de mint avec l'option group_key pour ajouter des unités à un groupe d'actifs existant](assets/en/020.webp)

### Vérification et genesis outpoint

Après la confirmation on-chain, vérifiez vos nouveaux actifs :

```bash
tapcli assets list
```

Chaque actif est identifié par un **asset ID** unique, dérivé du hash [SHA256](https://planb.academy/resources/glossary/sha256) du genesis outpoint, du tag de l'actif et de ses métadonnées. Le **genesis outpoint** est l'output de transaction Bitcoin qui a ancré la création de l'actif : c'est l'empreinte unique qui permet à n'importe quel noeud de remonter jusqu'au moment exact de sa naissance.

## Créer des actifs depuis l'API
<chapterId>a9d7e5f8-3c6b-4e9a-8f2d-6b1c3a9e5d87</chapterId>

:::video id=89819d63-3011-4ac6-a1f7-66babd2134b8:::

### Pourquoi émettre via l'API ?

Comme nous l'avons vu dans la section précédente, la CLI offre un moyen direct et intuitif d'émettre des actifs. Pour les environnements de production ou les applications qui doivent créer des actifs de manière programmatique, l'API REST offre cependant une approche plus souple. Découvrons ensemble comment réaliser la même opération d'émission via l'API de TAPD.

La documentation complète de l'API est disponible sur `lightning.engineering/api-docs/api/taproot-assets`. Elle couvre les implémentations gRPC et REST, avec des exemples en Python et en JavaScript.

### Prérequis et authentification

Avant d'effectuer des appels à l'API, deux éléments de sécurité doivent être en place :

1. **Le certificat TLS** : il garantit le chiffrement des communications entre votre application et le noeud TAPD.
2. **Le macaroon admin** : il assure l'authentification et l'autorisation de chaque requête à l'API.

```python
import requests

macaroon = open("/path/to/admin.macaroon", "rb").read().hex()
cert_path = "/path/to/tls.cert"
headers = {"Grpc-Metadata-macaroon": macaroon}
base_url = "https://your-node-ip:8089"
```

### Émission en deux phases via l'API

**Phase 1 : ajouter un actif au lot.**

```python
mint_payload = {
    "asset": {
        "asset_type": "NORMAL",
        "name": "APIToken",
        "amount": 500
    }
}

response = requests.post(
    f"{base_url}/v1/taproot-assets/assets/mint",
    headers=headers,
    json=mint_payload,
    verify=cert_path
)
```

**Phase 2 : finaliser le lot.**

```python
finalize_response = requests.post(
    f"{base_url}/v1/taproot-assets/assets/mint/finalize",
    headers=headers,
    json={},
    verify=cert_path
)
```

### Vérification

Après la confirmation on-chain, vérifiez le résultat avec une requête GET :

```python
assets = requests.get(
    f"{base_url}/v1/taproot-assets/assets",
    headers=headers,
    verify=cert_path
)
```

Autrement dit, si la CLI est idéale pour l'exploration manuelle et les opérations ponctuelles, c'est avec l'API que Taproot Assets devient une brique de systèmes plus vastes. Le modèle de sécurité reste identique : chaque requête exige une authentification TLS et macaroon correcte.

## Envoyer depuis la CLI
<chapterId>d2c8f6b3-7e5a-4b9d-8c3f-9a6e2d5b1c98</chapterId>

:::video id=88cdc6ce-22f6-4ddd-90a3-da345a85eef1:::

### Transférer des taproot assets via l'interface en ligne de commande

Ce guide montre comment transférer des taproot assets entre noeuds à l'aide de la CLI, en s'appuyant sur nos précédentes opérations de minting. Nous utiliserons une configuration à deux noeuds (Alice et Bob) pour illustrer le flux de travail complet du transfert au sein de l'écosystème du Taproot Assets Protocol Daemon (TAPD).

Contrairement aux systèmes centralisés traditionnels qui mettent à jour des bases de données, les transferts de taproot assets s'appuient sur l'infrastructure de la blockchain de Bitcoin tout en conservant des avantages en matière d'efficacité et de confidentialité. Cela garantit des transferts vérifiables et cryptographiquement sûrs, tout en préservant la nature décentralisée de Bitcoin.

### Configuration des noeuds et fédération d'univers

Notre démonstration utilise deux noeuds distincts : Alice (noeud principal sur Ubuntu) et Bob (ancienne configuration testnet). Les deux conservent toutes les fonctionnalités de TAPD et participent à une fédération d'univers : une condition essentielle à la réussite des transferts.

Le système d'univers permet aux noeuds de partager les métadonnées des actifs et de maintenir des informations synchronisées sur les actifs disponibles. Sans cette compréhension partagée, les noeuds récepteurs ne disposeraient pas des informations nécessaires pour demander et valider correctement les transferts entrants. Cette approche fédérée élimine la coordination manuelle des métadonnées d'actifs entre les parties. Au lieu qu'Alice communique séparément les détails de l'actif à Bob, le système d'univers garantit que le noeud de Bob reste automatiquement informé des actifs disponibles, ce qui simplifie considérablement le processus de transfert tout en maintenant les standards de sécurité.

### Flux de travail du transfert d'actifs

Avant de lancer les transferts, nous vérifions les avoirs actuels d'Alice : 200 jetons de démonstration CLI et une quantité réduite de jetons de démonstration API (10 ayant précédemment été transférés à une autre partie). Cet historique de transfert existant démontre un suivi précis des soldes à travers plusieurs transactions.

Le processus de vérification examine à la fois la quantité et les informations spécifiques du lot pour chaque type d'actif. Chaque actif porte des informations d'identification uniques, notamment un identifiant d'actif qui sert de référence principale pour toutes les opérations de transfert, fonctionnant comme un identifiant unique dans les bases de données traditionnelles, mais au sein du cadre cryptographique du protocole Taproot.

Le transfert commence par la génération par Bob d'une adresse spécialisée contenant toutes les informations dont Alice a besoin. Bob utilise la commande : `tapcli address new --asset_id [ASSET_ID] --amt [AMOUNT]`. L'identifiant de l'actif précise quel actif Bob souhaite recevoir, tandis que le montant indique la quantité désirée. Dans notre démonstration, Bob demande 10 jetons de démonstration API.

À l'exécution, le noeud de Bob produit une adresse TAPD encodée : une longue chaîne contenant les informations de destination, les preuves cryptographiques et les données de validation nécessaires à un transfert sécurisé. La transmission de cette adresse de Bob à Alice se fait en dehors du protocole TAPD, généralement au niveau de la couche applicative. Cette conception préserve la flexibilité de la communication tout en garantissant des opérations cryptographiques standardisées et sûres.

Avec l'adresse encodée de Bob, Alice exécute : `tapcli assets send --addr [ENCODED_ADDRESS]`. Cette commande indique au noeud d'Alice de construire et de diffuser la transaction on-chain qui transfère les actifs spécifiés à Bob. Malgré des opérations complexes en coulisses (construction de la transaction Bitcoin, génération des preuves cryptographiques et coordination du réseau), l'interface CLI présente une structure de commande simple.

Une fois l'exécution réussie, le noeud d'Alice fournit des informations complètes sur le transfert, y compris les preuves cryptographiques transmises au noeud de Bob. Ces preuves servent de preuves vérifiables, permettant à Bob de confirmer de manière indépendante la légitimité du transfert d'actifs. Le système génère un identifiant de transaction on-chain vérifiable via les explorateurs de blocs Bitcoin standards.

Cette génération de preuves représente une fonctionnalité de sécurité essentielle. Plutôt que d'exiger une confiance entre les parties, le système génère des preuves mathématiques vérifiables indépendamment par n'importe quel participant, préservant la nature trustless de Bitcoin tout en permettant des transferts d'actifs sophistiqués.

### Vérification du transfert et considérations techniques

La commande `tapcli assets transfers` fournit des données complètes sur tous les transferts du noeud, notamment le statut, les données de preuve et les détails des transactions : une aide précieuse pour le dépannage ou la surveillance de l'activité du noeud.

La vérification du transfert demande de la patience, car le système attend la Confirmation on-chain avant de mettre à jour les soldes. Cela garantit un enregistrement correct sur la Blockchain Bitcoin, avec une sécurité suffisante grâce au Consensus de preuve de travail. Le processus nécessite généralement un ou plusieurs blocs après l'inclusion de la transaction. Pendant cette période, les transferts restent en attente, et la confirmation finale intervient une fois les blocs requis ajoutés.

Après une Confirmation réussie, les deux noeuds mettent automatiquement à jour leurs soldes. Les jetons de démonstration API d'Alice passent de 100 à 90, tandis que Bob reçoit 10 nouveaux jetons. Cette réconciliation automatique s'effectue sans intervention manuelle et démontre la capacité du système à maintenir un état exact à travers des noeuds distribués.

![Terminal : tapcli assets list avec un solde de 100 CLIdemobux et de 90 APIdemobux après les transferts](assets/en/021.webp)

La réussite des transferts dépend fortement de la configuration et de la synchronisation correctes de la fédération d'univers. Les noeuds doivent maintenir à jour les informations sur les actifs pour assurer le bon déroulement des opérations. Le système d'univers fonctionne en continu en arrière-plan : il met à jour les informations sur les actifs et maintient la synchronisation avec les noeuds fédérés. Ce processus permanent demande une intervention minimale de l'utilisateur, mais constitue un élément essentiel de l'architecture globale.

Les utilisateurs doivent s'attendre à de brefs délais entre l'exécution d'un transfert et la mise à jour des soldes, le système attendant les confirmations de la Blockchain. Cette fonctionnalité de sécurité fondamentale prévient divers vecteurs d'attaque tout en préservant la compatibilité avec le modèle de sécurité de Bitcoin. Veillez à ce que vos noeuds maintiennent une connectivité adéquate avec les fédérations d'univers concernées pour un fonctionnement fluide.

Le système de transfert illustre l'ingénierie sophistiquée qui sous-tend le Taproot assets protocol, en combinant la sécurité de Bitcoin et une gestion efficace des actifs. En masquant des opérations cryptographiques complexes derrière de simples commandes CLI, le système rend des fonctionnalités avancées accessibles tout en préservant les principes fondamentaux de sécurité et de décentralisation.

## Envoyer depuis l'API
<chapterId>b6f3d9a8-5c2e-4d7b-9f8a-1e3c6b8a7d19</chapterId>

:::video id=db1c8655-eb0b-49a1-83e8-dc0b16a35582:::

### Introduction aux transferts d'actifs via l'API

The Taproot Assets Daemon (TAPD) provides multiple interfaces for interacting with taproot assets, including command-line tools and programmatic APIs. While the CLI offers direct control for manual operations, the REST API enables developers to integrate asset management capabilities into applications and automated systems. This chapter demonstrates how to transfer taproot assets between nodes using TAPD's REST API through Python scripts, building upon the foundational concepts of minting and CLI-based transfers covered in previous sections.

L'approche par API REST présente plusieurs avantages pour les environnements de production et le développement d'applications. Elle permet une intégration fluide avec les services web existants, rend possibles des flux de gestion d'actifs automatisés et fournit une interface standardisée utilisable par de nombreux langages de programmation et plateformes. Comprendre à la fois l'implémentation technique et les mécanismes sous-jacents du transfert d'actifs est essentiel pour les développeurs qui créent des applications sur le Taproot assets protocol.

### Prérequis et configuration

La documentation complète de l'API de TAPD est disponible à l'adresse lightning.engineering/api-docs/api/taproot-assets et sert de référence ultime pour tous les points d'accès et fonctionnalités disponibles. Cette documentation fournit des informations détaillées pour les implémentations gRPC et REST, avec des exemples pratiques en JavaScript et en Python pour chaque appel d'API. La structure de la documentation reflète les fonctionnalités disponibles via la CLI, ce qui facilite le passage des développeurs d'une méthode d'interaction à l'autre.

Avant de lancer des transferts d'actifs via l'API, plusieurs prérequis doivent être remplis pour garantir une communication réussie entre les noeuds. Les noeuds qui effectuent le transfert doivent disposer d'une connectivité réseau adéquate, avec des configurations de pare-feu appropriées pour autoriser la communication de l'API REST sur les ports désignés. Chaque instance de TAPD doit être configurée pour accepter les connexions entrantes sur son port d'API REST, ce qui nécessite des modifications spécifiques du fichier de configuration.

L'authentification et l'autorisation reposent sur des fichiers Macaroon et des certificats TLS, qui doivent être correctement distribués aux applications clientes. Le Macaroon admin donne un accès complet aux fonctionnalités du noeud et doit être stocké et transmis de manière sécurisée. Les certificats TLS garantissent le chiffrement des communications entre les clients et les noeuds TAPD, préservant la sécurité des opérations sensibles sur les actifs.

Un prérequis essentiel pour les transferts d'actifs est de s'assurer que le noeud récepteur dispose d'informations complètes sur les actifs transférés. Lorsqu'Alice crée des actifs sur son noeud TAPD, son noeud possède automatiquement toutes les informations nécessaires sur l'actif, y compris les données de la transaction de genèse et les informations de preuve. En revanche, le noeud de Bob doit obtenir ces informations par la synchronisation de l'univers avant de pouvoir participer aux transferts d'actifs.

La fédération d'univers permet aux noeuds de partager automatiquement les informations sur les actifs, garantissant que les noeuds participants maintiennent des vues synchronisées des actifs disponibles. Dans la configuration de démonstration, les univers d'Alice et de Bob sont configurés dans la fédération l'un de l'autre, ce qui permet un partage automatique des informations. D'autres configurations pourraient consister à connecter les deux noeuds à un serveur d'univers public commun, mais l'exigence fondamentale demeure : les noeuds récepteurs doivent disposer d'informations complètes sur les actifs avant que les transferts puissent avoir lieu.

### Opérations de l'API et flux de transfert

Les scripts Python présentent une approche simple pour se connecter à des noeuds TAPD distants à l'aide d'appels à l'API REST. La configuration de la connexion nécessite de spécifier l'adresse IP du noeud cible et le port de son API REST, ainsi que les identifiants d'authentification appropriés. La configuration de démonstration consiste à exécuter les scripts Python en local tout en se connectant à des serveurs Ubuntu distants hébergeant les noeuds TAPD, ce qui illustre un modèle de déploiement courant pour les systèmes de gestion d'actifs distribués.

La fonctionnalité de liste des actifs constitue une base pour comprendre les schémas d'interaction avec l'API et sert d'outil de diagnostic pour vérifier l'état du noeud. Le point d'accès des actifs (`/taproot-assets/assets`) accepte les requêtes GET et renvoie des informations complètes sur tous les actifs détenus par le noeud interrogé. Ce point d'accès ne requiert aucun paramètre supplémentaire en dehors de l'authentification, ce qui le rend idéal pour une première exploration de l'API et la vérification de l'état du système.

La génération d'une adresse représente une étape cruciale du processus de transfert d'actifs : le noeud récepteur crée une adresse spécialisée contenant toutes les informations dont l'expéditeur a besoin pour construire une transaction de transfert valide. Le point d'accès des adresses (`/addresses`) accepte les requêtes POST avec des paramètres obligatoires, notamment l'identifiant de l'actif et le montant souhaité à recevoir. L'adresse générée contient des informations encodées qui permettent au noeud expéditeur de construire les transactions On-chain appropriées pour les transferts d'actifs.

L'exécution du transfert d'actifs implique que le noeud expéditeur construise et diffuse une transaction Bitcoin On-chain qui déplace les actifs Taproot spécifiés vers l'Adresse de réception. Ce processus est lancé via le point d'accès d'envoi (`/send`), qui accepte l'adresse générée précédemment comme paramètre principal. Le noeud expéditeur valide l'adresse, construit la transaction appropriée et gère automatiquement la diffusion On-chain.


## Brûler depuis la CLI
<chapterId>e8a9b5c2-4f7d-4e3a-8b6c-7d2f9e1a3b21</chapterId>
:::video id=a9a437a4-1664-4786-a4a8-6e78082abe59:::

### Brûler des actifs via la CLI

La destruction d'actifs représente l'opération finale du cycle de vie complet de la gestion du Taproot Assets Protocol Daemon (TAPD). Ce processus permet aux utilisateurs de détruire définitivement des actifs numériques, en les retirant de la circulation au moyen d'une transaction On-chain irréversible. La fonctionnalité de destruction répond à diverses finalités, notamment réduire l'offre d'actifs, supprimer des jetons indésirables ou satisfaire des exigences spécifiques du protocole qui nécessitent la destruction d'actifs.

L'approche par CLI pour brûler des actifs offre une interface en ligne de commande simple pour cette opération, ce qui en fait l'une des méthodes les plus directes de la boîte à outils TAPD. Contrairement à d'autres opérations sur les actifs qui peuvent nécessiter plusieurs étapes ou des configurations complexes, la destruction d'actifs peut s'effectuer en une seule commande, tout en comprenant d'importants mécanismes de sécurité pour éviter la destruction accidentelle d'actifs de valeur.

### Prérequis et inventaire des actifs

Avant de lancer toute opération de destruction, les utilisateurs doivent disposer d'un noeud TAPD correctement configuré, avec des actifs existants pouvant être détruits. L'environnement de démonstration utilise un noeud de démonstration TAPD qui a déjà parcouru l'ensemble du cycle de vie des actifs, y compris l'installation, la création et les opérations de transfert. Ce noeud contient plusieurs lots de différents types d'actifs, ce qui offre un environnement de test réaliste pour les opérations de destruction.

The first step in any burning operation involves examining the current asset inventory to identify which assets are available for destruction. The asset listing command provides a comprehensive overview of all assets currently held on the node, displaying crucial information including asset IDs, quantities, and asset types. This inventory check ensures that users have accurate information about their holdings before proceeding with any destructive operations.

La sélection de l'actif exige de bien réfléchir à la fois au type d'actif et à la quantité à détruire. Ce processus consiste à identifier l'ID précis de l'actif ciblé et à déterminer le montant approprié à brûler. Dans les scénarios typiques, les utilisateurs peuvent choisir de brûler une partie de leurs avoirs plutôt que la totalité du solde, ce qui permet une destruction partielle tout en conservant une certaine quantité pour un usage futur. L'ID de l'actif est l'identifiant essentiel qui garantit que l'opération de burn cible le bon actif : cette chaîne alphanumérique identifie de manière unique chaque lot d'actifs et doit être copiée avec exactitude pour éviter les erreurs.

### Exécuter la commande de burn

La commande de burn d'actifs suit un schéma de syntaxe simple qui ne nécessite que deux paramètres essentiels : l'ID de l'actif et la quantité à brûler. La syntaxe complète de la commande suit le modèle : `tapcli assets burn [asset-id] [amount]`. Cette structure garantit que les utilisateurs fournissent à la fois l'identifiant précis de l'actif et la quantité exacte qu'ils souhaitent détruire. La simplicité de la commande reflète la nature directe de l'opération de burn, même si la transaction blockchain sous-jacente fait intervenir des processus cryptographiques complexes pour garantir la destruction permanente de l'actif.

Le système TAPD intègre une fonction de sécurité essentielle qui empêche la destruction accidentelle d'actifs grâce à une invite de confirmation interactive. Lorsqu'un utilisateur exécute une commande de burn, le système affiche une boîte de dialogue de confirmation qui avertit explicitement du caractère permanent de l'opération et exige le consentement explicite de l'utilisateur avant de poursuivre. Ce mécanisme de sécurité constitue le dernier point de contrôle pour éviter des erreurs coûteuses pouvant entraîner une perte d'actifs involontaire.

Pour les utilisateurs qui travaillent dans des environnements automatisés ou exécutent des opérations scriptées, l'invite de confirmation peut poser des difficultés opérationnelles. La CLI de TAPD propose une option (flag) qui permet de contourner la confirmation interactive, ce qui facilite une intégration fluide dans des flux de travail automatisés. Cependant, cette possibilité s'accompagne d'une responsabilité importante, car elle supprime le principal mécanisme de sécurité conçu pour empêcher la destruction accidentelle d'actifs. Le flag de contournement ne doit être utilisé que dans des environnements soigneusement contrôlés, où l'opération de burn fait partie d'un processus automatisé bien testé.

### Traitement de la transaction et vérification

Les opérations de burn d'actifs donnent lieu à des transactions bitcoin on-chain qui enregistrent de façon permanente la destruction des actifs spécifiés. Ces transactions suivent les protocoles standard du réseau bitcoin tout en intégrant les mécanismes propres au Taproot assets protocol qui gèrent la logique de destruction des actifs. La nature on-chain de ces transactions garantit que l'opération de burn est enregistrée de façon permanente et ne peut être ni inversée ni annulée.

Après l'exécution d'une commande de burn, le système exige une confirmation on-chain avant de mettre à jour les informations de solde local. Ce processus de confirmation suit les protocoles standard du réseau bitcoin et nécessite généralement une ou plusieurs confirmations de bloc avant que la transaction ne soit considérée comme définitive. Pendant cette période de confirmation, le solde local d'actifs peut ne pas refléter immédiatement les actifs brûlés, le système attendant la validation par le réseau. Les utilisateurs doivent s'attendre à un bref délai entre l'exécution de la commande et la mise à jour des soldes, la durée exacte dépendant des conditions actuelles du réseau et des exigences de confirmation.

Après avoir reçu la confirmation on-chain, les utilisateurs peuvent vérifier la réussite de leur opération de burn en consultant leur solde d'actifs mis à jour. Le processus de vérification consiste à relancer la commande de listing des actifs pour afficher les avoirs actuels et à confirmer que la quantité brûlée a bien été déduite du solde total. Dans l'exemple de démonstration, brûler dix unités sur un solde de quatre-vingt-dix donne un nouveau solde de quatre-vingts unités, ce qui montre clairement que l'opération a abouti.

Once confirmed on the blockchain, burned assets cannot be recovered or restored through any means. The burning process represents a permanent destruction of digital value, making the verification step crucial for ensuring that the operation achieved its intended purpose. The finality of burning operations underscores the importance of careful planning and verification before executing these commands. Users should always double-check their asset IDs, quantities, and intentions before confirming burn operations, as the permanent nature of these transactions makes them powerful tools for supply management but requires responsible use to avoid unintended consequences.

## Burn depuis l'API
<chapterId>c7d5e8f9-3b6a-4e2c-9f7d-8a1b5c3e6d32</chapterId>

:::video id=03e4464a-7ce8-4fb1-889c-83f8a52ac315:::

### Burn d'actifs via l'API REST

Ce chapitre montre comment brûler des taproot assets à l'aide de l'API TAPD (Taproot Assets Daemon), ce qui complète les opérations fondamentales du cycle de vie d'un actif : installation, minting, transfert et burn. Le burn d'actifs détruit définitivement des actifs numériques, il est donc essentiel de comprendre à la fois la mise en oeuvre technique et les considérations de sécurité liées à ce processus irréversible.

Contrairement aux transferts ou aux opérations de minting, brûler des actifs les retire définitivement de la circulation, ce qui exige une réflexion approfondie et des mesures de sécurité appropriées. L'opération de burn représente l'étape finale de notre exploration complète de la gestion des taproot assets, où la précision et la prudence sont primordiales en raison du caractère irréversible de la destruction d'actifs.

La documentation complète de l'API des taproot assets est disponible à l'adresse lightning.engineering/api-docs/api/taproot-assets et fournit des informations détaillées sur tous les appels d'API disponibles. Elle présente à la fois les options gRPC et REST, avec de nombreux exemples en JavaScript et en Python. Pour la mise en oeuvre pratique, l'API REST utilisée avec des scripts Python offre une approche accessible du burn d'actifs, la plupart des exemples pouvant être adaptés directement à partir de la documentation fournie.

### Connexion au noeud et préparation avant le burn

Établir une connexion correcte à votre noeud Taproot assets nécessite plusieurs éléments clés pour assurer une communication sécurisée. La configuration de la connexion consiste à identifier l'adresse Internet du noeud cible et la configuration de son port, en veillant à ce que le port désigné soit ouvert et prêt pour la communication avec l'API. Dans cette démonstration, nous nous connectons à un noeud désigné comme le « noeud Bob », qui nécessite une configuration réseau spécifique et des identifiants d'authentification.

La configuration de la machine locale nécessite des copies du macaroon admin et du certificat TLS afin de permettre une communication authentifiée avec le noeud distant. Ces identifiants de sécurité garantissent que seuls les utilisateurs autorisés peuvent effectuer des opérations sensibles comme le burn d'actifs : le macaroon fournit les jetons d'authentification tandis que le certificat TLS permet une communication chiffrée entre le script local et le noeud distant.

Before executing any burn operations, it's essential to verify the current asset inventory using the list assets endpoint. The list operation requires a simple GET request to the assets endpoint without additional parameters. This preliminary step ensures accurate information about available assets before proceeding with irreversible burn operations. The list assets response provides comprehensive information about each asset, including asset IDs, quantities, and detailed metadata. In our demonstration, the initial inventory shows 10 API demo books, providing a clear baseline for measuring the burn operation's effects.

### Mettre en oeuvre l'opération de burn

Le processus de burn d'actifs utilise l'endpoint taproot-assets/burn via une requête POST nécessitant des paramètres spécifiques. L'opération de burn exige l'ID de l'actif ciblé (obtenu lors de l'opération de listing précédente) ainsi que la quantité à détruire. Ces paramètres garantissent un contrôle précis des actifs qui sont brûlés et en quelles quantités.

Une fonctionnalité de sécurité essentielle exige une confirmation explicite de votre intention de détruire les assets spécifiés. Ce paramètre de confirmation agit comme une protection contre la destruction accidentelle d'assets, en obligeant les développeurs à reconnaître consciemment la nature irréversible de l'opération. La requête de burn doit inclure ce drapeau de confirmation pour être exécutée, ce qui empêche l'exécution involontaire d'opérations destructrices. Sans cette confirmation, l'API rejettera la requête de burn, offrant ainsi une couche de protection supplémentaire.

L'opération de burn renvoie des informations détaillées sur la transaction réalisée, notamment la confirmation de la quantité brûlée, les détails de la transaction et des métadonnées utiles pour la tenue de registres et les besoins d'audit. Cette réponse complète garantit une visibilité totale sur l'exécution et les résultats de l'opération de burn, tout en restant cohérente avec les autres opérations de l'API TAPD dans la manière de présenter et d'organiser les informations.

### Confirmation on-chain et vérification

Les opérations de burn d'assets nécessitent une Confirmation on-chain avant que le nouveau solde ne soit reflété dans les requêtes suivantes. Cette exigence de Confirmation sur la blockchain signifie qu'une nouvelle requête immédiate peut encore afficher les quantités d'avant le burn, jusqu'à ce que la transaction soit confirmée sur la blockchain. Comprendre ce délai est essentiel pour les applications qui doivent coordonner plusieurs opérations ou fournir des mises à jour de solde en temps réel.

Le processus de confirmation suit les délais habituels de la blockchain, la durée exacte dépendant des conditions du réseau et du nombre de confirmations requis. Pendant cette période d'attente, la transaction de burn reste en attente : elle est diffusée sur le réseau mais pas encore intégrée dans un bloc confirmé. Ce délai temporaire est normal pour les opérations sur la blockchain et doit être pris en compte dans la logique de l'application.

Après avoir reçu la confirmation on-chain, une nouvelle exécution de l'opération de listage des assets confirme que le burn s'est bien déroulé. Dans notre démonstration, l'inventaire après le burn affiche 5 livres de démonstration de l'API restants, ce qui confirme que exactement 5 assets ont bien été brûlés, comme demandé. Cette étape de vérification apporte la preuve définitive d'une exécution correcte et de la réduction permanente de la quantité d'assets.

Le processus de vérification répond à plusieurs objectifs : fournir une piste d'audit claire, permettre la détection de résultats inattendus et donner confiance dans le fonctionnement de l'API. La vérification régulière des résultats des opérations constitue une bonne pratique pour tenir des registres de gestion d'assets exacts.



# Approfondir Taproot Assets
<partId>863d9c88-870c-11f0-a2de-430d32152c27</partId>

## Mettre à jour Tapd
<chapterId>a5b8f9c3-6d7e-4a2b-8c9f-2e3d7b1a5f54</chapterId>
:::video id=df88fe13-4a2f-4251-82db-89ce07131947:::

### Introduction aux mises à jour de TAPD

Maintenir à jour un noeud TAPD (Taproot Assets Daemon) est essentiel pour accéder aux dernières fonctionnalités, aux améliorations de sécurité et aux corrections de bugs. Le processus de mise à jour varie selon la manière dont vous avez initialement installé votre noeud TAPD, et comprendre ces différentes approches vous permet de maintenir efficacement votre noeud tout en préservant vos données et configurations précieuses.

Ce chapitre présente les trois principales méthodes de mise à jour correspondant aux trois approches d'installation démontrées tout au long de cette série : Polar pour des environnements de développement simplifiés, les binaires précompilés pour les déploiements standards, et la compilation depuis le code source pour une personnalisation maximale. Chaque méthode nécessite des étapes et des précautions spécifiques pour garantir une mise à jour sans accroc.

### Mettre à jour les installations Polar

Lorsque vous avez utilisé Polar pour configurer votre environnement TAPD, la mise à jour concerne à la fois l'application Polar elle-même et les versions des noeuds qu'elle gère. Polar offre une interface conviviale pour gérer des environnements de développement Lightning network, mais cette commodité s'accompagne de procédures de mise à jour spécifiques, différentes de celles des installations manuelles.

Le processus de mise à jour exige généralement de prêter attention à deux composants : l'application Polar et le logiciel de noeud sous-jacent. Les utilisateurs doivent se préparer à la possibilité que la mise à jour de Polar nécessite de recréer les réseaux existants, car les nouvelles versions introduisent parfois des changements incompatibles avec les configurations de réseau précédentes.

Pour mettre à jour une installation TAPD basée sur Polar, commencez par ouvrir l'application Polar et vérifier la disponibilité de nouvelles versions de noeuds via le mécanisme de mise à jour intégré. Toutefois, si des mises à jour importantes sont disponibles, vous devrez peut-être télécharger une toute nouvelle version de Polar depuis lightningpolar.com, où les dernières versions sont disponibles pour Linux, Mac et Windows. Lors du téléchargement d'une nouvelle version, sachez que vous devrez peut-être recréer les réseaux précédemment établis. Prévoyez-le en documentant la configuration actuelle de votre réseau avant de procéder à des mises à jour majeures.

### Mettre à jour les installations par binaires

Avant de mettre à jour une installation par binaires, il est essentiel de comprendre la configuration actuelle de votre système et d'identifier l'emplacement de vos binaires. La plupart des installations standards par binaires placent les fichiers exécutables dans `/usr/local/bin`, tandis que les répertoires de données se trouvent généralement dans votre répertoire personnel, sous des noms tels que `.bitcoin`, `.lnd` et `.tapd`.

Le processus de mise à jour exige une attention particulière aux services système et à la préservation des données. Si vous avez configuré votre noeud TAPD pour qu'il s'exécute comme un service systemd, vous devrez arrêter correctement ces services avant de remplacer les binaires. Cela garantit qu'aucun processus n'accède aux fichiers que vous êtes sur le point de remplacer et évite toute corruption ou tout conflit potentiel.

Pour mettre à jour une installation par binaires, commencez par arrêter tous les services concernés avec systemd ou le système de gestion de services de votre choix. Une fois les services correctement arrêtés, rendez-vous dans votre répertoire de binaires (généralement `/usr/local/bin`) et supprimez les anciens fichiers binaires. Cette étape est essentielle, car un simple écrasement des fichiers peut parfois entraîner des problèmes de permissions ou des mises à jour incomplètes.

Après avoir supprimé les anciens binaires, installez les nouvelles versions en suivant le même processus que pour l'installation initiale : télécharger la dernière version, vérifier les sommes de contrôle et les signatures, puis copier les binaires dans le répertoire approprié avec les permissions correctes. Une fois les nouveaux binaires en place, redémarrez vos services et effectuez des vérifications pour vous assurer que tout fonctionne correctement.

Un aspect essentiel de la mise à jour des installations par binaires est la préservation de vos répertoires de données. Ces répertoires contiennent les données de la blockchain, les informations sur les canaux, les fichiers de portefeuille et d'autres données opérationnelles cruciales. En aucun cas vous ne devez modifier ou supprimer ces répertoires pendant une mise à jour, sauf si vous avez expressément l'intention de repartir de zéro. La séparation entre les binaires exécutables et les répertoires de données est fondamentale pour une bonne gestion du noeud : tandis que vous remplacez les fichiers du programme lors des mises à jour, les répertoires de données restent intacts, ce qui garantit la continuité de l'historique opérationnel de votre noeud.

### Mettre à jour les installations depuis le code source

La mise à jour des installations TAPD compilées depuis le code source exige de prêter attention à votre environnement de développement, en particulier à la version de votre langage de programmation Go. Avant de commencer toute mise à jour depuis le code source, vérifiez que votre installation de Go répond aux exigences de la dernière version de TAPD. Des problèmes de compatibilité de versions peuvent provoquer des échecs de compilation ou des problèmes à l'exécution difficiles à diagnostiquer après coup.

Avant de procéder à la mise à jour, arrêtez correctement votre service TAPD afin d'éviter toute corruption des données. L'approche recommandée consiste à utiliser à la fois la commande stop de la CLI de TAPD et le gestionnaire de services de votre système. Commencez par exécuter `tapcli stop` pour arrêter proprement le daemon, ce qui lui permet de terminer les opérations en attente et de fermer correctement les connexions à la base de données. Arrêtez ensuite le service systemd pour vous assurer que le processus est complètement terminé. Vérifiez que le service est bien arrêté avant de continuer.

Rendez-vous dans le répertoire des sources de TAPD et utilisez Git pour récupérer les dernières modifications du dépôt. La commande `git pull` récupère les commits récents et met à jour votre dépôt local. Après avoir récupéré les modifications, choisissez de passer à la dernière version stable ou sélectionnez une version précise, y compris des versions candidates (release candidates) à des fins de test. Pour les noeuds de production, les versions stables sont recommandées, tandis que les noeuds de développement ou de test peuvent utiliser sans risque des versions candidates. Utilisez `git checkout` suivi du tag de la version souhaitée pour changer de version.

Une fois la version appropriée sélectionnée, compilez et installez avec `make install`. Ce processus compile le code source Go et installe les binaires obtenus dans le répertoire des binaires de votre système. Pendant la compilation, soyez attentif aux messages d'erreur ou aux avertissements signalant des problèmes de compatibilité ou des dépendances manquantes. Une compilation réussie doit se terminer sans erreur et produire des fichiers binaires mis à jour, portant des horodatages récents.

Après la compilation, effectuez une vérification approfondie pour vous assurer que tout a fonctionné. Vérifiez la version avec `tapcli version` pour confirmer que vous exécutez bien la version attendue. Redémarrez votre service TAPD avec systemd, puis vérifiez qu'il démarre correctement et atteint un état actif en cours d'exécution. Utilisez des outils de supervision du système pour confirmer que TAPD écoute sur les ports attendus et répond aux commandes. Enfin, effectuez des tests de fonctionnement de base pour vous assurer que la version mise à jour fonctionne correctement avec les données existantes.

### Bonnes pratiques et points à considérer

Lors de la mise à jour de TAPD, réfléchissez soigneusement à la version à installer en fonction du rôle de votre noeud. Les noeuds de production doivent utiliser des versions stables, rigoureusement testées pour leur fiabilité. Les noeuds de développement et de test peuvent tirer parti de versions candidates ou de branches de développement pour aider à identifier les problèmes et tester les nouvelles fonctionnalités. Consultez les notes de version pour comprendre les changements inclus dans chaque mise à jour, car certaines peuvent introduire des changements non rétrocompatibles ou nécessiter des procédures de migration spécifiques.

Avant d'effectuer toute mise à jour, assurez-vous de disposer de sauvegardes récentes des données critiques, notamment les fichiers de portefeuille, les bases de données de canaux et les fichiers de configuration. Bien que les mises à jour préservent généralement les données existantes, les sauvegardes constituent une assurance contre les problèmes inattendus. Documentez votre configuration actuelle et vos paramètres personnalisés avant la mise à jour, car certaines mises à jour peuvent réinitialiser les fichiers de configuration ou nécessiter de reconfigurer des fonctionnalités spécifiques.

Le processus de mise à jour des noeuds TAPD varie sensiblement selon la méthode d'installation, mais le respect des procédures appropriées garantit une transition fluide vers les nouvelles versions tout en préservant les données et les configurations précieuses du noeud. Des mises à jour régulières maintiennent votre noeud sécurisé, performant et compatible avec l'écosystème en constante évolution du Lightning network.

## Construire un noeud de zéro
<chapterId>992d8650-87f2-11f0-aace-9be7f0fb0b83</chapterId>

:::video id=9b884ff3-fca1-4488-bdd9-bb1d27ed5af4:::

### Introduction à Lightning Terminal Daemon (LITD)

Lightning Terminal Daemon, communément appelé LITD, représente une solution complète pour faire fonctionner une infrastructure Lightning network. Cet outil puissant regroupe plusieurs composants essentiels, notamment LND (Lightning Network Daemon), Loop, Pool, Faraday et Taproot Assets, en un seul package cohérent. Lors de la configuration d'un noeud LITD, les utilisateurs accèdent à LND ainsi qu'à une vaste suite d'outils utiles qui améliorent l'expérience du Lightning network.

L'approche présentée dans ce chapitre s'inspire de méthodologies établies, en particulier du dépôt Run LND d'Alex Bosworth, qui fournit des instructions détaillées pour des configurations spécifiques, comme l'exécution de noeuds archivés complets avec un stockage externe pour les données de la blockchain. Ce chapitre se concentre spécifiquement sur le processus de configuration simplifié des noeuds LITD à l'aide de scripts automatisés et de fichiers de configuration.

Le dépôt Run LITD est une collection de notes et de scripts d'aide conçus pour faciliter une installation rapide et détaillée d'un noeud LITD. Le dépôt comprend des fichiers de configuration et des fichiers de service systemd qui permettent un déploiement de noeud de niveau professionnel. Pour les utilisateurs qui souhaitent un contrôle précis, des listes de vérification complètes détaillent chaque étape nécessaire à l'installation manuelle, tandis que des scripts bash automatisés permettent un déploiement rapide du noeud avec une intervention manuelle minimale.

Avant de poursuivre tout processus d'installation automatisé, les utilisateurs doivent comprendre le cas d'usage prévu et les limites. Le dépôt et les scripts associés sont spécifiquement conçus pour les développeurs qui ont besoin de mettre rapidement en place des environnements de test. Bien que les processus sous-jacents aient été testés en environnement de production, les scripts automatisés eux-mêmes ne doivent pas être utilisés aveuglément pour des déploiements en production sans examen et tests approfondis. Les déploiements en production exigent une réflexion attentive sur les implications en matière de sécurité, des procédures de sauvegarde appropriées et une compréhension approfondie de tous les paramètres de configuration.

### Processus d'installation en trois étapes

Le processus d'installation d'un noeud LITD se compose de trois étapes distinctes, chacune gérée par des scripts séparés qui s'appuient sur la configuration de l'étape précédente. Cette approche modulaire permet de dépanner chaque composant individuellement et offre de la flexibilité selon les scénarios de déploiement.

La première étape porte sur la sécurité de base du serveur et la configuration des utilisateurs. Ce script crée un nouveau compte utilisateur disposant des privilèges sudo, désactive la connexion root et l'authentification par mot de passe, et configure l'authentification SSH par clé. Ces mesures de sécurité constituent des bonnes pratiques fondamentales pour tout déploiement de serveur et créent une base sûre pour le noeud Lightning network. Le script de préparation du serveur nécessite un accès root pour sa première exécution, car il modifie les paramètres de sécurité au niveau du système ainsi que les configurations des utilisateurs.

La deuxième étape installe et configure Bitcoin core, qui sert de backend blockchain au noeud Lightning network. Le dépôt propose deux approches pour installer le daemon Bitcoin : la compilation à partir du code source et le téléchargement des binaires avec vérification des signatures. Les deux méthodes garantissent la sécurité grâce à une vérification cryptographique. La compilation depuis les sources offre un maximum de transparence et permet d'utiliser des options de compilation personnalisées, tandis que le téléchargement des binaires permet un déploiement plus rapide avec une sécurité équivalente grâce à la vérification des signatures.

La dernière étape gère l'installation de LITD, la génération des fichiers de configuration et la mise en place du service systemd. Cette étape propose également des options de compilation depuis les sources ou d'installation des binaires, la compilation depuis les sources offrant une plus grande transparence et une meilleure compréhension du processus d'installation. Le script génère les fichiers de configuration appropriés, qui s'intègrent au daemon Bitcoin installé précédemment, et met en place les fichiers de service nécessaires au démarrage automatique et à la gestion.

### Mise en pratique pas à pas

Le processus de mise en oeuvre commence par une installation neuve d'un serveur Ubuntu et se déroule étape par étape de façon systématique. L'accès initial au serveur nécessite une connexion root, que le premier script désactivera dans le cadre du renforcement de la sécurité.

Après avoir obtenu l'accès initial au serveur, la première étape consiste à cloner le dépôt Run LITD et à rendre les scripts d'installation exécutables. Le script de préparation du serveur exige une attention particulière à la configuration des clés SSH, car il désactivera l'authentification par mot de passe. Les utilisateurs doivent s'assurer d'avoir correctement configuré leurs clés SSH avant de continuer. Le script demande un mot de passe sudo pour le nouveau compte utilisateur et réclame les clés publiques SSH servant à l'authentification. Plusieurs clés peuvent être ajoutées en plaçant chaque clé sur une ligne distincte, ce qui convient aux équipes ou aux utilisateurs disposant de plusieurs appareils d'accès.

Le script d'installation du daemon Bitcoin gère l'installation des dépendances, le téléchargement des binaires, la vérification des signatures et la configuration initiale. Le script génère une chaîne de connexion RPC sécurisée qui permet la communication entre Bitcoin core et LITD. Cette chaîne de connexion doit être conservée avec soin, car elle sera nécessaire lors de la phase de configuration de LITD. Le script demande également de choisir le réseau, ce qui permet de sélectionner entre Mainnet, Testnet et Signet. Pour le développement et les tests, Signet offre un environnement idéal qui imite fidèlement le comportement du Mainnet tout en utilisant des pièces de test sans valeur réelle.

Le processus d'installation de LITD commence par l'installation des dépendances, notamment le langage de programmation Go, Node.js et le gestionnaire de paquets Yarn. Ces dépendances permettent la compilation à partir du code source et fournissent l'environnement d'exécution nécessaire aux composants de l'interface web de LITD. Une fois les dépendances installées, les utilisateurs doivent se déconnecter puis se reconnecter afin de garantir la bonne configuration des variables d'environnement. Le second Script LITD se charge de la compilation et de l'installation proprement dites, ce qui prend généralement de cinq à dix minutes selon les caractéristiques du serveur.

### Configuration et premier démarrage

Une fois l'installation réussie, LITD nécessite une configuration initiale et la création d'un portefeuille avant de pouvoir fonctionner normalement. Ce processus consiste à démarrer LITD manuellement, à créer un portefeuille, puis à configurer le démarrage automatique via des services systemd.

Le premier démarrage de LITD nécessite une intervention manuelle pour créer et déverrouiller le portefeuille. Les utilisateurs lancent LITD dans une première session de terminal, qui se met en pause en attendant la création du portefeuille. Dans une seconde session de terminal, ils exécutent les commandes de création du portefeuille, qui établissent le portefeuille Lightning network et génèrent la phrase de récupération (graine) destinée à la sauvegarde. Le processus de création du portefeuille demande un mot de passe, puis affiche la phrase de récupération de 24 mots, qu'il faut noter et conserver en lieu sûr.

La séquence complète est la suivante :

1. Démarrez LitD manuellement dans un premier terminal :

```bash
litd
```

2. Dans un second terminal, créez le portefeuille :

```bash
lncli create
```

3. Définissez un mot de passe pour le portefeuille et notez la **phrase de récupération de 24 mots** en lieu sûr.

4. Configurez le déverrouillage automatique pour la production :

```bash
echo "YourWalletPassword" > ~/.lit/wallet-password
chmod 600 ~/.lit/wallet-password
```

Ajoutez à `lit.conf` :

```ini
lnd.wallet-unlock-password-file=/home/youruser/.lit/wallet-password
```

5. Arrêtez le processus lancé manuellement, puis activez et démarrez le service systemd :

```bash
sudo systemctl enable litd
sudo systemctl start litd
```

### Vérification

Vérifiez que tout fonctionne :

```bash
litcli status          # All services running
lncli getinfo          # LND synced to chain
tapcli assets list     # TAPD responding (empty list expected)
tapcli universe federation list  # Universe connectivity
sudo systemctl status litd       # Systemd health
```

Si ces cinq vérifications réussissent, votre noeud est pleinement opérationnel.


## Exploiter un Oracle de prix pour Taproot Assets
<chapterId>b3f7d9a5-8c2e-4b6d-9a7f-5e1c3d8b6a76</chapterId>
:::video id=1694f29f-e009-4f0d-99d7-5cedb540c81a:::

### Mettre en place des Oracles de prix pour les réseaux de périphérie

Les noeuds de périphérie jouent un rôle d'intermédiaires essentiels dans l'écosystème Taproot Assets, en facilitant des transactions fluides entre différents types d'actifs sur le Lightning network. Pour comprendre leur fonction, prenons un scénario pratique dans lequel un noeud de périphérie entretient à la fois un canal de stable coin avec Alice et un canal Bitcoin classique avec Bob. Lorsque Bob génère une facture Lightning et l'envoie à Alice, celle-ci peut préférer payer avec ses avoirs en stable coin plutôt qu'avec des bitcoins directement.

Dans cette situation, Alice s'adresse au noeud de périphérie avec une demande précise : elle souhaite envoyer des stable coins au noeud de périphérie, qui transmettra ensuite la valeur équivalente en Bitcoin à Bob via le Lightning network. La question cruciale devient alors de déterminer le taux de change exact : combien de stable coins Alice doit-elle envoyer pour que Bob reçoive le bon montant en Bitcoin ? C'est là que l'Oracle de prix devient indispensable, en tant que source de référence pour les informations de prix en temps réel qui permettent des conversions précises entre différents types d'actifs.

L'ensemble du processus repose sur le système de demande de cotation (Request for Quote, RFQ). Alice envoie une RFQ au noeud de périphérie, qui consulte son Oracle de prix pour calculer le taux de change actuel à partir du prix de marché du Bitcoin et de la valorisation de l'actif concerné. Le noeud de périphérie fournit ensuite à Alice une cotation précise, qu'elle peut accepter ou refuser. Ce mécanisme garantit une tarification transparente et fondée sur le marché pour les transactions entre actifs, tout en préservant la rapidité et l'efficacité du Lightning network.

Price oracles function as sophisticated calculation engines that determine fair exchange rates between different assets in real-time. The demonstration price oracle queries external APIs to obtain current Bitcoin pricing information, maintains a registry of supported assets including their decimal precision and group key associations, and performs the mathematical calculations necessary to provide accurate conversion quotes. The oracle's decision-making process involves multiple considerations beyond simple price lookup, accounting for decimal display characteristics, applying appropriate scaling factors, and potentially differentiating between buy and sell operations.

### Implémentation technique et configuration

L'implémentation de l'Oracle de prix commence par les imports essentiels et les paramètres de configuration qui définissent ses paramètres de fonctionnement. La structure du code prévoit de rendre l'Oracle accessible publiquement, ce qui permet à plusieurs noeuds du réseau d'utiliser ses services au lieu d'exiger que chaque noeud gère son propre Oracle privé. Cette accessibilité publique améliore l'efficacité du réseau et réduit les besoins redondants en infrastructure.

Asset support configuration represents one of the most critical aspects of the oracle implementation. The system requires explicit declaration of which assets the oracle will support, preventing unauthorized or unknown assets from being processed. This is accomplished through asset ID specification for individual assets or group key designation for fungible asset families. Group keys prove particularly valuable for stable coin implementations, where multiple minting rounds create different asset IDs that should be treated as equivalent and interchangeable.

La configuration de l'affichage décimal répond au besoin pratique de transactions d'actifs fractionnaires, particulièrement important pour les implémentations de stable coins. Lors de la création d'un stable coin adossé au dollar américain, le paramètre d'affichage décimal recommandé de six offre une précision substantielle. Cela signifie que ce qui apparaît comme un dollar du stable coin est en réalité représenté en interne par un million d'unités de base (1 000 000), ce qui permet aux utilisateurs d'envoyer des montants précis, y compris des fractions de centime, tout en conservant une précision mathématique.

Les facteurs d'échelle constituent une couche supplémentaire de gestion de la précision, opérant au niveau du calcul. Alors que l'affichage décimal répond aux exigences de précision côté utilisateur, les facteurs d'échelle garantissent que les opérations mathématiques sous-jacentes conservent leur exactitude tout au long du processus de calcul. Cette mise à l'échelle supplémentaire rend les nombres internes encore plus grands pendant le traitement, ce qui évite la perte de précision qui pourrait survenir avec les opérations arithmétiques en virgule flottante.

Le processus de compilation suit les pratiques standard du développement en Go, en s'appuyant sur le Makefile fourni. Une fois compilé, le binaire obtenu peut être déployé à l'emplacement approprié sur le serveur, généralement dans le répertoire standard des binaires Go. La gestion du service système via systemd assure un fonctionnement fiable de l'Oracle, avec des capacités de redémarrage automatique et une bonne intégration de la journalisation, ce qui garantit que l'Oracle démarre automatiquement au démarrage du système et reste constamment opérationnel.

### Configuration du noeud et démonstration pratique

L'intégration d'un Oracle de prix à un Daemon Lightning network ne nécessite que des modifications minimales de la configuration, réalisées au moyen d'une seule ligne de configuration indiquant l'emplacement réseau de l'Oracle. Pour les noeuds qui exécutent leur propre Oracle de prix local, la configuration fait simplement référence à localhost avec le numéro de port approprié. Les noeuds qui accèdent à un Oracle de prix distant indiquent à la place l'adresse IP ou le nom d'hôte du serveur de l'Oracle. Cette flexibilité permet aussi bien des services d'Oracle centralisés desservant plusieurs noeuds que des architectures distribuées où chaque noeud gère sa propre instance d'Oracle.

![Terminal : lit.conf avec les réglages expérimentaux RFQ de Taproot Assets et l'adresse de l'Oracle de prix](assets/en/023.webp)

L'environnement de démonstration se compose de deux noeuds Signet configurés pour illustrer le flux de travail RFQ complet. Le noeud principal fait office de noeud de périphérie : il exécute à la fois le Daemon Lightning network et le service d'Oracle de prix, entretient des canaux avec divers actifs et sert de point de conversion entre différents types d'actifs. Le noeud secondaire fonctionne comme un client : il détient des soldes d'actifs et initie des transactions nécessitant la consultation de l'Oracle de prix.

Invoice creation demonstrates the sophisticated asset handling capabilities of the modern Lightning Network implementation. When creating an invoice for asset payments, the system allows specification of group keys rather than specific asset IDs, providing flexibility for fungible asset families like stable coins. The invoice creation command includes the asset amount requested, the group key for acceptable assets, and the RFQ public key identifying the edge node that will facilitate the conversion.

![Terminal : commande litcli addinvoice créant une facture en actif avec les paramètres group_key et rfq_peer_pubkey](assets/en/024.webp)

L'exécution du paiement implique la consultation automatique de l'Oracle de prix afin de déterminer le taux de conversion approprié. Lorsque le noeud payeur traite la facture d'actifs, il contacte l'Oracle de prix du noeud de périphérie indiqué pour demander une cotation de la conversion. L'Oracle répond par des calculs précis fondés sur les conditions actuelles du marché, les caractéristiques des actifs et les montants spécifiques en jeu dans la transaction. Cette automatisation supprime le calcul manuel tout en garantissant une tarification équitable, fondée sur le marché, pour toutes les parties.

### Validation et bonnes pratiques

La vérification de l'exactitude de l'Oracle de prix consiste à comparer les résultats réels des transactions aux calculs attendus, établis à partir du prix du Bitcoin communiqué par l'Oracle et des montants d'actifs concernés. La démonstration inclut un outil de feuille de calcul complet qui effectue ces calculs, permettant aux utilisateurs de vérifier que les cotations de l'Oracle et les transactions qui en résultent produisent des résultats mathématiquement corrects.

Le processus de vérification examine plusieurs indicateurs clés : le prix du Bitcoin communiqué par l'Oracle pendant la transaction, le nombre d'unités d'actifs transférées, la valeur équivalente en Bitcoin calculée par l'Oracle, et les variations finales des soldes de canaux sur les deux noeuds. Lorsque ces valeurs concordent avec les attentes mathématiques fondées sur la tarification de l'Oracle, cela confirme que le système fonctionne correctement et fournit des conversions équitables et exactes.

![Éditeur : données de solde du canal avec chan_id, soldes local et distant, et informations sur le groupe d'actifs après un paiement RFQ](assets/en/025.webp)

Les fichiers de journalisation générés par l'oracle de prix fournissent des données de vérification supplémentaires, en indiquant le prix exact du Bitcoin utilisé pour les calculs ainsi que l'horodatage de la requête de prix. Ces informations permettent de reconstituer précisément le processus de décision de l'oracle et de valider que les informations de prix étaient à jour et exactes au moment de la transaction.

![Terminal : journaux de l'Oracle de prix avec un cours du bitcoin à 107570 dollars et une réponse QueryAssetRates](assets/en/022.webp)

Parmi les points clés pour les déploiements en production figurent la mise en place de flux de prix robustes issus de plusieurs sources, la configuration soignée des politiques de prise en charge des actifs et la conservation de journaux complets à des fins d'audit et de débogage. La configuration de l'affichage décimal et des facteurs d'échelle exige une réflexion attentive, en fonction des actifs pris en charge et des exigences de précision des cas d'usage visés.

The RFQ system's flexibility in supporting both individual asset IDs and group keys makes it particularly well-suited for stable coin implementations and other scenarios where multiple related assets should be treated as fungible. This capability, combined with automated pricing provided by oracles, creates a powerful foundation for building sophisticated financial applications on the Lightning Network while maintaining the decentralized, trustless characteristics that make Bitcoin-based systems attractive.


# Section finale
<partId>9469342a-870c-11f0-88da-ff4cff486fe3</partId>

## Évaluer cette formation
<chapterId>20570fc0-87e9-11f0-bdd0-cff9e0b16538</chapterId>
<isCourseReview>true</isCourseReview>

## Examen final
<chapterId>b5f35738-a114-4b31-b62c-831bd476f451</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion
<chapterId>43393838-870d-11f0-b490-cb9bbebd87d5</chapterId>
<isCourseConclusion>true</isCourseConclusion>





