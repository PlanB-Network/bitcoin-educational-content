---
name: Le parcours de Bitcoin
goal: Découvrez les principes fondamentaux de Bitcoin, notamment sa valeur monétaire, les mineurs, les transactions et les portefeuilles.
objectives:
  - Acquérir une compréhension générale de la technologie Bitcoin
  - Comprendre comment acheter et sécuriser des bitcoins
  - Avoir une compréhension générale de la technologie Blockchain
  - Se familiariser avec le concept de Lightning Network
  - Réaliser l'impact géopolitique et social de Bitcoin
---

# Votre première aventure avec Bitcoin

Dans ce cours, nous expliquerons les bases de Bitcoin en 25 chapitres, afin que vous puissiez comprendre cette technologie d'une manière simple et efficace. Le cours explore les bases de l'industrie dans son ensemble, y compris des sujets tels que le minage, les portefeuilles, les plateformes d'achat/vente, et plus encore. Du matériel pédagogique supplémentaire sera disponible tout au long du parcours, et nous vous invitons également à consulter les "21 affiches" dans la section des ressources une fois que vous aurez terminé ce cours.

Aucune connaissance préalable n’est requise pour débuter ce cours. BTC 101 a été conçu pour être accessible à tous, quel que soit votre niveau d’expérience.

+++

# Introduction

<partId>3cd2ac82-026c-53e1-874a-baf5842adc6d</partId>

## Aperçu du cours

<chapterId>27e3fb60-4b50-556b-9e70-c4f5475c121d</chapterId>

:::video id=758d7d3b-84e6-4f52-bf43-967a2ce7e7ec:::

Bienvenue dans le cours BTC101 !

Le Bitcoin est une révolution technologique et monétaire, capable de nous faire remettre en question notre rapport à l'argent et à la société. En effet, le bitcoin (appelé BTC) est une monnaie **neutre** et **décentralisée**, c'est-à-dire qu'elle n'est contrôlée par aucune entité ou institution. C'est une innovation qui va au-delà d'une simple "monnaie d'internet" : c'est à la fois un protocole informatique (le Bitcoin) et une unité monétaire (le bitcoin).

Le protocole utilise des technologies sous-jacentes telles que la cryptographie, la communication en réseau et la fameuse "[blockchain](https://planb.academy/resources/glossary/blockchain)", tandis que l'unité bitcoin sert de monnaie nécessaire au bon fonctionnement de ce protocole. Dans la vie de tous les jours, les Salvadoriens et les bitcoiners du monde entier utilisent la monnaie bitcoin pour acheter et vendre des biens et des services, comptant sur cette technologie pour améliorer leur vie.

**Un programme d'études complet mais accessible :**

Dans ce cours, nous aborderons certains aspects monétaires de Bitcoin, notamment la manière d'acheter et de vendre des bitcoins, de les stocker en toute sécurité dans des portefeuilles numériques et de les utiliser pour des transactions. Nous examinerons également le rôle des mineurs, qui sont essentiels pour créer de nouveaux bitcoins et sécuriser le réseau Bitcoin. Enfin, nous explorerons l'avenir de Bitcoin et la manière dont la technologie Lightning Network peut améliorer les transactions en bitcoins.

![Illustration : un bitcoin au centre des domaines qu’il touche : minage, cryptographie, informatique, monnaie et or, et banque.](assets/fr/001.webp)

Il est essentiel de comprendre que le Bitcoin est un nouveau système monétaire qui modifie complètement notre rapport à l'argent. Apprendre à l'utiliser est donc une compétence nécessaire pour quiconque souhaite contrôler ses propres fonds.

Avant de présenter la définition de la monnaie et sa fonction dans la société (chapitre 2), il convient de commencer par la genèse de Bitcoin. Lancé en 2009, le Bitcoin est une technologie relativement nouvelle qui ne ressemble à rien d'autre. Il est donc normal de ne pas tout comprendre d'un seul coup. En fait, tout comme lorsqu'on apprend à utiliser internet ou à conduire une voiture, il n'est pas nécessaire de connaître tous les détails techniques tout de suite : on peut commencer par apprendre comment recevoir, payer et sécuriser ses fonds, et ensuite procéder par petites étapes pour l'étudier plus en profondeur.

Après tout, nous n'en sommes qu'au début de son adoption, puisque nous avons dépassé la phase de décollage : vous avez juste le temps d'acquérir autant de connaissances que vous le souhaitez sur cette importante innovation.

![Graphique : l’adoption de Bitcoin en courbe en S, des cypherpunks et premiers adoptants au décollage, puis l’hyperbitcoinisation et un standard Bitcoin.](assets/fr/002.webp)

L'important ici est de comprendre cette nouvelle technologie de manière générale. Nous espérons donc que vous apprécierez ce cours et que vous continuerez à progresser dans ce nouveau paradigme monétaire mondial.

Prêt à plonger dans l'univers fascinant de Bitcoin et à en comprendre tous les rouages ? Allons-y !  


## La préhistoire de Bitcoin

<chapterId>9a94b627-5b69-5d81-9125-f1fa9b0aa6ad</chapterId>

Avant que le terme "Bitcoin" ne devienne synonyme de monnaie numérique et de transformation financière, une série d'idées, d'innovations et de mouvements sociaux ont jeté les bases de sa création. Parmi ceux-ci, le mouvement [cypherpunk](https://planb.academy/resources/glossary/cypherpunks) se distingue comme un élément clé de la préhistoire de Bitcoin.

:::video id=04ad728c-9a1c-4630-93f8-bc5ea9e0fb9a:::

### Cypherpunks : visionnaires du monde numérique

![Photo de la couverture de Wired de mai/juin 1993, « Rebels with a Cause (Your Privacy) » : trois cypherpunks masqués, l’un tenant un drapeau.](assets/fr/003.webp "Wired Magazine. (1993, May/June). Rebels with a Cause (Your Privacy). Wired, 1(4).")

Au cœur de l'évolution technologique des années 1980 et 1990, un groupe de personnes a commencé à s'interroger sur le rôle de la vie privée et de la liberté à l'ère numérique. Ces personnes, qui seront plus tard connues sous le nom de "cypherpunks", croyaient fermement que la [cryptographie](https://planb.academy/resources/glossary/cryptography) pouvait servir d'outil pour protéger les droits individuels contre l'ingérence des gouvernements et des grandes entreprises.

Des figures emblématiques telles que Julian Assange, Wei Dai, Tim May et David Chaum ont joué un rôle essentiel dans l'élaboration de la philosophie et de la vision du mouvement. Ces penseurs ont partagé leurs idées sur une liste de diffusion influente, où des participants du monde entier se sont engagés dans des débats sur les meilleurs moyens de tirer parti de la technologie pour une plus grande liberté individuelle.

### Les trois documents fondamentaux des Cypherpunks

![Les trois textes fondateurs cypherpunks, de Timothy May (1988), Eric Hughes (1993) et John Perry Barlow (1996).](assets/fr/004.webp "May, T. C. (1988). The Crypto Anarchist Manifesto. Barlow, J. P. (1996). A Declaration of the Independence of Cyberspace. Hughes, E. (1993). A Cypherpunk’s Manifesto.")

Le mouvement cypherpunk, profondément enraciné dans l'activisme numérique et la cryptographie, s'est appuyé sur plusieurs textes fondateurs pour articuler ses principes et sa vision de l'avenir. Parmi ces écrits, trois se distinguent particulièrement :

- Le "Manifeste Cypherpunk" :

rédigé par Eric Hughes en 1993, le "Cypherpunk Manifesto" affirme que la vie privée est un droit fondamental. L'auteur affirme que la capacité de communiquer librement et confidentiellement est essentielle pour une société libre. Le manifeste stipule ce qui suit : "Nous ne pouvons pas attendre des gouvernements, des entreprises ou d'autres grandes organisations sans visage qu'ils nous accordent le droit à la vie privée [...]. Nous devons défendre notre propre vie privée si nous voulons en avoir une".

- Le "Manifeste crypto-anarchiste" :

rédigé par Timothy C. May en 1988, ce document explique comment l'utilisation de la cryptographie pourrait conduire à une ère d'anarchie cryptographique où les gouvernements seraient incapables d'interférer dans les affaires privées des citoyens. May envisage un avenir où les gens échangeraient anonymement des informations et de l'argent sans l'intervention d'un tiers.

- La "Déclaration d'indépendance du cyberespace" :

bien qu'il ne soit pas exclusivement cypherpunk, ce texte reflète les sentiments de nombreux participants au mouvement. Rédigé en 1996 par John Perry Barlow, il constitue une réponse à la réglementation croissante d'internet par les gouvernements. La déclaration affirme que le cyberespace est un domaine distinct de la sphère physique et qu'il ne devrait pas être soumis aux mêmes lois. Comme elle l'indique, "nous n'avons pas de gouvernement élu, et nous ne sommes pas près d'en avoir un".

### Les prédécesseurs de Bitcoin

Avant l'émergence du bitcoin, il y a eu plusieurs tentatives de création d'une monnaie numérique. Par exemple, David Chaum a introduit le concept de "monnaie électronique anonyme" avec son projet "[DigiCash](https://planb.academy/resources/glossary/ecash-david-chaum)" dans les années 1980. Malheureusement, en raison de diverses contraintes, DigiCash n'a jamais connu d'essor.

Un autre précurseur important est la "[B-money](https://planb.academy/resources/glossary/bmoney)" de Wei Dai. Bien qu'il n'ait jamais été mis en œuvre, il présentait l'idée d'une monnaie numérique anonyme où la détection des fraudes était effectuée par une communauté d'évaluateurs plutôt que par une autorité centrale.

L'image ci-dessous illustre clairement l'évolution du mouvement à travers ses nombreuses innovations technologiques.

![Infographie : chronologie des innovations cypherpunks, de la cryptographie à clé publique en 1976 au lancement de Bitcoin en 2009.](assets/fr/005.webp "cliffr2. Bitcoin and the Rise of Cypherpunks (infographic).")

C'est dans cet environnement fertile que le mystérieux [Satoshi Nakamoto](https://planb.academy/resources/glossary/nakamoto-satoshi) a publié le [livre blanc](https://planb.academy/resources/glossary/white-paper) de Bitcoin en 2008. Dans ce document, il combine plusieurs idées issues du mouvement cypherpunk, telles que la [preuve de travail](https://planb.academy/resources/glossary/proof-of-work) et les [horodatages](https://planb.academy/resources/glossary/timestamp) cryptographiques, pour créer une monnaie numérique [décentralisée](https://planb.academy/resources/glossary/distributed) et résistante à la censure.

Mais le Bitcoin est plus que cela : il représente l'accomplissement des idéaux du cypherpunk. Au-delà de sa technologie, il symbolise une révolution contre les systèmes financiers traditionnels et offre une alternative basée sur la transparence, la décentralisation et la souveraineté individuelle.

### Conclusion

La préhistoire de Bitcoin est profondément ancrée dans le mouvement cypherpunk et la quête collective d'une plus grande liberté à l'ère numérique. En combinant les principes de cryptographie, de décentralisation et d'intégrité, le Bitcoin est devenu bien plus qu'une monnaie. Il est en fait le produit d'une révolution philosophique et technologique qui continue à remodeler notre monde.

Le Bitcoin est donc un protocole qui s'étend sur de longues périodes et qui nous incite à nous interroger sur notre rapport à l'énergie, au temps et à l'argent.

Mais le Bitcoin est-il une "vraie" monnaie ? Pour le savoir, il faut d'abord comprendre le concept de monnaie et ses différentes formes, que nous explorerons dans le chapitre suivant.

Si vous souhaitez explorer l'histoire de Bitcoin plus en détail, nous vous recommandons vivement notre cours HIS 201, où vous découvrirez les origines et la lente émergence de Bitcoin, ainsi que les débuts de son histoire et de sa communauté. Ce cours est entièrement documenté et sourcé, avec bien sûr de nombreuses anecdotes :

https://planb.academy/courses/a51c7ceb-e079-4ac3-bf69-6700b985a082

# L'argent

<partId>e913df1a-4cbd-5380-ba67-ca2a0414f671</partId>

## L'argent à travers l'histoire

<chapterId>c838e64d-d59f-5703-8c74-ea5e8c4fdd31</chapterId>

:::video id=1686dcd2-69ae-43b4-b5db-5d21472fc0b8:::

L'évolution de la monnaie est un aspect fascinant de l'histoire de l'humanité qui reflète l'ingéniosité des civilisations à travers les âges pour répondre à des besoins économiques en constante évolution.

![Illustration : l’évolution de la monnaie, des carottes aux pierres, à l’or, aux billets et enfin au bitcoin.](assets/fr/006.webp)

### Des coquillages aux comptes bancaires

À l'origine, la monnaie était un bien tangible, tel que du grain, du bétail ou une autre marchandise. Toutefois, ces biens présentaient l'inconvénient majeur d'être périssables, ce qui rendait difficile leur utilisation comme moyen d'épargne à long terme. Par exemple, une mauvaise récolte ou une maladie animale pouvait détruire la richesse d'un individu du jour au lendemain.

Ainsi, à mesure que les civilisations progressaient et que le commerce s'étendait à de nouvelles régions, le besoin d'un moyen d'échange universel s'est fait sentir. Les individus ont d'abord expérimenté des objets tels que les coquillages et les pierres précieuses, mais ils n'étaient pas aussi durables ou rares qu'ils le pensaient. Finalement, l'or est devenu la norme, en raison de sa rareté, de sa durabilité et de sa divisibilité. Il était, et reste encore aujourd'hui, un symbole de richesse et de pouvoir.

![Illustration : des lapins soulèvent ensemble une pièce d’or géante, la monnaie comme convention née d’un consensus volontaire.](assets/fr/007.webp)

### Quel est le rôle de l'argent ?

L'argent est un outil de communication très sophistiqué :

- Il permet la communication entre le présent et l'avenir, car il transforme notre temps et notre énergie en un actif qui peut être réutilisé dans le futur sans risque de dévaluation.
- Il facilite la communication dans une langue universelle : sans se connaître ni parler la même langue, deux étrangers peuvent échanger, commercer et se mettre d'accord sur la valeur des choses.

Sa fonction dans notre monde est difficile à reproduire artificiellement. En effet, aucun individu ou groupe ne peut créer de la monnaie, car il s'agit d'un phénomène naturel qui doit émerger du marché et d'un [consensus](https://planb.academy/resources/glossary/consensus) volontaire. En ce sens, les prix servent de signaux et d'éléments d'information qui guident la société dans l'allocation des ressources.

Pour ces raisons, l'or en tant que monnaie est le résultat de 4 000 ans de darwinisme monétaire basé sur les fonctions aristotéliciennes suivantes :

- **Réserve de valeur** : la monnaie peut être utilisée pour transférer du pouvoir d'achat dans le futur, elle doit donc être un matériau durable ;
- **Moyen d'échange** : la monnaie peut être utilisée pour échanger des biens et des services au lieu de faire du troc, ce qui permet d'éviter la coïncidence des besoins entre les commerçants ;
- **Unité de compte** : la monnaie nous permet également de comparer la valeur de différents biens afin de mieux comprendre leur utilité relative.

![Dessin : un lapin offre de l’or contre les carottes d’un autre, disant que l’or se garde comme réserve de valeur pour de futurs biens.](assets/fr/008.webp)

![Dessin : un lapin espère échanger ses carottes avant qu’elles pourrissent contre de l’or, qui ne s’abîme pas : la monnaie réserve de valeur.](assets/fr/009.webp)

![Dessin : un lapin vend des carottes à 1 pièce d’or l’une, l’étiquette de prix montrant l’or comme unité de compte.](assets/fr/010.webp)

### Les caractéristiques de la monnaie

L'or répond idéalement aux critères d'une monnaie efficace : sa rareté naturelle lui confère de la valeur, tandis que ses propriétés chimiques lui permettent de ne pas s'éroder avec le temps. Ces caractéristiques ont fait de l'or une excellente **réserve de valeur**, mais pas une monnaie courante, car cette forme de monnaie n'est pas facilement divisible ou transportable sur de longues distances. Dans un monde globalisé et numérique, l'or peine à suivre le rythme et a besoin d'une entité centrale pour le rendre divisible et facilement échangeable (c'est-à-dire par le biais de pièces frappées).

À l'inverse, les monnaies fiduciaires étatiques ([fiat](https://planb.academy/resources/glossary/fiat)) sont facilement utilisables, mais sont constamment dévaluées par les entités qui les contrôlent (rois, banques centrales, empereurs, dictateurs).

Pour mieux expliquer ce concept, nous allons explorer les caractéristiques d'une monnaie efficace :

![Tableau : l’or n’est qu’une réserve de valeur, le fiat un moyen d’échange et une unité de compte, le bitcoin réserve de valeur et moyen d’échange.](assets/fr/011.webp)

