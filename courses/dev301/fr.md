---
name: System Programming Fundamentals
goal: Build a solid mental model of how computers work at the differents levels to reason about crashes, performance issues, and system behavior.
objectives:
  - Understand binary representation, encoding, and bitwise operations
  - Learn how CPUs, memory hierarchies, and GPUs function at a practical level
  - Explore kernel internals including boot process, syscalls, filesystems, and processes
  - Master userland concepts like file descriptors, permissions, IPC, and shell utilities
---

# Comprendre ce qui se passe sous le capot

La plupart des cours de programmation traitent le système d'exploitation, la mémoire et le matériel comme « le problème de quelqu'un d'autre ». Ce cours vous emmène dans ces couches, en utilisant Linux comme point de référence clair pour explorer des idées qui s'appliquent à tous les systèmes.

Ce cours s'adresse aux développeurs qui veulent comprendre comment les ordinateurs fonctionnent réellement d'un point de vue pratique, que vous déboguiez des plantages, étudiiez des problèmes de performance, ou soyez simplement curieux de savoir ce qui se passe sous votre code.

À la fin du cours, vous devriez disposer d'un modèle mental solide de la représentation binaire, du comportement du CPU et de la mémoire, des rouages du noyau et des concepts de l'espace utilisateur, ce qui vous donnera les outils pour raisonner sur le comportement du système au lieu de le considérer comme de la magie.

+++

# Introduction 
<partId>6dbe60be-7ae9-4831-ad9a-f750d605cdf7</partId>

## Présentation du cours 
<chapterId>0a9dc35c-055e-4e6c-b3f5-14e3c1496180</chapterId>

### Bienvenue

Ce cours vise à vous mettre à l'aise avec les parties d'un ordinateur que la plupart des cours de programmation traitent comme « le problème de quelqu'un d'autre ». Quand on parle de « programmation système », on désigne généralement les couches logicielles qui restent proches du système d'exploitation et de la machine. C'est le domaine où les détails comptent.

Nous utiliserons Linux comme principal point de référence, car, étant open source, il expose ces couches de manière relativement directe, et parce qu'une grande partie des concepts et de la terminologie de la programmation système est plus facile à expliquer avec un système d'exploitation concret en tête. L'objectif n'est pas de faire de vous un administrateur Linux, ni de vous enseigner des « astuces Linux » ; il s'agit d'utiliser Linux comme un exemple clair d'idées que l'on retrouve aussi ailleurs.

Ce cours est axé sur la théorie. On ne vous demandera pas de construire des projets, ni de mettre en place un environnement de développement compliqué. Le cours vise plutôt à vous donner un modèle mental utilisable : lorsque vous serez plus tard confronté à un plantage, à un étrange problème de performance, à un problème de permissions ou à un format de fichier déroutant, vous aurez une façon de raisonner sur ce qui peut se passer et sur les questions à poser ensuite. Pour que cela soit possible, les explications prendront le temps de revenir sur les définitions, sur la manière dont les conventions se sont formées et sur les compromis qui ont conduit aux systèmes que nous utilisons aujourd'hui.

Ce cours s'adresse aux débutants, mais il n'est pas « sans friction ». Certaines parties vous sembleront plus lentes que les contenus de programmation habituels, car nous serons attentifs aux fondations. La contrepartie, c'est que des sujets ultérieurs qui semblent souvent relever de la « magie » (où va la mémoire, ce qu'est vraiment un fichier, pourquoi les permissions comptent, pourquoi les performances changent) finiront par vous paraître logiques plutôt que superstitieux.

### Ce que vous allez apprendre

À la fin de ce cours, vous serez capable de :

- **Lire des données au niveau binaire** : comprendre comment les nombres et le texte sont encodés sous forme de bits et d'octets, les manipuler avec des opérations bit à bit, et reconnaître d'autres encodages courants.
- **Visualiser le fonctionnement du matériel** : construire un modèle pratique du CPU, de la hiérarchie de la mémoire et du GPU.
- **Comprendre ce que fait le noyau** : suivre le processus de démarrage depuis le BIOS, et voir comment les appels système, les pilotes, les systèmes de fichiers et les bibliothèques système s'articulent.
- **Raisonner sur les processus et la mémoire** : comment les processus sont organisés, ce que sont les segments de mémoire, et comment fonctionnent la sécurité et la gestion de la mémoire.
- **Vous repérer dans l'espace utilisateur** : pourquoi « tout est fichier », comment les permissions, les processus et les descripteurs de fichiers sont liés, et comment les processus communiquent.
- **Utiliser le shell en comprenant ce que vous faites** : le shell Unix, les utilitaires de base, les variables d'environnement et les répertoires courants d'un système Linux.

### Programme

Nous parcourrons quatre grandes surcouches, une par partie :

**Partie 1, niveau binaire.** Comment l'information est représentée et manipulée sous forme de bits et d'octets : les bases, l'encodage des nombres et du texte, le travail au niveau binaire et les autres types d'encodage.

**Part 2, Hardware level.** The practical model of how CPUs and memory behave: a general hardware model, the central processing unit, memory, and the graphics processing unit.

**Partie 3, niveau noyau.** Le cœur privilégié qui contrôle les ressources et expose les appels système : le processus de démarrage, le noyau et ses pilotes, le système de fichiers, les bibliothèques système, les processus, les segments de mémoire et la sécurité de la mémoire.

**Partie 4, niveau utilisateur.** Les programmes, bibliothèques, shells et conventions qui rendent un système Linux agréable à utiliser : les fichiers, les permissions et les descripteurs de fichiers, la communication inter-processus, le shell Unix et les utilitaires de base, et les répertoires courants.

Vous n'avez pas besoin d'être expert dans l'un de ces domaines pour commencer ; le cours est structuré de sorte que chaque surcouche rende la suivante moins mystérieuse.

Si vous avancez section par section, vous serez surpris de voir à quelle vitesse les « parties mystérieuses » d'un ordinateur commencent à vous sembler familières. Alors ouvrez la section suivante, suivez le fil, et autorisez-vous à être parfois perdu : commençons !

### À propos de l'auteur du cours

