---
name: Maîtriser l'ingénierie Liquid
goal: Maîtriser le Liquid network et Elements, de l'exploitation d'un noeud aux transactions confidentielles et à l'émission d'actifs.
objectives:
  - Comprendre l'architecture fédérée de Liquid, son modèle de gouvernance et son écosystème
  - Installer et exploiter des noeuds Elements avec les commandes CLI et RPC
  - Créer des transactions confidentielles et gérer les actifs émis
  - Déployer des réseaux personnalisés basés sur Elements avec des configurations de sécurité adaptées
---

# Votre parcours vers l'ingénierie opérationnelle Liquid

Dans ce cours, nous vous accompagnerons tout au long du parcours pour devenir ingénieur opérationnel Liquid. En partant des fondamentaux de l'architecture et de la gouvernance de Liquid, vous développerez progressivement une expertise pratique : exploiter des noeuds Elements, créer des transactions confidentielles, émettre et gérer des actifs, puis, enfin, déployer vos propres réseaux basés sur Elements.

Il s'agit d'un cours technique conçu pour les développeurs et les opérateurs qui souhaitent travailler avec les sidechains de Bitcoin. Vous apprendrez les compétences pratiques nécessaires pour interagir avec Elements via la CLI et les RPC, comprendre les fondements cryptographiques des transactions confidentielles, et configurer des réseaux fédérés avec des mesures de sécurité adéquates, notamment l'intégration des HSM et les procédures de reprise après sinistre.

+++


# Introduction
<partId>657ba643-7bff-4238-b48f-8e7590df59b0</partId>

## Présentation du cours
<chapterId>2302be3f-e8cd-4cbe-ac44-db2957b49d6c</chapterId>

### Bienvenue

Bienvenue dans ce cours sur l'ingénierie opérationnelle Liquid.

Dans ce cours, nous vous accompagnerons tout au long du parcours pour devenir ingénieur opérationnel Liquid. En partant des fondamentaux de l'architecture et de la gouvernance de Liquid, vous développerez progressivement une expertise pratique : exploiter des noeuds Elements, créer des transactions confidentielles, émettre et gérer des actifs, puis, enfin, déployer vos propres réseaux basés sur Elements.

Il s'agit d'un cours technique conçu pour les développeurs et les opérateurs qui souhaitent travailler avec les sidechains de Bitcoin.

### Ce que vous allez apprendre

À la fin de ce cours, vous serez capable de :

- **Expliquer l'architecture et la gouvernance de Liquid** : décrire comment les 15 fonctionnaires produisent et signent les blocs, comment la fédération est gouvernée, comment les modules de sécurité matériels (HSM) protègent les clés, et comment les clés d'urgence protègent les fonds pegged.
- **Comprendre les Strong Federations** : expliquer les rôles des signataires de blocs et des watchmen, et comment le peg bidirectionnel fédéré déplace des actifs entre Bitcoin et une sidechain.
- **Installer et exécuter des noeuds Elements** : configurer les noeuds et les paramètres réseau, et les exploiter avec `elementsd` et `elements-cli`.
- **Créer des transactions confidentielles** : générer des adresses confidentielles, et comprendre comment le blinding masque les détails d'une transaction et comment les clés de blinding les révèlent.
- **Émettre et gérer des actifs** : émettre, étiqueter et envoyer des actifs, les réémettre avec des jetons de réémission, et détruire des montants.
- **Produire des blocs signés** : configurer un script de signature de bloc, puis créer, signer, combiner et soumettre des blocs avec une signature fédérée.
- **Déployer votre propre réseau Elements** : initialiser une sidechain avec un script de peg fédéré et effectuer des peg-ins et des peg-outs, ou exécuter Elements comme une blockchain autonome avec son propre actif par défaut.

### Programme

Le cours est organisé en six parties :

**Partie 1, Présentation de Liquid et d'Elements.** Nous commençons par l'architecture et le modèle de gouvernance de Liquid : la fédération et ses fonctionnaires, les transactions confidentielles et l'émission d'actifs, le modèle de sécurité, la finalité des blocs et la récupération d'urgence.

**Partie 2, Exploiter un noeud Elements.** Nous voyons comment fonctionne Elements, des Strong Federations et de la signature de blocs au peg bidirectionnel fédéré, puis nous installons et exécutons des noeuds Elements et effectuons des opérations de base en ligne de commande.

**Partie 3, Transactions confidentielles et actifs émis.** Nous créons des transactions confidentielles, puis nous émettons, étiquetons et envoyons des actifs, les réémettons avec des jetons de réémission et détruisons des montants.

**Partie 4, Créer un réseau Elements.** Nous configurons la signature fédérée de blocs, initialisons une nouvelle chaîne comme sidechain avec un script de peg fédéré pour effectuer des peg-ins et des peg-outs, et exécutons Elements comme une blockchain autonome avec son propre actif par défaut et ses jetons de réémission.

**Partie 5, Exploitation et sécurité du Liquid network.** Nous comparons Liquid et Elements, et examinons ce qu'il faut pour créer un réseau de type Liquid : paramètres de configuration, code des fonctionnaires, peg-in et peg-out, clés PAK, sécurité HSM, reprise après sinistre et DynaFed.

**Partie 6, Applications et outils du Liquid network.** Nous présentons les services Blockstream Explorer, l'Asset Registry, les actifs AMP et non-AMP avec un tutoriel Blockstream AMP 3, ainsi que Blockstream ECS et les services de custody.

Let's get started!

### À propos de l'auteur du cours