- **[Fongibilité](https://planb.academy/resources/glossary/fungibility)** : c'est-à-dire qu'il est interchangeable avec une autre unité de même nature sans perte de valeur ;
- **Divisibilité** : car il peut être divisé en unités plus petites pour faciliter les transactions de volumes variables ;
- **Liquidité** : ce qui signifie qu'il est facilement convertible en biens ou en services.

Pour répondre à ces critères, la monnaie a évolué historiquement en prenant différentes mesures :

- Pierre brute -> Pièce de monnaie
- Billet de banque -> Carte bancaire
- [Blockchain](https://planb.academy/resources/glossary/blockchain) -> [Lightning Network](https://planb.academy/resources/glossary/lightning-network)

Les monnaies évoluent encore aujourd'hui, adaptant leurs formes pour répondre à différents cas d'utilisation. Comme nous l'avons dit, si l'or est une excellente réserve de valeur, il n'est plus adapté à l'économie mondialisée actuelle. De même, les monnaies fiduciaires telles que le dollar et l'euro sont très liquides et facilement transportables parce qu'elles sont désormais essentiellement numériques, mais leur valeur est constamment diminuée par l'[inflation](https://planb.academy/resources/glossary/inflation) monétaire.

D’autre part, le bitcoin ouvre de nouvelles perspectives. Ses propriétés, notamment une offre strictement limitée, en font une excellente réserve de valeur. Aussi, en tant que monnaie d'internet neutre, il constitue un **moyen d’échange** viable, capable de transcender les frontières. Toutefois, malgré une adoption continue (comme l’illustre [la carte de BTCmap](https://btcmap.org/map)) il n’est pas encore largement accepté dans le commerce aujourd’hui.

## Monnaies fiduciaires

<chapterId>25151d46-7db1-5b48-8bba-cbde1944555a</chapterId>

> "Ceux qui ne se souviennent pas du passé sont condamnés à le répéter", a écrit George Santayana.
> Une vérité qui résonne avec force lorsqu'il s'agit du système monétaire actuel.

### Fiduciaire = Confiance

Aujourd'hui, les grandes monnaies telles que l'euro et le dollar sont considérées comme fiduciaires. Cela signifie qu'elles n'ont pas de valeur intrinsèque et qu'elles dépendent entièrement de la confiance que nous accordons aux institutions qui les gouvernent.

Une monnaie fiduciaire est une forme de monnaie décrétée comme telle par une institution, c'est-à-dire un État, comme la Chine avec le yuan, ou une union politico-économique, comme l'Union européenne avec l'euro. L'entité chargée de son émission est la banque centrale (on peut citer par exemple la Banque populaire de Chine, la Réserve fédérale des États-Unis ou la Banque centrale de la République de Guinée). Ce sont précisément ces entités qui sont chargées de formuler la politique monétaire et donc de déterminer la quantité de monnaie à mettre en circulation ou à imprimer.

![Graphique : depuis 1900, la création monétaire s’envole tandis que le pouvoir d’achat de la monnaie fiat chute de 100 % à environ 1 %.](assets/fr/012.webp)

### La dévaluation monétaire : une stratégie vieille comme l'Empire romain

Depuis l'Antiquité, l'or sert de référence monétaire, mais sa rigidité a souvent conduit les dirigeants, qu'il s'agisse des empereurs romains ou des gouvernements modernes, à adopter des monnaies alternatives, souvent fiduciaires.

Le mécanisme est simple et s'inspire de pratiques qui existent depuis les origines de la civilisation. Les dirigeants, désireux d'exercer un contrôle sur les richesses, commencent par centraliser l'or, souvent en exploitant leur pouvoir et en promettant protection et sécurité. Cette précieuse réserve entre leurs mains, ils introduisent une nouvelle monnaie, de valeur équivalente à l'or, mais frappée à leur effigie. Cette monnaie commence alors à circuler et les gens s'adaptent rapidement à la commodité de son utilisation simple.

Cependant, ces dirigeants commencent alors à dévaluer progressivement la nouvelle monnaie, réduisant de facto sa valeur de quelques pour cent chaque année par rapport au prix initial de l'or. Cette dévaluation silencieuse est souvent justifiée par l'intérêt du peuple. En réalité, ceux qui épargnent dans cette monnaie fiduciaire voient la valeur de leur épargne s'éroder, tandis que l'État finance ses projets par l'inflation. De plus, cette dévaluation facilite le remboursement des dettes.

![Illustration : un renard masqué, l’État, imprime des billets devant une banque en gardant pour lui la réserve d’or.](assets/fr/013.webp)

À un moment critique, le dirigeant annonce que la monnaie n'est plus garantie par l'or. Le public, désormais habitué à la monnaie fiduciaire et souvent mal informé sur les questions financières, accepte cette réalité, ce qui permet à l'État de manipuler librement la masse monétaire et d'imprimer d'énormes sommes d'argent presque sans frais.

L'impression monétaire conduit alors à l'inflation et à l'appauvrissement progressif de la population. Par ailleurs, le système financier est régulé et restreint pour éviter son effondrement, car toute perturbation pourrait provoquer une crise économique majeure. Contrairement aux masses, les institutions financières et les individus fortunés profitent largement de ce système, qui crée un fossé d'inégalité et favorise l'autoritarisme. Dans ce contexte, ils ne sont pas incités à opérer des changements radicaux, ce qui permet au système de poursuivre sa course jusqu'à une éventuelle implosion.

Lorsqu'elle est bien exécutée, cette stratégie peut durer des décennies. Cependant, il est important de noter qu'une dévaluation très rapide ou une perte de confiance peut conduire à l'hyperinflation (voir chapitre suivant). L'histoire montre que le dollar a perdu 96 % de sa valeur en 100 ans, l'euro 30 % en 20 ans et la livre sterling 99 % depuis sa création.

À terme, la monnaie peut ne plus avoir de lien avec l'or, comme les pièces romaines à la fin de l'Empire, voire être réduite à une simple valeur numérique, déconnectée de la réalité tangible.

Nous assistons aujourd'hui à un tournant historique. Le dollar, qui a longtemps dominé, semble être en déclin, tandis que l'or a perdu son rôle central. Nous sommes au seuil d'un nouveau cycle monétaire, qui nous rappelle que les leçons de l'histoire sont souvent oubliées.

![Graphique : les monnaies de réserve se succèdent, Portugal, Espagne, Pays-Bas, France, Grande-Bretagne, États-Unis, puis Bitcoin.](assets/fr/014.webp)

### Le bitcoin est-il une solution ?

En raison de ces prémisses, la révolution du bitcoin prend de l'ampleur. Contrairement aux monnaies précédentes, il ne nécessite **aucun tiers de confiance** et vise à séparer l'État de la monnaie.


En fait, le bitcoin se présente comme une réponse à ces défis systémiques en proposant une solution décentralisée et un nouveau système monétaire parallèle. Historiquement, si l'or a été privilégié comme monnaie en raison de sa résistance à la contrefaçon, le bitcoin est lui aussi infalsifiable. De plus, il est limité à [21 millions](https://planb.academy/resources/glossary/limite-demission) d'unités, grâce à sa nature décentralisée et cryptographique. Le bitcoin est une monnaie qui mise sur la transparence et la neutralité, offrant une alternative intéressante au système monétaire centralisé actuel.

![Illustration : des renards trônent sur une banque avec un sac d’argent, portée par des lapins qui supportent tout le système fiat sur leur dos.](assets/fr/015.webp)

Une autre raison pour laquelle le bitcoin a attiré l'attention est l'émergence des monnaies numériques des banques centrales, ou CBDC, qui semble inévitable. Cette nouvelle forme de monnaie développerait une économie plus centralisée et pourrait à la fois entraver la liberté financière des individus et faciliter les abus autoritaires.

Nous pouvons conclure ce chapitre par une citation du prix Nobel F.A Hayek en 1984 :

> "Je ne crois pas que nous aurons jamais à nouveau une bonne monnaie avant d'avoir retiré la chose des mains du gouvernement, et puisque nous ne pouvons pas les retirer violemment des mains du
> gouvernement, tout ce que nous pouvons faire, c'est d'introduire de manière sournoise et détournée quelque chose qu'ils ne peuvent pas arrêter."

Pour en savoir plus sur les erreurs économiques et la liberté, nous vous invitons à découvrir notre cours ECO 102, qui retrace la vie et les idées de Frédéric Bastiat, un penseur français du 19ème siècle qui aurait certainement apprécié l'émergence de Bitcoin :

https://planb.academy/courses/d07b092b-fa9a-4dd7-bf94-0453e479c7df

## Hyperinflation

<chapterId>b04c024c-54f3-50cb-997f-58721cfc74be</chapterId>

L'hyperinflation est un phénomène monétaire spécifique aux monnaies fiduciaires : elle se caractérise par une perte totale de confiance dans une monnaie et une augmentation drastique de l'inflation due à l'impression monétaire par les autorités. En conséquence, l'épargne accumulée par les individus peut se dissiper en un laps de temps relativement court, poussant le pays au bord de l'effondrement économique, social et politique.

### Une inflation galopante !

Pour comprendre l'impact de l'inflation sur l'épargne, il faut prendre en compte différents taux d'inflation.

- Avec une inflation de 2 %, vous perdez 2 % de votre pouvoir d'achat par an, soit 10 % sur 5 ans.
- Avec 7 %, vous en perdez la moitié en 10 ans.
- Avec 20 %, vous en perdez presque la moitié en trois ans.

Lorsque l'hyperinflation se produit, il ne s'agit plus de 20 % par an, mais de 20 % par mois, voire, à son apogée, par JOUR. Faire l'expérience d'une inflation de 100 % par jour pendant trois jours est un scénario réaliste qui s'est produit et continue de se produire dans notre monde.

:::video id=c3ee6a12-c3bd-4d0f-8078-e8241c053931:::

Il est essentiel de comprendre que l'hyperinflation n'est pas le fruit du hasard, du capitalisme ou d'attaques politiques de la part d'opposants. L'hyperinflation est la conséquence directe des mauvaises décisions monétaires prises par les banquiers centraux et les politiciens. Ses séquelles affectent chaque citoyen et même les générations futures. Nous vous invitons à consacrer cinq minutes à la lecture du tableau suivant pour vous rendre compte de l'impact réel de ce phénomène (le cours ECO204 approfondit ce sujet). Comme vous pouvez le constater, aucun pays ni aucune monnaie n'est potentiellement à l'abri.

![Le tableau des hyperinflations de Hanke-Krus : les pires épisodes de l’histoire, en tête la Hongrie en 1946, où les prix doublaient toutes les 15 heures.](assets/fr/016.webp)

### Quelles sont les phases de l'hyperinflation ?

![Schéma : les quatre phases de l’hyperinflation, perte de confiance, effondrement de la monnaie, inflation accrue, puis reconstruction.](assets/fr/017.webp)

Pour qu'il y ait hyperinflation, certains événements doivent se produire.

Phase 1 - Perte de confiance

- La centralisation du pouvoir monétaire facilite la création de monnaie et ses abus. Dans ce contexte, certains facteurs externes peuvent déclencher l'hyperinflation, généralement des guerres, des mesures sociales ou l'augmentation du prix de ressources clés comme le blé ou l'essence. Ainsi, une perte de confiance dans une monnaie peut survenir et les individus commencent à remettre en question l'origine de la monnaie et les avantages de la politique monétaire mandatée.

Phase 2 - Effondrement de la monnaie et augmentation des prix

- Lorsque les gouvernements perdent le contrôle de la confiance, les individus commencent à échanger leur monnaie contre une monnaie plus stable, comme cela s'est produit au Venezuela avec le dollar américain. Cette situation entraîne une hausse des prix, créant un cercle vicieux où les biens et les services deviennent de plus en plus chers. Pour répondre à ces besoins et corriger la politique monétaire, l'État imprime davantage d'argent, ce qui entraîne une inflation exponentielle.

Phase 3 - Le cercle vicieux de la planche à billets

- Il faut donc de plus en plus de billets pour acheter des biens, ce qui entraîne une pénurie de papier-monnaie. Les gouvernements réagissent en imprimant davantage de billets, ce qui alimente encore plus l'inflation.

![Schéma : le cercle vicieux de la planche à billets, les prix montent, il faut plus de billets, l’État en imprime plus, les prix remontent.](assets/fr/018.webp)

Phase 4 - L'émergence d'une nouvelle monnaie

- Une nouvelle monnaie est alors introduite pour remplacer l'ancienne, afin de briser le cycle de l'inflation en mettant en place des contrôles plus stricts qui n'existaient pas avec l'ancienne monnaie légale.

La résolution d'une crise d'hyperinflation nécessite souvent des changements radicaux, tels que des révolutions, des changements de gouvernement, des changements de banquiers centraux, entre autres. La perte de confiance, l'effondrement de la monnaie et la reconstruction sont des phases essentielles pour relancer une économie basée sur une monnaie fiduciaire.

### Trois exemples notables

- Allemagne, 1922-1923

L'un des exemples les plus frappants d'hyperinflation s'est produit dans la République allemande de Weimar après la Première Guerre mondiale.

L'Allemagne avait emprunté d'énormes sommes d'argent pour financer la guerre. Cependant, non seulement l'Allemagne l'a perdue, mais elle a dû payer des milliards de dollars en réparations. Le mois où le taux d'inflation a été le plus élevé a été octobre 1923, avec un pic de 29 500 %, ce qui correspond à un taux d'inflation de 20,9 % par jour. Les prix doublaient tous les 3,7 jours !

La monnaie allemande est devenue tellement inutile que certains citoyens préfèrent brûler leur papier-monnaie plutôt que du bois, parce que c'était moins cher. On raconte même que dans les restaurants, les serveurs devaient annoncer les prix du menu toutes les 30 minutes pour tenir compte de l'inflation.

Finalement, les autorités créent une nouvelle monnaie, le Rentenmark, adossée à une hypothèque sur les terres agricoles et industrielles allemandes.

![Dessin : des lapins brûlent des liasses de billets comme combustible, comme les Allemands en 1923 quand le papier-monnaie coûtait moins que le bois.](assets/fr/019.webp)

- Hongrie, 1945-1946

Le pays qui a connu la pire période d'hyperinflation à ce jour est de loin la Hongrie après la Seconde Guerre mondiale.

La Hongrie s'est retrouvée du côté des perdants du conflit, la majeure partie de sa capacité de production industrielle ayant été détruite. Le mois où l'inflation a été la plus forte a été juillet 1946, avec une hausse des prix stupéfiante de 41 900 000 000 000 000 000 %, soit 207 % par jour. Les prix doublaient toutes les 15 heures !

Le dernier billet mis en circulation fut un billet de 100 quintillions de pengő (100 000 000 000 000 000 000) en 1946.

![Illustration : un lapin sur un tas de sacs d’argent derrière un billet géant à une douzaine de zéros, les billets absurdes de l’hyperinflation.](assets/fr/020.webp)

- Zimbabwe, 2007-2008

Jusqu'en 2000, le Zimbabwe était autosuffisant pour la quasi-totalité de ses besoins, à l'exception du pétrole.

En 1997, le dollar zimbabwéen s'est effondré de plus de 72 % après que le gouvernement a accepté d'indemniser les anciens combattants pour un montant équivalent à 450 millions de dollars américains. Comme le gouvernement ne disposait pas d'une telle somme, il a eu recours à l'imprimerie. En 2005, l'inflation a atteint 586 %, mais le pic a été atteint à la mi-novembre 2008 avec un taux estimé à 79 600 000 000 % par mois.

En juin 2007, le gouvernement avait déjà réagi en imposant un contrôle des prix, mais cette mesure n'a eu aucune influence sur l'économie. Les magasins ont été littéralement "pillés" et les commerçants n'avaient plus les moyens de se réapprovisionner.

En avril 2009, le ministre des Finances a annoncé la suspension du dollar zimbabwéen et a autorisé l'utilisation de différentes devises étrangères pour les échanges commerciaux. Tous les comptes bancaires, les pensions et les institutions financières ont vu leur solde s'évaporer du jour au lendemain.


En conclusion, l'hyperinflation a pour effet de dégrader rapidement la valeur de la monnaie, entraînant l'érosion de l'épargne et la perte de confiance dans le système monétaire. Comme l'a suggéré Voltaire, une monnaie fiduciaire finit toujours par perdre sa valeur intrinsèque et par converger vers zéro.

Une monnaie qui repose sur un tiers de confiance comme une institution financière est, en pratique et à long terme, une monnaie défectueuse, car elle n'est pas en mesure de garantir le pouvoir d'achat ou de préserver l'épargne.

Pour approfondir le sujet des hyperinflations, nous vous recommandons le cours ECO 204 de David St-Onge, où vous apprendrez ce que sont les cycles hyperinflationnistes et leurs impacts réels sur nos vies. Vous découvrirez également les similitudes entre ces cycles et, surtout, comment vous en protéger.

https://planb.academy/courses/caa75343-ac90-4249-bcca-0e2e57c3a0f1

## 21 millions de bitcoins

<chapterId>f4a06d76-1963-56fd-93ff-dfa41489bcde</chapterId>

### La politique monétaire du bitcoin

Le bitcoin est une monnaie numérique décentralisée dont la quantité maximale prédéfinie est de **21 millions d'unités**. Cette caractéristique intrinsèque de rareté est déterminée par son code informatique et renforcée par le consensus de tous les utilisateurs participant au protocole.

![Graphique : l’offre de bitcoins s’aplatit vers 21 millions, la récompense de bloc étant divisée par deux tous les 210 000 blocs, de 50 à 0,39 BTC.](assets/fr/021.webp)

Son émission monétaire peut être illustrée par une courbe qui représente la quantité de bitcoins créés au fil du temps. Par exemple, en 2022, environ 19,2 millions de bitcoins étaient en circulation. Les prévisions indiquent qu'en 2025, il y aura environ 19,8 millions de bitcoins, représentant environ 94 % de l'offre totale, et qu'en 2037, ce chiffre atteindra 20,8 millions.

### Comment les nouveaux bitcoins sont-ils créés ?

La création de nouveaux bitcoins est le résultat du processus de [minage](https://planb.academy/resources/glossary/mining). En bref, les mineurs utilisent de puissants ordinateurs pour résoudre des problèmes mathématiques complexes, qui valident et sécurisent les transactions. Une fois le problème résolu, le mineur ajoute un nouveau [bloc](https://planb.academy/resources/glossary/block) de transactions à la blockchain, un grand livre décentralisé et distribué qui enregistre toutes les transactions effectuées sur le réseau. La blockchain garantit la transparence et la sécurité, car chaque bloc est lié au précédent, de sorte qu'il est pratiquement impossible de modifier des données antérieures sans le consensus du réseau.

![Formule : l’offre totale additionne 33 périodes de halving de 210 000 blocs, chacune à récompense de 50 BTC divisée par deux à chaque fois, environ 21 millions.](assets/fr/022.webp)

Une fois cette tâche accomplie avec succès, les mineurs sont récompensés par l'émission de nouveaux bitcoins toutes les dix minutes. Cette récompense est programmée pour être divisée par deux tous les 210 000 blocs, soit environ tous les quatre ans (un événement connu sous le nom de "[halving](https://planb.academy/resources/glossary/halving)"), ce qui donne à la courbe d'émission monétaire une forme d'escalier. En raison de ce mécanisme, on peut prédire mathématiquement que la création de nouveaux bitcoins cessera vers l'an 2140, lorsque le nombre total atteindra sa limite de 21 millions.


| Halving Number | La hauteur du bloc | la récompense en BTC après l'Halving  | l'estimation des BTC en circulation l'Halving |
| -------------- | ------------ | ------------------------- | ------------------------------------------ |
| 1              | 210,000      | 25 BTC                    | 10,500,000 BTC                             |
| 2              | 420,000      | 12.5 BTC                  | 15,750,000 BTC                             |
| 3              | 630,000      | 6.25 BTC                  | 18,375,000 BTC                             |
| 4              | 840,000      | 3.125 BTC                 | 19,687,500 BTC                             |
| 5              | 1,050,000    | 1.5625 BTC                | 20,343,750 BTC                             |
| 6              | 1,260,000    | 0.78125 BTC               | 20,671,875 BTC                             |
| 7              | 1,470,000    | 0.390625 BTC              | 20,835,937.5 BTC                           |
| 8              | 1,680,000    | 0.1953125 BTC             | 20,917,968.75 BTC                          |
| 9              | 1,890,000    | 0.09765625 BTC            | 20,958,984.375 BTC                         |
| 10             | 2,100,000    | 0.048828125 BTC           | 20,979,492.188 BTC                         |
| 11             | 2,310,000    | 0.0244140625 BTC          | 20,989,746.094 BTC                         |
| 12             | 2,520,000    | 0.01220703125 BTC         | 20,994,873.047 BTC                         |
| 13             | 2,730,000    | 0.006103515625 BTC        | 20,997,436.523 BTC                         |
| 14             | 2,940,000    | 0.0030517578125 BTC       | 20,998,718.262 BTC                         |
| 15             | 3,150,000    | 0.00152587890625 BTC      | 20,999,359.131 BTC                         |
| 16             | 3,360,000    | 0.000762939453125 BTC     | 20,999,679.566 BTC                         |
| 17             | 3,570,000    | 0.0003814697265625 BTC    | 20,999,839.783 BTC                         |
| 18             | 3,780,000    | 0.00019073486328125 BTC   | 20,999,919.892 BTC                         |
| 19             | 3,990,000    | 0.000095367431640625 BTC  | 20,999,959.946 BTC                         |
| 20             | 4,200,000    | 0.0000476837158203125 BTC | 20,999,979.973 BTC                         |

Nous reviendrons plus en détail sur le concept d'exploitation minière dans le [chapitre sur les mineurs](https://planb.academy/courses/2b7dc507-81e3-4b70-88e6-41ed44239966/dbb8264a-7434-57e4-9d1b-fbd1bae37fdf).

### Garantir la rareté numérique

La limite de 21 millions est la base de la rareté du bitcoin et est garantie par deux mécanismes clés : l'[ajustement de la difficulté](https://planb.academy/resources/glossary/difficulty-adjustment) de minage et la théorie des jeux.

- L'ajustement de la difficulté de minage est un processus qui a lieu tous les 2016 blocs, soit environ deux semaines, afin de garantir qu'un nouveau bloc est ajouté à la blockchain toutes les dix minutes en moyenne. Cette fréquence de création de blocs et la quantité totale de bitcoins sont deux aspects fixes du protocole Bitcoin et ne peuvent être modifiés sans un consensus général, contrairement aux décisions arbitraires prises dans les systèmes monétaires traditionnels.

La difficulté de trouver un [hash](https://planb.academy/resources/glossary/hash-function) valide suit une sorte de cycle : si le nombre de mineurs augmente, cela signifie que le nombre de blocs qu'ils trouvent est plus élevé, ce qui entraîne une diminution du temps moyen pour trouver un bloc. De ce fait, la difficulté augmente. En conséquence, le nombre de blocs trouvés par les mineurs est réduit, ce qui signifie que le mécanisme revient à la moyenne de 10 minutes par bloc. Voir l'image ci-dessous pour une représentation visuelle.

![Schéma : le cycle d’ajustement de la difficulté : plus de mineurs trouvent les blocs plus vite, la difficulté monte, et les blocs ralentissent à un toutes les 10 minutes.](assets/fr/023.webp)

À l’inverse, si moins de mineurs travaillent et que les blocs prennent plus de temps à être extraits, la difficulté de minage diminue, ce qui accélère à nouveau le temps moyen de création des blocs.

Saviez-vous que les mineurs sont incités à extraire un bloc afin de gagner de nouveaux bitcoins grâce à la [subvention de bloc](https://planb.academy/resources/glossary/block-subsidy), ainsi qu'aux [frais de transaction](https://planb.academy/resources/glossary/transaction-fees) liés aux transactions qu'ils incluent dans ce bloc ?

Ainsi, lorsque le nombre de bitcoins émis s'approchera de la limite des 21 millions, les mineurs seront davantage rémunérés par leurs frais de transaction que par la subvention de bloc.

- La théorie des jeux est un concept mathématique qui repose sur la rationalité humaine. Elle suppose que les individus agissent de manière logique, en cherchant à maximiser leurs propres avantages tout en tenant compte des décisions potentielles des autres. Dans le système Bitcoin, la théorie des jeux permet de s'assurer que la majorité des mineurs et des utilisateurs agissent dans le meilleur intérêt du réseau. En effet, les changements de protocole étant votés par les utilisateurs, toute modification du protocole Bitcoin nécessiterait l'accord de l'ensemble de la communauté des utilisateurs, ce qui est très complexe. Ainsi, si quelqu'un voulait créer un bitcoin de 22 millions d'unités, il devrait convaincre tous les utilisateurs de dévaluer volontairement leurs propres économies, ce qui est peu probable car le Bitcoin est mondial et n'est pas gouverné par un groupe central.

![Illustration : une foule de lapins brandit des pancartes oui et non, le consensus des utilisateurs qui rejetterait tout changement du plafond de 21 millions.](assets/fr/024.webp)

L'idée de dévaluer la monnaie va à l'encontre de la philosophie fondamentale du bitcoin, et il est donc très peu probable qu'une modification de sa quantité globale se produise.

### Une politique monétaire vérifiable : à chaque seconde, depuis le début et pour toujours !

La rareté du bitcoin est un atout majeur, et la quantité maximale de 21 millions de bitcoins en circulation est publique et vérifiable par tous.

En fait, n'importe qui peut le faire par l'intermédiaire d'un [nœud](https://planb.academy/resources/glossary/node) Bitcoin (c'est-à-dire un validateur de transaction) en entrant simplement la commande suivante : `bitcoin-cli gettxoutsetinfo`. Cette transparence renforce la confiance dans le système Bitcoin, qui ne repose pas sur des institutions centrales ou des individus, mais plutôt sur les garanties mathématiques et cryptographiques inhérentes à son protocole (vous apprendrez à le faire facilement dans le PRO101).

```json
{
  "height": 710560,
  "bestblock": "0000000000000000000887384d67103412ea7f18a43953e65c8c4ac36bf42e54",
  "transactions": 473244,
  "txouts": 1018917,
  "bogosize": 2183872374,
  "hash_serialized_2": "eebb9987337700ffaacbbaa11223344",
  "disk_size": 178239584,
  "total_amount": 18745998.12345678
}
```

Le bitcoin garantit une gestion monétaire saine en limitant sa création par conception, ce qui le rend très différent des autres monnaies car il peut protéger l'épargne des utilisateurs. Aligné sur les principes de l'économie autrichienne, sa quantité stable et sa distribution prévisible le protègent des risques d'inflation inhérents aux monnaies traditionnelles (voir le cours ECO201 pour en savoir plus).

En résumé, le bitcoin, de par sa nature décentralisée, sa rareté programmée et sa transparence, offre une alternative unique aux systèmes monétaires traditionnels. Il illustre la manière dont la technologie peut être utilisée pour créer une monnaie qui est non seulement utile et vérifiable, mais qui préserve également la valeur de l'épargne des utilisateurs en limitant strictement son offre.

# Portefeuilles Bitcoin

<partId>28860585-4f61-59d9-b242-f4c57d837cc1</partId>

## Qu'est-ce qu'un portefeuille Bitcoin ?

<chapterId>1c0166ab-cb7a-5bc6-9175-d13482bd91f1</chapterId>

Dans la section 3, nous allons explorer le stockage et la sécurité des bitcoins à travers l'utilisation des [portefeuilles](https://planb.academy/resources/glossary/wallet), afin de comprendre où se trouvent ces fameux bitcoins et comment interagir avec eux !

### Démystifier les portefeuilles Bitcoin

:::video id=cc47d876-45ae-4186-866b-6f79820dba85:::

Les portefeuilles permettent d'interagir avec le réseau Bitcoin de trois manières principales :

- Pour recevoir des bitcoins
- Pour envoyer des bitcoins
- Pour les protéger contre les tentatives de piratage et de vol

Un portefeuille Bitcoin peut prendre plusieurs formes : un logiciel sur votre ordinateur, une application sur votre smartphone, un dispositif physique comme une clé USB, ou même un morceau de papier. Chacun d'entre eux répond à des besoins différents. En effet, certains sont conçus pour des transactions importantes en mettant l'accent sur la sécurité, tandis que d'autres privilégient la confidentialité, ou sont destinés à des paiements quotidiens de petits montants.

Les portefeuilles peuvent donc être classés en grandes familles d'utilisation, toujours centrées autour d'une question clé : êtes-vous le propriétaire des fonds ou laissez-vous le contrôle de votre argent à un tiers ? Nous explorerons ce sujet en détail dans le chapitre suivant, mais la question reste simple : l'argent est-il dans votre poche ou dans celle de votre banquier ?

![Illustration : un lapin tient la clé d’un coffre de bitcoins : qui détient les clés contrôle les fonds.](assets/fr/025.webp)

### Comment fonctionne un portefeuille Bitcoin ?

Qu'il s'agisse de votre "banquier" bitcoin ou de vous-même, la grande majorité des portefeuilles Bitcoin fonctionnent avec une technologie similaire basée sur la cryptographie asymétrique, qui implique un système de paires de clés : une [clé privée](https://planb.academy/resources/glossary/private-key) pour dépenser et une [clé publique](https://planb.academy/resources/glossary/public-key) pour recevoir.

- Clé privée

Lors de l'initialisation d'un portefeuille, une [phrase secrète de récupération](https://planb.academy/resources/glossary/recovery-phrase) (clé privée) est générée et vous est présentée sous la forme de 12 ou 24 mots.

La clé privée est fondamentale car elle constitue la propriété des bitcoins et donc le droit de les utiliser ou de les envoyer. Par conséquent, le détenteur de la clé privée est le véritable propriétaire des bitcoins.

Cette clé doit être gardée secrète et bien protégée, car elle vous permettra d'accéder à vos fonds !

- Clé publique et adresse

La clé publique est générée à partir de la clé privée et y est liée. Le partage de la clé publique présente des risques pour la vie privée (parce que les autres utilisateurs peuvent voir votre solde) mais pas pour la sécurité (parce qu'ils ne peuvent pas dépenser vos fonds sans posséder la clé privée). À son tour, la clé publique est utilisée pour créer des [adresses Bitcoin](https://planb.academy/resources/glossary/receiving-address), et donc pour recevoir de l'argent.

Ces adresses sont créées automatiquement par votre portefeuille et peuvent être partagées en toute sécurité. Pour maximiser votre confidentialité, il est conseillé de ne les utiliser qu'une seule fois.

En résumé, cette technologie nous permet de recevoir des bitcoins sans que le destinataire puisse voler nos fonds ! Une boîte aux lettres pourrait être une métaphore appropriée : les gens peuvent y déposer de l'argent, mais vous êtes le seul à pouvoir l'ouvrir.

![Schéma : la clé privée donne la clé publique, qui donne l’adresse Bitcoin ; cela ne marche jamais à l’envers.](assets/fr/026.webp)

### Les bitcoins sont-ils dans le portefeuille ?

Bien que vos clés soient stockées dans votre portefeuille, les bitcoins eux-mêmes sont en fait "stockés" dans la blockchain Bitcoin, qui est un grand livre distribué public au sein du réseau [pair-à-pair](https://planb.academy/resources/glossary/peertopeer-p2p) Bitcoin (nous y reviendrons dans la section 4). Cela signifie que la perte de l'appareil contenant votre portefeuille n'entraîne pas nécessairement la perte de vos bitcoins. Ce qui vous permet de recréer votre portefeuille et de dépenser vos bitcoins est en fait la clé privée, alors n'oubliez pas de la sécuriser correctement !

![Illustration : le portefeuille ne contient que la clé, tandis que les bitcoins restent verrouillés dans la blockchain.](assets/fr/027.webp)

Heureusement, depuis 2013, la clé privée peut être représentée par une simple liste de 12 ou 24 mots, connue sous le nom de "phrase mnémonique", qu'il est assez facile de sauvegarder. Cette phrase sert de sauvegarde à vos fonds et vous permet de recréer votre portefeuille à l'aide de n'importe quel logiciel ou application de portefeuille Bitcoin. Par conséquent, quiconque trouve cette liste de mots peut accéder à vos bitcoins.

### Qu'en est-il des pirates informatiques ?

Que se passe-t-il si quelqu'un devine accidentellement notre liste de 12 ou 24 mots ? La réponse courte est que c'est très peu probable, grâce à la cryptographie utilisée pour créer le portefeuille. Pour mettre les choses en perspective, découvrir accidentellement votre même phrase mnémotechnique revient à trouver le "bon" nombre entre 1 et 2 puissance 128 (12 mots) ou 256 (24 mots), ce dernier cas étant presque équivalent à trouver le "bon" atome dans l'Univers. Toutefois, si vous n'êtes pas satisfait de cette sécurité par défaut, vous pouvez toujours l'améliorer en ajoutant une [phrase d'authentification](https://planb.academy/resources/glossary/passphrase-bip39) (un mot supplémentaire) à votre portefeuille Bitcoin.

![Illustration : un renard masqué devant un ordinateur portable face à une chance sur 2^256, environ 10^-78, de deviner une phrase mnémonique.](assets/fr/028.webp)

Ainsi, la probabilité de piratage de votre portefeuille Bitcoin est astronomiquement faible si vous suivez les bonnes pratiques de sécurité que nous détaillerons dans la section suivante.

N'oubliez pas de choisir le bon portefeuille en fonction de vos besoins et de votre utilisation : des tutoriels détaillés sur la gestion et la sécurisation de différents portefeuilles sont disponibles dans la [section tutoriels de notre université](https://planb.academy/tutorials/wallet).

Si, au cours de votre voyage dans le terrier du lapin, vous souhaitez en savoir plus sur la construction d'un portefeuille Bitcoin, de l'entropie à la réception des adresses, nous vous recommandons le cours CYP 201 consacré à ce sujet :

https://planb.academy/courses/46b0ced2-9028-4a61-8fbc-3b005ee8d70f

## Portefeuilles Bitcoin et sécurité

<chapterId>00c1afea-e54a-511f-bab3-2efc2fbfa6a1</chapterId>

:::video id=3e09638e-a00b-4614-9ecb-9095ac36b8af:::

### Poser les bonnes questions avant de commencer

Lorsque vous possédez des bitcoins, la sécurité de vos fonds est une préoccupation majeure. La meilleure façon de définir un niveau de sécurité adapté à votre situation est de vous poser une série de questions :

- Qui peut accéder à vos fonds ? En d'autres termes, avez-vous seul accès à vos bitcoins ou un tiers (une entreprise, par exemple) vous donne-t-il accès à vos fonds ?
- Comment comptez-vous utiliser les bitcoins de ce portefeuille particulier ? Régulièrement ? Pour une épargne à moyen ou à long terme ?
- Quelles sont vos compétences techniques ?
- Quel est votre budget sécurité ?

Il n'y a pas de réponse ou de solution universelle. Prenez donc le temps de répondre à ces questions, car cela vous aidera à adapter vos mesures de sécurité à vos besoins.

![Options de garde selon le risque de vol et de perte : ETF et portefeuilles custodiaux les plus risqués, multisig 3-sur-5 et Miniscript les plus sûrs.](assets/fr/029.webp)

### Penser les portefeuilles Bitcoin en termes de complexité

Ci-dessous, nous définirons plusieurs niveaux de sécurité :

- **Niveau 0**, vous utilisez un "[service de garde](https://planb.academy/resources/glossary/custody)" où vous n'êtes pas le seul détenteur de vos bitcoins. Sachez que ce tiers de confiance peut restreindre votre accès à vos fonds à tout moment. Dans ce cas, votre niveau de souveraineté financière est similaire à celui d'un système bancaire traditionnel avec un compte en banque.

![Illustration, niveau 0 : un lapin signe un formulaire KYC à la banque du renard, tandis que ses bitcoins dorment dans des coffres hors de sa portée.](assets/fr/030.webp)

- **Niveau 1**, vous utilisez un portefeuille Bitcoin sur votre téléphone ou votre ordinateur, où vous êtes le seul détenteur de vos bitcoins et où vous pouvez facilement effectuer vos transactions. L'outil susmentionné est appelé "hot wallet", car la clé privée est stockée sur un appareil disposant d'un accès à internet. Dans ce cas, il est crucial de sauvegarder votre phrase mnémotechnique pour retrouver l'accès à vos fonds en cas de perte de votre téléphone ou de votre ordinateur.

Par exemple, vous pouvez utiliser Sparrow Wallet comme hot wallet :

https://planb.academy/tutorials/wallet/desktop/sparrow-c674e2ac-d46f-4c82-92a7-7d1b0e262f5d

- **Niveau 2**, vous utilisez un portefeuille physique et vous avez sécurisé votre liste de 12/24 mots. Ce type de portefeuille est souvent appelé "[cold Wallet](https://planb.academy/resources/glossary/cold-wallet)", car vos clés sont stockées sur un appareil qui n'est pas connecté à internet. Dans ce cas, vous devrez toujours signer chaque transaction avec votre appareil, ce qui rend vos fonds moins accessibles au quotidien.

Par exemple, vous pouvez utiliser un BitBox02, un Ledger ou un Trezor :

https://planb.academy/tutorials/wallet/hardware/bitbox02-6af8940f-e19b-4008-8c83-81017032608c

https://planb.academy/tutorials/wallet/hardware/ledger-nano-s-plus-75043cb3-2e8e-43e8-862d-ca243b8215a4

https://planb.academy/tutorials/wallet/hardware/trezor-safe-3-51d0d669-5d23-47c2-beb6-cc6fa0fb0ea0

![Illustration : un lapin tient l’unique clé qui ouvre le cadenas de ses bitcoins, un portefeuille à clé unique.](assets/fr/031.webp)

- **Niveau 3**, vous utilisez un portefeuille de niveau 1 ou 2, mais vous avez ajouté une phrase de passe supplémentaire. Dans ce cas, vous devez sauvegarder à la fois la liste des 12/24 mots **et** votre phrase de passe. Idéalement, ces deux informations sont stockées dans deux endroits différents.

Pour en savoir plus sur l'utilisation et le fonctionnement de la phrase de passe BIP39 :

https://planb.academy/tutorials/wallet/backup/passphrase-a26a0220-806c-44b4-af14-bafdeb1adce7

![Illustration, niveau 3 : un lapin ajoute une passphrase comme second verrou après la clé, pour protéger davantage de bitcoins.](assets/fr/032.webp)

- **Niveau 4**, vous utilisez un ensemble de portefeuilles pour créer un portefeuille [multi-signature](https://planb.academy/resources/glossary/multisig) (multisig), ce qui signifie que plusieurs signatures sont nécessaires pour effectuer une transaction. Dans ce cas, il faut savoir que chaque partie de la multi-signature doit être stockée à des endroits différents. Cette approche est souvent considérée comme une utilisation avancée de Bitcoin, principalement pour la gestion de montants importants et pour les entreprises.

![Illustration, niveau 4 : un portefeuille multisig, trois clés ouvrent chacune une porte sur le chemin d’un gros tas de bitcoins.](assets/fr/033.webp)

Bien entendu, les portefeuilles Bitcoin diffèrent selon les cas d'utilisation et il n'existe pas de solution unique.

### La sécurité doit être adaptée

Le montant que l'on est prêt à laisser sur un niveau de sécurité spécifique dépend de chaque individu. Pour certains, laisser 1 BTC sur un hot wallet est raisonnable, alors que pour d'autres, c'est le contraire. Dans tous les cas, lorsque vous souhaitez sécuriser un petit montant, nous vous conseillons de ne pas trop dépenser pour la sécurité en achetant un portefeuille physique. De plus, gardez à l’esprit que rendre la sécurité et l’accessibilité de vos bitcoins trop compliquées peut être préjudiciable, surtout si vous gérez mal les sauvegardes de vos portefeuilles.

En conclusion, la propriété directe de ses bitcoins est un élément essentiel pour assurer sa souveraineté financière. Il est recommandé d'utiliser un portefeuille mobile pour les dépenses quotidiennes et un portefeuille physique hors ligne, ou "froid", pour stocker des montants plus importants. Les entreprises, quant à elles, devraient envisager d'utiliser des systèmes de multi-signature, ou "multisig", pour une sécurité accrue et partagée. Il est également essentiel d'éviter les services de garde, qui peuvent reproduire certaines vulnérabilités du système financier traditionnel.

Ceci étant dit, nous pouvons maintenant passer à la section suivante où nous décrivons comment créer un portefeuille Bitcoin. Toutefois, si vous souhaitez approfondir le sujet de la sécurité, vous pouvez lire cet [article de DarthCoin](https://asi0.substack.com/p/bitcoin-soyez-votre-propre-banque).

## Mise en place d'un portefeuille

<chapterId>615519eb-4565-557d-86a0-021badf7616f</chapterId>

:::video id=51d33e72-4e07-408d-bb98-870a3fc12a3e:::

La sécurité de vos bitcoins revêt une importance cruciale, et une simple erreur peut avoir des conséquences désastreuses. C'est pourquoi il est nécessaire de connaître les bonnes pratiques à adopter lors de la création d'un nouveau portefeuille Bitcoin.

Veuillez noter que le cours BTC102 vous guidera dans cette étape.

https://planb.academy/courses/f3e3843d-1a1d-450c-96d6-d7232158b81f

### Cette étape n'est pas une plaisanterie !

Lorsque vous créez un portefeuille, le logiciel crée généralement votre clé privée, habituellement représentée par une liste de 12/24 mots (souvent appelée "phrase d'amorçage" ou "phrase mnémonique") : ces mots constituent l'accès à vos fonds. Si cette clé est révélée à un tiers, vous devez considérer que les fonds associés sont compromis. Il est donc essentiel de respecter ces règles lors de la création de votre portefeuille :

- Couvrir toutes les caméras.
- Ne prenez pas de photo de la liste de mots.
- Ne la saisissez pas sur un ordinateur ou un téléphone.
- Ne l'enregistrez pas comme contact et ne vous l'envoyez pas par SMS.
- Ne laissez jamais vos mots sans surveillance sur votre bureau.
- Ne cachez jamais votre liste de mots dans un endroit inhabituel.

Vous devez littéralement prendre une feuille blanche ou imprimer ce [modèle](https://bitcoiner.guide/backup.pdf), et écrire la liste de mots au stylo, en suivant l'ordre présenté de manière nette et claire. Sachez que si l'encre s'efface avec le temps, vous risquez de perdre vos fonds. Il est donc important de conserver cette feuille de papier à l'abri des facteurs environnementaux susceptibles de l'endommager, tels que l'humidité ou le feu.

Vous trouverez ci-dessous un exemple de la manière de rédiger le document : les mots sont faux, ne les utilisez donc pas !

![Exemple de fiche de sauvegarde mnémonique écrite à la main : appareil, réseau et 24 mots numérotés sur deux colonnes, tous fictifs.](assets/fr/034.webp)

### Nos conseils pour bien faire

Par ailleurs, veillez à ne pas faire d'erreur lors de la copie, sinon vos héritiers pourraient avoir du mal à la lire et ne pas pouvoir récupérer les fonds. En outre, une fois les mots sauvegardés, il est conseillé de créer une deuxième copie et de la conserver dans un endroit différent de la première. Vous disposerez ainsi d'une copie de sauvegarde en cas de perte ou de détérioration de l'original.

![Illustration : deux copies de la fiche de sauvegarde mnémonique, numérotées 1 et 2, de part et d’autre d’une clé.](assets/fr/035.webp)

Les listes de mots doivent être conservées dans un endroit sûr dont vous vous souviendrez facilement. Évitez de créer des plans de dissimulation trop compliqués qui pourraient vous conduire à les perdre.

**Vos mots = votre argent.**

Les portefeuilles "froids" et "chauds" utilisent la méthode de la liste de mots comme norme de sauvegarde des clés privées. Par conséquent, vous pouvez saisir votre phrase mnémotechnique dans n'importe quel logiciel ou dispositif de portefeuille compatible pour restaurer votre accès. En revanche, nous vous déconseillons vivement d'utiliser les portefeuilles qui ne fournissent pas de phrase mnémotechnique, car ils peuvent vous demander de fournir un compte, une adresse électronique ou, pire encore, une pièce d'identité.

**ATTENTION : L'absence d'une liste de 12/24 mots doit vous alerter.**

Si vous souhaitez ensuite découvrir, étape par étape, comment créer votre propre portefeuille et obtenir vos premiers bitcoins, nous vous recommandons également de suivre cette autre formation :

https://planb.academy/courses/f3e3843d-1a1d-450c-96d6-d7232158b81f

## Passer l'épreuve du temps

<chapterId>f58cd446-c202-5eff-aab7-e61cc40e5c06</chapterId>

:::video id=4f0062b0-4912-47cd-97f3-47d3d04e7ddf:::

Comme toute forme de richesse, vos bitcoins doivent être protégés contre la perte, le vol et la dégradation, surtout à long terme. La protection de vos bitcoins nécessite quelques connaissances techniques et une compréhension des risques associés, ce qui ouvre la voie à deux stratégies principales : la gravure de vos bitcoins sur une plaque d'acier et l'établissement d'un plan d'héritage.

### Gravure sur acier

Une méthode pour sécuriser vos bitcoins à long terme consiste à graver votre phrase mnémotechnique sur un matériau résistant comme l'acier, en créant une sauvegarde physique de vos clés qui résiste à la fois à l'eau et au feu.

Différentes solutions sont disponibles : certaines sont peu coûteuses, comme le "Blockmit", tandis que d'autres peuvent nécessiter un équipement plus spécialisé. Vous pouvez approfondir ce sujet dans la section [tutoriels](https://planb.academy/tutorials/wallet) de notre académie.

![Illustration : un lapin poinçonne ses mots dans des disques d’acier au marteau, puis teste la sauvegarde en acier dans le feu.](assets/fr/036.webp)

### Pensez à la prochaine génération !

Parallèlement à cette première pratique, la création d'un plan de succession est une étape cruciale pour assurer la bonne gestion de vos bitcoins après votre décès. Ce plan consiste à rédiger à la main une lettre dans laquelle vous indiquez la nature de vos biens, leurs modalités d'accès et les coordonnées des personnes de confiance qui en ont la charge. Il est également important de discuter de l'héritage des bitcoins avec un notaire pour s'assurer de la conformité fiscale, même si cette personne ne doit jamais se voir confier directement la gestion de vos bitcoins.

Si vous souhaitez approfondir le sujet du plan d'héritage pour vos bitcoins, nous vous recommandons de lire le livre de Pamela Morgan [Cryptoasset Inheritance Plan](https://planb.academy/resources/books/28) ou de vous inscrire au cours BTC102, dans lequel nous fournissons des conseils sur la création de votre plan.

![Dessin : un lapin trace une carte vers ses bitcoins cachés, en disant qu’il prépare un plan de succession pour ses petits-enfants.](assets/fr/037.webp)

### Le respect de la vie privée est important

Outre la création de sauvegardes physiques ou l'élaboration d'un plan de succession, la protection de la vie privée est un autre sujet important lorsqu'il s'agit de la sécurité à long terme de vos bitcoins. Par exemple, il est préférable d'acheter des bitcoins sans fournir d'identification afin de minimiser les risques d'usurpation d'identité ou de traçage de vos fonds par des entités disposant des outils adéquats.

En ce qui concerne la protection de la vie privée, il est essentiel d'éviter de parler de vos bitcoins à tout le monde. Nous ne pouvons pas prédire comment cette technologie sera perçue à l'avenir, c'est pourquoi il est sage de rester discret sur votre propriété : vous ne voulez pas attirer l'attention sur vous ou sur votre portefeuille.

De même, évitez de donner ouvertement des détails sur votre système de sécurité lors de réunions sur le Bitcoin ou de rencontres avec des inconnus...

### Résumé sur la sécurité des portefeuilles Bitcoin

:::video id=3c7b1de8-d1d0-4e22-862b-2fe82fc84609:::

Les portefeuilles Bitcoin sont des logiciels qui permettent de stocker des bitcoins et d'effectuer des transactions. Il en existe plusieurs types :

- les portefeuilles mobiles ou PC, pratiques pour les petits montants et/ou les dépenses régulières ;
- les portefeuilles physiques, plus adaptés au stockage des bitcoins à moyen et long terme ;
- les portefeuilles multi-signature, qui sont plus complexes à gérer et nécessitent plusieurs signatures pour effectuer des transactions.

Lors de la création d'un portefeuille, vous devez d'abord sauvegarder votre liste de 12 ou 24 mots sur un morceau de papier ou une plaque de métal. Cette phrase mnémotechnique vous permet de restaurer votre portefeuille à l'aide de n'importe quelle application de portefeuille Bitcoin. Sachez que toute personne ayant accès à cette liste a également accès à vos fonds.

Dans le monde de Bitcoin, la souveraineté financière est étroitement liée à la responsabilité individuelle. Il est donc essentiel de sécuriser l'accès à vos portefeuilles et à vos sauvegardes. Pour ce faire, il est important de respecter certaines règles :

- Créez un plan de succession pour vous assurer que vos proches pourront récupérer l'argent en cas de problème.
- Évitez de laisser vos bitcoins sur des plateformes d'échange, car elles sont susceptibles d'être attaquées par des pirates informatiques.
- Adaptez votre niveau de sécurité à vos besoins et à vos cas d'utilisation, afin de bien choisir parmi les différents portefeuilles Bitcoin disponibles.

Maintenant que nous avons abordé les bases des portefeuilles Bitcoin et les meilleures pratiques pour les sécuriser, nous allons explorer dans le prochain chapitre les caractéristiques techniques de Bitcoin. Une fois de plus, la compréhension des bases du protocole Bitcoin vous permettra de mieux comprendre son fonctionnement et de mieux l'utiliser.

# Les aspects techniques de Bitcoin

<partId>a86d7439-e7a2-5f21-b1e9-6b5e23ca265b</partId>

## Lancement de Bitcoin

<chapterId>b7561082-8943-519d-95d1-a5f60dd2686d</chapterId>

:::video id=b551f3e8-09e9-400b-9fc6-0af59c4e68b1:::

### Commençons par un peu d'histoire

![Capture de l’e-mail de Satoshi Nakamoto du 31 octobre 2008, « Bitcoin P2P e-cash paper », annonçant le livre blanc.](assets/fr/038.webp "Nakamoto, S. (2008, October 31). “Bitcoin P2P e-cash paper”, Cryptography Mailing List.")

Le 31 octobre 2008 marque la naissance de la nouvelle technologie financière qu'est le Bitcoin. Ce jour-là, l'anonyme Satoshi Nakamoto a présenté son innovation au monde entier par l'intermédiaire d'un courriel envoyé à la Cryptography Mailing List, une communauté de passionnés de cryptographie qui se consacrent à la promotion de la vie privée sur internet. Ce courriel contenait un document appelé "Livre blanc", qui présentait le fonctionnement du Bitcoin.

Cette initiative n'a pas immédiatement suscité l'enthousiasme, probablement en raison des échecs précédents des tentatives de création d'un système de monnaie numérique. Néanmoins, ce livre blanc est devenu une référence pour les utilisateurs de Bitcoin et a fait l'objet de nombreux débats dans l'écosystème Bitcoin au fil des ans.

![Le livre blanc de Bitcoin, « Bitcoin: A Peer-to-Peer Electronic Cash System », mis en page sur une seule affiche.](assets/fr/039.webp "Nakamoto, S. (2008). Bitcoin: A Peer-to-Peer Electronic Cash System.")

Le 3 janvier 2009, Satoshi a officiellement inauguré le réseau Bitcoin en créant le premier bloc, également connu sous le nom de "[bloc Genesis](https://planb.academy/resources/glossary/genesis-block)", qui a marqué le lancement de la blockchain Bitcoin. Ce bloc contient un message révélateur de la mission de Bitcoin : "03/jan/2009 Chancellor on brink of second bailout for banks".

![Dump hexadécimal du bloc genèse, dont les données intègrent « The Times 03/Jan/2009 Chancellor on brink of second bailout for banks ».](assets/fr/040.webp "Bloc de genèse de Bitcoin (bloc 0), miné par Satoshi Nakamoto le 3 janvier 2009")

> "Nous pouvons remporter une bataille majeure dans la course aux armements et gagner une place de choix dans l'histoire de l'Europe
> nouveau territoire de liberté depuis plusieurs années" - Satoshi Nakamoto

![Photo de la une du Times du 3 janvier 2009 : « Chancellor on brink of second bailout for banks », le titre repris dans le bloc genèse.](assets/fr/041.webp)

### Le protocole Bitcoin prend vie

Le 8 janvier 2009, Satoshi a annoncé la sortie de la version 0.1.0 de Bitcoin. Peu après, Hal Finney prend en main le logiciel et rejoint le réseau, ce qui marque la présence de deux nœuds et donc de deux mineurs dans le réseau. Finney a même immortalisé cette étape en tweetant "Running bitcoin". Le 12 janvier 2009, la première transaction bitcoin de 10 BTC a été effectuée entre Satoshi et Hal Finney, et vous pouvez facilement la retrouver, si vous remontez au bloc 170.

![Capture du tweet de Hal Finney « Running bitcoin », du 11 janvier 2009.](assets/fr/042.webp "Finney, H. [@halfin]. (2009, January 11). Running bitcoin [Tweet]. Twitter.")

L'intérêt pour le Bitcoin s'est rapidement développé, amenant de nombreuses personnes à le tester, à participer à des débats, à résoudre des bogues et à réfléchir à ses aspects éthiques, économiques et philosophiques. Les gens étaient tellement captivés que Satoshi a créé le forum BitcoinTalk le 22 novembre 2009, afin de faciliter ce type de confrontation.

Le forum est rapidement devenu le lieu de discussion privilégié des utilisateurs de Bitcoin, à tel point que des mèmes et symboles célèbres associés à Bitcoin en sont nés, tels que le [logo Bitcoin](https://bitcointalk.org/index.php?topic=64.0), le célèbre [Hodl](https://bitcointalk.org/index.php?topic=375643.0), ou encore le [Pizza day](https://bitcointalk.org/index.php?topic=137.msg1195).

**Saviez-vous ?** Le 22 mai 2010, Laszlo Hanyecz est entré dans l'histoire en achetant deux pizzas pour 10 000 BTC : c'était la première fois que des bitcoins étaient utilisés pour acheter des biens matériels.

![Capture du message BitcoinTalk de Laszlo Hanyecz « Pizza for bitcoins? », du 18 mai 2010, offrant 10 000 bitcoins pour deux pizzas.](assets/fr/043.webp "Hanyecz, L. [laszlo]. (2010, May 18). Pizza for bitcoins? Bitcointalk.org.")

### La disparition de Satoshi Nakamoto

En 2010, alors que le Bitcoin commence à attirer l'attention des médias, Satoshi décide de prendre ses distances : son dernier post de forum date du 12 décembre 2010. Le 23 avril 2011, il effectue son dernier échange privé connu par email, puis disparaît, laissant sa création aux mains de la communauté.

> "Les gouvernements sont doués pour couper les têtes d'une économie centralisée
> les réseaux contrôlés comme Napster, mais les réseaux P2P purs comme Napster
> Gnutella et Tor semblent tenir le coup" - Satoshi Nakamoto

Malgré l'absence de Satoshi, le développement de Bitcoin s'est poursuivi : l'histoire de Bitcoin s'écrit toutes les 10 minutes, et le protocole continue de fonctionner à ce jour comme prévu. Malgré les craintes, les incertitudes et les doutes, le Bitcoin continue d'avancer, avec une très forte disponibilité en ligne. En fait, selon ce [site web](https://bitcoinuptime.com/), Bitcoin a fonctionné sans problème majeur pendant 99,988 % du temps écoulé depuis sa création.

Pour certains, Bitcoin est défini comme une entité fongique telle qu'un [mycélium](https://brandonquittem.com/bitcoin-is-the-mycelium-of-money/), tandis que d'autres le décrivent comme un [trou noir](https://dergigi.com/). Qu'on l'aime ou qu'on le déteste, le Bitcoin continue d'exister, avec son rythme constant de 10 minutes par bloc, comme le battement de cœur d'un nouveau système monétaire.

Pour approfondir les écrits de Satoshi Nakamoto, je vous recommande la lecture de [*The Book of Satoshi*](https://planb.academy/resources/books/the-book-of-satoshi-61dea136-f12b-4a19-bdb4-0272bca2ab30) de Phil Champagne, qui rassemble et contextualise ses principaux textes, ainsi que le documentaire d’ARTE [*Le mystère Satoshi*](https://planb.academy/resources/movies/f48841f0-b9ab-4d44-96e7-84fd5b70e91c), qui propose une enquête accessible et bien documentée autour de son identité et de son héritage.

![Photos de deux statues de Satoshi Nakamoto : une figure en bronze à capuche au visage-miroir sans traits, et une figure d’acier devant un ordinateur.](assets/fr/044.webp "À gauche : statue de Satoshi Nakamoto par R. Gergely et T. Gilly (2021), Graphisoft Park, Budapest, Hongrie. À droite : « Satoshi Nakamoto » de Valentina Picozzi, Satoshigallery, Lugano, Suisse")

> "Le problème fondamental des monnaies conventionnelles est la confiance qu'il faut leur accorder pour qu'elles fonctionnent. Il faut faire confiance à la banque centrale pour qu'elle ne dévalorise pas la monnaie, mais l'histoire des monnaies fiduciaires est pleine d'abus de confiance. Il faut faire confiance aux banques pour détenir notre argent et le transférer électroniquement, mais elles le prêtent dans des vagues de bulles de crédit avec à peine une fraction en réserve" - [Satoshi Nakamoto](https://satoshi.nakamotoinstitute.org/posts/p2pfoundation/1/)

Maintenant que nous disposons d'un peu de contexte, examinons le fonctionnement général d'une transaction en bitcoins.

## Transactions en bitcoins

<chapterId>03482644-5473-590b-975b-b43bb65eac21</chapterId>

:::video id=7c203208-9368-4704-8bdb-45878d3d5226:::

Une transaction bitcoin est simplement un transfert de propriété de bitcoins par l'utilisation d'une adresse Bitcoin. Pour décrire ce processus, présentons deux protagonistes : Alice et Bob. Alice souhaite acquérir des bitcoins, alors que Bob en possède déjà.

### Étape 1 - Création de la transaction via le portefeuille

Pour que Bob puisse transférer des bitcoins à Alice, celle-ci doit lui fournir l'une de ses adresses Bitcoin, qui sont propres à son portefeuille Bitcoin. Tout comme la clé privée est utilisée pour générer la clé publique, cette dernière est ensuite utilisée pour générer des adresses.

Concrètement, lorsque Alice ouvre son portefeuille et appuie sur "recevoir", un code QR ou une adresse (comme celle-ci bc1q7957h3nj47efn8t2r6xdzs2cy3wjcyp8pch6hfkggy7jwrzj93sv4uykr) s'affiche. Il s'agit en quelque sorte de son "IBAN Bitcoin", qu'elle fournit ensuite à Bob.

Ensuite, Bob effectue la transaction en ouvrant son portefeuille Bitcoin et en appuyant sur "envoyer". Il copie et colle l'adresse d'Alice dans le champ requis, ajoute le montant qu'il souhaite envoyer et décide des frais de transaction, qui incitent les mineurs à inclure la transaction dans le bloc suivant. En effet, plus les frais payés par Bob sont élevés, plus il a de chances que la transaction soit incluse dans le prochain bloc ajouté à la blockchain, c'est-à-dire un registre public et immuable dans lequel sont enregistrées toutes les transactions en bitcoins.

Pour finaliser la transaction, Bob doit la signer avec sa clé privée afin de vérifier qu'il est bien le propriétaire des bitcoins qu'il souhaite transférer. Cette étape est généralement automatique sur les portefeuilles mobiles ou prend la forme d'une confirmation sur votre portefeuille physique : "Êtes-vous sûr de vouloir envoyer X à Y ? Oui ou non".

![Illustration : les portefeuilles de Bob et d’Alice, avec cadenas et clé, au-dessus d’une note de transaction : Bob −1 BTC, Alice +1 BTC.](assets/fr/045.webp)

Les frais sont essentiels pour créer un marché libre pour l'inclusion de transactions dans les blocs. En fait, un bloc était limité à 1 Mo (limite remplacée par 4 millions d'unités de poids, soit environ 4 Mo au maximum, avec la mise à jour [Segwit](https://planb.academy/resources/glossary/segwit)), de sorte que le nombre de transactions qui peuvent être "insérées" dans un bloc est limité à quelques milliers de transactions par bloc. La taille d'une transaction dépend de sa complexité. Par conséquent, les transactions les plus complexes entraînent généralement des frais plus élevés.

### Étape 2 : Propagation de la transaction à travers les nœuds

À ce stade, la transaction a été créée et le portefeuille de Bob va la partager avec le réseau Bitcoin. Pour ce faire, son portefeuille communiquera avec un nœud du réseau Bitcoin, qui propagera cette information aux autres nœuds. Ce type de processus permet à l'ensemble du réseau de voir cette nouvelle transaction et de la prendre en compte.

![Schéma : Bob passe sa transaction de son portefeuille à un nœud, elle se propage dans le réseau des nœuds Bitcoin et atteint le portefeuille d’Alice.](assets/fr/046.webp)

À ce stade, même si cette transaction est connue de tous (via un outil appelé [Mempool](https://planb.academy/resources/glossary/mempool)), elle ne peut pas être considérée comme confirmée tant qu'elle n'est pas insérée dans un bloc par un mineur, qui est le seul à valider les transactions en les incluant dans la blockchain.

En fait, les mineurs ont pour rôle de rassembler les transactions valides et non confirmées pour les compiler dans un bloc. En bref, ils doivent résoudre une énigme cryptographique dans le cadre d'un processus appelé "preuve de travail" pour que leur bloc soit le suivant dans la blockchain Bitcoin.

![Illustration : un lapin mineur à la pioche travaille sur un nouveau bloc dans une grotte, avec des ASIC, un nœud complet et un coffre de bitcoins en récompense.](assets/fr/047.webp)

### Étape 3 : La transaction est extraite dans un bloc par un mineur

Le système de preuve de travail nécessite de trouver un "hash" valide pour le bloc en question : pensez-y comme une empreinte digitale unique associée au bloc, composée de 256 bits, soit 64 caractères hexadécimaux. La validité de ce hash dépend du taux de difficulté du réseau Bitcoin (nous entrerons dans les détails plus tard). Pour l'instant, considérons qu'un mineur a trouvé un bloc valide et que la transaction de Bob à Alice y est incluse. Le nouveau bloc valide est ensuite ajouté à la blockchain, le registre commun à tous les utilisateurs de Bitcoin.

![Schéma : un nouveau bloc rejoint la blockchain, chaque bloc étant chaîné au précédent par son hash.](assets/fr/048.webp)

### Étape 4 : Le bloc est valide et vérifié par le nœud référent d'Alice

À ce stade, la transaction est considérée comme valide : le mineur propage alors le nouveau bloc au réseau par l'intermédiaire de son nœud, et le portefeuille d'Alice est mis à jour.

![Schéma : le mineur envoie le nouveau bloc à son nœud complet, il se propage dans le réseau et atteint le nœud du portefeuille d’Alice.](assets/fr/049.webp)

**Note:** Même si Alice est informée qu'elle a reçu des bitcoins à l'une de ses adresses, il est conseillé de ne considérer la transaction comme immuable qu'après avoir reçu **six** [confirmations](https://planb.academy/resources/glossary/confirmation). Cela signifie que six blocs supplémentaires doivent être minés en plus du bloc contenant la transaction de Bob. En d'autres termes, plus une transaction est ancienne dans la blockchain, plus elle devient immuable.

### Quelle est l'importance de ce processus ?

Le système de transaction Bitcoin est décentralisé et fonctionne en pair-à-pair, sans intermédiaire de confiance.

Bob envoie sa transaction au réseau Bitcoin et lorsqu'un mineur publie un bloc valide contenant la transaction de Bob, Alice peut commencer à considérer que les bitcoins lui appartiennent. La confiance n'est requise à aucune étape du transfert de propriété des bitcoins : les règles du protocole et les incitations économiques à elles seules rendent prohibitif le coût d'un acte malveillant au sein du système Bitcoin.

En fait, les utilisateurs transfèrent la propriété de leurs fonds en signant numériquement les transactions avec leurs propres clés privées. D'autre part, les mineurs ont un pouvoir limité et les utilisateurs gardent un contrôle important en utilisant les nœuds Bitcoin pour valider les nouveaux blocs et les transactions incluses. Chaque nœud possède une copie complète ou partielle du grand livre, de sorte que le réseau formé par les nœuds Bitcoin rend le système véritablement décentralisé.

Par conséquent, pour que le réseau Bitcoin soit complètement détruit, il faudrait que chaque copie de la blockchain sur tous les nœuds Bitcoin soit éliminée, ce qui est une tâche pratiquement impossible en raison de la répartition géographique de ces nœuds et de la difficulté de les saisir physiquement.

Examinons de plus près le fonctionnement d'un nœud Bitcoin.

## Nœuds Bitcoin

<chapterId>8533cebc-f799-528b-89df-8d75d4c37f1c</chapterId>

:::video id=2b6d823c-37dd-4a58-9946-7cb2d4da622a:::

Les nœuds sont un élément fondamental de l'architecture du réseau Bitcoin, car ils remplissent diverses fonctions cruciales :

- Maintien d'une copie de la blockchain Bitcoin
- Validation des transactions
- Transmission d'informations à d'autres nœuds
- Appliquer les règles du protocole Bitcoin

Par conséquent, tout appareil exécutant un logiciel Bitcoin, appelé nœud Bitcoin (utilisant souvent [Bitcoin Core](https://bitcoin.org/en/bitcoin-core/)), contribue à la décentralisation du réseau.

![Illustration : un nœud complet Bitcoin marqué « Don’t trust, verify » flottant au-dessus d’un rocher, le cœur du réseau.](assets/fr/050.webp)

### Les nœuds sont le noyau central de Bitcoin

Chaque nœud détient une copie de la blockchain, qui permet de vérifier les transactions et de prévenir toute tentative de fraude. La nature décentralisée du réseau confère à Bitcoin une résilience et une robustesse exceptionnelles. En effet, pour arrêter le protocole Bitcoin, il faudrait que tous les nœuds du monde soient éteints. Pour information, en septembre 2023, il y avait environ [45 000 nœuds](https://bitnodes.io/nodes/all/) répartis dans le monde entier.

Les nœuds sont capables de vérifier la validité des blocs et des transactions parce qu'ils suivent les règles du consensus de Bitcoin. Ces règles établissent la politique monétaire du bitcoin, comme le montant de la récompense des mineurs (que nous examinerons plus en détail dans la section suivante) et la quantité de bitcoins en circulation. D'une certaine manière, les nœuds agissent comme le système juridique du réseau, car tous les participants au réseau suivent les mêmes règles grâce à eux, ce qui garantit la neutralité du protocole Bitcoin. Les règles de consensus varient peu, voire pas du tout, car pour effectuer des changements, l'approbation de tous les nœuds est nécessaire.

![Schéma : un vaste maillage de nœuds, les utilisateurs connectés chacun via leur propre nœud, envoyant et recevant à travers le réseau.](assets/fr/051.webp)

La gouvernance au sein du protocole dépasse le cadre de ce cours de base, mais il est important de noter que chaque utilisateur gérant un nœud Bitcoin peut décider des règles à suivre. Un utilisateur peut choisir d'adhérer à des règles différentes (c'est-à-dire apporter des modifications au code), mais si ces modifications invalident les règles de consensus actuelles, ce nœud ne fera plus partie du réseau Bitcoin. Par conséquent, les modifications majeures sont rares et nécessitent une coordination importante entre des milliers de participants aux idéologies et aux intérêts divers, ce qui les oblige à fournir des mises à jour considérées comme "meilleures" par l'ensemble des utilisateurs de Bitcoin.

### À quoi ressemble un nœud ?

Plusieurs options s'offrent à vous lorsque vous souhaitez installer votre propre nœud, avec des coûts de maintenance différents. Vous pouvez simplement exécuter le logiciel Bitcoin Core sur votre ordinateur, mais cela nécessitera un espace de stockage important, car la blockchain pèse environ 660 Go. Pour surmonter cette contrainte, vous pouvez choisir de ne conserver que les N derniers blocs en mémoire en créant un "nœud élagué". Pour cette deuxième solution, le coût est négligeable car le nœud n'est actif que lorsque vous en avez besoin.

![Photos de cinq appareils nœuds Bitcoin, dont The Bitcoin Machine, un boîtier Nodl et un Raspberry Pi dans un boîtier Bitcoin.](assets/fr/052.webp "Différents exemples de nœuds Bitcoin")

Une deuxième option consiste à utiliser un matériel dédié à cet effet, tel qu'un Raspberry Pi 4 équipé d'un disque SSD suffisamment grand (environ 2 To). Cette autre option est plus coûteuse si vous devez acheter le matériel, mais elle représente un peu moins de 10,00 € par an en termes de consommation d'électricité.

Du point de vue de la largeur de bande, si l'on considère un bloc de 1 Mo toutes les 10 minutes, cela correspond approximativement à 5 Go par mois.

### Les nœuds doivent rester accessibles à tous !

Le coût abordable et l'accessibilité d'un nœud Bitcoin en termes de ressources matérielles, de stockage et de bande passante est une caractéristique très importante, car elle facilite la décentralisation du réseau.

En effet, tout le monde a une bonne raison de gérer un nœud ! Les coûts et les efforts sont minimes par rapport aux bénéfices obtenus. Il suffit de se lancer dans l'aventure et de rejoindre des milliers d'autres bitcoiners pour former ensemble le réseau Bitcoin.

![Carte : les nœuds Bitcoin répartis dans le monde, plus denses en Amérique du Nord et en Europe, présents sur tous les continents.](assets/fr/053.webp "Répartition des nœuds Bitcoin dans le monde")

Au contraire, si les blocs étaient 100 fois plus lourds, on pourrait certainement faire 100 fois plus de transactions toutes les 10 minutes, mais faire fonctionner un nœud Bitcoin nécessiterait un disque dur de 66TB, une bande passante de plus de 500GB/mois, et un matériel capable de valider des centaines de milliers de transactions en moins de 10 minutes. Dans cette situation hypothétique avec des blocs 100 fois plus grands, l'exploitation d'un nœud Bitcoin ne serait pas accessible au commun des mortels, ce qui compromettrait à la fois la décentralisation du protocole et l'immuabilité des transactions et des règles du consensus.

Ainsi, les contraintes du protocole ont été conçues pour permettre au plus grand nombre de faire fonctionner leurs propres nœuds Bitcoin. L'année 2017 a d'ailleurs été marquée par une intense controverse connue sous le nom de " guerre de la taille des blocs ". Ce conflit a opposé ceux qui souhaitaient modifier le Bitcoin en augmentant la taille des blocs pour accroître la capacité de transaction (les mineurs, les plateformes d'échange et les institutions) à ceux qui cherchaient à préserver l'indépendance et le pouvoir des utilisateurs (les nœuds et les utilisateurs). C'est finalement le second qui a triomphé.

Suite à cette victoire, les nœuds ont activé une mise à jour appelée SegWit, ouvrant la voie à la mise en place du Lightning Network, un réseau de paiement instantané en bitcoins construit comme une seconde couche de la blockchain Bitcoin. Cette situation démontre que les utilisateurs, par l'intermédiaire de leurs nœuds, détiennent un réel pouvoir au sein de Bitcoin, leur permettant de s'opposer aux grandes institutions en cas de désaccord.

## Mineurs

<chapterId>dbb8264a-7434-57e4-9d1b-fbd1bae37fdf</chapterId>

:::video id=47c5a6f2-5b27-48b7-8656-a322cade9acc:::

**Les mineurs sécurisent le réseau et ajoutent des transactions aux blocs. Ils utilisent de l'électricité grâce à des machines ASIC pour résoudre la preuve de travail de Bitcoin.**

![Illustration : un lapin mineur devant un ordinateur portable face à un mur de machines de minage ASIC empilées.](assets/fr/054.webp)

### Explication de la preuve de travail

La "preuve de travail" (POW) est le mécanisme de consensus de sécurité du protocole Bitcoin. Il est à la base de tout et joue un rôle crucial dans la théorie des jeux de Bitcoin.

Pour expliquer son fonctionnement, imaginons une loterie universelle à laquelle tout le monde peut participer. L'objectif est de trouver un nombre spécifique qui permette au gagnant de signer un bloc valide et d'obtenir une récompense en bitcoins. Ce nombre est très simple à vérifier à l'aide de la fonction de hachage SHA-256, mais difficile à trouver : les participants (mineurs) essaieront des milliards et des milliards de possibilités, telles que 1, 52, 2648, 26874615, 15344854131318631, et ainsi de suite, jusqu'à ce qu'ils découvrent le bon.

Si le numéro choisi est correct : Jackpot ! Sinon, la recherche continue.

Pour optimiser le nombre de tentatives, ils utiliseront des machines spécifiques appelées ASIC, dont le seul rôle est de calculer des milliards de possibilités par seconde (la quantité totale de tentatives est appelée "[HashRate](https://planb.academy/resources/glossary/hashrate)"). Pour faire fonctionner ces machines, de grandes quantités d'électricité doivent être consommées. La preuve de travail (POW) transforme donc l'énergie en monnaie, connectant le monde réel et le monde numérique pour créer la première monnaie basée sur l'énergie.

Les machines fonctionnent en continu et, après une moyenne de 10 minutes, un gagnant émerge : ce participant a réussi à trouver le hachage correct qui se situe en dessous du seuil de difficulté. Le grand et unique gagnant signe alors le nouveau bloc du serveur d'horodatage et l'ajoute à la blockchain. Il reçoit ses récompenses et retourne tenter sa chance pour miner le bloc suivant. Ce processus est en cours depuis plus de seize ans, un gagnant confirmant les transactions Bitcoin toutes les 10 minutes tout en sécurisant les transactions passées, rendant ainsi la blockchain Bitcoin plus robuste et plus sûre.

Tous les 2016 blocs (environ toutes les deux semaines), **l'ajustement de difficulté** rééquilibre le jeu minier global en fonction du nombre de participants. Cet ajustement est nécessaire car le nombre de mineurs et leur puissance de calcul combinée peuvent varier considérablement au fil du temps. Pour maintenir le temps de bloc cible, le réseau ajuste le niveau de difficulté en fonction de la rapidité avec laquelle les 2016 derniers blocs ont été extraits. S'ils ont été extraits trop rapidement, la difficulté augmente, ce qui rend plus difficile la recherche du hachage correct. Au contraire, s'ils ont été extraits trop lentement, la difficulté diminue, ce qui rend la tâche plus facile.

![Schéma : le cycle d’ajustement de la difficulté : plus de mineurs trouvent les blocs plus vite, la difficulté monte, et les blocs ralentissent à un toutes les 10 minutes.](assets/fr/055.webp)

### L'exploitation minière est en constante évolution

Au fil des ans, les mineurs se sont équipés de matériel informatique de plus en plus performant afin de produire autant de hachages que possible par seconde (HashRate) tout en consommant le moins d'énergie possible et de la manière la plus rentable possible. Les premiers mineurs, comme Satoshi ou Hal Finney, utilisaient uniquement leur processeur, puis d'autres ont commencé à utiliser leur carte graphique. Aujourd'hui, les mineurs utilisent des ASIC (Application-Specific Integrated Circuit) : des machines conçues uniquement pour appliquer l'algorithme SHA256.

![Photos d’un mineur ASIC Bitmain S9 et d’une ferme de minage aux rangées d’étagères pleines de machines.](assets/fr/056.webp "Un mineur Bitmain S9 et une ferme de minage")

Le Hashrate du réseau Bitcoin représente le nombre de tentatives effectuées par seconde pour trouver le prochain bloc. Aujourd'hui, il a même dépassé les 800 EH/s, soit 800,000,000,000 milliards de tentatives par seconde ! Plus le hashrate global est élevé, plus il est difficile pour un acteur malveillant de monopoliser les ressources nécessaires pour obtenir la majorité de la puissance minière et dépenser ses fonds plus d'une fois (problème de la [double dépense](https://planb.academy/resources/glossary/double-spending-attack)). Il est donc économiquement plus viable de suivre les règles du protocole Bitcoin que d'agir contre elles.

![Graphique : le hashrate total de Bitcoin en forte hausse depuis 2016, à côté du prix de marché, jusqu’en 2025.](assets/fr/057.webp)

### Que trouve-t-on dans un bloc ?

L'en-tête du bloc contient plusieurs éléments tels que l'heure, l'objectif de difficulté, le hash du bloc précédent, la version utilisée et la racine de Merkle des transactions du bloc.

La transaction **[coinbase](https://planb.academy/resources/glossary/coinbase-transaction)** est toujours la première à être incluse dans le bloc : elle contient la récompense du mineur pour avoir effectué le travail du validateur. Viennent ensuite les transactions validées. Les mineurs choisiront d'insérer les transactions qui leur rapportent le plus, à savoir les transactions de petite taille avec un maximum de frais.

### Indemnisation des mineurs

Au départ, un mineur est rémunéré lorsqu'il trouve un bloc valide. Plus précisément, il est récompensé de deux manières :

- par le biais de la subvention (bitcoins nouvellement frappés) incluse dans le bloc ;
- par le biais de frais de transaction sur les transactions incluses dans le bloc.

Le montant de la subvention est défini par les règles du consensus et dépend de l'époque : **récompense de bloc = subvention de bloc + frais de transaction**.

En effet, pour les premiers blocs, la subvention de bloc était de 50 bitcoins. Tous les 210 000 blocs (environ tous les 4 ans), ce montant est divisé par deux. Aujourd'hui (en 2025), nous sommes dans la 5ème époque, ce qui signifie que la subvention est de 3,125 bitcoins. En résumé, il s'agit du mécanisme automatique qui libère de nouveaux bitcoins dans le système. La subvention diminue avec le temps, jusqu'à ce qu'elle atteigne la limite d'émission de 21 millions de bitcoins. Il y a déjà plus de 19,8 millions de bitcoins en circulation, soit plus de 94 %.

![Illustration : le mineur gagne la subvention de bloc plus les frais de transaction, tandis que la subvention diminue de moitié palier par palier.](assets/fr/058.webp)

La deuxième méthode de compensation est définie par le montant choisi par les utilisateurs pour les frais de transaction, qui montre l'urgence pour l'utilisateur de voir sa transaction incluse dans le bloc suivant. Comme les mineurs veulent maximiser leurs revenus, ils auront tendance à donner la priorité aux transactions dont les frais de transaction sont élevés.

![Graphique : plus le taux de frais en sat/vB est élevé, plus la transaction est confirmée vite, du bloc suivant à environ une semaine à 1 sat/vB.](assets/fr/059.webp)

Pour stabiliser leur modèle économique, qui repose sur les récompenses qu'ils reçoivent pour chaque bloc valide, les mineurs créent souvent des groupes par le biais de "[pools de minage](https://planb.academy/resources/glossary/pool-mining)", où ils mettent en commun leurs ressources informatiques.

### Pourquoi se donner la peine de faire tout cela ?

En résumé, l'innovation de Bitcoin est de proposer une solution au problème de la double dépense grâce à l'utilisation d'une blockchain basée sur la preuve de travail (proof of work) avec une difficulté flottante. Dans le monde numérique, la notion de propriété diffère de celle du monde physique. En effet, dans le monde numérique, tout peut être copié et collé, ce qui crée le risque d'utiliser plusieurs fois des actifs numériques de valeur. Des intermédiaires de confiance, tels que les banques, ont été créés pour résoudre ce problème technologique et s'assurer que lorsqu'un actif est transféré, il n'appartient plus à l'expéditeur.

Mais comment y parvenir sans intermédiaire de confiance ? Ce problème est bien décrit par le paradoxe des généraux byzantins, un problème de coordination de l'information dans un système où les différents acteurs ne sont pas dignes de confiance. Dans le problème des généraux byzantins, un groupe de généraux doit coordonner l'attaque d'une ville, mais certains d'entre eux peuvent être des traîtres qui tentent de perturber le plan. Le défi consiste pour les généraux loyaux à parvenir à un consensus sur l'attaque ou la retraite, malgré les messages potentiellement trompeurs des traîtres.

![Schéma du problème des généraux byzantins : les généraux qui attaquent ensemble gagnent, les traîtres qui rompent les rangs mènent à la défaite.](assets/fr/060.webp)

Le Bitcoin est donc une sorte de solution pour résoudre ce problème, ou du moins pour le contourner. Les "généraux" de Bitcoin, ou mineurs, produisent des blocs (d'informations) et les nœuds Bitcoin vérifient les transactions financières en utilisant les règles du consensus pour garantir l'authenticité des informations. L'asymétrie du coût énergétique entre la production et la vérification de l'information garantit la fiabilité de l'information, sans tiers de confiance.

Les mineurs sont les bâtisseurs de la sécurité du réseau Bitcoin. En dépensant de l'énergie pour produire des hachages, ils construisent un mur qui rend extrêmement coûteux pour un agent malveillant de réécrire l'historique des transactions, et cette désincitation économique dissuade les autres de se comporter de manière malhonnête.

Même dans le cas d'une attaque à 51 %, où un agent posséderait plus de la moitié du hashrate, le réseau resterait sûr car l'attaquant doit dépenser autant d'énergie que tous les mineurs réunis pour tenter de modifier la blockchain. C'est ce mécanisme de preuve de travail, gourmand en énergie, qui garantit la sécurité du réseau.

### En résumé

La théorie des jeux appliquée à Bitcoin élimine les mineurs malhonnêtes, qui utilisent des machines ASIC pour miner et reçoivent une récompense en cas de succès. En outre, ils rejoignent souvent des pools de minage pour partager leur puissance de calcul et recevoir des récompenses plus modestes mais plus régulières. Bien que le minage de Bitcoin entraîne des coûts énergétiques élevés, il est crucial pour le fonctionnement et la sécurité du réseau Bitcoin. Le mécanisme de preuve de travail et la technologie de la blockchain permettent de résoudre le problème de la double dépense et de garantir l'intégrité des informations sans dépendre d'un tiers de confiance. Bien que la production d'informations nécessite une dépense d'énergie importante, la vérification de ces informations a un coût négligeable. Cette asymétrie renforce la sécurité du réseau et rend économiquement plus viable le fait d'adhérer aux règles du consensus plutôt que d'essayer de les enfreindre.

Si vous souhaitez approfondir le sujet spécifique du minage de Bitcoin, vous pouvez consulter notre cours MIN 101. Vous y trouverez une explication théorique détaillée du principe de la preuve de travail et de son fonctionnement, ainsi que l’ensemble des concepts qui y sont associés.

https://planb.academy/courses/d1ce86d9-c983-49bc-92b3-e3c5269f239e

Je vous conseille également de découvrir ce cours pratique, plus avancé, dans lequel nous vous expliquons comment transformer un ASIC en système de chauffage domestique DIY, afin de valoriser la chaleur produite par le minage et gagner vos premiers satoshis !

https://planb.academy/courses/ce272232-0d97-4482-884a-0f77a2ebc036

## Bitcoin et écologie

<chapterId>4b227ae6-443a-5739-b443-60b7931130d9</chapterId>

:::video id=e542ca95-15ee-4bcf-b7b4-2bdf68d3336a:::

Dans la section précédente, nous avons compris que la sécurité du protocole Bitcoin repose sur une forte consommation d'énergie pour produire un registre public des transactions sans tiers de confiance. Dans les médias grand public, le coût global de l'énergie est souvent comparé à la consommation d'électricité d'un petit pays. Mais cette comparaison a-t-elle un sens ? Est-il pertinent de comprendre les raisons de ces coûts ?

### Les coûts énergétiques de Bitcoin

Tout d'abord, évaluons qualitativement le coût environnemental de l'exploitation minière. Un mineur doit disposer d'une machine comme un ASIC et d'une source d'énergie sous forme d'électricité pour alimenter ces machines. Les ASIC sont principalement fabriqués en aluminium et peuvent être recyclés ou réutilisés à d'autres fins (comme le montre le projet Attakaï décrit dans notre cours MIN201, qui transforme un Antminer S9 en chauffage d'appoint). La principale préoccupation est donc la consommation d'énergie.

![Photo d’un mineur S9, transformé en chauffage domestique, sur une table ensoleillée entre des plantes d’intérieur.](assets/fr/061.webp "Un mineur S9 transformé en chauffage domestique : le projet Attakaï de DécouvreBitcoin")

La consommation d'électricité représente la quasi-totalité des coûts pour un mineur. Ils sont donc encouragés à trouver une source d'électricité bon marché, de sorte qu'ils peuvent se rendre dans des endroits où des centrales électriques sont installées mais ne sont pas encore connectées au réseau électrique du territoire. Dans ce cas, les mineurs agissent comme un acheteur de dernier recours, permettant aux centrales électriques d'obtenir un financement avant même d'être connectées au réseau électrique. Lorsqu'elles seront connectées, la demande d'électricité augmentera, ce qui fera monter le prix et rendra moins rentable pour les mineurs l'obtention d'électricité dans ces endroits. Comme les machines peuvent être facilement déplacées, les mineurs décideront alors de prendre leur installation et de s'installer plus loin, là où la demande est faible et le prix aussi, le plus souvent dans des zones où ils peuvent obtenir de l'énergie à partir de centrales électriques vertes.

### Un débat sans fin

Ainsi, le débat sur l'impact écologique de Bitcoin est souvent mal orienté, principalement en raison d'une compréhension insuffisante de son utilité. Le Bitcoin ne peut pas être évalué simplement en termes de coûts énergétiques par transaction, car les mineurs sécurisent à la fois le réseau actuel et le réseau historique, et les transactions sont groupées et pas toutes équivalentes. De plus, l'impact du Lightning Network n'est même pas pris en compte. Ceux qui prétendent que le Bitcoin consomme trop d'énergie peuvent avoir des motivations politiques ou chercher à vendre leur propre solution de blockchain. Le prétexte écologique est souvent utilisé pour justifier l'interdiction de Bitcoin.

Il est important de souligner que Bitcoin, en tant qu'invention révolutionnaire, permet aux personnes vivant sous l'oppression financière ou sous des régimes dictatoriaux de lutter pour leur liberté. En dernier recours, Bitcoin offre une voie vers l'indépendance financière en contournant la censure et les restrictions bancaires. Plus qu'une simple monnaie, le Bitcoin est une forme de communication et un symbole de liberté, et l'énergie dépensée par les mineurs joue un rôle crucial dans la défense de cette liberté, permettant de s'émanciper d'un système financier dominé par la dette et la création monétaire excessive des banques centrales.

![Dessin : une planche à billets crache des billets et un lapin se réjouit de cet argent gratuit.](assets/fr/062.webp)

![Dessin : les billets de la planche s’empilent et le lapin commence à s’inquiéter, se demandant d’où vient tout cet argent.](assets/fr/063.webp)

![Dessin : les billets de la planche inondent maintenant toute la scène et le lapin crie que c’est de la folie.](assets/fr/064.webp)

Pour ceux qui vivent dans des pays où les taux d'inflation sont élevés, le Bitcoin est une question de survie. Il permet de survivre dans des situations financières précaires. En outre, Bitcoin offre un système financier plus équitable et impartial, permettant à des milliards de personnes dans le monde d'accéder à des ressources financières. Dans cette perspective, la consommation d'énergie est-elle justifiée ?

### Le Bitcoin pourrait être un atout pour l'environnement

Enfin, il est essentiel de discuter des conséquences économiques et environnementales de l'adoption de Bitcoin.

Si on le compare au système financier actuel, ce dernier, en raison de son encouragement à la surconsommation et à l'endettement, pose de sérieux problèmes. Des facteurs tels que l'accès facile au crédit, l'émission monétaire par les banques et la pratique des réserves fractionnaires contribuent au surendettement et, par conséquent, à la surconsommation.

![Dessin d’une main sortant d’un tas de réfrigérateurs, cuisinières et appareils jetés, une image de la surconsommation.](assets/fr/065.webp)

Il est nécessaire de réformer le système monétaire afin de refléter la rareté de nos ressources par la rareté de notre monnaie. Cela encouragera une consommation plus responsable et une vision à long terme. À l'inverse, l'inflation, en encourageant la consommation et l'investissement, a un impact négatif à long terme sur l'environnement.

Le système financier actuel s'aligne sur les idées de l'économie keynésienne qui, contrairement à l'économie autrichienne, ne prend pas en compte les aspects temporels et dynamiques des situations et des ressources. En d'autres termes, une monnaie illimitée ne peut pas représenter efficacement les ressources limitées de notre planète.

![Photo d’une fresque de rue parisienne : une fleur bitcoin pousse sur des tombes marquées des symboles de la livre, du dollar, du yen et de l’euro.](assets/fr/066.webp "Art urbain à Paris")

D'autre part, les hommes politiques ont généralement une vision à court terme et ont besoin de la croissance économique pour être réélus, ils ne sont donc pas en mesure de résoudre les problèmes écologiques à long terme. À l'inverse, l'adoption d'une monnaie saine comme le bitcoin est une alternative potentielle qui pourrait permettre aux gens de s'émanciper économiquement.

Ils ne savent pas que Bitcoin encourage l'utilisation d'énergies vertes. Par exemple, les flammes allumées sur les sites de puits de pétrole pour brûler le méthane et diminuer la pollution peuvent être éteintes par les mineurs de Bitcoin, car le méthane peut être converti en électricité pour alimenter les machines de minage, ce qui est bénéfique pour l'environnement.

**Suivez l'une des maximes de Bitcoin : Ne faites pas confiance, vérifiez par vous-même !**

### Bref résumé des caractéristiques techniques de Bitcoin

:::video id=d8bc6755-4327-4636-b80c-45517c808e28:::

Satoshi Nakamoto a publié le protocole Bitcoin en janvier 2009, qui a depuis évolué grâce à une communauté croissante de développeurs, de mineurs et d'utilisateurs de nœuds Bitcoin. En conservant leur propre copie de la blockchain Bitcoin, un registre public de toutes les transactions Bitcoin, ces nœuds peuvent garantir la validité des transactions conformément aux règles de consensus de Bitcoin. Ils veillent notamment à ce que les mineurs produisent des blocs valides, qui contiennent des milliers de transactions en attente.

En moyenne, un bloc est créé toutes les 10 minutes, et le mineur qui trouve un hachage valide pour le bloc suivant est récompensé par le protocole avec un montant défini par les règles de consensus, ainsi qu'avec les frais de transaction de toutes les transactions incluses dans le bloc valide. Le résultat de l'algorithme de hachage (SHA256) pour une entrée donnée étant considéré comme imprévisible, le processus d'extraction consiste à construire de nombreux blocs candidats et à tester si leur hachage est valide ou non. Cependant, pour garantir que le temps moyen entre deux blocs reste constant (~10 minutes) quel que soit le nombre de mineurs et leur puissance de calcul, la difficulté de trouver un hachage valide s'ajuste tous les 2016 blocs, soit environ toutes les 2 semaines. Au fil du temps, les mineurs ont développé des machines SHA256 spécialisées, appelées ASICS, afin d'augmenter le taux de hachage par joule, c'est-à-dire le nombre de tentatives par seconde et par énergie consommée.

Pour que leur activité soit la plus rentable possible, les mineurs doivent se procurer l'électricité la moins chère possible, qui se trouve souvent dans des endroits reculés, au sein de centrales électriques qui ne sont pas encore connectées au réseau. Le mineur agit alors comme un acheteur en dernier ressort et, dès que le prix de l'électricité augmente en raison d'une hausse de la demande, le mineur aura tendance à délocaliser son activité.

Ainsi, le protocole Bitcoin est un système monétaire incensurable et imparable car chaque composant du protocole est distribué géographiquement à travers le monde. Par exemple, il y a plus de 40 000 nœuds Bitcoin sur tous les continents. Les règles de consensus de Bitcoin sont telles qu'il est économiquement plus rentable de les suivre que d'essayer de les enfreindre, et qu'aucune confiance n'est donc nécessaire entre les acteurs. Le Bitcoin n'a pas de leader et ne peut pas être arrêté. Même s'il est possible de réguler les plateformes d'échange pour limiter Bitcoin, cette approche n'a qu'un impact marginal sur le système. En résumé, aucun juge ou État ne peut censurer ou arrêter Bitcoin.

# Comment obtenir des bitcoins ?

<partId>517e1bb7-f032-51a0-930a-a91fe5148d3f</partId>

## Bitcoin ne dort jamais !

<chapterId>d5e35e41-ea26-5478-8eb9-07daf9dff508</chapterId>

:::video id=0ab6e636-64ee-4f22-8208-7b3277bb7d5e:::

Le cours du bitcoin est souvent caractérisé par une importante volatilité. Sa valeur peut fluctuer considérablement en fonction des variations du marché ou des phases haussières et baissières, comme tout autre marché financier.

![Dessin d’une foule de traders passant d’un « Vendre ? » hésitant à la vente panique, puis à une ruée frénétique à l’achat.](assets/fr/067.webp)

Pour simplifier, les humains ont tendance à tout acheter en même temps et à tout vendre en même temps. **Le bitcoin n'échappe pas à la nature humaine.**

### Comprendre les vagues d'adoption

Le développement et l'évolution de Bitcoin sont largement liés aux différents groupes d'acteurs qui ont progressivement intégré son écosystème.

![Graphique : le prix BTC/USD de 2017 à 2024, avec des pics et des chutes brusques, jusqu’à environ 100 000 dollars.](assets/fr/068.webp)

- Les croyants 

Les premiers utilisateurs de bitcoin étaient principalement des technophiles, des cypherpunks, des libertaires et des amateurs d'or. Ces groupes ont été attirés par le bitcoin en raison de sa valeur en tant qu'argent électronique sans confiance, de sa résistance à la censure et de sa politique monétaire transparente et immuable.

- Le dark web et les criminels

Ensuite, l'utilisation de Bitcoin s'est étendue aux places de marché du dark web comme Silk Road, en grande partie en raison de sa nature incontrôlable et pseudonyme, qui a également attiré des individus au-delà de cette plateforme, y compris certaines personnes impliquées dans des activités criminelles. Toutefois, il est important de souligner que c'est l'application d'un outil, et non l'outil lui-même, qui détermine la légalité. L'utilisation illégale de Bitcoin ne fait pas intrinsèquement de quelqu'un un criminel ; ce sont plutôt les actions spécifiques qui peuvent être qualifiées d'illégales. Par exemple, l'utilisation de Bitcoin pour acheter certaines drogues peut être légale ou illégale en fonction des réglementations régissant le territoire où la transaction a lieu.

- La frénésie des ICO et l'arrivée du grand public

L'année 2017 a été marquée par une bulle spéculative importante dans le monde des crypto-monnaies, notamment avec le lancement de milliers d'Initial Coin Offerings (ICO). Cependant, beaucoup de ces nouvelles crypto-monnaies n'avaient pas de développement concret ou d'utilité, et ont rapidement disparu. Cette bulle de 2017 a été suivie d'une forte correction en 2018-2019.

- La bulle des NFT et DeFi

Puis en 2020, le marché a connu une nouvelle bulle spéculative qui a fait grimper le prix du bitcoin au-dessus de 60 000 dollars. Cette bulle était différente des précédentes en raison de la plus grande diversification des investisseurs, y compris des institutions financières et des grandes entreprises. Cependant, comme pour les bulles précédentes, des corrections importantes ont tendance à suivre une fois que l'euphorie initiale s'estompe.

### Bitcoin et volatilité

Sur la base des cycles passés, il semble que la périodicité des cycles économiques du bitcoin soit équivalente à la durée entre deux [halvings](https://planb.academy/resources/glossary/halving), peut-être parce que l'événement du halving agit comme un déclencheur en réduisant de moitié l'émission de nouveaux bitcoins.

Ces fluctuations importantes ont valu au bitcoin la réputation d'être un actif très volatil, entraînant souvent des pertes substantielles pour ses utilisateurs. Bien que le cours puisse chuter de 10 %, 20 % ou même 50 % en quelques jours, il est important de comprendre que le protocole Bitcoin lui-même n'est pas affecté par les variations de cours.

Cette volatilité importante est aujourd'hui pleinement acceptée par les acteurs du bitcoin et peut être atténuée par plusieurs solutions telles que des couvertures financières (stablecoins), une forte conviction à long terme (hodling), ou tout simplement éviter le risque d'investir 100% de ses fonds dans le bitcoin sans une compréhension solide. Il est donc essentiel de comprendre pourquoi le prix du bitcoin fluctue autant pour progresser dans ce secteur, car ce sont en fin de compte les mouvements et les cycles de prix qui contribuent à tempérer et à réguler le marché dans une certaine mesure. Toutefois, il est fondamental de noter qu'au fur et à mesure que le Bitcoin se développe et mûrit, la volatilité perd de son impact.

![Graphique : la volatilité sur 60 jours du BTC/USD, bien au-dessus de l’or et de l’EUR/USD, en baisse progressive de 2011 à 2025.](assets/fr/069.webp)

Bien que la paire btc/dollar fluctue à court terme, le bitcoin, du fait de sa quantité limitée à 21 millions de bitcoins et de son processus de division par deux (division par deux de la création monétaire tous les 4 ans en moyenne), suit une tendance générale à la hausse de manière quasi-mécanique. Bien entendu, comme tout actif financier, le bitcoin est soumis à des cycles économiques comprenant des périodes d'euphorie, des bulles spéculatives et des corrections. Ce phénomène est assez courant dans les technologies émergentes, où le marché n'est pas toujours rationnel ou efficace.

### Un marché unique

Ces cycles de bulles spéculatives sont tout à fait uniques au monde, car il est rare qu'un seul actif connaisse une telle série de bulles successives. Ce phénomène s'explique par le fait que le bitcoin n'est pas une simple bulle destinée à éclater. Il s'agit plutôt d'une monnaie activement utilisée dans le monde entier. Le protocole Bitcoin se distingue par sa capacité à fonctionner à l'échelle mondiale, 24 heures sur 24 et 7 jours sur 7, ce qui pose des défis importants aux autorités financières qui tentent de le réglementer.

![Illustration : deux groupes de lapins crient acheter et vendre en de nombreuses langues, un marché qui tourne dans le monde entier.](assets/fr/070.webp)

Aujourd'hui, le bitcoin continue de survivre et de se développer en s'intégrant de plus en plus dans le marché traditionnel. L'introduction des ETF bitcoin, une réglementation plus claire et l'amélioration des outils d'acquisition et de stockage contribuent à cette dynamique positive. Le bitcoin a une fois de plus survécu à sa bulle spéculative, alors peut-être que ce n'est pas seulement de l'air chaud après tout !

![BD de Stonetoss : un sceptique répète que c’est une bulle tandis que la bulle bitcoin grandit, de la bulle de savon à un dôme dont il reste exclu.](assets/fr/071.webp)



## Obtenir des bitcoins en travaillant

<chapterId>be2d83be-406f-582c-83ca-6aa905ff7b04</chapterId>

:::video id=b77b3938-060e-4011-89bb-b69a2e6be709:::

### Une économie parallèle se développe

Le bitcoin peut être considéré comme l'outil permettant de créer une économie parallèle aux monnaies fiduciaires, car il est possible de vendre des biens ou des services et d'être payé en bitcoins. Les transactions peuvent être effectuées directement en bitcoins, sans passer par une plateforme d'échange, mais simplement en allant d'un portefeuille Bitcoin à un autre.

L'économie du Bitcoin existe et se développe dans certaines régions du monde, comme au Salvador, où le bitcoin est devenu une monnaie légale en 2021. Malheureusement, en janvier 2025, l'assemblée a adopté une nouvelle loi qui a retiré au bitcoin son titre de "monnaie légale", prétendument après avoir subi des pressions du Fonds monétaire international. Selon la nouvelle loi, les gens ne sont plus obligés d'accepter le bitcoin dans leurs entreprises et ne peuvent plus payer leurs impôts avec. L'acceptation reste volontaire.

Néanmoins, au Salvador et dans d'autres parties du monde, de plus en plus d'individus, d'entreprises et d'organisations acceptent le bitcoin comme moyen de paiement pour leurs produits ou services.

![btc-map-video](https://youtu.be/2-fEEC9_YT8)

*Source : [Wicked Smart Bitcoin](https://wickedsmartbitcoin.com)*

Par ailleurs, un projet open-source et collaboratif a été lancé, [BTCMap](https://btcmap.org/map#2/21.28937/5.46680), pour faciliter l'utilisation de Bitcoin dans les transactions quotidiennes. Cette plateforme recense tous les commerçants qui acceptent le bitcoin, ainsi que les différentes communautés Bitcoin à travers le monde, vous pouvez donc visiter leur site pour découvrir l'écosystème Bitcoin autour de vous. Ainsi, malgré les difficultés et les hésitations, il existe des initiatives comme BTCMap qui contribuent à rendre l'économie Bitcoin plus accessible et plus pratique pour tous.

### Pourquoi devrions-nous accepter le bitcoin au lieu de l'acheter ?

Pour obtenir des bitcoins, vous pouvez les acheter sur des plateformes régulées par des organismes tels que l'AMF (Autorité des Marchés Financiers) en France, ou le FinCEN (Financial Crimes Enforcement Network) aux Etats-Unis, mais cette solution implique la traçabilité de vos transactions. Une autre méthode pour obtenir des bitcoins est de les accepter comme moyen de paiement pour les produits ou services que vous proposez. Vous pouvez ainsi acquérir des bitcoins par votre travail sans vous préoccuper en permanence du cours du bitcoin.

En outre, l'acceptation de Bitcoin en tant que marchand présente plusieurs avantages, notamment la résistance à la censure, la réduction des frais de transaction, l'efficacité accrue, la protection contre l'inflation, ainsi que la liberté et la souveraineté financières.

![Schéma : une économie circulaire en BTC reliant dons, entrepreneurs, salariés et commerçants.](assets/fr/073.webp)

### Comment procéder ?

Pour accepter le bitcoin, il est nécessaire d'étudier les différentes solutions disponibles et de choisir celle qui convient le mieux à votre entreprise. Il n'existe pas de solution parfaite et plusieurs facteurs doivent être pris en compte pour faire votre choix, tels que le volume de transactions attendu, le budget alloué et le type d'entreprise (en ligne ou physique).

Nous aborderons ce sujet en détail dans un autre cours, mais pour rester simple, nous pouvons considérer plusieurs catégories d'entreprises et donc les solutions qui s'y rapportent.

- Une solution simple en ligne : OpenNode

https://planb.academy/tutorials/business/point-of-sale/open-node-e69a0c1c-47f7-4932-8494-e6f26c3c9784

- Solution pour les commerçants amateurs : sattle.me (anciennement Swiss Bitcoin Pay)

https://planb.academy/tutorials/business/point-of-sale/swiss-bitcoin-pay-2-a78b057e-ed11-47ac-860c-71019fcb451a

- Solution pour les grandes structures ou les bitcoiners passionnés : Serveur BTCpay (les serveurs auto-hébergés sont des cibles fréquentes : gardez le vôtre sécurisé et à jour, ou faites appel à un hébergeur de confiance)

Pour approfondir ce sujet, je vous recommande notre formation BIZ101 ! Découvrez comment intégrer efficacement le bitcoin dans votre trésorerie d'entreprise, accepter le bitcoin comme moyen de paiement selon le profil de votre organisation et comprendre les exigences fiscales et comptables associées :

https://planb.academy/courses/a804c4b6-9ff5-4a29-a530-7d2f5d04bb7a

## Épargner avec Bitcoin

<chapterId>1d9570c6-5b63-51a6-b87c-7bdb0fc4aa87</chapterId>

:::video id=458a9e82-3964-4960-b295-28a95c05f079:::

### Un avertissement avant de commencer !

Le bitcoin est devenu un actif financier majeur, principalement en raison de son offre limitée et de sa demande croissante. Cependant, l'achat de bitcoins comporte des risques qui nécessitent une attention particulière. Il est donc recommandé d'effectuer ses propres recherches et de se renseigner sur le sujet afin de se familiariser avec la technologie avant d'investir des fonds.

- N'investissez que ce que vous pouvez vous permettre de perdre.
- Le bitcoin est un actif financier très volatil, dont le cours peut tomber à 0.
- Les performances passées ne sont pas un indicateur fiable des performances futures.
- Contactez votre conseiller financier si nécessaire.

**Le Réseau Plan ₿ ne fournit pas de conseils en matière d'investissement et rien de ce qui est dit ici ne doit être considéré comme tel.**

### Mini liste de contrôle avant de franchir le pas

Avant de vous lancer dans l'achat de bitcoins, assurez-vous d'avoir :

- Un portefeuille sécurisé.
- Une bonne compréhension de Bitcoin.
- Un plan d'épargne à suivre.
- Une vision à long terme.

Si le sujet n'est toujours pas clair, sachez que le cours BTC102 vous guidera dans la sécurisation et l'acquisition de vos premiers bitcoins. Nous ne ferons ici qu'effleurer le sujet.

Concrètement, il y a deux questions à se poser :

- Faut-il adopter une stratégie d'acquisition progressive ou d'un seul coup ?
- Faut-il utiliser une plateforme réglementée ou non réglementée ?

### Stratégies d'acquisition

- Achat programmé (DCA)

Une stratégie graduelle implique des achats récurrents, c'est-à-dire l'achat de petites quantités de bitcoins à intervalles réguliers. Cette méthode permet de lisser le cours dans le temps et d'augmenter continuellement la quantité de bitcoins possédés. C'est une solution idéale pour l'épargne à long terme, qui permet d'éviter les inquiétudes liées à la volatilité du cours du bitcoin. Une fois le système mis en place, vous n'avez plus qu'à l'oublier pour voir votre investissement fructifier.

![Illustration : un lapin sur une échelle empile des bitcoins colonne par colonne, épargnant un peu à la fois grâce au DCA.](assets/fr/074.webp)

**Attention aux UTXO** : N'oubliez pas de consolider vos UTXO dans vos portefeuilles de temps en temps. Cette pratique est essentielle pour gérer efficacement vos bitcoins et éviter les frais inutiles lors des transactions.

Un [UTXO](https://planb.academy/resources/glossary/utxo#:~:text=utxo) (Unspent Transaction Output) est une sortie d'une transaction qui n'a pas encore été dépensée, ce qui signifie qu'elle n'a pas été utilisée comme entrée pour une nouvelle transaction. La consolidation des UTXO consiste à combiner plusieurs petits UTXO en un plus grand, afin de réduire le "poids" de la transaction et ainsi de payer des frais moins élevés.

- Achat spontané

L'achat spontané, qui permet de se familiariser immédiatement avec le bitcoin, peut être une solution "tout-en-un". Qu'il s'agisse d'acheter pendant un krach ou de profiter d'un bonus, la décision vous appartient. Il vous faudra prendre votre courage à deux mains et appuyer sur le bouton d'achat.

Dans ce cas, vous devez être prudent et contrôler vos émotions, car le prix du bitcoin peut être très volatile. En fait, le FOMO (Fear of Missing Out) et le FUD (Fear, Uncertainty, Doubt) sont vos pires ennemis ! N'oubliez pas de rester calme et de suivre la stratégie que vous avez établie à l'avance, afin d'éviter toute prise de décision impulsive et potentiellement dangereuse.

### À qui devons-nous acheter nos bitcoins ?

Il existe plusieurs façons d'acquérir des bitcoins, chacune étant soumise à sa propre réglementation, qui peut varier d'une juridiction à l'autre. Certaines plateformes exigent une identification pour vérification ([KYC](https://planb.academy/resources/glossary/kyc-know-your-customer)), d'autres non. Il est donc essentiel de comprendre les réglementations associées à chaque plateforme.

- Plates-formes DCA

Comme nous l'avons présenté ci-dessus, une méthode courante pour accumuler des bitcoins est le [Dollar Cost Averaging (DCA)](https://planb.academy/resources/glossary/dollar-cost-averaging-dca), qui consiste à acheter régulièrement de petites quantités. Plusieurs plateformes proposent ce service, comme Bull Bitcoin ou Relai, et d'autres listées sur notre [page dédiée](https://planb.academy/tutorials/exchange). Outre la simplicité de la mise en place d'un DCA, les retraits vers votre portefeuille sont généralement automatiques, ce qui signifie que vous gardez toujours le contrôle de vos actifs.

Aujourd'hui, presque toutes les solutions de DCA sont relativement efficaces et ont des frais presque similaires, de sorte que le choix dépendra davantage de la disponibilité dans votre pays.

- Plateformes de courtage

Pour les investissements à grande échelle, les plateformes réglementées et reconnues telles que Kraken ou Bitfinex sont recommandées. Elles offrent un environnement sûr et sécurisé pour les transactions à haut volume.

Leur utilisation est simple et accessible à tous :

1. Ouvrir un compte KYC

2. Virement de fonds sur votre compte

3. Acheter des bitcoins

4. Retirer des bitcoins vers votre portefeuille

![Schéma de l’achat sur une plateforme régulée : envoyer des dollars de la banque à l’exchange, acheter du bitcoin, le retirer vers son propre portefeuille.](assets/fr/075.webp)

Après l'achat, il est conseillé de retirer immédiatement les bitcoins des plateformes d'échange afin de minimiser les risques de piratage et de blocage des fonds. Attention, les frais de retrait peuvent être élevés, parfois jusqu'à 25 euros selon les plateformes.

**La réglementation relative à la connaissance du client (KYC) exige des utilisateurs qu'ils s'identifient afin de lutter contre le financement du terrorisme, l'évasion fiscale et le blanchiment d'argent.**

Il est essentiel de reconnaître que le KYC est un sujet de discussion important dans l'industrie du Bitcoin. Alors que de nombreuses personnes débattent de son efficacité, il y a de nombreuses préoccupations qui y sont associées. Dans de nombreux programmes de formation et contenus de notre académie, nous conseillons aux utilisateurs avancés d'éviter les plateformes qui exigent un KYC, car il existe souvent des alternatives plus respectueuses de la vie privée.

### Solutions non-KYC


En outre, il existe plusieurs [places de marché](https://planb.academy/tutorials/exchange) où l'on peut acheter et vendre des bitcoins dans le cadre d'un échange de pair à pair. D'une manière générale, vous pouvez prendre en compte les éléments suivants :

- DAB Bitcoin
- Rencontres physiques avec d'autres passionnés de bitcoins
- Plateformes illégales et non réglementées
- Solutions de mise en relation pair-à-pair, comme Bisq 2 ou RoboSats
- Les néobanques opérant dans des pays favorables au bitcoin

![Illustration : deux lapins échangent directement bitcoin contre dollars, un échange de pair à pair sans plateforme.](assets/fr/076.webp)

Enfin, il est important de noter que les obligations fiscales peuvent varier en fonction de la juridiction. Nous vous encourageons donc vivement à consulter les réglementations en vigueur dans votre pays avant d'entreprendre toute action susceptible de vous exposer à un risque.

Si vous souhaitez approfondir vos connaissances sur les stratégies d’achat, d’utilisation et de sécurisation de vos bitcoins, je vous recommande vivement de suivre le cours **BTC 102** à la suite de celui-ci. Vous y découvrirez notamment des recommandations d’outils adaptés à votre profil, à vos besoins et à vos objectifs personnels :

https://planb.academy/courses/f3e3843d-1a1d-450c-96d6-d7232158b81f

## Hyper-bitcoinisation

<chapterId>b7275d31-3b60-5fb7-b9f5-030097010553</chapterId>

:::video id=c0962e15-72fd-4072-b2e0-587e89ba1e61:::

### La course effrénée ne fait que commencer !

Comme toute nouvelle technologie, l'adoption de Bitcoin suit une courbe en S, illustrant la progression des premiers utilisateurs vers une acceptation plus large. Nous avons dépassé l'ère des premiers adeptes et les indicateurs suggèrent une démocratisation potentielle de Bitcoin. Après tout, il s'agit d'une technologie virale qui ne peut pas être facilement arrêtée. D'une part, le Salvador a pris l'initiative audacieuse d'adopter pleinement le bitcoin comme monnaie légale. D'un autre côté, d'autres pays ont réagi en l'interdisant et en criminalisant son utilisation, ce qui montre que l'adoption de Bitcoin est complexe et soumise à l'influence de facteurs culturels, historiques et nationaux.

![Graphique : l’adoption de Bitcoin en courbe en S, des cypherpunks et premiers adoptants au décollage, puis l’hyperbitcoinisation et un standard Bitcoin.](assets/fr/077.webp)

L'essor du Bitcoin oblige les entreprises, les universités, les régulateurs et les particuliers à prendre en compte cette nouvelle technologie. Il faut créer de nouveaux outils, adapter les services et continuer à innover pour assurer leur survie. Ce contexte soulève de nombreuses questions liées à différents domaines, notamment la cryptographie, la théorie des jeux, l'économie et la politique monétaire, l'informatique, la philosophie, l'énergie, les lois et la réglementation. En bref, Bitcoin est un sujet multidisciplinaire.

![Illustration : un bitcoin au centre des domaines qu’il touche : minage, cryptographie, informatique, monnaie et or, et banque.](assets/fr/078.webp)

### Le bitcoin est une valeur de 0 à 1

Au final, nous vous invitons à réfléchir à cette nouvelle révolution monétaire. Il y a tellement de choses à explorer avec le Bitcoin qu'il est compliqué de tout assimiler en même temps. Prenez votre temps, le Bitcoin ne va pas disparaître. Au contraire, la révolution ne fait que commencer. Nous croyons que nous sommes capables de créer le monde que nous voulons confier à nos enfants : un monde où la souveraineté humaine est un droit, où la vie privée est respectée par défaut, et où l'argent n'est pas manipulé. Nous espérons qu'ensemble, nous y parviendrons.

![Puzzle des protocoles d’Internet (TCP, IP, HTTP, DNS, TLS…) où Bitcoin s’insère comme la pièce manquante, le protocole monétaire.](assets/fr/079.webp)

Si vous souhaitez approfondir vos connaissances sur Bitcoin, c'est le bon moment : un grand nombre d'auteurs, de penseurs et d'essayistes ont créé des contenus pédagogiques sur Bitcoin. Depuis quelques années, nous répertorions et classons ces travaux afin d'offrir une [bibliothèque de ressources](https://planb.academy/resources) aux plus curieux d'entre vous. Dans cette section, vous trouverez les meilleurs podcasts, sites web, articles, tutoriels, livres et autres contenus.

> "Je pense qu'Internet sera l'un des principaux facteurs de réduction du rôle de l'État. La seule chose qui manque, mais qui sera bientôt développée, c'est une monnaie électronique fiable - une méthode par laquelle, sur Internet, vous pouvez transférer des fonds de A à B sans que A ne connaisse B ou que B ne connaisse A." - Prédiction de Milton Friedman en 1999

# L'avenir de Bitcoin

<partId>899fd35e-39e6-5a25-a73e-6fed6e725094</partId>

## Le réseau Lightning : payer en bitcoins rapidement, avec de faibles frais

<chapterId>b403f1e4-f1ff-572b-a242-9b58cb3736d0</chapterId>

:::video id=b7bd9400-a718-4f4d-aa29-31551ad4113f:::

:::video id=9000360e-8219-4b82-8f7e-d62ce923bfc3:::

Maintenant que vous connaissez les bases du protocole Bitcoin, nous allons introduire le principal réseau de paiement construit au-dessus de Bitcoin : le Lightning Network (souvent abrégé "LN"). Son objectif est simple : permettre des paiements en BTC à finalité quasi instantanée, sans saturer la blockchain, et avec des frais généralement très faibles.

### La blockchain ne peut pas tout faire

La blockchain Bitcoin est conçue pour être vérifiable par le plus grand nombre, sans autorisation, et sans confiance. Cette exigence implique des limites structurelles : la blockchain ne peut pas traiter une quantité illimitée de transactions, car les blocs doivent rester raisonnables à télécharger, stocker et vérifier par des nœuds indépendants, sans avoir à investir dans du matériel trop couteux. C’est le compromis souvent résumé par le trilemme : décentralisation, sécurité, évolutivité. Un système basé sur une blockchain ne peut pas maximiser ces trois propriétés en même temps. Bitcoin privilégie la décentralisation et la sécurité, ce qui limite naturellement le débit de transactions [onchain](https://planb.academy/resources/glossary/onchain) possibles.


![Schéma du trilemme : décentralisation, sécurité et scalabilité tirent les unes contre les autres.](assets/fr/081.webp)

Sur Bitcoin, les développeurs ont fait des choix assumés afin de privilégier cela. D’une part, la taille des blocs limitée à 1 MB et le temps moyen de 10 minutes entre deux blocs permettent d’exécuter un nœud Bitcoin à faible coût, ce qui favorise la décentralisation du réseau. D’autre part, la production des blocs par preuve de travail rend toute tentative de fraude extrêmement coûteuse, tout en facilitant la vérification par les nœuds et en renforçant la sécurité globale du protocole.  

Ces choix impliquent toutefois une contrainte importante : le nombre de transactions pouvant être incluses dans chaque bloc est limité. Cela correspond à seulement quelques transactions par seconde. Ce chiffre est dérisoire comparé aux capacités de systèmes de paiement centralisés comme VISA (qui dispose d'une capacité maximale théorique d'environ 65 000 transactions par seconde), mais cette limitation est le prix à payer pour permettre des transactions sans censure et sans tiers de confiance.

Concrètement, cela signifie 2 choses très importantes pour l’usage quotidien de Bitcoin :
* quand la demande d’espace de bloc augmente, les frais onchain peuvent monter très haut ;
* les paiements onchain nécessitent des confirmations, ce qui n’est pas toujours adapté aux achats du quotidien.

Le Lightning Network est justement une réponse à ces problématiques. L'idée de Lightning s’inscrit dans une approche en couches : Bitcoin reste la couche de base (la couche de règlement, robuste et très sécurisée), tandis que Lightning sert de couche de paiement rapide au-dessus.

![Schéma : un canal Lightning s’ouvre par une transaction onchain, Alice et Bob échangent offchain, puis le canal se ferme onchain.](assets/fr/080.webp)

### Des canaux de paiement ancrés sur Bitcoin

Lightning repose sur des [canaux de paiement](https://planb.academy/resources/glossary/payment-channel) bidirectionnels. Un canal, c’est une relation technique entre deux participants, qui leur permet d’échanger des [sats](https://planb.academy/resources/glossary/satoshi-sat) [offchain](https://planb.academy/resources/glossary/offchain), c’est-à-dire sans inscrire chaque paiement sur la blockchain.

Du point de vue de Bitcoin (onchain), ouvrir un canal revient à verrouiller des fonds dans une transaction spéciale. On peut voir cela comme une mise sous séquestre : les fonds sont bloqués de manière à ce que seule une fermeture valide du canal puisse les redistribuer.

Du point de vue de Lightning, ce même mécanisme devient un canal dans lequel les deux parties peuvent mettre à jour l’état de répartition des sats autant de fois qu’elles le souhaitent, presque instantanément, et sans avoir à inscrire chaque paiement sur la blockchain principale.

Le mécanisme est donc le suivant :
* l’ouverture et la fermeture d’un canal Lightning sont des transactions Bitcoin (donc publiées onchain) ;
* les paiements entre l’ouverture et la fermeture sont des mises à jour offchain, que l'on ne voit pas sur la blockchain principale.

![Illustration : des paiements vont et viennent dans un canal Lightning, figurés par des bouliers avec le solde à l’ouverture et à la fermeture.](assets/fr/083.webp)

Ainsi, deux personnes qui partagent un canal Lightning peuvent effectuer un très grand nombre de paiements sans faire une transaction onchain à chaque fois. On retrouve ici une logique d’évolutivité : on réserve la blockchain aux opérations rares et importantes (ouverture et fermeture de canal, c'est-à-dire, le règlement final), et on déplace le reste des petits paiements intermédiaires dans une couche plus efficace.

### Un réseau de canaux interconnectés

Lightning n’est pas seulement une somme de canaux isolés. C’est un réseau : des milliers de nœuds sont reliés entre eux par des canaux, et forment ainsi un graphe de connexions.

![Schéma : Alice paie Bob via Lightning saut par saut, le paiement routé par un nœud de routage central.](assets/fr/082.webp)

Grâce à ce réseau, vous pouvez payer un destinataire même si vous n’avez pas de canal direct avec lui, à condition qu’il existe un chemin de canaux permettant d’acheminer le paiement. Celui-ci traverse alors plusieurs nœuds intermédiaires, de saut en saut.

C’est ici qu’apparaît une notion importante de Lightning : la liquidité. La capacité d’un canal correspond au total des fonds verrouillés dans ce canal, et la liquidité correspond à la répartition de ces fonds entre les deux côtés du canal, et donc au sens dans lequel les sats peuvent circuler. Autrement dit, un canal peut avoir une grande capacité, tout en étant inutilisable dans un sens donné si la liquidité se trouve du mauvais côté. La réussite des paiements dépend donc de l’existence d’un chemin, mais aussi de la liquidité disponible tout au long de ce chemin.

### Acheminer un paiement sans faire confiance aux intermédiaires

Lightning a été conçu pour permettre des paiements via des intermédiaires sans leur faire confiance. Pour cela, le protocole utilise des contrats intelligents appelés [HTLC](https://planb.academy/resources/glossary/htlc) (*Hashed Time-Locked Contracts*). Sans entrer dans tous les détails, retenez le mécanisme général :
* le paiement est conditionné à la révélation d’un secret (une préimage) ;
* si le destinataire final révèle ce secret, il reçoit les fonds, et les intermédiaires peuvent, à leur tour, récupérer ce qui leur est dû ;
* si le paiement échoue, les délais expirent et chacun récupère ses fonds.

Ce fonctionnement donne une propriété essentielle : le paiement est atomique. Soit il aboutit entièrement, soit il échoue sans perte intermédiaire.

Enfin, Lightning intègre un mécanisme de pénalité : si l’un des participants tente de tricher en publiant un ancien état du canal (qui ne reflète plus la réalité), l’autre peut le sanctionner et récupérer l’intégralité des fonds. Cette règle incite fortement à rester honnête, même en environnement adversarial.

### Nœud Lightning, wallet Lightning : ce que cela signifie

Sur Bitcoin onchain, un wallet est un logiciel qui gère des clés et construit des transactions. Sur Lightning, la situation est plus ambiguë, car une vraie utilisation non-custodiale repose sur un nœud Lightning (même si ce nœud est caché derrière une interface simple).

Dans la pratique, il existe deux grandes catégories d’applications pour utiliser Lightning :
* Les services custodiaux : l’application vous montre un solde, mais les fonds sont contrôlés par un prestataire. Votre solde est une écriture comptable dans leur système, comme sur une plateforme d’échange (par exemple Wallet of Satoshi dans son mode d’origine, custodial) ;
* Les solutions non-custodiales : vous contrôlez réellement les clés et la capacité à récupérer vos fonds. Cela peut être une application qui embarque un nœud dont la gestion est minimale, ce qui simplifie l’expérience utilisateur (par exemple Phoenix), ou bien un véritable nœud Lightning que vous gérez entièrement.

https://planb.academy/tutorials/wallet/mobile/wallet-of-satoshi-39149d86-e42b-4e8f-ae9f-7e061e7784f7

https://planb.academy/tutorials/wallet/mobile/phoenix-0f681345-abff-4bdc-819c-4ae800129cdf

Il existe également de nos jours des portefeuilles self-custodiaux capables de prendre en charge les paiements sur Lightning de manière indirecte, en s’appuyant sur des swaps atomiques déclenchés à la demande pour chaque paiement entrant ou sortant (par exemple Wallet of Satoshi dans son mode self-custodial, qui s’appuie sur la couche Spark). Beaucoup de ces portefeuilles utilisent la sidechain Liquid comme couche de règlement (nous verrons dans le prochain chapitre à quoi cela correspond). Et si vous voulez faire tourner vous-même un nœud Lightning complet, le cours LNP 202 vous montre comment.

https://planb.academy/tutorials/wallet/mobile/wallet-of-satoshi-self-custodial-66e3193b-a821-4713-a380-8d8d607d7f2c

https://planb.academy/courses/593e483e-1785-4e83-aa7e-32b99056844c

### Cas d’usage concrets : ce que Lightning rend enfin possible

Lightning déverrouille une palette d’usages qui étaient peu pratiques, voire impossibles, avec Bitcoin onchain seul auparavant.

- **Paiements du quotidien (en ligne et en physique)**

Pour un paiement à la caisse ou un achat en ligne, Lightning permet une finalité quasi instantanée, avec des frais généralement faibles. Cela rend le bitcoin utilisable pour les petits montants, y compris quand la blockchain principale est chargée.

- **Micro-paiements et streaming money**

Le fait de pouvoir envoyer des montants minuscules ouvre des modèles économiques nouveaux : rémunération à l’usage, paiement à la minute, dons récurrents, pourboires... C’est l’idée de la "streaming money" : payer au fil de la consommation réelle d’un contenu ou d’un service, plutôt que par abonnement forfaitaire.

- **Créateurs de contenu, podcasts et dons**

Lightning est souvent utilisé pour des micro-dons ou des mécanismes de récompense. Des applications comme Fountain ou Rumble illustrent bien cette logique : le paiement devient granulaire et natif à l’expérience, au lieu d’être un acte lourd et ponctuel. Nous avons également intégré cette logique sur Plan ₿ Academy puisque vous pouvez facilement envoyer de petits dons à vos professeurs préférés pour les remercier.

- **Jeux et économies numériques**

Les jeux vidéo et les environnements numériques se prêtent naturellement aux micro-transactions : petites mises, récompenses, objets virtuels... Introduire un enjeu monétaire minime peut aussi augmenter le coût du spam et de certains abus (bots), tout en restant accessible.

![Illustration : deux lapins jouent à un jeu Lightning ; un tableau affiche un droit d’entrée de 500 sats et des prix en sats pour les places et les kills.](assets/fr/085.webp)

### Les principales implémentations de Lightning

Comme pour Bitcoin, Lightning est un protocole, pas un logiciel unique. Plusieurs implémentations coexistent et restent interopérables grâce aux spécifications communes (les BOLT) :
* LND (Lightning Labs) ;
* Core Lightning (Blockstream) ;
* Éclair (ACINQ) ;
* LDK (Spiral/Block) ;
* etc.

### Lightning s’inscrit dans l’évolution de Bitcoin

Lightning ne remplace pas la blockchain Bitcoin : il la complète. La blockchain reste la couche de règlement finale, lente mais très robuste. Lightning est la couche de paiement rapide, conçue pour les usages fréquents et les petits montants.

En 2025, Lightning est plus accessible qu’à ses débuts, grâce à des portefeuilles et services qui masquent une partie de la complexité. Mais il conserve des compromis : liquidité, coût onchain des canaux, et parfois des arbitrages entre simplicité, souveraineté et confidentialité.

Si vous souhaitez comprendre Lightning en profondeur (canaux, liquidité, routage, gestion des risques), je vous recommande le cours théorique complet LNP 201 de Fanis Michalakis :

https://planb.academy/courses/34bd43ef-6683-4a5c-b239-7cb1e40a4aeb

Et si vous souhaitez vous lancer dans l’aventure de l’exploitation de votre propre nœud Lightning, nous avons également le cours pratique LNP 202, spécifiquement dédié à ce sujet :

https://planb.academy/courses/593e483e-1785-4e83-aa7e-32b99056844c


## Au-delà de Lightning : les autres protocoles pour faire évoluer Bitcoin

<chapterId>684e31f9-ebd1-51b6-91c0-1e6a315f1141</chapterId>

Nous l'avons vu dans les chapitres précédents, Bitcoin a été conçu comme une couche de base extrêmement robuste : un registre public, simple, sécurisé, mais naturellement limité en rapidité, en programmabilité et en débit de paiements. Plutôt que de forcer cette couche à tout faire (comme c'est fait sur Ethereum par exemple), l’écosystème Bitcoin a progressivement adopté une approche en couches : la blockchain sert de fondation (règlement final), tandis que des couches supérieures ajoutent de nouvelles propriétés, comme des paiements plus rapides, plus de confidentialité, ou encore l’émission d’actifs (stablecoins, titres tokenisés...).

Bitcoin n’évolue pas uniquement en modifiant son protocole de base. Il évolue aussi en construisant par-dessus, avec des solutions qui font des compromis différents selon l’objectif recherché. Certaines cherchent la scalabilité des paiements, d’autres la programmabilité (au sens large) et l’émission d’actifs, et d’autres encore tentent de combiner les deux.

Dans ce chapitre, nous introduisons quatre protocoles importants qui offrent chacun de nouvelles possibilités sur Bitcoin : les [sidechains](https://planb.academy/resources/glossary/sidechain) (avec notamment Liquid), Ark, RGB et les Taproot Assets.

### Sidechains : des blockchains parallèles connectées à Bitcoin

Une sidechain est une blockchain distincte de celle de Bitcoin, conçue pour fonctionner en parallèle, avec ses propres règles et son propre mécanisme de consensus. Elle est reliée à Bitcoin par un mécanisme d'ancrage bilatéral (*2WP*) qui permet, en pratique, d’utiliser des bitcoins sur la sidechain sous une forme représentative (souvent un bitcoin verrouillé sur Bitcoin et recréé sur la sidechain), puis de revenir ensuite vers la chaîne principale.

L’intérêt d’une sidechain est d’offrir des fonctionnalités difficiles à obtenir sur Bitcoin lui-même : transactions plus rapides, fonctionnalités d’actifs, confidentialité renforcée, ou plus grande flexibilité de développement. En contrepartie, une sidechain fait toujours des compromis par rapport à Bitcoin, notamment sur le modèle de confiance ou sur la décentralisation.

La sidechain la plus connue sur Bitcoin est sûrement **Liquid**, développée par Blockstream. Elle est conçue notamment pour accélérer certains usages : transferts rapides entre plateformes, règlements plus fréquents, et émission d’actifs (stablecoins, titres...), avec une confidentialité renforcée. Sur Liquid, les bitcoins utilisés s’appellent L-BTC : ils sont conçus pour être liés 1 pour 1 au BTC, via un mécanisme d'ancrage bilatéral.

![Schéma de la sidechain Liquid : des bitcoins verrouillés sur Bitcoin apparaissent en L-BTC sur Liquid, puis y sont retirés pour les déverrouiller.](assets/fr/088.webp)

La différence majeure avec Bitcoin tient au modèle de sécurité et de décentralisation : Liquid ne repose pas sur la preuve de travail de Bitcoin, mais sur une fédération d’opérateurs (un groupe identifié) qui assure la production des blocs et le fonctionnement de ponts entre BTC et L-BTC.

https://planb.academy/courses/d3ca6943-b22c-4e50-b62d-9431460525bc

### Ark : partager des UTXOs pour réduire les coûts et améliorer l’expérience

Ark désigne une famille de propositions et d’implémentations visant à améliorer l’évolutivité de Bitcoin en regroupant de nombreuses opérations d’utilisateurs dans un nombre réduit de transactions Bitcoin. L’idée est assez simple : plutôt que de créer une transaction onchain par utilisateur, on crée une transaction onchain qui représente un lot, puis on fait évoluer les droits de chacun principalement hors chaîne, jusqu’au moment où l’on souhaite régler définitivement sur Bitcoin.

Cette idée de protocole de seconde couche a été dévoilé par Burak en mai 2023. Comme le Lightning Network, Ark est un système se déployant par-dessus la chaîne principale de Bitcoin. Il permettrait de faire des paiements en bitcoins en dehors de la chaîne de manière rapide, anonyme et à bas frais. Par rapport à Lightning, Ark ne nécessite pas d’avoir des liquidités entrantes pour recevoir des paiements, ce qui permet d’améliorer considérablement l’expérience utilisateur. De plus, il procure une confidentialité se rapprochant des transactions [coinjoins](https://planb.academy/resources/glossary/coinjoin). Ark pourrait également être non interactif si des covenants sont ajoutés à Bitcoin.

Burak critique souvent la capacité de Lightning à passer à l’échelle en raison de sa dépendance à la chaîne principale et suggère qu'Ark pourrait théoriquement intégrer toute la population mondiale en self-custody. Même si Ark peut être vu comme un protocole concurrent au Lightning Network, les deux peuvent en réalité coexister. Ils pourraient même être plutôt complémentaires.

Ark reste un domaine très actif mais encore jeune : l’objectif est prometteur (réduire drastiquement l’empreinte onchain par utilisateur), mais il faut garder à l’esprit qu’il s’agit d’une architecture plus complexe, avec des hypothèses et des risques différents de ceux de Bitcoin et de Lightning.

### RGB : des contrats et des actifs avec validation côté client

RGB est un système de contrats intelligents et d’actifs sur Bitcoin qui adopte une approche radicalement différente des blockchains généralistes. Son idée centrale est la validation côté client : au lieu de publier l’état complet d’un contrat sur une blockchain globale, les participants conservent et valident localement les historiques qui les intéressent, tandis que la blockchain Bitcoin ne sert qu’à ancrer des engagements cryptographiques et à empêcher la double dépense.

Dit autrement :
* la blockchain Bitcoin joue le rôle de socle d’horodatage et d’arbitre minimal ;
* les données détaillées (règles du contrat, états, transitions) circulent hors chaîne, entre les parties concernées ;
* la vérification se fait localement, ce qui améliore la scalabilité et peut améliorer la confidentialité, car il n’existe pas de registre global de toutes les activités RGB visible par tout le monde.

![Trilemme scalabilité, décentralisation, confidentialité : la blockchain penche vers la décentralisation, Lightning au milieu, RGB vers la confidentialité.](assets/fr/089.webp)

RGB pourrait servir de base pour émettre et gérer une grande variété d’actifs : des tokens (y compris des stablecoins), des NFT ou des titres numériques, voire pour construire des logiques de contrats plus élaborées, le tout sans alourdir la couche de base.

Le revers de la médaille est la gestion des données : si vous devez valider côté client, vous devez aussi conserver et sauvegarder correctement ce qui prouve vos droits.

RGB est un protocole en développement depuis de nombreuses années. Les avancées sont progressives, mais aujourd’hui, il existe déjà des applications concrètes qui tirent parti de RGB. Pour aller plus loin, nous proposons sur Plan ₿ Academy un cours de niveau expert qui détaille en profondeur le fonctionnement de ce protocole :

https://planb.academy/courses/3ce1d37c-05ba-4f54-aa15-7586d37b2bb7

### Taproot Assets : émettre des actifs sur Bitcoin et les déplacer sur Lightning

Taproot Assets (anciennement "Taro") est un protocole porté par Lightning Labs, qui vise à permettre l’émission d’actifs sur Bitcoin, avec la possibilité de les transférer ensuite via le réseau Lightning pour des échanges rapides et à bas frais.

C’est une brique souvent citée pour un récit de "programmable money" sur Bitcoin : non pas parce que Bitcoin devient un ordinateur global, mais parce que l’on peut superposer des instruments financiers (actifs) au-dessus du socle Bitcoin, puis les faire circuler efficacement via Lightning.

### Bitcoin se renforce en laissant les couches supérieures innover

De nos jours, l’image la plus fidèle de l’écosystème Bitcoin n’est pas celle d’un protocole figé, ni celle d’une super blockchain qui ferait tout, à l'image d'Ethereum. C’est plutôt un socle volontairement conservateur, entouré de couches et de protocoles qui expérimentent et permettent l'innovation avec une prise de risque minimale.


## Pilule rouge ou pilule bleue ?

<chapterId>c81cdb45-6aa9-5462-9835-c4852084b2cc</chapterId>

:::video id=07537fe1-1eca-4ad9-a198-6b2523dc34fc:::

Comme Morpheus l'a dit à Néo : "Tu prends la pilule bleue, l'histoire se termine, tu te réveilles dans ton lit et tu crois ce que tu veux croire. Si tu prends la pilule rouge, tu restes au pays des merveilles et je te montre jusqu'où va le terrier du lapin". Êtes-vous prêt à explorer le terrier du Bitcoin ? Soyez prudent, car vous pourriez redécouvrir votre liberté financière !

### L'avenir technologique et ses implications

La technologie évolue de manière exponentielle et personne ne peut prédire avec certitude ses développements futurs. La connectivité mondiale et l'intelligence artificielle continuent de progresser, et les connaissances qu'un individu peut acquérir grâce à internet deviennent de plus en plus incommensurables au fil du temps.

Si nous prenons l'exemple de l'IA, ces technologies ont déjà dépassé ou approchent les performances humaines dans un nombre croissant de domaines, tels que les jeux vidéo, la production d'images et de textes, et l'analyse de données. L'une des conséquences potentielles est que plus de 80 % des emplois disparaîtront en raison de l'IA et de l'automatisation. Par conséquent, plusieurs options s'offrent à nous, telles que la limitation du progrès technologique ou l'exploitation du capital accru résultant des gains de productivité créés par l'IA.

Nous devons nous poser des questions essentielles :

- Comment gérer une société où 80 % des emplois sont appelés à disparaître ?
- Comment revitaliser une population ?
- A-t-on besoin d'autant d'enseignants ?
- Les conséquences géopolitiques, politiques et humaines de l'automatisation ne sont pas suffisamment discutées.

L'informatique, internet, le streaming et la RV vont changer l'éducation. Nous pourrions avoir un cours universel pour tous les étudiants français géré par le gouvernement et des enseignants qui ne donneraient plus de cours magistraux mais accompagneraient directement les étudiants. Les enfants pourraient entrer dans un monde virtuel et être accompagnés dans l'apprentissage de l'histoire.

- Où se situe la frontière entre un enseignant et une personnification de l'IA ?
- Comment garantir une société qui vit dans la prospérité ?

Ces questions fondamentales pour notre avenir doivent être débattues et décidées collectivement.

Quel est le lien avec Bitcoin ? Tout comme Internet a révolutionné les modes de communication, Bitcoin représente une révolution technologique pour de nouvelles formes d'organisation à grande échelle, permettant d'échanger de la valeur sans dépendre d'un tiers de confiance. Voulons-nous freiner l'évolution technologique du système monétaire ou voulons-nous embrasser le potentiel d'augmentation du capital grâce aux gains de productivité décuplés offerts par l'utilisation des protocoles Bitcoin et Lightning ?

### Quel est l'avenir de la finance ?

Ces considérations soulèvent également la question de savoir qui doit détenir, autoriser et tracer l'argent que nous utilisons. L'objectif est de choisir entre un système fermé avec des dirigeants non élus et un système ouvert sans tiers de confiance, où la neutralité prévaut.

- La monnaie est-elle une forme de propriété privée ?
- Les comptes des manifestants peuvent-ils être bloqués sans ordonnance de la Cour suprême ?
- Qui garantit le système financier ?
- Comment un individu peut-il être souverain sur son argent et s'en remettre à un tiers de confiance ?
- Peut-on envoyer de l'argent à l'autre bout du monde sans frais ni intermédiaires ?

L'acceptation de ces nouvelles technologies pourrait générer des économies d'échelle massives à l'échelle mondiale. Faut-il autoriser la libre circulation des flux de capitaux ? Les blocages internationaux ont des conséquences économiques et politiques. Est-il éthique d'utiliser des intermédiaires financiers comme Western Union, qui facturent parfois jusqu'à 25 % de frais ? Nous pensons que dans un monde de plus en plus numérique, l'argent devrait être démocratisé et considéré comme un bien commun appartenant au peuple plutôt qu'à l'État ou à des institutions financières opaques.

La question de savoir qui doit contrôler le système bancaire est cruciale car les règles du jeu bancaire ne sont pas transparentes et compréhensibles par tous, ce qui permet à une caste de politiciens et de régulateurs de maintenir leur emprise sur le système. Il est donc important de se demander si c'est le marché libre ou un groupe d'intellectuels qui doit avoir le pouvoir.

### Notre liberté est en jeu

La censure doit également être remise en question : qui a le savoir pour décider de ce qui doit être censuré ou non ? Les médias ont changé leur position sur certaines informations et celles qui étaient censurées auparavant ne le sont plus aujourd'hui.

- Qui décide de ce qui est censure ou propagande ?
- Qui a la main divine sur notre système ?

Nous sommes convaincus que la tolérance de la censure peut détruire la liberté d'expression et le droit de réunion, car elle peut avoir un impact négatif sur l'innovation et le libre arbitre. Il est techniquement difficile d'imposer la censure sans créer une dystopie complète. Par conséquent, quelle entité devrait avoir le pouvoir de censure ? La question est complexe et il est également difficile de décider qui doit être soumis à des restrictions ou non.

Il y a 1,4 milliard d'adultes dans le monde qui n'ont pas de compte bancaire, ce qui crée nécessairement des inégalités géographiques. En revanche, le bitcoin garantit l'égalité des transactions, indépendamment du statut social ou de la position politique. Le protocole est apolitique et n'accorde pas de privilèges spécifiques aux dirigeants ou autres personnalités influentes, ce qui garantit que tout le monde a les mêmes chances de faire avancer le développement, plutôt que de permettre à quelques-uns de rester au sommet tandis que d'autres sont laissés pour compte. Tout le monde devrait-il avoir accès à la même monnaie, quel que soit son statut social ? Il est essentiel de réfléchir au monde que nous voulons laisser à nos enfants, et nous aspirons à créer un monde ouvert où ils sont libres de gérer leur argent comme ils l'entendent.

Le Bitcoin est important et ne doit pas être considéré comme un simple jeu de hasard. Il est donc essentiel de continuer à poser des questions sur le Bitcoin et ses conséquences sur le monde.

### Bitcoin : un protocole révolutionnaire

:::video id=585ebb50-3503-41d9-8885-6e5384f9ba1e:::

Comme nous l'avons vu dans le chapitre précédent, le protocole Bitcoin est neutre vis-à-vis de tous ses utilisateurs. Grâce aux règles de consensus et à la cryptographie, nous pouvons enregistrer de manière immuable les transactions dans un grand livre public mondial, garantissant des transferts de valeur monétaire sans tiers de confiance. L'infrastructure de la deuxième couche (et bientôt de la troisième, avec le RGB) est utilisée pour l'évolutivité du réseau et le développement de nouvelles fonctionnalités.

Le Bitcoin possède toutes les caractéristiques nécessaires pour être une monnaie efficace et saine : divisible, instantanément transportable, incensurable, coûts de vérification négligeables, et avec une politique monétaire déjà fixée à 21 millions d'unités pour les siècles à venir. Le Bitcoin est pseudonyme et peut être échangé partout dans le monde sans l'autorisation d'aucune entité. Il suffit de détenir ses propres clés privées et de se souvenir de l'adage "Pas tes clés, pas tes bitcoins".

Il est adopté par divers groupes de personnes, des cryptographes aux libertaires, en passant par les entreprises traditionnelles et même des pays entiers. Cependant, Bitcoin s'adresse à tout le monde et, à mesure que le nombre d'utilisateurs augmente, le nombre de nœuds Bitcoin qui servent de gardiens de l'historique des transactions, garantissant ainsi sa décentralisation, augmente lui aussi.

Le Bitcoin ne peut plus être arrêté ni censuré. Il s'agit d'une révolution pacifique qui modifie le système monétaire et permet l'inclusion financière. Les utilisateurs peuvent obtenir des Bitcoins en les acceptant pour leurs échanges ou en les achetant par l'intermédiaire de plateformes réglementées ou non. Ils peuvent stocker des fonds dans leurs portefeuilles, leurs applications mobiles ou leurs appareils physiques, sans avoir besoin d'intermédiaires de confiance. Le Bitcoin prône la transparence, la liberté et la responsabilité individuelle : comme le dit le proverbe, "ne faites pas confiance, vérifiez".

Satoshi a créé le Bitcoin en 2008 pour proposer un changement du système financier, à travers le changement de la monnaie, parce qu'il savait que l'accès à l'argent facile et "magique" mène facilement à la corruption. Le Bitcoin est donc une alternative pour construire un nouveau système monétaire neutre, car il permet de s'émanciper du système bancaire. Finalement, c'est un phénomène social qui nous encourage à participer à une révolution pacifique.

Êtes-vous prêt à vous joindre à nous ?

# Section finale

<partId>9ed4b454-2950-40b4-a56b-68d109689a82</partId>

## Critiques et évaluations

<chapterId>585729e2-b0ab-51b5-89ec-593e3ea22c57</chapterId>

<isCourseReview>true</isCourseReview>

## Examen final

<chapterId>8410e961-3841-5abf-a51d-04fc0139dd59</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion

<chapterId>dfc534be-44a9-5e8c-9c98-e51ef0554e91</chapterId>

<isCourseConclusion>true</isCourseConclusion>



