---
name: Hands-on with Breez Nodeless SDK 
goal: Master the Breez Nodeless SDK to build Lightning Network applications without running a node
objectives:
  - Learn practical implementation of the Nodeless SDK methods and APIs
  - Build a complete Lightning-enabled application from scratch
  - Implement payment flows and wallet functionality using the SDK
  - Navigate SDK documentation and contribute to the community
---

# Build Lightning Apps Without Running a Node

The Breez Nodeless SDK enables developers to integrate Lightning Network payments into their applications without the complexity of running and managing a Lightning node. This hands-on workshop will take you from SDK fundamentals to building a complete Lightning-powered application.

Through a combination of theory, live coding demonstrations, and practical challenges, you'll learn how to leverage the full power of the Breez SDK. The course centers around "Bitcoin Wars," an interactive project that showcases real-world Lightning integration patterns.

By the end of this course, you'll have built a working Lightning application, understand the SDK's core methods, and know how to continue learning and contributing to the Breez ecosystem.

+++

# Introduction

<partId>425a3582-3554-4941-a295-57957fa42c92</partId>

## Course overview

<chapterId>d0706cb7-6a8c-4b64-896f-8e4d2306b3db</chapterId>

### Welcome

Welcome to this hands-on workshop on the Breez Nodeless SDK.

The Breez Nodeless SDK enables developers to integrate Lightning Network payments into their applications without the complexity of running and managing a Lightning node. Through a combination of theory, live coding demonstrations, and practical challenges, this workshop will take you from SDK fundamentals to building a complete Lightning-powered application.

This course is for developers who want to add Lightning payments to their applications. You only need basic programming knowledge (in any language), a laptop with Git installed, a text editor or IDE of your choice, and curiosity about Lightning Network development.

### What you will learn

By the end of this course, you will be able to:

- **Place the Nodeless SDK in the Breez ecosystem**: understand Breez's mission, its product suite, its partners, and the role the SDK plays in Lightning adoption.
- **Use the core methods of the SDK**: initialize and manage a wallet, and know which method fits which use case.
- **Implement payment flows**: create and handle invoices, and complete payment flows in a real application.
- **Handle errors properly**: add error handling and follow best practices while avoiding common pitfalls.
- **Build a working Lightning application**: set up the Bitcoin Wars project, implement its missing SDK methods, and test your implementation.
- **Keep learning and contribute**: navigate the SDK documentation, join the community channels, and find your way into contributing to the Breez ecosystem.

### Curriculum

The course is organized into two parts:

**Part 1, Theory.** After the practical information for the day, we introduce Breez, its mission, products, and ecosystem, then take a practical tour of the Nodeless SDK through live code examples: core methods, payment flows and invoice handling, wallet initialization and management, error handling, and documentation navigation.

**Part 2, Game & Hands-on.** We set up the environment and clone the Bitcoin Wars repository, explore the architecture of this gamified project, then you complete its missing parts yourself before we review the reference solution together and point you to the resources and community channels to keep going.

By the end of this course, you'll have built a working Lightning application, understand the SDK's core methods, and know how to continue learning and contributing to the Breez ecosystem. Let's get started!

# Theory

<partId>3bc171b7-b4b8-5a68-83f7-52388d96118e</partId>

## Introduction

<chapterId>c21db68f-f299-5714-badf-bba132f0d2c4</chapterId>

### Course logistics

Thank you for joining our Breez Nodeless SDK Course!

Here's everything you need to know to participate:

**Date and Time:** December 6, 2025 from 10:00 AM to 3:00 PM (includes coffee breaks)

**Location:** The course will be held at Expo Room Plan ₿ Network in via Motta 7a [Map Link](https://maps.app.goo.gl/Z6gSFh1uFyionzpg9)

**Contact:** For questions or concerns, please email education@planb.network

**Prerequisites:**

- Laptop with Git installed
- Basic programming knowledge (any language)
- Text editor or IDE of your choice
- Curiosity about Lightning Network development

## A Brief Introduction to Breez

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

### Breez and its ecosystem

Understanding Breez's mission, products, and ecosystem.

**Topics covered:**

- Breez product suite overview
- Mission and vision for Lightning adoption
- Partner ecosystem and integrations
- The role of the Nodeless SDK

## Practical Overview of Nodeless SDK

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

### Exploring the SDK through code

Deep dive into the SDK through live code examples.

**What you'll learn:**

- Core SDK methods and their use cases
- Payment flows and invoice handling
- Wallet initialization and management
- Error handling and best practices
- SDK documentation navigation

We'll walk through a complete example application, examining each method in context and discussing real-world implementation patterns.

# Game & Hands-on

<partId>7ff5cd12-f85e-5229-a7e8-0e33b9a5b3ee</partId>

## Git and Environment Setup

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

### Preparing your environment

Setting up the interactive lesson material.

**What we'll do:**

- Clone the Bitcoin Wars repository
- Install dependencies
- Configure development environment
- Verify SDK setup

## Overview of "Bitcoin Wars"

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

### Exploring the project

Introduction to the hands-on project.

**Project exploration:**

- Application architecture walkthrough
- Existing implementation review
- Identifying incomplete components
- Understanding the challenge ahead

Bitcoin Wars is a gamified learning experience that demonstrates Lightning payments in action. We'll explore the codebase together before you tackle the implementation challenges.

## Challenge Yourself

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

### Your mission

Time to build! Complete the incomplete parts of Bitcoin Wars.

**Your mission:**

- Implement missing SDK methods
- Complete payment flows
- Add error handling
- Test your implementation
- Ask questions and experiment

This is where the learning happens. You'll work through the challenges at your own pace, with instructor support available for questions and debugging.

## Solution Showcase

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

### Reviewing the solution

Review of the complete solution and discussion.

**What we'll cover:**

- Walkthrough of the reference implementation
- Discussion of different approaches
- Best practices and patterns
- Common pitfalls to avoid
- Q&A session

## Community and Resources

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

### Staying connected

How to stay updated and contribute to the Breez ecosystem.

**Resources:**

- Official SDK documentation
- Community channels and support
- Contribution guidelines for beginners
- Example projects and templates
- Further learning paths

# Final Section

<partId>bc0445e0-27d2-568d-9fdc-e304259a39db</partId>

## Reviews and Ratings

<chapterId>60d9f76c-afa7-5c89-b70d-64175f37e8e7</chapterId>

<isCourseReview>true</isCourseReview>

## Final Exam
<chapterId>3809bca1-ff54-4167-be56-5128429d7785</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion

<chapterId>49f9b52d-eb0e-54f8-9b8d-849a033ede10</chapterId>

<isCourseConclusion>true</isCourseConclusion>