**[Simone Butera](https://planb.academy/professors/simone-butera)** est ingénieur logiciel, spécialisé dans le développement open source et les technologies pair-à-pair. Il est également très passionné par la DX (developer experience, l'expérience développeur) et la conception de langages de programmation.

# Niveau binaire
<partId>b619d518-8ae9-468d-a23f-886250977462</partId>


## Les bases
<chapterId>338f0a6e-f28d-4c09-8ea7-82a5d1a707ad</chapterId>

Les logiciels modernes ont une variété incroyable de cas d'usage. 

Nous utilisons des logiciels pour communiquer d'un pays à l'autre, pour naviguer sur les routes, pour lire des films, pour modéliser les contraintes physiques des bâtiments et des véhicules, pour simuler des réalités virtuelles dans les jeux vidéo, etc.

Les ingénieurs logiciels recherchent souvent des _interfaces uniformes_ : des moyens de représenter les données dans un format que tous ces programmes différents peuvent digérer, ce qui leur permet de communiquer et d'interopérer entre eux. 

Par exemple, lorsque vous naviguez vers une page web en tant qu'utilisateur, vous l'ouvrez avec votre navigateur ; mais lorsque vous créez votre propre site web, vous voudrez peut-être modifier votre page avec un éditeur de texte. Les pages web sont donc écrites sous forme de documents *html*, que votre éditeur de texte peut modifier comme du texte ordinaire, mais que votre navigateur peut afficher sous forme d'applications web interactives. C'est un exemple d'interface uniforme avec laquelle le navigateur comme l'éditeur de texte peuvent interagir.

![Schéma : un navigateur et un éditeur de texte travaillent tous deux avec le même document HTML, exemple d'interface uniforme.](assets/en/1.webp)

Au niveau le plus bas, pratiquement tous les logiciels modernes reposent sur une seule interface universelle : le code binaire.

![Le code binaire au centre, relié aux fichiers texte, aux applications, aux supercalculateurs, à l'IA, à Internet, aux jeux, aux fichiers multimédias et à la cryptographie.](assets/en/2.webp)

La plus petite unité de code binaire est le chiffre binaire, alias **Bit**. 

Son rôle est de conserver un **état**, pour indiquer l'une des multiples possibilités.

Un Bit n'a que deux états possibles, qui peuvent être représentés par 0 et 1. Il a été choisi parce qu'il est plus facile à implémenter en matériel qu'une unité à 3 (ou 4, ou 5...) états. Mais n'ayant que 2 états possibles, il ne peut pas contenir beaucoup d'information. Vous pourriez représenter une seule valeur binaire avec un Bit, par exemple :

```
yes = 1

no = 0
```

Mais ce n'est pas très utile. On a donc tendance à regrouper les Bits en blocs plus grands, comme les **octets**. Il y a eu beaucoup de débats sur le nombre de Bits qu'un octet devrait contenir, mais la technologie moderne a convergé vers 8 Bits.

Pratiquement tout dans votre ordinateur (fichiers texte, images, vidéos, exécutables, etc.) est stocké sous forme de code binaire, en séquences d'octets.

Si vous y réfléchissez, cela rend le binaire en lui-même très difficile à déchiffrer. Si je vous donne simplement une énorme séquence binaire, comment sauriez-vous s'il s'agit d'un film ou d'un programme ? Les deux sont représentés sous forme de code binaire !

C'est pourquoi les logiciels emploient diverses méthodes pour étiqueter les séquences binaires et leur donner un contexte : au niveau de l'OS (système d'exploitation), les fichiers ont généralement une certaine extension (comme `.txt` ot `.exe`) ; les langages de programmation ont généralement un **système de types**, qui permet au compilateur de savoir « ceci est un entier », « celui-là est un pointeur vers une fonction », etc.

Différentes données peuvent être encodées de différentes manières. Lorsque vous écrivez un programme, vous pouvez concevoir votre propre façon d'encoder les données.

### Champs de bits et drapeaux binaires

L'exemple le plus simple d'encodage personnalisé est probablement celui des **champs de bits**.

Supposons que vous cherchiez un appartement dans votre ville, avec une liste de critères :

- It comes already furnished
- Il ne coûte pas trop cher
- Il n'est pas trop loin d'une station de bus
- It has air conditioning
- Il se trouve dans un quartier sûr de la ville
- It has wifi

Vous pouvez utiliser un octet pour chaque appartement afin d'enregistrer lesquelles de ces conditions il remplit, et un Bit pour chaque condition, en utilisant 1 pour indiquer que la caractéristique est présente dans l'appartement, et 0 pour indiquer qu'elle est absente. Par exemple, imaginons que vous trouviez un appartement qui satisfait 5 de vos critères, mais n'a pas de climatisation :

| critère                             | Cet appartement le satisfait-il ? | valeur binaire |
|-------------------------------------|---------------------------------|--------------|
| Il est déjà meublé                  | oui                               | 1              |
| Il ne coûte pas trop cher           | oui                               | 1              |
| Il n'est pas trop loin d'une station de bus | oui                        | 1              |
| It has air conditioning             | no                              | 0            |
| C'est dans un quartier sûr de la ville | oui                             | 1            |
| It has wifi                         | yes                             | 1            |
|                                     |                                 | 0            |
|                                     |                                 | 0            |

Comme vous n'avez que 6 critères et qu'un octet compte 8 Bits, les deux derniers Bits restent inutilisés (peu importe qu'ils valent 1 ou 0). Cette structure dans son ensemble s'appelle un **champ de bits** (qui, dans cet exemple, a été construit avec un seul octet, mais pourrait inclure davantage d'octets si nécessaire). Dans ce cas, on dit que le champ de bits possède 6 **drapeaux binaires** (*bitflags*), un pour chaque question.

![L'octet 00110111 comme champ de bits : chaque bit est un indicateur pour une exigence d'appartement, la climatisation vaut 0, les deux bits de poids fort sont inutilisés.](assets/en/3.webp)

Voilà beaucoup d'informations rassemblées dans un seul octet !

Les champs de bits sont extrêmement utiles pour encoder des informations propres à un programme dans un très petit nombre de Bits, mais la plupart du temps, nous voulons encoder des types d'informations couramment utilisés dans de nombreux programmes différents, comme les nombres ou le texte. Pour ceux-ci, il existe une variété d'encodages standards, comme nous le verrons dans les prochaines leçons.


## Encoder les nombres et le texte
<chapterId>b7361f2e-7f34-49a6-86fd-cf5e5d47ec9a</chapterId>

### Les entiers

Dans le système décimal, chaque chiffre a une valeur 10 fois supérieure à celle du suivant, par exemple dans le nombre `134725` (cent trente-quatre mille sept cent vingt-cinq) :
- le chiffre `1` seul vaut _1_, mais en raison de sa position, sa valeur est multipliée par 100000 
- le chiffre `3` voit sa valeur multipliée par 10000
- le chiffre `4` voit sa valeur multipliée par 1000
- le chiffre `7` voit sa valeur multipliée par 100
- le chiffre `2` voit sa valeur multipliée par 10
- le chiffre `5` voit sa valeur multipliée par 1

```
1 * 100000 = 100000
3 * 10000  =  30000
4 * 1000   =   4000
7 * 100    =    700
2 * 10     =     20
5 * 1      =      5
-------------------
total      = 134725
```

La façon la plus simple de représenter des entiers positifs en binaire est de suivre le même schéma et d'attribuer à chaque Bit une valeur égale à 2 fois celle du suivant, comme ceci :

|      |     |     |     |    |    |    |    |
|------|-----|-----|-----|----|----|----|----|
| *128 | *64 | *32 | *16 | *8 | *4 | *2 | *1 |

(Comme vous pouvez le constater, la valeur de chaque Bit suit la même progression que les puissances de 2)

Par exemple, le nombre `0` serait représenté ainsi :

| 0    	| 0   	| 0   	| 0   	| 0  	| 0  	| 0  	| 0  	| total 	|
|------	|-----	|-----	|-----	|----	|----	|----	|----	|-------	|
| *128 	| *64 	| *32 	| *16 	| *8 	| *4 	| *2 	| *1 	| 0     	|

Le nombre `5` serait représenté comme 4+1 :

| 0    	| 0   	| 0   	| 0   	| 0  	| 1  	| 0  	| 1  	| total 	|
|------	|-----	|-----	|-----	|----	|----	|----	|----	|-------	|
| *128 	| *64 	| *32 	| *16 	| *8 	| *4 	| *2 	| *1 	| 5     	|

`100` would be represented as 64+32+4:

| 0    	| 1   	| 1   	| 0   	| 0  	| 1  	| 0  	| 0  	| total 	|
|------	|-----	|-----	|-----	|----	|----	|----	|----	|-------	|
| *128 	| *64 	| *32 	| *16 	| *8 	| *4 	| *2 	| *1 	| 100   	|

Avec ce système, le plus grand nombre que nous pouvons représenter en activant tous les Bits d'un seul octet (`11111111`) est 255. Pour des nombres plus grands, il faudrait utiliser plus d'un octet. Les tailles courantes pour les nombres sont 2 octets (16 Bits), 4 octets (32 Bits) et 8 octets (64 Bits). Chaque Bit ajouté peut contenir le double de la valeur du précédent. 64 Bits suffisent pour stocker le nombre 18 446 744 073 709 551 615 !

La façon la plus intuitive consiste à ordonner les octets comme les bits, avec l'octet de poids « le plus fort » (le plus grand) en premier et celui de poids « le plus faible » (le plus petit) en dernier. C'est ce qu'on appelle `big endianness`. 

De nombreux systèmes logiciels (comme les protocoles Internet TCP/IP, le format jpeg ou le bytecode Java) utilisent `big endianness`. La plupart des processeurs modernes (comme les x86 et la plupart des puces ARM) stockent cependant les nombres en mémoire en `little endianness`, avec l'octet de poids le plus faible en premier.

Prenons par exemple le nombre `512`. En notation big-endian, il pourrait être représenté par la chaîne binaire `00000010 00000000`, avec le 7ᵉ Bit du premier octet portant la valeur. En effet, les Bits du premier octet peuvent contenir des nombres plus grands que ceux du second octet, tout comme les premiers Bits d'un octet portent plus de valeur que les derniers.

Mais en notation little-endian, les octets seraient inversés, ce qui donnerait `00000000 00000010`, avec le dernier octet portant le Bit qui contient la valeur. Les deux notations sont courantes : chaque fois que vous lisez des nombres depuis un fichier, un message réseau ou la mémoire, vérifiez donc laquelle est utilisée.

Et si nous voulions représenter des nombres négatifs ? Nous pourrions simplement dédier le premier Bit de notre séquence binaire à indiquer si le nombre est négatif. C'est la distinction entre entiers « non signés » et « signés ». Lorsque l'on parle d'« entiers non signés », il s'agit d'un encodage numérique qui ne peut représenter que des nombres positifs, puisque tous les Bits sont consacrés à la valeur du nombre. Les entiers signés, en revanche, nous permettent de stocker aussi des nombres négatifs, en dédiant un Bit à l'enregistrement du signe positif ou négatif de la valeur. Le compromis est que les entiers signés ont un Bit de moins pour contenir la valeur, et peuvent donc stocker des nombres plus petits ; par exemple, le plus grand nombre que l'on peut stocker dans un octet non signé est 255 (comme mentionné plus haut), donc la plage d'un octet non signé va de 0 à 255 ; cela fait 256 états possibles. En répartissant ces 256 états entre positifs et négatifs, un octet signé peut stocker les nombres de -128 à 127.

Les langages de programmation modernes proposent de nombreux types d'entiers, par exemple en Rust on a `i8`, `i16`, `i32`, `i64`, `i128` (pour stocker des entiers signés sur 8 Bits, 16 Bits, 32 Bits, etc.), et leurs équivalents non signés `u8`, `u16`, `u32`, `u64`, `u128`. 

### Forme hexadécimale

Lorsque nous commençons à travailler avec des encodages qui nécessitent beaucoup d'octets, il devient fastidieux de les visualiser sous forme de longues chaînes de 0 et de 1. Par exemple, voici un encodage `u32` du nombre `3224443499` :

```
11000000 00110001 00011010 01101011
```
Plutôt difficile à visualiser pour des humains. C'est pourquoi les programmeurs écrivent souvent le binaire en format **hexadécimal**. Nous pouvons regrouper quatre Bits en un seul symbole, comme ceci :

```
0000 -> 0
0001 -> 1
0010 -> 2
0011 -> 3
0100 -> 4
0101 -> 5
0110 -> 6
0111 -> 7
1000 -> 8
1001 -> 9
1010 -> a
1011 -> b
1100 -> c
1101 -> d
1110 -> e
1111 -> f
```

Nous utilisons 16 symboles (les chiffres de `0` à `9` et les lettres de `a` à `f`) pour créer un encodage hexadécimal (du mot grec « hexadeca », qui signifie seize).

Donc, si nous prenons la chaîne de 32 Bits précédente

```
11000000 00110001 00011010 01101011
```

et que nous la découpons en huit segments de 4 Bits

```
1100
0000
0011
0001 
0001
1010 
0110
1011
```

et que nous attribuons à chaque segment le symbole hexadécimal correspondant

```
1100 -> c
0000 -> 0
0011 -> 3
0001 -> 1
0001 -> 1
1010 -> a
0110 -> 6
1011 -> b
```

l'encodage u32 du nombre `3224443499` peut désormais être représenté par la chaîne hexadécimale `c031 1a6b`. Cela facilite grandement la comparaison avec d'autres nombres ; par exemple, si nous voulons comparer ce nombre avec le nombre `3214443499`, nous aurions ceci en forme binaire :

```
11000000 00110001 00011010 01101011
10111111 10011000 10000011 11101011
```

Et ceci en forme hexadécimale :

```
c031 1a6b
bf98 83eb
```

L'hexadécimal est particulièrement utile lorsque vous devez jeter un coup d'œil rapide à d'énormes séquences binaires, comme celles utilisées pour les fichiers. De nombreux programmes permettent de faire un « hex dump » de données binaires, c'est-à-dire de les afficher sous forme hexadécimale.

### Les nombres réels

Jusqu'ici, nous avons vu comment encoder des entiers positifs et négatifs. Mais qu'en est-il des nombres réels ?

Une façon simple de les encoder pourrait être de dédier les 4 premiers Bits d'un octet à la partie entière, et les 4 derniers à la partie fractionnaire. Nous pourrions attribuer aux Bits une valeur comme ceci :

|      |     |     |     |      |      |      |       |
|------|-----|-----|-----|------|------|------|-------|
| *8   | *4  | *2  | *1  | *1/2 | *1/4 | *1/8 | *1/16 |

Ainsi, si nous voulions représenter la valeur 5,75, nous l'encoderions comme suit

|  0   |  1  |  0  |  1  |   1  |   1  |   0  |   0   |
|------|-----|-----|-----|------|------|------|-------|
| *8   | *4  | *2  | *1  | *1/2 | *1/4 | *1/8 | *1/16 |

```
(1 * 4) + (1 * 1) + (1 * 1/2) + (1 * 1/4) =
(4)     + (1)    +  (0.5)     + (0.25) = 
5.75
```
`01011100` = `5.75`

La virgule serait donc située après les 4 premiers Bits ; vous pouvez considérer `01011100` comme s'il s'agissait de `0101.1100`

C'est ce qu'on appelle une représentation en **virgule fixe**. Un problème avec une approche aussi simple est qu'il existe une infinité de nombres réels entre deux entiers adjacents, et que non seulement 8 Bits ne pourraient représenter qu'une petite plage entre 0,0625 (avec `00000001`) et 15,9375 (avec `11111111`), mais cela omettrait aussi beaucoup de nombres très courants, comme par exemple 0,3, qui ne peut pas être représenté avec cette méthode. Regardez : nous pouvons représenter 0,25 avec `00000100`

|  0   |  0  |  0  |  0  |   0  |   1  |   0  |   0   |
|------|-----|-----|-----|------|------|------|-------|
| *8   | *4  | *2  | *1  | *1/2 | *1/4 | *1/8 | *1/16 |

Mais si nous basculons le dernier Bit pour obtenir un nombre légèrement plus grand, nous obtenons

|  0   |  0  |  0  |  0  |   0  |   1  |   0  |   1   |
|------|-----|-----|-----|------|------|------|-------|
| *8   | *4  | *2  | *1  | *1/2 | *1/4 | *1/8 | *1/16 |

`00000101`, qui a pour valeur 0,3125. Tout nombre réel compris entre 0,25 et 0,3125, entre `00000100` et `00000101`, ne peut pas être représenté avec cet encodage en virgule fixe sur 8 Bits. Il nous faudrait utiliser beaucoup plus de Bits pour obtenir quelque chose d'utile. Et que dire des nombres réels négatifs ? 

Pour cette raison, et pour d'autres, la technique la plus couramment utilisée pour encoder les nombres réels sur les ordinateurs modernes est différente. Nous utilisons des nombres à **virgule flottante**.

Connaissez-vous la *notation scientifique* des nombres ? C'est une façon d'exprimer des nombres très grands ou très petits de manière concise, sous la forme d'un nombre plus simple multiplié par une puissance de 10. Par exemple, le nombre 12 100 000 000 pourrait s'écrire

`1.21 × 10¹⁰` (ou simplement `1.21e10` pour éviter d'avoir à saisir des caractères spéciaux)

et le nombre 0,000 000 142 03 pourrait s'écrire

`1.4203 × 10⁻⁷` (or `1.4203e-7`)

Le premier nombre de ces expressions s'appelle la **mantisse** et le second l'**exposant**.

|               	| mantissa 	| exponent 	|
|---------------	|----------	|----------	|
| 1.21 × 10¹⁰   	| 1.21     	| 10¹⁰     	|
| 1.4203 × 10⁻⁷ 	| 1.4203   	| 10⁻⁷     	|

Les nombres à virgule flottante fonctionnent de façon similaire. 

Les nombres à virgule flottante en simple précision (parfois appelés simplement **floats**, ou **f32**) sont stockés sur 32 Bits de mémoire et consacrent 1 Bit au signe, 8 Bits à l'exposant et 23 Bits à la mantisse.


Les nombres à virgule flottante en double précision (aussi appelés **double** ou **f64**) sont stockés sur 64 Bits de mémoire et consacrent 1 Bit au signe, 11 Bits à l'exposant et 52 Bits à la mantisse.

Ces formats nous permettent d'encoder une gamme gigantesque de nombres, mais il est important de se rappeler que nous essayons toujours de simuler quelque chose d'infini (l'ensemble des nombres réels, dont il existe une infinité entre chaque paire d'entiers adjacents) à l'aide d'une ressource finie (une chaîne binaire de 4 ou 8 octets, bien maigre). C'est pourquoi les nombres à virgule flottante peuvent se comporter de façon contre-intuitive.

Par exemple, si vous utilisez des flottants de 32 bits et que vous essayez de calculer `251000.0 + 0.1`, vous vous attendez à obtenir `251000.1`, mais vous obtiendrez en réalité `251000.093750`, toujours à cause des écarts infinis entre les entiers qu'il est impossible de couvrir exhaustivement ; l'encodage vous donnera simplement la meilleure approximation possible.

### Texte

Le premier grand standard d'encodage du texte fut l'ASCII (American Standard Code for Information Interchange). C'est un format dans lequel les caractères de texte sont stockés sur 7 bits, ce qui permet 128 (2^7) caractères possibles. Par exemple, la lettre majuscule `M` peut être représentée par `01001101` ; l'arobase `@` est `01000000`, et ainsi de suite. Les 32 premiers des 128 caractères étaient des « caractères de contrôle » spéciaux, comme « End of Transmission », et les 96 restants étaient des caractères imprimables (95, plus le caractère de contrôle DEL) comme les lettres latines, les chiffres et quelques symboles courants comme `#` ou `+`.

L'ASCII a été développé dans les années 1960, et presque tout, tant côté matériel que logiciel, a changé depuis. Le texte utilisé dans les logiciels modernes comprend des caractères d'alphabets non latins (comme `Ж`) et des émojis (comme `😀`). L'ASCII s'est révélé extrêmement limité dans sa couverture ; pour cette raison, un standard plus complexe a été développé : **Unicode**.

Unicode s'apparente plutôt à un méta-encodage ; il définit un modèle abstrait du texte, qui peut être implémenté de différentes façons.
Le modèle abstrait est principalement un ensemble de **graphèmes** et de **points de code**. Un graphème est ce que nous voyons comme un seul caractère à l'écran, auquel peuvent correspondre un ou plusieurs points de code. Par exemple, le graphème `à` est formé par la combinaison d'un point de code pour la lettre « a » et d'un point de code pour l'accent. Unicode dispose d'un espace potentiel de 1 114 112 points de code, bien que la grande majorité d'entre eux n'aient pas encore été attribués (le comité voulait être certain de ne plus jamais manquer de place cette fois-ci).


Ce modèle abstrait peut être implémenté dans différents encodages. Le plus courant est **UTF-8**, celui que la plupart des pages web utilisent. 

UTF-8 est optimisé pour économiser de l'espace. Il implémente les points de code Unicode sous forme de chaînes binaires de taille variable, de 1 à 4 octets. Par exemple, les 128 caractères de l'ASCII sont stockés exactement comme en ASCII ; et le premier bit (celui que l'ASCII n'utilise pas, rappelez-vous qu'il n'utilisait que 7 bits et qu'un octet en compte 8) sert à signaler que le point de code ne fait pas partie des 128 caractères ASCII. Cela signifie que si un fichier UTF-8 n'utilise que des caractères compatibles avec l'ASCII, il pourra être traité même par d'anciens logiciels antérieurs à cet encodage.

Les premiers bits d'une unité de code UTF-8 indiquent combien d'octets seront utilisés pour représenter ce point de code :

```
if it starts with 0 -> 1 byte, ASCII character
if it starts with 110 -> 2 bytes, covers most languages
if 1110 -> 3 bytes, covers East Asian languages like Chinese 
if 11110 -> 4 bytes, covers emojis and other stuff
```

UTF-8 est compact, rétrocompatible, et il répond à nos besoins modernes. Il a toutefois ses propres problèmes, qui découlent de la longueur si flexible de ses points de code.

Comme en ASCII chaque caractère avait la même taille, la correspondance entre les caractères et la représentation binaire était assez intuitive. « hello » compte 5 lettres, et en ASCII il faut 5 octets pour le représenter. Si je demande à mon code de me donner son deuxième caractère, il lui suffit de prendre la position en mémoire du premier caractère de la chaîne, de passer à l'octet suivant, et il trouvera « e ». 

Cela ne fonctionne pas avec les chaînes UTF-8 modernes. Si vous avez une chaîne `"hello 😀"` et que vous essayez d'accéder à ses octets en séquence en C moderne, vous obtiendrez :

```
h
e
l
l
o

�
```
Pourquoi `�` ? Vous avez atteint le premier des 4 octets qui forment l'émoji `😀`, et qui n'ont aucun graphème pour les représenter isolément. En fait, si vous continuez à afficher la chaîne octet par octet, vous obtiendrez

```
h
e
l
l
o

�
�
�
�
```
Ces `����` correspondent aux 4 octets qui se combinent pour former `😀`, mais si vous essayez de les afficher individuellement, il n'y a aucun moyen de les afficher correctement. Vous essayez d'afficher 1/4 de l'émoji, c'est pourquoi vous obtenez `�.

Cela peut créer de la confusion et, surtout, rend plus difficile l'optimisation des performances de la manipulation de texte dans les programmes, puisqu'on ne peut pas simplement sauter d'un endroit à l'autre d'une chaîne à sa guise : il faut les traiter dans l'ordre où elles ont été écrites.

Un encodage alternatif qui tente de résoudre ce problème est **UTF-32**, qui stocke chaque point de code sous forme d'entier de 32 bits. Cela occupe beaucoup d'espace, mais permet aux programmes de sauter directement au *n*-ième caractère d'une chaîne comme ils le faisaient avec l'ASCII, puisque chaque point de code est toujours représenté par un entier de 32 bits... sauf que, comme mentionné précédemment, un graphème Unicode visible n'est pas nécessairement représenté par un seul point de code. Par exemple, l'émoji famille `👨‍👩‍👦` est un graphème composé de 5 points de code, et si vous essayez d'y accéder un par un, vous aurez encore quelques surprises étranges.

Il existe d'autres façons de représenter Unicode en mémoire, et de nombreuses manières d'accéder à ses composants et de les manipuler. Différents langages de programmation ont opté pour différentes solutions, mais UTF-8 est de loin le plus courant.


## Opérer au niveau binaire
<chapterId>ecb07e5f-04d9-4573-abcf-36bf06c34f5c</chapterId>

### Opérations bit à bit

Jusqu'ici, nous avons vu comment divers types de données peuvent être encodés en chaînes binaires. Les langages de programmation nous fournissent des opérateurs capables de manipuler les données encodées dans ces chaînes binaires, par exemple `+` pour additionner des nombres. Mais que faire si nous voulons manipuler directement le code binaire ?

Par exemple, le nombre `6` peut être encodé dans un octet sous la forme `00000110`. Je peux manipuler ce nombre en C avec `+`, `-`, `*`, `/`, `%`. Mais que faire si je veux manipuler l'octet sous-jacent `00000110` qui le représente ?

C'est pourquoi de nombreux langages nous fournissent des **opérateurs bit à bit**. Examinons quelques-uns de ceux disponibles en C, en utilisant le type entier de 8 bits `uint8_t` défini dans `stdint.h` comme format binaire des opérandes :

### ET bit à bit

Le ET bit à bit est représenté par le symbole `&`.

Il compare deux nombres bit à bit et renvoie une nouvelle valeur dont seuls les bits qui valaient `1` dans les deux nombres d'origine sont mis à `1`. 

Par exemple, si 6 est `00000110` et 4 est `00000100`, le seul bit qu'ils ont tous deux à 1 est le troisième en partant de la droite, celui de valeur 4. Donc `6 & 4 == 4`.

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t x = 6;     // encoded as 00000110
    uint8_t y = 4;     // encoded as 00000100
    uint8_t z = x & y; //     equals 00000100, which is 4

    printf("%u", z); // prints "4"
}
```

### OU bit à bit

Le OU bit à bit est représenté par le symbole `|`.

Il compare deux nombres bit à bit et renvoie une nouvelle valeur dont tous les bits qui valaient `1` dans l'un ou l'autre des nombres d'origine sont mis à `1`. 

Par exemple, si 6 est `00000110` et 3 est `00000011`, vous obtiendrez `00000111`, qui a pour valeur 7. Donc `6 | 3 == 7`.

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t x = 6;     // encoded as 00000110
    uint8_t y = 3;     // encoded as 00000011
    uint8_t z = x | y; //     equals 00000111, which is 7

    printf("%u", z); // prints "7"
}
```

### XOR bit à bit

Le XOR bit à bit est représenté par le symbole `^`.

Il compare deux nombres bit à bit et renvoie une nouvelle valeur dont les bits mis à `1` sont ceux dont la valeur différait dans les nombres d'origine. 

Par exemple, si 3 est `00000011` et 1 est `00000001`, il s'agit de la même chaîne binaire, sauf pour le deuxième bit en partant de la droite, qui n'est mis à `1` que dans l'une des deux. Vous obtiendrez donc `00000010`, qui a pour valeur 2. Donc `3 ^ 1 == 2`.

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t x = 3;     // encoded as 00000011
    uint8_t y = 1;     // encoded as 00000001
    uint8_t z = x ^ y; //     equals 00000010, which is 2

    printf("%u", z); // prints "2"
}
```

### NON bit à bit

Le NON bit à bit est représenté par le symbole `~`.

Il prend un nombre et inverse tous ses bits.

Par exemple, si 13 est `00001101`, son inversion sera `11110010`, qui a pour valeur 242. Donc `~13 == 242`.

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t x = 13;     // encoded as 00001101
    uint8_t y = ~x;     //     equals 11110010, which is 242

    printf("%u", y);  // prints "242"
}
```

### Masques de bits

Un **masque de bits** est un motif binaire que nous utilisons avec les opérateurs bit à bit pour manipuler des bits spécifiques dans un champ de bits.

Reprenons l'exemple de l'appartement utilisé précédemment, en numérotant les bits de droite à gauche :

* first bit  = furnished
* deuxième bit = assez bon marché
* troisième bit  = proche d'un arrêt de bus
* quatrième bit = climatisation
* cinquième bit  = quartier sûr
* sixth bit  = wifi
* deux derniers bits = inutilisés

Ainsi, un appartement qui satisfait toutes les exigences serait représenté par le champ de bits `00111111`. Un masque de bits représentant le concept « il est proche d'un arrêt de bus » serait `00000100`.

### Mettre un bit à 1 (activer une caractéristique)

Supposons que nous partions de `00000000` (aucune caractéristique), et que nous découvrions que l'appartement dispose du wifi (sixième bit en partant de la droite).
Nous pouvons **mettre à 1** ce bit en créant un masque de bits où seul ce bit vaut 1 (`00100000`) et en utilisant le **OU bit à bit (`|`)** pour le combiner avec le champ de bits d'origine de l'appartement.

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t apartment = 0b00000000;  // no features
    uint8_t WIFI_MASK = 0b00100000;  // only sixth bit set

    apartment = apartment | WIFI_MASK;  // turn on wifi bit, obtain 00100000 which is 32

    printf("%u\n", apartment); // prints "32"
}
```

Maintenant, le champ de bits de l'appartement est `00100000`, ce qui signifie « a le wifi ».

### Mettre un bit à 0 (désactiver une caractéristique)

Supposons que l'appartement ait le wifi et la climatisation, donc que son champ de bits soit `00101000`

mais nous nous rendons compte que le wifi ne fonctionne pas vraiment, et nous voulons donc **désactiver** le sixième bit.
Nous pouvons y parvenir en créant un masque composé uniquement de 1 sauf pour ce bit (`11011111`) et en utilisant le **ET bit à bit (`&`)** sur le champ de bits de l'appartement afin de basculer ce bit, tout en conservant à 1 les autres bits qui avaient cette valeur.

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t apartment = 0b00101000;  // wifi + AC
    uint8_t NO_WIFI_MASK = 0b11011111; // everything except sixth bit

    apartment = apartment & NO_WIFI_MASK;  // clear wifi bit, obtain 00001000 which is 8

    printf("%u\n", apartment); // prints "8"
}
```

Le champ de bits de l'appartement est maintenant `00001000`, ce qui signifie « a la climatisation ».

### Basculer un bit (l'inverser)

Si nous voulons **inverser** un bit, quelle que soit sa valeur actuelle, nous pouvons utiliser le **XOR (`^`)** avec un masque :

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t apartment = 0b00100000;   // wifi only
    uint8_t AC_MASK =   0b00001000;     // fourth bit, representing AC

    apartment = apartment ^ AC_MASK;  // flip the AC bit regardless of current value, get 00101000 which equals 40

    printf("%u\n", apartment); // prints "40"
}
```

Le champ de bits de l'appartement est maintenant `00101000`, ce qui signifie « a le wifi et la clim ».

Si nous exécutons à nouveau la même bascule, la clim sera retirée :

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t apartment = 0b00100000;   // wifi only
    uint8_t AC_MASK =   0b00001000;     // fourth bit, representing AC

    apartment = apartment ^ AC_MASK;  // flip the AC bit regardless of current value, get 00101000 which equals 40

    printf("%u\n", apartment); // prints "40"

    apartment = apartment ^ AC_MASK;  // flip the AC bit back to 0, get 00100000 which equals 32

    printf("%u\n", apartment); // prints "32"
}
```

### Vérifier si un bit est activé

Pour vérifier si l'appartement a le wifi, nous utilisons un **ET** avec un masque, puis nous testons le résultat :

```c
#include <stdio.h>
#include <stdint.h>

int main() {
    uint8_t apartment = 0b00101000;  // wifi + AC
    uint8_t WIFI_MASK = 0b00100000;
    uint8_t has_wifi = apartment & WIFI_MASK;

    if (has_wifi) {
        printf("This apartment has wifi!\n");
    } else {
        printf("No wifi here.\n");
    }
}

```

Si le bit du wifi est à 1 pour l'appartement, l'opérateur `&` renverra le masque du wifi tel quel ; sinon, il renverra `00000000`, car aucun bit n'est à `1` dans les deux entiers à la fois. 

`00000000` est une valeur considérée comme fausse en C, nous pouvons donc l'utiliser dans notre instruction if.

## Autres types d'encodages
<chapterId>dbbcfa24-0cd5-4b0a-946d-96426cf435dd</chapterId>

Nous avons vu comment les nombres, le texte et les données personnalisées peuvent être encodés en binaire ; dans ce chapitre, nous allons passer brièvement en revue quelques exemples d'autres formes d'encodage.

### Médias

Les couleurs peuvent être encodées en **pixels**. Un encodage de pixel courant est le **RGB**.

RGB signifie **Red Green Blue** (rouge, vert, bleu), qui sont les trois couleurs principales combinées pour représenter toutes les autres. 

Chacune d'elles possède une intensité, qui peut être stockée de différentes manières selon la *profondeur de bits* de l'image ; un choix courant consiste à utiliser un octet par couleur, ce qui fait qu'un pixel occupe 24 bits de mémoire : 8 pour l'intensité du rouge, 8 pour le vert et 8 pour le bleu. 

Les pixels sont souvent exprimés sous forme hexadécimale ; par exemple, en CSS, `#ffffff` représente le blanc le plus pur, avec le rouge, le vert et le bleu tous réglés à l'intensité maximale `ff` (255 en hexadécimal) ; et `000000` est le noir le plus sombre (les trois couleurs ayant une intensité de 0).

![Codes couleur hexadécimaux : 000000 noir, FFFFFF blanc, FF0000 rouge, 00FF00 vert, 0000FF bleu, 800080 violet, 7FFFD4 aigue-marine.](assets/en/4.webp)

Théoriquement, une image peut être encodée comme une simple séquence de pixels ; et une vidéo peut être encodée comme une simple séquence d'images.

Le plus souvent, cependant, nous *compressons* les médias pour économiser de l'espace. Un exemple simple de compression est le **RLE** (run-length encoding, ou codage par plages). 

Avec le RLE, vous économisez de l'espace en représentant les séquences répétées d'un élément sous la forme (longueur + élément). Par exemple, si vous avez une séquence de 64 pixels blancs dans une image, au lieu d'utiliser 192 octets (3 octets par pixel répétés 64 fois), vous pouvez la représenter avec seulement 4 octets : `40ffffff`, où `40` correspond à 64 en hexadécimal, et `ffffff` indique la couleur blanche.

Les formats modernes les plus utilisés pour les images et les vidéos (`.webp`, `.webp`, `.mp4`, etc.) emploient des techniques de compression bien plus avancées.

### Instructions informatiques

Comment les programmes sont-ils encodés ? Les instructions des processeurs x86 sont complexes et difficiles à analyser ; celles des processeurs ARM sont plus simples, mais restent largement hors du cadre de ce cours.

Un exemple plus simple est le bytecode Java.

Le code Java est traduit en un fichier `.class`, qui est transmis à la machine virtuelle Java pour être exécuté. 

Le fichier `.class` commence généralement par quelques octets contenant des métadonnées : un « nombre magique » de 4 octets (identique dans tous les fichiers de classe Java), et 4 octets qui indiquent la version de Java pour laquelle il a été compilé. 

Vient ensuite un segment contenant toutes les constantes utilisées dans le programme ; comme des programmes différents peuvent utiliser des quantités de constantes très variables, ce segment n'a pas de taille fixe et commence par 2 octets indiquant combien de constantes il contient. Les interfaces, champs, méthodes et attributs de la classe sont également stockés dans des segments analogues de taille variable. 

Si l'on zoome sur une méthode précise, les opérations proprement dites sont encodées à l'aide d'**opcodes**. Un opcode Java est un entier non signé de 8 bits, ce qui permet 256 opcodes possibles, dont environ 200 se sont vu attribuer une signification dans la dernière version de Java. Chaque opcode attend un certain nombre d'octets comme opérandes ; par exemple, l'opcode numéro 16 est `bipush` et il attend un octet comme argument (qui sera empilé sur la pile). 

Ainsi, lors de l'analyse des instructions, la machine virtuelle est censée 

1. read an opcode
2. savoir combien d'octets l'opcode attend comme arguments
3. read as many bytes
4. execute the opcode 
5. repeat

...jusqu'à la fin de la séquence d'instructions. 

This is a much simpler structure than the one used by the machine code of modern CPUs, but it's enough to encode any Java program (which includes most Android apps).

Le langage de script utilisé sur la Blockchain Bitcoin est lui aussi composé d'opcodes, qui sont combinés pour programmer des transactions et des contrats intelligents.

### Protocoles réseau

Les protocoles qui définissent la façon dont les données sont transférées sur le réseau ont tendance à avoir des formats binaires flexibles, afin de s'adapter à une grande variété de contenus et de situations.

Le principal protocole pour transmettre des paquets de données sur internet est **ipv4**. Voici comment un paquet ipv4 est structuré :

| field                            	| size in bits 	|
|----------------------------------	|--------------	|
| version                          	|       4      	|
| header length                    	|       4      	|
| differentiated services          	|       6      	|
| explicit congestion notification 	|       2      	|
| longueur totale du paquet       	|      16      	|
| identifier                       	|      16      	|
| flags                            	|       3      	|
| fragment offset                  	|      13      	|
| time to live                     	|       8      	|
| protocol                         	|       8      	|
| header checksum                  	|      16      	|
| source address                   	|      32      	|
| destination address              	|      32      	|
| options                          	|     0-320    	|
| payload                          	|   0-524120   	|

Nous n'allons pas plonger dans tous les détails du protocole, nous ferons simplement quelques observations.

Le paquet est divisé en un *en-tête* (des métadonnées décrivant le paquet et la façon de le traiter) et une *charge utile* (les données réellement transmises). Tous les champs sauf le dernier forment l'en-tête. 

L'en-tête commence par un petit champ *version*, indiquant la version du protocole que nous utilisons. En ipv4, ce champ contient toujours la valeur `4`.

Tous les champs de l'en-tête ont une taille fixe, qui totalise 20 octets, à l'exception du champ *options*, dont la taille peut varier de 0 à 40 octets (0 à 320 bits). Pour cette raison, l'en-tête peut avoir une taille allant de 20 à 60 octets, et c'est pourquoi il comporte un champ *longueur de l'en-tête*, pour indiquer sa taille. Si vous ne connaissiez pas la longueur exacte de l'en-tête, vous pourriez accidentellement analyser un morceau de la charge utile comme faisant partie de l'en-tête, ou inversement.

La charge utile est elle aussi de taille variable, c'est pourquoi il existe également un champ « longueur totale du paquet », qui précise la taille totale du paquet (en-tête + charge utile).

Ce sont des éléments que vous rencontrerez souvent avec les protocoles de communication. Les données sont découpées en paquets plus petits ayant une taille minimale et maximale ; les paquets reçoivent un en-tête contenant des informations sur la version du protocole utilisée (laissant la place à de futures révisions du protocole, comme ipv6 a amélioré ipv4), divers drapeaux, la longueur du paquet, et d'autres types de métadonnées que les concepteurs du protocole ont jugées utiles.

Généralement, les attentes des concepteurs ne correspondent pas exactement à l'usage réel du protocole : par exemple, le champ *options* des paquets ipv4 n'est presque jamais utilisé en pratique. C'est un schéma que nous verrons très souvent dans les prochaines sections de ce cours, car le matériel et les logiciels modernes sont souvent contraints par des décisions prises il y a des décennies, par des personnes qui avaient d'autres attentes quant à ce que l'informatique allait devenir.

# Niveau matériel
<partId>43a03ee6-9d32-4070-8dfe-2780b2758cb4</partId>

## Modèle matériel général
<chapterId>71ed9c5f-6a9d-4dfe-9483-d225aebf463c</chapterId>

### Du binaire à l'électricité

Jusqu'ici, nous avons décrit le code binaire comme un modèle (essentiellement) abstrait. 

Vous pouvez utiliser le code binaire pour stocker et manipuler des données dans votre tête, mais nous déléguons généralement ces opérations à des machines (les ordinateurs), qui accomplissent ces tâches à notre place. 

Pour que les machines puissent travailler en binaire, nous devons implémenter le modèle abstrait sous une forme physique. Cela peut se faire de nombreuses manières : il y a eu quelques exemples d'ordinateurs *hydrauliques* ou *mécaniques* ; mais les implémentations les plus efficaces et les plus évolutives que nous ayons pu produire jusqu'à présent reposent sur l'électricité et les *transistors*.

Vous pouvez imaginer un ordinateur moderne comme un système dans lequel circulent et se croisent de nombreux courants électriques minuscules.

![Un ordinateur dessiné comme une boîte dans laquelle de nombreux courants électriques entrent et sortent.](assets/en/5.webp)

Si un courant a une faible tension, nous considérons qu'il porte la valeur `0` ; s'il a une tension plus élevée, `1`.

### Transistors et portes logiques

Un transistor est un petit composant physique (fait de silicium et d'autres matériaux) qui peut modifier la tension d'un flux de courant *A* en fonction de la valeur d'un flux de courant *B*. 

Il existe deux grands types de transistors utilisés dans les ordinateurs modernes : les transistors *NMOS* laissent la valeur du courant `A` être `1` si `B` vaut également `1`

![Transistor NMOS : quand l'entrée B vaut 1, le courant A passe comme 1, quand B vaut 0, la sortie de A est 0.](assets/en/6.webp)

tandis que les transistors *PMOS* font en sorte que la valeur de `A` soit `1` si `B` vaut `0`.

![Transistor PMOS : quand l'entrée B vaut 1, la sortie de A est 0, quand B vaut 0, le courant A passe comme 1.](assets/en/7.webp)

En combinant des transistors, il est possible de construire de petits circuits appelés *portes logiques*, qui fonctionnent comme des opérateurs logiques. Par exemple, la porte logique `AND` prend deux flux de courant en entrée et produit un flux de courant de valeur `1` uniquement si les deux ont la valeur `1`.

By building larger congregations of transistors and logic gates, hardware manufacturers can build small hardware units that can carry more complex and particular operations on binary, like math operations (just like a software developer can combine the basic operations of a programming language to build more and more complex and particular functions for the various needs of a program). You can create a piece of hardware that is the physical manifestation of a program, and it's specialized to executed certain operations as fast as possible. GPUs for example were made as specialized processors for computing graphics (although nowadays a lot are used to run LLMs and mine Bitcoin).

### Mémoire et micrologiciels

Pour stocker des données, les transistors sont organisés en *cellules mémoire*, chacune contenant un Bit. Certaines cellules mémoire sont *volatiles* : elles ne conservent leur valeur que tant qu'elles sont alimentées, comme celles de la RAM ou des registres du CPU. D'autres sont *non volatiles*, comme les cellules de la mémoire flash : l'électricité que vous envoyez à un transistor reste piégée dans une partie isolée de celui-ci, à moins d'utiliser une autre charge pour l'écraser, si bien qu'elle reste dans la cellule mémoire même lorsque vous coupez l'alimentation de votre ordinateur.

SSDs use non-volatile memory cells (flash memory) to store your data; but a lot of other hardware components have memory cells too, which are used to store *firmware*. Firmware is the most fundamental form of programming that a piece of hardware (for example, a GPU) can hold. It stands between hardware and regular software.

![Trois couches empilées : le logiciel au sommet du micrologiciel, lui-même posé sur le matériel.](assets/en/8.webp)

Le firmware est la programmation de base d'un composant matériel, et il est généralement distribué par le fabricant du matériel. Il peut être mis à jour (dans une certaine mesure), par exemple pour corriger des bugs de sécurité en désactivant certaines fonctionnalités dont on a découvert qu'elles étaient facilement exploitables par des attaquants. Le firmware rend le matériel moderne plus flexible, car il dissocie une partie de ses fonctionnalités de sa conception physique : vous pouvez modifier une partie du comportement d'un composant sans modifier le matériel lui-même, il suffit d'écraser son firmware.

La plupart du temps, le firmware est écrit en C ou en C++, et exécuté par un *microcontrôleur*. Un microcontrôleur est comme un ordinateur miniature à l'intérieur du composant matériel, et il contrôle ses différentes fonctionnalités. Votre GPU, votre SSD, vos adaptateurs wifi et bluetooth, votre carte son, etc. ont généralement chacun un MCU (MicroController Unit) et un firmware écrit spécifiquement pour lui.

### Le CPU, chef d'orchestre

Tous ces composants matériels sont orchestrés par le CPU (Central Processing Unit, ou unité centrale de traitement), que nous étudierons plus en profondeur dans le prochain chapitre. Pour l'instant, imaginez-le simplement comme le cœur de l'ordinateur, qui échange des signaux avec les microcontrôleurs des divers autres composants matériels. Il y a beaucoup de petits détails et d'exceptions à ce modèle, mais il suffit comme idée générale du système matériel.

![Le CPU échange des signaux avec le microcontrôleur (MCU) de chaque composant : GPU, carte wifi, carte son et bien d'autres.](assets/en/9.webp)

Mais comment tous ces composants peuvent-ils communiquer entre eux au niveau physique ? La plupart sont connectés à une *carte mère*. Une carte mère dispose de slots sur lesquels vous pouvez brancher divers composants matériels, et de circuits pour les relier tous au CPU (et, dans certains cas, entre eux). Cela vous permet aussi de remplacer certains composants de votre PC (tant qu'ils sont compatibles avec votre carte mère).

## Unité centrale de traitement
<chapterId>5058d002-b099-4234-a150-3d8020c53559</chapterId>

### Le trajet des données dans un CPU

Le CPU est relié aux autres composants par des *bus*, de petites lignes qui transmettent des données et des signaux dans les deux sens.

The data that the CPU receives is temporarily stored into *registers*, which on modern 64-bit CPUs are mostly of 64 bits each (although they also have registers that are bigger or smaller than that, for particular operations). In the previous chapter we talked about memory cells: registers are the most performant memory cells available to your CPU, and they are volatile, so their content is lost when the power is off. They're relatively expensive and small, but can be read and written to very fast.

Le CPU dispose de diverses unités spécialisées pour opérer sur les données binaires de différentes façons : certaines pour l'arithmétique sur les entiers, d'autres pour les nombres à virgule flottante, d'autres encore pour les vecteurs, etc.

Ainsi, les données arrivent par les bus, sont stockées dans des registres, sont traitées par les unités, puis sont renvoyées par les bus. C'est ce qu'on appelle le *chemin de données* (*datapath*) du CPU.

![Chemin de données du CPU : les données arrivent par des bus depuis les autres composants, sont stockées dans des registres, traitées par des unités et renvoyées par des bus.](assets/en/10.webp)

### Le cycle de l'unité de contrôle

Le CPU possède aussi une *unité de contrôle*, qui dirige la séquence des opérations, selon un cycle comme celui-ci :
- phase de *fetch* (recherche) : l'unité de contrôle dispose d'un registre spécial pour stocker le *compteur de programme*, c'est-à-dire l'adresse en mémoire où elle doit aller chercher la prochaine instruction. Pendant cette phase, elle se rend à cette adresse et récupère l'instruction (et met aussi à jour son compteur pour qu'il pointe vers la commande suivante du programme en cours d'exécution, pour le cycle suivant)
- phase de *decode* (décodage) : l'unité de contrôle convertit l'instruction en *microcode*, qui est son format d'instruction interne. Les fabricants de CPU modernes maintiennent cette séparation entre un format de code machine (que les programmeurs peuvent utiliser pour écrire des programmes à l'aide d'assembleurs) et un format de microcode (ce que le CPU exécutera réellement) ; de cette façon, ils conservent un certain degré de contrôle sur le processeur, ce qui leur permet par exemple de corriger le comportement du CPU par des mises à jour ; le fabricant peut en effet publier une mise à jour du CPU, qui modifiera la façon dont votre code machine est traduit en microcode (cela peut servir à améliorer la sécurité et les performances du CPU, mais certains soupçonnent que cela sert aussi à implémenter des portes dérobées dans nos machines)
- phase d'*execute* (exécution) : le CPU exécute le microcode, en essayant d'optimiser et de paralléliser l'exécution autant que possible
- avant de démarrer un nouveau cycle, l'unité de contrôle vérifie sur une *interface d'interruptions* s'il y a des *interruptions* provenant d'autres composants matériels. Une interruption est un signal qu'un composant matériel peut envoyer au CPU pour communiquer que quelque chose s'est produit ou doit se produire. Sans interruptions, le CPU exécuterait simplement un programme de haut en bas, sans aucune possibilité d'Input externe. Les interruptions nous permettent d'avoir des programmes interactifs, car l'unité de contrôle vérifiera ces signaux à chaque cycle, contrôlera leur niveau de priorité et, si nécessaire, indiquera à l'OS qu'il doit déclencher une certaine fonction pour traiter l'interruption. Par exemple, lorsque vous appuyez sur une touche `x` de votre clavier, le clavier envoie une interruption au CPU ; le CPU termine son cycle en cours, vérifie les interruptions et demande au système d'exploitation de lancer la fonction enregistrée pour gérer cette touche (ce qui, dans la plupart des cas, transmettra le signal au programme actuel, par exemple un éditeur de texte, qui lira le `x` et l'insérera dans le texte).

![Cycle de l'unité de contrôle : chercher l'instruction suivante, la décoder, exécuter le microcode, vérifier les interruptions, puis recommencer.](assets/en/11.webp)

All the different components of a CPU are kept synchronized by a *high frequency clock*. The clock is like a drummer that keeps the rhytm of the execution, with modern CPUs executing billions of cycle per seconds (1 hertz = 1 cycle per second, 1 gigahertz = 1 billion cycles per second). At each tick of the clock, the control unit executes a new cycle, processing data on the datapath.

![Modèle d'un cœur de CPU : une horloge à haute fréquence, l'unité de contrôle avec son cycle de recherche, décodage, exécution et interruption, et le chemin de données.](assets/en/12.webp)

### Cœurs et architectures

Ce que nous avons décrit jusqu'ici est le modèle d'un seul *cœur* de CPU. Un CPU moderne possède plusieurs cœurs (généralement de 4 à 8), ce qui lui permet d'exécuter plusieurs tâches en même temps. Il y a généralement un cœur désigné pour démarrer l'ordinateur, qui peut ensuite utiliser certaines instructions pour lancer les autres.

![Un CPU multicœur : quatre cœurs identiques, chacun avec son horloge, son unité de contrôle et son chemin de données, partageant des bus vers les autres composants.](assets/en/13.webp)

This is a very generic idea of how a modern CPU works. Different CPUs will vary a lot in their details, having different *architectures*.

Les architectures de CPU les plus courantes aujourd'hui sont *ARM* (utilisée dans les ordinateurs Apple, les smartphones, et de nombreux appareils embarqués et composants matériels) et *x86* (utilisée dans la plupart des ordinateurs Linux et Windows). 

ARM est une architecture *RISC* (Reduced Instruction Set Computer, soit « ordinateur à jeu d'instructions réduit »). Elle dispose d'un jeu d'instructions plus limité, ce qui oblige les développeurs à trouver des moyens d'écrire leurs programmes avec ces seules instructions, rendant parfois plus difficile l'écriture et l'optimisation des logiciels. Mais elle est aussi moins chère à produire et consomme moins d'énergie (c'est ainsi que les smartphones et les appareils embarqués peuvent avoir de petites batteries, et que certains ordinateurs portables Apple ont une autonomie très longue).

x86 est une architecture *CISC* (Complex Instruction Set Computer, soit « ordinateur à jeu d'instructions complexe »). Elle dispose d'un jeu d'instructions bien plus vaste, ce qui peut faciliter l'écriture du code, mais entraîne aussi une consommation d'énergie plus élevée.

Il existe *beaucoup* d'architectures moins connues, mais ce sont les deux plus importantes. 

### Programmer en assembleur

Le moyen le plus direct de programmer un CPU est d'utiliser un *assembleur*. Un assembleur vous permet d'écrire du code lisible par un humain (dans ce qu'on appelle un *langage Assembly*) et de le faire traduire en instructions pour un CPU donné. Par exemple, *FASM* est l'un des assembleurs les plus utilisés pour x86 : il vous permet d'écrire du code comme celui-ci : 

```
include 'lib.inc'

elf64

data
  msg line "Hello World"

code 
  print msg
  exit 0
```

Ce n'est pas aussi terrible que la plupart des gens s'attendent à ce que soit l'Assembly, mais ce n'est pas non plus aussi simple que `print("Hello World")`, et c'est pourquoi la plupart des développeurs préfèrent sacrifier la performance et le contrôle de l'Assembly au profit de langages de plus haut niveau.

## Mémoire
<chapterId>86a77c8f-7d28-4c74-bf4f-d93a9d7e4a16</chapterId>

Les ordinateurs modernes disposent de différents types de mémoire pour stocker des données, les principaux étant :

1. CPU registers 

    Nous les avons déjà analysés dans le chapitre précédent. Ce sont de minuscules emplacements (de quelques octets à quelques kilooctets) à l'intérieur du CPU. Ils contiennent les valeurs que le CPU utilise *en ce moment même* (comme les nombres du calcul en cours). L'accès est pratiquement instantané pour le CPU.

2. CPU caches
    
    Le CPU essaie de deviner quelles données seront consultées le plus souvent, puis les stocke temporairement dans son cache. Il existe trois niveaux courants :
    - Cache L1 : le cache le plus petit (de 16 à 128 kilooctets) et le plus rapide ; chaque cœur de CPU en possède un.
    - Cache L2 : un peu plus grand (de 256 kilooctets à 8 mégaoctets) et légèrement plus lent, souvent propre à chaque cœur mais parfois partagé entre plusieurs cœurs.
    - Cache L3 : le plus grand (de 1 Mo à 32 mégaoctets, voire plus) et le plus lent, généralement partagé entre les cœurs.

    Lorsque le CPU a besoin de données, il regarde d'abord dans le L1 (un « cache hit », ce qui est idéal), puis dans le L2, puis dans le L3, et ce n'est que si elles n'y sont pas qu'il va les chercher dans la RAM (un « cache miss », plus lent). Si vous accédez plusieurs fois de suite aux mêmes données (localité temporelle) ou à des données voisines en mémoire (localité spatiale), elles ont plus de chances de rester dans le cache et votre code s'exécute plus vite.
    C'est généralement une bonne idée d'organiser l'accès aux données pour en tirer parti. Par exemple, si vous effectuez de nombreuses opérations sur les éléments d'un tableau, effectuez autant d'opérations que possible sur l'élément courant avant de passer au suivant, afin qu'il reste « chaud » dans le cache. Sauter dans tous les sens au sein d'une structure de données rend plus difficile pour le CPU la prédiction de ce dont vous aurez besoin ensuite et provoque davantage de cache misses, obligeant le CPU à aller chercher les données jusque dans la RAM.

3. Mémoire vive (RAM)

    This is the main memory of a computer, where the kernel, the programs and their data live while they run. RAM is volatile memory (it loses its contents when power is off). On desktops/laptops you’ll usually see 8–64 GB; workstations/servers can have hundreds of GB or even TBs. It's much bigger than caches but slower. 

4. Unités de stockage (SSD/HDD)

    Stockage à long terme. De nos jours, il peut stocker des téraoctets, mais il est beaucoup plus lent que la RAM. Il sert à conserver les fichiers lorsque l'ordinateur est éteint. 
    Lorsque vous lancez un programme, le système d'exploitation en charge des morceaux depuis le stockage vers la RAM, pour que le CPU lise plus rapidement les instructions qui le composent.
    Solid State Drives (SSDs) are far quicker than Hard Disk Drives (HDDs), but both are orders of magnitude slower than RAM and caches.

![Pyramide de la hiérarchie mémoire, du plus rapide au sommet : registres du CPU, caches L1, L2 et L3, RAM, SSD, puis HDD à la base.](assets/en/14.webp)

These are listed in order from the fastest (and more expensive) one, aka CPU registers, to the slowest (and cheapest) one, aka HDDs (which are often absent from modern PCs, who tend to use SSDs for storage). This is called the *memory hierarchy*: ideally you want a program to work as much as possible on the fastest types of memory, and to use the SSD only for storing data long-term (reading and writing files from the SSD is often a cause of lag in unoptimized programs).

### Mémoire virtuelle, protection et E/S

CPUs usually define privilege levels to protect the system. For example, in ARM processors an instruction is either in "supervisor mode" or in "user mode", and in x86 processors there's multiple **protection rings**, from ring 0 to ring 3, with a higher number indicating a lower level of privilege.

Having diferent privilege levels allows the CPU to give a certain program, called **kernel**, control over the others. This is the basis of how modern OSs work.

![Le CPU exécute le noyau en anneau 0 ou mode superviseur et les autres programmes en anneau 3 ou mode utilisateur ; le noyau contrôle les autres.](assets/en/15.webp)

Les noyaux modernes organisent la mémoire en blocs de taille fixe appelés **pages** (généralement de 4 Ko, mais d'autres tailles existent), et fournissent une **table des pages** à chaque programme.

Les programmes n'opèrent généralement pas sur des adresses physiques brutes de la RAM. Au lieu de cela, chaque processus s'exécute dans son propre **espace d'adressage virtuel**, et une unité matérielle appelée **MMU** (Memory Management Unit) traduit les **adresses virtuelles** en **adresses physiques** à l'aide des **tables des pages** configurées par le noyau pour ce processus. 

![Un programme est isolé dans un espace de mémoire virtuelle dont la MMU traduit les adresses avec une table de pages gérée par le noyau afin de limiter l'accès à la RAM.](assets/en/16.webp)

Ainsi, lorsqu'un programme « accède » à l'adresse `00005555556aa3c4`, il demande en réalité à la MMU de traduire cette adresse virtuelle ; la MMU consulte la table des pages du processus et renvoie l'emplacement physique correspondant dans la RAM. 

En gérant ces tables des pages, le noyau peut donner à un programme des pages exclusives, partager des pages entre processus (par exemple pour les bibliothèques partagées), ou même refuser l'accès. Si un programme touche une zone de mémoire qui n'est pas mappée ou qui n'est pas autorisée, le CPU lève une erreur (une **faute**) et le système d'exploitation intervient (pour la charger, la créer, ou faire planter le programme, selon le cas).

Ainsi, le CPU exécute toutes les instructions de tous les programmes ; mais il exécute celles du noyau de votre système d'exploitation avec un niveau d'autorisation plus élevé, ce qui donne au noyau un contrôle direct sur le matériel, tandis que tous les autres programmes sont exécutés à un niveau d'autorisation inférieur et doivent s'appuyer sur le noyau pour accéder au matériel. 

Nous avons vu comment l'accès à la RAM est géré grâce à la mémoire virtuelle : mais comment cela fonctionne-t-il pour les autres éléments matériels ? Eh bien... avec la mémoire virtuelle. Certaines adresses virtuelles ne sont pas mappées vers la RAM, mais vers d'autres composants. Par exemple, une certaine plage d'adresses correspondra à la mémoire interne du GPU, et lorsque le noyau doit permettre à un programme de communiquer avec le GPU, il lui donnera accès à ces adresses ; le programme traitera ces adresses à peu près comme des adresses de RAM ordinaires, mais lorsqu'il y écrira, il enverra à la place des instructions au GPU. Cette technique s'appelle les **E/S mappées en mémoire** (MMIO), et elle permet au noyau de gérer pratiquement tous les accès au matériel simplement en gérant les adresses auxquelles un programme peut accéder.

![Organisation de la mémoire : les autres programmes, le noyau, et une plage MMIO dont les adresses mènent à divers périphériques matériels.](assets/en/17.webp)

### Mémoire swap

Jusqu'ici, nous avons parlé de la mémoire virtuelle principalement comme d'un moyen d'isoler les processus et de contrôler les parties de la RAM auxquelles ils peuvent accéder. Le même mécanisme aide aussi à résoudre un autre problème : que faire lorsque le système manque de RAM.

Le **swap** est une technique utilisée par le système d'exploitation lorsque la RAM se remplit. Il réserve une partie du périphérique de stockage (SSD/HDD) et l'utilise comme espace supplémentaire pour la mémoire, de sorte que le système puisse continuer à fonctionner même s'il n'y a pas assez de RAM pour tout à la fois.

Cela évite que le système ne plante immédiatement lorsque la mémoire est faible, mais il y a un coût : lire et écrire sur le stockage est beaucoup plus lent qu'avec la RAM. Une utilisation légère du swap peut aider lors de brefs pics, mais si le système swappe en permanence, les programmes ont tendance à paraître lents et peu réactifs.

L'espace swap est aussi couramment utilisé pour l'**hibernation**. Lorsque vous mettez un ordinateur en hibernation, le système d'exploitation enregistre le contenu de la RAM sur le stockage afin de pouvoir s'éteindre complètement, puis de restaurer plus tard l'état exact dans lequel vous l'aviez laissé (programmes ouverts, documents, etc.) en rechargeant cette mémoire sauvegardée dans la RAM.

## Processeur graphique (GPU)
<chapterId>3f9bbc73-dea7-4bea-bcb9-0e6432655c0e</chapterId>

### Le calcul parallèle pour les graphismes

Images have millions of pixels. All these pixels can be computed with the same steps, at the same time. A GPU is a processor designed to do a lot of small, similar operations in parallel. Historically, that meant turning 3D triangles into pixels on your screen; today it also means physics, video encoding/decoding, and general number-crunching (LLMs, simulations, etc.). If a CPU is optimized to handle a few **very different tasks** with its few cores, a GPU is designed to run the **same task** across thousands or millions of data points. While CPUs have a few powerful cores, GPUs have thousands of small cores, that can only execute simple operations (like arithmetic). 

### Les shaders

GPUs are used mostly to execute small programs called **shaders**. 

Par exemple, dans les graphismes de jeux vidéo, les *vertex shaders* servent à afficher les formes de l'environnement, en prenant tous les sommets de tous les objets apparaissant à l'écran et en calculant leur position suivante grâce au GPU. Prenons un exemple simple : si le jeu affiche un simple triangle de sommets `a`, `b` et `c`, et que vous voulez le faire pivoter dans le sens des aiguilles d'une montre, vous écrirez un vertex shader simple, comme une fonction qui prend en Input les positions actuelles de `a`, `b` et `c` et renvoie une nouvelle position (déplacée dans le sens horaire) pour chacun d'eux. Si vous voulez que le triangle tourne sans fin, vous pouvez écrire un shader qui renvoie constamment de nouvelles positions pour les trois sommets.

Les *pixel shaders* servent à afficher les couleurs : vous pouvez écrire un pixel shader qui prend la position de chaque pixel à l'écran et renvoie une nouvelle couleur pour celui-ci (au format RGB dont nous avons parlé dans le chapitre sur l'encodage des médias).

Comme vous pouvez l'imaginer, dans un jeu moderne, ces shaders sont censés opérer sur un grand nombre de sommets et de pixels pour afficher les scènes, et ils doivent tous les calculer en même temps ; des opérations mathématiques simples, mais exécutées en parallèle sur beaucoup de points de données... c'est pourquoi le GPU, avec ses milliers de petits cœurs, est très utile. 

![Les shaders de sommets et de pixels s'exécutent sur le GPU et transforment les positions de sommets et les couleurs de pixels actuelles en de nouvelles.](assets/en/18.webp)

Les **langages de shaders**, comme *HLSL* ou *GLSL*, sont des langages spéciaux utilisés principalement pour écrire des shaders. Ils sont généralement compilés puis transmis au *pilote* de la carte graphique. Mais qu'est-ce qu'un « pilote » ? Nous le verrons dans la section suivante.

# Niveau noyau
<partId>e6c7100a-b5f3-409f-b745-fafe7000b241</partId>


## Système d'entrée/sortie de base (BIOS) et processus de démarrage
<chapterId>b7bdbcea-06cf-4e09-ab78-d45cf0b49bce</chapterId>

### Niveau noyau et niveau utilisateur

Les logiciels modernes peuvent fonctionner à deux niveaux : le niveau noyau ou le niveau utilisateur. 

La plupart des applications que vous utilisez existent au niveau utilisateur, et ne peuvent accéder au matériel qu'en adressant des requêtes à des logiciels de niveau noyau.

Les logiciels de niveau noyau ont un contrôle direct sur le matériel, ce qui les rend plus puissants et plus performants, mais aussi plus difficiles et plus risqués à écrire. 

![Trois couches : les logiciels en espace utilisateur reposent sur les logiciels du noyau, qui dialoguent directement avec le matériel.](assets/en/19.webp)

Dans cette section, nous allons explorer le fonctionnement du noyau et ses interactions avec les autres composants. 
Le démarrage d'un système Linux est une chaîne de petits programmes qui se passent le contrôle les uns aux autres, chacun préparant un peu plus la machine jusqu'à obtenir un environnement multi-utilisateur complet.

### La séquence de démarrage

Lorsque vous appuyez sur le bouton d'alimentation, le premier code exécuté est le micrologiciel (firmware) de la carte mère. Sur les machines plus anciennes, il s'agit généralement du **BIOS** (Basic Input/Output System) ; sur les plus récentes, c'est souvent un micrologiciel **UEFI** (Unified Extensible Firmware Interface).

Ce premier programme effectue un test (une vérification matérielle rapide souvent appelée *POST*), initialise le matériel de base tel que le CPU, la RAM et certains bus, puis consulte sa configuration pour décider sur quel périphérique tenter de démarrer (un disque interne, une clé USB, ou éventuellement le réseau).

À partir du périphérique de démarrage choisi, le micrologiciel charge un petit morceau de code en mémoire et y saute. Ce morceau de code est le **chargeur d'amorçage** (*bootloader*).

![Chaîne de démarrage, étape 1 : le micrologiciel BIOS ou UEFI lance le chargeur d'amorçage.](assets/en/20.webp)

Sur les systèmes Linux, les chargeurs d'amorçage courants sont **GRUB** ou **systemd-boot**. Le rôle du chargeur d'amorçage est de présenter les noyaux et options de démarrage possibles, de charger en mémoire l'image du noyau Linux choisie, puis de transférer le contrôle au noyau. 
Une fois que le chargeur d'amorçage lui a passé la main, le noyau Linux prend le relais. Comme mentionné précédemment, le noyau est la partie privilégiée du système d'exploitation qui dialogue directement avec le matériel. 

![Chaîne de démarrage, étape 2 : le BIOS ou l'UEFI lance le chargeur d'amorçage, qui charge le noyau en RAM et lui passe la main.](assets/en/21.webp)

Une fois chargé, le noyau :
* Se décompresse lui-même (la plupart des noyaux sont compressés sur le disque).
* Met en place l'état de bas niveau du CPU, la gestion des interruptions, la gestion de base de la mémoire et les sous-systèmes essentiels.
* Initialise les pilotes intégrés afin de pouvoir accéder à la RAM, au CPU et à au moins un périphérique de stockage ou un bus.

À ce stade, tout se déroule encore entièrement dans l'espace noyau ; il n'existe pas encore de processus en espace utilisateur. 
Pour dépasser cet environnement minimal, le noyau utilise un système de fichiers initial en RAM appelé **initramfs**.

![Chaîne de démarrage, étape 3 : le chargeur d'amorçage charge à la fois le noyau et l'initramfs en RAM, puis passe la main au noyau.](assets/en/22.webp)

### L'initramfs

Un initramfs (initial RAM filesystem) est une petite archive compressée que le chargeur d'amorçage a chargée en mémoire en même temps que le noyau. Le noyau décompresse cette archive en RAM et la traite comme un minuscule système de fichiers temporaire. 


Il contient généralement un espace utilisateur minimal : quelques binaires, un shell basique, des fichiers de configuration et parfois des modules noyau supplémentaires. À l'intérieur de l'`initramfs`, il y a aussi un petit programme en espace utilisateur, généralement situé à `/init`, qui orchestre ces premières étapes.

![Chaîne de démarrage, étape 4 : le noyau lance un petit init comme premier processus ; ce petit init est contenu dans l'initramfs.](assets/en/23.webp)

Le rôle de cet environnement initramfs est de préparer le véritable système de fichiers racine que le système utilisera pour son fonctionnement normal. Cette préparation peut inclure le chargement de pilotes supplémentaires, la recherche de disques, le déverrouillage de volumes chiffrés, etc.

En d'autres termes, l'initramfs fait le pont entre le noyau, très générique, et la configuration de stockage complexe que votre système utilise réellement. Une fois que le code de l'initramfs a localisé le véritable système de fichiers racine et l'a monté quelque part, il effectue un *changement de racine* (*root switch*). Un changement de racine consiste à indiquer au noyau que, désormais, « / » doit désigner ce véritable système de fichiers persistant plutôt que celui, temporaire, en RAM.

### Le véritable système de fichiers racine

Le « véritable » système de fichiers racine est le principal système de fichiers sur disque que Linux utilisera à long terme. Il peut s'agir d'un **ext4**, **XFS**, **Btrfs** ou d'un autre type de système de fichiers pris en charge, situé sur un disque physique, un SSD ou même via le réseau. 

![Chaîne de démarrage, étape 5 : le petit init de l'initramfs monte le véritable système de fichiers racine.](assets/en/24.webp)


Ce système de fichiers contient la hiérarchie normale des répertoires Linux : binaires, bibliothèques, fichiers de configuration, etc. Surtout, il contient également le programme init principal du système, tel que `/sbin/init` ou `systemd`. Après le changement de racine, l'environnement initramfs exécute ce véritable programme init depuis la nouvelle racine, puis son travail est terminé.

À partir de là, le processus de démarrage est pris en charge par le système init. Le système init est le premier processus de longue durée en espace utilisateur et il est chargé de démarrer et de superviser tous les autres services. Il monte les systèmes de fichiers restants listés dans les fichiers de configuration, active le réseau, démarre les services en arrière-plan et finit par lancer un ou plusieurs processus de connexion afin que les utilisateurs puissent se connecter. 

![Chaîne de démarrage complète : BIOS ou UEFI, chargeur d'amorçage, noyau et initramfs, petit init, véritable système de fichiers, véritable init, puis espace utilisateur.](assets/en/25.webp)

Une fois que vous atteignez une invite de connexion ou un bureau graphique, la chaîne qui a commencé avec le micrologiciel est terminée : le micrologiciel a passé le contrôle au chargeur d'amorçage, le chargeur d'amorçage au noyau, le noyau à l'initramfs, l'initramfs au véritable système de fichiers racine et à init, et init à tous les processus en espace utilisateur qui constituent un système Linux en fonctionnement. 

À ce stade, le processus de démarrage est considéré comme terminé et le système fonctionne dans son environnement normal en espace utilisateur.

## Noyau, appels système et pilotes
<chapterId>35deab48-8874-48aa-bee5-6c30965ffca4</chapterId>

Le noyau Linux est le cœur du système d'exploitation. Il s'exécute dans un mode privilégié du CPU (souvent appelé mode noyau) et contrôle le matériel, la mémoire et les processus. Tout le reste de ce que vous considérez comme « Linux » vit en espace utilisateur et dialogue avec le noyau lorsqu'il a besoin qu'une action privilégiée soit effectuée. 

Le rôle du noyau est de fournir une API cohérente aux programmes en espace utilisateur et de répartir entre eux les ressources matérielles sous-jacentes. 
Il est utile de considérer le noyau comme un ensemble de sous-systèmes qui coopèrent. Les principaux sous-systèmes du noyau Linux sont :

* The process scheduler
* Le sous-système de gestion de la mémoire
* Le système de fichiers virtuel
* The networking unit
* L'unité de communication inter-processus

### L'ordonnanceur de processus

L'*ordonnanceur de processus* est la partie du noyau qui décide quel processus s'exécute sur le CPU, et pendant combien de temps. Un processus est simplement un programme en cours d'exécution, avec sa propre mémoire et ses propres ressources. Si vous avez de nombreux processus mais seulement quelques cœurs de CPU, l'ordonnanceur décide quel processus s'exécute sur quel cœur, et pour combien de temps. Pour cela, il découpe le temps CPU en petites tranches et effectue des changements de contexte : il sauvegarde l'état du CPU du processus en cours d'exécution et restaure celui d'un autre processus.

Il existe deux styles conceptuels de multitâche. Dans le *multitâche coopératif*, chaque processus est censé céder volontairement le CPU, par exemple en faisant appel à l'OS lorsqu'il est inactif ; si un programme défectueux ne cède jamais la main, il peut figer le système. Dans le *multitâche préemptif*, qu'utilise Linux, le noyau configure une minuterie et peut interrompre de force un processus en cours d'exécution lorsque sa tranche de temps est écoulée, puis en exécuter un autre. Ainsi, aucun processus utilisateur ne peut monopoliser le CPU indéfiniment.

### Le sous-système de gestion de la mémoire

Le sous-système de gestion de la mémoire est la partie du noyau qui gère les espaces d'adressage et dialogue avec la MMU matérielle du CPU. Le rôle de la MMU matérielle est simple mais strict : à partir d'une adresse virtuelle demandée par un programme, elle utilise des tables de pages pour la traduire en une adresse physique (un emplacement en RAM), et elle applique les permissions d'accès à cette page. Le noyau maintient des structures de données appelées tables de pages, qui décrivent la façon dont ces adresses virtuelles correspondent aux pages physiques de la RAM, ainsi que les permissions de chaque page (par exemple, lisible, modifiable ou exécutable). 

Lorsque le CPU doit accéder à la mémoire, il passe par la MMU matérielle, qui consulte ces tables de pages mises en place par le noyau. En contrôlant ces tables, le noyau peut donner à chaque processus son propre espace d'adressage isolé, et empêcher les processus de lire ou d'écrire dans la mémoire des autres.

Chaque processus dispose de son propre espace d'adressage virtuel. Le noyau crée ces espaces d'adressage et passe de l'un à l'autre en chargeant différentes racines de tables de pages dans les registres de la MMU du CPU lorsqu'il planifie un nouveau processus sur un cœur. Ainsi, lorsque le processus A s'exécute, son adresse virtuelle `0x400000` pointe vers une certaine zone de mémoire physique ; lorsque le processus B s'exécute, la *même* adresse virtuelle peut pointer vers une page physique complètement différente, ou vers rien du tout. Cela garantit l'isolation : un processus ne peut normalement pas lire ni écraser la mémoire d'un autre processus, car la MMU ne fera pas correspondre ses adresses virtuelles à ces pages physiques.

En plus de cette traduction de base, le sous-système MMU du noyau met en œuvre des politiques et des techniques de plus haut niveau. Il peut marquer certaines pages comme partagées entre des processus (par exemple, des bibliothèques partagées ou des régions de mémoire partagée explicites), utiliser la copie sur écriture afin qu'un processus enfant issu d'un fork partage initialement ses pages avec son parent jusqu'à ce que l'un des deux écrive, et déplacer les pages rarement utilisées vers le disque (swap) tout en conservant la validité de leurs adresses virtuelles. Toutes ces fonctionnalités résultent de la mise à jour par le noyau des tables de pages et des structures de données associées ; la MMU matérielle applique ensuite tout ce que le noyau a décidé.

### Le système de fichiers virtuel

Le système de fichiers virtuel, généralement abrégé en VFS, est la partie du noyau qui met en œuvre la notion de « fichiers et répertoires » que voient les programmes utilisateur. Sous le VFS, il peut exister de nombreux systèmes de fichiers concrets. Un « système de fichiers concret » désigne ici une manière particulière d'organiser des fichiers et des répertoires sur un support de stockage, avec des règles pour les lire et les écrire. Par exemple, ext4 et XFS sont des systèmes de fichiers sur disque courants sous Linux. Il existe aussi des systèmes de fichiers réseau qui stockent les données sur une autre machine, et des systèmes de fichiers « virtuels » ou « pseudo » comme `procfs` et `sysfs`, qui ne stockent aucune donnée sur un disque mais exposent des informations du noyau comme s'il s'agissait de fichiers.

Le VFS se situe entre les programmes utilisateur et ces divers pilotes de systèmes de fichiers. Il définit un ensemble commun d'opérations telles que « ouvrir ce chemin », « lire depuis ce fichier », « écrire dans ce fichier » et « lister le contenu de ce répertoire ». Lorsqu'un programme demande à ouvrir un chemin, le VFS détermine à quel système de fichiers ce chemin appartient, puis appelle le bon pilote de système de fichiers pour récupérer ou mettre à jour effectivement les données. Grâce à cette indirection, l'espace utilisateur n'a pas à se soucier de savoir si un fichier se trouve sur un disque local, sur un partage réseau ou s'il est généré à la volée par le noyau. Tout est accessible avec le même modèle simple.

### L'unité réseau

Le sous-système réseau est la partie du noyau qui permet aux programmes d'envoyer et de recevoir des données sur des réseaux. Un réseau peut désigner ici n'importe quoi, d'un LAN à l'Internet tout entier. Sans ce sous-système, chaque programme devrait savoir piloter le matériel réseau et parler lui-même tous les protocoles, ce qui serait impossible à maintenir. À la place, le noyau fournit un service réseau commun et en masque les détails.

En plus de l'envoi et de la réception de base, le sous-système réseau applique également des politiques. Il peut filtrer les paquets selon des règles (c'est ce que fait un pare-feu), conserver l'état des connexions réseau afin de savoir quels paquets appartiennent à quelle connexion, et appliquer des tables de routage qui indiquent où envoyer les paquets en fonction de leurs adresses de destination.

### L'unité de communication inter-processus

L'unité de communication inter-processus est la partie du noyau qui s'occupe des échanges entre programmes. Un processus est simplement un programme en cours d'exécution, et de nombreux systèmes réels sont composés de multiples processus qui doivent coopérer. Ils peuvent avoir besoin de s'envoyer des données (« voici les résultats que je viens de calculer ») ou de simples signaux (« j'ai terminé, tu peux continuer »). 

Les processus ne s'envoient pas de données directement. Au lieu de cela, chacun demande au noyau de le faire en son nom. Le noyau propose quelques types de base de canaux de communication : les *tubes* (pipes), les *signaux* et les *files de messages* (nous les analyserons dans un autre chapitre) ; ce sont tous des emplacements où un processus peut déposer des informations qu'un autre processus pourra récupérer plus tard. Le noyau garde la trace de qui a créé chaque canal, de qui est autorisé à l'utiliser et des informations qui y sont actuellement stockées.

Une grande partie du travail de cette unité consiste à *attendre*. Souvent, un processus ne peut pas continuer immédiatement : il peut attendre des données d'un autre processus, ou attendre l'autorisation d'utiliser une ressource partagée. Dans ce cas, il indique au noyau « j'attends qu'il se passe quelque chose ici » et le noyau le retire du CPU afin que d'autres processus puissent s'exécuter. Plus tard, lorsqu'un autre processus envoie des données ou termine d'utiliser la ressource, il en informe le noyau, et celui-ci remarque que quelqu'un attendait. Le processus en attente est alors replacé dans l'ensemble des processus exécutables afin de pouvoir continuer. De cette façon, l'unité de communication inter-processus joue le rôle de contrôleur du trafic et de centre de messages à l'intérieur du noyau, en veillant à ce que les informations et les signaux « prêt » circulent entre les processus de manière ordonnée et sûre.

### Appels système, pilotes et modules

Pour utiliser ces services du noyau, les programmes utilisateur n'appellent pas directement les fonctions du noyau. Ils utilisent plutôt des *appels système*, souvent abrégés en « syscalls ». Un appel système est un point d'entrée contrôlé dans le noyau : un programme demande au noyau d'effectuer une opération qu'il n'a pas le droit de réaliser lui-même, comme ouvrir un fichier, créer un processus ou configurer une interface réseau.

L'accès au matériel lui-même est le plus souvent géré par des *pilotes de périphériques*. Un pilote de périphérique est un morceau de code du noyau qui sait dialoguer avec un matériel particulier : disques, cartes réseau, contrôleurs USB, cartes graphiques, etc. 
Le pilote traduit les opérations génériques du noyau (comme « envoyer ce paquet » ou « lire ce bloc », censées fonctionner de la même façon sur toutes les machines Linux) en écritures de registres, commandes et protocoles spécifiques que comprend le matériel concerné. 

De nombreux pilotes sous Linux sont construits sous forme de *modules du noyau*. Un module du noyau est un morceau de code qui peut être chargé dans le noyau en cours d'exécution ou en être retiré à la volée. Contrairement à un programme de l'espace utilisateur, un module n'obtient pas son propre processus ni son propre espace mémoire ; une fois chargé, il fait partie du noyau et s'exécute avec tous les privilèges du noyau.  Cette modularité permet à Linux de prendre en charge une large gamme de matériel sans tout compiler directement dans une unique image de noyau gigantesque ; elle permet aussi aux administrateurs et aux développeurs d'ajouter, de mettre à jour ou d'expérimenter des pilotes sans redémarrer.

![Noyau Linux : des modules pilotent du matériel précis pour les cinq sous-systèmes principaux, auxquels les programmes en espace utilisateur accèdent par l'API des appels système.](assets/en/26.webp)

## Système de fichiers
<chapterId>e8adf0e5-7b70-4e9b-8b85-4f01e705c2ca</chapterId>

Les systèmes Linux modernes organisent les données persistantes en plusieurs couches, depuis le périphérique de stockage brut jusqu'au système de fichiers que voient les programmes de l'espace utilisateur. À haut niveau, ces couches sont les suivantes : 
* physical storage
* block devices
* partitions
* logical volume management
* file system drivers

### Stockage physique

Au niveau le plus bas se trouve un périphérique de stockage physique. Il peut s'agir d'un disque dur à plateaux, d'un SSD SATA, d'un disque NVMe sur un bus PCIe, ou d'un autre type de mémoire non volatile. La propriété importante de ce périphérique est qu'il conserve ses données lorsque vous éteignez le PC, et qu'il expose une large plage d'adresses où les données peuvent être stockées. 

En interne, le matériel regroupe les données en unités de taille fixe, souvent appelées *secteurs* (généralement 512 octets ou 4096 octets), mais les applications de l'espace utilisateur ne travaillent normalement pas directement avec ces détails. Le périphérique est piloté par un microcontrôleur et un pilote du noyau qui savent lui envoyer des commandes et gérer les erreurs.

![Le matériel de stockage physique dessiné comme une colonne de secteurs de taille fixe.](assets/en/27.webp)

### Périphériques de type bloc

The Linux kernel wraps physical storage in a more generic abstraction called a *block device*. A block device is something you can read and write in fixed-size chunks called blocks. The block size is usually equal to, or a multiple of, the sector size that the hardware uses. From the kernel’s point of view, "block device" is a generic interface: the same kernel code can work with many different kinds of disks and SSDs, as long as there is a driver that presents them as block devices. In user space, these devices appear as special entries under `/dev` (for example `/dev/sda` or `/dev/nvme0n1`).

![Le noyau regroupe les secteurs du stockage physique en un périphérique bloc composé de blocs.](assets/en/28.webp)

### Partitions

Un même périphérique de type bloc est souvent divisé en plusieurs régions appelées *partitions*. Une partition est simplement une plage contiguë de blocs d'un périphérique de type bloc qui a été réservée à un usage distinct. Les informations sur la manière dont le disque est divisé sont stockées dans une table de partitions, située près du début du disque. La table de partitions est une petite structure de données qui indique où commence chaque partition, quelle est sa taille et quel type de contenu elle est censée accueillir. Il existe en pratique plusieurs formats courants de table de partitions, mais l'idée importante ici est que le noyau traite chaque partition comme si elle était son propre périphérique de type bloc. Par exemple, `/dev/sda1` et `/dev/sda2` sont des partitions distinctes du même disque sous-jacent `/dev/sda`. Cela permet à différents systèmes d'exploitation (ou à différentes parties d'un même système) de cohabiter sur des régions différentes d'un même périphérique physique.

![Un périphérique bloc divisé en deux partitions, chacune une plage de blocs, au-dessus des secteurs du stockage physique.](assets/en/29.webp)

### Volumes logiques

Les partitions simples sont des tranches fixes d'un disque : une fois leurs tailles et leurs positions choisies, il est possible de les modifier plus tard, mais c'est risqué et cela nécessite souvent une interruption de service ou un travail manuel minutieux. 

Au-dessus des partitions simples, on peut ajouter une autre surcouche : la *gestion de volumes logiques*. Au lieu de placer les systèmes de fichiers directement sur des partitions, on peut regrouper un ou plusieurs périphériques physiques dans un pool et y découper des volumes logiques. Un volume logique est un périphérique de type bloc virtuel créé par un gestionnaire de volumes. Le noyau et l'espace utilisateur le voient comme n'importe quel autre périphérique de type bloc, mais en interne, le gestionnaire de volumes peut le répartir sur plusieurs disques, le déplacer, le redimensionner ou en conserver des instantanés. 

![Les partitions de deux disques sont regroupées en un seul pool de stockage, dans lequel sont découpés des volumes logiques.](assets/en/30.webp)

Avec les volumes logiques, le système de fichiers repose sur un périphérique de type bloc virtuel qui peut grandir, rétrécir, être déplacé vers d'autres disques physiques ou même être réparti sur plusieurs disques, sans que le système de fichiers lui-même ni les applications qui l'utilisent aient besoin de savoir comment le stockage sous-jacent a changé.

Sous Linux, un gestionnaire de volumes courant est LVM (Logical Volume Manager). Certains systèmes de fichiers modernes intègrent directement des fonctionnalités de gestion de volumes. Btrfs en est un exemple. Btrfs peut prendre en charge plusieurs périphériques, les gérer comme un seul pool de stockage et fournir des sous-volumes et des instantanés au sein de ce pool. Dans ce modèle, il n'est pas forcément nécessaire d'avoir un outil distinct comme LVM, car le système de fichiers lui-même comprend la notion de périphériques multiples et de subdivisions logiques. Le principe sous-jacent est le même : découpler le « volume logique » que voit le système de fichiers de la disposition brute des blocs sur les périphériques physiques.

### Pilote de système de fichiers

Au sommet de ces couches de stockage se trouve ce que l'on appelle généralement le *système de fichiers*. Dans le noyau, un système de fichiers est implémenté sous la forme d'un pilote qui sait utiliser un périphérique de type bloc pour stocker et organiser des données. Le pilote ne se soucie pas de savoir si le périphérique de type bloc sous-jacent provient d'un disque simple, d'une partition ou d'un volume logique. Il voit simplement quelque chose qui permet de lire et d'écrire des blocs de taille fixe, et construit sa propre organisation par-dessus.

Chaque type de système de fichiers (par exemple ext4, XFS ou Btrfs) définit son propre *format sur disque*. Le format sur disque est simplement la manière spécifique dont ce système de fichiers organise les données et les informations de gestion à travers les blocs. Le pilote de système de fichiers comprend ce format. Lorsque d'autres parties du noyau lui demandent de créer, supprimer ou mettre à jour des fichiers, le pilote traduit ces requêtes en séquences de lectures et d'écritures de blocs sur le périphérique sous-jacent.

De cette façon, les couches inférieures (stockage physique, périphériques de type bloc, partitions et volumes logiques) sont chargées de fournir une plage fiable de blocs, et le pilote de système de fichiers est chargé de décider de la manière dont ces blocs sont utilisés. Le reste du noyau n'a pas besoin de savoir comment les blocs sont organisés en interne ; il appelle simplement le pilote de système de fichiers, qui masque les détails du format sur disque et présente une vue cohérente des données stockées sous forme de répertoires et de fichiers.

![Pile de stockage complète : secteurs, périphériques blocs, partitions, pool de stockage, volume logique, pilote de système de fichiers, puis programme en espace utilisateur.](assets/en/31.webp)

## Bibliothèques système
<chapterId>eca6b939-e2fb-4202-9b5d-868bae4ab485</chapterId>

### Bibliothèques statiques

Une bibliothèque est simplement du code réutilisable que de nombreux programmes peuvent utiliser. Les langages de programmation modernes comme Go ou Rust sont orientés vers la production de *bibliothèques statiques*. 

Avec une bibliothèque statique, le code dont un programme a besoin est intégré à l'exécutable final. La chaîne de compilation prend le code compilé de votre programme et le code compilé des bibliothèques qu'il utilise, et produit un unique exécutable autonome. 

![Édition de liens statique : le code de l'application et celui des bibliothèques sont combinés en un seul exécutable autonome, lié statiquement.](assets/en/32.webp)

Si tout ce dont le programme a besoin est lié statiquement, à l'exécution le noyau n'a qu'un seul fichier à charger, car tout le code nécessaire se trouve déjà dans l'image de l'exécutable.

### Bibliothèques dynamiques

Les *bibliothèques dynamiques* fonctionnent différemment. Le code de la bibliothèque reste dans des fichiers séparés, et l'exécutable ne contient que des références vers eux. L'exécutable dit : « lorsque je m'exécute, j'attends du système qu'il fournisse ces bibliothèques, avec ces interfaces ». Au démarrage du programme, le système d'exploitation utilise un *éditeur de liens*, c'est-à-dire un logiciel chargé de repérer les bons fichiers de bibliothèque sur le système, de les charger en mémoire et de relier les références du programme au code et aux données contenus dans ces bibliothèques. Si les bibliothèques attendues sont absentes ou incompatibles, le programme ne peut pas démarrer correctement.

L'édition de liens dynamique est née à l'origine de fortes contraintes matérielles : les premiers systèmes disposaient de très peu de mémoire et de stockage, si bien que partager du code commun entre de nombreux processus et de nombreux exécutables permettait d'économiser beaucoup d'espace. Au lieu d'avoir une copie du même code de bibliothèque dans chaque programme, une seule copie pouvait être stockée sur le disque et mappée dans plusieurs processus à l'exécution. C'est pourquoi l'édition de liens dynamique est très répandue parmi les bibliothèques et les programmes Linux.

### Format ELF

Sous Linux, ce format standard pour les programmes et les bibliothèques s'appelle *ELF*, sigle de Executable and Linkable Format. 

Un fichier ELF contient des en-têtes qui décrivent son type et son contenu. Ces en-têtes indiquent si le fichier est un exécutable ou une bibliothèque. Ils décrivent quelles parties du fichier doivent être chargées en mémoire au démarrage du programme, et où se trouve le point d'entrée. Pour les exécutables liés dynamiquement, les métadonnées ELF indiquent aussi quelles bibliothèques partagées sont requises, afin que l'éditeur de liens puisse aller les chercher.

![L'éditeur de liens dynamique lit l'en-tête d'un exécutable ELF indiquant qu'il a besoin des bibliothèques A et C, et ne va chercher que celles-ci à l'exécution.](assets/en/33.webp)

### glibc

Presque tous les programmes de l'espace utilisateur d'un système Linux dépendent de sa bibliothèque C standard, couramment appelée *glibc* (GNU C library). Glibc fournit des briques de base telles que les fonctions d'entrée et de sortie, l'allocation de mémoire et la manipulation de chaînes de caractères. Elle fournit également de fines surcouches côté espace utilisateur autour des appels système (qui sont généralement écrits en assembleur), de sorte que l'appel d'un service du noyau depuis du code C ressemble à un appel de fonction C normal.

![Presque tous les programmes Linux appellent l'API glibc en C, dont les enveloppes d'appels système en assembleur atteignent l'API des appels système du noyau.](assets/en/34.webp)

Glibc est elle-même stockée sous la forme d'un fichier de bibliothèque partagée ELF. Cela signifie qu'elle est traitée comme n'importe quelle autre bibliothèque partagée : l'éditeur de liens dynamique charge glibc en mémoire au démarrage du programme. Comme presque tous les programmes s'appuient sur glibc, c'est généralement l'une des premières bibliothèques partagées à être chargées.

(Glibc est un logiciel vieux de presque 40 ans et il pose de nombreux problèmes. Le fait que la majorité de l'écosystème Linux en dépende a été largement critiqué, ce qui a favorisé le développement d'alternatives comme la bibliothèque standard **musl**, utilisée dans de grands projets dérivés de Linux comme Alpine Linux.)

### Runtime C

Au sein de la bibliothèque C standard se trouve un sous-ensemble de code spécifique souvent appelé *runtime C*. Le runtime C est la partie qui s'exécute avant et après la fonction principale du programme. Il met en place l'environnement initial du processus (arguments, variables d'environnement et zones de données initiales), appelle la fonction `main` du programme, puis gère la terminaison du programme et son code de sortie.

La séquence de démarrage d'un programme comporte donc plusieurs étapes. 
1. Le noyau charge l'exécutable
2. Le noyau examine ses en-têtes ELF et lance l'éditeur de liens dynamique. 
3. L'éditeur de liens dynamique charge (en général) la bibliothèque C standard et toutes les autres bibliothèques partagées requises. 
4. Le contrôle est transféré au point d'entrée du runtime C fourni par la bibliothèque standard. 
5. Ce n'est qu'une fois sa mise en place terminée que le runtime C appelle la fonction `main` du programme.

## Processus
<chapterId>a5c39183-758e-4599-b432-4af806177d69</chapterId>

Un *processus* est une instance en cours d'exécution d'un programme. Si vous lancez deux fois le même programme, vous obtenez généralement deux processus distincts : ils peuvent démarrer à partir du même fichier exécutable, mais ils ne partagent pas le même état. 

![Un même fichier exécutable lancé trois fois donne trois processus distincts.](assets/en/35.webp)

Un processus possède une identité appelée PID (identifiant de processus, *process ID*). Un PID est simplement un nombre que le noyau attribue afin de pouvoir désigner le processus avec précision (par les autres programmes et par le noyau lui-même).

![Le même exécutable lancé trois fois, chaque processus ayant son propre numéro PID attribué par le noyau.](assets/en/36.webp)

### Parents et enfants

Les processus sont organisés sous forme d'arbre.

Lorsqu'un processus demande au noyau de créer un autre processus, le créateur devient le parent et le nouveau processus devient l'enfant. Le noyau conserve cette relation :

* chaque processus a exactement un parent (sauf **PID 1**, la racine de l'arbre)
* chaque processus peut avoir zéro, un ou plusieurs enfants

Cette relation n'est pas seulement « bonne à savoir » : elle sert au contrôle et au nettoyage. Par exemple, un parent peut lancer plusieurs enfants pour effectuer un travail, puis attendre que ces enfants aient terminé.

Au sommet de l'arbre se trouve un processus spécial : *PID 1*. PID 1 est le premier processus de longue durée de l'espace utilisateur démarré pendant le démarrage du système (nous l'avons désigné comme le programme *init* dans le chapitre sur le démarrage du système d'exploitation).

C'est la racine de l'arbre des processus, et il est toujours présent comme « parent par défaut » en cas de besoin.

![Arbre des processus : le PID 1, le processus init, est le parent de trois processus, dont l'un a lui-même un enfant.](assets/en/37.webp)


Si un processus parent se termine alors que certains de ses enfants sont encore en cours d'exécution, ces enfants ne s'arrêtent pas automatiquement. Ils continuent de s'exécuter, mais deviennent des orphelins (ils n'ont plus leur parent d'origine). 

Le noyau les « rattache alors à un nouveau parent » (*re-parenting*) : il leur attribue un nouveau parent afin que l'arbre reste connexe. Le nouveau parent habituel est PID 1.

![Un processus parent s'est terminé, dessiné comme un fantôme avec des ailes et une auréole, et son enfant orphelin est rattaché au PID 1.](assets/en/38.webp)

Lorsqu'un processus se termine, il produit un code de sortie (un petit nombre qui indique comment il s'est terminé, par exemple succès ou code d'erreur). Le noyau conserve ce code afin que le parent puisse le récupérer.

Cela nous amène à deux autres termes :

**Zombie** : un processus terminé qui ne s'exécute plus, mais pour lequel le noyau conserve encore une trace minimale afin que le code de sortie puisse être collecté. Un zombie ne continue pas à s'exécuter et ne conserve pas toute sa mémoire. Il n'existe essentiellement que comme élément de comptabilité.

**Réaper (*reaping*)** : l'étape finale de nettoyage où le noyau supprime ce dernier enregistrement de comptabilité. Cela se produit lorsqu'un processus collecte le code de sortie d'un zombie.

Le processus qui collecte le code de sortie s'appelle le *reaper* (le « moissonneur »). Normalement, le parent est le reaper : il demande au noyau « mon enfant s'est-il terminé, et quel était son code de sortie ? ». Une fois cela fait, le zombie peut être entièrement supprimé.

Si un parent a disparu et ne peut pas récolter ses enfants, c'est là que PID 1 redevient important : les enfants orphelins sont rattachés à un nouveau parent, et PID 1 joue le rôle de reaper de secours afin que les zombies ne s'accumulent pas indéfiniment. 


### Ordonnanceur de processus et structures de tâche

Un ordinateur dispose généralement d'un petit nombre de cœurs de processeur, mais il exécute de nombreux processus. La partie du noyau qui décide quel processus s'exécute sur quel cœur, et pendant combien de temps, est l'*ordonnanceur de processus* (*process scheduler*). 

Un processus peut être en cours d'exécution, prêt à s'exécuter, en sommeil (en attente de quelque chose) ou arrêté. Les noms exacts varient, mais l'idée est que le noyau doit savoir si un processus peut progresser à l'instant présent ou non.

À l'intérieur du noyau, un processus est représenté par une structure de données appelée `task_struct`. En termes de langage C, il s'agit littéralement d'une struct : un bloc de champs que le noyau utilise comme fiche d'une tâche en cours d'exécution. 

Une `task_struct` contient, entre autres :

* L'identifiant du processus (PID), c'est-à-dire le petit entier que vous voyez dans des outils comme ps ou top.
* L'état d'ordonnancement actuel (en cours d'exécution, en sommeil, arrêté, etc.) ainsi que la priorité ou les paramètres d'ordonnancement utilisés par l'ordonnanceur.
* Des liens vers la description de la mémoire du processus (quelles plages de mémoire existent, à quoi elles servent et comment elles correspondent à la mémoire physique réelle).
* La table des descripteurs de fichiers ouverts (la liste du noyau indiquant « ce processus a actuellement le fichier X ouvert sous le descripteur 3 », etc.).
* Les informations d'identification et de sécurité (identifiant d'utilisateur, identifiant de groupe, capacités), ce qui permet au noyau de savoir ce que ce processus est autorisé à faire.
* L'état des signaux (les signaux sont des notifications asynchrones comme « terminer », « interrompre », « enfant terminé »).

Le travail de l'ordonnanceur est plus facile à comprendre si l'on sépare les processus en deux grandes catégories :

**Processus exécutables** : des processus qui pourraient progresser dès maintenant si on leur accordait du temps de processeur.

**Processus en attente** : des processus qui ne peuvent pas progresser pour le moment parce qu'ils attendent quelque chose (par exemple : l'arrivée de données depuis le disque, l'arrivée d'un paquet depuis le réseau, l'expiration d'un minuteur ou la libération d'un verrou).

L'ordonnanceur choisit principalement parmi les processus exécutables. Les processus en attente ne sont pas en concurrence pour le processeur tant que ce qu'ils attendent ne s'est pas produit.

## Segments de mémoire
<chapterId>8992c77a-83e0-4b13-b95c-3550a2cf8e95</chapterId>

Un programme en cours d'exécution a besoin de mémoire pour différents usages : les instructions qu'il va exécuter, les variables de longue durée qu'il conserve, les valeurs temporaires pendant ses calculs, et ainsi de suite. Les systèmes d'exploitation organisent généralement la mémoire d'un processus en plusieurs régions, chacune ayant un objectif différent et des permissions d'accès différentes (par exemple : lecture, écriture, exécution). 

![Mémoire d'un processus découpée en segments : texte ou code, données, BSS, tas, pile, ainsi que les arguments et les variables d'environnement.](assets/en/39.webp)

### Texte / code 

Cette région contient les instructions machine du programme (et souvent les instructions des bibliothèques qu'il utilise). Elle est généralement mappée en lecture et en exécution, mais pas en écriture. Le fait de ne pas être accessible en écriture est important, car cela empêche l'écrasement accidentel ou malveillant des instructions pendant l'exécution du programme.

Cette région est souvent partageable entre processus : si deux processus exécutent le même exécutable (ou utilisent la même bibliothèque partagée), le système d'exploitation peut mapper les mêmes pages physiques comme code pour les deux processus. Chaque processus voit toujours cette mémoire à ses propres adresses virtuelles, mais la RAM sous-jacente peut être partagée afin d'économiser de la mémoire.

### Données

C'est la région qui contient les données de longue durée du programme, qui existent pendant toute la durée du processus : les variables globales et les variables statiques. Elle est couramment divisée en sous-régions selon la mutabilité (c'est-à-dire si les octets doivent pouvoir être modifiés) et selon la façon dont les valeurs initiales sont fournies au démarrage du programme.

### BSS (initialisée à zéro)

Toutes les variables globales/statiques n'ont pas besoin d'octets explicites stockés dans le fichier exécutable. Si une variable globale/statique n'est pas initialisée, ou est initialisée à zéro, le programme s'attend tout de même à ce qu'elle commence avec tous ses bits à zéro, mais il serait inutilement coûteux de stocker une énorme suite de zéros dans le binaire.

C'est à cela que sert la région BSS : elle représente les « données initialisées à zéro ». L'exécutable n'enregistre généralement que la taille de cette région, et lorsque le programme est chargé, le noyau ou le chargeur s'assure que la mémoire correspondante démarre remplie de zéros.

Le nom BSS est historique : on l'explique souvent par « Block Started by Symbol », qui provient d'anciennes chaînes d'outils et conventions d'assembleur. Le point pratique important est que la BSS influe sur la quantité de mémoire utilisée par le programme lorsqu'il s'exécute, mais qu'elle n'occupe pas nécessairement le même espace dans le fichier exécutable.

### Tas (*heap*)

Parfois, vous avez besoin d'une mémoire qui survit à la fonction qui l'a créée (par exemple, vous construisez une structure de données et la renvoyez à l'appelant). Ce type de mémoire ne peut pas se trouver à un endroit qui est automatiquement récupéré lorsqu'une fonction se termine.

Le tas est la partie de la mémoire du processus utilisée pour ces allocations à « durée de vie manuelle ». Votre programme demande un bloc de N octets (généralement via `malloc`), puis le restitue explicitement (via `free`) lorsqu'il n'est plus nécessaire. Entre-temps, ce bloc reste valide même si la fonction qui l'a alloué s'est déjà terminée.

### Pile (*stack*)

La pile est la mémoire qu'un programme utilise pour les données de courte durée pendant l'exécution des fonctions. Lorsqu'une fonction démarre, elle obtient un peu d'espace de pile pour ses variables locales et ses valeurs temporaires. Lorsque la fonction se termine, cet espace est automatiquement récupéré.

La pile a une taille maximale fixe (une limite définie par le système et/ou l'environnement d'exécution). Si le programme utilise trop d'espace de pile (par exemple, une fonction qui s'appelle elle-même trop de fois, ou de très grandes variables locales), il peut dépasser cette limite et planter avec un *débordement de pile* (*stack overflow*).


### Arguments et variables d'environnement

Lorsqu'un processus démarre, il reçoit deux ensembles de chaînes de caractères.

Les arguments sont les mots de la ligne de commande que vous avez saisis après le nom du programme. Ils décrivent ce que cette exécution particulière doit faire (par exemple : quel fichier ouvrir).

Les variables d'environnement font partie de l'« environnement » propre à chaque processus : un ensemble de chaînes clé/valeur que le système d'exploitation attache à un processus lorsqu'il démarre. Elles constituent l'un des principaux moyens par lesquels le shell transmet du contexte à chaque programme que vous lancez : où chercher les exécutables (`PATH`), quel est votre répertoire personnel (`HOME`), quelle locale utiliser (`LANG/LC_*`), sur quel terminal vous vous trouvez (`TERM`), ainsi qu'une bonne part de la plomberie de bureau et de session (`DISPLAY`, `XDG_*`). Elles sont héritées par défaut : un processus démarre avec une copie de l'environnement de son parent, et peut ajouter, supprimer ou modifier des variables pour ses enfants.

## Sûreté et gestion de la mémoire
<chapterId>89188319-856b-4635-9c6b-ff550f2710b6</chapterId>

Les programmes utilisent la mémoire comme un endroit où stocker des données et comme un moyen de s'y référer plus tard. À l'exécution, les programmes créent, utilisent et suppriment constamment des structures de données. La sûreté mémoire signifie que le programme lit et écrit uniquement la mémoire qui lui appartient réellement, et seulement tant que cette mémoire est valide. Cette section présente les modes de défaillance courants, puis les stratégies d'allocation mémoire qui peuvent faciliter leur prévention.

### Vulnérabilités 
Les bugs mémoire sont dangereux parce qu'ils brisent une hypothèse fondamentale : qu'un morceau de code lit et écrit uniquement la mémoire qu'il avait prévu d'utiliser. Lorsque cette hypothèse tombe, le meilleur cas est un plantage net. Le pire cas est une corruption silencieuse : le programme continue de s'exécuter, mais avec des données incorrectes, un flux de contrôle incorrect, ou une exposition inattendue d'informations sensibles.

**Use after free** (utilisation après libération) se produit lorsque le code conserve un pointeur vers de la mémoire du tas, la libère, puis lit ou écrit malgré tout plus tard via l'ancien pointeur. Parfois, cela provoque un plantage immédiat (par exemple si la mémoire a été désallouée du espace d'adressage). Plus dangereux encore, cela ne plante souvent pas : l'allocateur a peut-être déjà réutilisé ce bloc pour un autre usage, de sorte que le pointeur périmé désigne désormais un objet différent. Cela peut provoquer un comportement « impossible », une corruption de données ou des failles de sécurité, car le programme lit ou écrit alors accidentellement la mauvaise chose.

**L'écriture ou la lecture hors limites** se produit lorsque le code lit ou écrit au-delà de la fin d'un tableau ou d'un tampon. Cela peut provoquer un plantage si l'accès atteint une page non mappée ou protégée, mais cela peut aussi lire silencieusement des données sans rapport ou corrompre des objets voisins. Les lectures hors limites peuvent divulguer des secrets (car vous finissez par lire des octets qui n'étaient pas destinés à être exposés). Les écritures hors limites peuvent corrompre des données de contrôle (pointeurs de fonction, adresses de retour, métadonnées de l'allocateur) et peuvent parfois être utilisées par un attaquant pour prendre le contrôle du programme.

**La déréférenciation de pointeur nul** se produit lorsque le code tente de lire ou d'écrire via un pointeur dont la valeur d'adresse est zéro. Sur la plupart des systèmes modernes, l'adresse zéro est volontairement laissée non mappée dans l'espace utilisateur, ce qui provoque un plantage immédiat (souvent signalé comme une erreur de segmentation). Dans certains contextes bas niveau, l'adresse zéro peut être traitée de façon particulière, ou un bug peut la rendre accidentellement accessible, ce qui peut transformer « ça plante » en « ça se comporte de manière étrange ».

**Les fuites de mémoire** se produisent lorsque le programme alloue de la mémoire sur le tas sans jamais la libérer, et perd en plus la dernière référence vers celle-ci. Cette mémoire reste réservée pour le processus alors que le programme ne peut plus l'utiliser. Ce n'est pas vraiment une vulnérabilité mémoire, et dans les programmes de courte durée cela peut ne pas avoir beaucoup d'importance, car le système d'exploitation récupère la mémoire à la fin du processus. Mais dans les programmes qui tournent longtemps, les fuites s'accumulent : l'utilisation de la mémoire augmente, les performances peuvent chuter, du swap peut se produire, et le processus peut finir par être tué pour avoir consommé trop de mémoire.

Tous les bugs ne sont pas des « bugs mémoire », mais de nombreux bugs non liés à la mémoire peuvent tout de même conduire à des problèmes de sûreté mémoire ou à un épuisement de la mémoire. Le schéma courant est que des erreurs de logique ou de gestion des ressources amènent le programme à calculer de mauvaises tailles, à sauter des vérifications, ou à conserver indéfiniment des ressources.

### Allocation de la mémoire

L'« allocation » désigne la façon dont un programme obtient de la mémoire pour ses structures de données. Les différentes zones de la mémoire ont des règles d'allocation et des caractéristiques de performance différentes. Plus votre stratégie d'allocation est compliquée, plus vous créez d'occasions d'utiliser de la mémoire après qu'elle a cessé d'être valide, ou simplement d'en perdre la trace. Une bonne règle par défaut est de choisir le modèle le plus simple qui convient aux données.

**La mémoire statique** (celle utilisée pour les variables globales et `static`) existe pendant toute la durée de vie du programme et c'est la plus simple à gérer. Elle est présente au démarrage du programme et toujours là à sa fin. Comme vous ne la créez ni ne la détruisez de façon répétée à l'exécution, il n'y a ni « l'avons-nous libérée trop tôt » ni « avons-nous oublié de la libérer ». Le compromis est la flexibilité : vous ne pouvez pas facilement la dimensionner en fonction des entrées à l'exécution.

**La mémoire de la pile** convient bien aux données de travail de courte durée. Lorsqu'une fonction s'exécute, elle dispose d'un espace pour les variables locales et les temporaires, et lorsque la fonction retourne, cet espace est récupéré automatiquement. Cela rend les règles de durée de vie claires et réduit les erreurs de nettoyage. Le compromis est sa durée de vie limitée : la mémoire de la pile n'est valide que tant que la fonction (ou la portée) qui l'a créée est active. Lorsque la fonction retourne, cet espace peut être réutilisé immédiatement par les appels suivants. La pile a aussi une taille limite, de sorte que des chaînes d'appels très profondes (ou d'énormes tampons locaux) peuvent la faire déborder.

**L'allocation sur le tas** entraîne plus de surcoût que l'allocation sur la pile, car quelqu'un doit suivre quels blocs du tas sont utilisés, quelle est leur taille, et où se trouve l'espace libre.

Une interface courante pour l'allocation sur le tas est :
* `malloc(size)` : demander un bloc d'au moins « size » octets et obtenir un pointeur vers celui-ci
* `free(ptr)` : rendre à l'allocateur un bloc précédemment alloué

De nombreux problèmes de performance et de bugs proviennent de nombreuses petites allocations sur le tas dont on essaie de garder la trace. Une amélioration courante consiste à regrouper les allocations afin que les durées de vie deviennent plus simples et plus structurées. Au lieu d'« allouer et libérer chaque objet indépendamment », si de nombreux objets sont censés avoir la même durée de vie, on les alloue ensemble et on les libère ensemble. Une implémentation courante de cette idée est l'*allocateur par arène* : vous allouez de nombreux objets liés à partir d'un seul gros bloc, puis vous les libérez tous en une fois lorsque vous n'en avez plus besoin. Cela réduit le nombre de libérations individuelles, réduit la fragmentation et rend plus difficile de fuir de la mémoire en oubliant de libérer un seul objet, car le nettoyage se fait au niveau du groupe.

# Niveau utilisateur
<partId>39c62001-e181-40b6-accd-bdb784fad162</partId>


## « Tout est fichier »
<chapterId>b6744ba7-c256-47e9-9a66-b906c614fc27</chapterId>

### La philosophie Unix

Unix est né au début des années 1970 aux Bell Labs, conçu par un petit groupe de développeurs travaillant sur des machines relativement faibles selon les standards actuels. La mémoire et le stockage étaient rares, et le système devait être suffisamment simple pour qu'une petite équipe puisse le comprendre et le maintenir. Plutôt que de tenter de concevoir un énorme système d'exploitation résolvant tous les problèmes au même endroit, ils se sont concentrés sur un petit noyau et un ensemble de programmes réutilisables qui s'exécutaient par-dessus. La plupart des interactions avec le système passaient par un shell textuel, où les utilisateurs saisissaient des commandes et combinaient des programmes en ligne de commande.

De ce contexte est née la philosophie Unix de base dans l'espace utilisateur : écrire de petits programmes qui font chacun une seule tâche et la font bien, leur faire lire des Inputs et écrire des Outputs dans des formats simples (souvent du texte brut), et les concevoir pour qu'ils puissent être connectés entre eux. Le shell et le modèle de processus permettent facilement d'enchaîner des programmes avec des pipes, de rediriger les Inputs et les Outputs, et de traiter de manière similaire les fichiers, les périphériques et certains canaux de communication. Une fois que vous comprenez comment les programmes utilisent ces abstractions génériques, il devient plus facile de raisonner sur les systèmes Unix dans leur ensemble, car le comportement de plus haut niveau est essentiellement construit en composant ces éléments.

Les noyaux Unix cherchent à exposer autant de ressources que possible à travers une seule abstraction : le **fichier**. Cela ne concerne pas seulement les documents ou les images stockés sur le disque. La même interface est utilisée pour les répertoires, les périphériques matériels, les canaux de communication entre programmes et même certaines vues du noyau lui-même. Cette idée est souvent résumée par « tout est fichier », et c'est l'une des principales raisons pour lesquelles les systèmes Unix paraissent simples et cohérents alors que le matériel et les logiciels sous-jacents sont très divers.

### Fichiers, répertoires et liens

Un fichier ordinaire est le cas le plus simple. C'est une séquence ordonnée d'octets accompagnée de métadonnées. Les métadonnées comprennent des éléments comme le nom du fichier, sa taille, son propriétaire et ses permissions. Le système d'exploitation ne se préoccupe pas de ce que ces octets « signifient ». Un éditeur de texte les interprétera comme des caractères, une visionneuse d'images comme des pixels, un lecteur vidéo comme des images et du son, et ainsi de suite. Du point de vue du noyau, il fournit simplement des opérations comme « ouvrir ce fichier », « lire quelques octets », « écrire quelques octets » et « fermer le fichier ».

Les fichiers sont organisés en **répertoires** (souvent appelés dossiers). Un répertoire est lui-même un type particulier de fichier qui stocke une liste de noms et les références associées à ces noms. Certains de ces noms renvoient à des fichiers ordinaires, d'autres à d'autres répertoires. En enchaînant les noms avec des barres obliques, on obtient un *chemin*, qui permet de dire au système « pars de ce répertoire et parcours ces noms jusqu'à atteindre le fichier qui m'intéresse ». 

Lorsque vous utilisez un chemin comme `/home/user/logs/app.log`, le noyau le résout composant par composant en parcourant ces tables : 
- Le répertoire situé tout en haut est appelé par convention le répertoire *racine* et s'écrit « / ». Tous les autres chemins se trouvent quelque part sous cette racine.
- puis il cherche « home » dans le répertoire racine
- puis « user » dans le répertoire `/home`
- puis « logs » dans le répertoire `/home/user`
- puis « app.log » dans le répertoire `/home/user/logs`

Parfois, on souhaite qu'un même fichier apparaisse à plusieurs endroits de l'arborescence sans copier son contenu. Les liens symboliques, souvent abrégés en **symlinks**, existent dans cet objectif. Un lien symbolique est un minuscule fichier dont le contenu n'est qu'un autre chemin. Lorsque vous ouvrez un lien symbolique, le noyau suit silencieusement le chemin qui y est stocké et ouvre la cible à la place. Cela permet aux administrateurs et aux programmes de réorganiser l'arborescence (ou de fournir des alias pratiques) sans déplacer les données sous-jacentes. 

### Périphériques, tubes et sockets

L'idée « tout est un fichier » devient plus intéressante lorsqu'on s'intéresse aux périphériques matériels. Dans des répertoires tels que `/dev`, vous trouverez de nombreuses entrées qui ressemblent à des fichiers mais ne stockent pas de données ordinaires sur le disque. Ce sont des fichiers de *périphérique* : de petits enregistrements que le noyau utilise pour exposer le matériel via la même interface open/read/write/close. Il existe deux grandes catégories de fichiers de périphérique : les **périphériques caractère** et les **périphériques bloc**.

Les périphériques caractère représentent des éléments avec lesquels on interagit généralement sous forme de flux d'octets. Parmi les exemples : les ports série, les claviers, les souris ou de simples capteurs matériels. Vous ouvrez le fichier de périphérique, puis vous lisez les octets à mesure qu'ils arrivent ou vous écrivez des octets pour envoyer des commandes. Il n'existe pas de notion de « saut à l'octet 1000 » dans le flux ; vous consommez simplement les octets dans l'ordre, au fur et à mesure que le périphérique les produit. Du point de vue du programme, cela ressemble beaucoup à la lecture ou à l'écriture d'un fichier ordinaire, mais en coulisses, le noyau dialogue avec le pilote du périphérique plutôt qu'avec un disque.

Les périphériques bloc représentent du matériel qui fonctionne naturellement par segments de données de taille fixe, comme les disques, les partitions ou certains types de mémoire non volatile. Au lieu de les traiter comme des flux sans fin, le noyau les considère comme des tableaux de blocs de taille identique. Un système de fichiers est alors superposé à un périphérique bloc pour transformer ces blocs en répertoires et en fichiers ordinaires. Lorsqu'un programme ouvre un fichier depuis un tel système de fichiers, il ne dialogue pas directement avec le périphérique bloc ; il s'adresse au code du système de fichiers, qui utilise à son tour le fichier de périphérique bloc pour lire et écrire les bons blocs aux bonnes positions.

Les processus ont aussi besoin de moyens pour communiquer entre eux et avec le réseau, et Unix réutilise là encore l'interface de fichier. Les **sockets** sont des points de terminaison de communication. Une socket réseau peut représenter une connexion TCP vers une autre machine ; une socket de domaine Unix peut représenter une connexion locale entre des processus du même système. Dans les deux cas, un programme peut obtenir un descripteur de socket, puis utiliser des opérations de lecture et d'écriture pour recevoir et envoyer des données. Les sockets de domaine Unix apparaissent souvent dans le système de fichiers sous forme d'entrées spéciales dans des répertoires comme `/run` ou `/tmp`, ce qui renforce l'idée que « vous ouvrez un chemin et vous communiquez à travers lui », même si les octets ne sont pas stockés sur le disque.

Un autre mécanisme de communication simple est le *tube* nommé (*pipe*), aussi appelé **FIFO**. FIFO signifie « first in, first out » (premier entré, premier sorti) : les données sont lues dans l'ordre où elles ont été écrites. Un tube nommé apparaît dans le système de fichiers avec un chemin, exactement comme un fichier ordinaire. Un processus l'ouvre en écriture, un autre l'ouvre en lecture. Le noyau transporte alors les octets de l'un à l'autre. Rien n'est stocké de façon permanente sur le disque ; l'entrée du tube nommé n'est qu'un point de rendez-vous permettant aux deux processus de se retrouver. Là encore, les programmes ouvrent simplement un chemin et utilisent les appels de lecture/écriture habituels, sans avoir besoin de savoir comment le noyau transmet les données.

### Une seule interface pour tout

All of these objects (regular files, directories, symlinks, device files, sockets and FIFOs) are not identical internally, but they all reuse the same small set of operations. Programs open them, read from them, write to them and close them using the same system calls. This uniform interface makes Unix systems easier to program against: tools that were originally designed to read from or write to regular files often work unchanged with device files, sockets or pipes.

This unification has trade-offs. Some resources do not naturally behave like byte streams, and forcing them into that shape can make interfaces harder to understand rather than simpler. Many devices and kernel features need operations that do not fit cleanly into read and write. The file metaphor can also hide important differences in performance and behavior. Treating a disk file, a terminal and a network socket as interchangeable "things you read and write" is convenient at first, but it can encourage code that ignores latency, blocking behavior or error modes that matter a lot for interactive or networked programs. In practice, Unix keeps the common subset of operations uniform, but still exposes many special cases and additional APIs to go beyond that subset.

## Permissions, processus et descripteurs de fichiers
<chapterId>64bbd2a4-b20e-4ee4-8f09-7b35bd8241de</chapterId>

Sur les premières machines Unix, le système d'exploitation était conçu pour que plusieurs personnes partagent le même matériel. Un grand ordinateur trônait dans une salle, et plusieurs utilisateurs s'y connectaient via des terminaux. Chaque personne avait son propre identifiant de connexion, ses propres programmes en cours d'exécution et ses propres fichiers, mais tous utilisaient le même processeur, la même RAM et les mêmes disques. Dès le départ, Unix avait besoin d'un moyen de séparer suffisamment ces utilisateurs pour que l'un d'eux ne puisse pas détruire accidentellement (ou délibérément) le travail d'un autre. C'est de là que viennent les utilisateurs, les groupes, les permissions et le modèle de processus : ce sont les outils de base que le noyau utilise pour décider « qui êtes-vous ? » et « qu'avez-vous le droit de faire ? ». 

### Sessions et utilisateurs

Lorsque vous vous connectez à un système Unix, le noyau crée pour vous une **session** de connexion. Une session est un groupe de processus qui partagent un contexte commun : un terminal de contrôle, une identité d'utilisateur et un environnement. Le programme qui gère la connexion vérifie votre mot de passe, puis lance un shell ou un bureau comme premier processus de cette session. À partir de là, chaque commande que vous exécutez devient un processus enfant de ce shell. Si vous fermez le terminal ou vous déconnectez, la session prend fin ; votre terminal ou votre poste graphique est libéré pour la connexion suivante.

![Séquence de connexion : un terminal mène à un login, qui ouvre une session shell qui lance des processus enfants.](assets/en/40.webp)

La partie « qui êtes-vous ? » est représentée par les **comptes** utilisateur. Chaque utilisateur a un nom d'utilisateur (comme « alice » ou « root »), mais en interne, le noyau utilise un identifiant d'utilisateur numérique, souvent abrégé en *UID*. Chaque processus possède un UID, et le noyau s'en sert pour décider à quoi il peut accéder. Le compte du *superutilisateur*, traditionnellement appelé `root`, possède un UID spécial (généralement 0) qui contourne la plupart des vérifications ; c'est pourquoi exécuter des programmes en tant que root est puissant mais dangereux.

**Groups** are a second axis for permissions. A group is a named collection of users, again represented internally by numeric group ids (*GIDs*). A user can belong to several groups at once. This allows the system to express simple policies like "this directory is writable by anybody in the ‘developers’ group, but not by other users" without having to list every user individually.

### Permissions sur les fichiers

La partie « qu'avez-vous le droit de faire ? » est représentée par les **permissions**. Les permissions sur les fichiers sont généralement représentées par trois petits groupes d'indicateurs : un groupe pour le propriétaire du fichier, un pour le groupe associé au fichier, et un pour tous les autres. Chaque groupe peut contenir jusqu'à trois permissions de base :

* `r` (read)
* `w` (write)
* `x` (execute)

For a regular file:

* *read* (lecture) signifie que le processus peut lire les octets du fichier
* *write* (écriture) signifie qu'il peut modifier ces octets
* *execute* (exécution) signifie qu'il peut demander au noyau de charger le fichier en mémoire comme un programme et de l'exécuter

Pour un répertoire, les mêmes lettres ont des effets légèrement différents :

* *read* contrôle si vous pouvez lister les noms des entrées du répertoire
* *write* contrôle si vous pouvez créer ou supprimer des entrées dans ce répertoire
* *execute* contrôle si vous avez le droit d'« entrer » dans le répertoire lorsque le noyau parcourt un chemin (par exemple, pour ouvrir /home/alice/file.txt, il doit « entrer » dans /home et /home/alice)

Si une permission n'est pas accordée, vous voyez un tiret à la place de la lettre :

* `-` signifie « cette permission n'est pas accordée ici »

Si vous consultez le listing détaillé produit par une commande telle que `ls -l`, vous pourriez voir quelque chose comme :

```
-rwxr-x---
```

Ces 10 caractères se lisent ainsi :

* `-` : type de l'objet (« - » signifie fichier ordinaire, « d » signifierait répertoire)
* `rwx` : permissions du propriétaire du fichier (lecture, écriture, exécution)
* `r-x` : permissions du groupe (lecture, pas d'écriture, exécution)
* `---` : permissions des autres (pas de lecture, pas d'écriture, pas d'exécution)

Lorsque vous exécutez une commande telle que `chmod`, vous demandez simplement au noyau de modifier ces indicateurs.

### Descripteurs de fichier

Chaque programme en cours d'exécution est encapsulé dans un *processus*, et le noyau conserve pas mal d'informations sur ce processus : à quel utilisateur et à quels groupes il appartient, à quel terminal (le cas échéant) il est rattaché, quel répertoire de travail courant il utilise, et quels fichiers et canaux de communication il a actuellement ouverts. Les Inputs et les Outputs sont gérés via des **descripteurs de fichier**. 

Un descripteur de fichier est un petit entier non négatif utilisé par un processus pour faire référence à une ressource ouverte. 

Par convention, chaque processus démarre avec au moins trois descripteurs de fichier déjà ouverts. 

Le descripteur 0 est l'*entrée standard*, utilisée pour lire des données. 

Le descripteur 1 est la *sortie standard*, utilisée pour la sortie normale du programme. 

Le descripteur 2 est l'*erreur standard*, utilisée pour les messages d'erreur et les diagnostics. 

Lorsqu'un processus ouvre un fichier ou un socket, le noyau choisit le plus petit numéro de descripteur inutilisé (3, 4, 5, 6, etc.) et l'associe à cette ressource. À partir de là, le processus n'a plus besoin de répéter le chemin ou les détails du socket ; il dit simplement « lire depuis le descripteur 3 » ou « écrire dans le descripteur 5 », et le noyau retrouve la vraie ressource. Le « fichier » de « descripteur de fichier » correspond au sens large d'Unix : l'objet sous-jacent peut être un fichier ordinaire, un terminal, un pipe, un socket ou un périphérique.

![Via le noyau, un processus utilise les descripteurs de fichier 0, 1 et 2 pour l'entrée, la sortie et l'erreur du shell, et 3 et plus pour les fichiers ouverts.](assets/en/41.webp)

Lorsque vous exécutez un programme depuis un shell, le shell transmet ses propres descripteurs au processus enfant afin que le programme lise depuis votre terminal et y réécrive. La redirection du shell (`>`, `<`, `2>`, etc.) fonctionne en réarrangeant ces numéros avant le démarrage du nouveau programme. 

Par exemple, si vous redirigez la sortie vers un fichier, le shell ouvre d'abord le fichier, obtient un descripteur pour celui-ci, puis demande au noyau de faire de ce descripteur le descripteur 1 de l'enfant. L'enfant, lui, écrit simplement dans le descripteur 1 comme d'habitude ; il n'a pas besoin de savoir si cela va vers un terminal, un fichier ou autre chose.

![Redirection : le noyau fait pointer le descripteur de fichier 1 du processus vers un fichier au lieu de la sortie standard du shell.](assets/en/42.webp)

### Création de nouveaux processus

Les nouveaux processus sous Unix sont créés d'une manière que beaucoup de gens trouvent peu intuitive. Au lieu d'un appel unique qui dit « démarre ce programme avec ces options », le modèle traditionnel est divisé en deux étapes distinctes : `fork` et `exec`. Cette conception est puissante mais aussi étrange : un programme demande d'abord au noyau de créer un enfant qui est presque une copie exacte de lui-même, et ce n'est qu'ensuite que cet enfant se transforme en le nouveau programme que l'on voulait réellement exécuter. 

Fork demande au noyau de faire une copie du processus courant. Après un fork réussi, deux processus s'exécutent : l'original (le parent) et un nouveau (l'enfant). Ils poursuivent tous deux l'exécution à partir de la même ligne de code, avec le même contenu mémoire, le même répertoire courant et les mêmes descripteurs de fichier ouverts. Le noyau attribue à l'enfant un nouvel identifiant de processus, et l'appel à fork renvoie des valeurs différentes dans les deux processus afin qu'ils puissent savoir qui est qui. 

Exec, abréviation de « execute » (exécuter), remplace l'image du processus courant par un nouveau programme chargé depuis un fichier exécutable. Lorsqu'un processus appelle exec, le noyau abandonne ses segments de code et de données actuels et mappe à la place les segments de l'exécutable demandé, en conservant certains éléments tels que les descripteurs de fichier ouverts, les identifiants d'utilisateur et (éventuellement) les variables d'environnement. 

Le schéma habituel dans les shells et de nombreux autres programmes est : « fork, ajuster quelques détails dans l'enfant, puis utiliser exec pour remplacer l'enfant par un nouveau programme ».

![Fork puis exec : le processus x se copie lui-même, chaque copie vérifie le résultat du fork, et l'enfant appelle exec pour devenir le programme du fichier y.](assets/en/43.webp)

Historiquement, ce modèle en deux étapes provient des premiers systèmes Unix, qui fonctionnaient sur du matériel limité. Les concepteurs du noyau voulaient un ensemble réduit et uniforme d'appels système, ainsi que la possibilité de construire des comportements plus complexes en les combinant. À l'époque, les processus étaient petits, et les copier au moment du fork n'était pas aussi coûteux qu'aujourd'hui. Fork offrait aussi un moyen pratique de démarrer des processus enfants héritant de la majeure partie de l'état du parent, ce qui était utile pour les shells et les serveurs qui voulaient ajuster seulement quelques détails avant d'exécuter un autre programme. Avec le temps, les techniques de copie sur écriture (copy-on-write) ont réduit le coût de la copie, mais l'interface de base fork/exec est restée, en grande partie parce que beaucoup de code existant en dépendait.

L'inconvénient de ce modèle est qu'il est facile de se tromper sur les détails. Comme fork commence par dupliquer presque tout, l'enfant hérite par défaut de tous les descripteurs de fichier ouverts. Si le parent avait un fichier sensible ouvert, ou un socket réseau utilisé pour communiquer avec un service privilégié, et qu'il oublie de fermer ces descripteurs ou de les marquer comme « à ne pas hériter », le nouveau programme y aura accès de façon inattendue. Cela peut devenir un problème de sécurité, surtout lors du démarrage de programmes qui s'exécutent avec des permissions différentes ou qui sont moins fiables. Les variables d'environnement et le répertoire courant peuvent aussi laisser fuiter des informations ou influencer le comportement d'une manière que le parent n'avait pas prévue.

Il y a aussi des problèmes de performances. Même avec la copie sur écriture, créer un enfant avec fork implique de mettre en place un nouveau mappage de mémoire virtuelle qui reflète au départ celui du parent. Pour de très gros processus, cela peut rester coûteux, car le noyau doit dupliquer les tables de pages et d'autres structures de gestion, même si l'enfant s'apprête à appeler exec et à remplacer toute sa mémoire par autre chose. Dans les programmes multithreads, fork pose des complications supplémentaires : seul le thread qui appelle fork est conservé dans l'enfant, tandis que les autres disparaissent simplement, ce qui peut laisser des structures de données globales dans des états incohérents. 

En raison de ces pièges, le standard POSIX a ensuite introduit `posix_spawn` comme moyen de plus haut niveau pour démarrer un nouveau programme. Au lieu de faire explicitement un fork puis d'appeler exec dans l'enfant, un programme appelle posix_spawn avec une description de ce qu'il veut : quel programme exécuter, quels arguments et quel environnement utiliser, quels descripteurs de fichier transmettre ou fermer, et éventuellement quel répertoire ou quels identifiants adopter. L'implémentation peut alors créer le processus enfant de manière plus directe et plus contrôlée, souvent sans effectuer de copie complète du parent. Cela peut être plus rapide, évite de nombreux problèmes d'héritage accidentel et donne une description plus claire de l'état initial du nouveau processus. De l'extérieur, le résultat est le même qu'avec fork et exec : un nouveau processus enfant apparaît, avec son propre identifiant de processus, exécutant le programme demandé.

![Avec posix_spawn, le processus x demande directement au noyau un nouveau processus exécutant le fichier y, sans étape fork et exec.](assets/en/44.webp)

### Daemons et systèmes d'initialisation

Tous les programmes ne sont pas lancés par une personne qui tape une commande. De nombreux programmes sont conçus pour s'exécuter en arrière-plan et fournir un service, comme la gestion des connexions réseau, l'enregistrement de messages dans des journaux, la planification de tâches, etc. Ces programmes de service en arrière-plan sont couramment appelés **Daemons**. Un Daemon démarre généralement au moment du démarrage du système, continue de s'exécuter pendant une longue période et n'a pas de terminal attaché. 


Même si les Daemons s'exécutent « en arrière-plan », ils commencent leur vie comme n'importe quel autre processus, avec les mêmes notions d'*entrée standard*, de *sortie standard* et d'*erreur standard*. La différence est qu'un Daemon n'a généralement pas de terminal vers lequel les faire pointer. Pour cette raison, les Daemons s'assurent généralement que l'entrée standard provient de `/dev/null` (un fichier spécial qui agit comme un trou noir : les données qui y sont écrites sont supprimées, et toute tentative de lecture renvoie toujours « fin de fichier »), et que la sortie standard et l'erreur standard vont quelque part de sensé, comme un fichier journal ou un système de journalisation centralisé. 

Les systèmes modernes préfèrent souvent les Daemons supervisés : un gestionnaire démarre le Daemon, le surveille, le redémarre s'il plante, et conserve une trace claire indiquant s'il est en cours d'exécution.

Ce gestionnaire fait partie de ce que nous avons appelé précédemment le *système d'initialisation* (*init system*) : le premier programme de l'espace utilisateur (PID1), qui démarre pendant le boot puis lance le reste du système. Le système d'initialisation le plus répandu sur les distributions Linux modernes est `systemd`, `OpenRC` arrivant loin derrière en deuxième position. 

Les deux adoptent des approches différentes pour cette tâche. Tous deux peuvent démarrer des services au boot, les arrêter à l'extinction, et vous fournir des commandes pour gérer les services pendant que la machine fonctionne, mais :

- Systemd utilise un format de configuration assez uniforme pour décrire les services et leurs relations, et il les suit activement après leur démarrage. Il peut lancer de nombreux services en parallèle, les redémarrer en cas d'échec, et fournir une interface cohérente à l'échelle du système. Le revers de la médaille est qu'il s'agit d'un vaste ensemble de composants intégrés : il y a donc plus de complexité concentrée au même endroit, et les programmes conçus autour de lui tendent à suivre sa manière de faire, ce qui peut les rendre plus difficiles à exécuter sur des installations Linux qui n'utilisent pas systemd.

- OpenRC est plus traditionnel et davantage axé sur les scripts. Les services sont généralement démarrés et arrêtés à l'aide de scripts shell lisibles, et il cherche à rester plus proche du style Unix traditionnel des « petits outils qui travaillent ensemble ». Cela peut le rendre plus simple à inspecter et à personnaliser. Le revers de la médaille est que l'on dépend souvent d'outils distincts pour des fonctionnalités que systemd intègre étroitement, et que le comportement des services peut varier davantage selon la façon dont ces scripts sont écrits.

## Options de communication inter-processus
<chapterId>bd42135b-188d-4fe6-b8eb-35353e6ccd55</chapterId>

La plupart des systèmes Unix finissent par exécuter de nombreux petits processus qui coopèrent. Parfois cette coopération est explicite, comme un shell qui exécute un programme et envoie sa sortie à un autre. Parfois elle est cachée, comme une application de bureau qui dialogue avec un service en arrière-plan, ou un serveur web qui confie du travail à des processus de travail. C'est ce qu'on appelle la **communication inter-processus** : l'ensemble des fonctionnalités du noyau qui permettent à un processus d'envoyer des données à un autre, ou de lui signaler « quelque chose s'est produit, réagis ». 

Un bon modèle mental consiste à se dire que les processus ne vont pas « piocher » dans la mémoire des uns et des autres. Par défaut, ils sont isolés. Lorsqu'ils ont besoin de se coordonner, ils demandent au noyau de mettre en place un canal de communication. Un processus écrit dans ce canal, un autre y lit, et le noyau s'occupe de la mise en mémoire tampon, des permissions, et du réveil des lecteurs et des écrivains lorsque l'autre côté devient prêt.

### Tubes (pipes)

Le canal le plus simple est le **tube** (*pipe*). Un tube est un flux d'octets à sens unique : une extrémité sert à écrire, l'autre à lire. Les tubes sont surtout visibles dans les shells, car le shell peut connecter des programmes comme « A | B » : le programme A écrit des octets, le programme B lit ces octets comme son entrée. En coulisses, le tube est représenté par des descripteurs de fichier, si bien que la lecture depuis un tube utilise la même opération de lecture que pour un fichier. Les tubes sont excellents pour transmettre des données en flux et dans l'ordre, mais ils ne préservent pas les « frontières de message » : si vous écrivez « hello » puis « world », le lecteur voit simplement un flux d'octets et peut les recevoir par morceaux qui ne correspondent pas à vos appels d'écriture.

### Tubes nommés (FIFO)

A **named pipe** (also called a *FIFO*) is the same idea, but with a name in the filesystem so unrelated processes can rendezvous. With a regular pipe, the two endpoints usually come from a parent process that creates the pipe and then starts children that inherit the file descriptors. With a FIFO, one process can open a path for reading and another can open the same path for writing, and the kernel connects them. The FIFO file itself is not a place where the data is stored long-term; it is a meeting point the kernel uses to attach the two processes. Like pipes, FIFOs are byte streams with ordering, not message packets.

### Signaux

Les **signaux** forment une catégorie différente : ce ne sont pas un flux de données, mais plutôt une forme de notification. Un signal est un « événement » asynchrone que le noyau délivre à un processus, généralement pour lui demander de s'arrêter, de se mettre en pause, de continuer, ou de gérer une condition exceptionnelle. Par exemple, lorsque vous appuyez sur Ctrl+C dans un terminal, le pilote du terminal provoque l'envoi d'un signal au groupe de processus au premier plan pour demander son interruption. Les signaux sont volontairement petits et limités : le but n'est pas de transférer de gros volumes de données, mais d'interrompre le flux normal d'exécution afin que le programme puisse réagir. Comme ils peuvent arriver presque à tout moment, les programmes doivent les gérer avec soin, et ils conviennent mieux à de simples événements de contrôle qu'à une communication structurée.

### Sockets

Les **sockets** sont les points de terminaison de communication à usage général, utilisés à la fois pour l'IPC local et pour le réseau. Contrairement aux tubes, les sockets sont généralement bidirectionnelles : chaque côté peut à la fois lire et écrire. Il existe deux grandes familles. Les *sockets de domaine Unix* servent à la communication entre processus sur une même machine ; elles apparaissent souvent comme des entrées spéciales du système de fichiers et sont couramment utilisées par les services et les Daemons pour proposer une API locale. Les *sockets réseau* servent à la communication entre machines, au moyen de protocoles internet comme *TCP* ou *UDP*. Les sockets TCP se comportent comme des flux d'octets fiables (similaires à un tube, mais à travers le réseau), tandis que les sockets UDP se comportent plutôt comme des paquets indépendants (chaque envoi correspond à un datagramme). Les sockets constituent une boîte à outils plus vaste que les tubes : elles prennent en charge les modèles client/serveur (un processus écoute, d'autres se connectent), peuvent transporter des métadonnées de connexion structurées et, avec les sockets de domaine Unix, peuvent même prendre en charge des fonctionnalités avancées comme la transmission de descripteurs de fichier entre processus.

### Files de messages

Au lieu d'un flux continu d'octets, une **file de messages** est une boîte aux lettres gérée par le noyau qui contient des messages distincts. Un émetteur dépose un message ; un récepteur lit le message suivant. Le noyau préserve les frontières entre messages, ce qui permet de traiter chaque message comme une unité (souvent avec des priorités optionnelles). Cela peut simplifier la structure du programme par rapport à un flux d'octets lorsque l'on pense naturellement en « requêtes » et « réponses ». Le revers de la médaille est que le noyau effectue plus de comptabilité que pour un simple tube, et que l'on est généralement limité par les plafonds de la file et la taille des messages.

### Mémoire partagée et sémaphores

La **mémoire partagée** est le moyen le plus rapide pour des processus d'échanger de grandes quantités de données, car elle évite de copier les données à travers le noyau à chaque transfert. L'idée est simple : le noyau associe les mêmes pages de mémoire physique à l'espace d'adressage virtuel de deux processus (ou plus). Ensuite, les deux processus peuvent lire et écrire directement les mêmes octets, comme s'il s'agissait de mémoire ordinaire. Le rôle du noyau consiste principalement à créer la région, à la mapper et à faire respecter les permissions. La difficulté réside dans la coordination : si deux processus peuvent écrire dans la même mémoire en même temps, il faut des règles sur qui écrit quoi, et sur le moment où les lecteurs peuvent se fier au contenu.

C'est là qu'interviennent les **sémaphores**. Un sémaphore est une primitive de synchronisation : un compteur géré par le noyau, utilisé pour contrôler l'accès à une ressource partagée ou pour coordonner les étapes d'un travail. Un usage courant est l'exclusion mutuelle : on traite le sémaphore comme un verrou afin qu'un seul processus à la fois entre dans une section critique qui touche à un état partagé. Un autre usage est la signalisation : un processus « poste » pour indiquer que les données sont prêtes, un autre « attend » que cela se produise. Les sémaphores apparaissent le plus souvent aux côtés de la mémoire partagée, car la mémoire partagée seule offre la vitesse mais pas la sécurité : il faut encore un moyen d'empêcher les conditions de concurrence et d'exprimer un ordre.

## Shell Unix, utilitaires de base et variables d'environnement
<chapterId>c9419f4f-3409-445e-8b67-37b48eff78bf</chapterId>

L'essentiel de ce que l'on appelle « utiliser Unix » se déroule dans l'espace utilisateur : vous vous connectez, vous obtenez un *shell*, et vous lancez de petits programmes qui lisent des entrées et affichent des sorties. Le shell est le programme qui lit votre ligne de commande, démarre les programmes et les relie entre eux. C'est un programme comme un autre, mais il occupe une position particulière : c'est généralement la première chose avec laquelle vous interagissez après la connexion, et il est chargé de démarrer la plupart des autres programmes que vous exécutez. 

Vous verrez souvent le mot `tty`. Il vient de **teletypewriter** (téléscripteur). Les premiers terminaux étaient littéralement des machines semblables à des machines à écrire, qui imprimaient la sortie sur papier. Ils sont ensuite devenus des terminaux vidéo, mais Unix a conservé ce nom.

![Ancienne photo en noir et blanc d'un homme tapant sur un téléscripteur, la machine qui a donné leur nom aux terminaux, tty.](assets/en/45.webp)

Une des grandes idées de l'espace utilisateur Unix est la *composabilité* : au lieu de quelques programmes gigantesques qui font tout, on dispose de nombreux petits outils qui font chacun une seule tâche, et on les relie entre eux. Cela fonctionne parce que les outils suivent généralement un contrat simple : lire des octets sur l'entrée standard, écrire des octets sur la sortie standard, et écrire les erreurs sur l'erreur standard. Si les programmes se comportent ainsi, on peut les enchaîner sans qu'ils aient besoin de se connaître. Et comme sous Unix (presque) « tout est fichier », presque toutes les données peuvent être traitées comme un flux de texte, circulant d'un programme à l'autre et étant modifié au passage. Le texte est l'*interface universelle* que les programmes Unix peuvent utiliser pour interopérer.

Les **tubes** (*pipes*) sont la fonctionnalité du shell qui rend tout cela naturel. Un tube relie la sortie standard d'un programme à l'entrée standard d'un autre. Si vous écrivez `A | B`, le shell lance les deux programmes et crée un tube entre eux, de sorte que tout ce que A affiche devient ce que B lit. Cela ne nécessite aucune « prise en charge spéciale » dans A ou B : ils lisent simplement leur entrée et écrivent leur sortie comme d'habitude.

You can also redirect these data flows outside the terminal. Instead of sending output to the terminal, you can send it to a file with `>`, or append with `>>`. You can feed a file into a program with `<`. And because errors are usually separated from normal output, you can redirect standard error specifically (commonly with `2>`). All of this is just the shell rearranging the program’s standard file descriptors before it starts the program. 

### Utilitaires de base

Les **utilitaires de base** (*core utils*) d'Unix sont les petits programmes du quotidien qui rendent ce style pratique. Selon les systèmes, ils sont empaquetés différemment, mais le thème commun est simple : des outils orientés texte que l'on peut combiner. Parmi les exemples courants :

* `ls` (list directory contents)
* `cp`, `mv`, `rm` (copier, déplacer, supprimer des fichiers)
* `mkdir`, `rmdir` (create/remove directories)
* `cat` (afficher un fichier), `less` (consulter un texte page par page)
* `head`, `tail` (prendre le début/la fin d'un flux)
* `grep` (rechercher les lignes qui correspondent à un motif)
* `find` (parcourir des répertoires et sélectionner des fichiers)
* `sort`, `uniq` (réordonner les lignes et supprimer les doublons)
* `wc` (compter les lignes/mots/octets)
* `sed`, `awk` (transformations de texte en flux, plus programmables)
* `xargs` (transformer des lignes d'entrée en arguments de commande)
* `tar` (empaqueter/dépaqueter des fichiers d'archive)
* `ps`, `top` (inspect running processes)
* `kill` (send a signal to a process)

Sur de nombreux postes de travail et serveurs Linux, ces utilitaires proviennent du projet *GNU* (GNU coreutils, GNU grep, GNU sed, etc.). Ils ont tendance à être riches en fonctionnalités et cohérents d'une distribution Linux complète à l'autre. *BusyBox* adopte une approche différente : il fournit bon nombre des mêmes noms de commandes, mais implémentés dans un seul petit exécutable, destiné aux systèmes minimaux.

### Variables d'environnement

Une **variable d'environnement** est une variable qui contient une chaîne de caractères et qui est rattachée à un processus en cours d'exécution. Le shell en définit certaines pour vous, et vous pouvez définir les vôtres. Lorsqu'un processus en lance un autre, l'enfant hérite généralement d'une copie de l'environnement du parent. Les variables d'environnement constituent donc un moyen simple de transmettre une configuration partagée sans réécrire chaque ligne de commande.

Voici quelques variables d'environnement que vous verrez souvent :

* `HOME` : le chemin de votre répertoire personnel
* `USER`: your username
* `SHELL` : le chemin de votre shell de connexion
* `PWD` : le répertoire de travail courant (ce que vous obtenez en exécutant pwd)
* `LANG` : les paramètres de langue/de locale (encodage du texte, règles de tri, messages)
* `EDITOR` : l'éditeur de texte qu'un programme doit lancer lorsqu'il en a besoin d'un
* `TMPDIR` : l'emplacement où placer les fichiers temporaires (s'il est défini)
* `PATH` : l'endroit où chercher les commandes exécutables  

`PATH` est une liste de répertoires (séparés par des deux-points) que le shell parcourt lorsque vous saisissez une commande. Si vous tapez `ls`, le shell examine chaque répertoire de PATH, dans l'ordre, jusqu'à en trouver un qui contient un fichier exécutable nommé « ls ».

Si la commande n'est pas une commande intégrée au shell, celui-ci parcourt les répertoires listés dans `PATH`, dans l'ordre, à la recherche d'un fichier exécutable portant ce nom. La première correspondance l'emporte. Par exemple, si `PATH` ressemble à ceci :

```
/usr/local/bin:/usr/bin:/bin
```

and you type:

```
mytool
```

le shell vérifiera :

```
/usr/local/bin/mytool
/usr/bin/mytool
/bin/mytool
```

et exécutera le premier qui existe et qui est exécutable. L'ordre compte : si deux répertoires différents contiennent un programme du même nom, c'est celui qui apparaît en premier dans PATH que vous exécuterez.

Si vous saisissez une commande contenant une barre oblique, `PATH` n'est pas utilisé. Par exemple, `./script` signifie « exécuter le fichier nommé script dans le répertoire courant ». `/usr/bin/python` signifie « exécuter exactement le fichier Python que vous trouverez dans /usr/bin ».

## Répertoires courants
<chapterId>cb905809-cf39-4609-973d-038c7ac900c7</chapterId>

### Une arborescence unique

Les systèmes de type Unix tels que Linux exposent une arborescence de répertoires unique qui part du répertoire racine, noté `/`. Tout le reste est placé quelque part sous cette racine : programmes, configuration, fichiers des utilisateurs, périphériques, et même certaines vues du système en cours d'exécution fournies par le noyau. 

### Les principaux répertoires

Voici les répertoires que vous verrez sur la plupart des systèmes Linux :

* `/` : la racine de toute l'arborescence du système de fichiers.

* `/bin` : les programmes essentiels en ligne de commande nécessaires à l'usage de base et à la récupération du système (des choses comme `sh`, `ls`, `cp`). 

* `/boot` : les fichiers utilisés pour le démarrage, comme l'image du noyau et la configuration du chargeur d'amorçage (courant sur de nombreuses installations Linux).

* `/dev` : les fichiers de périphériques : des entrées fournies par le noyau pour que les programmes puissent communiquer avec le matériel et les pseudo-périphériques à l'aide d'opérations de type fichier.

* `/etc` : les fichiers de configuration à l'échelle du système. Ce sont généralement des fichiers texte brut qui contrôlent le comportement des services et des programmes sur cette machine précise.

* `/home` : les répertoires personnels des utilisateurs. Chaque utilisateur obtient généralement `/home/<name>` pour ses fichiers et sa configuration propre.

* `/lib` (et `/lib64` sur certains systèmes) : les bibliothèques partagées nécessaires aux programmes essentiels. Une bibliothèque est du code réutilisable que les programmes chargent et utilisent à l'exécution.

* `/media` : souvent utilisé pour les supports amovibles (clés USB, disques externes) que le système monte automatiquement.

* `/mnt` : un emplacement traditionnel pour monter (rattacher) temporairement un autre système de fichiers, comme un disque distinct, pour un usage manuel.

* `/opt` : les logiciels facultatifs « tiers » ou de fournisseurs qui ne souhaitent pas suivre l'organisation normale de `/usr`. Vous y verrez souvent de gros paquets autonomes.

* `/proc` : un système de fichiers virtuel qui expose des informations sur les processus en cours d'exécution et sur une partie de l'état du noyau. Les fichiers qui s'y trouvent sont générés par le noyau ; ils ne sont pas stockés sur le disque.

* `/root` : le répertoire personnel de l'utilisateur `root` (administrateur). Il est volontairement séparé de `/home`.

* `/sbin` : les programmes essentiels d'administration système (des outils destinés principalement à l'administrateur, comme les utilitaires réseau ou disque). Même remarque que pour `/bin` : il s'agit parfois d'un lien vers `/usr/sbin`.

* `/srv` : les données que cette machine sert à d'autres ordinateurs (par exemple les fichiers d'un site web). Tous les systèmes ne l'utilisent pas, mais quand c'est le cas, il sert à garder le contenu servi à un endroit prévisible.

* `/tmp` : les fichiers temporaires. Les programmes peuvent y placer des fichiers brouillons de courte durée. Il est courant que `/tmp` soit vidé au redémarrage.

* `/usr` : la plupart des programmes « normaux » installés et les données en lecture seule qu'ils utilisent. Considérez-le comme l'essentiel des logiciels de l'espace utilisateur du système d'exploitation.

* `/usr/bin`, `/usr/sbin` : les principaux emplacements des commandes installées (commandes des utilisateurs ordinaires dans `/usr/bin`, commandes orientées administration dans `/usr/sbin`).

* `/usr/lib` : les bibliothèques des programmes installés sous `/usr`.

* `/var` : les données « variables » : ce qui change pendant le fonctionnement du système, comme les journaux, les caches, les bases de données et les files d'attente.

* `/var/log` : les fichiers journaux : les traces de ce que les services et le système ont fait.

* `/run`: Runtime state created since boot: small files that represent running services, process IDs, and other "this boot session" data. (Historically some of this lived in `/var/run`.)

* `/sys` : un autre système de fichiers virtuel qui expose les informations sur le matériel et les pilotes de façon structurée. Il est lui aussi généré par le noyau.

### Pour aller plus loin

Ceci est la fin du cours. Si vous l'avez suivi jusqu'au bout, bravo : ce n'est pas le genre de contenu que l'on termine « par accident ».

L'objectif n'a jamais été de transformer ces sujets en un tas de faits à mémoriser, mais de vous donner une carte plus claire de ce qui appartient à quel endroit, et de ce dont chaque couche est responsable.

Ce qui compte, c'est que vous avez maintenant un meilleur « sens des lieux ». Quand quelque chose vous paraît confus, ne le prenez pas pour un échec personnel : dites-vous plutôt « je ne sais pas encore à quelle couche cela appartient ». Revenez en arrière, placez-le sur la carte, et il devient généralement beaucoup plus facile d'y réfléchir.

Good luck!

# Section finale
<partId>98080261-02d2-41b4-892b-58824168c06b</partId>

## Avis et évaluations
<chapterId>a21a3f95-b164-41bf-9df2-55a3985957c0</chapterId>

<isCourseReview>true</isCourseReview>

## Examen final
<chapterId>b8340173-e19c-40c4-a20c-4799f7f4df0d</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion
<chapterId>e0065214-8c1f-4dee-a7d6-caba03fbcd21</chapterId>

<isCourseConclusion>true</isCourseConclusion>
