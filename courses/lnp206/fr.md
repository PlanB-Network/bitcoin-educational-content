---
name: Breez Nodeless SDK Hands-on
goal: Master the Breez Nodeless SDK to build Lightning Network applications without running a node
objectives:
  - Learn practical implementation of the Nodeless SDK methods and APIs
  - Build a complete Lightning-enabled application from scratch
  - Implement payment flows and wallet functionality using the SDK
  - Navigate SDK documentation and contribute to the community
---

# Créer des applications Lightning sans exploiter de noeud

Le SDK Breez Nodeless permet aux développeurs d'intégrer les paiements du Lightning network dans leurs applications sans la complexité liée à l'exploitation et à la gestion d'un noeud Lightning. Cet atelier pratique vous mènera des fondamentaux du SDK jusqu'à la création d'une application complète fonctionnant avec Lightning.

Grâce à un mélange de théorie, de démonstrations de code en direct et de défis pratiques, vous apprendrez à exploiter toute la puissance du SDK Breez. Le cours s'articule autour de « Bitcoin Wars », un projet interactif qui présente des modèles d'intégration de Lightning utilisés en conditions réelles.

À la fin de ce cours, vous aurez construit une application Lightning fonctionnelle, vous comprendrez les méthodes essentielles du SDK et vous saurez comment continuer à apprendre et à contribuer à l'écosystème Breez.

+++

# Introduction

<partId>425a3582-3554-4941-a295-57957fa42c92</partId>

## Aperçu du cours

<chapterId>d0706cb7-6a8c-4b64-896f-8e4d2306b3db</chapterId>

### Bienvenue

Bienvenue dans cet atelier pratique consacré au SDK Breez Nodeless.

Le SDK Breez Nodeless permet aux développeurs d'intégrer des paiements Lightning Network dans leurs applications sans la complexité de l'exploitation et de la gestion d'un nœud Lightning. En combinant théorie, démonstrations de code en direct et défis pratiques, cet atelier vous mènera des fondamentaux du SDK jusqu'à la création d'une application complète fonctionnant avec Lightning.

