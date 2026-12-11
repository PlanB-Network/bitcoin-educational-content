---
name: Naviguer dans votre noeud avec Terminal
goal: Plongez au cœur de votre noeud lightning avec Terminal
objectives:
  - Installer et connecter votre noeud Lightning à l'aide des outils et des commandes de Terminal.
  - Surveiller la santé de votre noeud et recevoir des recommandations concrètes d'optimisation.
  - Analyser les canaux, les transferts et les informations sur les pairs pour améliorer l'efficacité et la fiabilité du noeud.
  - Interpréter les rapports de liquidités et de comptabilité pour mieux décider.
---

# Un voyage au cœur de votre noeud Lightning

Naviguer dans votre noeud avec Terminal est un voyage complet pour gérer, optimiser et comprendre votre noeud Bitcoin Lightning grâce à la puissance de la ligne de commande.
De l'installation à la gestion avancée de plusieurs noeuds, ce cours vous donne les compétences pratiques et les connaissances théoriques nécessaires pour exploiter votre installation Lightning comme un professionnel. Vous explorerez des outils clés tels que Lightning Terminal (LND, Loop, Pool et Faraday) et apprendrez à analyser la santé de votre noeud, ses liquidités, ses frais et ses interactions avec le réseau directement depuis le terminal.

À la fin, vous comprendrez non seulement comment maintenir et faire évoluer votre activité Lightning.

+++

# Introduction
<partId>ce73a54b-a0b4-4c27-ad29-e925cab4c173</partId>

## Aperçu du cours
<chapterId>73302182-e5fe-4325-b818-be51909b51f8</chapterId>

### Bienvenue

Bienvenue dans ce cours sur la navigation dans votre noeud Lightning avec Terminal.

Ce cours est un voyage complet pour gérer, optimiser et comprendre votre noeud Bitcoin Lightning grâce à la puissance de la ligne de commande. De l'installation à la gestion avancée de plusieurs noeuds, il vous donne les compétences pratiques et les connaissances théoriques nécessaires pour exploiter votre installation Lightning comme un professionnel, en utilisant Lightning Terminal et les outils qu'il regroupe : LND, Loop, Pool et Faraday.

Il s'adresse aux opérateurs de noeuds Lightning qui exploitent déjà leur propre noeud LND, ou souhaitent en monter un, et qui sont prêts à travailler avec des fichiers de configuration, la ligne de commande et l'interface Terminal.

### Ce que vous allez apprendre

À la fin de ce cours, vous serez capable de :

- **Installer et connecter Lightning Terminal** : exécuter LitD en mode distant à côté d'un noeud LND existant, configurer `lit.conf`, le gérer avec systemd, et y accéder en local ou à distance via Lightning Node Connect.
- **Évaluer la santé de votre noeud** : lire les six métriques du Health Check, utiliser les Recommended Channels et aligner la configuration de votre noeud sur son objectif.
- **Analyser l'activité de votre noeud** : suivre ses performances financières, ses transferts, son trafic de routage, ses canaux et ses pairs pour prendre de meilleures décisions.
- **Automatiser et optimiser les frais** : configurer Autofees et comprendre la logique, la confidentialité et la configuration qui le sous-tendent.
- **Gérer efficacement les liquidités** : ouvrir plusieurs canaux dans une seule transaction on-chain avec Batch Opens, rééquilibrer avec Loop Out, Loop In et Auto Loop, et lire le Liquidity Report.
- **Exploiter plusieurs noeuds et utilisateurs en toute sécurité** : basculer d'un noeud à l'autre grâce aux connexions multi-noeuds, et isoler les applications avec les LND Accounts.
- **Construire un noeud de zéro** : déployer Bitcoin core et LITD avec le dépôt Run LITD, de la préparation du serveur au déverrouillage automatique du portefeuille et aux services systemd.

### Programme

Le cours est organisé en trois parties :

**Partie 1, Premiers pas de l'installation de votre noeud Lightning.** Nous installons Lightning Terminal et le connectons à un noeud LND existant, puis nous explorons les contrôles de santé et les recommandations, les informations sur les transferts et les canaux, et Autofees.

**Partie 2, Gérer ses canaux et sa liquidité.** Nous abordons les connexions multi-noeuds, les ouvertures de canaux groupées, Lightning Loop et les informations sur les pairs.

**Partie 3, Dernières étapes.** Nous lisons les rapports de liquidités, configurons les LND Accounts pour partager les liquidités d'un noeud entre plusieurs applications, et construisons un noeud complet de zéro avec Run LITD.

Prêt à plonger au cœur de votre noeud Lightning ? C'est parti !

### À propos de l'auteur du cours

