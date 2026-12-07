---
name: Maîtriser le développement sur Liquid
goal: Créer des applications sur Liquid à l'aide des outils pour développeurs, de Liquid Script et du langage de contrats intelligents Simplicity
objectives:
  - Comprendre le modèle de Liquid basé sur les UTXO par opposition aux approches EVM basées sur les comptes
  - Maîtriser les opcodes de Liquid Script et les capacités des covenants pour les transactions avancées
  - Développer des portefeuilles et mettre en œuvre des swaps atomiques avec LWK et des protocoles natifs
  - Écrire, tester et déployer des contrats intelligents avec Simplicity et SimplicityHL
---

# Votre parcours vers le développement d'applications sur Liquid

Dans ce cours, vous apprendrez à créer des applications sur le Liquid Network à partir de zéro. Nous commençons par le changement de modèle mental entre le développement de type EVM et l'approche de Liquid basée sur les UTXO, puis nous explorons en profondeur les opcodes de Liquid Script et les capacités des covenants qui permettent des types de transactions avancés.

Ce cours s'adresse à des développeurs confirmés qui souhaitent construire sur les sidechains de Bitcoin. Vous travaillerez avec le Liquid Wallet Kit (LWK), mettrez en œuvre des swaps natifs et inter-chaînes à l'aide de protocoles comme LiquiDex et Boltz, et apprendrez enfin Simplicity : le langage de contrats intelligents de nouvelle génération, conçu pour la vérification formelle et la sécurité. À la fin, vous serez en mesure de concevoir et de déployer des applications décentralisées sécurisées sur Liquid.

+++

# Introduction à Liquid et Elements
<partId>e2e76d70-2bde-4190-8ed1-17ee1a337bb5</partId>

## Aperçu de l'architecture et du modèle de gouvernance de Liquid
<chapterId>17650c4b-cd1f-4bc6-b490-708f92dc9306</chapterId>

