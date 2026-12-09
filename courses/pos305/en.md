---
name: Mastering BTC Pay Server
goal: Configure a BTC Pay Server instance for a local business
objectives:
- Understand the fundamentals of BTCPay Server's role in payment processing
- Master the innerworking of BTCPay Server configuration process
- Deploy BTCPay Server on cloud and node-based environments
- Become a BTC Pay Server operator
---
# Journey to Financial Sovereignty

Trust is fragile, especially when it comes to money. This introductory course guides you through BTCPay Server, a powerful tool that lets you accept Bitcoin payments without relying on third parties. You'll learn the fundamentals of becoming a BTCPay Server operator

Created by Alekos and Bas, and adapted by melontwist and asi0, this course reveals how individuals and businesses are building alternatives to traditional payment systems. Whether you're curious about Bitcoin or ready to run payment infrastructures for businesses, you'll discover practical skills that challenge the status quo. Ready to explore what financial independence actually looks like?
+++
# Introduction

<partId>59e43fe3-b494-5da6-b4b4-9df5bdf08916</partId>

## Course overview

<chapterId>785ed2bc-94ae-4962-a26a-edf5742a3c72</chapterId>

⚠️ **Critical security alert (7 August 2026):** a critical vulnerability affecting BTCPay Server is being actively exploited and can lead to a loss of funds. Update your instance to **version 2.4.2** immediately via `Admin Dashboard > Server > Maintenance > Update`, then check that the footer displays `2.4.2`. If you cannot update straight away, shut down your BTCPay Server. Once updated, you must also completely refresh your macaroons and your `macaroons.db`, completely refresh the authentication strings of any other Lightning backend, and, if you generated a hot on-chain wallet inside BTCPay Server, move those funds and recreate the wallet. Integrators should also update NBXplorer to version 2.6.10. Source: [BTCPay Server 2.4.2 release notes](https://github.com/btcpayserver/btcpayserver/releases/tag/v2.4.2).

https://planb.academy/tutorials/business/point-of-sale/btcpay-server-update-7033a305-8404-4cba-8324-4c7eb679016b

### Welcome

Welcome to the POS 305 course on BTCPay Server!

The goal of this training is to teach you how to install, configure, and use BTCPay Server within your business or organization. BTCPay Server is an open-source solution that allows you to process Bitcoin payments autonomously, securely, and cost-effectively (self-hosted servers are frequent targets, so keep yours secured and up to date, or use a trusted host). This course is primarily aimed at advanced users who want to master self-hosting BTCPay Server for full integration into their daily operations.

### What you will learn

By the end of this course, you will be able to:

- **Set up and manage BTCPay Server accounts and stores**: log in, create user accounts, manage passwords and two-factor authentication, and create a new store with the store wizard.
- **Generate and secure Bitcoin keys**: understand how keys, public keys and addresses are produced, and choose between hot and cold storage, including hardware wallets.
- **Run the BTCPay Server on-chain wallet**: send and receive transactions, sign with a hardware wallet or PSBT, use RBF and coin selection, and back up your seed phrase.
- **Connect and manage a Lightning wallet**: use the internal node or an external one such as Alby, and manage your node with Ride The Lightning.
- **Configure your store and your server**: branding, rates, checkout appearance, users and roles, webhooks, emails, policies, services, maintenance and logs.
- **Handle payments and use the built-in apps**: manage invoices, refunds, payment requests, pull payments and payouts, and build a Point of Sale, a Crowdfund or a Pay Button.
- **Deploy BTCPay Server in different environments**: install it on LunaNode, Voltage or an Umbrel node.

### Curriculum

The course is organized into four parts:

**Part 1, Introducing BTCPay Server.** We will begin with a general presentation of BTCPay Server, including the login screen, user account management, and the creation of a new store. This introduction will help you understand the BTCPay Server interface and grasp the basic features needed to start using this tool.

**Part 2, Introduction to Securing Bitcoin Keys.** The security of your Bitcoin funds is very important. In this section, we will explore the generation of cryptographic keys, the use of hardware wallets to secure these keys, and how to interact with your keys via BTCPay Server. You will also learn how to configure a BTCPay Server Lightning wallet to optimize your transactions.

**Part 3, BTCPay Server Interface.** This part will guide you through the BTCPay Server user interface. You will learn how to navigate the dashboard, configure store and server settings, manage payments, and take advantage of integrated plugins. The goal is to provide you with the tools necessary to customize your installation according to your specific needs.

**Part 4, Configuring BTCPay Server.** Finally, we will focus on the practical installation of BTCPay Server in various environments. Whether you are using LunaNode, Voltage, or an Umbrel node, you will learn the essential steps to deploy and configure your BTCPay Server, taking into account the specifics of each environment.

Ready to master BTCPay Server and grow your business? Let's go!

### About the course author

**[Alekos Filini](https://planb.academy/professors/alekos)** is an Italian coder and hacker who has worked on various projects, such as bitcoindevkit, magicalbitcoin and h4ckbs. You can follow Alekos Filini on [X](https://twitter.com/afilini).

## Critical acclaim for Author’s Bitcoin and BTCPay Server

<chapterId>e1fe6294-3c82-5203-9537-779f9087c35a</chapterId>

Let's start by understanding what BTCPay Server is and its origins. We value transparency and certain standards to form trust in the Bitcoin space.
A project in the space broke these values. BTCPay Server’s lead developer, Nicolas Dorier, took this personally and made the promise to obsolete them. Here we are, many years later, and working towards this future, fully open-source, every day.

> This is lies, my trust in you is broken, I will make you obsolete.
> Nicolas Dorier

After the words spoken by Nicolas, it was time to start building. A significant amount of work went into what we now call BTCPay Server. More people wanted to contribute to this effort. The most recognizable are r0ckstardev, MrKukks, Pavlenex, and the first merchant to use the software, astupidmoose.

What does open source mean, and what goes into such a project?

[FOSS](https://planb.academy/resources/glossary/foss) stands for Free & Open-Source Software. The former refers to terms that allow anyone to copy, modify, and even distribute versions (even for profit) of the software. The latter refers to openly sharing the source code, encouraging the public to contribute and improve it.
This attracts experienced users who are enthusiastic about contributing to the software they already use and derive value from, ultimately proving to be more successful in adoption than proprietary software. It is consistent with the Bitcoin ethos that “information wants to be free.” It brings together passionate people who form a community and is simply more fun. Like Bitcoin, FOSS is inevitable.

### Before we begin

This course consists of multiple parts. Many will be taken care of by your classroom teacher, Demo environments that you get access to, a hosted server for yourself, and possibly a domain name. If you complete this course independently, please be aware that the environments labeled as DEMO won’t be available to you.
NB. If you follow this course in a classroom, server names might differ depending on your classroom setup. Variables in Server names might be different due to this.

### Course Structure

Every chapter has objectives and knowledge assessments. In this course, we will cover each of these and provide a summary of key features at the end of each lesson block (i.e., chapter). Illustrations are featured to provide visual feedback and reinforce key concepts in a visual aspect. Objectives are set at the start of each lesson block. These objectives go beyond a checklist. These provide you with a guide to a new skill set. Knowledge Assessments are progressively more challenging, as the setup of your BTCPay Server is complete.

### What do students receive with the course?

With the BTCPay Server Course, a student can understand the basic principles, technical and non-technical, of Bitcoin. The extensive training in using Bitcoin through BTCPay Server will allow students to operate their own Bitcoin infrastructure.

### Important Web addresses or Contact opportunities

The BTCPay Server Foundation, which allowed Alekos and Bas to write this course, is in Tokyo, Japan. The BTCPay Server foundation can be reached through the listed website.

- https://foundation.btcpayserver.org
- Join the official chat channels: https://chat.btcpayserver.org

## Introduction To Bitcoin

<chapterId>5c0bc234-c188-5b4a-94d5-adee87a120e2</chapterId>

### Understanding Bitcoin via classroom exercise

This is a classroom exercise, so if you take this course yourself, you cannot perform it, but you can still go through this exercise. To complete this task, a minimum of 9 to 11 people are required.

The exercise starts after watching the introduction “How Bitcoin and the [blockchain](https://planb.academy/resources/glossary/blockchain) works” by the BBC.

:::video id=c20b6df7-0c3a-4785-94b9-42ef59093acc:::

This exercise requires a minimum of nine participants. This exercise aims to provide a physical understanding of how Bitcoin works. By playing each role in the network, you will have an interactive and playful way of learning. This exercise does not involve [Lightning Network](https://planb.academy/resources/glossary/lightning-network).

### Example: Requires 9 / 11 people

The roles are:

- 1 Customer
- 1 Merchant
- 7 to 9 Bitcoin [nodes](https://planb.academy/resources/glossary/node)

**Setup is as follows:**

Customers buy a product from the store with Bitcoin.

**Scenario 1 - Traditional Banking System**

- Set up:
  - See diagrams/explainer in the attached Figjam - [Activity Schematic](https://www.figma.com/file/ckmvMq02Jm2MegSsVCDFhc/Day-1-Classroom-Activity?type=whiteboard&node-id=0-1&t=KR31ofMaJX6S95UL-0).
  - Get three student volunteers to play the roles of Customer (Alice), Merchant (Bob), and Bank.
- Act out the sequence of events:
  - Customer- browsing the store online and finds an item for $25, which they want, and informs the Merchant they would like to purchase
  - Merchant- asks for payment.
  - Customer- sends card information to Merchant
  - Merchant- forwards information to the Bank (identifying both their own and the identity/information), requesting payment of $25
  - Bank collects information about the Customer and Merchant (Alice and Bob) and checks that the customer’s balance is sufficient.
  - Deducts \$25 from Alice’s account, adds \$24 to Bob’s account, takes \$1 for the service
  - The Merchant receives a thumbs-up from the Bank and ships the item to the customer.
- Comments:
  - Bob and Alice must have a relationship with a bank.
  - Bank collects identifying information about both Bob and Alice.
  - Bank takes a cut.
  - Bank must be trusted to hold the custody of each participant’s money at all times.

**Scenario 2 - Bitcoin System**

- Set up:
  - See diagrams/explainer in the attached Figjam - [Activity Schematic](https://www.figma.com/file/ckmvMq02Jm2MegSsVCDFhc/Day-1-Classroom-Activity?type=whiteboard&node-id=0-1&t=KR31ofMaJX6S95UL-0).
  - Replace Bank with nine students who will play the role of a Computer (Bitcoin Nodes/[Miners](https://planb.academy/resources/glossary/miner)) in a network to replace the Bank.
- Each of the 9 Computers has a complete historical record of all past transactions ever made (thus accurate balances without forgeries), as well as a set of rules:
  - Verify transaction is properly signed (thekeyfitsthelock)
  - Broadcast and receive valid transactions to peers in the network, throw out invalid ones (including any that attempt to spend the same funds twice)
- Update/Add records periodically with new transactions received from “random” computer provided all contents are valid (note: we are ignoring, for now, the [Proof of Work](https://planb.academy/resources/glossary/proof-of-work) component to all this, for simplicity), otherwise reject these and continue as before until the next “random” computer sends an update
  - The proper amount was rewarded if the contents were valid.
- Act out the sequence of events:
  - Customer- browsing the store online and finds an item for $25 that they want, and informs the Merchant they’d like to purchase
  - Merchant- asks for payment by sending the customer an invoice/address from their [wallet](https://planb.academy/resources/glossary/wallet).
  - Customer- constructs a transaction (sending $25 worth of BTC to an address provided by the Merchant) and broadcasts it to the Bitcoin Network.
- Computers- receive the transaction and verify:
  - There is at least $25 of BTC in the address being sent from
  - The transaction is signed properly (“unlocked” by the customer)
  - If not the case, then the transaction will not be propagated through the network, and if so, then it propagates and is held in waiting.
  - Merchants can check that the transaction is pending and waiting.
- One computer is “randomly” chosen to propose to finalize the proposed transaction by broadcasting “a [block](https://planb.academy/resources/glossary/block)” containing it; if it checks out, they will receive a BTC reward.
  - OPTIONAL/ADVANCED - instead of randomly selecting a Computer, simulate mining by having Computers roll dice until some predetermined outcome occurs (e.g., the first one to roll double sixes is selected)
  - It can also play out what would happen if two Computers win approximately simultaneously, resulting in a chain split.
  - Computers check the validity, update/add records to their ledgers if rules are met, and broadcast the transaction block to peers.
  - The randomly chosen computer receives a reward for proposing a valid block.
  - Merchant checks transaction was finalized; thus, funds were received, and the item was sent to the customer.
- Comments:
  - Notice there was no need for a pre-existing banking relationship.
  - No third party needed to facilitate; replaced by code/incentives.
  - No data collection by anyone outside the direct exchange, and only the necessary amount must be exchanged between participants (e.g., shipping address).
  - No trust is required between the people (other than the Merchant sending the item), like a cash purchase in many ways.
  - The money is owned directly by the individuals.
  - The Bitcoin ledger is depicted in dollars for simplicity, but in reality, it is BTC.
  - We simulate a single transaction being broadcast, but in reality, multiple transactions are pending in the network, and blocks include thousands of transactions at once. Nodes also verify that no double-spend transactions are pending (I would discard all but one in this case).
- Cheating scenarios:
  - What if the customer did not have $25 BTC?
    - They would not be able to create the transaction because “unlocking” and “ownership” are the same thing, and computers check that the transaction is properly signed; otherwise, they reject it
  - What if the randomly chosen computer attempts to “change the ledger”?
    - The block would be rejected, as every other computer has a complete history and would notice the change, violating one of their rules.
    - Random Computer would not get a reward, and no transactions from their block would be finalized.

## Knowledge assessment

<chapterId>1461f064-933d-50ea-8935-324b68ec5d5f</chapterId>

### KA Classroom discussion

Discuss some oversimplifications made in the classroom exercise under the second scenario and describe what the actual Bitcoin system does in more detail.

### KA Vocabulary review

Define the following key terms introduced in the prior section:

- Node
- [Mempool](https://planb.academy/resources/glossary/mempool)
- [Difficulty](https://planb.academy/resources/glossary/difficulty) Target
- Block

**Discuss the meaning of some additional terms as a group:**

Blockchain, Transaction, Double-Spend, Byzantine Generals’ Problem, [Mining](https://planb.academy/resources/glossary/mining), Proof of Work (PoW), [Hash Function](https://planb.academy/resources/glossary/hash-function), Block Reward, Blockchain, Longest Chain, 51% Attack, Output, Output Lock, Change, [Satoshis](https://planb.academy/resources/glossary/satoshi-sat), Public/Private Key, Address, Public-Key [Cryptography](https://planb.academy/resources/glossary/cryptography), [Digital Signature](https://planb.academy/resources/glossary/digital-signature), Wallet

# Introducing BTCPay Server

<partId>9c8a2d0c-9ba1-5c39-874c-f9eaf1bba663</partId>

## Understanding BTCPay Server login screen

<chapterId>14aad54c-9bd8-54f2-9455-178b8ae63408</chapterId>

### Working with BTCPay Server

The objective of this course block is to gain a general understanding of BTCPay Server software. In a shared environment, it’s recommended to follow the instructor’s demonstration and refer to the BTCPay Server Coursebook to follow along with the teacher. You will learn how to create a wallet through multiple methods. Examples include Hot wallet setups and [hardware wallets](https://planb.academy/resources/glossary/hardware-wallet) connected through BTCPay Server Vault. These objectives occur in the Demo environment, displayed and given access to by your course instructor.

If you follow this course by yourself, you can find a list of third-party hosts for Demo purposes at https://docs.btcpayserver.org/Deployment/ThirdPartyHosting/. We strongly advise against using these third-party options as production environments; however, they serve the right purpose for introducing the use of Bitcoin and BTCPay Server.

As a BTCPay Server rockstar trainee, you might have previous experience setting up a Bitcoin node. This course is specifically tailored to the BTCPay Server Software stack.

Many of the options in BTCPay Server exist in some form or another in other Bitcoin Wallet-related software.

### BTCPay Server Login screen

As you are welcomed to the Demo environment, you are asked to ‘Login’ or ‘Create your account.’ Server administrators may disable the feature of creating new accounts for security reasons. BTCPay Server logos and button colors can be changed because BTCPay Server is Open Source Software. A Third-party host can White-label the software and change the entire look.

![BTCPay Server sign-in screen with email and password fields, the Sign in button and a Create your account link](assets/en/001.webp)

### Create an Account window

Creating accounts on BTCPay Server requires valid Email address strings; example@email.com would be a valid string for Email.

The password needs to be at least 8 characters long, including letters, numbers, and characters. After setting the password once, you will have to verify that the password is the same as what was typed in the first password field.

When both the Email and Password fields are properly filled in, click on the ‘Create Account’ button. This will save the Email and password on the instructor’s BTCPay Server instance.

![BTCPay Server Create account form: email, password and confirm password fields above the Create account button](assets/en/002.webp)

**!Note!**

If you follow this course independently, creating this account would likely be done on a third-party host; therefore, we again emphasise that these should not be used as production environments, but only for training purposes.

### Account Creation by BTCPay Server Administrator

The Administrator of the BTCPay Server Instance can also create accounts for BTCPay Server. The Administrator of the BTCPay Server instance can click on ‘Server Settings’ (1), click on the ‘Users’ tab (2), and click the “+ Add User” button (3) in the top right of the Users tab. In Objective (4.3), you will learn more about the administrator control of Accounts.

![BTCPay Server Server Settings, Users tab: the list of user accounts and the Add User button at top right](assets/en/003.webp)

As an administrator, you would need the user’s Email address and set a standard password. It is recommended that the Administrator inform the user to change this password before using the account for security reasons. If the Administrator does not set a Password and SMTP has been configured on the server, the user will receive an email with an invitation link to create their account and set a password themselves.

### Example

When following the course with an instructor, follow the link provided by the instructor and create your account on the Demo environment. Ensure your email address and password are saved securely; you will need these login credentials for the rest of the demo objectives in this course.

Your instructor may have gathered the email address upfront and sent an invitation link before this exercise. If instructed, check your Email.

When taking the course without an instructor, create your account using the BTCPay Server demo environment; go to

https://mainnet.demo.btcpayserver.org/login.

This account should only be used for demonstration/training purposes and never for business.

### Skill Summary

In this section, you learned the following:

- How to create an account on a hosted server through the interface.
- How a server administrator can manually add users in the server settings.

### Knowledge assessment

#### KA Conceptual Review

Give reasons why using a Demo Server is a bad idea for production purposes.

## Managing user account(s)

<chapterId>b58ca6ee-b7fc-5e81-a6aa-c8ff212b4c55</chapterId>

### Account Management on BTCPay Server

After a store owner has created their account, they can manage it in the Bottom Left of the BTCPay Server UI. Underneath the Account button, there are multiple higher-level settings.

- Dark/Light mode.
- Hide Sensitive Info toggle.
- Manage Account.

![BTCPay Server Account menu: Dark theme, the Hide Sensitive Info toggle, Manage Account and Logout](assets/en/004.webp)

### Dark and Light mode

Users of BTCPay Server can choose between a Light or Dark mode version of the UI. Customer-facing pages won’t change. They use customer-preferred settings regarding dark or light mode.

### Hide Sensitive Info Toggle

The Hide Sensitive Info button provides a quick and simple layer of security. Whenever you need to operate your BTCPay Server, but there might be people lurking over your shoulder in a public space, turn on Hide Sensitive Info, and all the values in BTCPay Server will be hidden. One might be able to look over your shoulder, but can no longer see the values you are dealing with.

### Manage Account

Once the user account has been created, this is where to manage passwords, 2FA, or API keys.

### Manage Account - Account

Optionally update your account with a different Email address. To ensure your email address is correct, BTCPay Server allows you to send a verification email. Click save if the user sets a new email address and confirms the verification worked. The username remains the same as the previous Email.

A user may decide to delete their whole account. This can be done by clicking the delete button on the Account tab.

![BTCPay Server Manage Account page: username and email fields, a Send verification email button, Save and Delete Account](assets/en/005.webp)

**!Note!**

After changing the Email, the username for the account will not change. The previously given Email Address will stay the Login name.

### Manage Account - Password

A student may want to change their password. He can do this by going to the Password tab. Here, he is required to type his old password and can change it to a new one.

![BTCPay Server Change your password form: current password, new password and confirmation, then Update Password](assets/en/006.webp)

### Two-Factor Authentication (2fa)

To limit the consequences of a stolen password, you can use two-factor authentication (2FA), a relatively new security method. You can activate two-factor authentication via the Manage account and the tab for two-factor authentication. You must complete a second step after logging in with your username and password.

BTCPay Server supports two methods for enabling 2FA: Security devices (FIDO2 or LNURL Auth), which we recommend first, or app-based 2FA (Ente Auth, Aegis or another authenticator app).

### Two-Factor Authentication - App-based

Based on your mobile phone’s Operating System (Android or iOS), users can pick between the following apps;

1. Download a two-factor authenticator.
   - Ente Auth for [Android, iOS and desktop](https://ente.io/auth/)
   - Microsoft Authenticator for [Android](https://play.google.com/store/apps/details?id=com.azure.authenticator) or [iOS](https://apps.apple.com/us/app/microsoft-authenticator/id983156458)
   - Aegis Authenticator for [Android](https://getaegis.app/)
2. After downloading and installing the Authenticator App.
   - Scan the QR Code provided by BTCPay Server
   - Or enter the generated key by BTCPay Server manually into your Authenticator app.
3. The Authenticator app will provide you with a unique code. Enter the unique code in BTCPay Server to verify the setup, and click verify to complete the process.

![BTCPay Server app-based 2FA setup: authenticator apps to download, a QR code and key to scan, and the verification code field](assets/en/007.webp)

### Skill Summary

In this section, you learned the following:

- Account management options and the various ways to manage an account on a BTCPay Server instance.
- How to set up app-based 2FA.

### Knowledge assessment

#### KA Conceptual Review

Describe how app-based 2FA helps secure your account.

## Creating a new store

<chapterId>463b3634-b49f-5512-a711-3b2e096fc2e0</chapterId>

### Create your store wizard

When a new user logs into BTCPay Server, the environment is empty and needs a first store. The introduction wizard of BTCPay Server will give the user the option to ‘Create your store’ (1). A Store can be seen as a Home for your Bitcoin needs. A new BTCPay Server Node will start by synchronising the Bitcoin Blockchain (2). Depending on what infrastructure you run BTCPay Server on, this can range from a few hours to a few days. The instance's current version is shown in the bottom right corner of your BTCPay Server UI. This is useful for reference when troubleshooting.

![BTCPay Server welcome screen of a new instance: Create your store (1), the node sync status (2) and the version number (3)](assets/en/008.webp)

### Create your store wizard

Following this course will start with a slightly different screen from the previous page. As your instructor has prepared the Demo environment, the Bitcoin blockchain has been synchronized prior, and therefore, you will not see the nodes’ sync status.

A user may decide to delete their whole account. This can be done by clicking the delete button on the Account tab.

![BTCPay Server Create a new store form: store name (1), default currency USD (2), Kraken price source (3) and Create (4)](assets/en/009.webp)

**!Note!**

BTCPay Server accounts can create an unlimited number of stores. Each store is a wallet or “ home”.

### Example

Start by clicking on "Create your store".

![The Create your store button of the BTCPay Server store wizard](assets/en/010.webp)

This will create your first Home and dashboard for using BTCPay Server.

(1) After clicking "Create your store", BTCPay Server will require you to name the store; this can be anything useful to you.

![The empty Name field of the BTCPay Server new store form](assets/en/011.webp)

(2) A default store currency must be set next, either a fiat currency or one denominated in Bitcoin or Sats. For the demo environment, we will set it to USD.

![The Default currency field of the BTCPay Server new store form, set to USD](assets/en/012.webp)

(3) As a last parameter on the store setup, BTCPay Server requires you to set a "Preferred price source" to compare Bitcoin’s price against the current fiat price so your store displays the correct exchange rate between Bitcoin and the store-set fiat currency. We will stick with the default in the Demo example and set this to the Kraken exchange. BTCPay Server uses the Kraken API to check the exchange rates.

![The Preferred Price Source field of the new store form, set to Kraken, recommended from the default currency](assets/en/013.webp)

(4) Now that these store parameters have been set, click on the Create button, and BTCPay Server will create your first store’s dashboard, where the wizard will continue.

![The green Create button that finishes creating the store in BTCPay Server](assets/en/014.webp)

Congratulations, you have created your first store, and this rounds up this exercise.

![BTCPay Server dashboard of the new Educational store: store created, next steps Set up a wallet or a Lightning node](assets/en/015.webp)

### Skill Summary

In this section, you learned:

- Store creation and configuring a default currency, combined with price source preferences.
- Each "Store" is a new home separated from other stores on this installation of BTCPay Server.

# Introduction to Securing Bitcoin Keys

<partId>25da22d8-fd37-51c5-af2a-58b9f3b046b2</partId>

## Understanding Bitcoin Keys Generation

<chapterId>d162735b-847b-578e-83b8-a044ab703ec5</chapterId>

### What is involved in generating Bitcoin keys?

Bitcoin wallets, when created, create a so-called "[seed](https://planb.academy/resources/glossary/seed)". In the last objective, you created a "seed", The series of words generated before are also known as mnemonic phrases. The seed is used to derive individual Bitcoin Keys and used to send or receive Bitcoin. Seed phrases should never be shared with third parties or untrusted peers.

The seed generation is performed according to the industry standard known as the "Hierarchical Deterministic" (HD) framework.

![HD wallet structure: the seed gives one master extended key, from which purposes, networks, accounts, then receive and change addresses derive](assets/en/016.webp)

### Addresses

BTCPay Server is built to generate a new Address. This alleviates the problem of public key or Address reuse. Using the same Public key makes tracking your entire payment history very easy. Thinking of keys as one-time-use vouchers would significantly improve your privacy. We also use Bitcoin Addresses, do not confuse these with Public keys.

An Address gets derived from the Public key through a “hashing algorithm.” Most wallets and transactions, however, will display Addresses rather than those public keys. Addresses are, in general, shorter than public keys and usually begin with a `1`, `3`, or `bc1`, whereas public keys begin with `02`, `03`, or `04`.

- Addresses starting with `1.....` are still very common addresses. As mentioned in the chapter, "Using your Bitcoin keys," these are legacy addresses. This address type is meant for P2PKH transactions. P2Pkh uses Base58 encoding, which makes the address case-sensitive. Its structure is based on the public key with an additional digit as the identifier.

- Addresses starting with `bc1...` are slowly moving into the very common addresses. These are known as (native) [SegWit](https://planb.academy/resources/glossary/segwit) Addresses. These offer a better fee structure than the other mentioned Addresses. Native SegWit Addresses use Bech32 encoding and only allow for lowercase letters.

- Addresses starting with `3...` are commonly still used by exchanges for deposit addresses. These addresses are mentioned in the chapter "Using your Bitcoin keys," wrapped or nested SegWit addresses. However, they could also function as a "Multisig Address". When used as a SegWit address, there are some savings on [transaction fees](https://planb.academy/resources/glossary/transaction-fees), again, less so than Native SegWit. P2SH Addresses use Base58 encoding. This makes it case Sensitive, like the legacy address.

- Addresses starting with `2...` are Testnet addresses. They are meant to receive testnet bitcoin (tBTC). You should never mix this up and send Bitcoin to these addresses. For development purposes, you can generate a testnet wallet. There are multiple faucets online to get testnet Bitcoin. Never purchase Testnet Bitcoin. Testnet Bitcoin is mined. This might be a reason for a developer to use Regtest instead. This is a playground environment for developers, missing certain network components. Bitcoin is, however, very useful for development purposes.

### Public Keys

Public keys are less commonly used in practice today. Over time, Bitcoin users have been replacing them with Addresses instead. They do still exist and still get used occasionally. Public keys are, in general, much longer strings than addresses. Just like with addresses, they start with a specific identifier.

- First, `02...` and `03...` are very standard public key identifiers encoded in SEC format. These can be processed and turned into addresses for receiving, used for creating multi-sig addresses, or to verify a signature. Early-day Bitcoin transactions used public keys as part of P2PK transactions.

- HD wallets, however, use a different structure. `xpub...`, `ypub...` or `zpub...` are called extended public keys, or [xpubs](https://planb.academy/resources/glossary/xpub). These keys are used to derive many public keys as part of the HD wallet. As your xpub holds the records of your entire history, meaning past and future transactions, never share these with untrusted parties.

### Skill Summary

In this section, you learned the following:

- The differences between addresses and public key data types and the benefits of using addresses over public keys.

### Knowledge assessment

Describe the benefit of using fresh addresses for each transaction compared to address reuse or public key methods.

## Securing keys with a hardware wallet

<chapterId>c54a6d61-5a43-5fdb-93ae-c6750de9c612</chapterId>

### Storing Bitcoin Keys

After generating a seed phrase, the list of 12 - 24 words generated in this book requires proper backups and security, as these words are the only way to recover access to a wallet. The structure of HD wallets and how it generates addresses deterministically using a single seed means that all your created addresses will be backed up using this one list of mnemonic words, which represents your seed or recovery phrase.

Keep your recovery phrase secure. If accessed by someone, specifically with malicious intent, they can move your funds. Keeping the seed safe and secure, while also remembering that it is mutual between them. There are several methods for storing Bitcoin [private keys](https://planb.academy/resources/glossary/private-key), each with its own benefits and disadvantages, in terms of security, privacy, convenience, and physical storage. Due to the importance of private keys, Bitcoin users tend to store and safely keep these keys in “self-custody” rather than using “custodial” services like banks. Depending on the user, they must use either a Cold storage solution or a Hot wallet.

### Hot and Cold storage of Bitcoin keys

Usually, bitcoin wallets are denominated in a Hot Wallet or a [Cold Wallet](https://planb.academy/resources/glossary/cold-wallet). Most trade-offs lie in convenience, ease of use, and security risks. Each of these methods can also be seen in a custodian solution. However, trade-offs here are mostly security and privacy-based and go beyond the scope of this course.

### Hot wallet

Hot wallets are the most convenient way of interacting with Bitcoin through mobile, web, or desktop software. The wallet is always connected to the internet, enabling users to send or receive Bitcoin. This, however, is also its weakness; the wallet, as it is always online, is now more vulnerable to attacks by hackers or malware on your device. In BTCPay Server, hot wallets store the private keys on the instance. Anyone accessing your BTCPay Server store could potentially steal funds from this address if they are malicious. When BTCPay Server runs in a hosted environment, you should always consider this in your security profile and preferably not use a hot wallet in such a case. When BTCPay Server is installed on hardware owned and secured by you, the risk profile significantly lowers, but it never completely disappears.

### Cold Wallet

Individuals move their private keys into a cold wallet because it can isolate them from the internet, thereby protecting their funds from potential online threats. Removing the internet connection from the equation reduces the risk of malware, spyware, and SIM swaps. Cold storage is believed to be superior to hot storage for security and autonomy, provided adequate precautions are taken to prevent losing the Bitcoin private keys. Cold storage is most suitable for large amounts of Bitcoin, which are not intended to be spent often due to the wallet setup’s complexity.

There are various methods of storing Bitcoin keys in cold storage, from paper wallets to brain wallets, hardware wallets, or, from the beginning, a wallet file. Most wallets use [BIP](https://planb.academy/resources/glossary/bip) 39 to generate the seed phrase. However, within the Bitcoin Core software, a consensus has yet to be reached on its use. Bitcoin Core software will still generate a Wallet.dat file, which you need to store in a secure offline location.

### Skill Summary

In this section, you learned:

- The differences between hot and cold wallets in terms of functionality and their trade-offs.

### Knowledge Assessment Conceptual Review

- What is a wallet?

- What's the difference between hot and cold wallets?

- Describe what is meant by "generating a wallet"?

## Using your Bitcoin keys

<chapterId>bff488de-5052-56e6-b696-97e896f762ae</chapterId>

### BTCPay Server Wallet

BTCPay Server consists of the following standard wallet features:

- Transactions
- Send
- Receive
- Rescan
- Pull Payments
- Payouts
- [PSBT](https://planb.academy/resources/glossary/psbt)
- General settings

### Transactions

Administrators can see the incoming and outgoing transactions for the on-chain wallet connected to this specific store in the transactions view. Each transaction has a distinction between the received and sent amounts. Received will be green, and outgoing transactions will be red. Within the BTCPay Server transaction view, administrators will also see a set of standard [labels](https://planb.academy/resources/glossary/label).

| Transaction Type | Description                                          |
| ---------------- | ---------------------------------------------------- |
| App              | Payment was received through an app-created invoice  |
| invoice          | Payment was received through an invoice              |
| [payjoin](https://planb.academy/resources/glossary/payjoin)          | UTXO was part of a payjoin transaction               |
| payjoin-exposed  | [UTXO](https://planb.academy/resources/glossary/utxo) was exposed through an invoice payjoin proposal |
| payment-request  | Payment was received through a payment request       |
| payout           | Payment was sent through a payout or refund          |

### How to Send

BTCPay server’s send function sends transactions from your BTCPay Server on-chain wallet. BTCPay Server allows for multiple ways of signing your transactions to spend funds. A transaction can be signed with;

- Hardware Wallet
- Wallets supporting PSBT
- HD private key or recovery seeds.
- Hot Wallet

#### Hardware wallet

BTCPay Server has built-in hardware wallet support, allowing you to use your hardware wallet with BTCPay Vault without leaking information to third-party apps or servers. The hardware wallet integration within BTCPay Server enables you to import your hardware wallet and spend incoming funds with a simple confirmation on your device. Your private keys never leave the device, and all funds are validated against your full node, ensuring no data leakage.

#### Signing with a wallet supporting PSBT

PSBT (Partially Signed Bitcoin Transactions) is an interchange format for Bitcoin transactions still need to be fully signed. PSBT is supported in BTCPay Server and can be signed with compatible hardware and software wallets.

The construction of a fully signed Bitcoin transaction goes through the following steps:

- A PSBT gets constructed with specific inputs and outputs, but no signatures
- The exported PSBT can be imported by a wallet that supports this format
- The transaction data can be inspected and signed using the wallet
- The signed PSBT file gets exported from the wallet and imported with BTCPay Server
- BTCPay Server produces the final Bitcoin transaction
- You verify the result and broadcast it to the network

#### Signing with HD Private Key or mnemonic seed

If you have created a wallet before using BTCPay Server, you can spend the funds by inputting your private key into an appropriate field. Set a proper "AccountKeyPath" in wallet> Settings; otherwise, you cannot spend.

#### Signing with a hot wallet

If you created a new wallet when setting up your store and enabled it as a hot wallet, it will automatically use the seed stored on a server to sign.

### RBF (Replace-By-Fee)

Replace-By-Fee (RBF) is a Bitcoin protocol feature that allows you to replace a previously broadcast transaction (while still unconfirmed). This allows randomizing your wallet’s transaction fingerprint or replacing it with a higher fee rate to move the transaction higher in the queue of confirmation (mining) priority. This will effectively replace the original transaction as the higher fee rate will be prioritized, and once confirmed, it will invalidate the original one (no double spend).

Press the "Advanced Settings" button to view the RBF options.

![BTCPay Server send Advanced settings: the Allow fee increase (RBF) menu with Randomize for higher privacy, Yes and No](assets/en/017.webp)

- Randomize for higher privacy, allows the transaction to be replaced automatically for randomization of the transaction fingerprint.
- Yes, flag transaction for RBF and be replaced explicitly (Not replaced by default, only by input)
- No, do not allow the transaction to be replaced.

### Coin Selection

Coin selection is an advanced privacy-enhancing feature that allows you to select coins you want to spend when crafting a transaction. For example, paying with coins that are fresh from a conjoin mix.

Coin selection works natively with the wallet labels feature. This lets you label incoming funds for smoother UTXO management and spending.

BTCPay Server supports BIP-329 for label management. If you transfer from a wallet that supports BIP-329 and have set labels, BTCPay Server will recognize and import them automatically. When migrating servers, this information can also be exported and imported into the new environment.

### How to Receive

When clicking on the receive button in BTCPay Server, it generates an unused address that can be used to receive payments. Administrators may also generate a new address by creating a new “Invoice.”

BTCPay Server will always prompt you to generate the following available address to prevent address reuse. After clicking “Generate next available BTC Address,” BTCPay Server generated a new address and QR. It also allows you to directly set a Label to the address for better management of your addresses.

![BTCPay Server Receive BTC screen with the Generate next available BTC address button](assets/en/018.webp)

![BTCPay Server Receive BTC screen showing a new address and its QR code, a Labels field and Generate another address](assets/en/019.webp)

#### Re-scan

The Rescan feature relies on Bitcoin Core 0.17.0’s “Scantxoutset” to scan the current state of the blockchain (called UTXO Set) for coins belonging to the configured derivation scheme. A wallet rescan addresses two common issues that BTCPay Server users frequently encounter.

1. Gap limit problem - Most third-party wallets are light wallets that share a node between many users. Light and full node-reliant wallets limit the number (typically 20) of addresses without a balance they track on the blockchain to prevent performance issues. BTCPay Server generates a new address for every invoice. With the above in mind, after BTCPay Server generates 20 consecutive unpaid invoices, the external wallet stops fetching the transactions, assuming no new transactions occurred. Your external wallet won’t show them once invoices are paid on the 21st, 22nd, etc. On the other hand, internally, the BTCPay Server wallet tracks any address it generates, along with a significantly higher gap limit. It does not rely on a third party and can always show a correct balance.
2. The gap limit solution - If your [external/existing wallet](https://docs.btcpayserver.org/WalletSetup/#use-an-existing-wallet) allows gap-limit configuration, the easy fix is to increase it. However, the majority of wallets do not allow this. The only wallets that currently support gap-limit configuration that we are aware of are Electrum, Wasabi, and Sparrow Wallet. Unfortunately, you are likely to encounter a problem with many other wallets. For the best user experience and privacy, consider using the BTCPay Server's internal wallet instead of external wallets.

#### BTCPay Server uses “mempoolfullrbf=1”

BTCPay Server uses “mempoolfullrbf=1”; we have added this as the default to your BTCPay Server setup. However, we have also made it a feature you can disable yourself. Without “mempoolfullrbf=1,” if a customer double-spends a payment with a transaction not signaling RBF, the Merchant would only know after confirmation.

An administrator may want to opt out of this setting. By the following string, you can change the default setting.

```
BTCPAYGEN_EXCLUDE_FRAGMENTS="$BTCPAYGEN_EXCL UDE_FRAGMENTS;opt-mempoolfullrbf"
. btcpay-setup.sh -i
```

### BTCPay Server Wallet settings

Wallet settings within BTCPay Server provide a clear and concise overview of your wallet's general settings. All these settings are pre-filled if the wallet was created with BTCPay Server.

![BTCPay Server BTC Wallet Settings of a watch-only wallet, with the Actions menu open: rescan, prune, register, replace, remove](assets/en/020.webp)

Wallet settings within BTCPay Server provide a clear and concise overview of your wallet's general settings. All these settings are pre-filled if the wallet was created with BTCPay Server. BTCPay Server’s wallet settings start with the wallet status. Is it a Watch-only or a Hot wallet? Depending on the wallet type, actions may vary, including rescanning the wallet for missing transactions, pruning old transactions from the history, registering the wallet for payment links, or replacing and deleting the current wallet attached to the store. In BTCPay Server’s wallet settings, administrators may set a Label for the wallet for better wallet management. Here, the Administrator will also be able to see the Derivation Scheme, account key (xpub), Fingerprint, and Keypath. Payments in wallet settings have only two main settings. Payment is invalid if the transaction fails to confirm within (set minutes) after invoice expiration. Consider the invoice confirmed when the payment transaction has X amount of confirmations. Administrators can also set a toggle to display recommended fees at the payment screen or set a manual confirmation target in the number of blocks.

![BTCPay Server wallet settings: label, derivation scheme, account key (xpub), master fingerprint and account key path](assets/en/021.webp)

**!Note!**

If you follow this course independently, creating this account would likely be done on a third-party host. Therefore, we again suggest that these should not be used as production environments, but rather for training purposes only.

### Example

#### Set up a Bitcoin Wallet in BTCPay Server

BTCPay Server offers two methods for setting up a wallet. One way is to import an existing Bitcoin wallet. The import can be done by connecting a hardware wallet, importing a Wallet file, entering an Extended public key, scanning a wallet’s QR code, or, least favorably, entering a previously created Wallet recovery seed by hand. In BTCPay Server, it is also possible to create a new wallet. There are two possible ways of configuring BTCPay Server when generating a new wallet.

The hot wallet option in BTCPay Server enables features such as 'Payjoin' or 'Liquid'. There is, however, a drawback: the recovery seed generated for this Wallet will be stored on the server, where anyone with admin control could fetch it. As your private key is derived from your recovery seed, a malicious actor could gain access to your current and future funds!

To mitigate this risk in BTCPay Server, an Admin can set the value in Server Settings > Policies > "Allow non-admins to create hot wallets for their stores" to "no", as it is the default value. To enhance the security of those Hot wallets, the server administrator should enable 2FA authentication on accounts that are allowed to have hot wallets. Storing private keys on a public server is a dangerous practice and carries significant risks. Some are similar to Lightning Network risks (see the next chapter for Lightning Network risks).

The second option BTCPay Server offers in generating a new wallet is by creating a Watch-Only wallet. BTCPay Server will generate your private keys once. After the user confirms to have written down their Seed Phrase, BTCPay Server will wipe the private keys from the server. As a result, your store now has a Watch-only wallet connected to it. To spend the funds received on your watch-only Wallet, see chapter How to Send, either by using BTCPay Server Vault, PSBT (partially signed bitcoin transaction), or, least recommended, manually providing your seed phrase.

You created a new 'Store' in the last part. The installation wizard will continue by asking to "Set up a wallet" or "Set up a Lightning node". In this example, you will follow the "Set up a wallet" wizard process (1).

![BTCPay Server dashboard of the new Educational store, with Set up a wallet highlighted as step 1](assets/en/022.webp)

After clicking "Set up a wallet", the wizard will continue by requesting how you want to continue; BTCPay Server now offers the option to connect an existing Bitcoin wallet to your new store. If you don't have a wallet, BTCPay Server suggests creating a new one. This example will follow the steps for “create a new wallet” (2). Follow the steps to learn how to "Connect an existing wallet (1).

![BTCPay Server Let’s get started screen: Connect an existing wallet (1) or Create a new wallet (2)](assets/en/023.webp)

**!Note!**

If you take this course in a classroom, please note that the current example and seed we have generated are for educational purposes only. There should never be any substantial amount other than required throughout the exercises on these addresses.

(1) Continue the “New wallet” wizard by clicking on the "Create a new wallet" button.

![The Create a new wallet option of the BTCPay Server wallet wizard, highlighted as step 1](assets/en/024.webp)

(2) After clicking “Create a new wallet,” the next window in the wizard will give the options “Hot wallet” and “Watch-only wallet.” If you follow along with an instructor, your environment is a shared Demo, and you can only create a Watch-only wallet. Notice the difference between the two figures below. As you are in the Demo environment, following along with the instructor, create a "Watch-only wallet" and continue with the "New Wallet" wizard.

![BTCPay Server Choose your wallet option screen for an admin: Hot wallet (highlighted) or Watch-only wallet](assets/en/025.webp)

![BTCPay Server Choose your wallet option screen for a non-admin: Hot wallet greyed out, only Watch-only wallet available](assets/en/026.webp)

(3) Continuing the new wallet wizard, you are now in the Create BTC watch-only wallet section. Here, we get to set the wallet's "Address type." BTCPay Server allows you to pick your preferred Address type; as of the writing of this course, it is still recommended to use bech32 addresses. You can learn more in detail about addresses in the first chapter of this part.

- SegWit (bech32)
  - Native SegWit addresses start with `bc1q`.
  - Example: `bc1qXXXXXXXXXXXXXXXXXXXXXX`
- Legacy
  - Legacy addresses are addresses that start with the number `1`.
  - Example: `15e15hXXXXXXXXXXXXXXXXXXXX`
- Taproot (For advanced users)
  - Taproot addresses start with `bc1p`.
  - Example: `bc1pXXXXXXXXXXXXXXXXXXXXXXXX`
- SegWit wrapped
  - SegWit-wrapped addresses start with `3`.
  - Example: `37BBXXXXXXXXXXXXXXX`

Choose SegWit (recommended) as your preferred wallet address type.

![BTCPay Server Create BTC Watch-Only Wallet: the Address type menu with Segwit (Recommended), Segwit wrapped, Legacy and Taproot](assets/en/027.webp)

(4) When setting the parameter for the Wallet, BTCPay Server allows the users to set an optional passphrase through BIP39; be sure to confirm your password.

![BTCPay Server Create BTC Watch-Only Wallet, Advanced settings open: the optional BIP39 passphrase and its confirmation](assets/en/028.webp)

(5) After setting the Wallet’s Address type and possibly setting some advanced options, click Create, and BTCPay Server will generate your new Wallet. Note that this is the last step before generating your Seed phrase. Ensure you only do this in an environment where someone might not be able to steal the seed phrase by looking at your screen.

![BTCPay Server Create BTC Watch-Only Wallet: Segwit address type chosen (1), then the Create button (2)](assets/en/029.webp)

(6) In the following screen of the wizard, BTCPay Server shows you the Recovery seed phrase for your newly generated Wallet; these are the keys to recovering your Wallet and signing transactions. BTCPay Server generates a seed phrase of 12 words. These words will be erased from the server after this setup screen. This Wallet is specifically a Watch-only wallet. It is advised not to store this seed phrase digitally or by photographic image. Users may only go further in the wizard if they actively acknowledge that they wrote down their seed phrase.

![BTCPay Server Secure your recovery phrase screen: 12 numbered words, hidden here, and the box to confirm they are written down](assets/en/030.webp)

(7) After clicking Done and securing the newly generated Bitcoin seed phrase, BTCPay Server will update your store with the attached new Wallet and is ready to receive payments. In the User Interface, in the left navigation menu, notice how Bitcoin is now highlighted and activated under Wallet.

![Educational BTC Wallet in BTCPay Server: wallet settings updated (1) and Bitcoin now active under Wallets (2)](assets/en/031.webp)

### Example: Writing down a seed phrase

This is a particularly secure moment to use Bitcoin. As mentioned before, only you should have access to or knowledge about your seed phrase. As you follow along with an instructor and classroom, the seed generated should only be used in this course. Too many factors, including prying eyes from classmates, insecure systems, and others, make these keys only educational and untrustworthy. However, the keys generated should still be stored for course examples.

The first method we will use in this situation, which is also the least secure, is writing down the seed phrase in the proper order. A Seed phrase card is included in the course material provided to the student or can be found on the BTCPay Server GitHub. We will use this card to write down the words generated in the prior step. Make sure to write them down in the correct order. After you have written them down, check them against what was given by the software to make sure you wrote them down in the correct order. Once you have written it down, click the checkbox stating you have written down your seed phrase properly.

### Example: Storing a seed phrase on a Hardware Wallet

In this course, we touch on storing a seed phrase on a hardware wallet. Following this course with an instructor might sometimes include such a device. In the course, the guide materials have compiled a list of hardware wallets that would be suitable for this exercise.

We will use BTCPay Server vault and a Blockstream Jade hardware wallet in this example.

You can also follow along with a video guide on connecting a hardware wallet.
:::video id=8e61664b-e0c0-416d-8ef9-b631bf28ec4d:::

Download BTCPay Server Vault: https://github.com/btcpayserver/BTCPayServer.Vault/releases

Make sure you download the correct files for your specific system. Windows users should download the [BTCPayServerVault-2.0.5-setup.exe](https://github.com/btcpayserver/BTCPayServer.Vault/releases/download/Vault%2Fv2.0.5/BTCPayServerVault-2.0.5-setup.exe) package, Mac users download the [BTCPayServerVault-osx-x64-2.0.5.dmg](https://github.com/btcpayserver/BTCPayServer.Vault/releases/download/Vault%2Fv2.0.5/BTCPayServerVault-osx-x64-2.0.5.dmg), and Linux users should download [BTCPayServerVault-Linux-2.0.5.tar.gz](https://github.com/btcpayserver/BTCPayServer.Vault/releases/download/Vault%2Fv2.0.5/BTCPayServerVault-Linux-2.0.5.tar.gz)

After installing BTCPay Server Vault, start the software by clicking the icon on your Desktop. When BTCPay Server Vault is installed properly and started for the first time, it will ask permission to be used with Web Applications. It will ask to grant access to the specific BTCPay Server you work with. Accept these conditions. BTCPay Server Vault will now search for the Hardware device. Once the device is found, BTCPay Server will recognize that Vault is running and has fetched your device.

**!Note!**

Don't give your SSH keys or server admin account to anyone else apart from administrators when using a hot wallet. Anyone with access to these accounts will have access to the funds in the Hot Wallet.

### Skill Summary

In this section, you learned the following:

- The transaction view of the Bitcoin wallet and its various categorizations.
- Various options are available when sending from a Bitcoin wallet, from hardware to hot wallets.
- The gap limit problem faced when using most wallets, and how to correct this.
- How to generate a new Bitcoin wallet within BTCPay Server, including storing the keys in a hardware wallet and backing up the recovery phrase.

In this objective, you have learned how to generate a new Bitcoin wallet within BTCPay Server. We have not yet gone into how to secure or use those keys. In a quick overview of this objective, you have learned how to set up the first store. You have learned how to generate a Bitcoin Recovery Seed phrase.

### Knowledge Assessment Practical Review

Describe a method for generating keys and a scheme for securing them, along with the trade-offs/risks of the security scheme.

## BTCPay Server Lightning Wallet

<chapterId>1bbece7e-0197-57e6-a93a-561cf384d946</chapterId>

When a server administrator provisions a new BTCPay Server instance, they can set up a Lightning Network implementation, such as LND, Core Lightning, or Eclair; see Part Configuring BTCPay Server for more detailed installation instructions.

If followed along by a classroom, connecting a Lightning node to your BTCPay Server works through a Custom node. A user who is not a server administrator on BTCPay Server will not be able to use the internal Lightning node by default. This is to protect the server owner from losing their funds. Server administrators may install a plugin to grant access to their Lightning node through LNBank; this is outside the scope of this book. For more information on LNBank, refer to the official plugin page.

### Connect internal node (server administrator)

The Server Administrator can use BTCPay Server's internal Lightning Node. Regardless of the Lightning implementation, connecting to the internal Lightning node is the same.

Go to a previous setup store, and click on the "Lightning" wallet in the left menu. BTCPay Server gives two setup possibilities: using the Internal node (Server admin only by default) or a custom node (external connection). Server administrators can click on the "Use internal node" option. There is no need for any more configuration. Click the "save" button and notice the notification stating, "BTC Lightning node updated". The store has now successfully got Lightning network capabilities.

### Connect external node (server user/store owner)

By default, store owners are  not allowed to use the server administrator Lightning Node. The connection needs to be made to an external node, either a node owned by the store owner before setting up a BTCPay Server, an LNBank plugin if made available by the server administrator, or a custodian solution like Alby.

Go to a previous setup store, and click "Lightning" underneath wallets in the left menu. As store owners are not allowed to use the internal node by default, this option is grayed out. Using a custom node is the only option available by default for store owners.

BTCPay Server requires connection information; the pre-made (or custodian solution) will deliver this information specifically tailored to a Lightning implementation. Within the BTCPay Server, Store owners can use the following connections;

- C-lightning via TCPorUnixdomainsocketconnection.
- Lightning Charge via HTTPS
- Eclair via HTTPS
- LND via the REST proxy
- LNDhub via the REST API

![BTCPay Server custom Lightning node connection: an LNDhub connection string to Alby, partly blurred, and Test connection](assets/en/032.webp)

Click "test connection" to ensure you correctly entered the connection details. After the connection is confirmed to be good, click 'Save', and BTCPay Server shows that the store is updated with a Lightning Node.

### Managing internal Lightning node LND (Server administrator)

After connecting the internal Lightning Node, server administrators will notice new tiles on the Dashboard specifically for Lightning information.

- Lightning Balance
- BTC in channels
  - BTC opening channels
  - BTC local Balance
  - BTC remote balance
  - BTC closing channels
- BTC On-chain
  - BTC confirmed
  - BTC unconfirmed
  - BTC reserved
- Lightning Services
  - Ride the Lightning (RTL).

By clicking either on the Ride the Lightning Logo in the "Lightning services" tile or "Lightning" underneath wallets in the left menu, server administrators can reach RTL for Lightning node management.

**Note!**

Connecting the internal Lightning Node fails - If the internal connection fails, confirm:

1. The Bitcoin on-chain node is fully synchronized
2. The Internal lightning node is "Enabled" under "Lightning" > "Settings" > "BTC Lightning Settings"

If you are unable to connect to your Lightning node, you can try restarting your server, or read more details on BTCPay Server official documentation; https://docs.btcpayserver.org/Troubleshooting/. You cannot accept lightning payments in your store until your Lightning node appears "Online". Try to test your Lightning connection by clicking the "Public Node Info" link.

### Lightning wallet

Within the Lightning wallet option in the left menu bar, server administrators will find easy access to RTL, their Public node Info, and Lightning settings specific to their BTCPay Server store.

#### Internal node info

Server administrators can click on the internal node info to view their server status (Online/Offline) and connection string for Clearnet or [Tor](https://planb.academy/resources/glossary/tor).

![BTCPay Server internal node info for a BTC Lightning Node shown Online, with Clearnet and Tor tabs and a connection QR code](assets/en/033.webp)

#### Change connection

To change the external Lightning node, go to "Lightning Settings" and click "Change connection" (next to "Public Node info"). This resets the existing setup. Enter the new node details, click Save, and the store will update accordingly.

![BTCPay Server BTC Lightning Settings for a custom LNDhub node, with the Change connection link highlighted](assets/en/034.webp)

#### Services

If the server administrator decides to install multiple services for the Lightning implementation, they will be listed here. With a standard LND implementation, administrators will have Ride The Lightning (RTL) as a standard tool for node management.

#### BTC Lightning wallet settings

After adding the Lightning node to the store in a previous step, store owners can still choose to deactivate it for their store by using the Toggle at the top of the Lightning settings.

![BTCPay Server BTC Lightning Settings for a custom LNDhub node, with the Enabled toggle highlighted to turn Lightning on or off](assets/en/035.webp)

#### Lightning Payment options

Store owners can set the following parameters to enhance the Lightning experience for their customers.

- Display Lightning payment amounts in Satoshis.
- Add hop hints for private channels to the Lightning invoice.
- Unify on-chain and Lightning payment URL/QR codes at checkout.
- Set a description template for lightning invoices.

#### LNURL

Store owners can choose to either use or not use LNURL. A Lightning Network URL, or LNURL, is a proposed standard for interactions between Lightning Payer and payee. In short, an LNURL is a bech32 encoded URL prefixed with LNURL. The Lightning wallet is expected to decode the URL, contact the URL, and await a JSON object with further instructions, most notably a tag that defines the behavior of the LNURL.

- Enable LNURL
- LNURL Classic Mode
  - For wallet compatibility, Bech32 encoded (classic) vs cleartext URL (upcoming)
- Allow the payee to pass a comment.

### Example 1

#### Connect to Lightning with the internal node (Administrator)

This option is only available if you are the Administrator of this instance or if the Administrator has changed the default settings so that users can use the internal lightning node.

As an administrator, click on the Lightning Wallet in the left menu bar. BTCPay Server will ask you to select one of two options for connecting a Lightning Node: an Internal node or a custom external node. Click on "Use internal node" and then click "Save."

#### Managing your Lightning node (RTL)

After connecting to the internal Lightning node, BTCPay Server will update and show a notification "BTC Lightning node updated", confirming you have now connected Lightning to your store.

Managing the lightning node is a task for the server administrator. This involves the following:
- Manage transaction
- Managing liquidity
  - Inbound liquidity
  - Outbound liquidity
- Managing peers and channels
  - Connected peers
  - Channel fees
  - Channel status
- Making frequent backups of the channel states.
- Checking routing reports
- Alternatively, use services such as Loop.

All lightning node management is done as standard with RTL (assuming you are running on an LND implementation). Administrators can click on their Lightning Wallet in BTCPay Server and find a button to open RTL. The main Dashboard of BTCPay Server is now updated with the Lightning Network Tiles, including quick access to RTL.

### Example 2

#### Connect to lightning with Alby

When connecting with a custodian like Alby, store owners should first create an account and visit https://getalby.com/

![Alby home page, a Bitcoin and Nostr web companion, with the Add Browser Extension and Create Account buttons](assets/en/036.webp)

After creating the Alby account, go to your BTCPay Server store.

Step 1: Click 'Set up a Lightning node' on the Dashboard or 'Lightning' underneath wallets.

![BTCPay Server store dashboard with Set up a Lightning node and the Lightning entry under Wallets highlighted](assets/en/037.webp)

Step 2: Insert your Wallet connection credentials provided by Alby. On the Dashboard of Alby, click on Wallet. Here you will find "Wallet Connection Credentials". Copy these credentials. Paste the credentials from Alby into the Connection configuration field in BTCPay Server.

![BTCPay Server Connect to a Lightning node page using a custom node, with the connection configuration field highlighted](assets/en/038.webp)

Step 3: After providing BTCPay Server with the Connection details, click the "Test Connection" button to ensure the connection is working properly. Notice the "Connection to lightning node successful" message at the top of your screen. This confirms that everything is working as expected.

![BTCPay Server Connect to a Lightning node page showing a message that the connection to the Alby LNDhub node was successful](assets/en/039.webp)

Step 4: Click "Save," and your store is now connected to a Lightning node by Alby.

![BTCPay Server green Save button that stores the Lightning node connection](assets/en/040.webp)

**!Note!**

Never trust a custodian Lightning solution with more value than you are willing to lose.

### Skill Summary

In this section, you learned:

- How to connect an internal or external Lightning node
- The contents and function of various Lightning-related tiles in the Dashboard
- How to configure Lightning wallet using Voltage Surge or Alby

### Knowledge assessment Practical Review

Describe some of the various options for connecting a Lightning wallet to your store.

# BTCPay Server Interface

<partId>25e88b81-e1ab-515f-a035-09f2a3075556</partId>

## Dashboard overview

<chapterId>410ff28b-a272-5c91-93e0-48d5b28c53ab</chapterId>

BTCPay Server is a modular software package. However, there are standards that every BTCPay Server must adhere to, and these standards will govern the interaction between the Administrator and users. Starting with the Dashboard. The main entry point of every BTCPay Server after logging in. The Dashboard provides an overview of your store's performance, the wallet's current balance, and the transactions from the last 7 days. As it is a modular view, Plugins may utilize this view for their benefit and create their tiles on the Dashboard. For this course, we will only discuss standard plugins and apps, along with their respective views, throughout BTCPay Server.

### Dashboard Tiles

Within the main view of the BTCPay Server dashboard are a couple of standard tiles available. These tiles are designed for the Store owner or Administrator to manage their store quickly in one overview.

- Wallet balance
- Transaction activity
- Lightning Balance (if Lightning is enabled on the store)
- Lightning Services (if Lightning is enabled on the store)
- Recent transactions.
- Recent Invoices
- Current active Crowdfunds
- Store performance / top-selling items.

### Wallet balance

The Wallet Balance tile gives a quick overview of your wallet’s funds and performance. It can be viewed in either BTC or Fiat currency in a Weekly, monthly, or yearly graph.

![BTCPay Server Wallet Balance dashboard tile: a weekly balance graph, switchable between BTC and USD and between 1W, 1M and 1Y](assets/en/041.webp)

### Transaction activity

Next to the Wallet Balance tile, BTCPay Server shows a quick overview of Payouts pending, the number of Transactions in the last 7 days, and if your store has issued any refunds. Clicking on the Manage button brings you into management for pending payouts (learn more about payouts in BTCPay Server - Payments chapter).

![BTCPay Server dashboard tile counting pending payouts, transactions in the last 7 days and refunds issued, with a Manage link](assets/en/042.webp)

### Lightning Balance

This is only visible when Lightning is activated.

When the Administrator has allowed Lightning network access, BTCPay Server dashboard now has a new tile with your Lightning node information. How much BTC is in channels, how this is balanced locally or remotely (inbound or outbound liquidity), if channels are closing or opening, and how much bitcoin is held on-chain on the lightning node.

![BTCPay Server Lightning Balance dashboard tile: BTC in channels with local and remote balance, and BTC held on-chain](assets/en/043.webp)

### Lightning Services

This is only visible when lightning is active.

Next to seeing your Lightning balance on BTCPay Server dashboard, administrators will also see the tile for Lightning Services. Here, administrators can find quick buttons for tools they use to manage their Lightning node; for example, Ride the Lightning is one of the standard tools with BTCPay Server for Lightning node management.

![BTCPay Server Lightning Services dashboard tile with the Ride The Lightning icon and a Node Info link](assets/en/044.webp)

### Recent Transactions

The Recent Transactions tile displays your store’s most recent transactions. With one click, the Administrator of the BTCPay Server instance can now see the latest transaction and see if attention is needed towards it.

![BTCPay Server Recent Transactions dashboard tile listing the latest transactions with date, ID and amount, and a View All link](assets/en/045.webp)

### Recent invoices

The Recent Invoices tile displays the 5 latest invoices generated by your BTCPay Server, including Status and invoice amount. The tile also includes a "View all" button to access the full Invoice overview easily.

![BTCPay Server Recent Invoices dashboard tile listing the latest invoices with date, ID, status and amount, and a View All link](assets/en/046.webp)

### Point Of Sale and Crowdfunds

As BTCPay Server delivers a set of standard plugins or apps, Point Of Sale and Crowdfund are the two main plugins of BTCPay Server. With every store and wallet, a BTCPay Server user may generate as many Point Of Sales or Crowdfunds as they see fit. Each will create a new dashboard tile showing the plugins’ performance.

![BTCPay Server dashboard tiles for a Point of Sale app: a weekly sales graph with a Manage link and a Top Items list](assets/en/047.webp)

Notice the slight difference between a Point of Sale and Crowdfund tile. The Administrator sees the top items sold in the Point of Sales tile. In the Crowdfund tile, this becomes Top Perks. Both tiles have quick buttons to manage the respective app and view recent invoices created by top items or top perks.

![BTCPay Server dashboard tiles for a Crowdfund app: a weekly contributions graph with a Manage link and a Top Perks list](assets/en/048.webp)

**!?Note!?**

Balance graphs and recent transactions are only available for on-chain payment methods. Information about Lightning Network balances and transactions is on the to-do list. As of BTCPay Server Version 1.6.0, basic Lightning Network balances are available.

### Skill Summary

In this section, you learned the following:

- The core layout of tiles on the main landing page is known as the Dashboard.
- A basic understanding of the contents of each tile.

### Knowledge Assessment Review

List as many tiles from memory as you can from the Dashboard.

## BTCPay Server - Store settings

<chapterId>e8faef7b-278d-550e-a511-bc3a442daf64</chapterId>

Within the BTCPay Server software, we are aware of two types of settings. BTCPay Server Store-specific settings, the settings button found in the left menu bar below the Dashboard, and BTCPay Server settings, found at the bottom of the menu bar, right above Account. The BTCPay Server Server-specific settings can only be viewed by Server administrators.

The store settings consist of many tabs to categorize each set of settings.

- General
- Rates
- Checkout Appearance
- Access Tokens
- Users
- Roles
- Webhooks
- Payout Processors
- Emails
- Forms

### General

In the General Settings tab, store owners set their branding and payment defaults. At the initial setup of the store, a store name was given; this will be reflected in the General settings under Store Name. Here, the store owner can also set their website to match branding and a Store ID for the Administrator to recognize in the database.

#### Branding

As BTCPay Server is FOSS, a store owner can do custom branding to match their store. Set the brand color, store your brand’s logos, and add custom CSS for public/customer-facing pages (Invoices, Payment Requests, Pull payments)

#### Payment

In the payments settings, store owners can set their store's default currency (either Bitcoin or any fiat currency).

#### Allow anyone to create invoices

This setting is meant for developers or builders on top of BTCPay Server. With this setting enabled for your store, it allows the outside world to create invoices on your BTCPay Server instance.

#### Add additional Fee (network fee) to invoices

A feature within BTCPay to protect merchants from dust attacks or clients from incurring a high cost in fees later on when the merchant needs to move a large amount of bitcoin at once. For example, the customer created an invoice for 20$ and paid it partially, paying 1$ 20 times until the invoice was fully paid. The merchant now has a larger transaction, which increases the mining cost if the merchant decides to move those funds later. By default, BTCPay applies an additional network cost to the total invoice amount to cover that expense for the merchant when the invoice is paid in multiple transactions. BTCPay offers several options to customize this protection feature. You can apply a network fee:

- Only if the customer makes more than one payment for the invoice (In the above example, if the customer created an invoice for 20\$ and paid 1\$, the total invoice due is now 19\$ + the network fee. The network fee is applied after the first payment)
- On every payment (including the first payment, in our example, the total will be 20\$ + network fee right away, even on the first payment)
- Never add network fee (disables the network fee entirely)

While it protects from dust transactions, it can also reflect negatively on businesses if not communicated properly. Customers may have additional questions and think you are overcharging them.

#### Invoice expires if the full amount has not been paid after?

The invoice timer is set to 15 minutes by default. The timer serves as a protection mechanism against volatility, as it locks the Bitcoin amount according to the Bitcoin-to-fiat exchange rates. If the customer does not pay the invoice within the defined period, the invoice is considered expired. The invoice is considered "paid" as soon as the transaction is visible on the blockchain (with zero confirmations), and is "complete" when it reaches the number of confirmations the merchant has defined (usually 1-6). The timer is customizable by minutes.

#### Consider the invoice paid even if the paid amount is X% less than expected?

When a customer uses an exchange wallet to pay directly for an invoice, the exchange takes a small fee. This means that such an invoice is not considered fully completed. The invoice is marked as "paid partially". You can set the percentage rate here if a merchant wants to accept underpaid invoices.

### Rates

In BTCPay Server, when an invoice gets generated, it always needs the most up-to-date and accurate Bitcoin-to-fiat price. When creating a new store in BTCPay Server, administrators are asked to set their preferred price source. After the store is set up, store owners can change their price source in this tab at any time.

#### Advanced rate rule scripting

Mainly used by power users. If toggled on, store owners can create scripts around price behavior and how to charge their customers.

#### Testing

A quick testing place for your preferred currency pairs. This feature also includes the ability to check default currency pairs via a REST query.

### Checkout Appearance

The Checkout Appearance tab begins with invoice-specific settings and a default payment method, and enables specific payment methods when the set requirements are met.

#### Invoice settings

Default payment methods. The BTCPay Server, in its standard configuration, offers three options.

- BTC (on-chain)
- BTC (LNURL-pay)
- BTC (Off-chain & Lightning)

We can set parameters for our store, where a customer will only interact with Lightning when the price is less than X amount, and vice versa for On-chain transactions, when X is greater than Y, always present the On-chain payment option.

![BTCPay Server Invoice Settings: default payment method on checkout and on-chain or off-chain enabled only above a set amount](assets/en/049.webp)

#### Checkout

As of BTCPay Server release 1.7, a new Checkout interface, Checkout V2, was introduced. Since release 1.9 was standardized, administrators and store owners can still set the checkout to the previous release. By using the toggle "Use the classic checkout", a store owner can revert the store to its previous checkout experience. BTCPay Server also has a select set of presets for Online commerce or an in-store experience.

![BTCPay Server checkout preset menu offering Online, for the customer’s device, or In-store, for the merchant’s device](assets/en/050.webp)

When a customer interacts with the store and generates an invoice, there is an expiration time for the invoice. By default, BTCPay Server sets this to 15 minutes, and administrators can adjust it to their preference. The checkout page can further be customized by checking the following parameters:

- Celebrate payment by showing confetti
- Show the store header (Name and logo)
- Show the "Pay in wallet" button
- Unify on-chain and off-chain payments URL/QRs
- Display Lightning payment amounts in Satoshis
- Auto-detect language on checkout

![BTCPay Server Checkout settings: the classic checkout toggle, an expiration timer and options such as confetti and store header](assets/en/051.webp)

When Auto-detect language is not set, BTCPay Server, by default, will display English. A store owner can change this default to their preferred language.

![BTCPay Server Default language on checkout drop-down set to English](assets/en/052.webp)

Click on the drop-down, and Store owners can set a Custom HTML title to be displayed on the checkout page.

![BTCPay Server field for a custom HTML title to display on the checkout page](assets/en/053.webp)

To ensure customers know their payment method, a store owner can explicitly set their checkout always to require users to choose their preferred payment method. Once the invoice is paid, BTCPay Server allows the customer to return to the webshop. Store owners can set this redirect to be automatically applied after the customer has paid.

![BTCPay Server checkout options to require the customer to choose the payment method and to redirect automatically once paid](assets/en/054.webp)

#### Public receipt

Within the public receipt settings, a store owner can set the receipt pages to be public, displaying the payment list on the receipt page and the QR code for the customer to access it easily.

![BTCPay Server Public receipt settings: a public receipt page for settled invoices, with its payment list and QR code](assets/en/055.webp)

### Access Tokens

Access tokens are used for pairing with certain e-commerce integrations or custom-built integrations.

![BTCPay Server Access Tokens page with a Create Token button, above the Legacy API Keys section with Revoke and Regenerate](assets/en/056.webp)

### Users

Store users are where the store owner can manage his staff members, their accounts, and access to the store. After staff members create their accounts, the store owner can add specific users to the store as Guest users or owners. To further define the staffer’s role, refer to the next section on “BTCPay Server Store settings - Roles.”

![BTCPay Server Store Users page: an e-mail field, a Guest or Owner role picker and an Add User button, above the user list](assets/en/057.webp)

### Roles

A store owner might not find the user’s standard roles significant enough. In the custom roles settings, a store owner can define the exact needs for each role in their business.

(1) To create a new role, click the "+ Add role" button.

![BTCPay Server Roles page: the server-wide Owner and Guest roles and their permissions, with the Add Role button highlighted](assets/en/058.webp)

(2) Enter a Role name, for example, "Cashier".

![BTCPay Server Create role form with Cashier entered as the role name](assets/en/059.webp)

(3) Configure the individual permissions for the role.

- Modify your stores.
- Manage exchange accounts linked to your stores.
  - View exchange accounts linked to your stores.
- Manage your pull payments.
- Create pull payments.
  - Create non-approved pull payments.
- Modify invoices.
  - View invoices.
  - Create an invoice.
  - Create invoices from the lightning nodes associated with your stores.
- View your stores.
  - View invoices.
  - View your payment requests.
  - Modify stores’ webhooks.
- Modify your payment requests.
  - View your payment requests.
- Use the lightning nodes associated with your stores.
  - View the lightning invoices associated with your stores.
  - Create invoices from the lightning nodes associated with your stores.
- Deposit funds to exchange accounts linked to your stores.
- Withdraw funds from exchange accounts to your store.
- Trade funds on your store’s exchange accounts.

When the role gets created, the name is fixed and cannot be changed after it is in edit mode.

![BTCPay Server Roles page with the new Cashier role and its permissions highlighted below the Owner and Guest roles](assets/en/060.webp)

### Webhooks

Within BTCPay Server, it's reasonably easy to make a new "Webhook". In the BTCPay Server Store settings - Webhooks tab, a store owner can easily create a new webhook by clicking on the "+ Create Webhook". Webhooks allow BTCPay Server to send HTTP events related to your store to other servers or ecommerce integrations.

![BTCPay Server Webhooks page with no webhooks yet and a Create Webhook button](assets/en/061.webp)

You're now in the view for creating a Webhook. Make sure you know your Payload URL and paste this into your BTCPay Server. While you pasted the payload URL, underneath it shows the webhook secret. Copy the webhook secret and provide it on the endpoint. When everything has been set, you can toggle in BTCPay Server to "Automatic redelivery." BTCPay Server will try to redeliver any failed delivery after 10 seconds, 1 minute, and up to 6 times after 10 minutes. You can toggle between every event or specify the events for your needs. Make sure to enable the webhook and hit the "Add webhook" button to save it.

![BTCPay Server Webhook Settings: payload URL, secret, automatic redelivery and Enabled toggles, events and an Add webhook button](assets/en/062.webp)

Webhooks are not meant to be compatible with the Bitpay API. There are two separate IPNs (in BitPay terms: "Instant Payment Notifications") in BTCPay Server.

- Webhookp
- Notifications

Only use the Notification URL when you create invoices through the Bitpay API.

### Payout Processors

Payout processors work together with the Payouts concept in BTCPay Server. A payout aggregator to batch multiple transactions and send them at once. With payout processors, a store owner can automate the batched payouts. BTCPay Server offers two methods of automated payouts: on-chain and Off-chain (LN).

The store owner can click and configure both payout processors separately. A store owner might only want to run the on-chain processor once every X hours, whereas the off-chain processor might run every few minutes. For On-chain, you may also set a target for which block it should be included. By default, this is set to 1 (or the next block available). Notice that setting the Off-chain payout processor only has the interval timer and no block target. Lightning network payments are instant.

![BTCPay Server On-Chain Payout Processor settings: an interval of 60 minutes and a fee block target of 1 block](assets/en/063.webp)
![BTCPay Server Lightning Payout Processor settings: only an interval of 60 minutes, with no block target](assets/en/064.webp)

Store owners can only configure the on-chain processor if they have a Hot wallet connected to their store.

![BTCPay Server error banner: the on-chain payout processor cannot run until a hot wallet is configured in the store](assets/en/065.webp)

After setting up a Payout processor, you can quickly remove or modify it by returning to the Payout processor tab in BTCPay Server Store settings.

**Note**

Payout processor on-chain - The on-chain payouts processor can only work on a store configured with a Hot wallet connected. If no hot wallet is connected, the BTCPay Server does not hold the wallet keys and won’t be able to process payouts automatically.

### Emails

BTCPay Server can use Emails for Notifications or, when set correctly, to recover accounts created on the instance. As standard, BTCPay Server does not send an email when the password is lost, for example.

![BTCPay Server store Emails settings: Email Rules with a Configure button, the Email Server form with Quick Fill, and a Testing section](assets/en/066.webp)

Before a store owner can set Email rules to trigger specific events in their store, they must first set up some basic email settings. BTCPay Server requires these settings to send emails for events related to your store or for password resets.

BTCPay Server made it easier to fill out this information by using the "Quick Fill" Option:

- Gmail.com
- Yahoo.com
- Mailgun
- Office365
- SendGrid

By using the quick fill option, BTCPay Server will pre-populate the fields for the SMTP server and port. Now, the store owner only needs to fill out their credentials, including an Email address, Login (which is usually equal to your email address), and their password. The advanced option in the BTCPay Server email settings is to Disable TLS Certificate security checks; by default, this is enabled.

![BTCPay Server Email Server form: a Quick Fill button, then SMTP server, port, sender’s address, login and password fields, and Save](assets/en/067.webp)

With Email rules, a store owner can set specific events to trigger emails to specific email addresses.

- Invoice Created
- Invoice Received Payment
- Invoice Processing
- Invoice Expired
- Invoice Settled
- Invoice Invalid
- Invoice Payment Settled

If the customer has provided an Email address, these triggers can also send the information to the customer. Store owners can pre-fill the Subject line to make it clear why this Email happened and what triggered it.

![BTCPay Server Email Rules form: an InvoiceCreated trigger, recipients, an option to email the buyer, a subject and a body](assets/en/068.webp)

### Forms

As BTCPay Server does not gather any data, a store owner might want to add a custom form to their checkout experience; this way, the store owner can collect additional information from their customer. BTCPay Server Form builder consists of two parts: a visual and more advanced code view of the forms.

When creating a new form, BTCPay Server opens a new window requesting basic information on what you want your new form to ask. At first, the store owner needs to give a clear name for their new form; this name cannot be changed after it is set.

![BTCPay Server Store Settings, Forms tab: no forms yet and the Create Form button](assets/en/069.webp)

After the store owner gives the form a name, you may also toggle the switch for "Allow form for public use" to ON, and it will turn green. This ensures the form is used in every customer-facing location. For example, if a store owner creates a separate invoice not through their Point Of Sale, they might still want to gather information from the customer. This toggle allows for that information to be collected.

![BTCPay Server Create Form page: a form named Tablenumber with “Allow form for public use” switched on](assets/en/070.webp)

Every form starts with at least 1 New form field. A store owner can pick what type of field it should be.

- Text
- Number
- Password
- Email
- URL
- Telephone numbers
- Date
- Hidden fields
- Fieldset
- A text area for open comments.
- Option selector

Every type comes with its parameters to fill. The store owner can set it to his liking. Below the first created field, store owners can add new fields to this form.

![BTCPay Server form editor: a first text field and its settings for type, label, name, default value, helper text, required and constant](assets/en/071.webp)

#### Advanced custom forms

BTCPay Server also allows you to build Forms in code. JSON, in particular. Instead of looking at the editor, store owners can click on the CODE button right next to the editor and get into the code of their Forms. In a field definition, only the following fields can be set; the values of the fields are stored in the metadata of the invoice:

| Field                 | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| .fields.constant      | If true, the .value must be set in the form definition, and the user will not be able to change the field's value. ( example: the form definition's version)                                                                                                                                                                                                                                                                                                       |
| .fields.type          | The HTML input type text, radio, checkbox, password, hidden, button, color, date, datetime-local, month, week, time, email, number, range, search, url, select, tel                                                                                                                                                                                                                                                                                                |
| .fields.options       | If .fields.type is select, the list of selectable values                                                                                                                                                                                                                                                                                                                                                                                                           |
| .fields.options.text  | The text displayed for this option                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| .fields.options.value | The value of the field if this option is selected                                                                                                                                                                                                                                                                                                                                                                                                                  |
| .fields.type=fieldset | Create a HTML fieldset around the children .fields.fields (see below)                                                                                                                                                                                                                                                                                                                                                                                              |
| .fields.name          | The JSON property name of the field as it will appear in the invoice's metadata                                                                                                                                                                                                                                                                                                                                                                                    |
| .fields.value         | The default value of the field                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| .fields.required      | if true, the field will be required                                                                                                                                                                                                                                                                                                                                                                                                                                |
| .fields.label         | The label of the field                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| .fields.helpText      | Additional text to provide an explanation for the field.                                                                                                                                                                                                                                                                                                                                                                                                           |
| .fields.fields        | You can organize your fields in a hierarchy, allowing child fields to be nested within the invoice’s metadata. This structure can help you better organize and manage the collected information, making it easier to access and interpret. For example, if you have a form that collects customer information, you can group the fields under a parent field called customer. Within this parent field, you might have child fields like name, Email, and address. |

The field name represents the JSON property name that stores the user-provided value in the invoice’s metadata. Some well-known names can be interpreted and modified to adjust the invoice’s settings.

| Field name       | Description            |
| ---------------- | ---------------------- |
| invoice_amount   | The invoice's amount   |
| invoice_currency | The invoice's currency |

You can pre-fill the fields of an invoice automatically by adding query strings to the form’s URL, such as "?your_field=value".

Here are some use cases for this feature:

- Assisting user input: Pre-fill fields with known customer information to make it easier for them to complete the form. For example, if you already know a customer’s email address, you can pre-fill the email field to save them time.
- Personalization: Customize the form based on customer preferences or segmentation. For instance, if you have different customer tiers, you can pre-fill the form with relevant data, such as their membership level or specific offers.
- Tracking: Track the source of customer visits using hidden fields and pre-filled values. For example, you can create links with pre-filled utm_media values for each marketing channel (e.g., Twitter, Facebook, Email). This helps you analyze the effectiveness of your marketing efforts.
- A/B testing: Pre-fill fields with different values to test different form versions, enabling you to optimize the user experience and conversion rates.

### Skill Summary

In this section, you learned the following:

- The layout and functions of the tabs in the Store Settings
- A multitude of options for fine-tuning the handling of underlying exchange rates, partial payments, slight underpayments, and more.
- Customize the checkout appearance, including price-dependent main chain vs. Lightning enablement on invoices.
- Manage levels of store access and permissions across roles.
- Configure automated emails and their triggers
- Create custom forms for gathering additional customer information at checkout.

### Knowledge Assessments

#### KA Review

What is the difference between Store Settings and Server Settings?

#### KA Hypothetical

Describe some options you might select in Checkout Appearance > Invoice Settings, and why.

## BTCPay Server - Server settings

<chapterId>1dd858a2-49ea-586b-9bc1-75a65f508df6</chapterId>

BTCPay Server consists of two different settings views. One is dedicated to Store settings, and the other to Server settings. The latter is only available to server administrators and not to store owners. Server administrators can add users, create custom roles, configure the email server, set policies, run maintenance tasks, check all services attached to BTCPay Server, upload files to the server, or check Logs.

### Users

As mentioned in the previous part, Server Administrators can invite users to their server by adding them to the Users tab.

### Server-wide custom Roles

BTCPay Server has two types of custom roles: store-specific custom roles and server-wide Custom roles in the BTCPay Server settings. Both hold a similar set of permissions; however, if set through the BTCpay Server Settings - Roles tab, the applied role will be server-wide and apply to multiple stores. Notice a "Server-wide" tag to the custom roles in Server settings.

![BTCPay Server Roles page: the server-wide Owner and Guest roles and their permissions, with the Add Role button highlighted](assets/en/072.webp)

### Server-wide custom Roles

Server-wide custom roles permission set;

- Modify your stores.
- Manage exchange accounts linked to your stores.
  - View exchange accounts linked to your stores.
- Manage your pull payments.
- Create pull payments.
  - Create non-approved pull payments.
- Modify invoices.
  - View invoices.
  - Create an invoice.
  - Create invoices from the lightning nodes associated with your stores.
- View your stores.
  - View invoices.
  - View your payment requests.
  - Modify stores’ webhooks.
- Modify your payment requests.
  - View your payment requests.
- Use the lightning nodes associated with your stores.
  - View the lightning invoices associated with your stores.
  - Create invoices from the lightning nodes associated with your stores.
- Deposit funds to exchange accounts linked to your stores.
- Withdraw funds from exchange accounts to your store.
- Trade funds on your store’s exchange accounts.

**!?Note!?**

When the role gets created, the name is fixed and cannot be changed after it is in edit mode.

### Email

The Server-wide Email settings look similar to those in the Store-specific email settings. However, this setup handles not only triggers for stores or administrator logs, but also triggers for other events. This Email setup also makes password recovery available on BTCPay Server at Login. It works similarly to the Store-specific settings; administrators can quickly fill in their Email parameters and enter their email credentials, allowing the server to send emails.

![BTCPay Server server Email settings filled by Quick Fill for Gmail, with the option to disable TLS certificate checks](assets/en/073.webp)

### Policies

BTCPay Server policy administrators can set various settings on topics such as Existing User settings, New User settings, Notification settings, and Maintenance settings. These are intended for registering new users as administrators or regular users, or for hiding the BTCPay Server from search engines by adding it to your server header.

![BTCPay Server Server Settings, Policies tab: user, notification, maintenance, plugin, customization and block explorer settings](assets/en/074.webp)

#### Existing user Settings

The options available here are separate from custom roles. These additional permissions may make a store or its owner vulnerable to attacks. Policies that may be added to existing users:

- Allow non-admins to use the internal Lightning node in their stores.
  - This would allow store owners to use the server Administrator’s Lightning node and, therefore, his funds! Beware, this is not a solution to giving access to Lightning.
- Allow non-admins to create hot wallets for their stores.
  - This would allow anyone with an account on your BTCPay Server instance to create Hot-wallets and store their recovery seed on the Administrator’s server. This might make the Administrator liable for holding third-party funds!
- Allow non-admins to import hot wallets for their stores.
  - Similar to the previous topic of creating Hot wallets, this policy allows importing a hot wallet, with the same dangers mentioned in the creating hot wallets section.

![BTCPay Server Existing User Settings: unticked options letting non-admins use the internal Lightning node or create or import hot wallets](assets/en/075.webp)

#### New user settings

We can set some important settings to manage new users coming to the server. We can set a confirmation email for new registrations, Disable new user creation through the login screen, and restrict non-admins' access to user creation over the API.

- Require a confirmation email for registration.
  - The server administrator must have set up an Email server.
- Disable new user registration on the server
- Disable non-admins' access to the user creation API endpoint.

By default, BTCPay Server has toggled "Disable new user registration on the server" and turned off non-admins' access to the user creation API endpoint. This is for security, so random people who stumble across your BTCPay login can’t create accounts.

![BTCPay Server New User Settings: new user registration and non-admin access to the user creation API disabled by default](assets/en/076.webp)

#### Notification Settings

![BTCPay Server Notification Settings: options to stop notifications popping up and to stop stores using the server’s email as backup](assets/en/077.webp)

#### Maintenance Settings

BTCPay Server is an Open Source project that lives on GitHub. Whenever BTCPay Server releases a new version of the software, Administrators can be notified that a new version is available. Administrators may also want to avoid search engines (such as Google, Yahoo, and DuckDuckGo) from indexing the BTCPay Server domain. As BTCPay Server is FOSS, developers worldwide may want to create new features. BTCPay Server has an experimental feature that, when toggled on, allows administrators to use features not intended for production, but rather for testing purposes.

- Check releases on GitHub and notify when a new BTCPay Server version is available.
- Discourage search engines from indexing this site
- Enable experimental features.

![BTCPay Server Maintenance Settings, all ticked: check GitHub for new releases, discourage search engines, enable experimental features](assets/en/078.webp)

#### Plugins

BTCPay Server can add Plugins and expand its feature set. The plugins, by default, are loaded from the BTCPay Server plugin-builder repository. An administrator, however, may choose to see plugins in a Pre-release state, and if the plugin developer allows it, the server administrator can now install beta versions of plugins.

![BTCPay Server Plugins policy: the plugin-builder server address and the option to show pre-release plugins ticked](assets/en/079.webp)

##### Customization Settings

A standard BTCPay Server deployment will be accessible through the domain set up during installation. However, a server administrator can remap the root domain and display one of the created apps from a specific store. The Server Administrator can also map specific domains to specific apps.

- Display the app on the website’s root
  - Displays a list of possible apps to show on the root domain.

![BTCPay Server Customization Settings: the app to display on the website root, set to none, and a link to map domains to apps](assets/en/080.webp)

- Map specific domains to specific apps.
  - When you click to set up a specific domain for specific apps, the Administrator can set as many domains pointed to specific apps as needed.

![BTCPay Server Domain to app mapping: a domain field and the app it points to, with a button to add more mappings](assets/en/081.webp)

#### Block explorers

BTCPay Server, as standard, comes with mempool.space as its Block explorer for transactions. When BTCPay Server generates a new invoice and a transaction is tied to it, the store owner can click to open the transaction. BTCPay Server will, by default, point towards mempool.space as a block explorer; however, a server Administrator may change this to their preferred option.

![BTCPay Server Block Explorers setting: Bitcoin transactions open on mempool.space by default](assets/en/082.webp)

### Services

The "BTCPay Server settings: Services" tab is an overview of the components your BTCPay Server uses. The services your BTCPay Server exposes might vary depending on the deployment method.

A BTCPay Server Administrator can click on the “See information “behind each service to open it and set specific settings.

![BTCPay Server Server Settings, Services tab: the services the server exposes, such as LND, Ride The Lightning, SSH and Tor](assets/en/083.webp)

#### LND (gRPC)

BTCPay exposes LND’s GRPC service for outside consumption; you will find connection information in this specific settings menu; compatible wallets are listed here. BTCPay Server also provides a QR code for connection, which can be scanned and applied in a mobile wallet.

Server administrators can open more details to see.

- Host details
- Use of SSL
- Macaroon
- AdminMacaroon
- InvoiceMacaroon
- ReadonlyMacaroon
- GRPC SSL Cipher suite (GRPC_SSL_CIPHER_SUITES)

#### LND (REST)

BTCPay exposes LND’s REST service for outside consumption; you will find connection information [here](https://docs.btcpayserver.org/FAQ/LightningNetwork/#how-to-find-node-info-and-open-a-direct-channel-with-a-store-using-btcpay); compatible wallets are listed [here](https://docs.btcpayserver.org/FAQ/Wallet/#can-i-use-a-hardware-wallet-with-btcpay-server). Among the compatible wallets are Joule, Alby, and ZeusLN. BTCPay Server provides a QR code for connection, which can be scanned and applied in a compatible wallet.

- REST URI
- Macaroon
- AdminMacaroon
- InvoiceMacaroon
- ReadonlyMacaroon

#### LND Seed Backup

The LND seed backup is useful for recovering funds from your LND wallet in case of server corruption. As the Lightning node is a Hot-wallet, you can find the confidential seed information on this page.

LND documents the recovery process. See https://github.com/lightningnetwork/lnd/blob/master/docs/recovery.md for documentation.

#### Ride The Lightning

Ride the Lightning is a Lightning node management tool built as Open Source software. BTCPay Server uses RTL as the Lightning node management component in its stack. BTCPay Server administrators can reach RTL through the Server settings - Services tab or by clicking on the Lightning wallet.

#### Full node P2P

Server administrators may want to connect their Bitcoin node to a mobile wallet. This page provides information on how to connect remotely to your full node via the P2P protocol. As of the writing of this course, BTCPay Server lists Blockstream Green and Wasabi wallets as compatible wallets. BTCPay Server provides a QR code for connection, which can be scanned and applied in a compatible wallet.

#### Full node RPC

This page exposes information to connect remotely to your full node via the RPC protocol.

#### SSH

SSH is used for maintenance purposes. BTCPay Server shows the initial connection command to reach your Server and SSH public keys authorized to connect to your Server. Server administrators may want to disable SSH changes through the BTCPay Server UI.

#### Dynamic DNS

Dynamic DNS allows you to have a stable DNS name pointing to your Server, even if your IP address changes regularly. This is recommended if you are hosting BTCPay Server at home and wish to have a clearnet domain to access your Server.

Note that you need to properly configure your NAT and BTCPay Server installation to get the HTTPS certificate.

### Theme

BTCPay Server, as standard, comes with two themes: Light and Dark modes. These can be switched by clicking on Account in the bottom left and toggling between Dark theme and Light theme. BTCPay Server administrators can add their own theme by providing a custom CSS theme.

Administrators can extend the Light/Dark theme by adding their own custom CSS or setting their custom theme as a full custom.

![BTCPay Server Theme settings: default Light or Dark theme, with a switch to use a custom CSS theme](assets/en/084.webp)

#### Server Branding

Server administrators can change the BTCPay Server branding by setting a Server-wide branding of your company. As BTCPay Server is FOSS, server administrators can white-label the software and customize the look to suit their business.

![BTCPay Server Branding settings: a field to upload a server-wide logo](assets/en/085.webp)

### Maintenance

As a server administrator, your users expect you to take good care of the Server. Within BTCPay Server’s Maintenance tab, the admin can do some essential maintenance. Set the domain name to the BTCPay Server instance, Restart or clean up the Server. Possibly most important, run updates.

BTCPay Server is an Open Source project and updates frequently. Every new release is announced by either your BTCPay Server Notifications or on the official Channels BTCPay Server communicates through.

![BTCPay Server Server Settings, Maintenance tab: change the domain name, restart, clean and update the server](assets/en/086.webp)

#### Domain name

After BTCPay Server is set up, an administrator might want to change away from their original Domain. Within the Maintenance tab, the administrator can change the Domain. After clicking confirm and setting up the proper DNS records on the Domain, BTCPay Server updates and restarts to return to the new Domain.

![BTCPay Server Maintenance tab, Domain name: a field to enter the new domain and a Confirm button](assets/en/087.webp)

#### Restart

Restart BTCPay Server and related services.

![BTCPay Server Maintenance tab: the Restart button, which restarts BTCPay Server and its related services](assets/en/088.webp)

#### Clean

BTCPay Server runs with Docker components; with updates, there might be leftovers of Docker images, temp files, etc. Server administrators can free up space by running the Clean script.

![BTCPay Server Maintenance tab: the Clean button, which deletes unused Docker images from the system](assets/en/089.webp)

#### Update

It's the most important option in the Maintenance tab. BTCPay Server is built by the community, and therefore, its update cycles are more frequent than most software products. When BTCPay Server has a new release, administrators will be notified in their notification center. By clicking the update button, BTCPay Server will check GitHub for the latest release, update the Server and restart. Before updating, server administrators are always advised to read the release notes distributed through the official channels of BTCPay Server.

![BTCPay Server Maintenance tab: the Update button, which updates to the latest version of BTCPay Server](assets/en/090.webp)

### Logs

Facing a problem is never fun. This document outlines the most common workflow and steps to efficiently identify and resolve your issue, either independently or with community assistance.

Identifying the problem is crucial.

#### Replicating the issue

First and foremost, try to determine when the issue happens. Try to replicate the problem. Try updating and restarting your Server to verify that you can reproduce the issue. If it better describes your issue, take a screenshot.

##### Updating the server

Check your version of BTCPay Server if it is much older than the [latest version](https://github.com/btcpayserver/btcpayserver/releases) of BTCPay Server. Updating your Server may resolve the issue.

##### Restarting the server

Restarting your Server is an easy way to solve many of the most common BTCPay Server issues. You may need to SSH into your Server so you can restart it.

##### Restarting a service

You may only need to restart a particular service in your BTCPay Server deployment for some issues, such as restarting the letsencrypt container to renew the SSL certificate.

```bash
sudo su -
cd btcpayserver-docker
docker restart letsencrypt-nginx-proxy-companion
```

Use docker ps to find the name of a different service you would like to restart.

#### Looking through the logs

Logs can provide an essential piece of information. In the following paragraphs, we will describe how to get the log information for various parts of BTCPay.

##### BTCPay Logs

Since v1.0.3.8, you can easily access BTCPay Server logs from the front end. If you are a server admin, go to Server Settings > Logs and open the logs file. If you do not know what a particular error in the logs means, mention it when troubleshooting.

If you want more detailed logs and are using a Docker deployment, you can view logs of specific Docker containers using the command line. See these [instructions to ssh](https://docs.btcpayserver.org/FAQ/ServerSettings/#how-to-ssh-into-my-btcpay-running-on-vp%C2%80) into an instance of BTCPay running on a VPS.

On the next page, a general list of the container names used for BTCPay Server.

Run the commands below to print logs by container name. Replace the container name to view other container logs.

```bash
sudo su -
cd btcpayserver-docker
docker ps
docker logs --tail 100 generated_btcpayserver_1
```

| Logs for     | Container Name                    |
| ------------ | --------------------------------- |
| BTCPayServer | generated_btcpayserver_1          |
| NBXplorer    | generated_nbxplorer_1             |
| Bitcoind     | btcpayserver_bitcoind             |
| Postgres     | generated_postgres_1              |
| proxy        | letsencrypt-nginx-proxy-companion |
| Nginx        | nginx-gen                         |
| Nginx        | nginx                             |
| c-lightning  | btcpayserver_clightning_bitcoin   |
| LND          | btcpayserver_lnd_bitcoin          |
| RTL          | generated_lnd_bitcoin_rtl_1       |
| Thunderhub   | generated_bitcoin_thub_1          |
| LibrePatron  | librepatron                       |
| Tor          | tor-gen                           |
| Tor          | tor                               |

###### Lightning Network LND - Docker

There are a few ways to access your LND logs when using Docker. First, log in as root:

```bash
sudo su -
Navigate to the correct directory:
cd btcpayserver-docker
# Find container name:
docker ps
Print logs by container name:
docker logs --tail 100 btcpayserver_lnd_bitcoin
```

Alternatively, you can quickly print logs by using the container ID (only the first unique ID characters are needed, such as the two furthest left characters):

```bash
docker logs 'add your container ID'
```

If, for any reason, you need more logs

```bash
sudo su -
cd /var/lib/docker/volumes/generated_lnd_bitcoin_datadir/\_data/logs/ bitcoin/mainnet/
ls
```

You will see something like

```bash
lnd.log lnd.log.13 lnd.log.15 lnd.log.16.gz lnd.log.17.gz
```

To access uncompressed logs of those logs, do `cat lnd.log` or if you want another one, use `cat lnd.log.15`.

To access compressed logs in `.gzip`, use `gzip -d lnd.log.16.gz` (in this case, we're accessing `lnd.log.16.gz`). This should give you a new file, where you can do `cat lnd.log.16`. In case the above does not work, you may need to install gzip first with `sudo apt-get install gzip`.

###### Lightning Network c-lightning - Docker

```bash
sudo su -
docker ps
# Find the c-lightning container ID.
docker logs 'add your container ID here'
```

Alternatively, use this:

```bash
docker logs --tail 100 btcpayserver_clightning_bitcoin
```

You can also get log information with c-lightning cli command.

```bash
bitcoin-lightning-cli.sh getlog
```

#### Bitcoin Node Logs

In addition to [looking at logs](https://docs.btcpayserver.org/Troubleshooting/#2-looking-through-the-logs) of your Bitcoind container, you can also use any of the [bitcoin-cli commands](https://developer.bitcoin.org/reference/rpc/index.html)

Open a new window to obtain information from your bitcoin node. BTCPay includes a script to allow you to communicate with your Bitcoin node easily.

Inside the btcpayserver-docker folder, get the blockchain information using your node:

```bash
bitcoin-cli.sh getblockchaininfo
```

### Files

BTCPay Server features a local file system, allowing it to upload store (product) assets, Logos, and branding directly to the Server. The server’s file system is only accessible by Server Administrators; store owners can upload their logos or branding at the store level.

When the Server administrator is in the File Storage tab, it is possible to directly upload to your Server or change the file storage provider to a Local file system or Azure Blob Storage.

![BTCPay Server File Storage page: a file to upload, an uploaded image listed with Get Link and Remove, and a Settings button](assets/en/091.webp)

![BTCPay Server Storage settings: the provider switched from Local File System to Azure Blob Storage, with a warning that current files become unreachable](assets/en/092.webp)

### Skill Summary

In this section, you learned the following:

- The difference between Store and Server settings, in particular as they relate to Users, Roles, and Emails
- Set server-wide policies for Lightning or Bitcoin hot wallet use and creation, new user registration, and email notifications.
- How to add custom themes (instead of simple light/dark options provided) as well as create custom logos
- Perform simple server maintenance tasks via the GUI provided
- Troubleshoot issues, including fetching details for any of the Docker containers or your node
- Manage file storage

### Knowledge assessment

#### KA Conceptual Review

What is the difference in Roles assigned through Server vs Store Settings, and what describes a potential use for one over the other?

#### KA Practical Review

Describe some possible use cases enabled in the Policies tab.

#### KA Practical Review

Describe some actions an administrator might routinely make in the Maintenance tab.

## BTCPay Server - Payments

<chapterId>e2b71ff9-3f4f-5e71-9771-8e03fbbef00f</chapterId>

An invoice is a document that the seller issues to a buyer to collect payment.

In BTCPay Server, an invoice represents a document that must be paid within a defined time interval at a fixed exchange rate. Invoices have expiration dates because they lock the exchange rate within a specified time frame, protecting the receiver from price fluctuations.

The core of BTCPay Server is the ability to act as a Bitcoin invoice management system. An invoice is an essential tool for tracking and managing received payments.

Unless you use a built-in [Wallet](https://docs.btcpayserver.org/Wallet/) to receive payments manually, all payments within a store will be shown on the Invoices page. This page cumulatively sorts payments by date and serves as a central resource for invoice management and payment troubleshooting.

![BTCPay Server Invoices page: store invoices listed by date with order, status and amount, plus filters, export and Create Invoice](assets/en/093.webp)

### General

#### Invoice statuses

The table below lists and describes the standard invoice statuses in BTCPay, along with suggested common actions. Actions are just recommendations. It’s up to users to define the best course of action for their use case and business.

| Invoice Status             | Description                                                                                                                             | Action                                                                                                                      |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| New                        | Not paid, invoice timer still has not expired                                                                                           | None                                                                                                                        |
| New (paidPartial)          | Paid, not in full, invoice timer still has not expired                                                                                  | None                                                                                                                        |
| Expired                    | Not paid, invoice timer expired                                                                                                         | None                                                                                                                        |
| Expired (paidPartial) \*\* | Paid, not in full amount, and expired                                                                                                   | Contact buyer to arrange a refund or ask for them to pay their due. Optionally mark the invoice as settled or invalid           |
| Expired (paidLate)         | Paid, in full amount, after the invoice timer has expired                                                                               | Contact buyer to arrange a refund or process order if late confirmations are acceptable.                                    |
| Settled (paidOver)         | Paid more than the invoice amount, settled, received sufficient amount of confirmations                                                 | Contact buyer to arrange a refund for the extra amount, or optionally wait for buyer to contact you                         |
| Processing                 | Paid in full, but has not received sufficient amount of confirmations specified in the store settings                                   | Wait for the invoice to be settled before fulfilling the order                                                              |
| Processing (paidOver)      | Paid more than the invoice amount, not received sufficient amount of confirmations                                                      | Wait to be settled, then contact the  buyer to arrange a refund for the extra amount, or optionally wait for buyer to contact you |
| Settled                    | Paid, in full, received sufficient amount of confirmations in store                                                                     | Fulfil the order                                                                                                            |
| Settled (marked)           | Status was manually changed to settled from a processing or invalid status                                                             | Store admin has marked the payment as settled                                                                               |
| Invalid\*                  | Paid, but failed to receive sufficient amount of confirmations within the time specified in store settings                              | Check the transaction on a blockchain explorer, if it received sufficient confirmations, mark as settled                    |
| Invalid (marked)           | Status was manually changed to invalid from a settled or expired status                                                                 | Store admin has marked the payment as invalid                                                                               |
| Invalid (paidOver)         | Paid more than the invoice amount, but failed to receive sufficient amount of confirmations within the time specified in store settings | Check the transaction on a blockchain explorer, if it received sufficient confirmations, mark as settled                    |

#### Invoice details

The invoice details page contains all information related to an invoice.

Invoice information is created automatically based on invoice status, exchange rate, etc. Product information is created automatically if the invoice was created with product information, such as in the Point of Sale app.

#### Invoice filtering

Invoices can be filtered via the quick filters located next to the search button or the advanced filters, which can be toggled by clicking the (Help) link at the top. Users can filter invoices by store, order ID, item ID, status, or date.

#### Invoice export

BTCPay Server Invoices can be exported in CSV or JSON format. For more information about invoice export and accounting.

#### Refunding an invoice

If, for any reason, you would like to issue a refund, you can easily create a refund from the invoice view.

#### Archiving invoices

As a result of the no address re-use feature of BTCPay Server, it is common to see many expired invoices on your store’s invoice page. To hide them from your view, select them in the list and mark them as archived. Invoices that have been marked as archived are not deleted. Payment to an archived invoice will still be detected by your BTCPay Server (paidLate status). You can view the store’s archived invoices at any time by selecting archived invoices from the search filter dropdown.

#### Default Currency

Store default currency, which was set at the store creation wizard.

#### Allow anyone to create an invoice

You should enable this option if you want to allow the outside world to create invoices in your store. This option is only useful if you're using the payment button or if you're issuing invoices via API or a third-party HTML website. The PoS app is pre-authorised and does not require this setting to be enabled for a random visitor to open your POS store and create an invoice.

#### Add an Additional fee (network fee) to the invoice

- Only if the customer makes more than one payment for the invoice
- On every payment
- Never add a network fee

#### Invoice expires if the full amount has not been paid after .. Minutes.

The invoice timer is set to 15 minutes by default. The timer serves as a protection mechanism against volatility, as it locks the cryptocurrency amount based on the crypto-to-fiat rates. If the customer does not pay the invoice within the defined period, the invoice is considered expired. The invoice is considered "paid" as soon as the transaction is visible on the blockchain (with zero confirmations), and is considered "complete" when it reaches the number of confirmations the merchant has defined (usually 1-6). The timer is customizable.

#### Consider the invoice paid even if the paid amount is ..% less than expected.

In a situation where a customer uses an exchange wallet to pay directly for an invoice, the exchange takes a small fee. This means that such an invoice is not considered fully completed. The invoice is marked as "paid partially." If a merchant wants to accept underpaid invoices, you can set the percentage rate here

### Requests

Payment Requests are a feature that allows BTCPay store owners to create long-lived invoices. Funds are paid according to the payment request using the exchange rate in effect at the time of payment. This allows users to make payments at their convenience without needing to negotiate or verify exchange rates with the store owner at the time of payment.

Users can pay for requests in partial payments. The payment request will remain valid until it is paid in full or if the store owner requires an expiration time. Addresses are never reused. A new address is generated each time the user clicks pay to create an invoice for the payment request.

Store owners can print payment requests (or export invoice data) for record-keeping and accounting. BTCPay automatically labels invoices as Payment Requests in your store’s invoice list.

#### Customize Your Payment Requests

- Invoice Amount - Set Requested Payment Amount
- Denomination - Show Requested Amount in Fiat or Cryptocurrency
- Payment Quantity - Allow only single payments or partial payments
- Expiration Time - Allow payments until a date or without expiry
- Description - Text Editor, Data Tables, Embed Photos & Videos
- Appearance - Color and Style with CSS Themes

![BTCPay Server Payment Requests page, still empty, with the Create Payment Request button highlighted](assets/en/094.webp)

#### Create a Payment Request

In the left menu, go to Payment Request and click "Create Payment Request".

![BTCPay Server Payment Requests list: a Sponsorship request and its clone, with the Create Payment Request button highlighted](assets/en/095.webp)

Provide the Request Name, Amount, Display Denomination, Associated Store, Expiration Time & Description (Optional)

Select the option Allow payee to create invoices in their denomination if you want to allow partial payments.

Click Save & View to review your payment request.

BTCPay creates a URL for the payment request. Share this URL to view your payment request. Need multiple of the same request? You can duplicate payment requests using the Clone option in the main menu.

![BTCPay Server Create Payment Request form: title, amount, currency, expiry date, email, customer data and description](assets/en/096.webp)

**WARNING**

Payment requests are store-dependent, meaning each payment request is associated with a store during creation. Be sure to have a wallet connected to your store that the payment request belongs to.

#### Paid Request

The payee and requester can view the status of the payment request after the payment has been sent. The status will appear as Settled if payment has been received in full. If only partial payments have been made, the Amount Due will display the remaining balance.

![BTCPay Server payment request marked Settled: amount due is zero, the full amount is paid and the payment history lists the invoice](assets/en/097.webp)

#### Customize Payment Requests

The description content can be edited using the payment request’s text editor. Both options are available if you want to use additional color themes or custom CSS styling.

Non-technical users can use a [bootstrap theme](https://docs.btcpayserver.org/Development/Theme/#2-bootstrap-themes). Further customization can be done by providing additional CSS code, as shown below.

```css
:root {
  --btcpay-font-family-base: "Source Sans Pro", -apple-system,
    BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --btcpay-primary: #7d4698;
  --btcpay-primary-accent: #59316b;
  --btcpay-body-text: #333a41;
  --btcpay-body-bg: #fff;
  --btcpay-bg-tile: #f8f9fa;
}

#mainNav {
  color: white;
  background: linear-gradient(#59316b, #331840);
}

#mainNav .btn-link {
  color: white;
}
```

### Pull payments

Traditionally, a receiver shares their Bitcoin address to make a Bitcoin payment, and the sender later sends money to this address. Such a system is called a Push payment, as the sender initiates the payment while the receiver may be unavailable, pushing the payment to the receiver.

However, what about reversing the role?

What if, instead of a sender pushing the payment, the sender allows the receiver to pull the payment at a time the receiver sees fit? This is the concept of a Pull payment. This allows several new applications, such as:

- A subscription service (where the subscriber allows the service to pull money every x amount of time)
- Refunds (where the merchant allows the customer to pull the refund money to their wallet when they see fit)
- Time-based billing for freelancers (where the person hiring allows the freelancer to pull money into their wallet as time gets reported)
- Patronage (where the patron allows the recipient to pull money every month to continue supporting their work)
- Automatic selling (where a customer of an exchange would allow an exchange to pull money from their wallet to sell every month automatically)
- Balance withdrawal system (where a high-volume service allows users to request withdrawals from their balance, the service can then easily batch all the payouts to many users at fixed intervals)

### Payouts

The payout functionality is tied to the [Pull Payments](https://docs.btcpayserver.org/PullPayments/) feature. This feature allows you to create payouts within your BTCPay. This feature allows you to process pull payment (refunds, salary payouts, or withdrawals).

#### Example 1: Refund

Let's start with the refund example. The customer has purchased an item in your store, but unfortunately, they have to return it. They want a refund. Within BTCPay, you can create a [Refund](https://docs.btcpayserver.org/Refund/) and provide the customer with the link to claim their funds. Once the customer has provided their address and claimed the funds, it will be displayed in the Payouts section.

The first status it has is Awaiting Approval. Store clerks can check if multiple ones are waiting, and after making the selection, you use the Actions button.

Options on the action button

- Approve selected payouts
- Approve & send selected payouts
- Cancel selected payouts

The next step is to approve & send selected payouts, as we want to refund the customer. Check the Customer's Address, which shows the amount and whether we wish the fees to be subtracted from the refund or not. Once you've completed the checks, signing the transaction is the only remaining step.

The customer now gets updated on the Claiming page. He can follow the transaction as he's provided with a link to a block explorer and his transaction. Once the transaction has been confirmed, its status changes to 'Completed'.

#### Example 2: Salary

Now let's get into Salary payout, since this is driven from inside the store and not according to the Customer's request. The underlying concept is the same; it utilises pull payments. But instead of creating a refund, we will make a [Pull Payment](https://docs.btcpayserver.org/PullPayments/).

Go to the Pull Payments tab in your BTCPay server. In the top right, click the Create Pull Payment Button.

Now we are in the creation of the Payout, give it a name and the desired amount in the chosen currency. Fill out the Description, so the employee knows what it's about. The next portion is similar to refunds. The employee fills out the Destination address and the amount he wants to claim from this Payout. He might decide to make it 2 separate claims, to different addresses, or even partly claim over lightning.

If there are multiple waiting Payouts, you can batch these to be signed and sent out. Once signed, the payouts are moved to the In Progress tab and show the Transaction. When accepted by the network, the payout moves to the Completed tab. The completed tab is purely for historical purposes. It holds the processed Payouts and the transactions that belong to it

### Pull payments

#### Concept

When a sender configures a Pull payment, they can configure a number of properties:

- Pull request Name
- A limit amount
- A Unit (such as BTC, SAT, USD)
- Payment Methods
  - BTC On-chain
  - BTC Off-chain
- Description
- Custom CSS
- End date (optional for Lightning Network BOLT11)

After this, the sender can share the pull payment using a link with the receiver, allowing the receiver to create a payout. The receiver will choose their payout:

- Which payment method to use
- Where to send the money

Once a payout is created, it will count toward the pull payment’s limit for the current period. The sender will then approve the payout by setting the rate at which the payout will be sent and proceed with payment.

For the sender, we provide an easy-to-use method for batching multiple payouts from the [BTCPay Internal Wallet](https://docs.btcpayserver.org/Wallet/).

#### Greenfield API

BTCPay Server provides a full API to both the sender and receiver that is documented in the `/docs` page of your instance. (or on the documentation website https://docs.btcpayserver.org)

Since our API exposes the full capability of pull payments, a sender can automate payments to their own needs.

### Skill Summary

In this section, you learned the following:

- In-depth understanding of BTCPay Server’s invoice statuses, as well as actions that can be performed on them
- Customize and manage extended-life invoice mechanisms known as Requests.
- The additional flexible payment possibilities opened up with BTCPay Server’s unique Pull Payment feature, particularly in handling refunds and salary payments.

### Knowledge assessment

#### KA Conceptual Review

What are some differences between invoices and payment requests, and what might be a good reason for using the latter?

#### KA Conceptual Review

How do pull payments expand on what typically can be done on-chain? Describe some use cases they enable.

## BTCPay Server Default Plugins

<chapterId>7d673dc4-bd5d-5411-819b-f135f1d86636</chapterId>

### Default Plugins and Apps

BTCPay server comes with a standard set of Plugins (Apps) that can turn BTCPay Server into an e-commerce payment gateway. With the additions of a Point Of sale, Crowdfund platform, and an easy Pay button, BTCPay Server becomes an easy-to-deploy solution.

### Point Of Sale

One of the standard Plugins of BTCPay Server is Point of Sale (PoS). With the PoS plugin, a store owner can create a Webshop directly from BTCPay Server; the store owner does not need third-party e-commerce solutions to run a Webshop. The web-based PoS app enables users with brick-and-mortar stores to easily accept Bitcoin, without fees or a third party, directly into their wallet. The PoS can be easily displayed on tablets or other devices that support web browsing. Users can easily create a home screen shortcut to quickly access the web app.

#### How to create a new Point of Sale

BTCPay Server enables store owners to quickly create a Point of Sale in multiple layouts. BTCPay Server recognizes that not every store is e-commerce, and not every store is a bar or restaurant, and it comes with multiple standard setups for your PoS.

When the Store owner clicks on "Point of Sale" in his left menu bar, BTCPay Server will now ask for a name; this name will be visible in the left menu bar. Click Create to create the PoS.

![BTCPay Server Create a new PointOfSale page, with the App Name field and the Create button, Point of Sale selected in the left menu](assets/en/098.webp)

#### Update the newly created Point of Sale

After creating a new PoS, the following screen will allow you to update your Point of Sale and add items for your store.

##### App name

The name given here to your Point of Sale will be visible in the main menu of the BTCPay Server.

##### Display Title

The public will see the title or name of your store when visiting. BTCPay Server, by default, names your store “Tea shop.” Replace this with your shop's name.

![BTCPay Server Update Point of Sale page, with the App Name and Display Title fields highlighted](assets/en/099.webp)

#### Choose Point of Sale Style

BTCPay Server is capable of displaying its Point Of Sale in multiple ways.

- Product list
  - A shop view where customers can only purchase 1 product at a time.
- Product list with a cart.
  - A shop view where customers can purchase multiple items at once and get a shopping cart overview to the right of their screen.
- Keypad only
  - No product list, just a keypad for direct invoicing.
- Print display (Printable product list with QR)
  - If you cannot always display your product list digitally, you need an "offline" solution for products; BTCPay Server has a print display to function as an Offline store.

![BTCPay Server Update Point of Sale page, with the four styles highlighted: product list, product list with cart, keypad only, print display](assets/en/100.webp)

#### Point Of Sale Style - Product list

![Point of Sale in Product list style: a tea shop where each product card has its own price and Pay button](assets/en/101.webp)

#### Point Of Sale Style - Product list + Cart

![Point of Sale in Product list with cart style: tea products on the left and a cart with a discount field and Confirm button on the right](assets/en/102.webp)

#### Point Of Sale Style - Keypad only

![Point of Sale in Keypad only style: an amount in USD typed on a numeric keypad, with Discount and Tip options and a Charge button](assets/en/103.webp)

#### Point Of Sale Style - Print display

![Point of Sale in Print display style: a printable page listing each tea with its price and a QR code to pay for it](assets/en/104.webp)

#### Currency

The Store owner may set a different currency for their Point of Sale than their overall set default currency. The store’s default currency will automatically populate this field.

#### Description

Tell the world about your shop; what are you selling, and for how much? Everything explaining your shop goes here.

![BTCPay Server Update Point of Sale page, with the Currency field set to USD and the Description editor highlighted](assets/en/105.webp)

#### Products

When a Point of Sale gets created, a standard BTCPay Server adds a couple of items to the shop for reference. Click the Edit button on any of the standard items to understand each possible option for an item better.

Creating a new product in your store consists of the following fields;

- Title
- Price (fixed, minimum, or custom)
- Image URL
- Description
- Inventory
- ID
- Buy Button Text.
- Enable/Disable

Once the store owner has populated all the new product fields, click on save, and you will notice that the Products section in the Point of Sale is now getting populated. Always save in the top right corner of your screen to prevent the possibility that store owners might lose their progress when adding products.

Store owners may also use the "Raw Editor" to configure their products. The raw editor requires a basic understanding of JSON structures.

![Products section of the Point of Sale settings: two default teas with Edit and delete buttons, plus Add and Toggle raw editor](assets/en/106.webp)

#### Checkout

BTCPay Server allows for small PoS-specific checkout customization. The Store owner can set the "Buy for x" text or request specific customer data by adding it to the forms.

#### Tips

Only some shops need the option for Tips on their sales. Store owners may toggle this on or off as they see fit for their shop. If the shop uses tips toggled on, the store owner can set the text in the field for the tips they like. BTCPay Server tips work based on a percentage amount. Store owners can add multiple percentages, separated by commas.

#### Discounts

As a store owner, you might want to give the customer a custom discount at checkout; the toggle for Discounts becomes available at your shop’s checkout. However, this is strongly advised against using self-checkout systems.

#### Custom Payments

When the Custom Payments option is toggled on, the customer can input a set price equal to or above the original invoice generated by the store.

#### Additional Options

After setting everything up for your Point of Sale, some extra options are left. Store owners can easily embed their PoS through an Iframe or embed a payment button linking to a specific store item. To stylize the just-created PoS store, owners may add custom CSS at the bottom of the additional options.

#### Delete this app

If the store owner wants to entirely delete the Point of Sale from their BTCPay Server, at the bottom of updating the PoS, store owners can click on the Delete this app button to fully destroy their PoS app. When clicking "Delete this app", BTCPay Server will ask for confirmation by typing `DELETE` and confirming by clicking the Delete button. After deleting, the store owner returns to the BTCPay Server dashboard.

### BTCPay Server - Crowdfund

Next to the Point of Sale plugin, BTCPay Server has the option to create a crowdfund. Just like any other Crowdfund platform, store owners can set a goal, create perks for contributions, and customize it to their needs.

#### How to set up a new crowdfund

Click on the Crowdfund plugin through the main menu on the left of your BTCPay Server, below the Plugin section. BTCPay Server will now request a name for the Crowdfund; this name will also be displayed in the Left menu bar.

![BTCPay Server Create a new Crowdfund page, with the App Name field and the Create button, Crowdfund selected in the left menu](assets/en/107.webp)

#### Update the newly created Crowdfund

Once the App is given a name, its next screen will be to update the App to have context.

#### App Name

The name given to your Crowdfund will be visible in the main menu of BTCPay Server.

#### Display Title

The title is given to the Crowdfund for the public.

#### Tagline

Give the crowdfund a one-liner to recognize what the fundraiser is about.

![BTCPay Server Update Crowdfund page, with the App Name, Display Title and Tagline fields highlighted](assets/en/108.webp)

#### Featured Image URL

Every crowdfund has its main image, the one banner that you recognize directly. This image can be stored on your server if you have Administrative rights. Admins can upload under the BTCPay Server settings - Files. When you are a Store owner, the image must be uploaded to the web through a third-party host (for example, Imgur).

#### Make Crowdfund Public

This toggle makes your Crowdfund go public and thus visible to the outside world. For testing purposes or to see if your theme is applied correctly, keep this set to OFF for the period of building the crowdfund.

#### Description

Tell the world about your Crowdfund. What are you raising for? Everything explaining your crowdfund goes here.

![BTCPay Server Update Crowdfund page, with the Featured Image URL field and the Make Crowdfund Public toggle highlighted](assets/en/109.webp)

#### Crowdfund Goal

Set a target goal for what the fundraiser should earn for the project and what currency the goal should be denominated in. Ensure that if your goals are set between dates, include these target and end dates underneath Goals in crowdfund.

![Goal section of a BTCPay Server crowdfund: target amount, currency set to USD, and optional start and end dates](assets/en/110.webp)

#### Perks

Perks can significantly enhance your crowdfunding efforts. This is because perks give people a way to participate in your campaign. They tap into both selfish and benevolent motivations. And they let you access your supporters’ spending, not just their philanthropic purse: you can guess which is more significant.

Creating a new perk consists of the following fields.

- Title
- Price (fixed, minimum, or custom)
- Image URL
- Description
- Inventory
- ID
- Buy Button Text.
- Enable/Disable

Once the store owner has populated all the fields of the new perk, click on save, and you will notice that the Perks section in the Crowdfunds is now getting populated.

![Perks section of a BTCPay Server crowdfund, still empty, with the Add and Toggle raw editor buttons](assets/en/111.webp)

### BTCPay Server - Point Of Sale

#### Contributions

Store owners can choose how to display Perks, how they are sorted, or even rank them against other perks. However, once the Crowdfunds goals are reached, store owners might want to stop donations flowing toward this fundraiser. Therefore, he can toggle on "Do not allow additional contributions after reaching the target". This will prevent the Crowdfund from accepting donations.

##### Crowdfund behavior

Crowdfund’s standard only counts invoices created with Crowdfund towards the goal. However, there might be instances where the Store owner wants all invoices made in this store to count towards the crowdfund.

#### Additional Options for customization

BTCpay Server offers a couple of extra customizations. Add sounds, animations, or even discussion threads to the Crowdfund. Store owners may also modify the look and feel of the Crowdfund by entering their own custom CSS.

#### Delete this app

If the store owner wants to fully delete the Crowdfund from their BTCPay Server, at the bottom of updating the Crowdfund, they can click on the “Delete this app” button to completely remove their Crowdfund app. When clicking "Delete this app", BTCPay Server will ask for confirmation by typing `DELETE` and confirming by clicking the Delete button. After deleting, the store owner returns to the BTCPay Server dashboard.

### BTCPay Server - Pay Button

Easily embeddable HTML and highly customizable payment buttons allow store owners to receive tips and donations. In the left menu bar of BTCPay Server, below the Plugins section, store owners can click the “Pay Button” and click Enable to create a Payment button.

#### General Settings

Within the General Settings for the Payment Button, store owners can set

- Standard price
- Default Currency
- Default Payment method
  - Use store default
  - BTC on-chain
  - BTC Off-chain (Lightning)
  - BTC Off-chain (LNURL-pay)
- Checkout description
- Order ID

#### Display options

BTCPay Server’s Pay button can be configured to suit different styles. Buttons can have a fixed or custom amount, which is either displayed with a slider or plus and minus toggles.

#### Use Modal

When creating the payment button, store owners can choose its behavior when a customer clicks it and show it in a modal or as a new page.

**!?Note!?**

Warning: The Payment button should only be used for tips and donations

Using the payment button for e-commerce integrations is not recommended since the user can modify order-relevant information. For e-commerce, you should use our Greenfield API. If this store processes commercial transactions, we recommend creating a separate store before using the payment button.

#### Customize Pay button Text

By default, BTCPay Server’s payment button states "Pay With BTCPay". Store owners can set this text to their desire and change the BTCPay Server logo to their own. Set the text by using the "Pay Button Text" and paste the image URL underneath the "Pay Button Image URL".

##### Image size

The size of the image in the button can only be set to three defaults.

- 146x40px
- 168x46px
- 209x57px

#### Button Type

BTCPay Server knows of three states for the Payment Button.

- Fixed Amount
  - The previous set price is in the button’s general settings.
- Custom Amount
  - BTCPay Server’s Pay button has + and - toggles to set a custom price.
  - When using the custom amount, BTCPay Server will request a Min, Max, and how gradually it should increase.
  - Buttons may be set to “Use Simple input style “.This takes away the +/- Toggles.
  - Fit button inline where button and toggles appear inline.
- Slider
  - Similar to the custom amount, however, it is visually different as it has a slider instead of the +/- toggles.
  - When using the Slider, BTCPay Server will request a Min, Max, and how gradually it should increase.

**!?Note!?**

The Payment button can be deleted at the top of the warning description.

#### Payment Notifications

Server IPN (Instant Payment Notification) is designed for webhooks and can be configured with a URL to post-purchase data.

#### Email Notifications

Whenever a payment has been made, BTCPay Server can notify the store owner.

#### Browser redirect

When the customer completes the purchase, he will be redirected to this link if set by the store owner.

#### Advanced Payment Button Options

Specify additional query string parameters that should be appended to the checkout page once the invoice is created. For example, `lang=da-DK` would load the checkout page in Danish by default.

#### Use App as Endpoint

You can directly link the payment button to an item in one of the PoS or Crowdfund apps that you have used before.

Store owners can click on the dropdown menu and select their desired App; once the App is selected, the store owner can add the item that needs to be linked.

#### Generated Code

As BTCPay Server’s Payment button is an easily embeddable HTML, BTCPay Server shows the generated code to copy into a website at the bottom after configuring the Payment button.

Store owners can copy the generated code into their website, and the Payment button from BTCPay Server is directly active on their website.

### Skill Summary

In this section, you learned:

- How to use BTCPay Server’s integrated PoS plugin to create a custom store easily
- How to use BTCPay Server’s integrated Crowdfund plugin to create a custom crowdfund app easily
- Generating code for a custom pay button using the Pay Button plugin

### Knowledge assessment

#### KA Review

What are the three built-in plugins that come standard with BTCPay Server? In a few words, describe how each can be used.

# Configuring BTCPay Server

<partId>ff38596c-7de3-5e5c-ba50-9b9edbbbb5eb</partId>

## Basic understanding of installing BTCPay Server on a LunaNode environment

<chapterId>d0a28514-ffcf-529b-9156-29141f0b060a</chapterId>

### Installing BTCPay Server on Hosted Env. (LunaNode)

These steps will provide all the necessary information to get started using BTCPay Server on LunaNode. There are many options for deploying the software.
You can find all details of BTCPay Server at https://docs.btcpayserver.org.

#### Where do we start?

In this part, you will familiarize yourself with LunaNode as the hosting provider, learn about the first steps of using your BTCPay Server, and learn how to use with Lightning Network. After we have gone through all the steps, you can run a webshop or crowdfund platform accepting Bitcoin!

This is one of many ways to deploy BTCPay Server. Read our documentation for more details.

https://docs.btcpayserver.org.

### BTCPay Server - LunaNode deployment

#### LunaNode deployment

First, go to the website of LunaNode.com, where we will create a new account. Click on the Sign Up top right or use the Get Started wizard on their homepage.

![LunaNode homepage, with the Sign Up button at the top right and the Get Started sign-up form](assets/en/112.webp)

After you have created your new account, LunaNode sends a verification email. Once you verify the account, compared to Voltage, you are immediately presented with the option to top up your account balance. This balance is necessary to cover the server space and hosting costs.

![LunaNode dashboard after the e-mail address is verified, inviting you to add credit with the Deposit Credit button](assets/en/113.webp)

#### Add credit to your LunaNode account

Once you’ve clicked "Deposit credit", you get to set how much you want to top up your account with and how you want to pay for it. LunaNode and BTCPay Server will cost between $ 10 and $ 20 per month.
Compared to Voltage.cloud, you gain full access to your Virtual Private Server (VPS), allowing you to have more control over your server. After you’ve created your new account, LunaNode sends a verification email.
Once you verify the account, compared to Voltage, you are immediately presented with the option to top up your account balance. This balance is necessary to cover the server space and hosting costs.

#### How to deploy a new server?

In this guide, we will walk you through the setup process by creating a set of API keys and using the BTCPay Server launcher developed by LunaNode.

In your LunaNode dashboard, click API in the top right. This opens up a new page. We only have to set a Name for the API key. The rest will be taken care of by LunaNode and will not be covered in this guide. Click the Create API Credential button.
After creating the API credentials, you get a long string of letters and characters. This is your API key.

![LunaNode Billing page to add credit: an amount in dollars and the payment gateway set to Bitcoin or Bitcoin+Lightning via BTCPay](assets/en/114.webp)

#### How to deploy a new server?

There are two parts to these credentials, API key and API ID; we will need both. Before we go into the next step, let’s open a second tab in the browser and go to https://launchbtcpay.lunanode.com/

Here you will be asked to provide your API key and API ID. This is to let you know that you are the one who provided this new server. The API key should still be open in your previous tab; if you scroll down in the table below, you will find the API ID.

You can go back to the page with the Launcher, fill out the fields with your API key and ID, and click on continue.

![BTCPay Server launcher on LunaNode asking for your LunaNode API ID and API Key, partly masked, before clicking Continue](assets/en/115.webp)

In the next step, you can provide a domain name. If you already own a domain and want to use this for BTCPay Server, make sure you also add the DNS record (Called an `A` record) on your domain. If you do not own a domain, use the LunaNode-provided domain instead (you can change this later in BTCPay Server settings) and click Continue.

Read more about setting or changing a DNS record for BTCPay Server; https://docs.btcpayserver.org/FAQ/Deployment/#how-to-change-your-btcpay-server-domain-name

#### Launch BTCPay Server on LunaNode

After taking the steps prior, we can set all the options for our new server. Here, we will select Bitcoin (BTC) as our supported currency. We can also set an email to receive notifications about encryption certificates for renewal purposes, which is optional.

This guide aims to set up a Mainnet environment (real-world Bitcoin); however, LunaNode also allows you to set it to Testnet or Regtest for development purposes. We will leave it on the Mainnet option for this guide.

You can choose your Lightning implementation. LunaNode offers two different implementations, LND and Core Lightning. For this guide, we will take LND. There are few but true differences in both implementations; for more on this, we recommend reading the extensive documentation: https://docs.btcpayserver.org/LightningNetwork#getting-started-with-btcpay-server-and-core-lightning-cln

![BTCPay Server launcher form on LunaNode: Bitcoin ticked, then e-mail, network, Lightning implementation, VM plan and sync acceleration](assets/en/116.webp)

LunaNode offers multiple Virtual Machine (VM) plans. These differ in terms of price range and server specifications. For this guide, an m2 plan will suffice; however, if you have selected more than just Bitcoin as currency, consider using at least an m4.

Accelerate the initial blockchain synchronization; this is optional and depends on your needs. There are advanced options, such as setting a Lightning Alias, pointing to a specific GitHub release, or setting SSH keys; none of these will be covered in this guide.

After filling out the form, you have to click Launch VM, and Lunanode will start creating your new VM, including BTCPay Server installed on it. This process takes a couple of minutes; once your server is ready, LunaNode gives you the link to your new BTCPay Server.

After the creation process, click on the link to your BTCPay Server; here, you will be asked to create an Administrator account.

![BTCPay Server launcher on LunaNode creating the server, with a loading spinner and a request to wait a minute or two](assets/en/117.webp)

### Skill Summary

In this section, you learned:

- Creating and funding an account on LunaNode
- Using the BTCPay Server Launcher to create your own server

### Knowledge assessment

#### KA Conceptual Review

Describe some of the differences between running an instance of BTCPay Server on a VPS vs. creating an account on a hosted instance.

## Installing BTCPay Server on a Voltage environment

<chapterId>11c7d284-b4d2-5542-872c-df9bd9c1491b</chapterId>

You will get familiar with Voltage.cloud as the hosting provider, learn about the first steps of using your BTCPay Server, and learn how to use the Lightning Network. After we have gone through all the steps, you can run a webshop or crowdfund platform accepting Bitcoin!

This is one of many ways to deploy BTCPay Server. Read our documentation for more details.
https://docs.btcpayserver.org.

### BTCPay Server - Voltage.cloud deployment

First, go to the website Voltage.cloud and sign up for a new account. When creating an account, you can sign up for a 7-day free trial. Either click on the Sign Up top right or use the "Try a free 7-day trial" on their homepage.

![Voltage homepage, with the Sign Up button at the top right and the Try a free 7 day trial button](assets/en/118.webp)

After you have made an account, click the `NODES` button on your dashboard. Once we have selected Nodes and created a new node, we get presented with the possible node’s Voltage offers. As this guide will also cover the Lightning Network, at Voltage, we first need to choose our Lightning implementation before creating a BTCPay Server. Click on LightningNode.

![Voltage page asking what to deploy: a Lightning Node, a BTCPay Server or Bitcoin Core](assets/en/119.webp)

Here, you will have to select what kind of Lightning node you want. Voltage has a variety of options for your lighting setup. This is different when deploying with, for example, LunaNode. For the intent of this guide, a Lite Node will suffice. Read more on the differences in Voltage.cloud.

![Voltage Deploy a Lightning node page, with the Lite Node type selected, Mainnet, US West region and its monthly price](assets/en/120.webp)

Give your node a Name, set a password, and secure this password. If this password gets lost, you lose access to your backups, and Voltage cannot recover it. Create the node, and Voltage shows you the progress. Voltage has created your Lightning Node. We can now create the BTCPay Server instance and directly access the Lightning Network.

Click on Nodes in the top left of your dashboard. Here you can set up the next portion of your BTCPay Server instance. Click "create new" once you are in the nodes overview. You get a similar screen as before. Now, instead of Lightning Node, we choose BTCPay Server.

Voltage shows you the geolocation of your BTCPay Server, which is hosted in the US West region. Here you will also see the cost of hosting the server. Click Create and give your BTCPay Server a name. Enable Lightning and Voltage shows you the Lightning node created in the previous step. Click Create, and Voltage will create a BTCPay Server instance.

![Voltage Deploy a BTCPay Server page, showing the US West region, the monthly price and the Create button](assets/en/121.webp)

After you hit create, Voltage presents you with the default username and password. These are similar to your previous set password in Voltage. Click the Login to Account button to redirect you to your BTCPay Server.

Welcome to your new BTCPay Server instance. As we have already set up Lightning in the creation process, it shows you Lightning is enabled already!

### Skill Summary

In this chapter, you learned:

- Creating an account on Voltage.cloud
- Steps to get BTCPay Server running together with a Lightning node on the account

### Knowledge assessment

#### KA Conceptual Review

What are some key differences between the Voltage and LunaNode setups?

## Installing BTCPay Server on an Umbrel node

<chapterId>3298e292-6476-5fe0-836c-7fa021348799</chapterId>

By the end of these steps, you can accept lightning payments to your BTCPay store on your local network. This process will also apply if you run an umbrel node in a restaurant or business. If you want to connect this store to a public website, follow the Advanced exercise to expose your umbrel node to the public.

https://umbrel.com/

![Umbrel home screen with the Bitcoin Node and Lightning Node apps installed](assets/en/122.webp)

### BTCPay Server - Umbrel deployment

After your Umbrel node has fully synced with the Bitcoin blockchain, go to the Umbrel App Store, and search for BTCPay Server underneath Apps.

![Umbrel App Store, Finance section, with the BTCPay Server app highlighted](assets/en/123.webp)

Click on BTCPay Server to see the App details. When the details for BTCPay Server are open, the bottom right corner shows the requirements for the App to run properly. It shows it requires a Bitcoin and Lightning node. If you have not installed the Lightning Node on your Umbrel, click Install. This process can take a couple of minutes.

![BTCPay Server app page in the Umbrel App Store, its requirements highlighted: Bitcoin Node installed, Lightning Node still to install](assets/en/124.webp)

After installing your lightning Node:

1. Click open in the app details or on the App in the Umbrels dashboard.
2. Click setup a new node; you will be shown 24 words for recovery of your lightning node.
3. Write these down.

![Installing the Lightning Node app on Umbrel: a window says it needs access to the Bitcoin Node, already installed, with Continue](assets/en/125.webp)

Umbrel will ask for verification of the words just written down. After the Lightning node is set up, return to the Umbrel App Store and find BTCPay Server. Click on the install button, and Umbrel will show if the required components are installed and that BTCPay Server requires access to these components. After installation, click Open in the top right of the App details or open BTCPay Server through your Umbrels dashboard.

Umbrel will ask for verification of the words just written down.

![Umbrel screen asking you to note down your 24 secret recovery words, hidden here, before clicking Next](assets/en/126.webp)

**!?Note!?**

Ensure that you store these in a secure location, as previously learned when storing keys.

After the Lightning node is set up, return to the Umbrel App Store and find BTCPay Server. Click on the install button, and Umbrel will show if the required components are installed and that BTCPay Server requires access to these components.

![Installing BTCPay Server on Umbrel: a window says it needs access to the Bitcoin Node and Lightning Node, both installed](assets/en/127.webp)

After installation, click Open in the top right of the App details or open BTCPay Server through your Umbrels dashboard.

![Umbrel home screen with BTCPay Server now installed next to the Bitcoin Node and Lightning Node apps](assets/en/128.webp)

### Skill Summary

In this section, you learned:

- Steps to install BTCPay Server with Lightning functionality on an Umbrel node

### Knowledge assessment

#### KA Conceptual Review

How does the setup on Umbrel differ from the previous two hosted options?

# Final Section

<partId>d72e6fa5-0870-5f00-9143-9466ed22e2bd</partId>



## Reviews & Ratings
<chapterId>d90bb93d-b894-551e-9fd6-6855c739a904</chapterId>
<isCourseReview>true</isCourseReview>

## Final Exam
<chapterId>0d8eddcd-bad5-489f-9991-635d30849df1</chapterId>

<isCourseExam>true</isCourseExam>

## Course Conclusion

<chapterId>c07ac2a5-f97e-5c57-8a80-4955b48128d4</chapterId>
<isCourseConclusion>true</isCourseConclusion>