**[Hannah Rosenberg](https://planb.academy/professors/hannah-rosenberg)** est titulaire d'une licence en économie de l'Université de l'Illinois à Chicago (UIC). Pendant ses études, elle s'est profondément passionnée pour la monnaie, et lorsqu'elle a découvert Bitcoin en 2012, elle en est rapidement tombée amoureuse.

Après des années passées comme développeuse web avec un profil technique, Hannah a commencé à étudier et à travailler dans le domaine de la technologie des cryptomonnaies. Elle a fondé Velas Commerce et, en 2017, a commencé à enseigner la technologie crypto à l'UIC et dans diverses organisations à but non lucratif. Hannah est Developer Advocate chez Lightning Labs.

# Premiers pas de l'installation de votre noeud Lightning
<partId>d74ec352-1a5d-466d-a06d-571fc9f99937</partId>

## Installer et connecter
<chapterId>0fa71ff6-9b15-4e8b-8270-2ff7df465c11</chapterId>

![video](https://www.youtube.com/watch?v=XibPhZtNQak)

### Présentation du mode distant de Lightning Terminal
Lightning Terminal (LitD) est une pile de gestion unifiée pour les noeuds Lightning, regroupant Loop, Pool, Faraday, Taproot Assets et, en option, LND. Il peut fonctionner en **mode intégré** (livré avec LND) ou en **mode distant**, où il se connecte à une instance LND déjà en cours d'exécution. Ce chapitre se concentre sur le **mode distant**, idéal pour maintenir un noeud établi sans reconfigurer votre infrastructure.

#### Prérequis système et préparation
LitD nécessite des outils de développement à jour :
- Go 1.21+
- Node.js
Vérifier les services en cours d'exécution garantit la compatibilité : généralement, `bitcoind` et `lnd` sont actifs, tandis que `litd` n'est pas encore présent. Le mode distant nécessite `rpcmiddleware.enable=true` dans la configuration de LND, ce qui permet à LitD de s'authentifier et de communiquer avec LND.

#### Configuration du dépôt et compilation
Pour installer LitD depuis les sources :
1. Clonez `lightning-terminal` depuis GitHub.
2. Passez sur la dernière version stable (par exemple `v0.12.2-alpha`).
3. Exécutez `make install` pour compiler le code Go, construire les ressources de l'interface et installer le binaire.  
Exécuter `litd` confirme que l'installation est accessible sur l'ensemble du système.

#### Configuration de lit.conf
Un dossier de données dédié (généralement `~/.lit`) stocke la configuration et les métadonnées du noeud. À l'intérieur, un fichier `lit.conf` définit les paramètres de fonctionnement :
- `lnd-mode=remote`
- `network=testnet`
- `remote.lnd.rpcserver=<IP:port>`
- `remote.lnd.macaroonpath=<path>`
- `remote.lnd.tlspath=<path>`
- `uipassword=<password>`
- `httpslisten=0.0.0.0:8443`

Ces paramètres lient de façon sécurisée LitD à votre instance LND préexistante et exposent l'interface HTTPS.

### Exécuter LitD avec systemd
Créer `/etc/systemd/system/litd.service` transforme LitD en service géré en arrière-plan.  
Paramètres essentiels :
- Démarrer uniquement **après LND** (`After=lnd.service`).
- `Restart=always` pour assurer la résilience.
- Permissions utilisateur appropriées pour l'accès aux fichiers.

Activer le service garantit que LitD démarre automatiquement au redémarrage et reste actif comme n'importe quel autre composant système essentiel.

### Accéder à l'interface Terminal
Une fois le service actif, rendez-vous à l'adresse :
```
https://<server-ip>:8443
```
Attendez-vous à des avertissements du navigateur sur testnet, sauf si des certificats SSL appropriés sont configurés. Le mot de passe de l'interface défini dans `lit.conf` donne accès.

Terminal prend en charge :
1. **Accès local via le navigateur** (interface LitD directe)
2. **Accès à distance** via terminal.lightning.engineering avec **Lightning Node Connect (LNC)**.

LNC agit comme une surcouche de communication chiffrée, médiée par une boîte aux lettres, pour une gestion à distance sécurisée sans exposer les ports de LND. L'appairage se fait à l'aide d'une phrase à usage unique générée par l'interface ou la CLI.

#### Contrôle des sessions en ligne de commande
`litcli` permet une administration avancée des sessions :
- Créer des sessions (`litcli sessions add`)
- Spécifier les types (admin, readonly, etc.)
- Étiqueter les sessions pour le suivi
- Produire des chaînes d'appairage pour l'automatisation ou les configurations à distance

C'est indispensable dans les environnements à plusieurs administrateurs ou pour les outils qui s'intègrent aux API de Terminal.

#### Points clés à retenir
- Le mode distant de LitD vous permet d'améliorer un noeud LND existant avec Loop, Pool, Faraday, et plus encore, **sans modifier votre installation LND**.
- L'installation depuis les sources garantit transparence et personnalisation.
- Une intégration correcte de `lit.conf` et de systemd rend LitD prêt pour la production.
- Terminal et LNC offrent une gestion sécurisée et flexible du noeud, en local comme à distance.


## Bilans de santé et recommandations
<chapterId>ceb149b0-473b-4264-8bc3-b64ec8717aac</chapterId>

![video](https://www.youtube.com/watch?v=ZyZKFmKW_dU)

### Comprendre les outils d'optimisation de Lightning Terminal

Lightning Terminal fournit des outils complets pour surveiller et optimiser les performances de votre noeud Lightning network. Ce chapitre explore la fonctionnalité Health Checks et le système de Recommended Channels, deux composants essentiels pour maintenir un noeud de routage en bon état de fonctionnement. Bien que ces fonctionnalités soient actuellement disponibles pour les noeuds Mainnet, comprendre leurs principes et leurs métriques vous aidera à prendre des décisions éclairées concernant la configuration de votre noeud et votre participation au réseau.

#### Le cadre des Health Checks

La fonctionnalité Health Checks propose une évaluation systématique des performances de votre noeud à travers six métriques clés. Lorsque vous accédez à votre noeud via l'interface web de Terminal, vous trouvez en haut un résumé indiquant si votre noeud réussit tous les contrôles. Pour une analyse détaillée, rendez-vous dans l'onglet Explore et recherchez votre noeud à l'aide de son alias ou de sa clé publique. Cela affiche le score de votre noeud ainsi que des informations complètes, notamment la capacité actuelle, l'âge du noeud, la qualité des pairs et les mesures de centralité.

Il est essentiel de comprendre que les Health Checks sont conçus principalement pour les noeuds de routage. Ces métriques évaluent dans quelle mesure votre noeud peut faciliter les paiements à travers le réseau, ce qui exige une disponibilité constante, une capacité de canal suffisante et des connexions fiables avec les pairs. Cependant, si votre noeud est spécialisé dans l'envoi ou la réception de paiements plutôt que dans le routage, il se peut que vous n'obteniez pas de bons scores à ces contrôles, et c'est tout à fait acceptable. L'essentiel est d'aligner la configuration de votre noeud sur son objectif.

### Métriques principales des Health Checks

Les six métriques évaluent différents aspects des performances du noeud :

**Online Status** : le contrôle le plus fondamental, qui vérifie que votre noeud est en ligne. Pour les noeuds de routage, une disponibilité constante est non négociable, car vous ne pouvez pas faciliter de paiements lorsque vous êtes hors ligne.

**Channel Count** : évalue si votre noeud maintient suffisamment de canaux actifs pour un routage efficace. Environ quatorze canaux actifs témoignent d'une connectivité adéquate pour les opérations de routage.

**Routing Capacity** : examine si les canaux disposent d'une capacité suffisante dans les deux sens pour router les paiements avec succès. Un canal peut exister mais devenir moins utile si son solde est fortement déséquilibré d'un côté.

**Channel Health and Stability** : ces métriques évaluent si les canaux restent actifs avec une activité régulière et maintiennent une disponibilité constante. Le système évalue spécifiquement les canaux publics ; les canaux privés dont l'activité est plus faible n'affectent donc pas négativement les scores.

**Peer Quality** : évalue si vos canaux publics sont connectés à d'autres noeuds de routage performants. Cela reconnaît que l'efficacité d'un noeud dépend à la fois de vos propres performances et de la qualité des connexions au réseau.

### Tirer parti des Recommended Channels

La fonctionnalité Recommended Channels fournit des suggestions sélectionnées de nouveaux partenaires de canal, qui profitent à la fois à votre noeud et à l'ensemble du Lightning network. Accédez à cette fonctionnalité depuis l'onglet des canaux pour voir les pairs potentiels, avec des informations telles que le rang dans le réseau, l'alias, les mesures de centralité et la capacité totale.

Ces recommandations ont un double objectif : identifier des pairs stables qui bénéficieraient de partenaires supplémentaires bien connectés, et favoriser la santé du réseau en encourageant des connexions qui décentralisent les chemins de routage et allouent le capital là où il est le plus nécessaire. Lorsque vous ouvrez un canal vers un noeud recommandé, vous contribuez à la résilience et à l'efficacité globales du Lightning network.

Les noeuds recommandés représentent des candidats soigneusement sélectionnés selon leur historique de performance et leur position dans le réseau. Cliquez sur n'importe quelle recommandation pour afficher des informations détaillées, notamment la durée d'activité, le nombre de pairs et les Health Checks spécifiques réussis. Cette transparence permet de prendre des décisions éclairées sur les partenariats de canal, en phase avec la stratégie de votre noeud et vos objectifs d'allocation de capacité.

### Optimiser les performances de votre noeud

Une surveillance régulière des résultats des Health Checks et une sélection réfléchie de nouveaux partenaires de canal dans la liste recommandée optimisent l'efficacité de votre noeud tout en soutenant la croissance du réseau. Comprendre ces outils vous permet de gérer activement la santé de votre noeud et de contribuer à l'expansion et à la décentralisation continues du Lightning network.

En exploitant à la fois les Health Checks pour évaluer les performances et les Recommended Channels pour une croissance stratégique, vous pouvez maintenir un noeud en bon état de fonctionnement qui répond à la fois à vos objectifs opérationnels et aux besoins du réseau dans son ensemble.

## Insights, Forwards et canaux
<chapterId>37799ff2-ca5a-4db4-aa21-fed5a5420be4</chapterId>

![video](https://www.youtube.com/watch?v=Mv7wMwnr-Sw)

### Performance financière et analyse du noeud

Terminal Web sert de centre de commande principal aux opérateurs de noeuds Lightning network : il rassemble des données de routage complexes dans une interface financière épurée. La page d'accueil du tableau de bord s'articule autour de quatre indicateurs clés de performance (KPI) qui donnent un aperçu immédiat de la santé des opérations du noeud : **Return on Investment (ROI)**, **Net Profit**, **Earned Satoshis** et **Spent Satoshis**.

Ces métriques sont calculées dynamiquement pour offrir une vue transparente de la rentabilité. « Spent Satoshis » regroupe tous les coûts opérationnels, tels que les frais de transaction On-chain pour l'ouverture et la fermeture des canaux, ainsi que les coûts liés au rééquilibrage des liquidités. À l'inverse, « Earned Satoshis » suit les revenus générés par le transfert de paiements pour d'autres participants du réseau. La plateforme synthétise automatiquement ces chiffres en une valeur de Net Profit, tandis que la métrique ROI replace ce profit dans le contexte du capital total immobilisé dans les canaux.

Pour permettre une analyse plus approfondie, le tableau de bord permet aux opérateurs d'ajuster la période de ces métriques, ce qui permet d'isoler des périodes précises afin d'évaluer l'impact des changements de politique de frais ou de la volatilité du marché. Une fonctionnalité dédiée de ventilation des profits et pertes (P&L) détaille les sources de revenus et les catégories de dépenses, offrant une visibilité granulaire sur les flux financiers. Pour les opérateurs qui s'intègrent à un logiciel de comptabilité externe ou effectuent des modélisations complexes, ces données peuvent être exportées directement au format CSV, comblant le fossé entre la gestion du noeud et la comptabilité traditionnelle.

### Intelligence de routage et analyse du trafic

Au-delà des données financières de haut niveau, Terminal Web fournit des informations essentielles sur le mouvement réel des fonds à travers le noeud grâce à ses outils d'analyse du routage. La fonctionnalité **Top Routes** est essentielle pour l'optimisation stratégique : elle identifie les chemins et les combinaisons de canaux qui génèrent la majorité du volume de transferts du noeud. Reconnaître ces routes à forte valeur permet aux opérateurs de prioriser l'entretien des liquidités là où il génère le rendement le plus significatif.

Cette analyse est segmentée en catégories « Top Outbound » et « Top Inbound ». Cette distinction aide les opérateurs à comprendre la directionnalité de leur trafic, en identifiant quels pairs sont principalement des sources de liquidités et lesquels agissent comme des puits. Comprendre ces schémas de flux est crucial pour anticiper l'épuisement des liquidités sur les chemins critiques. En outre, le tableau de bord tient un **Forwards Log** complet, qui visualise l'activité de routage au fil du temps et fournit un historique détaillé de chaque événement de transfert. Chaque entrée consigne le montant transféré et les frais précis perçus, créant une piste d'audit précieuse pour diagnostiquer les routes en échec ou valider l'efficacité des ajustements de frais.

### Gestion des canaux et visualisation des liquidités

L'onglet Channels constitue le coeur opérationnel de Terminal Web, offrant un inventaire détaillé de chaque connexion avec un pair. Au niveau supérieur, il présente des statistiques agrégées, notamment le nombre total de canaux actifs et inactifs, ainsi que la capacité entrante et l'Outbound capacity globales du noeud. Cependant, l'outil le plus pratique pour les opérations quotidiennes est la **Liquidity Visualization**.

Plutôt que d'afficher des chiffres bruts, Terminal Web utilise des barres visuelles pour représenter la répartition du solde de chaque canal. Cela montre immédiatement quels canaux sont « local-heavy » (pleins de liquidités sortantes) ou « remote-heavy » (pleins de liquidités entrantes). Ce balayage visuel est bien plus efficace que l'analyse de tableaux numériques, et permet aux opérateurs d'identifier rapidement les canaux qui nécessitent un rééquilibrage pour maintenir l'efficacité du routage.

#### Actions avancées sur les canaux
Terminal Web va au-delà de la simple surveillance passive en intégrant des commandes directement exploitables dans l'interface d'analyse. Chaque canal affiche un ROI calculé (uniquement pour les canaux ouverts par l'opérateur local), qui compare les frais gagnés au coût on-chain de l'ouverture du canal. Cet indicateur de rentabilité par canal est déterminant pour décider s'il faut conserver une connexion. Depuis cette même interface, les opérateurs peuvent exécuter des actions essentielles du cycle de vie : ils peuvent ajuster les politiques de frais pour influencer le flux de trafic ou lancer la fermeture de canaux avec des pairs peu performants. Le système enregistre également tous les événements du cycle de vie des canaux (ouvertures, fermetures coopératives et fermetures forcées), ce qui fournit un historique aidant les opérateurs à affiner leur stratégie de sélection des pairs au fil du temps.

## Autofees
<chapterId>c6264c0b-10f6-4261-8d1e-47593168d8ca</chapterId>

![video](https://www.youtube.com/watch?v=wglBEUtXgTo)

### Automatiser les frais des canaux avec Lightning Terminal

La gestion d'un noeud Lightning Network implique un arbitrage constant entre liquidités et revenus. Si les frais sont trop élevés, le trafic s'arrête ; s'ils sont trop bas, l'opérateur du noeud sous-évalue ses liquidités et épuise son outbound capacity sans compensation suffisante. La fonctionnalité **Auto-Fees** de Lightning Terminal répond à ce problème en automatisant l'ajustement des frais.

Au lieu d'exiger de l'opérateur qu'il règle manuellement les politiques de canal chaque jour, Auto-Fees emploie un algorithme intelligent conçu pour stabiliser le trafic de routage. Le système s'adapte dynamiquement à l'évolution des conditions du marché, avec pour objectif de maximiser les revenus de frais tout en maintenant un flux de paiements sain. Cette automatisation permet aux opérateurs de renoncer à la microgestion et de se concentrer sur la stratégie globale, en évitant le problème courant de la sous-évaluation des liquidités pendant les périodes de forte demande.

### Logique algorithmique et analyse du trafic

Le moteur Auto-Fees n'applique pas d'ajustements aléatoires ; il repose sur une analyse comparative des performances passées. Lorsqu'il est activé, le système établit une base de référence en analysant le trafic de transfert des **cinq pairs les plus rentables** du noeud sur une période d'environ 60 jours.

Une fois cette base de référence établie, l'algorithme surveille l'activité de transfert du passé immédiat (les derniers jours) et la compare à la tendance historique.
* **Pics de demande :** si le trafic récent dépasse la base de référence, l'algorithme peut augmenter progressivement les frais afin de tirer plus de revenus de cette forte demande.
* **Creux de demande :** si le trafic passe sous la base de référence, l'algorithme peut baisser les frais afin d'attirer du volume de routage et de rétablir le flux.

Point essentiel, cette logique s'applique **pair par pair**. Le système n'impose pas une politique uniforme à l'ensemble du noeud, mais adapte les ajustements à la dynamique de routage propre à chaque relation de canal. Malgré cette automatisation, l'opérateur conserve la souveraineté ultime : les modifications manuelles restent toujours possibles, ce qui permet de verrouiller des frais précis pour des pairs stratégiques, quelles que soient les suggestions de l'algorithme.

### Architecture de confidentialité et sécurité

Une préoccupation majeure pour les opérateurs de noeuds qui utilisent des outils automatisés est la sécurité des identifiants de leur noeud et la confidentialité de leurs données de routage. Auto-Fees est conçu pour fonctionner selon le principe du moindre privilège, grâce à **Lightning Node Connect (LNC)**.

Lorsque Auto-Fees est activé, Terminal établit une session LNC dédiée et isolée. Cette session est soumise à des permissions strictes :
* **Accès en lecture :** limité à l'historique des transferts, aux soldes des canaux et aux politiques de frais actuelles.
* **Accès en écriture :** strictement limité à la mise à jour des politiques de frais. Il ne peut ni dépenser des fonds, ni fermer des canaux, ni modifier d'autres paramètres du noeud.

Pour mieux protéger les données de l'opérateur, LitD utilise un **Privacy Mapper**. Avant que des données ne quittent l'environnement local du noeud pour être traitées par la logique Auto-Fees, le Privacy Mapper masque les identifiants sensibles comme les identifiants de canaux (Channel IDs), les Channel Points et les clés publiques des noeuds. La logique externe peut ainsi optimiser les calculs sans exposer au serveur central l'identité précise du noeud ni sa carte de topologie. Les opérateurs peuvent vérifier ce masquage via l'interface en ligne de commande de LitD et révoquer la session à tout moment.

### Configuration et activation

La mise en oeuvre d'Auto-Fees nécessite des configurations spécifiques du noeud pour fonctionner correctement. Le prérequis le plus critique est l'activation du middleware RPC dans le fichier `lnd.conf`. Sans définir `rpcmiddleware.enable=true`, Terminal ne peut pas intercepter ni modifier les politiques de frais.

**Valeur de départ recommandée :**
Lightning Labs recommande de définir un taux de frais par défaut élevé dans `lnd.conf`, avec une valeur suggérée de `bitcoin.feerate=2500` (**2 500 ppm**, soit 2 500 millionièmes du montant transféré). Commencer haut donne à l'algorithme la « marge de manoeuvre » nécessaire : les frais peuvent ensuite être abaissés progressivement, sans risque de voir un canal se vider sans compensation adéquate.

**Activation de la fonctionnalité :**
Une fois la configuration en place, l'activation se fait via l'interface de Terminal :
1.  Accédez à l'onglet **Loop**.
2.  Sélectionnez **Autopilot**.
3.  Cliquez sur **Enable**.

L'interface offre un contrôle granulaire, permettant aux opérateurs d'activer ou de désactiver Auto-Fees pour chaque canal individuellement. Cela permet un style de gestion hybride, où les canaux stables à fort volume sont gérés automatiquement, tandis que les canaux privés expérimentaux ou stratégiques restent sous contrôle manuel.

# Gérer ses canaux et sa liquidité
<partId>04afafd9-7ab1-40dc-88c9-e4da46651581</partId>

## Connexions multi-noeuds
<chapterId>9f6f9bf3-999e-4dad-9d2d-0b725178d754</chapterId>

![video](https://www.youtube.com/watch?v=SGY9h8JW4go)

### Gestion unifiée de l'infrastructure

Lightning Terminal est passé d'un simple utilitaire pour un seul noeud à une plateforme complète de gestion d'infrastructure. L'**interface multi-noeuds** permet aux opérateurs de superviser plusieurs noeuds Lightning Network distincts, qu'il s'agisse de sauvegardes redondantes, de noeuds de routage séparés ou de noeuds fonctionnant sur des réseaux différents (par exemple Mainnet et Testnet), depuis un tableau de bord unique et unifié.

Cette architecture supprime la contrainte de devoir se connecter et se déconnecter de différentes sessions de navigateur ou de gérer plusieurs URL distinctes. L'intégration est conçue pour être légère mais robuste : l'ajout d'un nouveau noeud ne réduit en rien les fonctionnalités disponibles. Qu'un opérateur gère deux noeuds ou une douzaine, l'ensemble des outils de Terminal (Loop pour la liquidité, Pool pour la location de liquidités et la surveillance de la santé du noeud) reste entièrement accessible pour chaque instance connectée à l'espace de travail.

### Générer les identifiants de connexion

Le fondement de la configuration multi-noeuds est la **chaîne de connexion**. Comme Terminal fonctionne de manière sécurisée via Lightning Node Connect (LNC), il n'est pas nécessaire d'ouvrir de ports sur votre pare-feu. À la place, chaque noeud doit générer une phrase d'appairage cryptographique unique qui autorise l'interface de Terminal à communiquer avec le Daemon Lightning Terminal (LitD).

Les opérateurs peuvent générer ces chaînes via l'interface de LitD, mais l'interface en ligne de commande (CLI) offre un contrôle granulaire aux utilisateurs avancés. Avec l'outil `litcli`, un opérateur crée une session en définissant des paramètres spécifiques :
* **Réseau :** indique si le noeud est sur `mainnet` ou `testnet`.
* **Label :** attribue un alias lisible par un humain (par exemple « Routing-Node-East ») pour distinguer le noeud dans l'interface.
* **Type :** définit l'étendue des permissions, généralement réglé sur « admin » pour disposer de toutes les capacités de gestion.

#### Implications en matière de sécurité
La chaîne de connexion générée contient les données d'authentification nécessaires pour administrer le noeud. Elle fonctionne en pratique comme une clé privée donnant un accès administrateur. Par conséquent, ces chaînes doivent être manipulées avec un soin extrême : ne jamais les partager sur des forums publics ni les transmettre par des canaux non chiffrés. La possession de la chaîne donne à son détenteur la capacité de manipuler les canaux et les fonds du noeud via l'interface de Terminal.

### Le processus de connexion et le changement de contexte

La connexion du premier noeud établit l'espace de travail de base. L'opérateur sélectionne « Connect My Node » et colle la chaîne de connexion générée. Point essentiel, Terminal impose une seconde couche de sécurité : **le mot de passe de session**. Après avoir collé la chaîne, l'utilisateur doit définir un mot de passe local. Cela garantit que, même si l'appareil physique qui exécute le navigateur est compromis, la session Terminal active ne peut pas être utilisée pour interagir avec le noeud sans ce second facteur d'authentification.

L'ajout de noeuds supplémentaires suit un schéma identique via l'option « Add Node » dans l'en-tête de l'interface. Terminal traite chaque connexion indépendamment, en maintenant des jetons d'authentification et des états de session distincts pour chaque noeud.

**Changement de contexte opérationnel :**
Une fois plusieurs noeuds intégrés, la liste déroulante du **sélecteur de noeud** devient l'outil de navigation principal. Le passage d'un noeud à l'autre est instantané. Lorsqu'un nouveau noeud est sélectionné, tout le contexte du tableau de bord change.
* **Mise à jour des métriques :** le ROI, le bénéfice net et l'historique de routage reflètent immédiatement les données du noeud sélectionné.
* **Gestion des canaux :** la liste des canaux se rafraîchit pour n'afficher que les pairs associés au noeud actif.
* **État des outils :** Les interfaces Loop et Pool se mettent à jour pour afficher les swaps et les enchères relatifs à l'entité actuellement sélectionnée.

Ce mécanisme de basculement efficace permet aux opérateurs de garder une conscience situationnelle globale sur l'ensemble de leur flotte, en réagissant rapidement aux déséquilibres de liquidités ou aux alertes sur n'importe quel noeud spécifique sans quitter le centre de commande.

## Ouverture de canaux et regroupement par lots
<chapterId>c7e83bd9-df1c-4763-8401-488b733d835c</chapterId>

![video](https://www.youtube.com/watch?v=VmvwM-zv2i0)

### L'économie des ouvertures par lots

Dans le Lightning network, chaque canal de paiment est ancré par une transaction Bitcoin on-chain. Traditionnellement, établir un noeud robuste avec plusieurs pairs nécessitait une transaction distincte pour chaque canal. Cette approche est inefficace : elle consomme beaucoup d'espace dans les blocs et engendre des frais de minage distincts pour chaque connexion.

Lightning Terminal résout ce problème avec les **ouvertures par lots** (Batch Opens). Cette fonctionnalité permet aux opérateurs de noeuds de regrouper plusieurs ouvertures de canaux en une seule transaction on-chain.

L'avantage technique est considérable. Au lieu de diffuser cinq transactions distinctes pour ouvrir cinq canaux (et de payer cinq fois les octets fixes des inputs et des signatures), une ouverture par lots consomme un seul UTXO (ou un ensemble d'UTXO) et crée plusieurs outputs (un par canal) au sein d'une même transaction. Cette consolidation réduit fortement le coût par canal, ce qui en fait une stratégie essentielle de gestion des liquidités lorsque les frais on-chain sont élevés. Elle optimise aussi l'ensemble des UTXO du noeud, en évitant la fragmentation des fonds du portefeuille en outputs de « poussière » (dust).

### Configuration du flux de travail par lots

Le processus commence dans le tableau de bord de Terminal via l'interface **Open Channel**. Pour initier un lot, l'opérateur a besoin des clés publiques d'identité des pairs cibles.

Le flux de travail est itératif :
1.  **Identification du pair :** Saisissez la clé publique du premier pair. Terminal vérifie l'existence du noeud sur le réseau.
2.  **Allocation de capacité :** Définissez la taille du canal en satoshis. Cela détermine les liquidités verrouillées dans cette connexion spécifique.
3.  **Paramétrage :** Configurez les frais de routage initiaux (Base Fee et Fee Rate) et les paramètres de visibilité (public ou privé).

#### Visibilité et frais du canal
Un point de décision crucial lors de la configuration est la visibilité du canal. Les **canaux publics** sont diffusés dans le graphe du réseau, ce qui permet à des noeuds quelconques d'y router des paiements et de générer des revenus en frais. Les **canaux privés** restent non annoncés, visibles uniquement des deux pairs directs. Ils sont idéaux pour les portefeuilles mobiles ou les terminaux de commerçants qui n'ont pas l'intention de router le trafic de tiers. De même, les paramètres de frais initiaux déterminent la compétitivité du canal ; bien que des valeurs par défaut soient fournies, les opérateurs expérimentés ajustent ces métriques en fonction de la fiabilité du pair concerné et de sa position dans la topologie du réseau.

### Exécution et vérification on-chain

La véritable utilité de la fonctionnalité de lot réside dans la fonction **« Add Channel »**. Plutôt que de finaliser la transaction après avoir configuré un seul pair, l'opérateur empile des pairs supplémentaires dans la même session. À mesure que de nouveaux canaux sont ajoutés, le coût marginal de chaque ajout est négligeable par rapport au coût de base de la transaction.

Une fois le lot entièrement assemblé, l'opérateur définit les **frais de minage**. Ces frais rémunèrent les mineurs Bitcoin pour confirmer la transaction groupée. Comme ces frais uniques sont amortis sur l'ensemble des nouveaux canaux, le coût effectif par canal diminue considérablement.

**Vérification :**
Après la diffusion de la transaction, les canaux passent à l'état « en attente » jusqu'à leur confirmation. La vérification peut être effectuée via n'importe quel explorateur de bloc. Une transaction de lot correctement exécutée présentera une structure distincte :
* **Inputs :** Un ou plusieurs UTXO provenant du portefeuille du noeud.
* **Outputs :** Plusieurs outputs de valeurs égales ou différentes (représentant les canaux financés).
* **Output de change :** Un unique output renvoyant les fonds restants vers le portefeuille interne du noeud.

Cette empreinte on-chain confirme que la logique de lot a été exécutée correctement, en verrouillant les fonds dans les adresses multisignatures 2-sur-2 requises pour les canaux Lightning tout en maximisant l'efficacité du capital.

## Lightning Loop
<chapterId>f2642efb-a485-4bc9-b571-d8e901e3e8b1</chapterId>

![video](https://www.youtube.com/watch?v=kYlfHqQnpVM)

### Gestion des liquidités avec Loop Out

La fonctionnalité Loop de Terminal est un outil spécialisé dans la gestion des liquidités du Lightning network, conçu spécifiquement pour rééquilibrer les canaux sans passer par le processus coûteux et long de fermeture puis de réouverture. Un noeud de routage en bonne santé nécessite des canaux équilibrés pour faciliter le trafic dans les deux directions. Lorsqu'un canal devient « déséquilibré » (avec tous les fonds d'un seul côté), son utilité chute considérablement.

**Loop Out** est le mécanisme principal pour acquérir des **liquidités entrantes**. Il est nécessaire lorsque le solde local d'un canal est plein, ce qui signifie que le noeud peut envoyer des paiements mais ne peut pas en recevoir.

En exécutant un Loop Out, l'opérateur envoie des fonds via Lightning au serveur Loop, qui renvoie ensuite un montant équivalent de bitcoins vers le portefeuille on-chain de l'opérateur. Cela « vide » efficacement le côté local du canal, créant de l'espace pour recevoir de nouveaux paiements. Terminal simplifie cette opération grâce à une interface à curseur visuel ; les opérateurs font glisser le curseur jusqu'au solde cible souhaité (par exemple 50 %), et le système calcule le montant du swap requis.

**Coûts à prendre en compte :**
Les opérateurs doivent tenir compte de trois composantes de frais distinctes :
1.  **Frais de service :** Payés au fournisseur Loop.
2.  **Frais de routage :** Payés au réseau pour router le paiement vers le serveur Loop.
3.  **Frais de mineurs :** Payés pour confirmer la transaction de règlement on-chain.

### Réapprovisionner la capacité avec Loop In

**Loop In** remplit la fonction inverse. Il est utilisé lorsqu'un canal a été épuisé de ses fonds locaux (solde distant élevé), laissant le noeud incapable de router des paiements sortants. Pour y remédier, l'opérateur injecte des bitcoins on-chain dans le canal, les convertissant en liquidités Lightning off-chain.

**Prérequis et délais :**
Contrairement à Loop Out, une opération Loop In exige que l'opérateur dispose de réserves suffisantes de bitcoins *on-chain*. L'interface de Terminal valide les soldes du portefeuille en temps réel avant d'autoriser le swap.

Une variable critique dans les opérations Loop In est la **cible de confirmation**. Comme l'opération repose sur une transaction on-chain initiale, l'opérateur peut choisir entre rapidité et coût.
* **Cible de confirmation basse :** Frais de mineurs plus élevés, disponibilité des liquidités plus rapide.
* **Cible de confirmation élevée :** Frais de mineurs plus faibles, règlement plus lent.

Cette flexibilité permet aux opérateurs de donner la priorité aux besoins urgents de liquidités ou d'optimiser les économies de coûts pendant les périodes de faible congestion du réseau.

### Liquidités automatisées via Auto Loop

Si les loops manuels sont utiles pour les ajustements ponctuels, les noeuds à fort volume nécessitent une maintenance constante. **Auto Loop** transforme ce processus manuel en un service d'arrière-plan de type « configurer et oublier ». Il utilise le moteur « Autopilot » pour surveiller les soldes des canaux et exécuter automatiquement des swaps lorsque des seuils spécifiques sont franchis.

Auto Loop fonctionne à trois niveaux hiérarchiques :
* **Niveau du noeud :** Équilibre les liquidités agrégées de l'ensemble du noeud.
* **Niveau du pair :** Gère le solde total de tous les canaux partagés avec un pair spécifique.
* **Niveau du canal :** Gère finement les liquidités d'un canal unique à haute priorité.

#### Le système de budget
Pour éviter les coûts incontrôlés, Auto Loop est régi par un **système de budget** strict. Les opérateurs définissent un `Total Budget` qui plafonne le montant des frais que le système peut dépenser au cours d'un cycle donné (par exemple quotidien, hebdomadaire ou mensuel).

De plus, des contraintes spécifiques garantissent l'efficacité :
* **Taille minimale de loop :** Empêche le système d'exécuter des loops de type « dust » qui sont engloutis par les frais.
* **Frais maximum :** Établit un plafond strict sur le coût de chaque swap individuel.

Le tableau de bord Autopilot offre une vue en direct de ces opérations, permettant aux opérateurs de suspendre le service en cas de conditions de marché volatiles ou d'ajuster les budgets à mesure que les revenus de leur noeud augmentent.

## Peer Insights
<chapterId>27d09714-6496-4451-bb08-1927e0148d1e</chapterId>

![video](https://www.youtube.com/watch?v=4x1V_G_DlKo)

### Peer Insights : intelligence du réseau

**Peer Insights** de Lightning Terminal est une solide surcouche d'intelligence intégrée directement à l'onglet Explorer. Elle est conçue pour permettre aux opérateurs de noeuds d'aller au-delà des métriques de connectivité de base (comme la capacité et le nombre de canaux) afin de mieux comprendre le comportement du réseau et la valeur des pairs.

Cette fonctionnalité repose sur une architecture d'information à plusieurs niveaux. Au niveau de base, elle fournit des données générales de reconnaissance sur n'importe quel noeud du réseau public, utiles pour repérer des partenaires potentiels. Au niveau avancé, elle donne accès à des analyses de performance détaillées pour les noeuds avec lesquels vous maintenez déjà des canaux ouverts. Cette double capacité permet aux opérateurs d'évaluer la « réputation » et la valeur stratégique d'un pair avant d'ouvrir un canal, puis de suivre le retour sur investissement réel de cette relation au fil du temps.

### Indicateurs visuels et repérage sur le réseau

L'interface principale de Peer Insights est l'**onglet Explorer**. Ce tableau de bord présente une liste classée des noeuds les plus performants, mais enrichit cette liste de « badges » contextuels ou d'indicateurs visuels superposés aux entrées des noeuds.

Ces indicateurs permettent de balayer rapidement le paysage du réseau. Par exemple, certains badges signalent si un noeud a des ordres de liquidités ouverts sur la place de marché Pool ou s'il est actuellement connecté à votre noeud.
* **Health Check :** indique instantanément la disponibilité opérationnelle et la fiabilité.
* **Centrality Score :** indique à quel point ce noeud est essentiel à la topologie globale du réseau.
* **Capacity & Age :** établit l'envergure et l'ancienneté des activités du noeud.

En filtrant selon ces métriques, un opérateur peut rapidement identifier des noeuds stables et à forte capacité qui recherchent activement des liquidités, ce qui en fait des candidats idéaux pour de nouvelles ouvertures de canaux.

### Analyser les stratégies de frais

L'un des outils les plus sophistiqués de Peer Insights est le **Fee Distribution Graph**. Cette visualisation décompresse les politiques de frais complexes d'un noeud cible sur l'ensemble de son portefeuille de canaux.

Le graphique utilise une conception à double axe :
* **Axe horizontal :** représente les taux de frais (parts par million ou ppm).
* **Axe vertical :** représente le nombre de canaux.
* **Vue scindée :** les frais entrants sont tracés au-dessus de l'axe ; les frais sortants sont tracés en dessous.

Ce regroupement visuel révèle la philosophie de routage du pair. Par exemple, si un noeud présente un groupe serré de canaux à 100 ppm mais quelques valeurs aberrantes à 1000 ppm, cela suggère une stratégie à plusieurs niveaux où les liquidités rares sont facturées avec une prime. À l'inverse, une distribution plate suggère un style de gestion passive de type « set-and-forget ». Comprendre ces schémas est essentiel pour fixer vos propres frais : tarifer votre canal de manière compétitive par rapport aux connexions existantes d'un pair garantit que votre noeud reste un saut attractif pour le routage.

### Analyses de performance propres à chaque pair

Pour les partenaires existants, Peer Insights donne accès à un historique détaillé de la relation. Alors que les explorateurs de réseau généralistes ne peuvent qu'estimer le volume de routage, Terminal exploite les données locales de votre noeud pour afficher des métriques d'interaction exactes.

Les principales métriques sont :
* **Forwarding Events :** le nombre total de paiements routés via ce pair précis.
* **Volume Routed :** le montant cumulé de satoshis déplacés.
* **Fees Earned :** le revenu direct généré par cette relation.

Ces données transforment la gestion abstraite des canaux en une stratégie fondée sur des preuves. Si un canal a une capacité élevée mais aucun événement de transfert sur un mois, les analyses rendront cette inefficacité évidente, signalant un besoin d'ajuster les frais ou de fermer le canal. À l'inverse, les pairs à fort volume et à faibles frais peuvent être identifiés comme candidats à une hausse des frais. En centralisant ces données, Peer Insights permet aux opérateurs de traiter leur noeud non pas simplement comme un logiciel, mais comme un portefeuille d'actifs financiers nécessitant une optimisation active.

# Dernières étapes
<partId>2e886890-62f7-4453-9c6f-9b397a280b75</partId>

## Rapports de liquidités
<chapterId>ed0d914d-08af-4e32-9eb0-93955bff0474</chapterId>

![video](https://www.youtube.com/watch?v=7ga-8AhCNK4)

### Visualiser la santé des liquidités

La gestion des liquidités est sans doute l'aspect le plus complexe de l'exploitation d'un noeud Lightning, car l'échec y est souvent silencieux. Contrairement à un serveur planté ou à une transaction rejetée, une mauvaise gestion des liquidités se manifeste par des problèmes « invisibles » : des paiements qui contournent simplement votre noeud parce qu'ils ne trouvent pas de chemin, sans que vous ne réalisiez les revenus perdus.

Lightning Terminal répond à ce problème avec le **Liquidity Report**, accessible via l'onglet **Loop**. Cet outil fournit une visualisation de diagnostic de la capacité de votre noeud à router des paiements et à recevoir des fonds.

L'outil principal ici est le **Routable Liquidity Chart**. Il décompose la capacité en ses deux composantes essentielles :
* **Liquidités entrantes :** la capacité à recevoir des fonds (solde distant).
* **Liquidités sortantes :** la capacité à envoyer des fonds (solde local).

Le graphique propose deux modes d'affichage pour aider les opérateurs à évaluer leur situation. La **Cumulative View** fournit une évaluation globale des ratios, utile pour repérer rapidement les déséquilibres importants (par exemple, un noeud à 90 % sortant et seulement 10 % entrant). La **Detailed View** décompose ces données par canal, ce qui permet un dépannage ciblé.

### Simuler des scénarios de paiement

Les liquidités ne sont pas statiques : elles se comportent différemment selon la taille du paiement routé. Un noeud peut être parfaitement capable de router un micropaiement de 1 000 satoshis mais échouer totalement à router une transaction de 5 000 000 satoshis. Le Liquidity Report comprend un **Simulation Engine** pour tester ces variations.

Les opérateurs peuvent basculer entre trois tailles de paiement prédéfinies : **500k sats**, **5M sats** et **15M sats**.
Lorsque vous ajustez ces paramètres, le tableau de bord met à jour dynamiquement deux métriques clés :
1.  **Routable Liquidity Chart :** montre visuellement quels canaux « décrochent » et deviennent inutilisables à mesure que la taille du paiement augmente.
2.  **Estimated Last Hop Fee :** projette le coût pour un utilisateur externe de router un paiement de cette taille précise vers votre noeud.

Cette fonctionnalité est essentielle pour la planification de la capacité. Elle aide les opérateurs à identifier les canaux « goulots d'étranglement » qui semblent sains en surface mais manquent de la profondeur nécessaire pour gérer des transactions plus importantes et mieux rémunérées.

### Analyser la performance par taux de frais

Au-delà de la capacité brute, le rapport analyse les liquidités sous l'angle des **taux de frais**. Le **Routable Inbound Chart** place vos canaux le long d'un axe X représentant les taux de frais (parts par million), tandis que l'axe Y affiche la densité de canaux.

Ce graphique à double perspective (nombre de canaux vs pourcentage) révèle la « qualité » de vos options de routage. Il aide à répondre à des questions stratégiques précises :
* **Disponibilité :** ai-je des liquidités entrantes disponibles à de faibles taux de frais, ou est-ce que l'accès à ma capacité coûte cher ?
* **Zones mortes :** existe-t-il des plages de frais où je n'ai aucune capacité routable ?

#### Identifier les problèmes cachés
L'objectif ultime de ces rapports est de détecter les **inefficacités systématiques**. Par exemple, le graphique peut révéler que, bien que vous disposiez de liquidités totales abondantes, elles sont toutes concentrées dans des canaux à frais élevés que les algorithmes de routage du réseau ignorent pour les paiements standard. À l'inverse, il peut montrer que vos canaux à faibles frais sont constamment épuisés.

En corrélant les tailles de paiement avec les taux de frais, le Liquidity Report fait passer la gestion du noeud d'un processus réactif (réparer les canaux bloqués) à une stratégie proactive. Il permet à l'opérateur de rééquilibrer les canaux spécifiquement pour combler les lacunes de son profil de routage, en captant les revenus de frais qui contournaient auparavant totalement son noeud.

## Comptes LND
<chapterId>0d31ef81-4e77-4c5e-adc5-081df64c27ec</chapterId>

![video](https://www.youtube.com/watch?v=G1rv9dZQO5o)

### Comptes LND : une infrastructure virtuelle off-chain

Lightning Terminal (LitD) introduit une primitive puissante connue sous le nom de **Comptes LND**. Ce sont des comptes virtuels off-chain superposés à un unique noeud Lightning Network Daemon (LND). Contrairement à des noeuds indépendants qui gèrent leurs propres canaux et clés privées, les Comptes LND fonctionnent comme des entités cloisonnées au sein de l'infrastructure existante du noeud hôte.

Il est essentiel de comprendre la distinction architecturale : un Compte LND ne possède ni son propre portefeuille on-chain ni ses propres canaux Lightning. À la place, le noeud LND principal conserve la custody de toutes les clés cryptographiques et gère les liquidités sous-jacentes. Le « compte » est essentiellement une couche logique qui suit un solde virtuel et applique des règles d'accès spécifiques gérées par l'hôte. Cette conception permet aux opérateurs de partager les liquidités et la connectivité de leur noeud avec plusieurs utilisateurs ou applications sans fragmenter le capital du noeud ni déployer d'infrastructure redondante.

### Architecture de sécurité et séparation des ressources

La principale proposition de valeur des Comptes LND est la **limitation des risques** par la ségrégation. Dans un déploiement standard, connecter plusieurs applications (par exemple un portefeuille mobile, un bot de pourboires et une boutique de commerçant) à un seul noeud LND leur donne souvent un large accès à la totalité du solde du noeud. Si une application est compromise, tous les fonds du noeud sont en danger.

Les Comptes LND résolvent ce problème en créant des environnements distincts et isolés (sandbox) pour chaque application.
* **Permissions granulaires :** chaque compte fonctionne avec un macaroon spécifique (jeton d'authentification) dont les portées sont restreintes.
* **Allocations de budget :** les opérateurs peuvent fixer des limites de dépenses strictes (par exemple 100 000 sats). Même si l'application tente de dépenser davantage, le noeud LND rejettera la requête au niveau du protocole.
* **Application de l'expiration :** les comptes peuvent être configurés avec des verrous temporels (par exemple 90 jours), ce qui garantit que les accès temporaires expirent automatiquement et empêche des permissions « zombies » de devenir des vulnérabilités à long terme.

Ce modèle de sécurité en couches réduit le « rayon d'explosion » d'une faille de sécurité. Si l'identifiant d'un compte est volé, l'attaquant est strictement limité au budget et aux permissions restants de ce compte, ce qui laisse le noeud principal et les autres comptes intacts.

### Configuration et flux de connexion

La création et la gestion de ces comptes se font directement via l'interface de Lightning Terminal, plus précisément dans l'onglet **Lightning Node Connect (LNC)**.

Le flux va au-delà des simples chaînes de connexion et passe à la configuration de **Comptes custodial** :
1.  **Initialisation de la session :** l'opérateur commence par créer une nouvelle session et sélectionne des permissions « Custom » plutôt qu'un niveau d'accès administrateur standard.
2.  **Définition des paramètres :** l'interface demande des contraintes essentielles. L'opérateur définit l'**allocation de solde** (la limite de dépenses en satoshis) et la **date d'expiration**.
3.  **Génération :** le système génère une chaîne de connexion propriétaire (phrase d'appairage) ou un Qr code.

**Connectivité :**
Ces comptes se connectent via **Lightning Node Connect (LNC)**. Ce protocole établit une connexion chiffrée de bout en bout entre l'utilisateur (ou l'application) et le noeud, sans que l'opérateur ait besoin d'ouvrir des ports sur son routeur ni d'exposer son adresse IP.

**Cas d'usage pratiques :**
Cette fonctionnalité est idéale pour accueillir des pairs de confiance ou pour des environnements de test. Par exemple, un opérateur de noeud peut créer un compte pour qu'un ami expérimente les paiements Lightning. L'ami télécharge un portefeuille compatible, scanne le Qr code et accède immédiatement au Lightning network en utilisant les liquidités de l'opérateur, mais il est strictement limité aux fonds alloués dans le compte virtuel. De même, les développeurs peuvent créer des comptes distincts pour différents microservices, ce qui garantit qu'un bug dans un service ne pourra pas vider le portefeuille d'un autre.

## RUN LITD : construire un noeud de zéro
<chapterId>710c2090-e905-4141-8b12-7a81d7c276a1</chapterId>

![video](https://www.youtube.com/watch?v=lopHP_nF0tE)

### Architecture de LITD et structure du dépôt

Le Lightning Terminal Daemon (LITD) est un binaire unifié qui regroupe le Lightning Network Daemon (LND) avec des outils opérationnels essentiels : **Loop** (swaps de liquidités), **Pool** (place de marché de liquidités), **Faraday** (comptabilité/analyses) et **Taproot Assets**. En exécutant ces composants comme un seul système intégré, les développeurs et les opérateurs de noeuds évitent la complexité de gérer cinq daemons distincts et leurs communications inter-processus.

Pour simplifier le déploiement, la communauté utilise le dépôt **Run LITD**. Inspiré de « Run LND » d'Alex Bosworth, ce dépôt est optimisé pour la rapidité et une configuration standardisée. Il propose trois voies de mise en oeuvre distinctes selon le besoin de contrôle de l'opérateur :
1.  **Scripts automatisés :** des scripts Bash qui gèrent l'installation de bout en bout (idéal pour des tests rapides).
2.  **Listes de contrôle manuelles :** des guides pas à pas pour les opérateurs qui doivent auditer chaque commande.
3.  **Exemples de configuration :** des fichiers de référence pour `bitcoin.conf`, `lit.conf` et les services systemd.

### Prérequis matériels et étapes d'installation

Avant le déploiement, les opérateurs doivent provisionner un serveur répondant aux spécifications minimales. Les scripts sont testés spécifiquement sur **Ubuntu 24.04**. Une configuration de base nécessite au moins **4 Go de RAM** et un stockage suffisant.
* **Noeud élagué :** ~80 Go de stockage (suffisant pour la plupart des opérations Lightning).
* **Noeud d'archive :** ~1 To+ de stockage (nécessaire uniquement si vous avez besoin d'une copie historique complète de la Blockchain).

Le flux d'installation se divise en trois étapes successives :
1.  **Préparation du serveur :** sécurise l'environnement en créant un utilisateur dédié, en configurant des clés SSH et en désactivant la connexion root et l'authentification par mot de passe.
2.  **Installation de Bitcoin core :** installe le backend Bitcoin. Le dépôt prend en charge les méthodes d'installation **Binary** (plus rapide, précompilée) et **Source** (auditable, plus lente).
3.  **Déploiement de LITD :** compile ou télécharge le binaire LITD. Pour les installations depuis les sources, cette étape gère automatiquement les dépendances comme Go, Node.js et Yarn.

### Configuration, opérations sur le portefeuille et gestion des services

Contrairement à une installation LND autonome, LITD utilise un fichier de configuration unifié situé dans le répertoire `.lit`. Cela introduit une exigence de syntaxe spécifique : les paramètres LND standard doivent être préfixés par `lnd.`. Par exemple, un réglage qui s'écrit `alias=MyNode` dans LND devient `lnd.alias=MyNode` dans `lit.conf`. Cette séparation permet au daemon d'acheminer les configurations vers le bon sous-serveur interne (par exemple des réglages spécifiques à Loop ou Faraday).

**Initialisation du portefeuille :**
Une fois le logiciel installé, l'opérateur doit démarrer LITD manuellement pour générer la graine du portefeuille. Les scripts d'installation incluent un mécanisme sécurisé de gestion des mots de passe qui active le **déverrouillage automatique**. Cela permet à LITD de déchiffrer automatiquement le portefeuille au redémarrage du système, garantissant que le noeud revient en ligne immédiatement après une coupure de courant ou une maintenance, sans intervention manuelle.

**Intégration systemd :**
Le dernier script d'installation encapsule Bitcoin core et LITD dans des fichiers de service `systemd`. Cela les transforme en services d'arrière-plan qui démarrent au boot (`systemctl enable litd`). La vérification consiste à examiner les journaux d'état du service pour s'assurer que le noeud se synchronise correctement avec la Blockchain et que tous les sous-serveurs intégrés (Loop, Pool) sont actifs et communiquent.

# Section finale
<partId>90cfdd76-7deb-4162-87a5-24bb845ba786</partId>



## Évaluations et avis
<chapterId>dd13ca51-9c2c-4cb8-bdfc-c452f205229a</chapterId>


<isCourseReview>true</isCourseReview>


## Examen final

<chapterId>2a19c10e-ced6-11f0-8ab2-cf79e817a351</chapterId>
<isCourseExam>true</isCourseExam>

## Conclusion
<chapterId>8cf6f7c4-a520-40e6-a198-42fdd0d78f3b</chapterId>


<isCourseConclusion>true</isCourseConclusion>