![video](https://www.youtube.com/watch?v=d0TmI19Lkc8)

### Gouvernance et architecture du Liquid Network

Le Liquid Network est une solution de sidechain fédérée construite au-dessus de Bitcoin, conçue pour étendre les capacités de Bitcoin tout en conservant un lien étroit avec son code source et ses principes de fonctionnement. Avant d'entrer dans les détails techniques, il est essentiel de comprendre la relation entre Blockstream et la Fédération Liquid, car elle est souvent mal comprise. Blockstream est le fournisseur technique de la Fédération Liquid, auquel il fournit logiciels et matériel, mais n'a ni accès direct au Liquid Network ni contrôle sur celui-ci. Chaque opérateur de la fédération conserve son propre accès indépendant à ses fonctionnalités, ce qui crée une séparation entre le fournisseur de technologie et les opérateurs du réseau.

Le Liquid Network fonctionne avec Elements, qui est essentiellement Bitcoin core avec des extensions spécifiques. Les bases de code sont si proches qu'Elements peut synchroniser un noeud Bitcoin jusqu'à l'activation de Taproot en novembre 2021. Les légères différences qui empêchent une synchronisation complète au-delà de ce point tiennent au fait que Taproot a été activé séparément sur Liquid, après Bitcoin, ce qui entraîne des variations mineures, comme des opcodes exacts différents. Près de 80 % du code d'Elements provient directement de Bitcoin core, ce qui en fait une véritable extension plutôt qu'une implémentation distincte. Cette proximité répond à un objectif important : Liquid sert de terrain d'essai pour les nouvelles technologies de Bitcoin, Segwit ayant été testé dans Elements avant son déploiement sur Bitcoin.

La fédération fonctionne grâce à un mécanisme de consensus exigeant 11 signatures sur 15 pour qu'un bloc soit valide. La production de blocs suit un système de tourniquet (round-robin) : chaque minute, l'un des 15 fonctionnaires propose un bloc, les autres fonctionnaires le valident et le signent, puis tous combinent les signatures pour ajouter le bloc à la chaîne. Si un fonctionnaire est indisponible pendant son tour, ce tour est simplement ignoré et le fonctionnaire suivant poursuit le processus. Cette redondance intégrée signifie que le réseau peut tolérer des interruptions temporaires sans perturbation notable, la gestion de telles situations faisant partie de la résilience conçue pour le réseau.

### Transactions confidentielles et émission d'actifs

L'une des fonctionnalités les plus importantes qui distinguent Liquid de Bitcoin est l'émission native d'actifs. Les utilisateurs peuvent émettre leurs propres actifs au sein du réseau sans contrats intelligents ni outils de programmation spécialisés. Le réseau gère nativement tous les protocoles et toutes les transactions, ce qui signifie que chaque portefeuille qui prend en charge un actif peut en prendre en charge n'importe quel autre sans développement supplémentaire. Cette gestion native est particulièrement précieuse pour les applications financières et les titres, car elle élimine le besoin d'auditer les contrats intelligents de chaque nouvel actif, ce qui répond à l'un des principaux points faibles des chaînes basées sur l'EVM, où des audits constants n'empêchent toujours pas les vols.

Confidential transactions represent another cornerstone feature of the Liquid Network. When sending a transaction, observers can only see the UTXOs, sources, and destinations, similar to Bitcoin. However, both the asset type and the amount remain hidden from outside observers. This means a transaction swapping 10 Bitcoin for USDT appears identical to a simple payment between friends. The privacy implications extend beyond personal financial privacy to trading advantages, as no one can front-run transactions or determine address balances. This confidentiality was initially more expensive due to larger transaction sizes, roughly ten times bigger than non-confidential transactions. Recent protocol improvements through the Elements Improvement Proposal process have implemented discount CT, ensuring confidential and non-confidential transactions now cost exactly the same, removing any financial incentive to sacrifice privacy.

Le processus de peg-in permet aux utilisateurs d'amener des bitcoins sur le Liquid Network. Les utilisateurs reçoivent une adresse de pegging, y envoient leurs bitcoins et, après 102 blocs, peuvent réclamer l'équivalent en LBTC sur Liquid. L'exigence de 102 blocs est légèrement supérieure aux 100 confirmations que les mineurs de Bitcoin doivent attendre avant de dépenser leurs récompenses de minage, selon le principe que si cette mesure de sécurité suffit pour les mineurs, elle suffit pour la fédération. Le processus de peg-out est plus restreint, réservé aux seuls membres de la fédération, par mesure de sécurité contre d'éventuelles vulnérabilités inconnues. Les utilisateurs ordinaires peuvent tout de même reconvertir leurs LBTC en bitcoins grâce à des swaps atomiques sans confiance proposés par diverses entreprises, souvent plus rapidement qu'un peg-out direct, puisqu'ils passent généralement par Lightning.

### Structure de la fédération et modèle de sécurité

The Liquid Federation comprises several distinct roles with different capabilities. Wallet users can create transactions but cannot verify them independently since they typically use thin clients connecting to block explorers. Node operators run Elements nodes and continuously validate the chain. Federation members form a superset of the 15 functionaries and participate in governance decisions while also having the ability to perform actual peg-outs. Functionary operators run the specialized hardware called HSMs that handle the cryptographic keys for both block signing and the Bitcoin wallet controlling pegged funds.

Une critique courante de Liquid suggère que les opérateurs pourraient simplement extraire les clés et agir de façon malveillante. Or, les clés sont conservées dans des Hardware Security Modules qui empêchent tout accès direct, même avec la possession physique de l'appareil. Si rien ne peut être déclaré absolument impossible, extraire des clés d'un HSM est extraordinairement difficile et ne passerait pas inaperçu. Le modèle de sécurité garantit que, même si certains opérateurs devenaient malveillants, ils n'auraient toujours pas la possibilité d'accéder directement aux clés. Blockstream se complique délibérément la tâche en maintenant cette séparation, choisissant de faire les choses correctement plutôt que commodément.

La gouvernance de la fédération repose sur trois comités : le comité d'adhésion, qui décide de qui peut rejoindre la fédération, le comité de supervision, qui gère les contrôles internes et les processus de décision, et le comité technologique, qui travaille en étroite collaboration avec Blockstream sur les fonctionnalités techniques. Les modifications du protocole du réseau suivent le processus des Elements Improvement Proposals, calqué sur le système des BIP de Bitcoin. Cette approche structurée garantit la transparence et la contribution de la communauté aux modifications du réseau, tout en maintenant la stabilité exigée par les applications financières.

### Finalité des blocs et récupération d'urgence

Liquid offre une finalité des transactions en deux minutes, ce qui signifie qu'une fois qu'un bloc a une confirmation au-dessus de lui, la transaction ne peut plus jamais être remplacée ni réorganisée. Seul le bloc le plus haut peut théoriquement être remplacé par un autre bloc à la même hauteur, bien que cela ne se soit jamais produit en plus de trois millions de blocs. Cette garantie de finalité découle du modèle de sécurité des HSM, où chaque appareil ne signera jamais un bloc situé en dessous du dernier bloc qu'il a signé. La fédération ne peut pas s'entendre pour modifier cette règle, car cela nécessiterait de modifier le HSM lui-même, ce qui présente le même niveau de difficulté que l'extraction complète des clés.

Le portefeuille Bitcoin qui détient les fonds ancrés fonctionne selon un schéma multisignature 11 sur 15, avec un ajout important : après 4 032 blocs, soit environ quatre semaines, les UTXOs peuvent être dépensés par des clés d'urgence via une signature deux sur trois. Ce plan de secours garantit que, si un événement catastrophique rendait le réseau incapable de produire des blocs, les quelque 3 800 bitcoins actuellement présents sur le réseau pourraient être récupérés et restitués à leurs propriétaires. Toutefois, ce mécanisme d'urgence exige une maintenance constante, car la fédération doit balayer en continu ces UTXOs du côté Bitcoin, quel que soit le niveau des frais, afin d'éviter qu'ils ne deviennent un jour dépensables par les clés d'urgence. Les frais collectés sur Liquid, qui s'élèvent actuellement à environ trois bitcoins et demi après déduction des dépenses liées aux transactions côté Bitcoin, financent principalement ce processus de balayage plutôt que de générer un profit pour une quelconque partie.

## Aperçu de l'écosystème Liquid et de ses cas d'usage
<chapterId>f38b612c-358b-4008-89b0-c10296beed86</chapterId>

**No video: TBD**

# Liquid vs EVM : modèles mentaux
<partId>25f5d368-f564-4023-8102-ae48e8b5c6f4</partId>

## UTXO vs ABM, Liquid vs EVM, fonctionnalités natives
<chapterId>4af39f93-be2a-4e6d-9804-7007be46bccd</chapterId>

![video](https://www.youtube.com/watch?v=8Q1JPKvp7TE)

# Script Liquid et Opcodes de Covenant
<partId>543358ad-f8dc-421e-a7ef-c3ca739941b3</partId>

## Script Bitcoin vs Script Liquid, démo
<chapterId>40852b20-591b-442f-b1f8-10b5147e5da0</chapterId>

**No video: TBD**

## Analyse approfondie des Opcodes disponibles, cas d'usage et exemple de code commenté
<chapterId>a78be043-ac6b-4f27-bc71-b8198de7cf52</chapterId>

**No video: TBD**

# Aperçu des outils pour développeurs
<partId>4196370f-1e62-4515-af76-8a1430e9a603</partId>

## Aperçu des outils de développement Liquid : LWK, GDK, protocoles de swap, Simplicity, etc.
<chapterId>1a8fc4a3-a0ea-4cff-b1c1-5715aab1fbdd</chapterId>

**No video: TBD**

## Configuration de l'environnement, Nigiri, démo et autres outils pour démarrer
<chapterId>0b028459-3b98-486f-be3c-e55f8ba90593</chapterId>

**No video: TBD**

# Liquid Wallet Kit (LWK)
<partId>481107ee-bf8b-4b21-8578-25762869556f</partId>

## Aperçu des outils de Portefeuille Liquid (GDK), introduction à LWK
<chapterId>a59b7eb2-71b1-4149-bf27-8f3bda1f4049</chapterId>

![video](https://www.youtube.com/watch?v=a3MPR3-5xy0)

## Démo pas à pas de LWK, installation avec Cargo, CLI, liquidwebwallet.org
<chapterId>5ee78e63-5ff2-4fc7-8d00-f2192d15f6a9</chapterId>

**No video: TBD**

# Swaps Liquid natifs et inter-chaînes
<partId>c8918dad-0606-47b2-9436-ace981c2575f</partId>

## Swaps Liquid natifs et protocole LiquiDex
<chapterId>33efe303-7a94-468a-8665-15c3fddfdba9</chapterId>

![video](https://www.youtube.com/watch?v=miMz-5gF6qM&t=774s)

## Cross-chain Swaps, Boltz, HTLCs via Liquid Script, Atomic Swaps, Tapscript Opcodes
<chapterId>3d382f25-d917-4128-b524-5d228ca9a359</chapterId>

![video](https://www.youtube.com/watch?v=7D3jKD-ynnA)

## EVM vs Elements (Solidity vs Simplicity)
<chapterId>b60a18d9-2b39-4346-bcbd-20cb347cae34</chapterId>

**No video: TBD**

# Introduction à Simplicity et à Simplicity HL
<partId>5ccebdf5-2eda-4a59-bfd5-072a5f1edbda</partId>

## Introduction à Simplicity : histoire, philosophie et objectifs de conception
<chapterId>03ee73ff-8a5f-4cbd-9e9b-f90eb4bcc58b</chapterId>

**No video: TBD**

## Syntaxe de Simplicity, jets, combinateurs et exemples de contrats simples avec démo
<chapterId>2050afc0-5de1-4900-87b8-fd27a050960e</chapterId>

**No video: TBD**

# Écrire et tester des contrats SimplicityHL
<partId>784d251a-896f-4b04-9bcb-1fd093763aa5</partId>

## Définir la sémantique des contrats, vérification des types, interpréteur Simplicity HL
<chapterId>1e28fe14-3ffb-4bbe-ab7e-4d4dc284b332</chapterId>

**No video: TBD**

## Fonctionnalités de Liquid avec SimplicityHL (par ex. la confidentialité au sein des contrats)
<chapterId>f3855a4c-9826-4cfa-99dc-7ca3779afd3c</chapterId>

**No video: TBD**

# Créer des applications Simplicity
<partId>526bf638-3295-431e-9fb0-e07b6c5892ce</partId>

## Architectures de DApp : portefeuilles, attestations, actifs
<chapterId>c95aaabd-ed57-4ce9-adc4-375bfc01fcac</chapterId>

**No video: TBD**

## Bonnes pratiques de sécurité et vérification formelle
<chapterId>5f13beae-f09a-4f43-9713-43d350e16cc2</chapterId>

**No video: TBD**

# Section finale
<partId>ff916f68-42d3-45f3-beae-e1115768f5c0</partId>


## Avis et évaluations
<chapterId>45c1d7e4-9bfc-4acc-9a66-e4da66e72ca5</chapterId>


<isCourseReview>true</isCourseReview>

## Conclusion
<chapterId>cad281aa-aec6-4e8a-b1f3-48a3b923f917</chapterId>

<isCourseConclusion>true</isCourseConclusion>