Ce cours s'adresse aux développeurs qui souhaitent ajouter des paiements Lightning à leurs applications. Il vous suffit d'avoir des notions de base en programmation (dans n'importe quel langage), un ordinateur portable avec Git installé, un éditeur de texte ou un IDE de votre choix, et de la curiosité pour le développement sur Lightning Network.

### Ce que vous allez apprendre

À la fin de ce cours, vous serez capable de :

- **Situer le SDK Nodeless dans l'écosystème Breez** : comprendre la mission de Breez, sa gamme de produits, ses partenaires et le rôle du SDK dans l'adoption de Lightning.
- **Utiliser les méthodes principales du SDK** : initialiser et gérer un portefeuille, et savoir quelle méthode correspond à quel cas d'usage.
- **Mettre en œuvre les flux de paiement** : créer et gérer des factures, et mener à bien des flux de paiement dans une application réelle.
- **Gérer correctement les erreurs** : ajouter la gestion des erreurs et suivre les bonnes pratiques tout en évitant les pièges courants.
- **Construire une application Lightning fonctionnelle** : mettre en place le projet Bitcoin Wars, implémenter ses méthodes du SDK manquantes et tester votre implémentation.
- **Continuer à apprendre et contribuer** : naviguer dans la documentation du SDK, rejoindre les canaux de la communauté et trouver votre voie pour contribuer à l'écosystème Breez.

### Programme

Le cours est organisé en deux parties :

**Partie 1, Théorie.** Après les informations pratiques de la journée, nous présentons Breez, sa mission, ses produits et son écosystème, puis nous faisons une visite pratique du SDK Nodeless à travers des exemples de code en direct : méthodes principales, flux de paiement et gestion des factures, initialisation et gestion du portefeuille, gestion des erreurs et navigation dans la documentation.

**Partie 2, Jeu et pratique.** Nous configurons l'environnement et clonons le dépôt Bitcoin Wars, nous explorons l'architecture de ce projet ludifié, puis vous complétez vous-même les parties manquantes avant que nous passions ensemble en revue la solution de référence et que nous vous orientions vers les ressources et les canaux de la communauté pour poursuivre.

À la fin de ce cours, vous aurez construit une application Lightning fonctionnelle, vous comprendrez les méthodes principales du SDK et vous saurez comment continuer à apprendre et à contribuer à l'écosystème Breez. C'est parti !

+++

# Théorie

<partId>3bc171b7-b4b8-5a68-83f7-52388d96118e</partId>

## Introduction

<chapterId>c21db68f-f299-5714-badf-bba132f0d2c4</chapterId>

### Informations pratiques

Merci de participer à notre cours sur le SDK Breez Nodeless !

Voici tout ce que vous devez savoir pour y participer :

**Date et horaires :** 6 décembre 2025, de 10h00 à 15h00 (pauses café comprises)

**Lieu :** Le cours se tiendra à l'Expo Room Plan ₿ Network, via Motta 7a [Lien vers la carte](https://maps.app.goo.gl/Z6gSFh1uFyionzpg9)

**Contact :** Pour toute question ou préoccupation, écrivez à education@planb.network

**Prerequisites:**

- Un ordinateur portable avec Git installé
- Des connaissances de base en programmation (dans n'importe quel langage)
- Un éditeur de texte ou un IDE de votre choix
- De la curiosité pour le développement sur le Lightning network

## Une brève introduction à Breez

<chapterId>b0b0f76b-e074-5ca8-8e99-21e7d9c78823</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 09:00:00</startDate>
<endDate>2025-12-06 09:20:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Breez et son écosystème

Comprendre la mission, les produits et l'écosystème de Breez.

**Topics covered:**

- Aperçu de la gamme de produits Breez
- Mission et vision pour l'adoption de Lightning
- Écosystème de partenaires et intégrations
- Le rôle du SDK Nodeless

## Aperçu pratique du SDK Nodeless

<chapterId>a449bfd9-3f8c-5cf9-9bf5-6f2ee2ed6f49</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 09:20:00</startDate>
<endDate>2025-12-06 09:50:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Découvrir le SDK par le code

Plongée approfondie dans le SDK à travers des exemples de code en direct.

**What you'll learn:**

- Les méthodes principales du SDK et leurs cas d'usage
- Flux de paiement et gestion des factures
- Initialisation et gestion du portefeuille
- Gestion des erreurs et bonnes pratiques
- SDK documentation navigation

Nous passerons en revue une application d'exemple complète, en examinant chaque méthode dans son contexte et en discutant des modèles d'implémentation utilisés en conditions réelles.

# Jeu et pratique

<partId>7ff5cd12-f85e-5229-a7e8-0e33b9a5b3ee</partId>

## Configuration de Git et de l'environnement

<chapterId>cccfc2f4-52dd-5ae9-85a5-db1cf3c87605</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 10:00:00</startDate>
<endDate>2025-12-06 10:10:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Préparer votre environnement

Mise en place du matériel de cours interactif.

**What we'll do:**

- Cloner le dépôt Bitcoin Wars
- Install dependencies
- Configure development environment
- Verify SDK setup

## Présentation de « Bitcoin Wars »

<chapterId>d6b6813d-18eb-503a-ab63-fb8796727de3</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 10:10:00</startDate>
<endDate>2025-12-06 10:40:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Explorer le projet

Introduction au projet pratique.

**Project exploration:**

- Application architecture walkthrough
- Existing implementation review
- Identifying incomplete components
- Comprendre le défi à venir

Bitcoin Wars est une expérience d'apprentissage ludique qui illustre les paiements Lightning en action. Nous explorerons ensemble le code source avant que vous ne releviez les défis d'implémentation.

## Relevez le défi

<chapterId>0b2625de-b81a-5feb-8bac-d90c49a98be6</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 10:50:00</startDate>
<endDate>2025-12-06 11:35:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Votre mission

C'est le moment de construire ! Complétez les parties inachevées de Bitcoin Wars.

**Your mission:**

- Implémenter les méthodes manquantes du SDK
- Complete payment flows
- Add error handling
- Test your implementation
- Posez des questions et expérimentez

C'est ici que l'apprentissage se fait. Vous travaillerez sur les défis à votre propre rythme, avec le soutien de l'instructeur pour vos questions et le débogage.

## Présentation des solutions

<chapterId>3b2a503c-1af7-54ed-b930-c956c0182794</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 11:35:00</startDate>
<endDate>2025-12-06 11:50:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Revue de la solution

Revue de la solution complète et discussion.

**What we'll cover:**

- Présentation pas à pas de l'implémentation de référence
- Discussion of different approaches
- Bonnes pratiques et modèles
- Common pitfalls to avoid
- Q&A session

## Communauté et ressources

<chapterId>21107f3d-c9dd-5592-b366-a787b12e124f</chapterId>

<releasePlace>Lugano, Switzerland</releasePlace>
<isOnline>false</isOnline>
<isInPerson>true</isInPerson>
<isGdprCompliance>true</isGdprCompliance>
<startDate>2025-12-06 11:50:00</startDate>
<endDate>2025-12-06 12:00:00</endDate>
<timeZone>Europe/Zurich</timeZone>
<availableSeats>20</availableSeats>
<liveLanguage>English</liveLanguage>
<addressLine1>Expo Room Plan ₿ Network, via Motta 7a, Lugano</addressLine1>

### Rester connecté

Comment rester informé et contribuer à l'écosystème Breez.

**Resources:**

- Official SDK documentation
- Canaux communautaires et assistance
- Guide de contribution pour les débutants
- Exemples de projets et modèles
- Further learning paths

# Section finale

<partId>bc0445e0-27d2-568d-9fdc-e304259a39db</partId>

## Avis et évaluations

<chapterId>60d9f76c-afa7-5c89-b70d-64175f37e8e7</chapterId>

<isCourseReview>true</isCourseReview>

## Examen final
<chapterId>3809bca1-ff54-4167-be56-5128429d7785</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion

<chapterId>49f9b52d-eb0e-54f8-9b8d-849a033ede10</chapterId>

<isCourseConclusion>true</isCourseConclusion>