**[Pablo Greco](https://planb.academy/professors/pablo-greco)** est un ingénieur Bitcoin spécialisé dans Liquid, qui dirige le département Liquid chez Blockstream. Pablo Greco se passionne pour la création de solutions innovantes au sein de l'écosystème Blockstream. Vous pouvez suivre Pablo Greco sur [X](https://x.com/pablosgreco).

# Présentation de Liquid et d'Elements
<partId>6095b7ca-2339-4f67-8971-2bb9b5db1700</partId>

## Architecture et modèle de gouvernance de Liquid
<chapterId>11bd45f5-fbd6-434c-8831-1730e0d3521a</chapterId>

![video](https://www.youtube.com/watch?v=d0TmI19Lkc8)


### Gouvernance et architecture du Liquid network

Le Liquid network est une solution de sidechain fédérée construite au-dessus de Bitcoin, conçue pour étendre les capacités de Bitcoin tout en maintenant une relation étroite avec son code source et ses principes opérationnels. Avant d'entrer dans les détails techniques, il est essentiel de comprendre la relation entre Blockstream et la Liquid Federation, car elle est souvent mal comprise. Blockstream est le fournisseur technique de la Liquid Federation : il fournit les logiciels et le matériel, mais n'a ni accès direct ni contrôle sur le Liquid network lui-même. Chaque opérateur de la fédération conserve son propre accès indépendant à ses fonctionnalités, ce qui crée une séparation entre le fournisseur de technologie et les opérateurs du réseau.

Le Liquid network fonctionne sur Elements, qui est essentiellement Bitcoin core avec des extensions spécifiques. Les bases de code sont si proches qu'Elements peut synchroniser un noeud Bitcoin jusqu'à l'activation de Taproot en novembre 2021. Les légères différences qui empêchent une synchronisation complète au-delà de ce point proviennent du fait que Taproot a été activé séparément sur Liquid, après Bitcoin, ce qui entraîne des variations mineures, comme des opcodes exacts différents. Environ 80 pour cent du code d'Elements provient directement de Bitcoin core, ce qui en fait une véritable extension plutôt qu'une implémentation distincte. Cette étroite relation répond à un objectif important : Liquid sert de terrain d'essai pour les nouvelles technologies de Bitcoin, Segwit ayant été testé dans Elements avant son déploiement sur Bitcoin.

La fédération fonctionne grâce à un mécanisme de consensus exigeant 11 signatures sur 15 pour qu'un bloc soit valide. La production de blocs suit un système de tourniquet (round-robin) : chaque minute, l'un des 15 fonctionnaires propose un bloc, les autres fonctionnaires le valident et le signent, puis tous combinent les signatures pour ajouter le bloc à la chaîne. Si un fonctionnaire est indisponible pendant son tour, ce tour est simplement sauté et le fonctionnaire suivant poursuit le processus. Cette redondance intégrée signifie que le réseau peut tolérer des interruptions temporaires sans perturbation significative, car la gestion de telles situations fait partie de la résilience conçue du réseau.

### Transactions confidentielles et émission d'actifs

L'une des fonctionnalités les plus importantes qui distinguent Liquid de Bitcoin est l'émission native d'actifs. Les utilisateurs peuvent émettre leurs propres actifs au sein du réseau sans smart contracts ni outils de programmation spécialisés. Le réseau gère nativement tous les protocoles et toutes les transactions, ce qui signifie que chaque portefeuille qui prend en charge un actif peut prendre en charge n'importe quel actif sans développement supplémentaire. Cette gestion native est particulièrement précieuse pour les applications financières et les titres, car elle élimine le besoin d'auditer les smart contracts pour chaque nouvel actif, ce qui répond à l'un des principaux points faibles des chaînes basées sur l'EVM, où des audits constants n'empêchent toujours pas le vol.

Les transactions confidentielles constituent une autre fonctionnalité fondamentale du Liquid network. Lors de l'envoi d'une transaction, les observateurs ne peuvent voir que les UTXOs, les sources et les destinations, comme sur Bitcoin. En revanche, le type d'actif et le montant restent cachés aux observateurs extérieurs. Cela signifie qu'une transaction échangeant 10 bitcoins contre de l'USDT apparaît identique à un simple paiement entre amis. Les implications en matière de confidentialité vont au-delà de la vie privée financière personnelle et touchent aussi à des avantages de trading, car personne ne peut faire de front-running sur les transactions ni déterminer les soldes des adresses. Cette confidentialité était initialement plus coûteuse en raison de la taille plus importante des transactions, environ dix fois plus grandes que les transactions non confidentielles. Des améliorations récentes du protocole, issues du processus des Elements Improvement Proposals, ont mis en oeuvre le discount CT, garantissant que les transactions confidentielles et non confidentielles coûtent désormais exactement le même prix, ce qui supprime toute incitation financière à sacrifier la confidentialité.

Le processus de peg-in permet aux utilisateurs d'introduire des bitcoins dans le Liquid network. Les utilisateurs reçoivent une adresse de peg, y envoient leurs bitcoins et, après 102 blocs, peuvent réclamer l'équivalent en LBTC au sein de Liquid. L'exigence de 102 blocs est légèrement supérieure aux 100 confirmations que les mineurs bitcoin doivent attendre avant de dépenser leurs récompenses de minage, selon le principe que si cette mesure de sécurité est suffisante pour les mineurs, elle l'est aussi pour la fédération. Le processus de peg-out est plus restreint, limité aux seuls membres de la fédération, par mesure de sécurité contre d'éventuelles vulnérabilités inconnues. Les utilisateurs ordinaires peuvent tout de même reconvertir leurs LBTC en bitcoins grâce à des swaps atomiques sans confiance proposés par diverses entreprises, souvent plus rapidement qu'un peg-out direct, puisqu'ils passent généralement par Lightning.

### Structure de la fédération et modèle de sécurité

The Liquid Federation comprises several distinct roles with different capabilities. Wallet users can create transactions but cannot verify them independently since they typically use thin clients connecting to block explorers. Node operators run Elements nodes and continuously validate the chain. Federation members form a superset of the 15 functionaries and participate in governance decisions while also having the ability to perform actual peg-outs. Functionary operators run the specialized hardware called HSMs that handle the cryptographic keys for both block signing and the Bitcoin wallet controlling pegged funds.

Une critique courante de Liquid avance que les opérateurs pourraient simplement extraire les clés et agir de manière malveillante. Or, les clés sont conservées dans des modules de sécurité matériels (HSM) qui empêchent tout accès direct, même en possédant physiquement l'appareil. Bien que rien ne puisse être déclaré absolument impossible, extraire les clés d'un HSM est extraordinairement difficile et ne passerait pas inaperçu. Le modèle de sécurité garantit que, même si certains opérateurs devenaient malveillants, ils n'auraient toujours pas la possibilité d'accéder directement aux clés. Blockstream rend délibérément ses propres opérations plus difficiles en maintenant cette séparation, choisissant de faire les choses correctement plutôt que commodément.

La gouvernance de la fédération repose sur trois comités : le comité des membres, qui décide de qui peut rejoindre la fédération, le comité de supervision, qui gère les contrôles internes et les processus de décision, et le comité technique, qui travaille en étroite collaboration avec Blockstream sur les fonctionnalités techniques. Les modifications du protocole du réseau suivent le processus des Elements Improvement Proposals, calqué sur le système des BIP de Bitcoin. Cette approche structurée garantit la transparence et la contribution de la communauté aux modifications du réseau, tout en préservant la stabilité qu'exigent les applications financières.

### Finalité des blocs et récupération d'urgence

Liquid offre une finalité des transactions de deux minutes : dès qu'un bloc est suivi d'une confirmation, la transaction ne peut plus jamais être remplacée ni réorganisée. Seul le bloc le plus récent peut théoriquement être remplacé par un autre bloc à la même hauteur, bien que cela ne se soit jamais produit en plus de trois millions de blocs. Cette garantie de finalité découle du modèle de sécurité des HSM, dans lequel chaque appareil ne signera jamais un bloc situé en dessous du dernier qu'il a signé. La fédération ne peut pas s'entendre pour changer cette règle, car cela exigerait de modifier le HSM lui-même, ce qui présente le même niveau de difficulté que l'extraction complète des clés.

The Bitcoin wallet holding pegged funds operates on an 11 out of 15 multisignature scheme with an important addition: after 4,032 blocks, approximately four weeks, the UTXOs become spendable by emergency keys through a two out of three signature. This contingency plan ensures that if a catastrophic event rendered the network unable to produce blocks, the nearly 3,800 Bitcoin currently on the network could be recovered and returned to their owners. However, this emergency mechanism requires constant maintenance, as the federation must continuously sweep these UTXOs on the Bitcoin side regardless of fee rates to prevent them from ever becoming spendable by the emergency keys. The fees collected on Liquid, currently around three and a half Bitcoin after spending on Bitcoin-side transactions, primarily fund this sweeping process rather than generating profit for any party.

## Écosystème Liquid et cas d'usage
<chapterId>6a5d055c-93e5-4ae6-9dd5-d128b06c009e</chapterId>

**No video: TBD**

# Exploiter un noeud Elements
<partId>5dd19f3e-e56c-44d1-ac46-7631469fd06f</partId>

## Comment fonctionne Elements
<chapterId>94fa27d7-0339-46a1-ab25-df39916a0cee</chapterId>

![video](https://www.youtube.com/watch?v=v0lzmfH81AY&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=3)

### Le framework Elements

Elements est une solution technique sophistiquée conçue pour répondre à plusieurs défis persistants que rencontrent les utilisateurs de la blockchain dans leurs interactions quotidiennes avec la technologie des ledgers distribués. Les principaux problèmes que traite Elements sont la latence des transactions, l'insuffisance des protections de la vie privée et les risques pesant sur la fongibilité des actifs. Ces problèmes affectent depuis longtemps les implémentations blockchain traditionnelles et créent des frictions pour les utilisateurs qui ont besoin d'un traitement des transactions plus rapide, plus privé et plus fiable. Elements surmonte ces limites grâce à deux mécanismes innovants : la signature fédérée de blocs et les transactions confidentielles, qui, ensemble, créent un environnement blockchain plus efficace et plus sûr.

Contrairement au réseau bitcoin, qui repose sur des signatures multipartites à composition dynamique et sur un consensus de preuve de travail, Elements adopte une approche fondamentalement différente pour parvenir à l'accord du réseau. Le système utilise ce que l'on appelle une strong federation de signataires, appelés signataires de blocs, qui détiennent l'autorité de signer et de créer des blocs de manière fiable et dans les temps. Ce choix d'architecture élimine la latence des transactions inhérente au minage par preuve de travail, qui souffre d'une variance importante du temps de bloc en raison de sa distribution de Poisson aléatoire. Elements peut fonctionner soit comme une sidechain connectée à une autre blockchain telle que Bitcoin, soit comme une blockchain entièrement autonome, sans dépendance envers des réseaux externes.

### Strong Federations et rôles des fonctionnaires

Le modèle de consensus qui sous-tend Elements, proposé par Blockstream, s'appelle les strong federations. Ce modèle supprime entièrement le besoin de preuve de travail et s'appuie à la place sur les actions collectives d'un groupe de participants qui se méfient mutuellement, appelés fonctionnaires. La philosophie de conception reconnaît que la sécurité peut être obtenue grâce à une coopération soigneusement structurée entre des parties qui ne se font pas naturellement confiance, plutôt que par une compétition computationnelle.

Au sein d'une strong federation, les fonctionnaires peuvent remplir deux rôles distincts : signataires de blocs et watchmen. Les signataires de blocs sont indispensables, que Elements fonctionne comme une sidechain ou comme une blockchain autonome, tandis que les watchmen ne sont nécessaires que dans les configurations de sidechain, où des actifs doivent être transférés entre des chaînes. La séparation de ces rôles en fonctions distinctes répond à un objectif de sécurité important, car elle limite les dégâts qu'un attaquant isolé pourrait causer en compromettant un seul aspect du système. Lorsque ces rôles agissent de concert, Elements offre à la fois une création de blocs rapide, avec une confirmation des transactions plus rapide et finale, et la capacité de gérer des actifs transférables directement liés à une autre blockchain.

### Le processus de signature des blocs

Les blockchains traditionnelles comme Bitcoin prolongent leur chaîne lorsqu'un participant issu d'un groupe dynamique démontre qu'il a fourni une preuve de travail. La nature dynamique de cet ensemble de participants introduit les problèmes de latence qui affectent ces systèmes. Elements y remédie en remplaçant l'ensemble dynamique par un ensemble connu fonctionnant sous un schéma multisignature, ce qui augmente considérablement la vitesse et la scalabilité du système tout en préservant l'intégrité de l'historique des transactions grâce à la validation par toutes les parties.

Le processus de signature fédérée des blocs se déroule selon une séquence de phases soigneusement orchestrée. Les signataires de blocs proposent d'abord des blocs candidats à tour de rôle (round-robin) à tous les autres signataires participants, ce qui garantit une répartition équitable des occasions de créer des blocs. Chaque signataire signale ensuite son intention en s'engageant au préalable à signer le bloc candidat donné. Si le seuil prédéterminé d'engagement préalable est atteint, chaque signataire procède à la signature du bloc. Une fois le seuil de signatures atteint, le bloc est accepté et diffusé sur le réseau, ce qui indique que la fédération forte a atteint un consensus. Le processus se répète ensuite, le signataire suivant dans la séquence round-robin proposant le bloc suivant.

Parce que la génération de blocs dans une fédération forte est déterministe plutôt que probabiliste et repose sur un ensemble fixe de signataires, le réseau ne connaîtra jamais de réorganisations de plusieurs blocs. Cette caractéristique permet de réduire considérablement les temps d'attente de confirmation par rapport aux systèmes traditionnels de preuve de travail. De plus, ce modèle supprime l'incitation au minage motivée par le profit que représentent les récompenses de bloc, et la remplace par une structure d'incitations où tous les participants partagent l'objectif commun de maintenir un fonctionnement bénéfique du réseau, le tout sans introduire de points de défaillance uniques ni d'exigences de confiance accrues.

### Opérations de la sidechain et peg bidirectionnel fédéré

Lorsqu'Elements fonctionne en tant que sidechain, certains membres de la fédération assument la responsabilité supplémentaire de jouer le rôle de watchmen. Ces participants gèrent le transfert d'actifs vers et depuis la sidechain Elements au moyen de processus appelés peg-in et peg-out. Pour qu'une sidechain fonctionne de manière digne de confiance, les participants doivent pouvoir vérifier que l'offre d'actifs reste contrôlée et auditable, ce que garantit le mécanisme de peg bidirectionnel fédéré.

Le processus de transfert vers la sidechain commence lorsqu'une personne envoie des actifs de la chaîne principale à une adresse contrôlée par un portefeuille multisignature de watchmen, ce qui gèle de fait ces actifs sur la chaîne principale. Les watchmen valident cette transaction et libèrent un montant équivalent de l'actif associé au sein de la sidechain, vers un portefeuille capable de prouver son droit sur les actifs d'origine de la chaîne principale. Pour les transferts de retour vers la chaîne principale, les utilisateurs créent une transaction spéciale de peg-out sur la sidechain. Les watchmen vérifient cette transaction et signent une transaction correspondante depuis leur portefeuille multisignature de la chaîne principale, un nombre seuil de participants de la fédération devant signer avant que la transaction de la chaîne principale ne devienne valide. Lorsque des actifs retournent sur la chaîne principale, le montant correspondant sur la sidechain est détruit, ce qui maintient une offre totale cohérente sur les deux chaînes.


## Installer et exécuter Elements, bases d'Elements CLI
<chapterId>e51d03ce-ec08-43a4-b9ad-39d677944119</chapterId>

![video](https://www.youtube.com/watch?v=Frr_OjTEPAM&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=4)


### L'architecture du réseau Elements

Elements est construit sur le code de Bitcoin, ce qui signifie que son architecture fondamentale paraîtra immédiatement familière à quiconque a déjà travaillé avec les composants logiciels de Bitcoin. Le logiciel de noeud principal, appelé elementsd, fonctionne comme un daemon sur la machine de l'utilisateur. Un daemon est un programme qui s'exécute comme service en arrière-plan sans nécessiter le contrôle direct d'un utilisateur connecté, ce qui permet au noeud de participer en continu au réseau même lorsque personne n'interagit activement avec lui. Bien que ce cours fasse principalement référence à elementsd, toutes les opérations peuvent aussi être réalisées avec elements-qt, la version à interface graphique, à condition que l'option server soit activée dans sa configuration.

Le daemon elements se connecte à d'autres noeuds du réseau pour échanger des données de transactions et de blocs, valide en continu les nouvelles informations et étend sa copie locale de la blockchain. En plus du daemon, le logiciel Elements inclut un programme client appelé elements-cli, qui permet aux utilisateurs d'envoyer des commandes d'appel de procédure à distance (RPC) à elementsd directement depuis la ligne de commande. Grâce à ces commandes RPC, les utilisateurs peuvent consulter les soldes de leurs portefeuilles, examiner les données d'une transaction ou d'un bloc, diffuser de nouvelles transactions et effectuer de nombreuses autres opérations essentielles pour interagir avec le réseau.

### Le dépôt de code d'Elements et les ressources communautaires

Elements est un projet open source dont le code source complet est disponible dans le dépôt GitHub d'Elements à l'adresse github.com/ElementsProject/elements. Ce dépôt contient le code source d'elementsd et d'elements-cli, ainsi que des outils d'installation et de compilation, une suite complète de tests et une documentation pédagogique pour aider les développeurs à démarrer. Pour exécuter Elements sur votre machine, vous devrez cloner le dépôt de code source, installer les dépendances requises, puis compiler à partir des sources les exécutables du daemon et du client.

Le site elementsproject.org complète le dépôt de code : il s'agit d'une ressource communautaire qui explique ce qu'est Elements et comment il fonctionne. Le site propose une section de tutoriels complète qui enseigne les concepts d'Elements à l'aide d'exemples en ligne de commande et montre comment construire de simples applications de bureau et web au-dessus de la plateforme. Le site répertorie également les forums de discussion communautaires les plus populaires et est lui-même hébergé sur GitHub, ce qui permet aux membres de la communauté de contribuer à l'amélioration de la documentation et du contenu pédagogique.

### Configuration des noeuds et paramètres réseau

Des paramètres de configuration peuvent être transmis à un noeud Elements au démarrage pour personnaliser son fonctionnement, la validation des données, la connexion aux autres noeuds et l'initialisation de sa blockchain. Ces paramètres peuvent être chargés depuis un fichier elements.conf dédié ou transmis directement comme paramètres de ligne de commande. Les options configurables comprennent le nom de l'actif par défaut utilisé dans une implémentation de blockchain autonome, la quantité initiale d'actifs créés, l'actif utilisé pour payer les frais de transaction et l'emplacement de stockage des fichiers de données de la blockchain.

D'autres paramètres de configuration contrôlent les identifiants RPC pour la connexion à un noeud Bitcoin, le seuil N-sur-M et les clés publiques valides pour la signature des blocs, ainsi que les exigences de script pour le transfert d'actifs vers et depuis une sidechain. Bon nombre de ces paramètres font partie des règles de consensus du réseau, il est donc essentiel qu'ils soient appliqués de manière cohérente sur tous les noeuds au démarrage. Alors que certains paramètres peuvent être modifiés après l'initialisation d'une chaîne, d'autres doivent rester fixes une fois qu'ils ont servi à initialiser la chaîne.

### Opérations de base en ligne de commande

Ce cours illustre les opérations à l'aide du programme elements-cli pour effectuer des appels RPC vers un ou plusieurs noeuds Elements depuis une session de terminal. Pour rendre les commandes plus concises et lisibles, les exemples utilisent des alias comme raccourci typographique. Lorsque vous rencontrez des commandes utilisant e1-dae et e1-cli, ces alias se développent en réalité en commandes complètes qui précisent le chemin vers les exécutables Elements et incluent un paramètre datadir pointant vers le répertoire de configuration et de données approprié.

Le paramètre datadir indique au daemon comme au client où trouver leurs fichiers de configuration et, pour le daemon en particulier, où stocker sa copie de la blockchain. Comme le daemon et le client partagent un fichier de configuration, le client peut effectuer des appels RPC vers le daemon lorsqu'ils font référence au même datadir. En lançant le daemon avec différentes valeurs de datadir, vous pouvez démarrer plusieurs instances d'Elements sur une même machine, chacune conservant sa propre copie de la blockchain et ses propres paramètres de configuration. Le cours utilise e2-dae et e2-cli pour désigner une seconde instance dotée de son propre répertoire de données, ce qui permet de démontrer des opérations multi-noeuds telles que l'échange d'actifs entre noeuds, l'émission de nouveaux actifs, ainsi que l'exploration du blinding et des transactions confidentielles sur un réseau local.

## Tutoriel RPC, extensions RPC
<chapterId>64b2d7f1-0170-4cf4-a9b9-eeb3de330de6</chapterId>

**No video: TBD**

# Transactions confidentielles et actifs émis
<partId>458b7043-797c-49df-8618-78250849e7fb</partId>

## Création de transactions confidentielles
<chapterId>1ebf9044-f3ba-49db-9a7c-db01335dd94f</chapterId>

![video](https://www.youtube.com/watch?v=-by2xBtXQeE&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=5)

### Les transactions confidentielles dans Elements

Chaque actif de la blockchain Elements bénéficie par défaut des transactions confidentielles, ce qui offre une puissante surcouche de confidentialité qui le distingue de nombreuses autres implémentations de blockchain. Cette section explique comment fonctionnent les transactions confidentielles, en se concentrant sur la création d'adresses confidentielles, sur le mécanisme de blinding qui protège les détails de la transaction, et sur le processus permettant de révéler sélectivement les informations d'une transaction lorsque c'est nécessaire. Pour suivre ces concepts en pratique, vous aurez besoin de deux noeuds Elements en fonctionnement, généralement désignés par les alias E1 CLI et E2 CLI afin de communiquer avec chacun des noeuds respectifs.

Le principe fondamental des transactions confidentielles est que les montants et les types d'actifs d'une transaction restent cachés aux parties qui n'y participent pas. Cette fonctionnalité de confidentialité opère automatiquement lorsque l'on utilise des adresses confidentielles, qu'Elements génère par défaut pour toutes les nouvelles adresses. Le système y parvient grâce aux clés de blinding, qui chiffrent les détails sensibles de la transaction tout en permettant au réseau de vérifier que les transactions sont légitimes et qu'aucun actif n'est créé ou détruit de manière indue.

### Création d'adresses confidentielles

Lorsque vous générez une nouvelle adresse avec un noeud Elements, l'adresse est confidentielle par défaut. Vous pouvez en créer une avec la commande get new address depuis votre Elements CLI. Ces adresses confidentielles sont immédiatement reconnaissables car elles commencent par le préfixe « EL1 », qui indique visuellement leur nature confidentielle. Vous remarquerez également que les adresses confidentielles sont nettement plus longues que les adresses de blockchain standard, et cette longueur supplémentaire a une raison d'être importante.

L'examen d'une adresse confidentielle avec la commande get address info révèle plusieurs propriétés importantes. Le résultat comprend une propriété de clé confidentielle, qui confirme qu'il s'agit bien d'une adresse confidentielle. Cette clé confidentielle est en réalité une clé de blinding publique intégrée à l'adresse elle-même, ce qui explique pourquoi les adresses confidentielles sont beaucoup plus longues que leurs équivalentes non confidentielles. Les informations de l'adresse indiquent aussi une adresse non confidentielle associée, que vous utiliseriez si vous souhaitiez précisément effectuer des transactions non confidentielles dans Elements. Cette adresse non confidentielle possède un préfixe différent, ce qui permet de distinguer facilement les deux types.

### Comment le blinding protège les détails d'une transaction

Pour comprendre comment les transactions confidentielles protègent l'information, imaginons un scénario où un noeud envoie des fonds à lui-même et où un autre noeud tente de consulter cette transaction. Lorsque le noeud émetteur examine sa propre transaction avec la commande getTransaction, il en voit clairement tous les détails, y compris le montant exact envoyé et reçu, l'identifiant de l'actif, ainsi que des propriétés spéciales appelées amountBlinder et assetBlinder. Ces valeurs de blinding sont précisément ce qui masque les détails de la transaction aux autres noeuds qui n'y ont pas participé.

Lorsqu'un autre noeud tente de consulter la même transaction, les résultats sont radicalement différents. Avec les commandes getRawTransaction et decodeRawTransaction, le noeud observateur peut constater qu'une transaction a eu lieu, mais les valeurs réelles n'apparaissent que sous forme de plages et non de montants précis. Au lieu de voir l'identifiant de l'actif, le noeud ne voit qu'un commitment d'actif. Cela signifie que, bien que la transaction soit visible sur la blockchain, ses détails significatifs restent protégés. La seule exception est l'output des frais, qui reste non confidentiel puisque les frais de réseau doivent être vérifiables par tous les participants.

Ce qui rend ce mécanisme de confidentialité particulièrement robuste, c'est que l'importation de la clé privée seule ne révèle pas les informations confidentielles. Même après avoir importé la clé privée du noeud émetteur dans le portefeuille du noeud observateur, les montants de la transaction apparaissent toujours comme des zéros et les valeurs restent affichées sous forme de plages. Cela démontre que la possession de la clé privée et la visibilité des transactions sont deux questions distinctes dans Elements. La clé privée contrôle le pouvoir de dépense, tandis que la clé de blinding contrôle la visibilité de l'information.

### Déblinder des transactions avec des clés de blinding

Pour révéler les détails d'une transaction confidentielle à une partie précise, vous devez partager la clé de blinding associée à l'adresse. La commande DumpBlindingKey exporte cette clé depuis le noeud qui possède l'adresse. Une fois exportée, la clé de blinding peut être importée dans un autre noeud avec la commande ImportBlindingKey, qui requiert à la fois l'adresse et la clé de blinding correspondante comme paramètres.

Après l'importation de la clé de blinding, l'exécution de la commande getTransaction produit des résultats totalement différents. Le montant auparavant masqué s'affiche désormais correctement et indique la valeur exacte transigée. L'identifiant de l'actif devient visible dans les détails de la transaction, et toutes les informations qui étaient disponibles pour la partie à l'origine de la transaction sont maintenant accessibles au noeud qui a reçu la clé de blinding. Ce mécanisme de divulgation sélective a des applications pratiques importantes, comme la communication des détails d'une transaction à des auditeurs qui doivent vérifier les montants et les types d'actifs détenus par une partie sans exposer ces informations à l'ensemble du réseau.

La fonctionnalité de transactions confidentielles prend également en charge les range proofs, qui permettent à une partie de prouver qu'un montant d'actif se situe dans une certaine plage sans révéler le montant exact. Cette capacité permet des scénarios de conformité et de vérification où des valeurs approximatives suffisent, en préservant la confidentialité tout en satisfaisant des exigences réglementaires ou commerciales. Rappelez-vous que, si les transactions confidentielles sont activées par défaut lors de la génération de nouvelles adresses, elles restent facultatives, ce qui laisse aux utilisateurs la flexibilité d'équilibrer confidentialité et transparence dans leurs opérations sur la blockchain.

## Émettre, étiqueter et envoyer des actifs
<chapterId>b89e1a2c-b1f4-473c-b371-2dcfe842260c</chapterId>

![video](https://www.youtube.com/watch?v=XnY4WZUNSs4&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=6)


### L'émission d'actifs dans Elements

L'une des fonctionnalités les plus puissantes de la plateforme Elements est la possibilité d'émettre vos propres actifs personnalisés sur la blockchain. Cette capacité ouvre de nombreuses possibilités : créer des jetons, des titres numériques ou tout autre type d'actif numérique pouvant être suivi et transféré sur un réseau blockchain. Dans ce chapitre, vous apprendrez le flux de travail complet pour émettre votre propre actif, lui attribuer des labels significatifs, informer les autres noeuds du réseau de votre émission, et transférer des parts de votre actif à d'autres participants.

Pour mettre ces concepts en pratique, vous avez besoin d'accéder à deux noeuds Elements, que nous appellerons E1 et E2. Ces noeuds fonctionnent sur le même réseau local et restent connectés l'un à l'autre, ce qui signifie qu'ils partagent les mêmes transactions dans leur mempool et auront des blockchains identiques une fois les transactions confirmées. Bien que les deux noeuds puissent s'exécuter sur la même machine à des fins de test, chaque noeud gère sa propre copie locale des données de la blockchain. La cohérence entre eux découle du respect des mêmes règles de protocole et de leur consensus sur l'historique des transactions.

### Consulter les émissions existantes et créer de nouveaux actifs

Avant d'émettre un nouvel actif, il est utile d'examiner l'état actuel des émissions d'actifs sur le réseau. La commande `listissuances` fournit une vue de toutes les émissions dont un noeud donné a connaissance. Lorsque vous exécutez cette commande sur E1 et sur E2, vous verrez généralement le même historique d'émissions, y compris l'émission initiale de bitcoin configurée lors de la mise en place du réseau. Chaque actif du réseau est identifié par une chaîne hexadécimale unique, et l'actif bitcoin par défaut reçoit automatiquement le label « bitcoin » par commodité.

Pour émettre votre propre actif, vous utilisez la commande `issueasset` avec plusieurs paramètres importants. Le premier paramètre indique la quantité d'actif à créer, par exemple 100 unités. Le deuxième paramètre détermine combien de jetons de réémission générer ; ce sont des jetons spéciaux qui donnent la possibilité de créer ultérieurement des unités supplémentaires de l'actif. Le troisième paramètre indique si l'émission doit être blindée (blinded) ou non. Le définir à false crée une émission non blindée, ce qui permet aux autres noeuds de voir les montants émis dès qu'ils ont connaissance de la transaction. Après l'exécution de la commande, vous recevez des données de confirmation comprenant l'identifiant de la transaction, l'identifiant hexadécimal unique de votre nouvel actif et la valeur hexadécimale des éventuels jetons de réémission créés.

La transaction d'émission reste d'abord dans la mempool et doit être confirmée par la génération d'un bloc. Une fois confirmée, l'exécution de `listissuances` à nouveau affichera votre nouvel actif aux côtés de ceux qui existaient déjà. Vous remarquerez que votre nouvel actif affiche son identifiant hexadécimal mais n'a pas de label lisible par un humain, contrairement à l'actif Bitcoin par défaut.

### Faire connaître votre émission aux autres noeuds

Un aspect intéressant d'Elements est que la connaissance d'une émission d'actif ne se propage pas automatiquement à tous les noeuds, contrairement aux confirmations de transactions. Après avoir confirmé votre émission sur E1, si vous consultez les émissions visibles par E2, il se peut que E2 ne voie que celles dont il avait déjà connaissance. Cela montre qu'E2 n'est pas informé automatiquement de la nouvelle émission d'actif créée par E1, même si la transaction sous-jacente a été confirmée sur la blockchain partagée.

Il est utile de noter qu'E1 peut tout à fait envoyer une partie du nouvel actif à E2 sans qu'E2 ait connaissance de l'émission d'origine. L'actif apparaîtrait comme un solde disponible dans le portefeuille d'E2 et fonctionnerait correctement pour les transferts et les autres opérations. Cependant, si vous voulez qu'E2 voie les détails réels de l'émission, y compris le montant émis à l'origine, vous devez importer l'adresse concernée dans E2 en tant qu'adresse surveillée. Pour cela, vous récupérez les informations de la transaction depuis E1 avec la commande `gettransaction` et l'identifiant de la transaction d'émission, vous identifiez l'adresse de l'output correspondant à l'émission de l'actif, puis vous utilisez la commande `importaddress` sur E2 pour ajouter cette adresse. Une fois ce processus terminé, E2 pourra voir l'émission dans le résultat de `listissuances`, y compris le montant émis, à condition que l'émission n'ait pas été blindée.

### Travailler avec les labels d'actifs

Les labels d'actifs offrent un moyen pratique de référencer des actifs sans avoir à utiliser leurs identifiants hexadécimaux complets. Pour attribuer un label à un actif, vous devez redémarrer le noeud Elements avec la configuration appropriée. Cela peut se faire en fournissant l'argument `assetdir` au lancement du noeud, en indiquant l'identifiant hexadécimal de l'actif suivi de deux-points et du nom de label souhaité. Vous pouvez aussi configurer les labels dans le fichier elements.conf afin qu'ils persistent après les redémarrages.

Un point essentiel à comprendre est que les labels d'actifs sont entièrement locaux à chaque noeud. Lorsque vous attribuez un label comme « jamestoken » sur E1, ce label n'existe que dans la configuration d'E1. E2 peut attribuer un label complètement différent, comme « strangetoken », au même identifiant hexadécimal d'actif, et les deux labels fonctionneront correctement sur leurs noeuds respectifs. Cette nature locale des labels signifie que les noeuds peuvent personnaliser leur usage sans affecter les autres participants du réseau.

L'intérêt pratique des labels apparaît lors de l'exécution de transactions. Au lieu de copier-coller de longs identifiants hexadécimaux d'actifs, vous pouvez simplement désigner l'actif par son label dans des commandes comme `sendtoaddress`. Lorsque vous envoyez des actifs depuis E1, vous utilisez le label qu'E1 reconnaît, quel que soit le label qu'E2 a pu attribuer au même actif. Après avoir généré un bloc pour confirmer la transaction, vous pouvez vérifier le transfert en consultant les informations du portefeuille sur le noeud destinataire, où l'actif apparaîtra sous le label que ce noeud lui a attribué. Ce système de labels simplifie considérablement les opérations quotidiennes lorsque vous travaillez avec plusieurs actifs personnalisés sur un réseau Elements.

## Réémettre des actifs, détruire des montants
<chapterId>e230bdc7-8c6b-4fad-8f7c-e07f4ee30f58</chapterId>

![video](https://www.youtube.com/watch?v=5em79YHtYk0&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=7)


### Réémission d'actifs dans Elements

L'une des fonctionnalités les plus puissantes de la plateforme Elements est la possibilité d'émettre vos propres actifs personnalisés sur la blockchain. Cependant, l'émission initiale n'est que le début de ce que vous pouvez faire avec ces actifs. Cette section explique comment réémettre des quantités supplémentaires d'un actif déjà créé, ainsi que comment détruire une partie d'un actif émis lorsque c'est nécessaire. Ces capacités offrent une flexibilité essentielle pour gérer des offres de jetons dans des applications réelles.

Lorsque vous créez davantage d'un actif existant, peu importe quel noeud a émis l'actif à l'origine. Ce qui compte, c'est que le noeud qui tente la réémission possède ce que l'on appelle couramment le jeton de réémission de l'actif. Ce jeton agit comme un mécanisme de permission, accordant à son détenteur l'autorité de créer des unités supplémentaires de l'actif associé. Tout au long de cette section, vous apprendrez à créer un jeton de réémission lors de l'émission initiale d'un actif, à utiliser ce jeton pour réémettre des quantités supplémentaires, et à transférer le jeton de réémission à d'autres noeuds afin qu'ils puissent eux aussi participer aux opérations de réémission.

### Création d'actifs avec des jetons de réémission

Pour émettre un nouvel actif avec son jeton de réémission, vous utilisez la commande issue asset avec des paramètres spécifiques. La commande prend trois arguments principaux : la quantité d'actif à créer, le nombre de jetons de réémission à générer, et si l'émission doit être blindée ou non. Par exemple, émettre 100 unités d'un nouvel actif avec un jeton de réémission dans un format non blindé reviendrait à définir le premier argument à 100, le deuxième à 1 et le troisième à false. L'option non blindée simplifie le processus à des fins d'apprentissage, même si les émissions blindées offrent une meilleure confidentialité en environnement de production.

Après l'exécution de la commande d'émission, le système renvoie des informations importantes, dont l'identifiant de l'actif et l'identifiant de la transaction. L'identifiant de l'actif identifie de manière unique votre nouvel actif sur la blockchain, tandis que l'identifiant de la transaction renvoie à la transaction d'émission précise. Ces deux informations s'avèrent utiles pour les opérations suivantes, en particulier lors de réémissions depuis différents noeuds. Une fois la transaction d'émission confirmée par la génération d'un bloc, vous pouvez examiner les détails de la transaction pour voir les outputs créés, y compris le montant de l'actif et le jeton de réémission en tant qu'outputs distincts.

### Travailler avec les jetons de réémission

Le jeton de réémission fonctionne comme un actif de permission spécial qui contrôle qui peut créer des unités supplémentaires de l'actif associé. Lorsque vous consultez les informations du portefeuille après une émission, vous verrez le jeton de réémission listé comme un actif distinct, aux côtés de votre actif nouvellement créé et des soldes existants. Seuls les portefeuilles détenant un jeton de réémission peuvent exécuter avec succès la commande reissue asset pour cet actif précis. Tenter de réémettre sans détenir le jeton produit une erreur indiquant qu'aucun jeton de réémission n'est disponible dans le portefeuille.

Pour réémettre des quantités supplémentaires d'un actif, vous utilisez la commande reissue asset avec l'identifiant de l'actif et le montant souhaité. Par exemple, réémettre 100 unités supplémentaires d'un actif fait passer l'offre de 100 à 200 après confirmation. La commande list issuances révèle l'historique complet des émissions, en distinguant les émissions d'origine des réémissions grâce au champ IsReissuance. Les émissions d'origine affichent ce champ à false, tandis que les réémissions suivantes l'affichent à true.

Une caractéristique particulièrement importante des tokens de réémission est qu'ils peuvent être transférés et subdivisés comme n'importe quel autre actif dans Elements. Vous n'avez pas besoin d'envoyer un token de réémission entier pour accorder des permissions de réémission à une autre partie. N'importe quel montant fractionnaire suffit pour activer les capacités de réémission. Cela signifie que vous pourriez envoyer 0,1 token de réémission à un autre noeud, et que ce noeud obtiendrait l'autorité complète pour réémettre n'importe quel montant de l'actif associé. Le processus de transfert utilise la commande standard send to address, en indiquant l'adresse du destinataire, le montant à envoyer et l'ID d'actif du token de réémission.

### Détruire des montants d'actifs

Au-delà de la réémission, Elements permet également de détruire des montants d'un actif grâce à la commande destroy amount. Contrairement à la réémission, la destruction n'est pas régie par le token de réémission. Tout détenteur d'un actif peut détruire une partie de ses propres avoirs sans avoir besoin de permissions particulières. Cette capacité s'avère utile dans divers scénarios, tels que les burns de tokens, les mécanismes de réduction de l'offre ou la correction d'erreurs d'émission.

Pour détruire un montant d'actif, vous indiquez l'ID de l'actif et la quantité à détruire. Après Confirmation, le solde du portefeuille reflète la réduction. Par exemple, détruire 100 unités d'un solde de 500 en laisse 400. Cette opération est irréversible : il convient donc de bien réfléchir avant d'exécuter toute commande de destruction.

Compte tenu du pouvoir que représentent les tokens de réémission, en contrôler l'accès devient d'une importance cruciale dans tout déploiement de réseau. Quiconque détient un token de réémission peut gonfler l'offre de l'actif associé sans limite. Par conséquent, des mesures de sécurité appropriées et des politiques de gouvernance autour de la distribution des tokens de réémission sont des considérations essentielles lors de la conception de systèmes basés sur des actifs sur Elements.

# Créer un réseau Elements
<partId>5a521cc2-f721-4d2e-a51b-1acb35dc4dd4</partId>

## Production de blocs, signature par les noeuds, signatures
<chapterId>da8a5e71-6032-45f1-985f-e8c630ba6d29</chapterId>

![video](https://www.youtube.com/watch?v=kxWX91fCnus&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=8)

### Signature fédérée des blocs dans Elements

La blockchain Elements adopte une approche fondamentalement différente de la création de blocs par rapport à Bitcoin. Plutôt que de s'appuyer sur le mécanisme de Consensus de la preuve de travail, très coûteux en calcul, Elements emploie une fédération solide de signataires désignés appelés signataires de blocs. Ces participants de confiance signent et créent les blocs de manière fiable et ponctuelle, éliminant ainsi la latence des transactions qui caractérise le minage en preuve de travail. Cette approche fédérée supprime les grandes variations du temps de bloc inhérentes au minage traditionnel, tout en maintenant la sécurité du réseau sans introduire d'exigence de confiance envers un tiers.

Dans les tutoriels précédents de cette série, la commande generate a été utilisée pour créer des blocs, ce qui contourne entièrement le modèle de signature des blocs par commodité pour le développement et les tests. Cependant, comprendre le modèle de signature fédérée est essentiel pour déployer des réseaux Elements en production. Cette section explique comment configurer des noeuds Elements pour prendre en charge la signature fédérée, en mettant en oeuvre une exigence de création de blocs multisignature 2-sur-2 où les deux signataires désignés doivent approuver chaque nouveau bloc.

### La configuration du Script de signature des blocs

Le modèle de signature fédérée est contrôlé par le paramètre signBlockScript, qui peut être indiqué dans le fichier de configuration d'Elements ou transmis directement au noeud au démarrage. Ce paramètre définit les conditions cryptographiques à satisfaire pour qu'un bloc soit considéré comme valide. Point important : ce Script fait partie des règles de consensus du réseau et doit être établi à l'initialisation de la chaîne. Vous ne pouvez pas ajouter ni modifier ce Script sur une chaîne déjà existante, ce qui signifie que tout changement exige d'effacer les données existantes de la blockchain et de repartir de zéro avec la nouvelle configuration.

Pour construire le Script requis, vous devez d'abord générer des adresses sur chaque noeud participant et en extraire les clés publiques. L'utilisation du RPC getaddressinfo sur l'adresse de chaque noeud révèle la clé publique associée, tandis que le RPC dumpprivkey récupère la clé privée nécessaire aux opérations de signature ultérieures. Ces composants cryptographiques constituent la base de l'arrangement multisignature. Une fois les clés publiques des deux noeuds rassemblées, la commande createmultisig construit un Script Redeem précisant que deux signatures sont requises parmi les deux clés publiques fournies.

Avant de démarrer la chaîne avec la signature fédérée activée, assurez-vous que le paramètre con_max_block_sig_size est correctement défini dans le fichier elements.conf de chaque noeud. Une valeur de 2000 permet d'accueillir les données de signature plus volumineuses requises pour les blocs multisignature. Sans ce paramètre, les signatures combinées peuvent dépasser la limite de taille par défaut, ce qui entraîne le rejet des blocs comme invalides malgré des signatures correctes.

### Initialisation de la chaîne et importation des clés

Après avoir généré le Script Redeem, les données existantes de la Blockchain et du portefeuille doivent être effacées pour repartir de zéro avec les nouvelles règles de consensus. Arrêtez les deux noeuds avec le RPC stop, puis supprimez le répertoire elementsregtest du répertoire de données de chaque noeud. Cela supprime efficacement tout l'état précédent de la Blockchain tout en préservant le Script Redeem que vous avez généré plus tôt.

Lors du redémarrage des noeuds, passez l'argument signblockscript avec votre Script Redeem multisignature 2-sur-2. Incluez en outre le paramètre evbparams réglé sur "dynafed:0:::" afin de désactiver les Dynamic Federations, qui compliqueraient sinon le processus de création de blocs pour ce tutoriel. Les deux noeuds doivent être démarrés avec des paramètres identiques afin de partager les mêmes règles de consensus. Une fois qu'ils fonctionnent, créez de nouveaux portefeuilles sur chaque noeud, puisque les anciennes données de portefeuille ont été supprimées avec la blockchain.

Une fois la nouvelle chaîne initialisée, tenter d'utiliser la commande generate standard échouera et renverra null pour le champ blocks. Cela confirme que les règles de signature fédérée sont bien appliquées. Avant de procéder à la création de blocs, importez les clés privées précédemment sauvegardées dans chaque noeud à l'aide du RPC importprivkey. Cette étape est nécessaire car les nouveaux portefeuilles n'ont aucune connaissance des clés générées avant la réinitialisation de la chaîne, et ces clés sont requises pour signer les blocs.

### Création et soumission de blocs signés

Le processus de création de blocs sous signature fédérée comprend plusieurs étapes distinctes. D'abord, utilisez le RPC getnewblockhex pour créer un bloc proposé. Cette commande génère un bloc candidat mais ne le soumet pas au réseau. L'exécution de getblockcount confirme que la hauteur de la chaîne reste inchangée après cette opération. Tenter de soumettre ce bloc non signé avec submitblock produit l'erreur "block proof invalid", ce qui démontre que les règles de consensus imposent activement les exigences de signature.

Chaque noeud doit signer le bloc proposé à l'aide du RPC signblock, avec le bloc en hexadécimal comme entrée. Celui-ci renvoie un objet JSON contenant la clé publique utilisée pour la signature et la signature correspondante. Vérifiez que la clé publique renvoyée correspond à celle extraite à l'origine de l'adresse de ce noeud, afin de vous assurer que la bonne clé est utilisée. Répétez ce processus de signature sur le second noeud pour obtenir les deux signatures requises.

Le RPC combineblocksigs fusionne les signatures individuelles en un seul bloc signé. Cette commande prend le bloc original en hexadécimal et une liste de paires clé publique/signature provenant des deux noeuds. La sortie comprend un nouvel hexadécimal représentant le bloc entièrement signé et un champ complete indiquant si toutes les signatures requises sont présentes. Si complete vaut false, revoyez le paramètre de configuration con_max_block_sig_size, car des limites de taille insuffisantes sont une cause fréquente de rejet des signatures.

Enfin, soumettez le bloc signé en hexadécimal à l'aide du RPC submitblock. Une soumission réussie ne renvoie aucune erreur, et l'exécution de getblockcount sur les deux noeuds doit montrer que la hauteur de la chaîne a augmenté de un. Les deux noeuds valident le bloc indépendamment, vérifient que les signatures satisfont le seuil du Script Redeem et ajoutent le bloc à leur copie locale de la blockchain. Ce processus montre comment une fédération crée des blocs de manière collaborative par signature cryptographique plutôt que par minage concurrentiel, ce qui permet des temps de bloc rapides et prévisibles tout en maintenant une validation décentralisée entre les participants du réseau.

## Fedpegscript, initialisation d'une nouvelle chaîne, transferts de la mainchain vers la Sidechain et réclamations
<chapterId>74920e01-f371-4799-a4e0-bcc9cb4d98c3</chapterId>

![video](https://www.youtube.com/watch?v=egYzj4N8CB8&list=PLbgdHszjwqsZ7gtielvu3H7iSMViE7xKl&index=9)

### Elements comme Sidechain

Elements est une plateforme de Blockchain open source et polyvalente qui peut fonctionner de manière indépendante ou être arrimée à une Blockchain existante telle que Bitcoin. Lorsque Elements est connecté à une autre Blockchain via ce mécanisme d'arrimage, il fonctionne comme une Sidechain. L'Objectif fondamental des sidechains est de permettre le transfert bidirectionnel d'actifs entre les chaînes, afin que les utilisateurs puissent déplacer de la valeur d'une Blockchain à une autre, puis revenir en arrière. Mettre en oeuvre Elements comme Sidechain offre un moyen puissant de contourner certaines limitations inhérentes à la mainchain tout en conservant un degré important de la sécurité que procure le fait que les actifs soient en fin de compte sécurisés sur la mainchain.

L'une des caractéristiques architecturales les plus importantes de cette relation est son caractère asymétrique. Alors qu'une sidechain connaît parfaitement la mainchain et tout son historique de transactions, la mainchain n'a absolument aucune connaissance de la sidechain, et n'en a pas besoin pour fonctionner. Cette conception permet aux sidechains d'innover librement, sans les restrictions ni les délais généralement associés aux propositions d'amélioration du protocole de la mainchain. Plutôt que de chercher à modifier directement la mainchain, étendre ses fonctionnalités via une sidechain lui permet de rester sécurisée et spécialisée, et de fournir une base stable qui sous-tend le bon fonctionnement de la sidechain. En étendant les fonctionnalités de Bitcoin et en s'appuyant sur son modèle de sécurité sous-jacent, une sidechain basée sur Elements peut offrir de nouvelles capacités jusqu'alors indisponibles pour les utilisateurs de la mainchain. Un exemple marquant de cette approche en production est le Liquid Network de Blockstream.

### La configuration du script de federated peg

Pour initialiser une blockchain Elements comme sidechain, vous devez utiliser le paramètre de script de federated peg, qui peut être défini soit dans le fichier de configuration d'un noeud, soit passé en argument au démarrage. Ce script définit quels membres de la fédération solide sont autorisés à effectuer les fonctions de peg-in et de peg-out. Les fonctionnaires chargés de ces opérations sont appelés watchmen, car ils surveillent en permanence la mainchain et la sidechain à la recherche de transactions de peg-in et de peg-out valides, et agissent dès qu'une transaction valide est détectée.

Il est essentiel de comprendre la terminologie pour travailler avec les federated pegs. Le peg-out désigne le déplacement d'actifs arrimés de la sidechain vers la mainchain, tandis que le peg-in consiste à déplacer des actifs de la mainchain vers la sidechain. Lorsque des actifs entrent dans la sidechain, les fonds sont en réalité verrouillés dans une adresse multisignature sur la mainchain, et un montant correspondant de l'actif est créé sur la sidechain Elements. À l'inverse, lorsque des actifs quittent la sidechain, ils sont détruits sur la chaîne Elements, et le montant correspondant est libéré des fonds verrouillés détenus sur la mainchain. Pour être autorisés à effectuer ces fonctions, les fonctionnaires doivent prouver qu'ils possèdent les clés publiques spécifiées dans le script de federated peg, en utilisant leurs clés privées correspondantes.

La création d'un script de federated peg exige que chaque noeud participant génère une clé publique, les clés privées associées étant conservées en sécurité pour un usage ultérieur. Comme le script de federated peg fait partie des règles de consensus d'une sidechain, il ne peut pas être appliqué après coup à une blockchain existante non arrimée. Cela signifie que toutes les données de chaîne existantes doivent être effacées avant d'initialiser une nouvelle chaîne avec le script de federated peg. Le script lui-même est généralement structuré comme une exigence de multisignature, précisant combien de signatures, et provenant de quelles clés, sont nécessaires pour autoriser les opérations de peg. Pour une configuration à deux noeuds, il s'agirait d'un script multisignature 2-sur-2 exigeant les signatures des deux noeuds participants.

### L'exécution du processus de peg-in

Avant que toute opération de peg puisse avoir lieu, les blocs doivent avoir atteint leur maturité sur les deux chaînes. Cette exigence de maturité protège contre les réorganisations de blocs sur la mainchain, qui pourraient sinon conduire à une inflation de l'offre d'actifs arrimés au sein de la sidechain. L'objectif est de s'assurer que les blocs de la mainchain sont suffisamment finalisés avant d'accepter des transactions de peg, afin d'éviter les situations où une réorganisation supprimerait une transaction de peg de la mainchain alors que les actifs correspondants ont déjà été émis sur la sidechain. Pour Bitcoin, cela exige généralement au moins 101 blocs avant que les opérations de peg puissent se poursuivre.

Le processus de peg-in commence par la génération d'une adresse spéciale à l'aide de la commande getPeginAddress. Cette commande crée à la fois une adresse de la mainchain et un script qui doit être satisfait pour réclamer les fonds du peg-in sur la sidechain. L'adresse de la mainchain est une adresse pay-to-script-hash utilisée par les fonctionnaires qui remplissent le rôle de watchmen. Il est important de noter que les adresses de peg-in ne sont pas conçues pour un usage à long terme et ne doivent pas être réutilisées : le délai entre la génération d'une adresse de peg-in et sa réclamation doit donc être réduit au minimum. Comme getPeginAddress ajoute un nouveau secret au portefeuille du noeud appelant, des procédures de sauvegarde appropriées pour les fichiers de portefeuille doivent faire partie de votre processus de gestion de noeud.

Après avoir généré l'adresse de peg-in, des bitcoins sont envoyés de la mainchain vers cette adresse. Une fois la transaction confirmée et enfouie sous un nombre suffisant de blocs (généralement 101), le peg-in peut être réclamé sur la sidechain à l'aide de la RPC claimPegin. Cette commande nécessite deux informations : la transaction Bitcoin brute contenant le peg-in et une preuve d'output de transaction. Une fois la transaction de réclamation confirmée sur la sidechain par la génération d'un nouveau bloc, les fonds arrimés deviennent disponibles dans le portefeuille du noeud qui les a réclamés.

### Le processus de peg-out

Le processus de peg-out suit un schéma similaire à celui du peg-in, mais fonctionne en sens inverse. Il commence par la génération, sur la mainchain, d'une adresse Bitcoin qui recevra les fonds du peg-out. Sur la sidechain Elements, la commande sendToMainChain est utilisée, en spécifiant l'adresse Bitcoin de destination et le montant à transférer. Après la génération d'un bloc pour confirmer cette transaction sur la sidechain, le solde diminue en conséquence. La dernière étape, qui se déroule du côté de la mainchain, consiste à réclamer ces fonds une fois que la transaction de la sidechain a été correctement validée par la fédération.

Grâce à ce flux de travail complet, Elements démontre sa capacité à servir de plateforme de sidechain pleinement fonctionnelle. Le processus comprend la génération d'un script de federated peg, l'initialisation d'une nouvelle chaîne qui utilise ce script comme paramètre de consensus du réseau, l'envoi de fonds de la mainchain vers la sidechain, la réclamation de ces fonds au sein de la sidechain Elements, puis le lancement du retour des fonds vers la mainchain. Cette capacité de transfert bidirectionnel d'actifs, combinée à la sécurité héritée de la mainchain et à la flexibilité permettant d'implémenter de nouvelles fonctionnalités sur la sidechain, fait d'Elements un outil puissant pour étendre les fonctionnalités de la blockchain tout en conservant de solides garanties de sécurité.

## Elements en tant que blockchain autonome : paramètres de démarrage, actif par défaut, token de réémission
<chapterId>5ae2065a-ce4f-438f-9e79-b21e83b2f46b</chapterId>

![video](https://www.youtube.com/watch?v=u-3rV7DGtD0)

### Exécuter Elements en tant que blockchain autonome

Dans la section précédente, nous avons vu comment exécuter Elements comme sidechain connectée à Bitcoin. Cette section adopte une approche différente en montrant comment faire fonctionner Elements comme une blockchain totalement indépendante, sans aucun lien ni aucune référence à Bitcoin. Cette configuration autonome est particulièrement utile lorsque vous souhaitez tirer parti des puissantes fonctionnalités d'Elements, telles que l'émission native d'actifs et les transactions confidentielles, sans avoir besoin d'une quelconque connexion au réseau bitcoin.

Le processus comprend plusieurs étapes clés que nous allons parcourir de façon méthodique. Tout d'abord, nous allons initialiser une nouvelle blockchain Elements avec un actif par défaut que nous nommerons « NewAsset ». Lors de cette initialisation, nous indiquerons qu'un million d'unités de NewAsset doivent être créées, ainsi que deux jetons de réémission qui nous permettront de créer des unités supplémentaires par la suite. Comme ces pièces initiales sont créées sous forme de sorties « dépensables par n'importe qui », nous les réclamerons ensuite vers un portefeuille précis. Enfin, nous démontrerons l'ensemble des fonctionnalités en envoyant des actifs entre les noeuds et en réémettant des jetons supplémentaires depuis les deux noeuds du réseau.

### Initialisation d'un réseau autonome

Pour initialiser un réseau Elements fonctionnant comme une blockchain autonome, chaque noeud doit être démarré avec des paramètres spécifiques qui configurent son fonctionnement indépendant. Ces paramètres remplissent deux objectifs principaux : ils indiquent au noeud de ne pas valider les pegins provenant d'une autre blockchain, et ils définissent les caractéristiques de l'actif par défaut du réseau, notamment son nom et l'offre initiale à créer.

La configuration peut être appliquée soit via le fichier elements.conf, soit en passant des arguments directement en ligne de commande. Les arguments de la ligne de commande remplacent toutes les valeurs indiquées dans le fichier de configuration, ce qui offre de la flexibilité pour tester différentes configurations. Pour notre installation autonome, nous devons définir le paramètre validatePegin à zéro, ce qui indique à Elements de ne plus consulter une chaîne Bitcoin pour valider les peg-ins. Nous définissons ensuite le nom de l'actif ancré par défaut sur « NewAsset » afin de donner à notre jeton natif un label reconnaissable.

Lorsque l'on précise l'offre initiale, il est important de comprendre qu'Elements suit la convention de Bitcoin consistant à exprimer les valeurs dans la plus petite unité, comme Bitcoin utilise les satoshis. Puisqu'un bitcoin équivaut à cent millions de satoshis, toutes les valeurs dans Elements sont exprimées avec huit décimales. Par conséquent, pour créer un million d'unités de NewAsset, nous devons indiquer la valeur d'un million suivi de huit zéros. De même, pour créer deux jetons de réémission, nous l'exprimons par deux suivi de huit zéros. Les deux noeuds de notre réseau doivent être démarrés avec des paramètres identiques afin de garantir qu'ils reconnaissent le même état de genèse et qu'ils puissent communiquer correctement.

### Réclamation des actifs initiaux et gestion des portefeuilles

Après avoir démarré les deux noeuds avec la configuration autonome, nous devons créer des portefeuilles et rescanner la blockchain avant que les pièces initiales deviennent visibles et réclamables. Le rescan est nécessaire parce que les portefeuilles ont été créés après l'initialisation de la chaîne : ils doivent donc découvrir les sorties non dépensées existantes. Une fois le rescan terminé, les deux noeuds afficheront les mêmes soldes dans les informations de leur portefeuille : un million de NewAsset et deux jetons de réémission. Cela s'explique par le fait que les pièces initiales sont créées sous forme de sorties dépensables par n'importe qui, ce qui signifie que n'importe quel noeud du réseau peut les réclamer.

Pour établir une propriété effective, nous devons réclamer ces actifs en les envoyant vers une adresse contrôlée par un portefeuille précis. Grâce à la commande RPC sendtoaddress, nous pouvons transférer le million de NewAsset vers une adresse générée par le premier noeud. Comme NewAsset est l'actif par défaut de cette chaîne, nous n'avons pas besoin de préciser explicitement le type d'actif dans la commande. Une même adresse peut recevoir plusieurs types d'actifs dans Elements ; nous pouvons donc la réutiliser pour réclamer également les jetons de réémission, en indiquant l'identifiant d'actif du jeton de réémission dans la commande sendtoaddress.

Après avoir généré des blocs pour confirmer ces transactions, le premier noeud devient le seul détenteur de tous les actifs initiaux. Le portefeuille du second noeud affichera des soldes nuls, ce qui confirme que les sorties dépensables par n'importe qui ont bien été réclamées. Il convient de noter que, lorsque l'on démarre une chaîne vierge, il faut généralement générer 101 blocs pour que le fonctionnement normal se déroule sans accroc, en raison des exigences de maturité des coinbase héritées de la conception de Bitcoin.

### Transfert d'actifs et réémission de jetons

Maintenant que les actifs sont correctement réclamés, nous pouvons démontrer les opérations transactionnelles standard en envoyant une partie de NewAsset et des jetons de réémission vers le second noeud. Le processus reproduit celui des transactions Bitcoin classiques, avec en plus la possibilité de préciser différents types d'actifs. Pour envoyer NewAsset, il suffit d'indiquer l'adresse de destination et le montant, puisqu'il s'agit de l'actif par défaut. Pour envoyer des jetons de réémission, nous devons ajouter l'identifiant d'actif comme paramètre supplémentaire afin d'identifier l'actif que nous transférons.

Après la confirmation de ces transferts, les deux noeuds détiennent chacun une partie des actifs. Le premier noeud conserve la majorité de NewAsset ainsi qu'un jeton de réémission, tandis que le second noeud reçoit une allocation plus modeste ainsi qu'un jeton de réémission. Vous remarquerez peut-être que les soldes sont légèrement inférieurs à ce qui était attendu en raison des frais de transaction, qui sont payés dans l'actif par défaut de cette chaîne.

Les jetons de réémission offrent une fonctionnalité puissante : la possibilité de créer des unités supplémentaires de l'actif associé. Tout noeud détenant un jeton de réémission peut créer davantage de NewAsset en appelant la commande reissueasset avec le nom de l'actif et la quantité souhaitée. Cette capacité a été rendue possible par le paramètre de jeton de réémission initial que nous avons indiqué lors de l'initialisation de la chaîne. Si ce paramètre avait été omis ou fixé à zéro, l'actif par défaut aurait eu une offre fixe, sans possibilité d'émission future. Les deux noeuds peuvent réémettre NewAsset avec succès, car chacun détient au moins un jeton de réémission, ce qui montre comment des permissions fondées sur des jetons peuvent répartir l'autorité de création monétaire entre plusieurs parties.


# Fonctionnement et sécurité du Liquid Network
<partId>9d32a87d-5451-4786-9a75-e76f5938c102</partId>

## Liquid vs Elements
<chapterId>96aaa5ae-cd19-43cf-ae29-ff5d7ffb6b40</chapterId>

**No video: TBD**

## Créer un « réseau de type Liquid » : paramètres de configuration, code des fonctionnaires, peg-in/out, clés PAK, sécurité HSM, reprise après sinistre, DynaFed
<chapterId>7168c8e4-f612-4f5b-87b9-235082187c76</chapterId>

**No video: TBD**

# Applications et outils du Liquid Network
<partId>6c1f6d87-9855-4b46-9f99-3f454fb5bd52</partId>

## Services de l'explorateur Blockstream, cas d'usage et démonstration
<chapterId>5b38e3a4-ad31-46a3-b07e-c1f003599792</chapterId>

**No video: TBD**

## Registre d'actifs, actifs AMP et non-AMP, tutoriel Blockstream AMP 3
<chapterId>12ace544-e785-461a-8416-d4abc055f50b</chapterId>

**No video: TBD**

## Blockstream ECS et services de custody
<chapterId>a699cfc9-6c3b-4c2c-9485-086976bbd3aa</chapterId>

**No video: TBD**

# Section finale
<partId>25c221a3-ce9a-4e55-8e4a-7c905a1f0fdb</partId>


## Avis et évaluations
<chapterId>a21d5257-4c91-4df8-9006-b7864419db17</chapterId>


<isCourseReview>true</isCourseReview>


## Examen final
<chapterId>14afc27a-a64f-4520-94c1-822a553a2baf</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion
<chapterId>8cb06b89-9773-4672-aca6-957c1b89fe2a</chapterId>

<isCourseConclusion>true</isCourseConclusion>
